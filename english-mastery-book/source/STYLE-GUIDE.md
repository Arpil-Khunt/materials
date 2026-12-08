# Writer's Style Guide — English Mastery

Every chapter writer must follow this guide exactly. The build script (Markdown → HTML →
PDF/EPUB) and the validator (`build/validate.py`) depend on these conventions.

## 1. The learner

- Adult, first language **Gujarati**, studied in Gujarati medium, lives in/around Ahmedabad.
- Works in a **software / AI** environment. Studies ~2 hours a day.
- Speaking is weak and confidence is low. Knows little grammar terminology.
- Goal: use English confidently in daily life and at work, without translating every sentence.

Write like an excellent, warm, patient teacher sitting next to this learner. Never shame
mistakes. Encourage. Explain **why**, not just **what**.

## 2. Language and voice

- Write explanations in **simple, clear English**: short sentences, common words. Introduce a
  grammar term only after explaining the idea, then use the term consistently.
- Use **natural Gujarati in Gujarati script** for difficult ideas, key rules and translations.
  Write modern, everyday Gujarati as an educated Ahmedabad speaker writes it — not heavily
  Sanskritised. Common English loanwords (office, laptop, meeting, bug, deadline) may stay in
  English inside Gujarati sentences, which is how people actually speak.
- Use transliteration (Roman Gujarati, e.g. "hu office jau chhu") ONLY for pronunciation help or
  side-by-side word-order comparison.
- Teach **contemporary, natural English**. Distinguish clearly between *grammatically correct*,
  *natural*, *polite*, and *formal*. When several natural options exist, show several.
- Treat Indian English respectfully. Explain when an Indian English expression may confuse
  international colleagues (e.g. "do the needful", "prepone", "revert back", "I have a doubt")
  and give the widely understood alternative — never call Indian English "wrong" or inferior;
  say "less clear internationally" or "more widely understood alternative".
- **Spelling:** British spelling (colour, organise, centre, practise [verb] / practice [noun],
  behaviour) — this matches Indian schooling. Mention American spelling where it matters at
  work. Keep technical terms as used in industry ("program", "analyze" in a product name, etc.
  only if quoting).
- **IPA:** use General American by default, written between slashes: /ˈkɒfi/ is British,
  /ˈkɑːfi/ is American — show both only when the difference matters. Also give a simple
  respelling for beginners where helpful: "comfortable (KUMF-tuh-bul)".
- Use Indian names and contexts: Riya, Karan, Meera, Neha, Dev, Sameer, Anjali, Priya, Rohan,
  Mr. Shah, Mrs. Patel, Ms. Desai, Hetal, Jignesh, Krupa, Parth. Places: Ahmedabad, Prahladnagar,
  SG Highway, Navrangpura, Maninagar, Law Garden, Kankaria Lake, Sabarmati Riverfront, Gandhinagar,
  GIFT City, Vadodara, Surat, Mumbai, Bengaluru. Contexts: family, chai, Navratri, Uttarayan,
  rickshaw, BRTS, metro, college, office, stand-ups, code reviews, clients in the US/UK.
- **No emoji** anywhere (they break PDF rendering).
- Do not invent statistics or cite fake studies. For memory/learning research, describe ideas
  generally ("research on memory shows that spaced review helps") without fake numbers.

### Standard Gujarati grammar terms (use consistently)

| English term | Gujarati |
|---|---|
| sentence | વાક્ય |
| subject | કર્તા |
| verb | ક્રિયાપદ |
| object | કર્મ |
| complement | પૂરક |
| noun | નામ (સંજ્ઞા) |
| pronoun | સર્વનામ |
| adjective | વિશેષણ |
| adverb | ક્રિયાવિશેષણ |
| preposition | નામયોગી (અંગ્રેજીમાં શબ્દની આગળ આવે) |
| conjunction | સંયોજક (ઉભયાન્વયી) |
| interjection | ઉદ્ગાર / કેવળપ્રયોગી |
| article | આર્ટિકલ (a, an, the) |
| determiner | નિર્ધારક (determiner) |
| tense | કાળ |
| present / past / future | વર્તમાન / ભૂત / ભવિષ્ય |
| continuous | ચાલુ |
| perfect | પૂર્ણ |
| helping verb | સહાયકારક ક્રિયાપદ |
| modal verb | મોડલ ક્રિયાપદ (can, should...) |
| singular / plural | એકવચન / બહુવચન |
| question / negative | પ્રશ્નાર્થ / નકારાત્મક |
| active / passive voice | કર્તરિ / કર્મણિ પ્રયોગ |
| clause | ઉપવાક્ય |
| phrase | શબ્દસમૂહ |

## 3. File and heading structure (STRICT)

- One file per chapter: `source/chapters/chNN.md` (two digits: ch01 … ch28).
- Line 1: `# Chapter N: Title` — exactly this format, title as in OUTLINE.md.
- Use `##` (H2) for the main sections, `###` (H3) for subsections, `####` (H4) rarely.
  Never use `#` anywhere else in the file.
- Required H2 sections, **in this order** (exact text):

```
# Chapter N: Title
## Learning Objectives
## Why This Matters
## Before You Begin
## N.1 ...            <- all numbered content sections from OUTLINE.md
## N.2 ...
...
## Common Mistakes
## Remember This
## Practice Exercises
## Translation Practice
## Sentence Correction
## Speaking Activities
## Answer Key
## Chapter Test
## Chapter Test Answers
## Vocabulary Review
## Revision Schedule
```

