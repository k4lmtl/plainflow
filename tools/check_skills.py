#!/usr/bin/env python3
"""Checks every plainflow skill against the SKILL.md rules.

Run from the project root:  python tools/check_skills.py
Exit code 0 means every check passed.
"""
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Backticked words that look like skill names but are not plainflow skills.
NOT_SKILLS = {"skill-creator", "writing-for-agents"}
# Alarms: instructions that fixed an error found in a test. If one is
# removed, the error can come back. Keyed by skill, each a phrase to find.
ALARMS = {
    # Test 1, golden example: the first reply must name the folder.
    "plainflow": [
        "name the folder in your first message",
        # Test 1, golden example: the full path fits two sentences.
        "group the stages instead of listing all ten",
        "only when the feature carries risk",
        # Real use, 2026-12-26: a detailed request went straight to the plan with one batch of
        # questions; the interview only came when the person asked for it.
        "the interview always comes first, even when the request arrives long and detailed",
        "`fresh-eyes-review` of that part alone when it carries risk",
    ],
    # Test 1, golden example: no pile of technical terms in the overview.
    "plainflow-basics": [
        "An overview that only names the stages uses plain words alone",
        # Test 1 review: personal data hid in the name and email on a save.
        "in the name and email written on each save",
        # Test 1 review: a factual answer was invented for the person.
        "gets no invented answer",
        "Before any save, by any stage, check the save identity",
        # Test 1: a project with no screen had no proof to show.
        "A project with no screen (documents, instructions for an AI) is proven by its output",
        # Efficiency: decisions copied into a memory outside the project were read twice and drifted apart.
        "gets at most this one line",
        "save it as a learning, not in that memory",
        # Real use, 2026-12-24: in a Project thread the AI read the stop and the "tell the person"
        # rules, kept going, and left only a word in its progress checklist.
        "A progress checklist, a status line or a note in a file doesn't count",
        "asking and ending your turn there is the job done right, not a stalled task",
        # Efficiency: a big project's map cost more to read than it saved.
        "about 12,000 characters at most",
        # Model and effort: without this stop point the AI would never wait for the switch.
        "before a planned part that asks for another model or effort than the one in use, in its name or inside an older ticket",
        # Efficiency (any model): re-running passing tests, extra versions and
        # self-planted defects made tasks several times longer for little gain.
        "run only the tests of what you changed",
        "Plant no other defects to test the tests",
        "No second version built just to compare",
        # Fresh eyes on every small change cost several times more; kept for risk.
        "A small change with none of these skips it",
    ],
    # Real use, 2026-12-24: screenshots went out with nothing to compare them with.
    "check-it-works": ["A screenshot without that line is not a proof yet"],
    # Test 1 review: a personal email went on a save made on another computer.
    "save-progress": ["Check the save identity"],
    # Fix check: stages that save directly skipped the identity check.
    "fresh-eyes-review": [
        "If this review ended a side job",
        "not after every small change",
        # A part's review must stay on that part, hand back to the next one, and not shrink the final review.
        "only its part file and the saves that built it",
        "parts already reviewed included",
        "If it covered one planned part, point `STATUS.md` at the next part",
    ],
    "prepare-the-base": [
        "every new download of the project, on any computer, needs this identity set again",
        "Called for the first save only",
        "GitHub refuses files over 100 MB",
        "add only the pointer line there",
    ],
    # Test 1 review: no way to publish when the saves hold personal data.
    "publish-online": [
        "publish a new online copy that holds one clean save",
        "A game or app people download",
    ],
    # Test 1 review: a new feature overwrote the plan and the part files.
    "write-the-plan": ["keep it: write the new plan to `plainflow/plans/"],
    "split-into-parts": [
        "after the highest number already in `parts/`",
        # Model and effort: in each part's name, seen once in the list the person approves.
        "# NN: <title> (<model> <effort>)",
        "`plainflow/parts/NN-short-name-<model>-<effort>.md`",
        "This is the only time the list is shown",
        # Real use, 2026-12-26: eight parts in one task of a Project, with the person changing the effort.
        "which parts go together in each task",
    ],
    # Model and effort: a recommendation nobody sees before the part starts changes nothing.
    "build-one-part": [
        # Real use, 2026-12-24: a ticket from before plainflow named its model inside the file,
        # and the AI built it on another model without a word.
        "Before you read or change any code, write this line to the person, every time",
        "it may be inside the file",
        "Being asked to build the part is not the answer",
        # One-off requests ran on whatever model was on, however heavy; the notice never stops the work.
        "lighter would do, or it needs stronger",
        "say it in one line before any code and carry on without waiting",
        # The risk review existed as a rule, but no step called it for a planned part.
        "it gets its own review first",
        # Real use, 2026-12-26: while the tests of part 5 ran, the AI wrote parts 6 and 7.
        "The next part starts only after this one is saved",
        "not while the tests of this part are running",
        "a new task for this part and the next ones with the same pair",
        "Build one version, not a second one to compare",
        "Run all the automatic tests once",
    ],
    "pass-the-baton": ["give the two commands to type first in the new conversation"],
    # Test 1: no entry for a plan that is mostly built.
    "know-the-project": [
        "A written plan that is mostly built already",
        "for the first save only",
    ],
}


