"""Build the English Mastery book: book.md, english-mastery.pdf, english-mastery.epub.

Usage (from english-mastery-book/):
    build/.venv/Scripts/python build/build.py            # everything
    build/.venv/Scripts/python build/build.py --no-pdf   # skip PDF
    build/.venv/Scripts/python build/build.py --no-epub  # skip EPUB

Requirements: Python 3.10+, `markdown` and `pypdf` (see build/requirements.txt), and
Google Chrome or Microsoft Edge (used headless to print HTML to PDF).
"""
import argparse
import html
import html.entities
import re
import shutil
import subprocess
import sys
import time
import uuid
import zipfile
from pathlib import Path

import markdown
from markdown.extensions.toc import slugify_unicode

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source"
BUILD = ROOT / "build"
OUT = BUILD / "out"

TITLE = "English Mastery"
SUBTITLE = "From Beginner to Confident and Professional Communicator"
TAGLINE = "A Practical English Learning Guide for Gujarati-Speaking Learners"
AUTHOR = "Prepared for Personal Learning"

PARTS = [
    (1, "I", range(1, 5)),
    (2, "II", range(5, 11)),
    (3, "III", range(11, 17)),
    (4, "IV", range(17, 21)),
    (5, "V", range(21, 25)),
    (6, "VI", range(25, 29)),
]
COMPANIONS = ["90-day-roadmap.md", "progress-tracker.md", "vocabulary-journal.md"]
APPENDICES = ["appendix-a-vocabulary-bank.md", "appendix-b-irregular-verbs.md",
              "appendix-c-grammar-reference.md", "appendix-d-glossary.md"]

CALLOUTS = {
    "Remember This": "remember", "ગુજરાતી સમજ": "gujarati", "Common Mistake": "mistake",
    "Tip": "tip", "Speak Aloud": "speak", "Professional Tip": "pro",
    "Indian English Note": "indian", "Natural vs Correct": "natural", "Note": "note",
}
CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]


# --------------------------------------------------------------------------- sources
def source_files(companions=False):
    """Ordered list of (key, kind, path). Companion files are printed at the back of the
    PDF/EPUB but are not part of book.md (they are separate deliverables)."""
    files = []
    for p in sorted((SRC / "front").glob("*.md")):
        files.append((p.stem, "front", p))
    for num, roman, chapters in PARTS:
        files.append((f"part-{num}", "part", SRC / "parts" / f"part-{num}.md"))
        for c in chapters:
            files.append((f"ch{c:02d}", "chapter", SRC / "chapters" / f"ch{c:02d}.md"))
    for name in APPENDICES:
        files.append((name.split("-")[0] + "-" + name.split("-")[1], "appendix",
                      SRC / "appendices" / name))
    if companions:
        for name in COMPANIONS:
            files.append(("companion-" + name.split(".")[0], "companion", ROOT / name))
    missing = [str(p) for _, _, p in files if not p.exists()]
    return [f for f in files if f[2].exists()], missing


# --------------------------------------------------------------------------- markdown
def github_slug(text, seen):
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    s = s.replace(" ", "-")
    base, n = s, seen.get(s, 0)
    if n:
        s = f"{base}-{n}"
    seen[base] = n + 1
    return s


def preprocess(text):
    text = text.replace("_____", "@@BLANK@@")
    return text


