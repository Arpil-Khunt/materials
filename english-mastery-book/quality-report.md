# Quality Report — English Mastery

Generated: 29 October 2026. This report lists what was produced, how it was checked, and what remains imperfect. Every number below was measured from the generated files, not estimated.

## 1. Deliverables

| File | Status | Details |
|---|---|---|
| `README.md` | Complete | How to use the book, daily routine, vocabulary journal method, progress measurement, rebuild instructions |
| `book.md` | Complete | Full textbook in one Markdown file (3.2 MB) with a linked table of contents (GitHub-style anchors) |
| `90-day-roadmap.md` | Complete | Days 1–90, each with objective, study sections, vocabulary target, speaking task, writing/grammar task, review, and completion criterion |
| `vocabulary-journal.md` | Complete | Word-card template, filled example, daily pages, 1–3–7–14–30 tracker, monthly review, topic pages |
| `progress-tracker.md` | Complete | Starting profile, can-do self-assessment (23 statements × 4 dates), weekly checklists, speaking log, fluency measurements, error log, test score tables |
| `english-mastery.pdf` | Complete | 1,451 A4 pages, about 37 MB; cover, title page, two-level contents with page numbers, PDF bookmarks, page numbers on every page after the cover |
| `english-mastery.epub` | Complete | EPUB 3 (with EPUB 2 NCX fallback), 44 content documents, cover image, nested navigation (2.2 MB) |
| `quality-report.md` | Complete | This file |

The PDF and EPUB also include the roadmap, progress tracker, and vocabulary journal as printable companion pages at the back. `book.md` contains only the textbook, because those three files are separate deliverables.

## 2. Book contents

**Front matter:** "A Letter Before You Begin" and "How to Use This Book". **Six part introductions.** **28 chapters.** **Four appendices:** A — Core Vocabulary Bank (650 entries, 4 levels, 11–13 topics per level), B — Irregular Verbs (157 verbs by pattern, with self-test), C — Grammar Quick Reference (19 sections), D — Glossary of Grammar Terms in English and Gujarati (127 terms).

Word counts below exclude Markdown table symbols.

| Ch | Title | Outline sections | Words | Exercises |
|---|---|---|---|---|
| 1 | Understanding English Sentence Structure | 9 | 16,040 | 17 |
| 2 | Parts of Speech | 11 | 14,791 | 16 |
| 3 | Pronouns, Nouns, and Determiners | 11 | 17,889 | 17 |
| 4 | Verbs and Helping Verbs | 12 | 17,307 | 18 |
| 5 | The Tense System — All 12 Tense Forms | 17 | 20,824 | 20 |
| 6 | Questions and Negatives | 10 | 16,928 | 16 |
| 7 | Articles, Prepositions, and Conjunctions | 11 | 16,699 | 16 |
| 8 | Adjectives, Adverbs, and Comparisons | 9 | 14,132 | 16 |
| 9 | Sentence Types and Sentence Building | 13 | 20,047 | 17 |
| 10 | Common Grammatical Problems | 14 | 14,797 | 25 |
| 11 | Essential Everyday Vocabulary | 10 | 17,728 | 15 |
| 12 | Emotions and Human Interaction | 12 | 14,644 | 15 |
| 13 | Conversation Vocabulary | 11 | 12,739 | 16 |
| 14 | Synonyms, Antonyms, Collocations, and Word Families | 8 | 16,004 | 16 |
| 15 | Phrasal Verbs, Idioms, and Expressions | 7 | 12,663 | 15 |
| 16 | The Vocabulary-Building System | 9 | 12,582 | 16 |
| 17 | Build Sentences Without Translating Word by Word | 8 | 12,320 | 16 |
| 18 | Pronunciation and Clarity | 12 | 12,548 | 17 |
| 19 | Everyday Conversation Practice | 12 | 13,264 | 15 |
| 20 | Fluency and Confidence | 11 | 11,547 | 16 |
| 21 | English for Software and AI Professionals | 13 | 19,365 | 15 |
| 22 | Interviews and Career Communication | 11 | 17,499 | 15 |
| 23 | Workplace Writing | 12 | 13,801 | 15 |
| 24 | Presentations and Advanced Communication | 12 | 13,456 | 14 |
| 25 | Reading and Listening Skills | 10 | 24,737 | 30 |
| 26 | Writing from Basic to Advanced | 10 | 17,230 | 19 |
| 27 | Error Correction and Revision | 12 | 15,437 | 27 |
| 28 | Final Mastery Assessment | 9 | 22,171 | 4 level assessments |

