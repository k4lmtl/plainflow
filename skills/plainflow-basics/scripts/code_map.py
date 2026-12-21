#!/usr/bin/env python3
"""plainflow code map: reads a project's code and writes a short map of it.

For each file it records what the file defines, which other files it uses
(and which of their names), and which files use it. The map goes to
plainflow/MAP.md, short enough for an AI to read at the start of a
conversation. Nothing is installed and nothing leaves the computer: it uses
only Python's standard library.

Languages: GDScript and Godot scenes (.gd, .tscn, .tres, project.godot
autoloads), JavaScript and TypeScript, HTML, CSS, Python, C#.

Usage, from the project folder:
  python code_map.py                 write plainflow/MAP.md
  python code_map.py --check         exit 1 if plainflow/MAP.md is out of date
  python code_map.py --focus src/ui  print the full map of one folder
  python code_map.py --focus a.gd    print one file with every file that uses it
  python code_map.py --top           write the map, then print only its top part
                                     (most used files, folders, descriptions)

Only the "what:" lines of MAP.md are meant to be edited by hand: they hold a
plain description of a file or folder and are kept when the map is rebuilt.
"""
import argparse
import ast
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath

MAP_FILE = "plainflow/MAP.md"
DESCRIBED_HEADING = "## Described, not detailed"
FOLDER_LIMIT = 25
DEFAULT_MAX_LINES = 300
DEFAULT_MAX_CHARS = 12_000  # about 3,000 tokens: cheaper to read than two or three code files
MAX_FILE_BYTES = 1_000_000
LIST_LIMIT = 8  # names shown per list before "+N more"

SKIP_DIRS = {  # skipped wherever they are
    ".git", ".hg", ".svn", "node_modules", ".godot", ".import", ".trail",
    "__pycache__", ".venv", ".next", ".nuxt", ".cache", ".vscode", ".idea", ".claude",
    "venv", "site-packages", "obj", "coverage",
}
# Common names for generated or tool folders, skipped only at the project's top level
# (deeper down, "build" or "env" can be a real part of a game).
TOP_SKIP_DIRS = {"plainflow", "dist", "build", "out", "env", "bin",
                 "Library", "Temp", "export", "exports"}
# Third-party code: read for the names it defines, never detailed in the map.
VENDOR_DIRS = {"addons", "vendor", "third_party", "thirdparty", "lib-external"}

LANGS = {
    ".gd": "GDScript", ".tscn": "Godot scene", ".tres": "Godot resource",
    ".js": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript", ".jsx": "JavaScript",
    ".ts": "TypeScript", ".tsx": "TypeScript", ".mts": "TypeScript", ".cts": "TypeScript",
    ".html": "HTML", ".htm": "HTML", ".css": "CSS", ".py": "Python", ".cs": "C#",
}
JS_EXTS = [".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts"]


# ---------------------------------------------------------------- helpers

_STRIP_CACHE = {}


def _blank(text):
    return re.sub(r"[^\n]", " ", text)


def strip_code(text, line_comment, block=True, keep_strings=False, triple=False):
    """Blank out comments (and string contents unless keep_strings).

    Line breaks are kept, so positions by line stay the same. Template
    literals (`...`) count as strings.
    """
    key = (hash(text), len(text), line_comment, block, keep_strings, triple)
    if key in _STRIP_CACHE:
        return _STRIP_CACHE[key]
    parts = []
    if triple:
        parts += [r'"""(?:\\.|[^\\])*?(?:"""|\Z)', r"'''(?:\\.|[^\\])*?(?:'''|\Z)"]
    parts += [r'"(?:\\.|[^"\\\n])*"?', r"'(?:\\.|[^'\\\n])*'?", r"`(?:\\.|[^`\\])*`?"]
    comments = []
    if line_comment:
        comments.append(re.escape(line_comment) + r"[^\n]*")
    if block:
        comments.append(r"/\*.*?(?:\*/|\Z)")
    regex_literal = ""
    if line_comment == "//":  # JavaScript: /.../flags after an operator, so a quote inside it is no string
        regex_literal = (r"|((?:^|[=(,:;!&|?{}\[>+\-*%~^<])[ \t]*|\b(?:return|typeof|case|yield|await|void|delete|in|of)[ \t]+)"
                         r"(/(?![/*])(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\n\[])+/[a-z]*)")
    pattern = re.compile("(" + "|".join(comments or ["(?!)"]) + ")|(" + "|".join(parts) + ")"
                         + regex_literal, re.S | re.M)

    def repl(m):
        if regex_literal and m.group(4):
            body = m.group(4)
            end = body.rindex("/")
            return m.group(3) + "/" + _blank(body[1:end]) + body[end:]
        if m.group(1):
            return _blank(m.group(1))
        chunk = m.group(2)
        if keep_strings or not chunk:
            return chunk
        q = 3 if chunk[:3] in ('"""', "'''") else 1
        if len(chunk) < 2 * q:
            return _blank(chunk)
        return chunk[:q] + _blank(chunk[q:-q]) + chunk[-q:]

    out = pattern.sub(repl, text)
    if len(_STRIP_CACHE) > 4096:
        _STRIP_CACHE.clear()
    _STRIP_CACHE[key] = out
    return out


