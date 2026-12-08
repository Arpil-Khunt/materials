"""Build the single-page "live book" reader (english-mastery-book/live/) from the mdBook output.

Usage (from english-mastery-book/):
    python build/make_mdbook.py && build/tools/mdbook.exe build mdbook
    python build/make_live_book.py

Output:
    live/index.html        reader shell (sidebar, search, page loader)
    live/pages/<id>.json   one rendered page each
    live/search.json       full-text search index (loaded on first search)
"""
import html
import json
import posixpath
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "mdbook" / "book"
SUMMARY = ROOT / "mdbook" / "src" / "SUMMARY.md"
OUT = ROOT / "live"
SHELL = Path(__file__).resolve().parent / "live-shell.html"

WELCOME_HELP = """<h2 id="how-to-read-this-book-online">How to read this book</h2>
<ul>
<li>Open the <strong>contents</strong> on the left (the menu button on a phone) to move between parts and chapters. Each chapter has three pages: the <strong>lessons</strong>, the <strong>practice and chapter test</strong>, and the <strong>answers</strong>.</li>
<li>Use <strong>Previous</strong> and <strong>Next</strong> at the bottom of each page, or the left and right arrow keys, to turn pages.</li>
<li>Use the <strong>search</strong> box at the top to find any word, rule, or phrase in the whole book.</li>
<li>Use <strong>A−</strong> and <strong>A+</strong> to change the text size. The book follows your light or dark theme.</li>
<li>The book remembers the page you were reading on this device.</li>
</ul>
"""
DOWNLOAD_NOTE = """<h2 id="print-and-e-reader-editions">Print and e-reader editions</h2>
<p>The printable PDF (1,451 A4 pages) and the EPUB edition are in the <code>english-mastery-book</code> folder on your computer, next to the 90-day roadmap, progress tracker, and vocabulary journal.</p>
"""


def page_id(md_path):
    p = md_path[:-3] if md_path.endswith(".md") else md_path
    if p == "README":
        return "welcome"
    p = p.replace("appendix/", "").replace("companion/", "").replace("/", "-")
    return p


def parse_summary():
    nav, flat = [], []
    for line in SUMMARY.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^# (Part .+|Appendices|Companion Pages)\s*$", line)
        if m:
            nav.append({"type": "part", "title": m.group(1)})
            continue
        m = re.match(r"^(\s*)(- )?\[(.+?)\]\((.+?)\)\s*$", line)
        if not m:
            continue
        indent, bullet, title, path = m.groups()
        item = {"id": page_id(path), "title": title, "path": path}
        flat.append(item)
        if indent:
            last_chapter["children"].append(item["id"])
            nav.append({"type": "sub", **item, "parent": last_chapter["id"]})
        elif bullet:
            last_chapter = {"type": "chapter", **item, "children": []}
            nav.append(last_chapter)
        else:
            nav.append({"type": "front", **item})
    return nav, flat


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def rewrite_links(body, md_path, known):
    base = posixpath.dirname(md_path)

    def fix(m):
        href = m.group(1)
        if href.startswith("#"):
            return m.group(0)
        if re.match(r"^[a-z]+:", href):
            return f'href="{href}" target="_blank" rel="noopener"'
        target, _, anchor = href.partition("#")
        target = posixpath.normpath(posixpath.join(base, target))
        target = re.sub(r"\.html$", ".md", target)
        pid = page_id(target)
        if pid in known:
            a = f' data-anchor="{anchor}"' if anchor else ""
            return f'href="#{pid}" data-page="{pid}"{a}'
        return f'href="#" data-missing="{html.escape(href)}"'
    return re.sub(r'href="([^"]*)"', fix, body)


def main():
    nav, flat = parse_summary()
    known = {p["id"] for p in flat}
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "pages").mkdir(parents=True)
    search_pages, search_sections = [], []
    total = 0
    for idx, item in enumerate(flat):
        src = BOOK / (item["path"][:-3] + ".html")
        if item["path"] == "README.md":
            src = BOOK / "index.html"
        h = src.read_text(encoding="utf-8")
        body = h[h.index("<main>") + 6: h.rindex("</main>")].strip()
        if item["id"] == "welcome":
            body = re.sub(r'<h2 id="how-to-read-this-book-online">.*?(?=<h2 )', WELCOME_HELP, body, flags=re.S)
            body = re.sub(r'<h2 id="downloads">.*$', DOWNLOAD_NOTE, body, flags=re.S)
        body = rewrite_links(body, item["path"], known)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
        title = strip_tags(h1.group(1)) if h1 else item["title"]
        item["page_title"] = title
        (OUT / "pages" / f"{item['id']}.json").write_text(
            json.dumps({"id": item["id"], "title": title, "html": body}, ensure_ascii=False),
            encoding="utf-8")
        total += len(body)
        # search sections: split at h1/h2/h3
        search_pages.append([item["id"], title])
        parts = re.split(r'(<h[123] id="[^"]+"[^>]*>.*?</h[123]>)', body, flags=re.S)
        head_id, head_text = "", title
        for part in parts:
            m = re.match(r'<h[123] id="([^"]+)"[^>]*>(.*?)</h[123]>', part, re.S)
            if m:
                head_id, head_text = m.group(1), strip_tags(m.group(2))
                continue
            text = strip_tags(part)
            if text:
                search_sections.append([idx, head_id, head_text, text])
    (OUT / "search.json").write_text(
        json.dumps({"pages": search_pages, "sections": search_sections}, ensure_ascii=False,
                   separators=(",", ":")), encoding="utf-8")

    nav_data = [{k: v for k, v in n.items() if k in ("type", "id", "title", "children", "parent")} for n in nav]
    order = [{"id": p["id"], "title": p["page_title"]} for p in flat]
    shell = SHELL.read_text(encoding="utf-8")
    shell = shell.replace("/*__NAV__*/null", json.dumps(nav_data))
    shell = shell.replace("/*__ORDER__*/null", json.dumps(order))
    (OUT / "index.html").write_text(shell, encoding="utf-8")
    size = (OUT / "search.json").stat().st_size
    print(f"live book: {len(flat)} pages ({total / 1e6:.1f} MB HTML), search index {size / 1e6:.1f} MB, "
          f"{len(search_sections)} searchable sections")


if __name__ == "__main__":
    main()
