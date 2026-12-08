"""Generate an mdBook project (english-mastery-book/mdbook/) from the book sources.

Usage (from english-mastery-book/):
    python build/make_mdbook.py                  # full site, with PDF/EPUB downloads
    python build/make_mdbook.py --no-downloads   # without copying the PDF/EPUB (smaller site)
    mdbook build mdbook                          # -> mdbook/book/
    mdbook serve mdbook --open                   # live preview at http://localhost:3000

Each chapter becomes three pages so that answers are not visible while practising:
    Lessons  — objectives, numbered sections, common mistakes, summary, vocabulary, revision
    Practice — exercises, translation, correction, speaking, chapter test
    Answers  — answer key and chapter test answers
"""
import argparse
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source"
OUT = ROOT / "mdbook"
BOOK_SRC = OUT / "src"
THEME = Path(__file__).resolve().parent / "mdbook-theme"

PARTS = [
    (1, "I", "Starting from Zero", range(1, 5)),
    (2, "II", "Complete Grammar Foundation", range(5, 11)),
    (3, "III", "Vocabulary That Sticks", range(11, 17)),
    (4, "IV", "Speaking and Pronunciation", range(17, 21)),
    (5, "V", "Professional English", range(21, 25)),
    (6, "VI", "Practice, Tests, and Mastery", range(25, 29)),
]
APPENDICES = [
    ("appendix-a-vocabulary-bank.md", "appendix-a.md"),
    ("appendix-b-irregular-verbs.md", "appendix-b.md"),
    ("appendix-c-grammar-reference.md", "appendix-c.md"),
    ("appendix-d-glossary.md", "appendix-d.md"),
]
COMPANIONS = [
    ("90-day-roadmap.md", "roadmap.md"),
    ("progress-tracker.md", "progress-tracker.md"),
    ("vocabulary-journal.md", "vocabulary-journal.md"),
]
CALLOUTS = {
    "Remember This": "remember", "ગુજરાતી સમજ": "gujarati", "Common Mistake": "mistake",
    "Tip": "tip", "Speak Aloud": "speak", "Professional Tip": "pro",
    "Indian English Note": "indian", "Natural vs Correct": "natural", "Note": "note",
}
PRACTICE = ["Practice Exercises", "Translation Practice", "Sentence Correction",
            "Speaking Activities", "Chapter Test"]
ANSWERS = ["Answer Key", "Chapter Test Answers"]
LABEL_RE = re.compile(r"^\*\*(" + "|".join(re.escape(k) for k in
                      sorted(CALLOUTS, key=len, reverse=True)) + r"):?\*\*")


# --------------------------------------------------------------------------- conversion
def convert_callouts(lines):
    """Turn top-level `> **Label:** ...` blockquotes into <div class="callout ..."> blocks.
    Consecutive callouts separated only by a `>` line are split into separate boxes."""
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.startswith(">"):
            out.append(line)
            i += 1
            continue
        group = []
        while i < len(lines) and lines[i].startswith(">"):
            group.append(re.sub(r"^> ?", "", lines[i]))
            i += 1
        boxes, current = [], []
        for g in group:
            if LABEL_RE.match(g.strip()) and current and not current[-1].strip():
                boxes.append(current)
                current = []
            current.append(g)
        boxes.append(current)
        for box in boxes:
            while box and not box[-1].strip():
                box.pop()
            m = LABEL_RE.match(box[0].strip()) if box else None
            cls = CALLOUTS.get(m.group(1), "note") if m else "note"
            out += ["", f'<div class="callout callout-{cls}">', ""] + box + ["", "</div>", ""]
    return out


def inline_fixes(line):
    """Blanks and Wrong/Right labels, outside inline code."""
    parts = re.split(r"(`[^`]*`)", line)
    for k in range(0, len(parts), 2):
        s = parts[k].replace("_____", '<span class="blank"></span>')
        s = re.sub(r"(^|[\s(*])(Wrong|Incorrect):", r'\1<span class="lbl-wrong">\2:</span>', s)
        s = re.sub(r"(^|[\s(*])(Right|Correct|Better|More natural):", r'\1<span class="lbl-right">\2:</span>', s)
        parts[k] = s
    return "".join(parts)