def postprocess(h):
    h = h.replace("@@BLANK@@", '<span class="blank"></span>')

    # Python-Markdown merges callouts separated only by a blank line into one blockquote;
    # split them again wherever a new paragraph starts with a known callout label
    labels = "|".join(re.escape(k) for k in sorted(CALLOUTS, key=len, reverse=True))
    split_re = re.compile(rf"</p>\s*<p><strong>((?:{labels}):?)</strong>")

    def split_bq(m):
        return split_re.sub(r"</p>\n</blockquote>\n<blockquote>\n<p><strong>\1</strong>", m.group(0))
    h = re.sub(r"<blockquote>(?:(?!<blockquote>).)*?</blockquote>", split_bq, h, flags=re.S)

    def callout(m):
        label = m.group(1).strip().rstrip(":")
        cls = CALLOUTS.get(label)
        if not cls:
            for k, v in CALLOUTS.items():
                if label.startswith(k):
                    cls = v
                    break
        cls = cls or "note"
        return (f'<blockquote class="callout callout-{cls}">\n<p><strong class="callout-label">'
                f'{m.group(1)}</strong>')
    h = re.sub(r"<blockquote>\s*<p><strong>([^<]+)</strong>", callout, h)

    # tables -> wrapped
    h = h.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # exercise / answer headings
    h = re.sub(r'<h3 id="([^"]+)">(Exercise [^<]+)</h3>', r'<h3 class="exercise" id="\1">\2</h3>', h)
    h = re.sub(r'<h3 id="([^"]+)">(Answers to [^<]+)</h3>', r'<h3 class="answer" id="\1">\2</h3>', h)
    h = re.sub(r'<h2 id="([^"]+)">(Answer Key|Chapter Test Answers)</h2>',
               r'<h2 class="answer-key" id="\1">\2</h2>', h)
    h = re.sub(r'<h2 id="([^"]+)">(Chapter Test)</h2>', r'<h2 class="chapter-test" id="\1">\2</h2>', h)
    # chapter H1
    h = re.sub(r'<h1 id="([^"]+)">Chapter (\d+): ([^<]+)</h1>',
               r'<h1 class="chapter-title" id="\1"><span class="chapter-num">Chapter \2</span>'
               r'<span class="sep">: </span><span class="chapter-name">\3</span></h1>', h)
    h = re.sub(r'<h1 id="([^"]+)">Appendix ([A-Z]): ([^<]+)</h1>',
               r'<h1 class="chapter-title" id="\1"><span class="chapter-num">Appendix \2</span>'
               r'<span class="sep">: </span><span class="chapter-name">\3</span></h1>', h)
    # Wrong / Right labels (outside <pre>)
    parts = re.split(r"(<pre>.*?</pre>)", h, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(^|[>\s(])(Wrong|Incorrect):", r'\1<span class="lbl-wrong">\2:</span>', parts[i])
        parts[i] = re.sub(r"(^|[>\s(])(Right|Correct|Better|More natural):",
                          r'\1<span class="lbl-right">\2:</span>', parts[i])
    return "".join(parts)


def convert(text, prefix):
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"slugify": lambda v, sep: f"{prefix}-" + slugify_unicode(v, sep),
                                   "toc_depth": "1-3"}},
        output_format="xhtml",
    )
    body = md.convert(preprocess(text))
    return postprocess(body), md.toc_tokens


def flatten(tokens):
    for t in tokens:
        yield t
        yield from flatten(t.get("children", []))


# --------------------------------------------------------------------------- book.md
def build_book_md(files):
    out = [f"# {TITLE}\n", f"## {SUBTITLE}\n", f"*{TAGLINE}*\n", f"{AUTHOR}\n", "---\n",
           "## Table of Contents\n"]
    body = []
    for key, kind, path in files:
        body.append(path.read_text(encoding="utf-8").strip() + "\n")
        body.append("\n---\n")
    # GitHub-style anchors; the title-block headings come first in the document
    seen2 = {}
    for t in [TITLE, SUBTITLE, "Table of Contents"]:
        github_slug(t, seen2)
    toc_lines = []
    for key, kind, path in files:
        in_code = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("```"):
                in_code = not in_code
            m = None if in_code else re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
            if m:
                level, title = len(m.group(1)), m.group(2)
                slug = github_slug(title, seen2)
                if level == 1:
                    indent = "" if kind in ("part", "front", "appendix") else "    "
                    toc_lines.append(f"{indent}- [{title}](#{slug})")
                elif level == 2 and re.match(r"^\d+\.\d+\s", title):
                    toc_lines.append(f"        - [{title}](#{slug})")
    out.append("\n".join(toc_lines) + "\n\n---\n")
    out.extend(body)
    (ROOT / "book.md").write_text("\n".join(out), encoding="utf-8")
    return len(re.findall(r"\S+", "\n".join(body)))


