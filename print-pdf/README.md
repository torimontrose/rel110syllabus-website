# Print PDF syllabus generator

Generates the magazine-style print PDF from the exact text on the live site
(re-transcribed by hand into `rel110_data.py` / `build_rel110.py` — if the
live site's `index.html` changes, these files need to be updated to match).

## Regenerate the PDF

```
python3 build_rel110.py
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-margins \
  --print-to-pdf="REL110-Spring2027-Syllabus.pdf" --print-to-pdf-no-header \
  "file://$(pwd)/rel110-syllabus.html"
```

Output: `REL110-Spring2027-Syllabus.pdf`, plus `rel110-syllabus.html`
(intermediate, safe to ignore/delete and regenerate).

## Files

- `print-system.css` — shared component library (also used by FYW 1323,
  REL 320, and REL 224's generators; identical copy in each repo, not linked)
- `gen_schedule.py` — shared schedule-table HTML generator
- `build_rel110.py` — page layout/content for this course
- `rel110_data.py` — schedule row data, transcribed verbatim from the site

There is no cover photo for this course (none exists in the repo), so the
cover uses a small line-art globe/compass motif reproduced from the site's
own decorative SVG instead of a photograph.

## Rules this must follow (see project memory for full detail)

- White page background (ink-saving for printing) — small dark accent
  blocks (cover hero, schedule title bar) are fine to keep.
- Every line of prose/schedule content must match the live site **exactly**
  — no paraphrasing, no cuts.
- After any rebuild, verify every page's rendered content against the site
  text programmatically (extract PDF text via PyMuPDF, check for expected
  phrases + check no `.page`'s rendered content overflows its fixed 11in
  print box) before treating it as done.
