---
name: plan-walkthrough
description: Turn an implementation plan, design spec or architecture proposal into a visual, engineer-oriented walkthrough, one self-contained HTML page with hand-drawn SVG diagrams of the pipeline, module map and data flow, plus build order, decisions, risks and what is needed from the user. Use it every time you finish writing or materially revising a plan, spec, RFC or design doc, in any project, before handing it over. That includes right after superpowers:writing-plans or superpowers:brainstorming saves its file, and after a review changes the plan. Also use it when the user asks to explain, visualize or diagram a plan or its architecture, or says things like "explain the plan", "show me the plan visually", "walk me through this plan", "what's the shape of this", "I can't follow this plan" or "this plan is too long". Skip it only for a short to-do list in chat with no plan or spec file behind it.
---

# Plan walkthrough

The user is a software engineer. A long task-by-task plan hides the technical shape they need to judge: which parts talk to which, where the costly or non-deterministic step sits, which boundary must hold, and what can be built in parallel. A walkthrough page shows that shape in one scroll, so they can approve or push back on the architecture without reading every task. They want one next to every plan, in every project.

The walkthrough adds to the plan. It never replaces the plan file, and it never delays writing it.

## Where it fits with other skills

1. Write and save the plan or spec, following whatever skill produced it.
2. Run that skill's self-review or review, and apply the fixes.
3. Build the walkthrough from the saved file (steps below).
4. Hand over both together: the plan path, the walkthrough link or path, a one-line summary, then the plan skill's own hand-over question. When that skill prescribes a message (for example superpowers:writing-plans asks which execution method to use), keep its wording and add the link. Ask once, not twice.

When the plan changes materially later (review feedback, a new task, a changed decision), update the same walkthrough: same file path, or the same artifact URL. A stale walkthrough is worse than none.

If you cannot write files yet (a read-only planning mode), say in one line that the walkthrough follows, and build it first thing after the plan is accepted.

## Step 1: Read the plan, collect the facts

Read the whole plan file now, even if you just wrote it. Summaries from memory drift from what the file says. If the plan cites a spec, read the parts that matter for "decisions the spec left open".

Collect, in a scratch note:

- purpose in one paragraph, and the plan's place in a larger series if it is one of several
- every task: number, title, files, what it produces, how it is proved, which tasks it depends on
- components or modules and who calls whom
- the main data or control flow, including the expensive, external or non-deterministic step (AI model, paid API, payment provider, human step)
- boundaries that must not be crossed (secrets, personal data, trust zones, prod versus test)
- how success is measured: tests, acceptance criteria, scoring
- decisions with their reasons, risks, open questions, and what a review changed, if one happened

Count from the file, not by eye. Use `grep -c` for task headings, and list the distinct file paths before you state a file count. Re-add every total you print. If a number is not in the plan, leave it out or write "not stated". Never estimate one.

## Step 2: Pick the output channel

**When this session has an `Artifact` tool:** follow that tool's own rules. For a new walkthrough its first call is `quickstart` with intent `other`. Load the `artifact-design` and `artifact-diagramming` skills before writing (a quickstart result that carries the page-design guidance stands in for `artifact-design`). Build a plain HTML page from the skeleton, write it where the Artifact tool says (usually the scratchpad), and publish it. Title it with a 2 to 4 word name such as "Order Service Plan". Put the one-sentence summary in `description`. To update it in a later session, find it with the Artifact tool's `list`, `read` it, and publish to its `url`.

**When there is no `Artifact` tool, or publishing fails:** write the page next to the plan as `<plan-name>.walkthrough.html` and report its absolute path. Prepend the four document lines given at the top of the skeleton, because outside the Artifact wrapper the page needs its own doctype and charset. Handle the file the way the project handles its plans: if plans stay untracked, so does this file. Never stage or commit it unless the user asks.

Artifacts start private, but still leave secrets, credentials, tokens, internal hostnames and personal data out of the page. If the user described the plan as sensitive, write the local file and ask before publishing anything.

## Step 3: Build the page

Copy [references/page-skeleton.html](references/page-skeleton.html), replace the example content, and delete sections that do not apply. Keep its tokens, fonts and classes: it is the look the user approved, so where generic design advice disagrees with it, the skeleton wins. The page contract of the Artifact tool (allowed hosts, gutters, both themes, phone width) always applies.

Sections, in this order. Drop any that does not apply rather than padding it.

| Section | Contents |
| --- | --- |
| Header | 2 to 4 word title, one-paragraph purpose, 3 or 4 plain facts (tasks, files, deploys, cost), section nav |
| Where it fits | roadmap strip, only when the plan is one of several |
| The core idea | one pipeline or data-flow diagram showing who decides what (model versus code, client versus server), then two panels listing each side's decisions |
| Module map | components with dependency arrows, and what can be built independently |
| Runtime flow | the main request, data or state flow, only when it differs from the pipeline |
| How success is measured | tests, acceptance criteria or scoring, and what is not covered |
| Build order | collapsible task cards grouped in phases; each card shows files, what it produces, how it is proved; each phase heading states dependencies and what can run in parallel |
| Decisions | choices the plan makes that the spec left open, each with its reason |
| Risks and unknowns | ranked High, Medium, Low, each with what limits it |
| What review changed | only if a review happened |
| What I need from you | the execution choice the plan skill offers, your recommendation with one reason, and any open question |
| Footer | the plan path, plus the spec path if there is one |

For a design spec or proposal with no task list, replace Build order with the options considered, and draw the difference between them, not one box per option.

## Diagrams

Hand-write inline SVG. Before drawing, read [references/diagram-patterns.md](references/diagram-patterns.md), which has the three patterns that work and the geometry that keeps labels readable.

- Give every diagram a `viewBox`, put it in a `figure` inside a `.scroll` container (horizontal scroll with a minimum width, so a phone scrolls instead of shrinking text), and add a `figcaption` and an `aria-label` that state the same single claim.
- Label every arrow with what flows along it: `token`, `priced lines`, `writes`, `on miss`. The one exception is a module map, where every arrow means "imports"; say that once in the caption.
- Colours have a fixed meaning, stated in a legend above the figure: teal for deterministic code, amber for the costly or non-deterministic step (AI model, paid API, external provider), slate blue for data in or out, red for a boundary that must not be crossed. Use the CSS tokens and `currentColor`, never literal colours, so both themes work.
- Pitfalls from the first walkthrough: keep arrow labels to one to three words; leave at least 60px between boxes that carry a labelled arrow; route elbow arrows through free corridors, never across a box or another label; draw trust boundaries explicitly as a red dashed arrow or line with a short label.

## Writing

- Plain, direct sentences. No em-dash asides, no marketing tone, no "seamless" or "robust".
- Name things the way the engineer will meet them in code: file names, functions, tables, endpoints, commands.
- Every number comes from the plan and is re-counted. Say plainly what is unknown, and which task resolves it.
- Keep each section's intro to one or two sentences. The diagram carries the explanation.

## Step 4: Check, then hand over

Go through [references/checklist.md](references/checklist.md), and run the static check on the page file:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/check_page.py" <page.html>
```

Fix every error and every warning that applies. Then hand over, for example:

> Plan saved to `docs/plans/2026-01-15-order-service.md`, walkthrough at <link>. 9 tasks in 4 phases; the payment provider call is the one external, paid step, and card numbers never reach our servers. Which execution approach would you prefer?
