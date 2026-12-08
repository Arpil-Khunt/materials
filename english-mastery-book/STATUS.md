# Project Status (for resuming work)

All content and deliverables are complete (29 October 2026). See quality-report.md.

Pipeline: source/*.md -> build/build.py -> book.md, english-mastery.pdf, english-mastery.epub
Checks: build/validate.py (structure), build/check_overflow.py (layout), build/render_pages.py (visual)

To edit the book: change files in source/, run the validator, then rebuild.
