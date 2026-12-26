"""Runs the skill checks (rules, alarms, pointers) as part of the tests.

Run from plainflow's root:  python -m unittest discover -s tests
"""
import contextlib
import importlib.util
import io
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_checker():
    spec = importlib.util.spec_from_file_location("check_skills", ROOT / "tools" / "check_skills.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read(skill):
    return (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")


class Skills(unittest.TestCase):
    def test_every_skill_passes_the_checks(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = load_checker().main()
        self.assertEqual(code, 0, out.getvalue())

    def test_review_is_kept_for_risk_and_publishing(self):
        small = next(l for l in read("plainflow").splitlines() if l.startswith("| small |"))
        self.assertIn("only when the feature carries risk", small)
        rule3 = next(l for l in read("plainflow-basics").splitlines() if l.startswith("3. **Fresh eyes.**"))
        self.assertIn("before publishing", rule3)

    def test_a_detailed_request_still_gets_the_interview_before_the_plan(self):
        guide = read("plainflow")
        rule = guide.index("the interview always comes first")
        self.assertLess(guide.index("| careful |"), rule)
        self.assertLess(rule, guide.index("## 5. Walk the path"))
        self.assertIn("even if the request is already long and detailed", read("understand-the-idea").split("---")[1])
        first = next(l for l in read("write-the-plan").splitlines() if l.startswith("1. "))
        self.assertIn("call `understand-the-idea`", first)
        # An adopted plan stays on the `Covered` line; it must not excuse a later big change.
        self.assertIn("a plan adopted earlier covers only itself", guide)
        self.assertIn("for this request", first)

    def test_a_project_gets_one_task_per_group_of_parts(self):
        ref = (ROOT / "skills" / "plainflow-basics" / "REFERENCE.md").read_text(encoding="utf-8")
        section = ref.split("## Tasks in a Claude Code Project\n", 1)[1].split("\n## ", 1)[0]
        for rule in ("**One task per group.**", "**One task at a time.**", "only the person changes",
                     "answers the stop before the group's first part"):
            self.assertIn(rule, section)
        for skill in ("split-into-parts", "build-one-part"):
            self.assertIn('REFERENCE.md, "Tasks in a Claude Code Project"', read(skill))
        # The change of task is a stop of its own: two groups can ask for the same model.
        stops = read("plainflow-basics").split("## Stop points", 1)[1]
        self.assertIn("before the first part of each group", stops)
        self.assertIn("names the model and effort they chose", stops)
        # What the person said they chose doesn't count when the task clearly runs on something else.
        self.assertIn("the choice didn't take effect", section)
        # A cloud task starts from the main copy, not from the last task's own copy.
        self.assertIn("combined into the main copy", section)
        self.assertIn("don't offer `pass-the-baton`", section)

    def test_the_next_part_waits_for_the_save(self):
        intro = read("build-one-part").split("## Steps", 1)[0]
        for rule in ("only after this one is saved", "not while the tests of this part are running",
                     "Being asked for several parts", "wait for the result"):
            self.assertIn(rule, intro)
        # A request in the middle of a part still goes first, as the side job rule says.
        self.assertIn("is a side job, not the next part", intro)
        # Showing the proofs together at the end doesn't put off the saves.
        self.assertIn("each part is still checked and saved before the next starts", read("check-it-works"))

    def test_the_model_line_is_the_first_thing_in_a_planned_part(self):
        steps = read("build-one-part").split("## Steps", 1)[1]
        line = steps.index("the model comes first")
        for later in ("code_map.py --focus", "GLOSSARY.md", "Test first", "Kind: one-off"):
            self.assertLess(line, steps.index(later), later)

    def test_what_must_be_said_goes_in_a_message_and_stops_hold_in_a_project_thread(self):
        basics = read("plainflow-basics")
        self.assertIn("send it in a message to them", basics.split("## The person's project files", 1)[0])
        stops = basics.split("## Stop points", 1)[1]
        self.assertIn("a thread of a Claude Code Project", stops)
        self.assertIn("doesn't answer it", stops)
        self.assertIn('"Stop points"', read("build-one-part"))
        self.assertIn('"Expected: ... / Appeared: ..."', read("check-it-works"))

    def test_a_risky_planned_part_is_reviewed_before_the_next(self):
        order = next(l for l in read("plainflow").splitlines() if l.startswith("6. For each part"))
        self.assertLess(order.index("`save-progress`"), order.index("`fresh-eyes-review` of that part alone when it carries risk"))
        self.assertIn("7. `fresh-eyes-review` of all the work together", read("plainflow"))
        last = next(l for l in read("build-one-part").splitlines() if l.startswith("7. "))
        self.assertIn("Stage: fresh-eyes-review", last)
        self.assertIn("a review of one part alone doesn't count", read("publish-online"))
        done = read("fresh-eyes-review").split("## Done when", 1)[1]
        self.assertIn("(`Stage: build-one-part`) and carry on there", done)

    def test_the_model_of_each_part_is_shown_once_at_the_approval(self):
        split = read("split-into-parts")
        approval = next(l for l in split.splitlines() if l.startswith("4. Stop point"))
        self.assertIn("the name with its model and effort, why that choice", approval)
        after = split.split("5. Write one file per part", 1)[1]
        self.assertNotIn("list, one line per part", after)
        self.assertNotIn("7. ", after)

    def test_a_one_off_request_never_waits_for_a_model_switch(self):
        steps = read("build-one-part").splitlines()
        one_off = next(l for l in steps if "Kind: one-off" in l)
        planned = next(l for l in steps if l.strip().startswith("- Different, or you can't tell"))
        self.assertIn("without waiting", one_off)
        self.assertIn("and wait. ", planned)
        stops = read("plainflow-basics").split("## Stop points", 1)[1]
        self.assertIn("before a planned part that asks for another model", stops)
        self.assertNotIn("one-off", stops)

    def test_tests_run_once_and_new_tests_still_go_red_first(self):
        part = read("build-one-part")
        self.assertIn("watch them fail for the right reason (red)", part)
        self.assertIn("Run all the automatic tests once", part)
        self.assertIn("break the fix on purpose once", read("plainflow-basics"))


if __name__ == "__main__":
    unittest.main()