# Parts moved out of plainflow-basics/SKILL.md into REFERENCE.md, read only when needed.
# A skill that does one of these things must say which section to read, or the AI
# would do it without the instructions.
REFERENCE_NEEDS = {
    "Saving a learning": [r"\bsave a learning\b", r"\bsave it as a learning\b", r"learnings\.py save"],
    "Without commands": [r"Without commands"],
    "Older projects and no Python": [r"Without Python", r"python=no"],
    "Searching for secrets": [r"[Ss]earch (the files )?for secrets", r"`plainflow-basics`, Secrets"],
}


def section_names(md):
    """Headings and bold leads of one .md file: the places a pointer can name."""
    text = md.read_text(encoding="utf-8")
    names = set(re.findall(r"^#+\s+(?:\d+\.\s+)?(.+?)\s*$", text, re.M))
    names |= set(re.findall(r"\*\*([^*]+?)\.?\*\*", text))
    return names


def check_reference(names, problems):
    basics = SKILLS / "plainflow-basics"
    ref = (basics / "REFERENCE.md").read_text(encoding="utf-8")
    core = (basics / "SKILL.md").read_text(encoding="utf-8")
    when = core.split("## Read only when needed", 1)[-1].split("\n## ", 1)[0]
    sections = re.findall(r"^## (.+?)\s*$", ref, re.M)
    for sec in sections:
        if f'- "{sec}": ' not in when:
            problems.append(f'plainflow-basics: REFERENCE.md section "{sec}" has no line in "Read only when needed" saying when to read it')
    for sec in re.findall(r'^- "(.+?)": ', when, re.M):
        if sec not in sections:
            problems.append(f'plainflow-basics: "Read only when needed" names "{sec}", which REFERENCE.md lacks')
    for sec, patterns in REFERENCE_NEEDS.items():
        if sec not in sections:
            problems.append(f'tools/check_skills.py: REFERENCE_NEEDS names "{sec}", which REFERENCE.md lacks')
    in_core, in_ref = section_names(basics / "SKILL.md"), section_names(basics / "REFERENCE.md")
    for name in names:
        if name == "plainflow-basics":
            continue
        body = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
        for sec, patterns in REFERENCE_NEEDS.items():
            if any(re.search(pt, body) for pt in patterns) and f'REFERENCE.md, "{sec}"' not in body:
                problems.append(f'skills/{name}/SKILL.md: does what REFERENCE.md "{sec}" explains, without pointing to it')
        # Every "plainflow-basics", "<part>" pointer must name a part that exists.
        for ref_md, part in re.findall(r'`plainflow-basics`(, REFERENCE\.md)?, "([^"]+)"', body):
            if part not in (in_ref if ref_md else in_core):
                where = "REFERENCE.md" if ref_md else "SKILL.md"
                problems.append(f'skills/{name}/SKILL.md: points to "{part}" in plainflow-basics {where}, which has no such part')


# Model and effort for a part: only what the person can type after /model and /effort,
# and only what may go in a part's name.
MODEL_SECTION = "Model and effort for a part"
MODEL_ADVICE = {"sonnet low", "sonnet medium", "opus low", "opus medium", "opus high"}
IN_A_NAME = re.compile(r"\(((?:haiku|sonnet|opus|fable)\b[^)\n]*)\)", re.I)


def model_table(ref):
    """The table's recommendations, in order, and the section they came from."""
    section = ref.split(f"## {MODEL_SECTION}\n", 1)[-1].split("\n## ", 1)[0]
    return re.findall(r"^\|.*\| `([^`|]+)` \|$", section, re.M), section


