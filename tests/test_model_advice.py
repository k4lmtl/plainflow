"""Proves that check_skills.py notices a broken model and effort recommendation.

Run from plainflow's root:  python -m unittest discover -s tests
"""
import datetime
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check_skills", ROOT / "tools" / "check_skills.py")
check_skills = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_skills)

REF = (ROOT / "skills" / "plainflow-basics" / "REFERENCE.md").read_text(encoding="utf-8")
CHECKED = datetime.date.fromisoformat(REF.split("Checked: ", 1)[1][:10])


def problems(ref=REF, texts=None, today=CHECKED):
    return check_skills.check_model_advice(ref, texts or {}, today)


class ModelAdvice(unittest.TestCase):
    def test_the_real_table_passes(self):
        self.assertEqual(problems(), [])
        advice, _ = check_skills.model_table(REF)
        self.assertEqual(advice, ["sonnet low", "sonnet medium", "opus low", "opus medium", "opus high"])

    def test_sonnet_above_medium_is_refused(self):
        self.assertIn("sonnet high", problems(REF.replace("| `sonnet medium` |", "| `sonnet high` |"))[0])

    def test_a_version_number_in_the_table_is_refused(self):
        self.assertIn("opus 5.6 medium", problems(REF.replace("| `opus medium` |", "| `opus 5.6 medium` |"))[0])

    def test_a_missing_table_is_noticed(self):
        self.assertIn("missing", problems(REF.replace("## Model and effort for a part\n", ""))[0])

    def test_a_missing_impossible_or_future_date_is_noticed(self):
        line = f"Checked: {CHECKED}"
        for bad in ("Checked some day", "Checked: 2026-13-45"):
            self.assertIn("Checked", problems(REF.replace(line, bad))[0])
        self.assertIn("Checked", problems(today=CHECKED - datetime.timedelta(days=30))[0])

    def test_the_one_off_notice_must_stay_and_risk_is_never_silenced(self):
        for lost in ("- **One-off requests** ", "Say each kind once per conversation", "gets the stronger notice every time"):
            self.assertIn("one-off", problems(REF.replace(lost, ""))[0])

    def test_example_names_must_match_the_table(self):
        good = {"a.md": "1. O rato anda e pula (opus medium): base\n2. Contador de moedas (opus low): simples\nOpus (the bigger one)"}
        self.assertEqual(problems(texts=good), [])
        for bad in ("(opus max)", "(Opus 5.6 medium)", "(fable high)", "(sonnet high)"):
            self.assertEqual(len(problems(texts={"a.md": f"1. Uma parte {bad}: motivo"})), 1, bad)


if __name__ == "__main__":
    unittest.main()