- **Exercises:** every exercise is an H3 with a unique number: `### Exercise N.k — Title (Easy)`
  where the level is `(Easy)`, `(Medium)` or `(Challenging)`. Exercises may appear under
  `## Practice Exercises`, `## Translation Practice`, `## Sentence Correction`,
  `## Speaking Activities` (speaking tasks also numbered as exercises), and occasionally inside
  content sections ("Quick Check"). Number them sequentially through the chapter: N.1, N.2, …
- **Every exercise has a matching answer heading** under `## Answer Key`:
  `### Answers to Exercise N.k` — same numbers, same order. For open tasks (speaking, free
  writing), the "answer" is a model answer plus a checklist/rubric. Never skip one.
- `## Chapter Test` contains 20–40 mixed items (H3 subparts allowed: `### Part A — Grammar` …)
  with points, total marks and a pass mark. `## Chapter Test Answers` gives every answer with
  short explanations.
- `## Revision Schedule` uses the 1–3–7–14–30 day pattern (Day 1, Day 3, Day 7, Day 14, Day 30
  after studying) with concrete tasks referring to this chapter's sections and exercises.
- Chapter 28 (assessments) and the appendices have their own structure (see their briefs).

## 4. Markdown conventions (the build depends on these)

- Blank line before and after every heading, list, table, and callout.
- Lists: `-` for bullets, `1.` for numbered. **Nested lists must be indented 4 spaces.**
- **Tables:** pipe tables with a header row and `|---|` separator. Maximum 5 columns. Keep
  cell text short (one sentence max). No line breaks or lists inside cells. No empty header.
- **Blanks** in fill-in exercises: write exactly `_____` (five underscores). Never use other
  runs of underscores.
- **Callout boxes:** a blockquote whose first line starts with one of these bold labels:

```
> **Remember This:** ...
> **ગુજરાતી સમજ:** ...
> **Common Mistake:** ...
> **Tip:** ...
> **Speak Aloud:** ...
> **Professional Tip:** ...
> **Indian English Note:** ...
> **Natural vs Correct:** ...
> **Note:** ...
```

  A callout may have several lines/paragraphs; prefix every line with `>` and use `>` alone
  for blank lines inside it. Do not use blockquotes for anything else.
- **Wrong vs right:** write `Wrong: *I am agree.*` / `Right: *I agree.*` — or use a table with
  columns `Wrong | Right | Why`. Mark wrong sentences with the word "Wrong" (not just a cross
  symbol).
- **Dialogues:** each line is its own paragraph (blank line between lines):

```
**Riya:** Hi! Are you new here?

**Karan:** Yes, I joined last week.
```

- **Examples with translation:** either a table `| English | ગુજરાતી |` or a numbered list
  `1. She works in Ahmedabad. — તે અમદાવાદમાં કામ કરે છે.`
- Bold for key terms on first use; *italics* for example words inside explanations.
- No raw HTML, no images, no footnotes, no code blocks except where showing a template
  (email/message templates and journal templates may use plain fenced blocks ```` ``` ````).
- No links to external URLs except well-known free resources in Ch 25/16 (write the site name
  and domain in plain text, e.g. "BBC Learning English (bbc.co.uk/learningenglish)").
- No "TODO", "TBD", "...and so on" placeholders, and never "[continue similarly]". Write the
  real content.

## 5. Depth and quantity

- Substantial grammar chapters: 6,000–11,000 words. Vocabulary/speaking/professional
  chapters: 5,000–9,000 words. Quality first — no padding, no obscure words.
- Each grammar content section: explanation → structure/rule (often a table) → examples
  (easy → harder; everyday + professional) → Gujarati explanation callout where useful →
  mini common-mistake note where relevant.
- At least 15–25 examples per substantial grammar chapter (most will have far more).
- Practice: at least 6 exercises under `## Practice Exercises` across Easy/Medium/Challenging,
  with 8–15 items each, in varied formats (fill-in, transformation, matching-by-writing,
  ordering words, choose-and-explain, short writing, dialogue completion). Do not make
  everything multiple-choice.
- `## Translation Practice`: at least one Gujarati→English exercise (10+ items) and one
  English→Gujarati exercise (6+ items). Gujarati sentences must be natural.
- `## Sentence Correction`: at least 12 realistic incorrect sentences (many typical of Gujarati
  speakers).
- `## Speaking Activities`: 3–6 tasks done ALOUD (read aloud, answer-aloud questions,
  role-plays, 1-minute talks, record-yourself), with clear instructions and success criteria.
- **Answer keys explain**: for each item give the answer, and for tricky items a short reason
  and why a common wrong answer is wrong. Where several answers are acceptable, list them.
- Double-check every answer. Every exercise item must have a valid answer.

## 6. Accuracy checklist (do this before finishing)

1. Headings follow Section 3 exactly; all OUTLINE sections present and numbered.
2. Every `### Exercise N.k` has `### Answers to Exercise N.k`, same order, same item count.
3. All English examples are natural and correct; all Gujarati translations are accurate and
   natural.
4. No emoji, no raw HTML, no TODOs, tables ≤ 5 columns.
5. Run: `python english-mastery-book/build/validate.py --file english-mastery-book/source/chapters/chNN.md`
   and fix every error it reports.

## 7. Writing large files reliably

Chapters are long. Write a chapter in several chunks: create the file with the `Write` tool
(first part), then append further parts with Bash using a quoted heredoc, e.g.

```
cat >> "english-mastery-book/source/chapters/ch05.md" <<'CHAPTER_EOF'
...markdown...
CHAPTER_EOF
```

Use the quoted delimiter `'CHAPTER_EOF'` so nothing is expanded. Files must be UTF-8.