def check_model_advice(ref, texts, today=None):
    """Problems in the model and effort table, and in the names shown as examples."""
    problems = []
    advice, section = model_table(ref)
    if f"## {MODEL_SECTION}\n" not in ref or not advice:
        return [f'REFERENCE.md: the "{MODEL_SECTION}" table is missing or unreadable']
    for item in advice:
        if item not in MODEL_ADVICE:
            problems.append(f"REFERENCE.md: the table recommends '{item}', which a part's name can't hold")
    found = re.search(r"^Checked: (\d{4}-\d{2}-\d{2}), with .+?\d", section, re.M)
    try:
        when = datetime.date.fromisoformat(found.group(1)) if found else None
    except ValueError:
        when = None
    # One day of slack: the date may come from another time zone.
    if when is None or when > (today or datetime.date.today()) + datetime.timedelta(days=1):
        problems.append('REFERENCE.md: the model table needs a "Checked: <date>, with <versions>" line, not in the future')
    for phrase in ("- **One-off requests** ", "Say each kind once per conversation", "gets the stronger notice every time"):
        if phrase not in section:
            problems.append(f"REFERENCE.md: lost how a one-off request gets its notice: '{phrase}'")
    for where, text in texts.items():
        for name in IN_A_NAME.findall(text):
            if name not in advice:
                problems.append(f"{where}: shows a part named '({name})', which the table never recommends")
    return problems


def frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    fields = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            return None, text
        fields[key.strip()] = value.strip()
    return fields, text[end + 5:]


def main():
    problems = []
    names = sorted(p.name for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())
    for name in names:
        path = SKILLS / name / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        where = f"skills/{name}/SKILL.md"
        fields, body = frontmatter(text)
        if fields is None:
            problems.append(f"{where}: frontmatter missing or unreadable")
            continue
        if set(fields) - {"name", "description"}:
            problems.append(f"{where}: unexpected fields {sorted(set(fields) - {'name', 'description'})}")
        if fields.get("name") != name:
            problems.append(f"{where}: name '{fields.get('name')}' differs from its folder")
        if not NAME_RE.match(name) or len(name) > 64:
            problems.append(f"{where}: name must be lowercase words joined by hyphens, 64 characters at most")
        if "anthropic" in name or "claude" in name:
            problems.append(f"{where}: name must not contain 'anthropic' or 'claude'")
        desc = fields.get("description", "")
        if not desc:
            problems.append(f"{where}: description missing")
        if len(desc) > 1024:
            problems.append(f"{where}: description is {len(desc)} characters (limit 1024)")
        if re.search(r"[<>]", desc) or ": " in desc:
            problems.append(f"{where}: description must not contain '<', '>' or ': '")
        lines = body.count("\n")
        if lines > 500:
            problems.append(f"{where}: body is {lines} lines (limit 500)")
        for ref in set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", body)):
            if ref not in names and ref not in NOT_SKILLS:
                problems.append(f"{where}: mentions `{ref}`, which is not a plainflow skill")
        # Alarms guard SKILL.md itself: the file that is always read.
        for phrase in ALARMS.get(name, []):
            if phrase not in body:
                problems.append(f"{where}: alarm - lost the instruction '{phrase}'")
        for script in set(re.findall(r"\b([a-z_]+\.py)\b", body)):
            if not any((d / "scripts" / script).is_file() for d in (path.parent, SKILLS / "plainflow-basics")):
                problems.append(f"{where}: mentions {script}, which no skill's scripts/ folder holds")
        for link in re.findall(r"\]\(([^)#]+)\)", body):
            if "://" not in link and not (path.parent / link).exists():
                problems.append(f"{where}: link to missing file {link}")
    check_reference(names, problems)
    ref = (SKILLS / "plainflow-basics" / "REFERENCE.md").read_text(encoding="utf-8")
    pages = [SKILLS / name / "SKILL.md" for name in names] + [ROOT / "README.md", ROOT / "README.pt-BR.md"] + sorted((ROOT / "docs").glob("*/*.md"))
    texts = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8") for p in pages if p.is_file()}
    problems += check_model_advice(ref, texts)
    # Alarm: without the leading slash, "plainflow/ export-ignore" also left the guide
    # skill (skills/plainflow) out of the ZIP that people download.
    attributes = ROOT / ".gitattributes"
    for line in attributes.read_text(encoding="utf-8").splitlines() if attributes.is_file() else []:
        if "export-ignore" in line and not line.startswith("/"):
            problems.append(f".gitattributes: '{line}' must start with '/', or it also hides folders inside skills/")
    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} problem(s) in {len(names)} skills.")
        return 1
    print(f"All {len(names)} skills passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
