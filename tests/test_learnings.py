"""Proves that learnings.py saves Trail-Code style learnings and flags changes that touch them.

Run from plainflow's root:  python -m unittest discover -s tests
"""
import contextlib
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "skills" / "plainflow-basics" / "scripts"
spec = importlib.util.spec_from_file_location("learnings", SCRIPTS / "learnings.py")
learnings = importlib.util.module_from_spec(spec)
spec.loader.exec_module(learnings)

BODY = """## Decided
- Scores are whole numbers, never fractions.

## Tried and ruled out
- Fractions: the total drifted after many rounds.

## Watch out
- The save file stores the score as text.
"""


def run(folder, *args, stdin=""):
    out = io.StringIO()
    old = sys.stdin
    sys.stdin = io.StringIO(stdin)
    try:
        with contextlib.redirect_stdout(out):
            code = learnings.main(["--folder", str(folder), *args])
    finally:
        sys.stdin = old
    return code, out.getvalue()


def git(folder, *args):
    subprocess.run(["git", *args], cwd=folder, check=True, capture_output=True)


def project():
    folder = Path(tempfile.mkdtemp(prefix="pf-learn-"))
    git(folder, "init", "-q")
    git(folder, "config", "user.name", "Ana")
    git(folder, "config", "user.email", "ana@users.noreply.invalid")
    (folder / "score.gd").write_text("func add(points):\n\tscore += points\n", encoding="utf-8")
    (folder / "menu.gd").write_text("func open():\n\tpass\n", encoding="utf-8")
    git(folder, "add", ".")
    git(folder, "commit", "-q", "-m", "chore: começa o projeto")
    return folder


class Save(unittest.TestCase):
    def test_file_in_trail_code_format(self):
        folder = project()
        code, out = run(folder, "save", "--title", "Scores are whole numbers", "--touches", "score.gd",
                        "--date", "2026-12-18", stdin=BODY)
        self.assertEqual(code, 0, out)
        path = folder / ".trail" / "learnings" / "2026-12-18-scores-are-whole-numbers.md"
        text = path.read_text(encoding="utf-8")
        self.assertTrue(text.startswith('---\ntitle: "Scores are whole numbers"\nauthor: "Ana"\ndate: 2026-12-18\nid: l-'))
        self.assertIn("kind: decision\nstatus: active\ntouches:\n  - score.gd\n---\n\n## Decided\n", text)
        note = learnings.read_learning(path)
        self.assertEqual(note["touches"], ["score.gd"])
        self.assertRegex(note["id"], r"^l-[0-9a-f]{8}$")

    def test_accented_title_makes_a_readable_file_name(self):
        folder = project()
        run(folder, "save", "--title", "Pontuação só em números inteiros", "--date", "2026-12-18", stdin=BODY)
        self.assertTrue((folder / ".trail/learnings/2026-12-18-pontuacao-so-em-numeros-inteiros.md").is_file())

    def test_always_follow_is_a_guardrail(self):
        folder = project()
        run(folder, "save", "--title", "Never delete saves", "--always-follow", stdin=BODY)
        note = learnings.live_learnings(folder)[0]
        self.assertEqual(note["kind"], "guardrail")

    def test_text_without_decided_is_refused(self):
        folder = project()
        code, out = run(folder, "save", "--title", "x", stdin="just words")
        self.assertEqual(code, 2)
        self.assertFalse((folder / ".trail" / "learnings").exists())

    def test_reads_a_file_written_by_trail_code(self):
        folder = project()
        d = folder / ".trail" / "learnings"
        d.mkdir(parents=True)
        (d / "2026-10-29-from-trail.md").write_text(
            '---\ntitle: "Made by Trail"\nauthor: Someone\ndate: 2026-10-29\n'
            "branch: main\ncost: { minutes: 24, tokens: 1 }\nid: l-d70a9e57\nscope: repo\n"
            "status: active\nsrc: agent\ntouches:\n  - score.gd\n---\n\n" + BODY, encoding="utf-8")
        note = learnings.live_learnings(folder)[0]
        self.assertEqual((note["title"], note["id"], note["touches"]), ("Made by Trail", "l-d70a9e57", ["score.gd"]))


