"""Proves that code_map.py finds the right links in small projects with known answers.

Run from plainflow's root:  python -m unittest discover -s tests
"""
import importlib.util
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "skills" / "plainflow-basics" / "scripts"
FIXTURES = HERE / "fixtures"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


code_map = load("code_map")


def copy_fixture(name):
    """A copy outside any save history, so the folder walk is what reads it."""
    tmp = Path(tempfile.mkdtemp(prefix="pf-map-"))
    shutil.copytree(FIXTURES / name, tmp / name)
    return tmp / name


def build(name):
    folder = copy_fixture(name)
    proj = code_map.Project(folder)
    proj.build()
    return proj


def uses(proj, path):
    return {t: set(n) for t, n in proj.files[path].uses.items()}


class GodotMap(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = build("godot")

    def test_autoload_and_preload_calls(self):
        self.assertEqual(uses(self.p, "player/player.gd"), {
            "autoload/game.gd": {"add_score"},
            "weapons/bullet.gd": {"Bullet"},
        })

    def test_comments_and_strings_do_not_count(self):
        self.assertNotIn("enemies/enemy.gd", self.p.files["player/player.gd"].uses)

    def test_class_name_extends_and_members(self):
        self.assertEqual(uses(self.p, "enemies/enemy.gd"), {
            "player/player.gd": {"extends", "SPEED"},
            "autoload/game.gd": {"reset"},
            "addons/fancy/fancy.gd": {"sparkle"},
        })

    def test_scene_links_and_signal_connection(self):
        self.assertEqual(uses(self.p, "main.tscn"), {
            "player/player.gd": {"_on_hurtbox_entered"},
            "weapons/bullet.tscn": set(),
        })
        self.assertIn("Hurtbox.area_entered -> _on_hurtbox_entered", self.p.files["main.tscn"].notes)

    def test_godot_3_scene_format(self):
        self.assertEqual(uses(self.p, "weapons/bullet.tscn"), {"weapons/bullet.gd": set()})

    def test_definitions(self):
        self.assertEqual(self.p.files["autoload/game.gd"].defines,
                         ["Game (autoload, reachable from every script)", "add_score", "reset", "signal score_changed"])
        self.assertIn("Player (class)", self.p.files["player/player.gd"].defines)

    def test_used_by(self):
        self.assertEqual(self.p.used_by["player/player.gd"], {"enemies/enemy.gd", "main.tscn"})

    def test_resource_without_code_is_left_out(self):
        self.assertNotIn("theme.tres", self.p.files)

    def test_third_party_folder_is_not_detailed(self):
        text = code_map.render(self.p)
        self.assertNotIn("### addons/fancy/fancy.gd", text)
        self.assertIn("Third-party folders, not detailed: addons/ (1 files)", text)
        self.assertIn("### enemies/enemy.gd", text)


class WebMap(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = build("web")

    def test_imports_with_names(self):
        self.assertEqual(uses(self.p, "src/main.js"), {
            "src/math.js": {"sum"},
            "src/ui.jsx": {"Ui"},
            "src/store.ts": {"save"},
        })
        self.assertEqual(self.p.files["src/main.js"].external, {"canvas-confetti"})

    def test_page_links_scripts_styles_and_inline_calls(self):
        self.assertEqual(uses(self.p, "index.html"), {
            "css/style.css": set(),
            "src/main.js": set(),
            "legacy/helpers.js": set(),
            "legacy/game.js": {"startGame"},
            "about.html": set(),
        })
        self.assertEqual(self.p.files["index.html"].external, {"cdn.example.com"})

    def test_plain_scripts_share_functions(self):
        self.assertEqual(uses(self.p, "legacy/game.js"), {"legacy/helpers.js": {"clamp"}})

    def test_css_import(self):
        self.assertEqual(uses(self.p, "css/style.css"), {"css/base.css": set()})

    def test_definitions(self):
        self.assertEqual(self.p.files["src/math.js"].defines, ["sum", "unused"])
        self.assertEqual(self.p.files["src/ui.jsx"].defines, ["Ui (class)"])


class PythonMap(unittest.TestCase):
    def test_imports_and_calls(self):
        p = build("python")
        self.assertEqual(uses(p, "app/main.py"), {
            "app/helpers.py": {"greet"},
            "app/models.py": {"make_user"},
            "app/db.py": {"connect"},
        })
        self.assertEqual(p.files["app/main.py"].external, {"os"})
        self.assertEqual(p.files["app/models.py"].defines, ["User (class)", "make_user"])


class CSharpMap(unittest.TestCase):
    def test_classes_and_members(self):
        p = build("csharp")
        self.assertEqual(uses(p, "Scripts/Player.cs"), {
            "Scripts/Health.cs": {"Health"},
            "Scripts/Inventory.cs": {"Add"},
        })


class MapFile(unittest.TestCase):
    def test_writes_map_and_keeps_descriptions(self):
        folder = copy_fixture("web")
        self.assertEqual(code_map.main([str(folder)]), 0)
        map_file = folder / "plainflow" / "MAP.md"
        text = map_file.read_text(encoding="utf-8")
        self.assertIn("### src/main.js", text)
        self.assertIn("uses: src/math.js (sum); src/store.ts (save); src/ui.jsx (Ui)", text)
        text = text.replace("### src/math.js\n", "### src/math.js\nwhat: contas do jogo\n")
        lines = text.splitlines()
        i = next(n for n, l in enumerate(lines) if l.startswith("- legacy/ ("))
        lines.insert(i + 1, "  what: scripts antigos")
        map_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        (folder / "src" / "store.ts").unlink()
        self.assertEqual(code_map.main([str(folder)]), 0)
        text = map_file.read_text(encoding="utf-8")
        self.assertIn("### src/math.js\nwhat: contas do jogo\n", text)
        self.assertIn("  what: scripts antigos", text)
        self.assertNotIn("src/store.ts", text)

    def test_check_says_when_out_of_date(self):
        folder = copy_fixture("python")
        code_map.main([str(folder)])
        self.assertEqual(code_map.main([str(folder), "--check"]), 0)
        (folder / "app" / "extra.py").write_text("from app.db import connect\nconnect()\n", encoding="utf-8")
        self.assertEqual(code_map.main([str(folder), "--check"]), 1)

    def test_big_project_stays_within_the_limit(self):
        folder = Path(tempfile.mkdtemp(prefix="pf-big-"))
        for i in range(200):
            sub = folder / f"part{i // 20}"
            sub.mkdir(exist_ok=True)
            prev = f"../part{(i - 1) // 20}/f{i - 1}.js" if i else None
            body = f"import {{ f{i - 1} }} from '{prev}';\n" if prev else ""
            body += f"export function f{i}() {{ return {'f%d()' % (i - 1) if prev else 0}; }}\n"
            (sub / f"f{i}.js").write_text(body, encoding="utf-8")
        proj = code_map.Project(folder)
        proj.build()
        text = code_map.render(proj, max_lines=80)
        self.assertLessEqual(len(text.splitlines()), 80)
        self.assertIn("Not detailed here, to keep the map short", text)
        focus = code_map.render(proj, max_lines=80, focus="part3")
        self.assertIn("### part3/f60.js", focus)
        self.assertIn("### part3/f79.js", focus)
        self.assertNotIn("### part4/", focus)

    def test_saved_project_skips_ignored_files(self):
        folder = copy_fixture("python")
        subprocess.run(["git", "init", "-q"], cwd=folder, check=True)
        (folder / ".gitignore").write_text("app/db.py\n", encoding="utf-8")
        proj = code_map.Project(folder)
        proj.build()
        self.assertNotIn("app/db.py", proj.files)
        self.assertIn("app/main.py", proj.files)

    def test_empty_folder(self):
        folder = Path(tempfile.mkdtemp(prefix="pf-empty-"))
        self.assertEqual(code_map.main([str(folder)]), 0)
        self.assertIn("No code files found", (folder / "plainflow" / "MAP.md").read_text(encoding="utf-8"))


def make(files):
    """A small project written on the spot: {path: text}."""
    folder = Path(tempfile.mkdtemp(prefix="pf-odd-"))
    for path, text in files.items():
        full = folder / path
        full.parent.mkdir(parents=True, exist_ok=True)
        full.write_text(text, encoding="utf-8")
    proj = code_map.Project(folder)
    proj.build()
    return folder, proj


def quiet(argv):
    import contextlib
    import io
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = code_map.main(argv)
    return code, out.getvalue()


class OddCases(unittest.TestCase):
    """Fixes from the fresh-eyes review, each with a case that used to go wrong."""

    def test_page_with_inline_script_calls_a_shared_function(self):
        _, p = make({
            "index.html": "<script src='util.js'></script>\n<script>\n  boot();\n</script>\n",
            "util.js": "function boot() {}\n",
        })
        self.assertEqual(uses(p, "index.html"), {"util.js": {"boot"}})

    def test_gdscript_saved_with_a_bom(self):
        _, p = make({
            "project.godot": "[application]\n",
            "hero.gd": "\ufeffclass_name Hero\nfunc jump():\n\tpass\n",
            "level.gd": "func _ready():\n\tHero.new()\n",
        })
        self.assertIn("Hero (class)", p.files["hero.gd"].defines)
        self.assertEqual(uses(p, "level.gd"), {"hero.gd": {"Hero"}})

    def test_godot_paths_with_spaces_and_root_signal(self):
        _, p = make({
            "project.godot": "[application]\n",
            "boss fight/boss.gd": "func hit():\n\tpass\n",
            "boss fight/arena.tscn": ('[gd_scene load_steps=2 format=3]\n\n'
                                      '[ext_resource type="Script" path="res://boss fight/boss.gd" id="1_a"]\n\n'
                                      '[node name="Arena" type="Node2D"]\nscript = ExtResource("1_a")\n\n'
                                      '[connection signal="ready" from="." to="." method="hit"]\n'),
        })
        self.assertIn("boss fight/boss.gd", uses(p, "boss fight/arena.tscn"))
        self.assertIn("(root).ready -> hit", p.files["boss fight/arena.tscn"].notes)

    def test_slash_inside_a_regular_expression_does_not_hide_code(self):
        _, p = make({
            "a.js": "import { b } from './b.js';\nconst re = /`/;\nconst q = /\"/g;\nexport function a() { return b(); }\n",
            "b.js": "export function b() { return 4 / 2 / 1; }\n",
        })
        self.assertEqual(uses(p, "a.js"), {"b.js": {"b"}})
        self.assertEqual(p.files["b.js"].defines, ["b"])

    def test_import_shortcut_and_re_export(self):
        _, p = make({
            "tsconfig.json": ('{\n  // shortcuts\n  "compilerOptions": {\n    "baseUrl": ".",\n'
                              '    "paths": { "@/*": ["src/*"], },\n  },\n}\n'),
            "src/app.ts": "import { add } from '@/lib/index';\nadd(1);\n",
            "src/lib/index.ts": "export { add } from './math';\n",
            "src/lib/math.ts": "export function add(x: number) { return x; }\n",
        })
        self.assertEqual(uses(p, "src/app.ts"), {"src/lib/index.ts": {"add"}})
        self.assertEqual(uses(p, "src/lib/index.ts"), {"src/lib/math.ts": {"add"}})
        self.assertEqual(p.files["src/app.ts"].external, set())

    def test_folder_names_skipped_only_at_the_top(self):
        _, p = make({
            "build/out.js": "export function x() {}\n",
            "src/build/make.js": "export function make() {}\n",
            "src/main.js": "import { make } from './build/make.js';\nmake();\n",
        })
        self.assertNotIn("build/out.js", p.files)
        self.assertEqual(uses(p, "src/main.js"), {"src/build/make.js": {"make"}})

    def test_many_folders_stay_within_the_limit(self):
        files = {f"area{i}/part{j}/f.js": "export function f() {}\n" for i in range(30) for j in range(10)}
        _, p = make(files)
        text = code_map.render(p, max_lines=60)
        self.assertLessEqual(len(text.splitlines()), 60, text)
        self.assertIn("more folders", text)

    def test_descriptions_survive_when_a_file_leaves_the_detail(self):
        files = {f"part{i}/f{i}.js": "export function f() {}\n" for i in range(40)}
        folder, p = make(files)
        code_map.main([str(folder), "--max-lines", "300"])
        map_file = folder / "plainflow" / "MAP.md"
        text = map_file.read_text(encoding="utf-8").replace("### part7/f7.js\n", "### part7/f7.js\nwhat: a sétima parte\n")
        map_file.write_text(text, encoding="utf-8")
        quiet([str(folder), "--max-lines", "40"])
        text = map_file.read_text(encoding="utf-8")
        self.assertIn("- part7/f7.js: a sétima parte", text)
        quiet([str(folder), "--max-lines", "300"])
        self.assertIn("### part7/f7.js\nwhat: a sétima parte\n", map_file.read_text(encoding="utf-8"))

    def test_print_writes_nothing(self):
        folder = copy_fixture("python")
        code, out = quiet([str(folder), "--print"])
        self.assertEqual(code, 0)
        self.assertIn("### app/main.py", out)
        self.assertFalse((folder / "plainflow").exists())

    def test_focus_accepts_windows_paths_and_says_when_empty(self):
        folder = copy_fixture("python")
        code, out = quiet([str(folder), "--focus", ".\\app\\"])
        self.assertEqual(code, 0)
        self.assertIn("### app/main.py", out)
        code, out = quiet([str(folder), "--focus", "nowhere"])
        self.assertEqual(code, 2)
        self.assertIn("No code files found in nowhere", out)

    def test_unchanged_map_is_not_rewritten_for_the_date_alone(self):
        folder = copy_fixture("python")
        quiet([str(folder)])
        map_file = folder / "plainflow" / "MAP.md"
        text = map_file.read_text(encoding="utf-8")
        old = text.replace(next(l for l in text.splitlines() if l.startswith("Updated: ")), "Updated: 2000-01-01 00:00")
        map_file.write_text(old, encoding="utf-8")
        code, out = quiet([str(folder)])
        self.assertIn("already up to date", out)
        self.assertIn("Updated: 2000-01-01 00:00", map_file.read_text(encoding="utf-8"))


class SecondReview(unittest.TestCase):
    """Fixes from the second fresh-eyes review."""

    def test_nested_generated_folders_are_skipped(self):
        _, p = make({
            "backend/venv/pyvenv.cfg": "home = /usr\n",
            "backend/venv/lib/site/api.py": "def get():\n    pass\n",
            "backend/app.py": "def run():\n    pass\n",
            "App/obj/Debug/App.AssemblyInfo.cs": "class Info {}\n",
            "App/bin/Debug/Gen.cs": "class Gen {}\n",
            "App/Program.cs": "class Program {}\n",
            "game/Assets/Hero.cs": "class Hero {}\n",
            "game/ProjectSettings/x.txt": "",
            "game/Library/PackageCache/Pkg.cs": "class Pkg {}\n",
            "web/package.json": "{}\n",
            "web/dist/app.js": "export function a() {}\n",
            "levels/build/maker.gd": "func make():\n\tpass\n",
        })
        self.assertEqual(sorted(p.files), ["App/Program.cs", "backend/app.py", "game/Assets/Hero.cs",
                                           "levels/build/maker.gd"])

    def test_size_limit_holds_with_many_descriptions(self):
        files = {f"area{i}/part{j}/f.js": "export function f() {}\n" for i in range(18) for j in range(10)}
        folder, p = make(files)
        descriptions = {f"area{i}/part{j}/f.js": "texto" for i in range(18) for j in range(0, 10, 4)}
        for limit in (20, 60, 300):
            text = code_map.render(p, max_lines=limit, descriptions=descriptions)
            kept = text.split(code_map.DESCRIBED_HEADING)[-1].count(": texto") if code_map.DESCRIBED_HEADING in text else 0
            # Only the list of hand-written lines kept at the end may go past the limit.
            extra = kept + 2 if kept else 0
            self.assertLessEqual(len(text.splitlines()), limit + extra, text)
            for path in descriptions:
                self.assertIn(path, text)
        self.assertIn("### ", code_map.render(p, max_lines=60, descriptions=descriptions))
        text = code_map.render(p, max_lines=20)
        self.assertLessEqual(len(text.splitlines()), 20, text)

    def test_described_line_that_looks_like_a_folder_is_kept(self):
        folder = Path(tempfile.mkdtemp(prefix="pf-desc-"))
        (folder / "plainflow").mkdir()
        (folder / "plainflow" / "MAP.md").write_text(
            "# Code map\n\n## Described, not detailed\n- a.py: moved to lib/ (2 files)\n", encoding="utf-8")
        found = code_map.read_descriptions(folder / "plainflow" / "MAP.md")
        self.assertEqual(found, {"a.py": "moved to lib/ (2 files)"})

    def test_regular_expression_after_an_arrow(self):
        _, p = make({
            "a.js": "import { alpha } from './b.js';\nconst isQ = c => /`/.test(c); alpha(); const t = `x`;\n",
            "b.js": "export function alpha() {}\n",
        })
        self.assertEqual(uses(p, "a.js"), {"b.js": {"alpha"}})

    def test_missing_file_behind_a_shortcut_is_not_a_package(self):
        _, p = make({
            "jsconfig.json": '{"compilerOptions": {"paths": {"@/*": ["./src/*"]}}}\n',
            "src/a.js": "import x from '@/missing';\n",
        })
        self.assertEqual(p.files["src/a.js"].external, set())

    def test_focus_on_the_top_folder_and_on_a_file(self):
        folder, _ = make({"main.js": "export function m() {}\n", "src/b.js": "export function b() {}\n"})
        code, out = quiet([str(folder), "--focus", "./"])
        self.assertEqual(code, 0, out)
        self.assertIn("### main.js", out)
        self.assertNotIn("### src/b.js", out)
        code, out = quiet([str(folder), "--focus", "src/b.js"])
        self.assertIn("Focus: src/b.js\n", out)


def big_game():
    """A game shaped like a big Godot project: one autoload used everywhere, long folder names."""
    files = {"src/autoload/global_state.gd": "extends Node\nvar current_level := 0\nfunc save_progress():\n\tpass\n"}
    for i in range(12):
        for j in range(25):
            name = f"src/user_interface/area_number_{i}/very_long_component_name_{j}.gd"
            files[name] = f"extends Node\nfunc show_{j}():\n\tGlobalState.save_progress()\n"
    files["project.godot"] = '[autoload]\nGlobalState="*res://src/autoload/global_state.gd"\n'
    return make(files)


class MapSize(unittest.TestCase):
    """The map stays short in a big project, so it costs less to read than the code it maps."""

    def test_big_project_stays_within_the_character_limit(self):
        folder, p = big_game()
        text = code_map.render(p)
        self.assertLessEqual(len(text), code_map.DEFAULT_MAX_CHARS, len(text))
        self.assertIn("## Most used", text)
        self.assertLessEqual(len(code_map.render(p, max_chars=4000)), 4000)
        code, out = quiet([str(folder), "--print", "--max-chars", "3000"])
        self.assertEqual(code, 0)
        self.assertLessEqual(len(out), 3000)

    def test_long_used_by_list_is_counted_by_folder(self):
        folder, p = big_game()
        text = code_map.render(p)
        self.assertIn("used by 300 files, in: src/user_interface/area_number_0/ 25", text)
        self.assertIn("(each one: --focus src/autoload/global_state.gd)", text)
        self.assertNotIn("very_long_component_name_3.gd, ", text.split("### src/autoload/global_state.gd")[1].split("###")[0])

    def test_focus_on_one_file_lists_every_user(self):
        folder, _ = big_game()
        code, out = quiet([str(folder), "--focus", "src/autoload/global_state.gd"])
        self.assertEqual(code, 0, out)
        line = next(l for l in out.splitlines() if l.startswith("used by"))
        self.assertEqual(line.count("very_long_component_name_"), 300)

    def test_files_left_out_are_counted_below_a_folder_that_holds_them_all(self):
        _, p = big_game()
        text = code_map.render(p)
        left = next(l for l in text.splitlines() if l.startswith("Not detailed here"))
        self.assertIn("src/user_interface/area_number_", left)
        self.assertNotIn(": src/ ", left)

    def test_top_part_for_the_start_of_a_conversation(self):
        folder, _ = big_game()
        code, out = quiet([str(folder), "--top"])
        self.assertEqual(code, 0, out)
        self.assertTrue((folder / "plainflow" / "MAP.md").is_file())
        self.assertIn("## Most used", out)
        self.assertIn("## Folders", out)
        self.assertNotIn("### src/", out)
        self.assertIn("--focus <file or folder>", out)
        self.assertNotIn("\n\n\n", out)
        whole = (folder / "plainflow" / "MAP.md").read_text(encoding="utf-8")
        self.assertLess(len(out), len(whole) / 2)
        # A hand-written description of a file is still read at the start.
        (folder / "plainflow" / "MAP.md").write_text(
            whole.replace("### src/autoload/global_state.gd\n", "### src/autoload/global_state.gd\nwhat: guarda o progresso\n"),
            encoding="utf-8")
        code, out = quiet([str(folder), "--top"])
        self.assertIn("- src/autoload/global_state.gd: guarda o progresso", out)

    def test_top_with_print_writes_nothing(self):
        folder, _ = big_game()
        code, out = quiet([str(folder), "--print", "--top"])
        self.assertEqual(code, 0)
        self.assertIn("## Most used", out)
        self.assertFalse((folder / "plainflow").exists())

    def test_top_drops_descriptions_of_deleted_files(self):
        folder, _ = make({"a.py": "def main():\n    pass\n", "b.py": "import a\n"})
        quiet([str(folder)])
        map_file = folder / "plainflow" / "MAP.md"
        map_file.write_text(map_file.read_text(encoding="utf-8").replace("### a.py\n", "### a.py\nwhat: arquivo principal\n"),
                            encoding="utf-8")
        code, out = quiet([str(folder), "--top"])
        self.assertIn("- a.py: arquivo principal", out)
        (folder / "a.py").unlink()
        code, out = quiet([str(folder), "--top"])
        self.assertNotIn("arquivo principal", out)

    def test_top_keeps_descriptions_of_folders_left_out(self):
        files = {f"area{i}/f.js": "export function f() {}\n" for i in range(30)}
        folder, _ = make(files)
        quiet([str(folder)])
        map_file = folder / "plainflow" / "MAP.md"
        map_file.write_text("# Code map\n\n" + code_map.DESCRIBED_HEADING + "\n"
                            + "".join(f"- area{i}/: área {i}\n" for i in range(30)), encoding="utf-8")
        code, out = quiet([str(folder), "--top", "--max-lines", "30"])
        for i in range(30):
            self.assertIn(f"área {i}", out)

    def test_top_on_a_folder_without_code(self):
        folder, _ = make({"notes.txt": "nada\n"})
        code, out = quiet([str(folder), "--print", "--top"])
        self.assertEqual(code, 0)
        self.assertNotIn("--focus", out)


if __name__ == "__main__":
    unittest.main()