**Totals:** about 449,000 words in the 28 chapters plus about 36,500 in the front matter, part introductions, and appendices (about 485,000 words). 470 numbered exercises in Chapters 1–27, each with a matching answer section, plus 27 chapter tests with answer keys and 4 level assessments with full answer keys, listening scripts, and rubrics. The PDF contains 794 callout boxes.

Every chapter 1–27 contains, in order: Learning Objectives, Why This Matters, Before You Begin, all numbered outline sections, Common Mistakes, Remember This, Practice Exercises, Translation Practice (Gujarati→English and English→Gujarati), Sentence Correction, Speaking Activities, Answer Key, Chapter Test, Chapter Test Answers, Vocabulary Review, and Revision Schedule (1–3–7–14–30).

## 3. Validation performed

| Check | Method | Result |
|---|---|---|
| Every chapter in the outline exists | `build/validate.py` compares `source/OUTLINE.md` with the chapter files | 28/28 chapters, 4/4 appendices |
| Every outline section exists, in order | Validator checks numbered H2 headings against the outline | 0 missing, 0 out of order (306 sections) |
| Required chapter sections present, in order | Validator | 0 errors |
| Every exercise has a matching answer | Validator matches `Exercise N.k` to `Answers to Exercise N.k` | 476/476 (including Appendix A) |
| Exercise and answer item counts match | Script counts numbered items in each exercise and its answer | No mismatches except 3 flagged pairs, checked by hand — answers are given as a table or nested list, so the count differs but every item is answered |
| No content from another chapter (writers worked in parallel) | Validator rejects foreign section numbers, foreign exercise numbers, and duplicated H2s | 0 errors |
| No placeholders (TODO, TBD, "continue similarly") | Validator | 0 found |
| No emoji, no raw HTML, tables ≤ 5 columns in book sources | Validator | 0 errors |
| Leftover shell or file-writing text | Search for heredoc markers, scratch paths | 0 found |
| Vocabulary bank duplicates | Script extracts all 650 headwords | 0 duplicates |
| Roadmap matches the book | Validator: every section the roadmap names exists; every outline section is scheduled; Days 1–90 present; all 7 fields on every day; every Appendix A topic named exists | 0 errors |
| Roadmap promises exist in chapters | Spot checks: 60 prompts in 20.10, 30 errors in 10.14, worksheet in 28.8, tech pronunciation in 21.13, script in 24.12 | All present |
| PDF table of contents correct | Two-pass build reads the PDF outline and fills in real page numbers; second pass confirms no entry moved | 349/349 entries matched, 0 drift |
| PDF layout: nothing wider than the page | Chrome probe at the A4 text width (174 mm) | 0 overflowing elements in the book body |
| PDF: Gujarati renders correctly | Visual inspection of rendered pages at high zoom (conjuncts such as અંગ્રેજી, પ્રેક્ટિસ, પુસ્તક, સામાન્ય) | Correct shaping with Nirmala UI |
| PDF: Gujarati is real text, not images | Text extraction | 715 pages contain extractable Gujarati text |
| PDF: no blank pages, page numbers present | Text extraction of all 1,451 pages | 0 blank pages; page number found on every page after the cover |
| PDF fonts embedded | Font resources listed | Segoe UI, Georgia, Nirmala UI, Consolas (subsets embedded) |
| Callout boxes styled correctly | HTML check after build | 794 callouts, 0 unlabelled, 0 merged (a merging bug was found and fixed during review) |
| EPUB structure | `mimetype` first and stored; every XHTML/OPF/NCX parses as XML; manifest complete; navigation links resolve | 0 errors; 349/349 navigation links resolve |
| Visual review of sample PDF pages | Cover, contents, part page, chapter opener, grammar tables, callouts, pronunciation tables, email templates, vocabulary bank, answer keys | Readable, consistent; no clipped text |