class Check(unittest.TestCase):
    def setUp(self):
        self.folder = project()
        run(self.folder, "save", "--title", "Scores are whole numbers", "--touches", "score.gd", stdin=BODY)

    def test_change_to_a_touched_file_is_flagged(self):
        (self.folder / "score.gd").write_text("func add(points):\n\tscore += points * 0.5\n", encoding="utf-8")
        code, out = run(self.folder, "check")
        self.assertEqual(code, 1)
        self.assertIn("Scores are whole numbers", out)
        self.assertIn("Decided: Scores are whole numbers, never fractions.", out)
        self.assertIn("changed here: score.gd", out)

    def test_unrelated_change_passes(self):
        (self.folder / "menu.gd").write_text("func open():\n\tshow()\n", encoding="utf-8")
        code, out = run(self.folder, "check")
        self.assertEqual(code, 0, out)
        self.assertIn("No learning concerns these changes.", out)

    def test_nothing_changed(self):
        code, out = run(self.folder, "check")
        self.assertEqual(code, 0)
        self.assertIn("No unsaved changes", out)

    def test_always_follow_comes_first_and_is_marked(self):
        run(self.folder, "save", "--title", "Menu stays one click away", "--touches", "menu.gd",
            "--always-follow", stdin=BODY)
        (self.folder / "menu.gd").write_text("x", encoding="utf-8")
        (self.folder / "score.gd").write_text("y", encoding="utf-8")
        code, out = run(self.folder, "check")
        self.assertEqual(code, 1)
        self.assertLess(out.index("ALWAYS FOLLOW"), out.index("Scores are whole numbers"))
        self.assertIn("[always follow] Menu stays one click away", out)

    def test_symbol_touch_needs_the_name_in_the_change(self):
        run(self.folder, "save", "--title", "Open is instant", "--touches", "menu.gd#open", stdin=BODY)
        (self.folder / "menu.gd").write_text("func close():\n\tpass\n\nfunc open():\n\tpass\n", encoding="utf-8")
        code, out = run(self.folder, "check")
        self.assertNotIn("Open is instant", out)
        (self.folder / "menu.gd").write_text("func open():\n\twait()\n", encoding="utf-8")
        code, out = run(self.folder, "check")
        self.assertIn("Open is instant", out)

    def test_folder_touch_and_new_files(self):
        run(self.folder, "save", "--title", "Levels load in order", "--touches", "levels/", stdin=BODY)
        (self.folder / "levels").mkdir()
        (self.folder / "levels" / "one.gd").write_text("pass\n", encoding="utf-8")
        code, out = run(self.folder, "check")
        self.assertEqual(code, 1)
        self.assertIn("changed here: levels/one.gd", out)

    def test_replaced_learning_is_not_shown(self):
        old = learnings.live_learnings(self.folder)[0]
        run(self.folder, "save", "--title", "Scores may have halves", "--touches", "score.gd",
            "--replaces", old["id"], stdin=BODY)
        titles = [n["title"] for n in learnings.live_learnings(self.folder)]
        self.assertEqual(titles, ["Scores may have halves"])

    def test_same_title_on_the_same_day_replaces_only_the_old_one(self):
        # Real use, 2026-12-25: both got the same id, so the new one replaced itself and vanished.
        folder = project()
        notes = folder / learnings.FOLDER
        for text in ("- First.", "- Second.", "- Third."):
            saved = {learnings.read_learning(p)["id"] for p in notes.glob("*.md")}
            last = [n["id"] for n in learnings.live_learnings(folder)]
            run(folder, "save", "--title", "Scores", "--touches", "src/score.gd", "--date", "2026-12-25",
                *(["--replaces", last[0]] if last else []), stdin="## Decided\n" + text)
            self.assertEqual(len({learnings.read_learning(p)["id"] for p in notes.glob("*.md")} - saved), 1)
            out = run(folder, "list")[1]
            self.assertIn(text[2:], out)
            self.assertIn("1 learning(s)", out)
        self.assertEqual(len(list(notes.glob("*.md"))), 3)  # nothing is overwritten
        self.assertIn("Third.", run(folder, "check", "--files", "src/score.gd")[1])

    def test_same_title_without_replacing_keeps_both(self):
        folder = project()
        for text in ("- First.", "- Second."):
            run(folder, "save", "--title", "Scores", "--date", "2026-12-25", stdin="## Decided\n" + text)
        first, second = learnings.live_learnings(folder)
        self.assertNotEqual(first["id"], second["id"])

    def test_files_saved_with_a_repeated_id_show_the_newest(self):
        # What older versions of plainflow left behind: every file with one id, replacing itself.
        folder = project()
        notes = folder / learnings.FOLDER
        notes.mkdir(parents=True)
        names = ["2026-12-25-scores.md"] + [f"2026-12-25-scores-{n}.md" for n in range(2, 12)]
        for i, name in enumerate(names):
            replaces = "replaces: l-1a2b3c4d\n" if i else ""
            (notes / name).write_text(f'---\ntitle: "Scores"\ndate: 2026-12-25\nid: l-1a2b3c4d\nstatus: active\n'
                                      f"{replaces}---\n\n## Decided\n- Version {i + 1}.\n", encoding="utf-8")
            self.assertEqual([n["path"].name for n in learnings.live_learnings(folder)], [name])
        # The next one replaces them all, by the id they share.
        run(folder, "save", "--title", "Scores", "--author", "", "--date", "2026-12-25",
            "--replaces", "l-1a2b3c4d", stdin="## Decided\n- New.")
        self.assertEqual(len(learnings.live_learnings(folder)), 1)
        self.assertIn("New.", run(folder, "list")[1])

    def test_gone_file_is_reported_as_stale(self):
        (self.folder / "score.gd").unlink()
        code, out = run(self.folder, "list")
        self.assertIn("may be stale, these are gone: score.gd", out)


