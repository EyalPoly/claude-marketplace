# Pre-handover checklist

Run the static check first; it covers the mechanical items marked (script). It expects explicit end tags (`</p>`, `</li>`, `</td>`), so write them.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/check_page.py" <page.html>
```

## Numbers

- [ ] The task count in the header equals the number of task cards, and both equal the plan's own count (`grep -c` on its task headings).
- [ ] The file count equals the distinct paths listed across the task cards. If you split it (new versus changed), the parts add up.
- [ ] Deploys, costs, durations and limits appear only if the plan states them. Anything missing says "not stated".
- [ ] Each phase heading's dependency line matches the "depends on" of its tasks, and tasks called parallel share no dependency on each other.

## Diagrams

- [ ] Every arrow is labelled with what flows, except module-map arrows, whose meaning the caption states once.
- [ ] The legend lists only colours the figure uses, with the fixed meanings: teal code, amber costly or non-deterministic, slate blue data in or out, red boundary.
- [ ] Each figure makes one claim, stated in both its caption and its `aria-label`.
- [ ] No label crosses a line, box or other label; elbow arrows run through empty corridors.
- [ ] Every trust boundary the plan relies on is drawn, not only described.
- [ ] Box text fits its box (script estimates widths), each SVG has a `viewBox`, sits in `.scroll` inside a `figure` (script), and marker ids are unique on the page (script).

## Page

- [ ] Colours come only from the tokens, never literals, so light, dark and the viewer's theme switch all work (script).
- [ ] Nothing loads from outside Google Fonts, and there is no `<script>` (script).
- [ ] Tables sit in `.tablewrap` (script). Nothing forces the page wider than 400px.
- [ ] The title is a 2 to 4 word name (script).

## Content

- [ ] Built from the saved plan file, read in this turn, not from memory.
- [ ] Sections follow the order in SKILL.md, and sections that do not apply are gone, not padded.
- [ ] Every decision has its reason, every risk its rank and what limits it.
- [ ] Sentences are plain: no em-dash asides (script), no marketing words, and things are named as they appear in code.
- [ ] No secrets, credentials, tokens, internal hostnames or personal data, even when the plan mentions them.
- [ ] The footer cites the plan path, and the spec path if there is one (script).
- [ ] "What I need from you" is present (script), offers the same execution choice as the plan skill's hand-over, and lists any open question.

## Hand-over

- [ ] Message has the plan path, the walkthrough link or absolute file path, a one-line summary, and the plan skill's question, asked once.
- [ ] On an update, the same file path or artifact URL was reused.