How to re-run: `build/.venv/Scripts/python build/validate.py` (structure), `build/.venv/Scripts/python build/build.py` (outputs), `build/.venv/Scripts/python build/check_overflow.py` (layout), `build/.venv/Scripts/python build/render_pages.py english-mastery.pdf 1 50 200` (render pages to PNG for inspection).

## 4. Tools used

- **Python 3.14** with `markdown` (Markdown → HTML), `pypdf` (reading the PDF outline for page numbers and for checks) and `pypdfium2` (rendering pages to images for visual review). All are small and installed only in `build/.venv`.
- **Google Chrome 156, headless**, to print the HTML to PDF. Chrome supports CSS page-number margin boxes and named pages, and generates PDF bookmarks from the headings.
- The EPUB is assembled with Python's standard library (`zipfile`, `xml.etree`).
- Pandoc and LaTeX were not installed. They were not needed and were not installed.

## 5. Known limitations

1. **No human review yet.** All content, including every Gujarati sentence, IPA transcription, and answer key, was written and checked by AI writers working to a shared style guide, then checked automatically and spot-checked. A fluent Gujarati speaker should read the Gujarati, and an experienced English teacher should look through the answer keys. Mistakes are possible in a book of this size. Treat any answer that seems wrong as something to check, not something to memorise.
2. **The book is very long.** Most chapters are longer than the original style-guide targets because of full answer keys, tables, and many examples. The result is 1,451 pages. The 90-day roadmap selects what to do each day, but some days (especially in Chapters 5, 9, and 25) contain more than two hours of material. Falling a day or two behind is expected and fine. The PDF is about 37 MB.
3. **Listening practice has no audio.** Listening tasks use printed scripts (to be read aloud by a friend, or recorded and replayed) and free external resources (BBC Learning English, VOA Learning English, TED and TED-Ed, podcasts). These resources exist at the time of writing, but their availability can change.
4. **IPA uses General American.** British forms are shown only where the difference matters. Pronunciation guidance is accurate for widely understood international English, but it is not a substitute for listening to real speakers.
5. **EPUB Gujarati font.** The EPUB does not embed a Gujarati font, because the Windows Nirmala UI font may not be redistributed. Modern Android, iOS, and desktop readers display Gujarati with their own fonts; some older e-ink readers may not. The EPUB was checked structurally but not with the official EPUBCheck tool, which was not installed.
6. **Cross-references to exercises are mostly by section, not exercise number.** The roadmap says, for example, "Ch 5 exercises on 5.4–5.5", and section 28.8 points to chapter sections and "Practice Exercises". The learner finds the exact exercises by their titles. Every section reference was checked automatically.
7. **Gendered Gujarati forms.** Some Gujarati first-person examples use masculine verb forms (ગયો, કરતો). Chapter 5 notes this; other chapters avoid gendered forms where possible.
8. **The build is set up for Windows.** On macOS or Linux, use `build/.venv/bin/python` and install a Gujarati font such as Noto Sans Gujarati; the CSS already lists it as a fallback.
9. **Word counts in `build/validate.py`** include Markdown table symbols, so they are about 10–15% higher than the prose counts in section 2.

## 6. Incomplete content

None. Every planned chapter, section, exercise, answer key, chapter test, assessment, appendix, and companion file exists, and the validator reports 0 errors. The limitations above concern review and polish, not missing content.