def convert(text):
    lines = text.splitlines()
    res, in_code = [], False
    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
            res.append(line)
            continue
        res.append(line if in_code else inline_fixes(line))
    # callouts are converted outside code blocks only
    chunks, buf, in_code = [], [], False
    for line in res:
        if line.strip().startswith("```"):
            if not in_code:
                chunks += convert_callouts(buf)
                buf = []
                chunks.append(line)
            else:
                chunks.append(line)
            in_code = not in_code
            continue
        (chunks if in_code else buf).append(line)
    chunks += convert_callouts(buf)
    return "\n".join(chunks).strip() + "\n"


def split_h2(text):
    """Return (h1_line, [(h2_title, block_text)]) where the first block may have title None."""
    lines = text.splitlines()
    h1 = lines[0]
    blocks, title, buf, in_code = [], None, [], False
    for line in lines[1:]:
        if line.strip().startswith("```"):
            in_code = not in_code
        m = None if in_code else re.match(r"^## (.+?)\s*$", line)
        if m:
            blocks.append((title, "\n".join(buf)))
            title, buf = m.group(1), [line]
        else:
            buf.append(line)
    blocks.append((title, "\n".join(buf)))
    return h1, blocks


# --------------------------------------------------------------------------- pages
def write(rel, text):
    p = BOOK_SRC / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def chapter_pages(n):
    text = (SRC / "chapters" / f"ch{n:02d}.md").read_text(encoding="utf-8")
    h1, blocks = split_h2(text)
    title = h1.lstrip("# ").strip()
    if n == 28:
        groups = {"index": [], "answers": [], "rubrics": []}
        for t, b in blocks:
            key = "index"
            if t and t.startswith("28.6"):
                key = "answers"
            elif t and re.match(r"28\.(7|8|9)", t):
                key = "rubrics"
            groups[key].append(b)
        pages = [("index", title, groups["index"]),
                 ("answers", "Chapter 28 — Answer Keys and Listening Scripts", groups["answers"]),
                 ("rubrics", "Chapter 28 — Rubrics, Diagnosis, and Next Steps", groups["rubrics"])]
    else:
        lessons, practice, answers = [], [], []
        for t, b in blocks:
            (practice if t in PRACTICE else answers if t in ANSWERS else lessons).append(b)
        pages = [("index", title, lessons),
                 ("practice", f"Chapter {n} — Practice and Chapter Test", practice),
                 ("answers", f"Chapter {n} — Answers", answers)]
    nav = {
        "practice": f"> **Note:** Answers are on the next page, [Chapter {n} — Answers](answers.md). "
                    "Write your answers in a notebook first, then check.\n",
        "answers": (f"> **Note:** Back to the exercises: [Chapter {n} — Practice and Chapter Test](practice.md).\n"
                    if n != 28 else
                    f"> **Note:** Back to the assessments: [{title}](index.md).\n"),
        "index": (f"> **Tip:** When you finish the lessons, go to "
                  f"[Chapter {n} — Practice and Chapter Test](practice.md).\n") if n != 28 else "",
    }
    result = []
    for key, page_title, body in pages:
        md = f"# {page_title}\n\n"
        if key == "index":
            md += "\n".join(body).strip() + "\n\n" + nav["index"]
        else:
            md += nav.get(key, "") + "\n" + "\n".join(body).strip() + "\n"
        write(f"ch{n:02d}/{key}.md", convert(md))
        result.append((key, page_title))
    return title, result


