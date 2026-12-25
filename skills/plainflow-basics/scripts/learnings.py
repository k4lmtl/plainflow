#!/usr/bin/env python3
"""plainflow learnings: decisions kept next to the code, and a check before each save.

A learning is one Markdown file in .trail/learnings/, in the format that
Trail-Code (https://github.com/trailhq/Trail-Code, MIT) uses, so either tool
can read the other's files:

  ---
  title: "Scores are kept in whole numbers"
  author: Ana
  date: 2026-12-18
  id: l-1a2b3c4d
  kind: decision            (guardrail = always follow)
  status: active
  touches:
    - src/score.gd
  ---

  ## Decided
  ## Tried and ruled out
  ## Watch out

Usage, from the project folder:
  python learnings.py save --title "..." --touches a.gd b.gd [--always-follow] < text.md
  python learnings.py list       the learnings, "always follow" ones first
  python learnings.py check      the learnings that the unsaved changes touch
                                 (exit 1 when there are any: read them first)
Only Python's standard library is used; nothing leaves the computer.
"""
import argparse
import hashlib
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

FOLDER = ".trail/learnings"
SECTIONS = ["Decided", "Tried and ruled out", "Watch out"]
LIST_LIMIT = 40


def git(root, *args):
    try:
        res = subprocess.run(["git", *args], cwd=root, capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    if res.returncode != 0:
        return None
    return res.stdout.decode("utf-8", "replace")


def clean_path(path):
    """Accept paths typed with backslashes, quotes or a leading ./ the same as plain ones."""
    path = path.strip().strip('"').strip("'").replace("\\", "/")
    while path.startswith("./"):
        path = path[2:]
    return path


def unquote(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        inner = value[1:-1]
        return inner.replace('\\"', '"').replace("\\\\", "\\") if value[0] == '"' else inner.replace("''", "'")
    return value


def slug(text, limit=48):
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")
    return (s[:limit].rstrip("-") or "learning")


def quote(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def read_learning(path):
    text = path.read_text(encoding="utf-8", errors="replace").lstrip("\ufeff")
    note = {"path": path, "title": path.stem, "author": "", "date": "", "id": "",
            "kind": "", "status": "active", "replaces": "", "touches": [], "body": text}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            front = text[3:end]
            note["body"] = text[end + 4:].lstrip("\n")
            key = None
            for line in front.splitlines():
                m = re.match(r"^\s*-\s+(.+)$", line)
                if m and key == "touches":
                    note["touches"].append(clean_path(m.group(1)))
                    continue
                m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
                if m:
                    key, value = m.group(1), m.group(2).strip()
                    value = unquote(value)
                    if key in note and key != "touches":
                        note[key] = value
                    elif key == "touches" and value.startswith("["):
                        note["touches"] = [clean_path(v) for v in value.strip("[]").split(",") if v.strip()]
    if not note["id"]:
        note["id"] = "l-" + hashlib.sha1(path.name.encode()).hexdigest()[:6]
    return note


def always_follow(note):
    return note["kind"] == "guardrail"


def replaces(new, old):
    """Whether one learning takes the place of another.

    Older versions gave the same id to learnings with the same title and day. Those
    are told apart by file name (scores.md, scores-2.md, ...): only a later file replaces.
    """
    if not new["replaces"] or new["replaces"] != old["id"]:
        return False
    order = [(len(n["path"].name), n["path"].name) for n in (old, new)]
    return new["id"] != old["id"] or order[0] < order[1]


def live_learnings(root):
    folder = Path(root) / FOLDER
    if not folder.is_dir():
        return []
    notes = [read_learning(p) for p in sorted(folder.glob("*.md"))]
    return [n for n in notes if n["status"] in ("", "active") and not any(replaces(m, n) for m in notes)]


def section_lead(body, heading):
    m = re.search(r"^##\s+" + re.escape(heading) + r"\s*$(.*?)(?=^##\s|\Z)", body, re.M | re.S)
    if not m:
        return ""
    for line in m.group(1).splitlines():
        line = line.strip().lstrip("-* ").strip()
        if line:
            return line if len(line) <= 160 else line[:157] + "..."
    return ""


def describe(note, root):
    who = f" · {note['author']}" if note["author"] else ""
    mark = "[always follow] " if always_follow(note) else ""
    lines = [f"- {mark}{note['title']} ({note['date']}{who}) · {note['path'].name}"]
    if note["touches"]:
        lines.append("  touches: " + ", ".join(note["touches"]))
    gone = [t for t in note["touches"] if not (Path(root) / t.split("#")[0]).exists()]
    if gone:
        lines.append("  may be stale, these are gone: " + ", ".join(gone))
    for s in SECTIONS:
        lead = section_lead(note["body"], s)
        if lead:
            lines.append(f"  {s}: {lead}")
    return lines


# ------------------------------------------------------------------ commands

def cmd_save(args):
    root = Path(args.folder).resolve()
    body = sys.stdin.read() if args.body_file in (None, "-") else Path(args.body_file).read_text(encoding="utf-8")
    body = body.lstrip("\ufeff").strip()
    if not re.search(r"^##\s+Decided\s*$", body, re.M):
        print('The text needs a "## Decided" section (and, when they apply, "## Tried and ruled out" and "## Watch out").')
        return 2
    title = " ".join(args.title.split())
    if not title:
        print("The title is empty.")
        return 2
    author = args.author or (git(root, "config", "user.name") or "").strip() or "plainflow"
    today = args.date or date.today().isoformat()
    folder = root / FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    taken = {read_learning(p)["id"] for p in folder.glob("*.md")} | {args.replaces}
    seed = f"{title}|{today}|{author}"
    ident, n = "", 1
    while not ident or ident in taken:  # the same title on the same day still gets its own id
        ident = "l-" + hashlib.sha1((seed if n == 1 else f"{seed}|{n}").encode()).hexdigest()[:8]
        n += 1
    name = f"{today}-{slug(title)}.md"
    n = 2
    while (folder / name).exists():
        name = f"{today}-{slug(title)}-{n}.md"
        n += 1
    touches = [clean_path(t) for t in (args.touches or []) if clean_path(t)]
    front = ["---", f"title: {quote(title)}", f"author: {quote(author)}", f"date: {today}",
             f"id: {ident}", f"kind: {'guardrail' if args.always_follow else 'decision'}",
             "status: active"]
    if args.replaces:
        front.append(f"replaces: {args.replaces}")
    if touches:
        front.append("touches:")
        front += [f"  - {t}" for t in touches]
    front.append("---")
    # open() keeps one kind of line ending on every Python 3 (the newline option of write_text needs 3.10).
    with open(folder / name, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(front) + "\n\n" + body + "\n")
    missing = [t for t in touches if not (root / t.split("#")[0]).exists()]
    print(f"Saved {FOLDER}/{name} (id {ident}).")
    if missing:
        print("Note: these touches don't exist yet: " + ", ".join(missing))
    return 0


def cmd_list(args):
    root = Path(args.folder).resolve()
    notes = live_learnings(root)
    if not notes:
        print("No learnings saved yet.")
        return 0
    firm = [n for n in notes if always_follow(n)]
    rest = sorted((n for n in notes if not always_follow(n)), key=lambda n: n["date"], reverse=True)
    shown = firm + rest[:max(0, LIST_LIMIT - len(firm))]
    print(f"{len(notes)} learning(s) in {FOLDER}/ ({len(firm)} always follow).")
    for n in shown:
        print("\n".join(describe(n, root)))
    if len(shown) < len(notes):
        print(f"+{len(notes) - len(shown)} older ones in {FOLDER}/.")
    return 0


DIFF = ["diff", "--name-only", "-z", "--no-renames", "--relative"]


def in_history(root):
    return git(root, "rev-parse", "--is-inside-work-tree") is not None


def changed_files(root, base=None):
    """Changed paths, relative to the project folder even when it sits inside a bigger save history.

    -z keeps names with accents or spaces exactly as they are, and --no-renames
    counts a moved file under both its old and its new name.
    """
    names = set()
    outputs = [git(root, *DIFF, "HEAD"),
               git(root, *DIFF, "--cached"),
               git(root, "ls-files", "-z", "--others", "--exclude-standard")]
    if outputs[0] is None:  # no saves yet: everything counts as changed
        outputs[0] = git(root, "ls-files", "-z", "--cached")
    if base:
        outputs.append(git(root, *DIFF, f"{base}...HEAD"))
    for out in outputs:
        if out:
            names.update(n for n in out.split("\0") if n)
    return {n for n in names if not n.startswith(FOLDER + "/")}


def changed_text(root, path, base=None):
    out = git(root, "diff", "-U0", "--no-renames", "HEAD", "--", path) or ""
    if base:
        out += git(root, "diff", "-U0", "--no-renames", f"{base}...HEAD", "--", path) or ""
    if out:
        # Changed lines, plus the name of the function each change sits in
        # (git writes it after the second @@ of each hunk header).
        keep = []
        for l in out.splitlines():
            if l.startswith("@@"):
                keep.append(l.split("@@")[-1])
            elif l[:1] in "+-" and not l.startswith(("+++", "---")):
                keep.append(l)
        return "\n".join(keep)
    full = Path(root) / path  # a new file: all of it is the change
    return full.read_text(encoding="utf-8", errors="replace") if full.is_file() else ""


def touched_by(note, changed, root, base):
    hits = []
    for t in note["touches"]:
        path, _, symbol = t.partition("#")
        path = path.rstrip("/")
        for c in sorted(changed):
            if c == path or c.startswith(path + "/"):
                if symbol and not re.search(r"\b" + re.escape(symbol) + r"\b", changed_text(root, c, base)):
                    continue
                hits.append(c)
    return sorted(set(hits))


def cmd_check(args):
    root = Path(args.folder).resolve()
    notes = live_learnings(root)
    if args.files:
        changed = {clean_path(f) for f in args.files if clean_path(f)}
    elif not in_history(root):
        if args.base:
            print(f"Save or branch not found: {args.base} (this folder has no save history)")
            return 2
        # No save history, so there is no way to see what changed: show them all.
        if not notes:
            print("No learnings saved yet.")
            return 0
        print("This folder has no save history yet, so the changes can't be told apart. "
              "Read every learning below before saving.")
        for n in sorted(notes, key=lambda n: not always_follow(n)):
            print("\n".join(describe(n, root)))
        return 1
    else:
        if args.base and git(root, "rev-parse", "--verify", "--quiet", args.base + "^{commit}") is None:
            print(f"Save or branch not found: {args.base}")
            return 2
        changed = changed_files(root, args.base)
    if not changed:
        print("No unsaved changes to check.")
        return 0
    hits = []
    for n in notes:
        files = touched_by(n, changed, root, args.base)
        if files:
            hits.append((n, files))
    print(f"Checked {len(changed)} changed file(s) against {len(notes)} learning(s).")
    if not hits:
        print("No learning concerns these changes.")
        return 0
    hits.sort(key=lambda h: not always_follow(h[0]))
    print("Read these before saving. If the change goes against one, stop and tell the person which, "
          "who decided it and when, and ask.")
    for n, files in hits:
        if always_follow(n):
            print("ALWAYS FOLLOW: never go against this one without the person's yes.")
        print("\n".join(describe(n, root)))
        print("  changed here: " + ", ".join(files))
    return 1


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except (OSError, ValueError):
            pass
    if hasattr(sys.stdin, "reconfigure"):
        try:
            sys.stdin.reconfigure(encoding="utf-8")
        except (OSError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Keep decisions next to the code and check changes against them.")
    ap.add_argument("--folder", default=".", help="project folder (default: here)")
    sub = ap.add_subparsers(dest="command", required=True)
    s = sub.add_parser("save", help="save a learning; its text comes on standard input")
    s.add_argument("--title", required=True)
    s.add_argument("--touches", nargs="*", help="files (or file#Name) the learning is about")
    s.add_argument("--always-follow", action="store_true", help="only when the person says so")
    s.add_argument("--replaces", help="id of an older learning this one replaces")
    s.add_argument("--author")
    s.add_argument("--date", help=argparse.SUPPRESS)
    s.add_argument("--body-file", help="read the text from this file instead of standard input")
    sub.add_parser("list", help="show the learnings, always-follow ones first")
    c = sub.add_parser("check", help="show the learnings the unsaved changes touch")
    c.add_argument("--base", help="also count changes since this save or branch")
    c.add_argument("--files", nargs="*", help="check these files instead of the unsaved changes")
    args = ap.parse_args(argv)
    return {"save": cmd_save, "list": cmd_list, "check": cmd_check}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
