# REL 110 Syllabus Website — Editing Guide

This is a plain HTML/CSS/JavaScript website. There's no build step, no
installs, and no command line needed to edit it — just open the file in a
text editor, change the text, save, and refresh your browser.

## Files

```
syllabus website/
├── index.html      ← all the syllabus content lives here
├── css/styles.css   ← colors, fonts, spacing (rarely needs editing)
├── js/tabs.js        ← makes the tabs work (you shouldn't need to touch this)
├── js/whats-next.js  ← powers the "What's next?" button
└── README.md         ← this file
```

**You will do almost all of your editing inside `index.html`.**

## Known placeholders to fill in

Search `index.html` for `<mark>` to find these:

- **Room** (`Course Information & Contact` tab, and the schedule's "Last
  day of classes" note) — you said you'd look this up and send it over.
- **The open/flex day on Mon. 4/26** (last row before finals in the
  Weekly Schedule) — Spring 2027's calendar gives this course one more
  MWF session than the Fall 2024 original had slots for 39 sessions. It's
  left open for you to decide how to use (extra review, a buffer day, etc).
- **The Spring Recess estimate (Fri. 3/26–Mon. 3/29)** — based on
  Furman's historical Good Friday/Easter Monday closure pattern, not yet
  confirmed against an official Spring 2027 calendar. Double-check this
  once Furman publishes it and adjust the schedule if needed.

## How to edit the content

1. Open `index.html` in any text editor (TextEdit in plain-text mode,
   VS Code, Notepad, etc.).
2. Save the file, then open `index.html` in your browser (double-click it,
   or drag it into a browser window) to see your changes.

### Editing a table (grading breakdown, schedule, rubric)

Tables are built from repeating blocks that look like this:

```html
<tr><td>1</td><td>Mon. 1/11</td><td>Introduction to the Course</td><td>...</td><td>RRJ 1*</td><td>Classes begin</td></tr>
```

Each `<tr>...</tr>` is one row. Each `<td>...</td>` inside it is one cell.
To edit a class session, find its row (search the date) and edit the text
inside the `<td>` tags.

### Editing a policy block

Policies live in blocks like this — just edit the text between the tags:

```html
<div class="policy-block">
  <h3>Course Activity Recordings</h3>
  <p>Your policy text goes here.</p>
</div>
```

### The Projects tab

The Religious Pilgrimage Group Project and Interfaith Dialogue Simulation
assignment details and rubrics live together on their own tab so they're
self-contained. The Graded Elements and Rubrics tabs link over to it
wherever a short summary used to be enough.

## Updating the print PDF

The `print-pdf/` folder (not included in this copy) builds a matching
printable PDF from the same content. If you want a new PDF after editing
`index.html`, ask Claude to regenerate it, or:

1. Edit the matching text in `print-pdf/rel110_data.py` (schedule rows) or
   `print-pdf/build_rel110.py` (everything else).
2. Run `python3 print-pdf/build_rel110.py` to regenerate the intermediate
   HTML.
3. Render it to PDF with headless Chrome and check no page's content
   overflows its fixed 11in print box before sharing.

## Publishing the site

This site is static, so you can host it almost anywhere for free:

- **GitHub Pages** — push this folder to a GitHub repo and enable Pages in
  the repo settings (same process used for your other course sites).
- **Your university's web space** — many schools give faculty a personal
  web folder (ask your IT department).
- **Netlify / Vercel** — drag-and-drop the folder onto their dashboard.

You can also just email students the `index.html` file, or post it to your
LMS (Moodle) as a file — it will open correctly in any browser without
needing to be "hosted" anywhere.

## Accessibility notes (please keep these intact)

This site was built to meet WCAG accessibility guidelines for students
with disabilities:

- Tabs work with keyboard navigation (arrow keys, Home/End) and are
  announced correctly by screen readers.
- There's a "Skip to main content" link for keyboard users.
- Color contrast between text and backgrounds meets AA standards.
- Tables use proper header cells (`<th scope="col">`) so screen readers
  can announce column headers with each cell.
- The print stylesheet forces black-on-white text for anyone who prints
  the syllabus.
- The decorative globe/compass background is marked `aria-hidden="true"`
  so screen readers skip over it entirely — it's purely visual.

If you add new content, try to:
- Keep heading levels in order (don't skip from `<h2>` to `<h4>`).
- Use real table markup (`<table>`, `<tr>`, `<td>`) for tabular data
  rather than trying to fake it with spaces or line breaks.

## Changing colors or fonts

Open `css/styles.css` and look at the top of the file, inside the `:root {
... }` block. Every color used on the site is defined there once — change
a value there and it updates everywhere that color is used. (The variable
names `--saffron` and `--maroon` are inherited from the shared stylesheet
template across your course sites and now hold teal/indigo values instead
— just ignore the names and look at the hex codes.)