class FileInfo:
    def __init__(self, path, lang):
        self.path = path          # posix path relative to the project root
        self.lang = lang
        self.defines = []         # names defined here, in order
        self.uses = {}            # target path -> set of names used there
        self.links = {}           # target path -> kind (script, scene, style...)
        self.external = set()     # packages from outside the project
        self.notes = []           # extra facts (signal connections, ...)
        self.vendor = False
        self.global_names = []    # names visible to the whole project (class_name, autoload)
        self.module = False       # JS: uses import/export
        self.raw_names = set()    # JS classic scripts / C#: identifiers used

    def use(self, target, name=None, kind=None):
        if not target or target == self.path:
            return
        names = self.uses.setdefault(target, set())
        if name:
            names.add(name)
        if kind and target not in self.links:
            self.links[target] = kind

    def define(self, name):
        if name and name not in self.defines:
            self.defines.append(name)


class Project:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.files = {}           # path -> FileInfo
        self.texts = {}
        self.godot_roots = []     # folders holding project.godot, as posix paths
        self.autoloads = {}       # name -> path
        self.aliases = []         # (prefix, [folder prefixes]) from tsconfig/jsconfig paths

    # ------------------------------------------------------------ finding

    def generated_dir(self, rel, name):
        """True for a folder of generated or downloaded files, so its code is not mapped.

        Deeper than the top, a name alone is not enough ("build" can be part of a
        game), so the folder next to it has to show what made it.
        """
        if name in SKIP_DIRS:
            return True
        parent = self.root / rel
        if rel in ("", ".") and name in TOP_SKIP_DIRS:
            return True
        if (parent / name / "pyvenv.cfg").is_file():  # a Python environment under any name
            return True
        if name in ("Library", "Temp") and (parent / "Assets").is_dir() and (parent / "ProjectSettings").is_dir():
            return True  # Unity's own folders
        if name == "bin" and (parent / "obj").is_dir():
            return True  # .NET build output
        if name in ("dist", "build", "out") and (parent / "package.json").is_file():
            return True  # a web package's build output
        return False

    def skipped(self, p, cache):
        parts = PurePosixPath(p).parts[:-1]
        for i, name in enumerate(parts):
            rel = "/".join(parts[:i])
            key = (rel, name)
            if key not in cache:
                cache[key] = self.generated_dir(rel, name)
            if cache[key]:
                return True
        return False

    def list_files(self):
        paths = None
        try:
            res = subprocess.run(
                ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
                cwd=self.root, capture_output=True, timeout=60)
            if res.returncode == 0:
                paths = [p for p in res.stdout.decode("utf-8", "replace").split("\0") if p]
        except (OSError, subprocess.SubprocessError):
            paths = None
        if paths is None:
            paths = []
            for dirpath, dirnames, filenames in os.walk(self.root):
                rel = Path(dirpath).relative_to(self.root)
                rel_text = "" if rel.as_posix() == "." else rel.as_posix()
                dirnames[:] = sorted(d for d in dirnames if not self.generated_dir(rel_text, d))
                for f in filenames:
                    paths.append((rel / f).as_posix())
        keep, cache = [], {}
        for p in sorted(set(paths)):
            parts = PurePosixPath(p).parts
            if self.skipped(p, cache):
                continue
            full = self.root / p
            if not full.is_file():
                continue
            if parts[-1] == "project.godot":
                self.godot_roots.append(PurePosixPath(p).parent.as_posix())
                self.texts[p] = self.read(full)
                continue
            ext = PurePosixPath(p).suffix.lower()
            if ext not in LANGS or p.endswith(".min.js"):
                continue
            try:
                if full.stat().st_size > MAX_FILE_BYTES:
                    continue
            except OSError:
                continue
            keep.append(p)
        return keep

    @staticmethod
    def read(full):
        try:
            return full.read_text(encoding="utf-8", errors="replace").lstrip("\ufeff")
        except OSError:
            return ""

    # ------------------------------------------------------------ resolving

    def godot_root_of(self, path):
        best = None
        for r in self.godot_roots:
            base = "" if r == "." else r
            if base == "" or path == base or path.startswith(base + "/"):
                if best is None or len(base) > len(best):
                    best = base
        return best

    def res_path(self, res, from_path):
        """res://a/b.gd -> project-relative path, or None."""
        if not res.startswith("res://"):
            return self.relative(res, from_path, [])
        root = self.godot_root_of(from_path)
        if root is None:
            root = ""
        p = PurePosixPath(root) / res[len("res://"):] if root else PurePosixPath(res[len("res://"):])
        p = p.as_posix()
        return p if p in self.files else None

    def relative(self, spec, from_path, exts):
        """A relative or root-absolute path written in a file -> project path."""
        spec = spec.split("?")[0].split("#")[0]
        if not spec or "://" in spec or spec.startswith(("data:", "mailto:", "//")):
            return None
        if spec.startswith("/"):
            base = PurePosixPath(spec.lstrip("/"))
        else:
            base = PurePosixPath(from_path).parent / spec
        norm = os.path.normpath(base.as_posix()).replace("\\", "/")
        if norm.startswith(".."):
            return None
        if norm == ".":
            norm = ""
        candidates = [norm]
        stem, ext = os.path.splitext(norm)
        if ext in (".js", ".mjs", ".cjs", ".jsx"):
            candidates += [stem + e for e in (".ts", ".tsx", ".mts", ".cts")]
        candidates += [norm + e for e in exts]
        candidates += [(norm + "/index" if norm else "index") + e for e in exts]
        for c in candidates:
            if c in self.files:
                return c
        return None

    # ------------------------------------------------------------ reading

    def build(self):
        paths = self.list_files()
        for p in paths:
            info = FileInfo(p, LANGS[PurePosixPath(p).suffix.lower()])
            info.vendor = any(part in VENDOR_DIRS for part in PurePosixPath(p).parts[:-1])
            self.files[p] = info
            self.texts[p] = self.read(self.root / p)
        self.read_autoloads()
        self.read_aliases()
        # First pass: names that other files can reach.
        for p, info in self.files.items():
            if info.lang == "GDScript":
                self.gd_defs(info, self.texts[p])
            elif info.lang == "C#":
                self.cs_defs(info, self.texts[p])
            elif info.lang in ("JavaScript", "TypeScript"):
                self.js_defs(info, self.texts[p])
        self.global_index = {}
        for p, info in self.files.items():
            for name in info.global_names:
                self.global_index.setdefault(name, []).append(p)
        for name, p in self.autoloads.items():
            self.global_index.setdefault(name, []).append(p)
            self.files[p].defines.insert(0, name + " (autoload, reachable from every script)")
        self.classic_index = {}
        for p, info in self.files.items():
            if info.lang in ("JavaScript", "TypeScript") and not info.module:
                for name in info.defines:
                    self.classic_index.setdefault(name, []).append(p)
        # Second pass: what each file uses.
        for p, info in self.files.items():
            text = self.texts[p]
            reader = {
                "GDScript": self.gd_uses, "Godot scene": self.godot_res,
                "Godot resource": self.godot_res, "JavaScript": self.js_uses,
                "TypeScript": self.js_uses, "HTML": self.html_uses,
                "CSS": self.css_uses, "Python": self.py_read, "C#": self.cs_uses,
            }[info.lang]
            reader(info, text)
        # Godot resources only matter when they point at code or scenes.
        for p in [p for p, i in self.files.items() if i.lang == "Godot resource" and not i.uses]:
            del self.files[p]
        self.used_by = {p: set() for p in self.files}
        for p, info in self.files.items():
            for t in info.uses:
                if t in self.used_by:
                    self.used_by[t].add(p)

    # GDScript and Godot ------------------------------------------------

    def read_autoloads(self):
        for root in self.godot_roots:
            key = (PurePosixPath(root) / "project.godot").as_posix() if root != "." else "project.godot"
            text = self.texts.get(key, "")
            section = None
            for line in text.splitlines():
                line = line.strip()
                if line.startswith("["):
                    section = line
                    continue
                if section == "[autoload]" and "=" in line:
                    name, _, value = line.partition("=")
                    value = value.strip().strip('"').lstrip("*")
                    target = self.res_path(value, key) if value.startswith("res://") else None
                    if target:
                        self.autoloads[name.strip()] = target

    def read_aliases(self):
        """Import shortcuts such as "@/components" from tsconfig.json or jsconfig.json."""
        for name in ("tsconfig.json", "jsconfig.json"):
            full = self.root / name
            if not full.is_file():
                continue
            raw = strip_code(self.read(full), "//", keep_strings=True)
            raw = re.sub(r",(\s*[}\]])", r"\1", raw)
            try:
                opts = json.loads(raw).get("compilerOptions", {})
            except (ValueError, AttributeError):
                continue
            base = (opts.get("baseUrl") or ".").strip("/")
            for key, targets in (opts.get("paths") or {}).items():
                if not isinstance(targets, list):
                    continue
                prefix = key[:-1] if key.endswith("*") else key
                folders = []
                for t in targets:
                    if isinstance(t, str):
                        t = t[:-1] if t.endswith("*") else t
                        folders.append(os.path.normpath(os.path.join(base, t)).replace("\\", "/"))
                self.aliases.append((prefix, folders, key.endswith("*")))
            if self.aliases:
                return

    def alias_prefix(self, spec):
        return any((wild and spec.startswith(prefix)) or spec == prefix for prefix, _, wild in self.aliases)

    def alias_target(self, spec, from_path):
        for prefix, folders, wild in sorted(self.aliases, key=lambda a: -len(a[0])):
            if (wild and spec.startswith(prefix)) or spec == prefix:
                rest = spec[len(prefix):] if wild else ""
                for folder in folders:
                    path = folder.rstrip("/") + ("/" + rest if rest else "")
                    if path.startswith("./"):
                        path = path[2:]
                    target = self.relative("/" + path.lstrip("/"), from_path, JS_EXTS)
                    if target:
                        return target
        return None

    def gd_defs(self, info, text):
        code = strip_code(text, "#", block=False, keep_strings=True, triple=True)
        m = re.search(r"^\s*class_name\s+([A-Za-z_]\w*)", code, re.M)
        if m:
            info.global_names.append(m.group(1))
            info.define(m.group(1) + " (class)")
        for m in re.finditer(r"^(?:static\s+)?func\s+([A-Za-z_]\w*)", code, re.M):
            info.define(m.group(1))
        for m in re.finditer(r"^signal\s+([A-Za-z_]\w*)", code, re.M):
            info.define("signal " + m.group(1))
        for m in re.finditer(r"^class\s+([A-Za-z_]\w*)", code, re.M):
            info.define(m.group(1) + " (inner class)")

    def gd_uses(self, info, text):
        code = strip_code(text, "#", block=False, keep_strings=True, triple=True)
        bare = strip_code(text, "#", block=False, keep_strings=False, triple=True)
        names = {}
        m = re.search(r"^\s*extends\s+\"(res://[^\"]+)\"", code, re.M)
        if m:
            info.use(self.res_path(m.group(1), info.path), "extends", "extends")
        for m in re.finditer(r"(?:(?:const|var)\s+([A-Za-z_]\w*)\s*(?::\s*\w+\s*)?:?=\s*)?"
                             r"\b(preload|load|ResourceLoader\.load)\s*\(\s*\"([^\"]+)\"", code):
            target = self.res_path(m.group(3), info.path)
            if not target:
                continue
            kind = "scene" if target.endswith(".tscn") else "loads"
            info.use(target, None, kind)
            if m.group(1):
                names[m.group(1)] = target
        mext = re.search(r"^\s*extends\s+([A-Za-z_]\w*)", bare, re.M)
        own = set(info.global_names)
        idents = set(re.findall(r"[A-Za-z_]\w*", bare))
        for name, targets in self.global_index.items():
            if name in own or name not in idents:
                continue
            for target in targets:
                if target == info.path:
                    continue
                if mext and mext.group(1) == name:
                    info.use(target, "extends", "extends")
                for mm in re.finditer(r"(?<![\w.])" + re.escape(name) + r"\b(?:\s*\.\s*([A-Za-z_]\w*))?", bare):
                    if mext and mm.start() == mext.start(1):
                        continue
                    member = mm.group(1)
                    info.use(target, member if member and member != "new" else name, "uses")
        for alias, target in names.items():
            for mm in re.finditer(r"(?<![\w.])" + re.escape(alias) + r"\s*\.\s*([A-Za-z_]\w*)", bare):
                member = mm.group(1)
                info.use(target, name_or(member, alias))

    def godot_res(self, info, text):
        ids = {}
        root_script = None
        for m in re.finditer(r"\[ext_resource([^\]]*)\]", text):
            attrs = {k: (a if q else b) for k, q, a, b in
                     re.findall(r"(\w+)=(?:(\")([^\"]*)\"|([^\s\]]+))", m.group(1))}
            target = self.res_path(attrs.get("path", ""), info.path)
            if not target:
                continue
            kind = {"Script": "script", "PackedScene": "scene"}.get(attrs.get("type"), "resource")
            if kind == "resource" and self.files[target].lang not in ("GDScript", "C#", "Godot scene"):
                continue
            info.use(target, None, kind)
            if "id" in attrs:
                ids[attrs["id"]] = target
        m = re.search(r"\[node name=\"[^\"]+\"[^\]]*\]((?:\n(?!\[).*)*)", text)
        if m:
            s = re.search(r"script\s*=\s*ExtResource\(\s*\"?([^\")]+)\"?\s*\)", m.group(1))
            if s:
                root_script = ids.get(s.group(1).strip())
        for m in re.finditer(r"\[connection signal=\"([^\"]+)\" from=\"([^\"]+)\" to=\"([^\"]+)\" method=\"([^\"]+)\"", text):
            signal, source, to, method = m.groups()
            info.notes.append(f"{'(root)' if source == '.' else source}.{signal} -> {method}")
            if to == "." and root_script:
                info.use(root_script, method, "script")

    # JavaScript and TypeScript -----------------------------------------

    JS_IMPORT = re.compile(
        r"\bimport\s+(?:type\s+)?([\w$*{}\s,]+?)\s+from\s*['\"]([^'\"]+)['\"]"
        r"|\bimport\s*['\"]([^'\"]+)['\"]"
        r"|\bexport\s+(?:type\s+)?(?:\*(?:\s+as\s+[\w$]+)?|\{[^}]*\})\s*from\s*['\"]([^'\"]+)['\"]"
        r"|(?:\b(?:const|let|var)\s+([\w$]+|\{[^}]*\})\s*=\s*)?\brequire\s*\(\s*['\"]([^'\"]+)['\"]\s*\)"
        r"|\bimport\s*\(\s*['\"]([^'\"]+)['\"]\s*\)")

    def js_defs(self, info, text):
        code = strip_code(text, "//")
        info.module = bool(re.search(r"^\s*(import|export)\b", code, re.M)) or "require(" in code
        for m in re.finditer(r"\bfunction\s*\*?\s*([A-Za-z_$][\w$]*)\s*\(", code):
            info.define(m.group(1))
        for m in re.finditer(r"\bclass\s+([A-Za-z_$][\w$]*)", code):
            info.define(m.group(1) + " (class)")
        for m in re.finditer(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*(?::[^=]+)?=\s*(?:async\s*)?"
                             r"(?:function\b|\([^()]*\)\s*(?::[^=]+)?=>|[A-Za-z_$][\w$]*\s*=>)", code):
            info.define(m.group(1))

    def js_uses(self, info, text, html_globals=None):
        code = strip_code(text, "//", keep_strings=True)
        bare = strip_code(text, "//")
        local = {}  # local name -> (target, exported name)
        for m in self.JS_IMPORT.finditer(code):
            clause, spec = None, None
            if m.group(2):
                clause, spec = m.group(1), m.group(2)
            elif m.group(3):
                spec = m.group(3)
            elif m.group(4):
                spec = m.group(4)
            elif m.group(6):
                clause, spec = m.group(5), m.group(6)
            elif m.group(7):
                spec = m.group(7)
            if not spec:
                continue
            reexport = re.match(r"\bexport\s+(?:type\s+)?\{([^}]*)\}", m.group(0))
            if spec.startswith((".", "/")):
                target = self.relative(spec, info.path, JS_EXTS)
            else:
                target = self.alias_target(spec, info.path)
                if not target:
                    if not self.alias_prefix(spec):
                        info.external.add(package_name(spec))
                    continue
            if not target:
                continue
            info.use(target, None, "imports")
            if reexport:
                for _, exported in js_clause_names("{" + reexport.group(1) + "}"):
                    info.use(target, exported)
            for local_name, exported in js_clause_names(clause or ""):
                local[local_name] = (target, exported)
        body = self.JS_IMPORT.sub(lambda mm: " " * len(mm.group(0)), bare)
        if local:
            idents = set(re.findall(r"(?<![\w$.])[A-Za-z_$][\w$]*", body))
            members = {}
            for a, b in re.findall(r"(?<![\w$.])([A-Za-z_$][\w$]*)\s*\.\s*([A-Za-z_$][\w$]*)", body):
                members.setdefault(a, set()).add(b)
            for name, (target, exported) in local.items():
                if exported == "*":
                    for member in members.get(name, ()):
                        info.use(target, member)
                elif name in idents:
                    info.use(target, exported if exported != "default" else name)
        if not info.module:
            self.classic_uses(info, body, html_globals)

    def classic_uses(self, info, body, extra_targets=None):
        """Plain scripts share one global space: link calls to functions that
        other plain scripts define (the ones the same page loads, when known)."""
        own = {d.split(" ")[0] for d in info.defines}
        for mm in re.finditer(r"(?<![\w$.])([A-Za-z_$][\w$]*)\s*\(", body):
            name = mm.group(1)
            if name in own:
                continue
            targets = self.classic_index.get(name, [])
            if extra_targets is not None:
                targets = [t for t in targets if t in extra_targets]
            if len(targets) == 1:
                info.use(targets[0], name, "calls")

    # HTML and CSS -------------------------------------------------------

    def html_uses(self, info, text):
        page_scripts = []
        for m in re.finditer(r"<script\b([^>]*)>(.*?)</script\s*>", text, re.S | re.I):
            src = re.search(r"\bsrc\s*=\s*['\"]([^'\"]+)['\"]", m.group(1))
            if src:
                spec = src.group(1)
                target = self.relative(spec, info.path, [])
                if target:
                    info.use(target, None, "script")
                    page_scripts.append(target)
                elif "://" in spec:
                    info.external.add(re.sub(r"^\w+://([^/]+).*", r"\1", spec))
        for m in re.finditer(r"<link\b([^>]*)>", text, re.I):
            href = re.search(r"\bhref\s*=\s*['\"]([^'\"]+)['\"]", m.group(1))
            if href:
                target = self.relative(href.group(1), info.path, [])
                if target:
                    info.use(target, None, "style" if target.endswith(".css") else "link")
        for m in re.finditer(r"<(?:a|iframe)\b[^>]*\b(?:href|src)\s*=\s*['\"]([^'\"]+)['\"]", text, re.I):
            target = self.relative(m.group(1), info.path, [])
            if target and self.files[target].lang == "HTML":
                info.use(target, None, "page")
        inline = [m.group(1) for m in re.finditer(r"<script\b(?![^>]*\bsrc\s*=)[^>]*>(.*?)</script\s*>", text, re.S | re.I)]
        inline += re.findall(r"\bon[a-z]+\s*=\s*\"([^\"]*)\"", text, re.I)
        inline += re.findall(r"\bon[a-z]+\s*=\s*'([^']*)'", text, re.I)
        scripts = set(page_scripts)
        for chunk in inline:
            body = strip_code(chunk, "//")
            for mm in re.finditer(r"(?<![\w$.])([A-Za-z_$][\w$]*)\s*\(", body):
                for t in self.classic_index.get(mm.group(1), []):
                    if t in scripts:
                        info.use(t, mm.group(1), "script")
        # A plain script's calls into other plain scripts: only the ones this page loads.
        for t in page_scripts:
            ti = self.files[t]
            if ti.lang in ("JavaScript", "TypeScript") and not ti.module:
                self.classic_uses(ti, strip_code(self.texts[t], "//"), scripts)

    def css_uses(self, info, text):
        code = strip_code(text, None, keep_strings=True)
        for m in re.finditer(r"@import\s+(?:url\(\s*)?['\"]?([^'\")\s;]+)", code):
            target = self.relative(m.group(1), info.path, [".css"])
            if target:
                info.use(target, None, "imports")

    # Python ---------------------------------------------------------------

    def py_module(self, dotted, from_path, level=0):
        if level:
            base = PurePosixPath(from_path).parent
            for _ in range(level - 1):
                base = base.parent
            parts = list(base.parts) + (dotted.split(".") if dotted else [])
        else:
            parts = dotted.split(".")
        candidates = []
        rel = "/".join(p for p in parts if p not in ("", "."))
        candidates += [rel + ".py", rel + "/__init__.py"]
        if not level:
            # Also try from the importing file's folder and from a src/ folder.
            here = PurePosixPath(from_path).parent.as_posix()
            if here != ".":
                candidates += [here + "/" + rel + ".py", here + "/" + rel + "/__init__.py"]
            candidates += ["src/" + rel + ".py", "src/" + rel + "/__init__.py"]
        for c in candidates:
            c = c.lstrip("/")
            if c in self.files:
                return c
        return None

    def py_read(self, info, text):
        try:
            tree = ast.parse(text)
        except (SyntaxError, ValueError):
            info.notes.append("could not be read (syntax error)")
            return
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                info.define(node.name)
            elif isinstance(node, ast.ClassDef):
                info.define(node.name + " (class)")
        names = {}    # local name -> (target, name there or None for a module)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    target = self.py_module(a.name, info.path)
                    if target:
                        info.use(target, None, "imports")
                        names[a.asname or a.name] = (target, None)
                    else:
                        info.external.add(a.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                base = self.py_module(node.module or "", info.path, node.level)
                for a in node.names:
                    sub = self.py_module(((node.module + ".") if node.module else "") + a.name,
                                         info.path, node.level)
                    if sub:
                        info.use(sub, None, "imports")
                        names[a.asname or a.name] = (sub, None)
                    elif base:
                        info.use(base, None, "imports")
                        names[a.asname or a.name] = (base, a.name)
                if not base and not node.level and node.module:
                    if not any(self.py_module(node.module + "." + a.name, info.path) for a in node.names):
                        info.external.add(node.module.split(".")[0])
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id in names:
                target, there = names[node.id]
                if there:
                    info.use(target, there)
            elif isinstance(node, ast.Attribute):
                chain = attr_chain(node)
                if not chain:
                    continue
                for cut in range(len(chain) - 1, 0, -1):
                    key = ".".join(chain[:cut])
                    if key in names and names[key][1] is None:
                        info.use(names[key][0], chain[cut])
                        break

    # C# -----------------------------------------------------------------

    def cs_defs(self, info, text):
        code = strip_code(text, "//")
        for m in re.finditer(r"\b(class|struct|interface|enum|record)\s+([A-Za-z_]\w*)", code):
            info.define(m.group(2) + " (" + m.group(1) + ")")
            info.global_names.append(m.group(2))

    def cs_uses(self, info, text):
        code = strip_code(text, "//")
        own = set(info.global_names)
        idents = set(re.findall(r"[A-Za-z_]\w*", code))
        for name, targets in self.global_index.items():
            if name in own or name not in idents:
                continue
            targets = [t for t in targets if self.files.get(t) and self.files[t].lang == "C#"]
            for mm in re.finditer(r"(?<![\w.])" + re.escape(name) + r"\b(?:\s*\.\s*([A-Za-z_]\w*))?", code):
                for t in targets:
                    info.use(t, mm.group(1) or name, "uses")


def name_or(member, alias):
    return alias if member == "new" else member


def attr_chain(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return list(reversed(parts))
    return None


def package_name(spec):
    parts = spec.split("/")
    return "/".join(parts[:2]) if spec.startswith("@") else parts[0]


def js_clause_names(clause):
    """'React, { useState as u, x }' -> [(React, default), (u, useState), (x, x)]."""
    out = []
    clause = clause.strip()
    if not clause:
        return out
    if clause.startswith("{"):
        inner = clause.strip("{} ")
        for part in inner.split(","):
            part = part.strip()
            if not part:
                continue
            part = re.sub(r"^type\s+", "", part)
            if ":" in part:  # const { a: b } = require(...)
                exported, _, local = part.partition(":")
            elif " as " in part:
                exported, _, local = part.partition(" as ")
            else:
                exported = local = part
            out.append((local.strip(), exported.strip()))
        return out
    m = re.match(r"\*\s+as\s+([\w$]+)", clause)
    if m:
        return [(m.group(1), "*")]
    head, _, rest = clause.partition(",")
    head = head.strip()
    if head:
        if re.match(r"^[\w$]+$", head):
            out.append((head, "default"))
    if rest.strip():
        out += js_clause_names(rest.strip())
    return out


# ------------------------------------------------------------------ writing

def short_list(items, limit=LIST_LIMIT):
    items = list(items)
    if len(items) <= limit:
        return ", ".join(items)
    return ", ".join(items[:limit]) + f", +{len(items) - limit} more"


def read_descriptions(map_path):
    """The hand-written 'what:' lines of an existing map, by file or folder."""
    found = {}
    if not map_path.is_file():
        return found
    current = None
    described = False
    for line in map_path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"^### (.+)$", line)
        if m:
            current = m.group(1).strip()
            continue
        if described and not line.startswith("## "):
            m = re.match(r"^- (.+?): (.+)$", line)
            if m:
                found[m.group(1).strip()] = m.group(2).strip()
            continue
        m = re.match(r"^- (.+?/) \(\d+ files?", line)
        if m:
            current = m.group(1)
            continue
        m = re.match(r"^\s*what:\s*(.+)$", line)
        if m and current:
            found[current] = m.group(1).strip()
            continue
        if line.startswith("## "):
            current = None
            described = line.strip() == DESCRIBED_HEADING
            continue
    return found


def by_folder(paths, limit=5):
    """'src/ui/ 4, src/ 2, +3 more folders': where a long list of files lives."""
    counts = {}
    for t in paths:
        counts[folder_of(t)] = counts.get(folder_of(t), 0) + 1
    groups = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    text = ", ".join(f"{k} {v}" for k, v in groups[:limit])
    if len(groups) > limit:
        text += f", +{len(groups) - limit} more folders"
    return text


def file_entry(proj, p, descriptions, full=False):
    """One file's lines. full (one file in focus) lists everything; otherwise long lists are cut."""
    info = proj.files[p]
    limit = 10 ** 9 if full else LIST_LIMIT
    lines = [f"### {p}"]
    if p in descriptions:
        lines.append(f"what: {descriptions[p]}")
    if info.defines:
        lines.append("defines: " + short_list(info.defines, limit))
    uses = []
    for t in sorted(info.uses):
        names = sorted(info.uses[t])
        kind = info.links.get(t)
        label = t if not names else f"{t} ({short_list(names, limit if full else 5)})"
        if kind in ("script", "scene", "style", "extends", "page") and not names:
            label = f"{t} [{kind}]"
        uses.append(label)
    if uses:
        lines.append("uses: " + "; ".join(uses[:limit])
                     + (f"; +{len(uses) - limit} more" if len(uses) > limit else ""))
    if info.external:
        lines.append("outside packages: " + short_list(sorted(info.external), limit))
    users = sorted(proj.used_by.get(p, ()))
    if len(users) > limit:
        # A long list of paths costs much and says little: count them by folder instead.
        lines.append(f"used by {len(users)} files, in: {by_folder(users)} (each one: --focus {p})")
    elif users:
        lines.append("used by: " + ", ".join(users))
    if info.notes:
        lines.append("signals: " + short_list(info.notes, 5) if info.lang.startswith("Godot")
                     else "note: " + short_list(info.notes, 3))
    return lines


def folder_of(p):
    parent = PurePosixPath(p).parent.as_posix()
    return "./" if parent == "." else parent + "/"


def clean_path(path):
    """Accept paths typed with backslashes or a leading ./ the same as plain ones."""
    path = path.replace("\\", "/").strip()
    while path.startswith("./"):
        path = path[2:]
    return path.strip("/")


def in_focus(p, focus):
    """The top folder is "" (typed as . or ./): only the files right in it."""
    if focus in ("", "."):
        return folder_of(p) == "./"
    return p == focus or p.startswith(focus + "/")


def top_folder(p, depth=1):
    parts = PurePosixPath(p).parts[:-1]
    return "/".join(parts[:depth]) + "/" if parts else "./"


def render(proj, max_lines=DEFAULT_MAX_LINES, focus=None, descriptions=None, stamp=None,
           max_chars=DEFAULT_MAX_CHARS):
    descriptions = descriptions or {}
    files = [p for p, i in proj.files.items() if not i.vendor]
    if focus is not None:
        focus = clean_path(focus)
        files = [p for p in files if in_focus(p, focus)]
    langs = {}
    for p in files:
        langs[proj.files[p].lang] = langs.get(proj.files[p].lang, 0) + 1
    vendor = {}
    for p, i in proj.files.items():
        if i.vendor:
            top = next(part for part in PurePosixPath(p).parts if part in VENDOR_DIRS)
            key = PurePosixPath(p).as_posix().split(top + "/")[0] + top + "/"
            vendor[key] = vendor.get(key, 0) + 1

    head = ["# Code map", "",
            "Made by plainflow's code_map.py. Rebuild it instead of editing it; only the `what:` lines are",
            "written by hand (a plain description of a file or folder) and they are kept on each rebuild.",
            ""]
    if stamp:
        head.append(f"Updated: {stamp}")
    head.append(f"Files read: {len(files)}"
                + (" (" + ", ".join(f"{k} {v}" for k, v in sorted(langs.items(), key=lambda kv: -kv[1])) + ")" if langs else ""))
    if focus is not None:
        head.append("Focus: " + (focus if focus in proj.files else (focus + "/" if focus else "top folder (./)")))
    if vendor:
        head.append("Third-party folders, not detailed: " + ", ".join(f"{k} ({v} files)" for k, v in sorted(vendor.items())))
    head.append("")
    if not files:
        head.append("No code files found in the languages this map reads"
                    " (GDScript and Godot scenes, JavaScript, TypeScript, HTML, CSS, Python, C#).")
        return "\n".join(head) + "\n"

    popular = sorted(files, key=lambda p: (-len(proj.used_by[p]), p))
    popular = [p for p in popular if proj.used_by[p]][:max(1, min(8, max_lines // 25))]
    body = []
    if popular:
        body.append("## Most used")
        for p in popular:
            body.append(f"- {p} (used by {len(proj.used_by[p])})")
        body.append("")

    folders = {}
    for p in files:
        folders.setdefault(folder_of(p), []).append(p)
    body.append("## Folders")
    # Folder lines (with their what: lines) get about a sixth of the map.
    room = max(2, min(FOLDER_LIMIT, max_lines // 6)) if focus is None else 10 ** 9
    char_room = max_chars // 4 if focus is None else 10 ** 9
    folder_lines = {}
    for f, members in folders.items():
        counts = {}
        for p in members:
            counts[proj.files[p].lang] = counts.get(proj.files[p].lang, 0) + 1
        talks = set()
        for p in members:
            for t in proj.files[p].uses:
                if folder_of(t) != f:
                    talks.add(folder_of(t))
        line = f"- {f} ({len(members)} file{'s' if len(members) != 1 else ''}: " \
               + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ")"
        if talks:
            line += " talks to: " + short_list(sorted(talks), 4)
        folder_lines[f] = [line] + ([f"  what: {descriptions[f]}"] if f in descriptions else [])
    shown, lines_used, chars_used = [], 0, 0
    for f in sorted(folders, key=lambda f: (f not in descriptions, -len(folders[f]), f)):
        cost = len(folder_lines[f])
        chars = sum(len(l) + 1 for l in folder_lines[f])
        more = len(shown) + 1 < len(folders)
        if shown and (lines_used + cost > room - (1 if more else 0) or chars_used + chars > char_room):
            break
        shown.append(f)
        lines_used += cost
        chars_used += chars
    hidden = [f for f in folders if f not in set(shown)]
    for f in sorted(shown):
        body += folder_lines[f]
    if hidden:
        body.append(f"- +{len(hidden)} more folders ({sum(len(folders[f]) for f in hidden)} files)")
    body.append("")

    # Files, most used first, until the size limit; the rest by folder.
    order = sorted(files, key=lambda p: (-len(proj.used_by[p]), -len(proj.files[p].uses), p))
    # Hand-written what: lines are never dropped: those of files and folders left out
    # of the detail go in a list at the end, which the size limit does not count.
    budget = max_lines - len(head) - len(body) - 4
    char_budget = max_chars - sum(len(l) + 1 for l in head + body) - 500  # room for the closing lines
    full = focus is not None and focus in proj.files
    chosen, used, chars_used = [], 0, 0
    for p in order:
        entry = file_entry(proj, p, descriptions, full)
        chars = sum(len(l) + 1 for l in entry) + 1
        if focus is None and (used + len(entry) + 1 > budget or chars_used + chars > char_budget):
            break
        chosen.append(p)
        used += len(entry) + 1
        chars_used += chars
    left = [p for p in files if p not in set(chosen)]
    body.append("## Files")
    for p in sorted(chosen):
        body += file_entry(proj, p, descriptions, full)
        body.append("")
    if left:
        # Count by top folder; when nearly all sit in one (as src/), go one level deeper.
        for depth in (1, 2, 3):
            per = {}
            for p in left:
                per[top_folder(p, depth)] = per.get(top_folder(p, depth), 0) + 1
            if max(per.values()) <= len(left) // 2:
                break
        groups = sorted(per.items(), key=lambda kv: (-kv[1], kv[0]))
        listed = ", ".join(f"{k} {v}" for k, v in groups[:8])
        if len(groups) > 8:
            listed += f", +{len(groups) - 8} more folders"
        body.append(f"Not detailed here, to keep the map short ({len(left)} files): {listed}.")
        body.append("See one folder in full with: python code_map.py --focus <folder>")
        body.append("")
    kept = [p for p in left if p in descriptions]
    kept += [f for f in hidden if f in descriptions]
    if kept:
        body.append(DESCRIBED_HEADING)
        body += [f"- {p}: {descriptions[p]}" for p in sorted(kept)]
        body.append("")
    return "\n".join(head + body).rstrip() + "\n"


def top_of(text, descriptions, proj):
    """The part of a map to read at the start of a conversation: everything before
    the file details, the hand-written descriptions of what is in the project now,
    and how to get the rest."""
    top = text.split("\n## Files")[0].rstrip()
    lines = [l for l in top.splitlines() if not l.startswith(("Made by plainflow", "written by hand (a plain"))]
    lines = [l for i, l in enumerate(lines) if l or (i and lines[i - 1])]  # no double blank lines
    code = [p for p, i in proj.files.items() if not i.vendor]
    folders = {folder_of(p) for p in code}
    described = []
    for k, v in sorted(descriptions.items()):
        if k in proj.files and not proj.files[k].vendor:
            described.append(f"- {k}: {v}")
        elif k in folders and f"- {k} (" not in top:  # a folder whose line didn't fit above
            described.append(f"- {k}: {v}")
    if described:
        lines += ["", "## What files and folders do"] + described
    if code:
        lines += ["", "Each file's detail (what it defines, uses and is used by): "
                  "python code_map.py --focus <file or folder>, or its entry in plainflow/MAP.md."]
    return "\n".join(lines) + "\n"


def without_stamp(text):
    return "\n".join(l for l in text.splitlines() if not l.startswith("Updated: "))


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except (OSError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Write a short map of a project's code to plainflow/MAP.md.")
    ap.add_argument("folder", nargs="?", default=".", help="project folder (default: here)")
    ap.add_argument("--out", default=MAP_FILE, help="where to write, relative to the folder")
    ap.add_argument("--check", action="store_true", help="exit 1 if the map is out of date; write nothing")
    ap.add_argument("--focus", help="print the full map of one folder instead of writing")
    ap.add_argument("--print", action="store_true", dest="show",
                    help="print the whole map instead of writing it")
    ap.add_argument("--top", action="store_true",
                    help="after writing (or with --print, instead of writing), print only the map's top part")
    ap.add_argument("--max-lines", type=int, default=DEFAULT_MAX_LINES, help="size limit of the map, in lines")
    ap.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS,
                    help="size limit of the map, in characters (about 4 per token)")
    args = ap.parse_args(argv)

    proj = Project(args.folder)
    if not proj.root.is_dir():
        print(f"Folder not found: {args.folder}")
        return 2
    proj.build()
    out = proj.root / args.out
    descriptions = read_descriptions(out)
    if args.focus:
        focus = clean_path(args.focus)
        if not any(in_focus(p, focus) for p, i in proj.files.items() if not i.vendor):
            print(f"No code files found in {args.focus}. Check the folder name; it is read from the project folder.")
            return 2
        print(render(proj, args.max_lines, focus=focus, descriptions=descriptions,
                     max_chars=args.max_chars), end="")
        return 0
    text = render(proj, args.max_lines, descriptions=descriptions,
                  stamp=datetime.now().strftime("%Y-%m-%d %H:%M"), max_chars=args.max_chars)
    if args.show:
        print(top_of(text, descriptions, proj) if args.top else text, end="")
        return 0
    old = out.read_text(encoding="utf-8", errors="replace") if out.is_file() else None
    same = old is not None and without_stamp(old) == without_stamp(text)
    if args.check:
        if same:
            print("The code map is up to date.")
            return 0
        print(f"The code map is out of date: run code_map.py to rebuild {args.out}.")
        return 1
    if same:
        print(f"{args.out} is already up to date; nothing changed.")
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        print(f"Wrote {args.out}: {len(proj.files)} files, {text.count(chr(10))} lines.")
    if args.top:
        print("\n" + top_of(text, descriptions, proj), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