class List(unittest.TestCase):
    def test_empty_and_order(self):
        folder = project()
        self.assertIn("No learnings saved yet.", run(folder, "list")[1])
        run(folder, "save", "--title", "Plain one", stdin=BODY)
        run(folder, "save", "--title", "Firm one", "--always-follow", stdin=BODY)
        out = run(folder, "list")[1]
        self.assertIn("2 learning(s) in .trail/learnings/ (1 always follow).", out)
        self.assertLess(out.index("Firm one"), out.index("Plain one"))


class OddCases(unittest.TestCase):
    """Fixes from the fresh-eyes review: odd names, old Pythons, no history."""

    def test_accented_and_spaced_folder_is_matched(self):
        folder = project()
        run(folder, "save", "--title", "Fases em ordem", "--touches", "./fases difíceis\\", stdin=BODY)
        note = learnings.live_learnings(folder)[0]
        self.assertEqual(note["touches"], ["fases difíceis/"])
        (folder / "fases difíceis").mkdir()
        (folder / "fases difíceis" / "um.gd").write_text("pass\n", encoding="utf-8")
        code, out = run(folder, "check")
        self.assertEqual(code, 1, out)
        self.assertIn("changed here: fases difíceis/um.gd", out)

    def test_moved_file_counts_under_its_old_name(self):
        folder = project()
        run(folder, "save", "--title", "Scores are whole numbers", "--touches", "score.gd", stdin=BODY)
        git(folder, "add", ".")
        git(folder, "commit", "-q", "-m", "docs: guarda a decisão")
        git(folder, "mv", "score.gd", "points.gd")
        code, out = run(folder, "check")
        self.assertEqual(code, 1, out)
        self.assertIn("changed here: score.gd", out)

    def test_project_inside_a_bigger_history(self):
        outer = project()
        inner = outer / "game"
        inner.mkdir()
        (inner / "hero.gd").write_text("pass\n", encoding="utf-8")
        git(outer, "add", ".")
        git(outer, "commit", "-q", "-m", "feat: herói")
        run(inner, "save", "--title", "Hero walks slowly", "--touches", "hero.gd", stdin=BODY)
        (inner / "hero.gd").write_text("speed = 9\n", encoding="utf-8")
        code, out = run(inner, "check")
        self.assertEqual(code, 1, out)
        self.assertIn("changed here: hero.gd", out)

    def test_no_save_history_shows_every_learning(self):
        folder = Path(tempfile.mkdtemp(prefix="pf-nogit-"))
        self.assertEqual(run(folder, "check")[0], 0)
        run(folder, "save", "--title", "Scores are whole numbers", "--author", "Ana", stdin=BODY)
        code, out = run(folder, "check")
        self.assertEqual(code, 1)
        self.assertIn("no save history", out)
        self.assertIn("Scores are whole numbers", out)

    def test_unknown_base_is_refused(self):
        folder = project()
        code, out = run(folder, "check", "--base", "no-such-branch")
        self.assertEqual(code, 2)
        self.assertIn("not found", out)

    def test_hand_written_file_with_bom_quotes_and_flat_list(self):
        folder = project()
        d = folder / ".trail" / "learnings"
        d.mkdir(parents=True)
        (d / "2026-12-01-hand.md").write_text(
            "\ufeff---\ntitle: 'Menu is one click'\ndate: 2026-12-01\ntouches:\n- 'menu.gd'\n- ./score.gd\n---\n\n"
            + BODY, encoding="utf-8")
        note = learnings.live_learnings(folder)[0]
        self.assertEqual((note["title"], note["touches"]), ("Menu is one click", ["menu.gd", "score.gd"]))

    def test_file_is_written_without_newer_python_features(self):
        source = (SCRIPTS / "learnings.py").read_text(encoding="utf-8")
        self.assertNotRegex(source, r"write_text\([^)]*newline")
        source = (SCRIPTS / "code_map.py").read_text(encoding="utf-8")
        self.assertNotRegex(source, r"write_text\([^)]*newline")

    def test_files_option_takes_windows_paths(self):
        folder = project()
        run(folder, "save", "--title", "Levels load in order", "--touches", "levels/one.gd", stdin=BODY)
        code, out = run(folder, "check", "--files", ".\\levels\\one.gd")
        self.assertEqual(code, 1, out)


class SecondReview(unittest.TestCase):
    def test_text_file_with_a_bom_and_windows_line_ends(self):
        folder = project()
        body = folder.parent / (folder.name + "-body.md")
        body.write_bytes(b"\xef\xbb\xbf## Decided\r\n- x\r\n")
        code, out = run(folder, "save", "--title", "t", "--body-file", str(body))
        self.assertEqual(code, 0, out)

    def test_base_without_history_is_refused(self):
        folder = Path(tempfile.mkdtemp(prefix="pf-nogit-"))
        run(folder, "save", "--title", "t", "--author", "Ana", stdin=BODY)
        self.assertEqual(run(folder, "check", "--base", "nope")[0], 2)


if __name__ == "__main__":
    unittest.main()