# --------------------------------------------------------------------------- HTML
def cover_html():
    return f"""
<section class="cover">
  <div class="cover-inner">
    <div class="cover-glyphs"><span>Aa</span><span class="guj">અ</span></div>
    <div class="cover-rule"></div>
    <div class="cover-title">{TITLE.upper()}</div>
    <p class="cover-subtitle">{SUBTITLE}</p>
    <p class="cover-tagline">{TAGLINE}</p>
    <div class="cover-levels">
      <span>Grammar</span><span>Vocabulary</span><span>Pronunciation</span>
      <span>Speaking</span><span>Professional English</span>
    </div>
    <p class="cover-author">{AUTHOR}</p>
  </div>
</section>
<section class="title-page">
  <div class="tp-title">{TITLE}</div>
  <p class="tp-subtitle">{SUBTITLE}</p>
  <p class="tp-tagline">{TAGLINE}</p>
  <p class="tp-guj">ગુજરાતી ભાષી શીખનારાઓ માટે અંગ્રેજી શીખવાની વ્યવહારુ માર્ગદર્શિકા</p>
  <p class="tp-author">{AUTHOR}</p>
  <div class="tp-contents">
    <p>Six parts &#183; Twenty-eight chapters &#183; Four appendices</p>
    <p>Includes the 90-day study roadmap, progress tracker, and vocabulary journal
       as printable companion pages at the back of the book.</p>
  </div>
</section>
"""


def toc_html(entries, pages):
    rows = []
    for e in entries:
        p = pages.get(e["id"], "")
        p = str(p) if p != "" else "&#160;&#160;&#160;"
        rows.append(f'<li class="toc-{e["kind"]}"><a href="#{e["id"]}"><span class="toc-t">'
                    f'{e["title"]}</span><span class="toc-leader"></span><span class="toc-p">'
                    f'{p}</span></a></li>')
    return ('<section class="toc"><h1 class="toc-heading" id="contents">Contents</h1><ul>'
            + "\n".join(rows) + "</ul></section>")


def collect(files):
    sections, entries = [], []
    for key, kind, path in files:
        body, tokens = convert(path.read_text(encoding="utf-8"), key)
        sections.append((key, kind, path, body, tokens))
        for t in flatten(tokens):
            name = html.unescape(re.sub(r"<[^>]+>", "", t["name"]))
            if t["level"] == 1:
                k = {"part": "part", "front": "front", "appendix": "appendix",
                     "companion": "appendix"}.get(kind, "chapter")
                entries.append({"id": t["id"], "title": html.escape(name), "kind": k, "raw": name})
            elif t["level"] == 2 and kind == "chapter" and re.match(r"^\d+\.\d+\s", name):
                entries.append({"id": t["id"], "title": html.escape(name), "kind": "section", "raw": name})
    return sections, entries


