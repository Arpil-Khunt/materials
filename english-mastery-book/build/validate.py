"""Structural validator for the English Mastery book.

Usage:
    python build/validate.py                 # validate every source file + deliverables
    python build/validate.py --file PATH     # validate one chapter file
    python build/validate.py --report        # also write build/validation-report.json

Exit code 0 = no errors (warnings allowed), 1 = errors found.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # english-mastery-book/
SRC = ROOT / "source"
OUTLINE = SRC / "OUTLINE.md"

REQUIRED_BEFORE = ["Learning Objectives", "Why This Matters", "Before You Begin"]
REQUIRED_AFTER = [
    "Common Mistakes", "Remember This", "Practice Exercises", "Translation Practice",
    "Sentence Correction", "Speaking Activities", "Answer Key", "Chapter Test",
    "Chapter Test Answers", "Vocabulary Review", "Revision Schedule",
]
CALLOUT_LABELS = [
    "Remember This:", "ગુજરાતી સમજ:", "Common Mistake:", "Tip:", "Speak Aloud:",
    "Professional Tip:", "Indian English Note:", "Natural vs Correct:", "Note:",
]
SPECIAL_CHAPTERS = {28}          # assessment chapter has its own structure
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF️]")
HTML_RE = re.compile(r"<(?!https?:)[a-zA-Z/][a-zA-Z0-9]*(\s[^>]*)?>")
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|lorem ipsum)\b|\[continue|\(continue similarly", re.I)
GUJ_RE = re.compile("[઀-૿]")


def parse_outline():
    chapters = {}
    current = None
    for line in OUTLINE.read_text(encoding="utf-8").splitlines():
        m = re.match(r"### Chapter (\d+): (.+?)\s+\(`(ch\d+\.md)`\)", line)
        if m:
            current = int(m.group(1))
            chapters[current] = {"title": m.group(2).strip(), "file": m.group(3), "sections": []}
            continue
        m = re.match(r"- (\d+)\.(\d+) (.+)", line)
        if m and current is not None and int(m.group(1)) == current:
            chapters[current]["sections"].append(f"{m.group(1)}.{m.group(2)}")
    return chapters


def strip_code(lines):
    """Yield (lineno, line, in_code) tuples."""
    in_code = False
    for i, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            yield i, line, True
            continue
        yield i, line, in_code


def check_markdown_hygiene(path, lines, errors, warnings):
    in_table = False
    table_cols = None
    prev = ""
    for i, line, in_code in strip_code(lines):
        loc = f"{path.name}:{i}"
        if in_code:
            prev = line
            continue
        if EMOJI_RE.search(line):
            errors.append(f"{loc}: emoji found")
        if PLACEHOLDER_RE.search(line):
            errors.append(f"{loc}: placeholder text: {line.strip()[:60]}")
        if HTML_RE.search(line.replace("<br>", "")):
            warnings.append(f"{loc}: possible raw HTML: {line.strip()[:60]}")
        for run in re.findall(r"_{3,}", line):
            if len(run) != 5:
                warnings.append(f"{loc}: underscore run of length {len(run)} (use exactly 5)")
        if re.match(r"^ {2,3}(?:[-*]|\d+\.)\s", line):
            warnings.append(f"{loc}: nested list indented < 4 spaces")
        # tables
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cols = len([c for c in stripped.strip("|").split("|")])
            if not in_table:
                in_table = True
                table_cols = cols
                if prev.strip():
                    warnings.append(f"{loc}: table not preceded by blank line")
                if cols > 5:
                    errors.append(f"{loc}: table has {cols} columns (max 5)")
            elif cols != table_cols and not re.match(r"^\|[\s:|-]+\|$", stripped):
                warnings.append(f"{loc}: table row has {cols} cols, header has {table_cols}")
        else:
            in_table = False
        # callouts
        if stripped.startswith(">") and not prev.strip().startswith(">"):
            body = stripped.lstrip("> ").strip()
            m = re.match(r"\*\*(.+?)\*\*", body)
            if not m or m.group(1) not in [l for l in CALLOUT_LABELS] + [l.rstrip(":") for l in CALLOUT_LABELS]:
                if not (m and any(m.group(1).startswith(l.rstrip(":")) for l in CALLOUT_LABELS)):
                    warnings.append(f"{loc}: blockquote without a known callout label: {body[:50]}")
        prev = line


def validate_chapter(path, outline, errors, warnings, stats):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    m = re.match(r"ch(\d+)\.md", path.name)
    num = int(m.group(1)) if m else None
    spec = outline.get(num)
    words = len(re.findall(r"\S+", text))
    stats[path.name] = {"words": words, "gujarati_chars": len(GUJ_RE.findall(text))}

    headings = [(i, len(h.group(1)), h.group(2).strip())
                for i, line, code in strip_code(lines) if not code
                for h in [re.match(r"^(#{1,6})\s+(.+?)\s*#*$", line)] if h]
    h1 = [h for h in headings if h[1] == 1]
    if len(h1) != 1:
        errors.append(f"{path.name}: expected exactly one H1, found {len(h1)}")
    if spec:
        expected = f"Chapter {num}: {spec['title']}"
        if not lines or lines[0].strip() != f"# {expected}":
            errors.append(f"{path.name}: line 1 should be '# {expected}' (found '{lines[0] if lines else ''}')")

    h2 = [t for _, lvl, t in headings if lvl == 2]
    if num in SPECIAL_CHAPTERS:
        required_order = REQUIRED_BEFORE[:1]
    else:
        required_order = REQUIRED_BEFORE + ["<sections>"] + REQUIRED_AFTER
    # numbered sections
    numbered = [t.split(" ", 1)[0] for t in h2 if re.match(r"^\d+\.\d+\s", t)]
    if spec:
        missing = [s for s in spec["sections"] if s not in numbered]
        if missing:
            errors.append(f"{path.name}: missing outline sections: {', '.join(missing)}")
        order = [s for s in numbered if s in spec["sections"]]
        if order != [s for s in spec["sections"] if s in order]:
            errors.append(f"{path.name}: outline sections out of order")
    # content from another chapter (cross-contamination guard)
    if num:
        foreign = sorted({t.split(" ", 1)[0] for t in h2 if re.match(r"^\d+\.\d+\s", t)
                          and not t.startswith(f"{num}.")})
        if foreign:
            errors.append(f"{path.name}: sections numbered for another chapter: {foreign}")
        bad_ex = [t for _, lvl, t in headings if lvl == 3 and re.match(r"(Answers to )?Exercise \d+\.", t)
                  and not re.match(rf"(Answers to )?Exercise {num}\.", t)]
        if bad_ex:
            errors.append(f"{path.name}: exercises numbered for another chapter: {bad_ex[:3]}")
        dup_h2 = sorted({t for t in h2 if h2.count(t) > 1})
        if dup_h2:
            errors.append(f"{path.name}: duplicated H2 sections (possible double append): {dup_h2[:5]}")
    # required sections order
    pos = []
    for name in required_order:
        if name == "<sections>":
            continue
        if name not in h2:
            errors.append(f"{path.name}: missing required section '## {name}'")
        else:
            pos.append(h2.index(name))
    if pos != sorted(pos):
        errors.append(f"{path.name}: required sections are out of order")

    # exercises vs answers
    ex = [t for _, lvl, t in headings if lvl == 3 and t.startswith("Exercise ")]
    ans = [t for _, lvl, t in headings if lvl == 3 and t.startswith("Answers to Exercise ")]
    ex_ids = [re.match(r"Exercise (\d+\.\d+)", t).group(1) for t in ex if re.match(r"Exercise (\d+\.\d+)", t)]
    ans_ids = [re.match(r"Answers to Exercise (\d+\.\d+)", t).group(1) for t in ans if re.match(r"Answers to Exercise (\d+\.\d+)", t)]
    if len(set(ex_ids)) != len(ex_ids):
        dup = sorted({x for x in ex_ids if ex_ids.count(x) > 1})
        errors.append(f"{path.name}: duplicate exercise numbers: {dup}")
    for e in ex_ids:
        if e not in ans_ids:
            errors.append(f"{path.name}: Exercise {e} has no 'Answers to Exercise {e}'")
    for a in ans_ids:
        if a not in ex_ids:
            errors.append(f"{path.name}: 'Answers to Exercise {a}' has no matching exercise")
    for t in ex:
        if not re.search(r"\((Easy|Medium|Challenging)\)\s*$", t):
            warnings.append(f"{path.name}: exercise heading lacks (Easy|Medium|Challenging): {t}")
    stats[path.name]["exercises"] = len(ex_ids)

    if num not in SPECIAL_CHAPTERS and spec:
        if len(ex_ids) < 8:
            warnings.append(f"{path.name}: only {len(ex_ids)} exercises")
        if stats[path.name]["gujarati_chars"] < 300:
            warnings.append(f"{path.name}: very little Gujarati text")
        if words < 4000:
            warnings.append(f"{path.name}: only {words} words")
    check_markdown_hygiene(path, lines, errors, warnings)


def validate_generic(path, errors, warnings, stats):
    text = path.read_text(encoding="utf-8")
    stats[path.name] = {"words": len(re.findall(r"\S+", text)),
                        "gujarati_chars": len(GUJ_RE.findall(text))}
    check_markdown_hygiene(path, text.splitlines(), errors, warnings)


def check_roadmap(outline, errors, warnings):
    """Every section, chapter, and Appendix A topic named in the roadmap must exist."""
    path = ROOT / "90-day-roadmap.md"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    known = {s for c in outline.values() for s in c["sections"]}
    refs = set()
    for m in re.finditer(r"(\d+)\.(\d+)(?:\s*[–-]\s*(\d+)\.(\d+))?", text):
        a, b = int(m.group(1)), int(m.group(2))
        if a not in outline:
            continue
        end = int(m.group(4)) if m.group(3) and int(m.group(3)) == a else b
        for k in range(b, end + 1):
            refs.add(f"{a}.{k}")
    for r in sorted(refs, key=lambda x: [int(p) for p in x.split(".")]):
        if r not in known:
            errors.append(f"90-day-roadmap.md: refers to section {r}, which is not in the outline")
    # sections never scheduled
    unscheduled = sorted(known - refs, key=lambda x: [int(p) for p in x.split(".")])
    if unscheduled:
        warnings.append(f"90-day-roadmap.md: sections never named in the roadmap: {', '.join(unscheduled)}")
    days = re.findall(r"^### Day (\d+) ", text, re.M)
    if [int(d) for d in days] != list(range(1, 91)):
        errors.append(f"90-day-roadmap.md: expected Days 1-90 in order, found {len(days)} day headings")
    for d in re.split(r"^### Day ", text, flags=re.M)[1:]:
        for field in ("Objective", "Study", "Vocabulary", "Speaking", "Writing/grammar", "Review", "Done when"):
            if f"**{field}:**" not in d:
                errors.append(f"90-day-roadmap.md: Day {d.split()[0]} lacks '{field}'")
    # Appendix A topics
    appx = SRC / "appendices" / "appendix-a-vocabulary-bank.md"
    if appx.exists():
        a_text = appx.read_text(encoding="utf-8")
        level_topics = {}
        level = None
        for line in a_text.splitlines():
            m = re.match(r"^## Level (\d)", line)
            if m:
                level = int(m.group(1))
                continue
            m = re.match(r"^### (.+?)\s*$", line)
            if m and level:
                level_topics.setdefault(level, set()).add(m.group(1).strip().lower())
        for m in re.finditer(r"Appendix A, Level (\d), ([A-Z][A-Za-z ]+?)(?=[.;(]| \(|$)", text, re.M):
            lv, topic = int(m.group(1)), m.group(2).strip().lower()
            if topic.startswith("any "):
                continue
            if topic not in level_topics.get(lv, set()):
                errors.append(f"90-day-roadmap.md: Appendix A has no topic '{m.group(2).strip()}' at Level {lv}")


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--file")
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()
    outline = parse_outline()
    errors, warnings, stats = [], [], {}

    if args.file:
        p = Path(args.file).resolve()
        if re.match(r"ch\d+\.md", p.name):
            validate_chapter(p, outline, errors, warnings, stats)
        else:
            validate_generic(p, errors, warnings, stats)
    else:
        for num, spec in sorted(outline.items()):
            p = SRC / "chapters" / spec["file"]
            if not p.exists():
                errors.append(f"missing chapter file: {spec['file']}")
                continue
            validate_chapter(p, outline, errors, warnings, stats)
        for sub in ("front", "parts", "appendices"):
            for p in sorted((SRC / sub).glob("*.md")):
                validate_generic(p, errors, warnings, stats)
        for name in ["appendix-a-vocabulary-bank.md", "appendix-b-irregular-verbs.md",
                     "appendix-c-grammar-reference.md", "appendix-d-glossary.md"]:
            if not (SRC / "appendices" / name).exists():
                errors.append(f"missing appendix: {name}")
        check_roadmap(outline, errors, warnings)
        for name in ["README.md", "book.md", "90-day-roadmap.md", "vocabulary-journal.md",
                     "progress-tracker.md", "english-mastery.pdf", "english-mastery.epub",
                     "quality-report.md"]:
            if not (ROOT / name).exists():
                warnings.append(f"deliverable not yet present: {name}")

    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    total_words = sum(s["words"] for s in stats.values())
    print(f"\nFiles checked: {len(stats)} | words: {total_words:,} | "
          f"errors: {len(errors)} | warnings: {len(warnings)}")
    for name, s in stats.items():
        print(f"  {name:40s} {s['words']:>7,} words  {s.get('exercises', '-'):>3} exercises  "
              f"{s['gujarati_chars']:>6,} Gujarati chars")
    if args.report:
        (ROOT / "build" / "validation-report.json").write_text(
            json.dumps({"errors": errors, "warnings": warnings, "stats": stats}, indent=2,
                       ensure_ascii=False), encoding="utf-8")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