COVER = """<div class="cover-hero">
<p class="cover-glyphs">Aa <span lang="gu">અ</span></p>
<p class="cover-title">English Mastery</p>
<p class="cover-subtitle">From Beginner to Confident and Professional Communicator</p>
<p class="cover-tagline">A Practical English Learning Guide for Gujarati-Speaking Learners</p>
<p class="cover-guj" lang="gu">ગુજરાતી ભાષી શીખનારાઓ માટે અંગ્રેજી શીખવાની વ્યવહારુ માર્ગદર્શિકા</p>
<p class="cover-author">Prepared for Personal Learning</p>
</div>

Welcome. This is the online edition of *English Mastery*: six parts, twenty-eight chapters, four
appendices, a 90-day study roadmap, a progress tracker, and a vocabulary journal.

## How to read this book online

- Use the **sidebar** (the menu icon at the top left) to move between parts and chapters. Each
  chapter has three pages: the **lessons**, the **practice and chapter test**, and the **answers**.
- Use the **arrows** at the side or bottom of the page, or the left and right arrow keys, to turn pages.
- Use the **search** icon (or press `S`) to find any word, rule, or phrase in the whole book.
- Use the **paintbrush** icon to switch between light and dark themes.
- Each page starts with an **"On this page"** list so you can jump to any section.

## Where to start

1. Read [A Letter Before You Begin](front/letter.md) and [How to Use This Book](front/how-to-use.md).
2. Open [The 90-Day Roadmap](companion/roadmap.md) and begin with **Day 1**.
3. Keep a notebook for exercises, and use the [Progress Tracker](companion/progress-tracker.md) and
   [Vocabulary Journal](companion/vocabulary-journal.md).

> **Speak Aloud:** Speaking practice starts on Day 1. Every chapter has tasks you must say aloud — do not skip them.
{downloads}"""

DOWNLOADS = """
## Downloads

- [Printable PDF edition](downloads/english-mastery.pdf) (A4, with page numbers)
- [EPUB edition](downloads/english-mastery.epub) for e-readers and phone reading apps
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-downloads", action="store_true")
    args = ap.parse_args()

    if BOOK_SRC.exists():
        shutil.rmtree(BOOK_SRC)
    BOOK_SRC.mkdir(parents=True)
    summary = ["# Summary", "", "[Welcome](README.md)", ""]

    downloads = ""
    if not args.no_downloads and (ROOT / "english-mastery.pdf").exists():
        (BOOK_SRC / "downloads").mkdir()
        for f in ("english-mastery.pdf", "english-mastery.epub"):
            if (ROOT / f).exists():
                shutil.copy(ROOT / f, BOOK_SRC / "downloads" / f)
        downloads = DOWNLOADS
    write("README.md", convert(COVER.replace("{downloads}", downloads)))

    for src_name, out_name, title in [("01-letter.md", "front/letter.md", "A Letter Before You Begin"),
                                      ("02-how-to-use.md", "front/how-to-use.md", "How to Use This Book")]:
        write(out_name, convert((SRC / "front" / src_name).read_text(encoding="utf-8")))
        summary.append(f"[{title}]({out_name})")
    summary.append("")

    pages = 0
    for num, roman, name, chapters in PARTS:
        summary += [f"# Part {roman} — {name}", ""]
        write(f"part-{num}.md", convert((SRC / "parts" / f"part-{num}.md").read_text(encoding="utf-8")))
        summary.append(f"- [Part {roman} Introduction](part-{num}.md)")
        for n in chapters:
            title, subpages = chapter_pages(n)
            summary.append(f"- [{title}](ch{n:02d}/index.md)")
            for key, page_title in subpages[1:]:
                short = page_title.split(" — ", 1)[1]
                summary.append(f"    - [{short}](ch{n:02d}/{key}.md)")
            pages += len(subpages)
        summary.append("")

    summary += ["# Appendices", ""]
    for src_name, out_name in APPENDICES:
        text = (SRC / "appendices" / src_name).read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        write(f"appendix/{out_name}", convert(text))
        summary.append(f"- [{title}](appendix/{out_name})")
    summary += ["", "# Companion Pages", ""]
    for src_name, out_name in COMPANIONS:
        text = (ROOT / src_name).read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        write(f"companion/{out_name}", convert(text))
        summary.append(f"- [{title}](companion/{out_name})")
    write("SUMMARY.md", "\n".join(summary) + "\n")

    # theme files and book.toml
    if (OUT / "theme").exists():
        shutil.rmtree(OUT / "theme")
    shutil.copytree(THEME, OUT / "theme")
    shutil.copy(THEME.parent / "mdbook-book.toml", OUT / "book.toml")
    print(f"mdBook source written to {OUT} ({pages} chapter pages, "
          f"{len(list(BOOK_SRC.rglob('*.md')))} Markdown files)")


if __name__ == "__main__":
    main()