def full_html(sections, entries, pages, css_href="style.css"):
    parts = [cover_html(), toc_html(entries, pages)]
    for key, kind, path, body, tokens in sections:
        parts.append(f'<section class="file file-{kind}" id="file-{key}">\n{body}\n</section>')
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/>
<title>{TITLE} — {SUBTITLE}</title>
<link rel="stylesheet" href="{css_href}"/>
</head><body>
{''.join(parts)}
</body></html>"""


# --------------------------------------------------------------------------- PDF
def find_chrome():
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    for name in ("google-chrome", "chromium", "chrome", "msedge"):
        if shutil.which(name):
            return shutil.which(name)
    return None


def chrome_print(chrome, html_path, pdf_path):
    profile = BUILD / ".chrome-profile"
    profile.mkdir(exist_ok=True)
    cmd = [chrome, "--headless=new", "--disable-gpu", "--no-first-run",
           f"--user-data-dir={profile}", "--no-pdf-header-footer",
           "--generate-pdf-document-outline", "--run-all-compositor-stages-before-draw",
           "--virtual-time-budget=20000", f"--print-to-pdf={pdf_path}", html_path.as_uri()]
    if pdf_path.exists():
        pdf_path.unlink()
    t = time.time()
    subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=1800)
    if not pdf_path.exists():
        raise RuntimeError("Chrome did not produce a PDF")
    print(f"  printed {pdf_path.name} in {time.time() - t:.0f}s")


def chrome_screenshot(chrome, html_path, png_path, w=794, h=1123):
    profile = BUILD / ".chrome-profile"
    cmd = [chrome, "--headless=new", "--disable-gpu", f"--user-data-dir={profile}",
           "--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size={w},{h}", f"--screenshot={png_path}",
           html_path.as_uri()]
    subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    return png_path.exists()


def outline_pages(pdf_path):
    from pypdf import PdfReader
    reader = PdfReader(str(pdf_path))
    result = {}

    def walk(items):
        for it in items:
            if isinstance(it, list):
                walk(it)
            else:
                try:
                    title = norm(it.title)
                    result.setdefault(title, reader.get_destination_page_number(it) + 1)
                except Exception:
                    pass
    walk(reader.outline)
    return result, len(reader.pages)


def norm(s):
    # Chrome builds outline titles from rendered text (uppercased, line-wrapped), so compare
    # letters and digits only
    return re.sub(r"[^0-9a-z઀-૿]", "", s.lower())


def build_pdf(sections, entries, chrome):
    OUT.mkdir(exist_ok=True)
    shutil.copy(BUILD / "style.css", OUT / "style.css")
    html_path = OUT / "book.html"
    pdf_tmp = OUT / "pass1.pdf"
    # pass 1: placeholder page numbers
    placeholder = {e["id"]: "000" for e in entries}
    html_path.write_text(full_html(sections, entries, placeholder), encoding="utf-8")
    print("PDF pass 1 ...")
    chrome_print(chrome, html_path, pdf_tmp)
    found, n = outline_pages(pdf_tmp)
    pages, missing = {}, []
    for e in entries:
        p = found.get(norm(e["raw"]))
        if p is None:
            missing.append(e["raw"])
        else:
            pages[e["id"]] = p
    print(f"  outline entries: {len(found)}, TOC entries matched: {len(pages)}/{len(entries)}")
    if missing:
        print("  unmatched TOC entries:", missing[:10])
    # pass 2: real numbers (same width as the placeholders, so layout does not move)
    html_path.write_text(full_html(sections, entries, pages), encoding="utf-8")
    print("PDF pass 2 ...")
    final = ROOT / "english-mastery.pdf"
    chrome_print(chrome, html_path, OUT / "pass2.pdf")
    found2, n2 = outline_pages(OUT / "pass2.pdf")
    drift = [e["raw"] for e in entries if e["id"] in pages and found2.get(norm(e["raw"])) != pages[e["id"]]]
    if drift:
        print(f"  WARNING: {len(drift)} TOC entries moved between passes: {drift[:5]}")
    shutil.copy(OUT / "pass2.pdf", final)
    print(f"  english-mastery.pdf: {n2} pages")
    return n2, len(pages), len(entries), drift


# --------------------------------------------------------------------------- EPUB
def xhtml_safe(s):
    def ent(m):
        name = m.group(1)
        if name in ("amp", "lt", "gt", "quot", "apos"):
            return m.group(0)
        cp = html.entities.name2codepoint.get(name)
        return f"&#{cp};" if cp else m.group(0)
    s = re.sub(r"&([a-zA-Z]+);", ent, s)
    s = s.replace("<br>", "<br />").replace("<hr>", "<hr />")
    return s


def build_epub(sections, entries, chrome):
    import xml.etree.ElementTree as ET
    OUT.mkdir(exist_ok=True)
    book_id = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "english-mastery-book"))
    css = (BUILD / "epub.css").read_text(encoding="utf-8")
    docs = []                                   # (filename, title, xhtml)
    id_to_file = {}

    def page(title, body):
        return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
                '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
                f'lang="en" xml:lang="en"><head><meta charset="utf-8"/><title>{html.escape(title)}</title>'
                '<link rel="stylesheet" type="text/css" href="style.css"/></head>'
                f'<body>{xhtml_safe(body)}</body></html>')

    title_body = (f'<section class="titlepage" epub:type="titlepage"><h1>{TITLE}</h1><p class="sub">{SUBTITLE}</p>'
                  f'<p class="tag">{TAGLINE}</p><p class="guj">ગુજરાતી ભાષી શીખનારાઓ માટે અંગ્રેજી શીખવાની '
                  f'વ્યવહારુ માર્ગદર્શિકા</p><p class="author">{AUTHOR}</p></section>')
    docs.append(("title.xhtml", TITLE, page(TITLE, title_body)))
    for key, kind, path, body, tokens in sections:
        fname = f"{key}.xhtml"
        first = next(iter(flatten(tokens)), {"name": key})
        title = html.unescape(re.sub(r"<[^>]+>", "", first["name"]))
        docs.append((fname, title, page(title, f'<section class="file-{kind}">{body}</section>')))
        for t in flatten(tokens):
            id_to_file[t["id"]] = fname
    errors = []
    for fname, _, x in docs:
        try:
            ET.fromstring(x.encode("utf-8"))
        except ET.ParseError as e:
            errors.append(f"{fname}: {e}")

    # nav
    nav_items, open_part, open_ch = [], False, False
    lines = []
    for e in entries:
        href = f'{id_to_file.get(e["id"], "title.xhtml")}#{e["id"]}'
        if e["kind"] in ("front", "part", "appendix"):
            if open_ch:
                lines.append("</ol></li>"); open_ch = False
            if open_part:
                lines.append("</ol></li>"); open_part = False
            if e["kind"] == "part":
                lines.append(f'<li><a href="{href}">{e["title"]}</a><ol>'); open_part = True
            else:
                lines.append(f'<li><a href="{href}">{e["title"]}</a></li>')
        elif e["kind"] == "chapter":
            if open_ch:
                lines.append("</ol></li>")
            lines.append(f'<li><a href="{href}">{e["title"]}</a><ol>'); open_ch = True
        else:
            lines.append(f'<li><a href="{href}">{e["title"]}</a></li>')
    if open_ch:
        lines.append("</ol></li>")
    if open_part:
        lines.append("</ol></li>")
    # remove empty <ol></ol>
    nav_ol = re.sub(r"<ol></ol>", "", "\n".join(lines))
    nav = ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
           'xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><meta charset="utf-8"/>'
           '<title>Contents</title><link rel="stylesheet" type="text/css" href="style.css"/></head><body>'
           f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>{nav_ol}</ol></nav></body></html>')
    try:
        ET.fromstring(nav.encode("utf-8"))
    except ET.ParseError as e:
        errors.append(f"nav.xhtml: {e}")

    # NCX (EPUB 2 fallback): top-level entries only
    ncx_points = []
    order = 1
    for e in entries:
        if e["kind"] == "section":
            continue
        href = f'{id_to_file.get(e["id"], "title.xhtml")}#{e["id"]}'
        ncx_points.append(f'<navPoint id="np{order}" playOrder="{order}"><navLabel><text>{e["title"]}</text>'
                          f'</navLabel><content src="{href}"/></navPoint>')
        order += 1
    ncx = ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
           f'<head><meta name="dtb:uid" content="{book_id}"/></head><docTitle><text>{TITLE}</text></docTitle>'
           f'<navMap>{"".join(ncx_points)}</navMap></ncx>')

    # cover image
    cover_ok = False
    if chrome:
        cover_page = OUT / "cover.html"
        cover_page.write_text('<!DOCTYPE html><html><head><meta charset="utf-8"/><link rel="stylesheet" '
                              'href="style.css"/><style>body{margin:0}</style></head><body>'
                              + cover_html().split('<section class="title-page">')[0] + "</body></html>",
                              encoding="utf-8")
        shutil.copy(BUILD / "style.css", OUT / "style.css")
        cover_ok = chrome_screenshot(chrome, cover_page, OUT / "cover.png")

    manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
                '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
                '<item id="css" href="style.css" media-type="text/css"/>']
    spine = []
    if cover_ok:
        manifest.append('<item id="cover-image" href="cover.png" media-type="image/png" properties="cover-image"/>')
        manifest.append('<item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>')
        spine.append('<itemref idref="cover"/>')
    for i, (fname, _, _) in enumerate(docs):
        manifest.append(f'<item id="d{i}" href="{fname}" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="d{i}"/>')
    spine.insert(1 if cover_ok else 0, '<itemref idref="nav"/>')
    modified = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    opf = ('<?xml version="1.0" encoding="utf-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" '
           'unique-identifier="bookid" xml:lang="en"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
           f'<dc:identifier id="bookid">{book_id}</dc:identifier><dc:title>{TITLE}: {SUBTITLE}</dc:title>'
           f'<dc:creator>{AUTHOR}</dc:creator><dc:language>en</dc:language><dc:language>gu</dc:language>'
           f'<dc:description>{TAGLINE}</dc:description>'
           f'<meta property="dcterms:modified">{modified}</meta>'
           + ('<meta name="cover" content="cover-image"/>' if cover_ok else "") +
           f'</metadata><manifest>{"".join(manifest)}</manifest><spine toc="ncx">{"".join(spine)}</spine></package>')
    epub = ROOT / "english-mastery.epub"
    with zipfile.ZipFile(epub, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml",
                   '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                   '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
                   '</rootfiles></container>', compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/nav.xhtml", nav, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/toc.ncx", ncx, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/style.css", css, compress_type=zipfile.ZIP_DEFLATED)
        if cover_ok:
            z.write(OUT / "cover.png", "OEBPS/cover.png", compress_type=zipfile.ZIP_DEFLATED)
            z.writestr("OEBPS/cover.xhtml",
                       '<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
                       'xmlns:epub="http://www.idpf.org/2007/ops"><head><title>Cover</title><style>body{margin:0;'
                       'text-align:center}img{max-width:100%;max-height:100%}</style></head><body>'
                       '<section epub:type="cover"><img src="cover.png" alt="English Mastery cover"/></section>'
                       '</body></html>', compress_type=zipfile.ZIP_DEFLATED)
        for fname, _, x in docs:
            z.writestr(f"OEBPS/{fname}", x, compress_type=zipfile.ZIP_DEFLATED)
    print(f"  english-mastery.epub: {len(docs)} documents, cover={'yes' if cover_ok else 'no'}, "
          f"XML errors={len(errors)}")
    for e in errors[:20]:
        print("   ", e)
    return len(docs), errors


# --------------------------------------------------------------------------- main
def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--no-epub", action="store_true")
    args = ap.parse_args()

    files, missing = source_files()
    if missing:
        print("WARNING: missing source files:", *missing, sep="\n  ")
    words = build_book_md(files)
    print(f"book.md written ({words:,} words from {len(files)} source files)")
    sections, entries = collect(source_files(companions=True)[0])
    chrome = find_chrome()
    if not chrome:
        print("WARNING: Chrome/Edge not found — skipping PDF and EPUB cover")
    if not args.no_pdf and chrome:
        build_pdf(sections, entries, chrome)
    if not args.no_epub:
        build_epub(sections, entries, chrome)


if __name__ == "__main__":
    main()
