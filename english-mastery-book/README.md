# English Mastery

**From Beginner to Confident and Professional Communicator**
*A Practical English Learning Guide for Gujarati-Speaking Learners*
Prepared for Personal Learning

---

This folder contains a complete English course written for one learner: a Gujarati-speaking professional in software and AI who wants to speak English confidently in everyday life and at work. It starts from the absolute basics and goes all the way to interviews, code reviews, and presentations.

> **ગુજરાતી સમજ:** આ ફોલ્ડરમાં આખો અંગ્રેજી કોર્સ છે — શરૂઆતના ગ્રામરથી લઈને ઇન્ટરવ્યૂ, code review અને પ્રેઝન્ટેશન સુધી. રોજ લગભગ બે કલાક, 90 દિવસના પ્લાન સાથે.

## What is in this folder

| File | What it is |
|---|---|
| `english-mastery.pdf` | The complete printable textbook: cover, contents with page numbers, 6 parts, 28 chapters, 4 appendices |
| `english-mastery.epub` | The same book for e-readers and phone reading apps |
| `book.md` | The complete textbook as one Markdown file (with a linked table of contents) |
| `90-day-roadmap.md` | The day-by-day study plan |
| `vocabulary-journal.md` | Word-card templates and the 1–3–7–14–30 review tracker |
| `progress-tracker.md` | Self-assessments, weekly checklists, speaking log, fluency measurements, and error log |
| `quality-report.md` | What was generated, what was checked, and known limitations |
| `mdbook/` | The book as an mdBook website project (see "The online book" below); `mdbook/book/` is the built site |
| `live/` | A single-page reader version of the book (published as a private claude.ai artifact) |
| `.github/workflows/mdbook.yml` | Builds the mdBook and publishes it to GitHub Pages |
| `source/` | The book's source files (one file per chapter) |
| `build/` | Scripts that build the PDF, EPUB, and `book.md`, and validate the content |

## How to use the book

1. **Read the two opening sections of the book** — "A Letter Before You Begin" and "How to Use This Book". They explain the boxes, labels, and chapter structure.
2. **Open `90-day-roadmap.md`** and start with Day 1. Each day tells you exactly what to study, how many words to learn, what to say aloud, what to write, and how to know you are done.
3. **Study actively.** Read a section, say the examples aloud, do the exercises in a notebook, check the Answer Key immediately, and write your mistakes in the error log.
4. **Speak every day.** Speaking aloud is mandatory from Day 1 — even on busy days. Record yourself regularly; your recordings are the best proof of progress.
5. **Review on schedule.** Every chapter ends with a revision schedule (Day 1, 3, 7, 14, 30). Every seventh day of the roadmap is a review day.

## Recommended daily routine (about 2 hours)

| Time | Activity |
|---|---|
| 25 min | Grammar and sentence formation |
| 20 min | Vocabulary learning and active recall (word cards) |
| 25 min | Speaking aloud, shadowing, or role-play |
| 20 min | Reading and listening |
| 15 min | Writing and sentence correction |
| 15 min | Revision and error-log review |

As you progress, grammar time decreases and speaking time increases — the roadmap shows how. On a busy day, do a **minimum day**: 10 minutes speaking, 10 minutes word-card review, 10 minutes of one exercise. A short day is always better than no day.

## How to build your vocabulary journal

Chapter 16 teaches the complete system; `vocabulary-journal.md` has the templates. In brief:

1. **Learn words in context.** Take new words from the chapter you are studying or from Appendix A — never from random lists.
2. **Make a word card** for each word: the word and its pronunciation, its meaning in simple English (Gujarati only if needed), one example sentence about *your* life, a common collocation, and a warning about a typical mistake.
3. **Test yourself, don't just re-read.** Look at the meaning or the Gujarati and try to say the English word and your example sentence aloud before turning the card.
4. **Review on Day 1, 3, 7, 14, and 30** after learning a word. Write the next review date on the tracker.
5. **Use the word.** A word is truly yours only when you have used it in speech and in writing. Tick the "used in speaking" box in the journal when you do.

A realistic target is 8–12 new words on a study day, plus reviews. Fewer words that you truly know are worth more than many words you forget.

## How to measure progress

`progress-tracker.md` gives you five kinds of evidence:

- **Recordings** — your Day 1 and Day 7 recordings are your baseline. Compare them with your weekly recordings and your Day 89 recording.
- **Fluency measurements** — words per minute, long pauses per minute, self-corrections, and your speaking streak, measured weekly.
- **Test scores** — 27 chapter tests (pass mark 70%) and four level assessments in Chapter 28 (Days 42, 63, 84, and 85).
- **Can-do self-assessment** — 23 real-life statements rated on Day 1, 30, 60, and 90.
- **Error log** — your mistakes by category; watch the counts fall month by month.

## What to expect

Ninety days of steady work can make you noticeably more accurate, more fluent, and more confident — especially in everyday conversations and routine work communication. It will not make you sound like a native speaker, and it does not need to. Chapter 28 (section 28.9) and the end of the roadmap explain how to keep improving after Day 90.

## The online book (mdBook)

The `mdbook/` folder is an [mdBook](https://rust-lang.github.io/mdBook/) project generated from the same sources: a searchable website with a sidebar, light and dark themes, and three pages per chapter (lessons, practice and test, answers), so the answers stay hidden until you open them.

**Read it on your computer:**

```bash
cargo install mdbook
mdbook serve mdbook --open
```

This opens the book at `http://localhost:3000`. If you don't have Rust, download a ready-made `mdbook` program from the mdBook releases page on GitHub instead of using `cargo install`. On this PC it is already at `build/tools/mdbook.exe`.

**After editing the book sources**, regenerate and rebuild:

```bash
python build/make_mdbook.py
mdbook build mdbook
```

The finished website is in `mdbook/book/`: plain HTML files that any static web host can serve.

**Host it for free on GitHub Pages:**

1. Create a GitHub repository (for example `english-mastery`) and push this folder to its `main` branch.
2. In the repository, open **Settings → Pages** and set **Source** to **GitHub Actions**.
3. The included workflow (`.github/workflows/mdbook.yml`) builds and publishes the book on every push. It will be online at `https://<your-username>.github.io/english-mastery/`.

Other hosts work too. On Netlify or Cloudflare Pages, use the build command `python build/make_mdbook.py && mdbook build mdbook` and the output directory `mdbook/book`, or simply upload the `mdbook/book/` folder.

> **Note:** A GitHub Pages site is public. Use a private host, or keep it local, if you prefer the book not to be visible to others.

## Rebuilding the PDF and EPUB

The outputs are generated from the files in `source/`. To rebuild after editing a chapter (Windows, from this folder):

```bash
python -m venv build/.venv
build/.venv/Scripts/python -m pip install -r build/requirements.txt
build/.venv/Scripts/python build/validate.py
build/.venv/Scripts/python build/build.py
```

The build needs Python 3.10+ and Google Chrome or Microsoft Edge (used in headless mode to print the PDF). Gujarati text uses the Nirmala UI font that comes with Windows. On macOS or Linux, use `build/.venv/bin/python` and install a Gujarati font such as Noto Sans Gujarati.
