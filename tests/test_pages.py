"""Checks the pages people read first: links, anchors, images, and that both languages match.

Run from plainflow's root:  python -m unittest discover -s tests
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAIRS = [("README.md", "README.pt-BR.md")] + [
    (f"docs/en/{p.name}", f"docs/pt-BR/{p.name}") for p in sorted((ROOT / "docs" / "en").glob("*.md"))
]
PAGES = [page for pair in PAIRS for page in pair]


def read(page):
    return (ROOT / page).read_text(encoding="utf-8")


def without_code(text):
    return re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)


def anchors(path):
    """The addresses GitHub gives to a page's headings."""
    found = set()
    for title in re.findall(r"^#+ +(.+?)\s*$", without_code(path.read_text(encoding="utf-8")), re.M):
        found.add(re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-"))
    return found


def links(text):
    text = without_code(text)
    return re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:href|src)="([^"]+)"', text)


class Pages(unittest.TestCase):
    def test_every_link_and_image_leads_somewhere(self):
        for page in PAGES:
            for link in links(read(page)):
                if "://" in link:
                    continue
                target, _, anchor = link.partition("#")
                path = (ROOT / page).parent / target if target else ROOT / page
                self.assertTrue(path.exists(), f"{page}: {link}")
                if anchor:
                    self.assertIn(anchor, anchors(path), f"{page}: {link}")

    def test_every_image_says_what_it_shows(self):
        for page in PAGES:
            for tag in re.findall(r"<img [^>]*>", read(page)):
                alt = re.search(r'alt="([^"]*)"', tag)
                self.assertTrue(alt and len(alt.group(1)) > 20, f"{page}: {tag[:60]}")

    def test_both_languages_have_the_same_shape(self):
        def shape(page):
            text = read(page)
            plain = without_code(text)
            return {
                "headings": [len(h) for h in re.findall(r"^(#+) ", plain, re.M)],
                "code blocks": len(re.findall(r"^```", text, re.M)),
                "table rows": len(re.findall(r"^\|", plain, re.M)),
                "list items": len(re.findall(r"^(?:- |\d+\. )", plain, re.M)),
                "images": plain.count("<img "),
                "folded parts": plain.count("<details>"),
            }
        self.assertEqual({p.name for p in (ROOT / "docs/en").glob("*.md")}, {p.name for p in (ROOT / "docs/pt-BR").glob("*.md")})
        for en, pt in PAIRS:
            self.assertEqual(shape(en), shape(pt), f"{en} and {pt}")

    def test_the_pages_and_the_plugin_count_the_skills_right(self):
        names = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
        plugin = json.loads(read(".claude-plugin/plugin.json"))
        market = json.loads(read(".claude-plugin/marketplace.json"))
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])
        for text in (plugin["description"], market["plugins"][0]["description"], read("README.md"), read("README.pt-BR.md")):
            self.assertIn(f"{len(names)} skills", text)
        for page in ("docs/en/stages.md", "docs/pt-BR/stages.md"):
            listed = re.findall(r"^\| [^|]+ \| `([a-z-]+)` \|", read(page), re.M)
            self.assertEqual(sorted(listed), names, page)


if __name__ == "__main__":
    unittest.main()
