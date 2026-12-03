# Diagram patterns

Three patterns cover most plans. Each snippet relies on the classes in `page-skeleton.html` (`.n.code`, `.n.ai`, `.n.io`, `.e`, `.e.warn`, `.band`, `.l`, `.warnt`, `.aitag`, `.mk`), so it themes itself in light and dark. Copy the closest one and change coordinates, never colours.

## Geometry that keeps labels readable

- **Text widths.** At 13px bold (`.t`) allow about 7.5px per character; at 11px (`.s`) about 6px; at 10.5px (`.l`) about 5.6px. A box must be at least `characters x width + 16` wide. If it is not, shorten the text, not the font.
- **Spacing.** A row of 120px boxes on a 190px pitch leaves a 70px gap: room for an arrow label of about 11 characters. Where a band (`.band.ai`) surrounds a node, the gap shrinks by 12px on each side, so use a one-word label there.
- **Label position.** Horizontal arrow: label centred on the gap, 8px above the line (`text-anchor="middle"`). Vertical arrow: label 8 to 10px to the right of the line (`text-anchor` start).
- **Arrow ends.** End the path 2px short of the target's edge. The marker (`refX="9"`) puts the tip on the endpoint.
- **Elbows.** Route horizontal, then vertical, with every segment in an empty corridor. Before finishing, check each segment's x and y range against every box and every label. The usual corridors are above the main row, below it, and between two columns.
- **Marker ids.** Ids are global to the page. Give each SVG its own (`ar1`, `ar2`, `ar1w` for the red one), or arrows pick up another figure's marker.
- **Width.** `.scroll svg` has `min-width: 760px`, so a phone scrolls the figure instead of shrinking its text. For a viewBox narrower than about 700, set a smaller `style="min-width: …px"` on that SVG.
- **Boundaries.** Draw the boundary itself: a red dashed arrow (`.e.warn` with the red marker) for "this data goes only there", or `<rect class="e warn" …>` for a zone that must not be entered. Label it in a few words with `.warnt`.

## 1. Pipeline row with a paid step and a boundary

Use for the core idea: what goes in, who transforms it, what comes out, and which single step costs money or is non-deterministic.

```html
<svg viewBox="0 0 900 230" role="img" aria-label="Pipeline: input is prepared by code, sent to the paid model, validated by code and stored. Secrets go only to the model client.">
  <defs>
    <marker id="ar1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path class="mk" d="M0 0 L10 5 L0 10 z"/></marker>
    <marker id="ar1w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path class="mk warn" d="M0 0 L10 5 L0 10 z"/></marker>
  </defs>
  <rect class="n io" x="10" y="100" width="120" height="80" rx="8"/><text class="t" x="70" y="134" text-anchor="middle">Input</text><text class="s" x="70" y="154" text-anchor="middle">what arrives</text>
  <rect class="n code" x="200" y="100" width="120" height="80" rx="8"/><text class="t" x="260" y="134" text-anchor="middle">Prepare</text><text class="s" x="260" y="154" text-anchor="middle">pure code</text>
  <rect class="band ai" x="378" y="90" width="144" height="100" rx="12"/>
  <rect class="n ai" x="390" y="100" width="120" height="80" rx="8"/><text class="t" x="450" y="134" text-anchor="middle">Model</text><text class="s" x="450" y="154" text-anchor="middle">paid call</text>
  <rect class="n code" x="580" y="100" width="120" height="80" rx="8"/><text class="t" x="640" y="134" text-anchor="middle">Validate</text><text class="s" x="640" y="154" text-anchor="middle">schema check</text>
  <rect class="n io" x="770" y="100" width="120" height="80" rx="8"/><text class="t" x="830" y="134" text-anchor="middle">Store</text><text class="s" x="830" y="154" text-anchor="middle">typed rows</text>
  <path class="e" d="M130 140 H198" marker-end="url(#ar1)"/><text class="l" x="165" y="132" text-anchor="middle">raw</text>
  <path class="e" d="M320 140 H376" marker-end="url(#ar1)"/><text class="l" x="348" y="132" text-anchor="middle">prompt</text>
  <path class="e" d="M522 140 H578" marker-end="url(#ar1)"/><text class="l" x="550" y="132" text-anchor="middle">text</text>
  <path class="e" d="M700 140 H768" marker-end="url(#ar1)"/><text class="l" x="735" y="132" text-anchor="middle">rows</text>
  <text class="aitag" x="450" y="210" text-anchor="middle">only paid step</text>
  <rect class="n io" x="390" y="10" width="120" height="40" rx="8"/><text class="t" x="450" y="34" text-anchor="middle">API key</text>
  <path class="e warn" d="M450 50 V88" marker-end="url(#ar1w)"/><text class="warnt" x="460" y="74">client only, never logged</text>
</svg>
```

Every gap is 70px, including the last one, so every arrow has room for its label. When a gap comes out narrower, widen the pitch rather than drop the label.

## 2. Layered module map with a bus

Use for the module or component map. One parent fans out to many children: draw a trunk into a horizontal bus and drop to each child, instead of one diagonal per child. Label the bus once.

```html
<svg viewBox="0 0 1000 270" role="img" aria-label="main.ts calls two mid-level modules and four leaf modules; every module shares types.ts.">
  <defs><marker id="ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path class="mk" d="M0 0 L10 5 L0 10 z"/></marker></defs>
  <rect class="n code" x="350" y="10" width="240" height="44" rx="8"/><text class="t" x="470" y="30" text-anchor="middle">main.ts</text><text class="s" x="470" y="45" text-anchor="middle">the one entry point</text>
  <rect class="n code" x="130" y="90" width="200" height="44" rx="8"/><text class="t" x="230" y="117" text-anchor="middle">parse.ts</text>
  <rect class="n ai" x="620" y="90" width="200" height="44" rx="8"/><text class="t" x="720" y="117" text-anchor="middle">client.ts</text>
  <path class="e" d="M470 54 V72 H230 V88" marker-end="url(#ar2)"/>
  <path class="e" d="M470 72 H720 V88" marker-end="url(#ar2)"/>
  <path class="e" d="M470 72 V160"/>
  <path class="e" d="M100 160 H840"/>
  <path class="e" d="M100 160 V178" marker-end="url(#ar2)"/><path class="e" d="M346 160 V178" marker-end="url(#ar2)"/><path class="e" d="M593 160 V178" marker-end="url(#ar2)"/><path class="e" d="M840 160 V178" marker-end="url(#ar2)"/>
  <text class="l" x="480" y="153">also uses</text>
  <rect class="n code" x="20" y="180" width="160" height="40" rx="8"/><text class="t" x="100" y="205" text-anchor="middle">a.ts</text>
  <rect class="n code" x="266" y="180" width="160" height="40" rx="8"/><text class="t" x="346" y="205" text-anchor="middle">b.ts</text>
  <rect class="n code" x="513" y="180" width="160" height="40" rx="8"/><text class="t" x="593" y="205" text-anchor="middle">c.ts</text>
  <rect class="n code" x="760" y="180" width="160" height="40" rx="8"/><text class="t" x="840" y="205" text-anchor="middle">d.ts</text>
  <rect class="band" x="20" y="232" width="900" height="30" rx="8"/><text class="s" x="470" y="251" text-anchor="middle">types.ts: shared types every module imports</text>
</svg>
```

- The trunk runs straight down the gap between the two mid-level boxes. If a child sits under the trunk, align it with the trunk so the drop is straight.
- Mark a module that runs elsewhere (a worker, a separate process, a later plan) with `class="n code later"` (dashed outline) and say why in the caption.
- A shared-types or shared-library band along the bottom saves a dozen arrows.

## 3. Flow with a decision branch

Use for the runtime flow when one check changes the path: a cache hit, an idempotency key, a feature flag, an auth failure. Stack the steps vertically inside a dashed band named after the function, and route the branch through the corridor to the right.

```html
<svg viewBox="0 0 900 330" role="img" aria-label="handle(): a cache hit returns the stored answer; a miss calls the model, stores the raw answer and returns it.">
  <defs><marker id="ar3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path class="mk" d="M0 0 L10 5 L0 10 z"/></marker></defs>
  <rect class="n io" x="10" y="20" width="170" height="46" rx="8"/><text class="t" x="95" y="48" text-anchor="middle">Request</text>
  <rect class="band" x="250" y="4" width="300" height="316" rx="12"/><text class="l" x="262" y="18">handle(request)</text>
  <rect class="n code" x="270" y="24" width="260" height="46" rx="8"/><text class="t" x="400" y="52" text-anchor="middle">Cached answer?</text>
  <rect class="n ai" x="270" y="104" width="260" height="46" rx="8"/><text class="t" x="400" y="125" text-anchor="middle">Call the model</text><text class="s" x="400" y="140" text-anchor="middle">network, costs money</text>
  <rect class="n code" x="270" y="184" width="260" height="46" rx="8"/><text class="t" x="400" y="212" text-anchor="middle">Store the raw answer</text>
  <rect class="n code" x="270" y="264" width="260" height="46" rx="8"/><text class="t" x="400" y="292" text-anchor="middle">Resolve with current code</text>
  <rect class="n io" x="640" y="264" width="250" height="46" rx="8"/><text class="t" x="765" y="292" text-anchor="middle">Response</text>
  <path class="e" d="M180 43 H268" marker-end="url(#ar3)"/><text class="l" x="224" y="35" text-anchor="middle">input</text>
  <path class="e" d="M400 70 V102" marker-end="url(#ar3)"/><text class="l" x="410" y="90">miss</text>
  <path class="e" d="M400 150 V182" marker-end="url(#ar3)"/><text class="l" x="410" y="170">raw text</text>
  <path class="e" d="M400 230 V262" marker-end="url(#ar3)"/><text class="l" x="410" y="250">stored</text>
  <path class="e" d="M530 47 H590 V276 H532" marker-end="url(#ar3)"/><text class="l" x="600" y="150">hit: no network</text>
  <path class="e" d="M530 298 H638" marker-end="url(#ar3)"/><text class="l" x="615" y="291" text-anchor="middle">result</text>
</svg>
```

- The branch leaves the decision box on its right edge, runs down the free corridor between the band and the outputs, and re-enters the step it skips to. Its label sits beside the vertical segment, where nothing else is.
- When the branch needs more than a few words ("hit: re-resolve the stored answer with current code, no network"), put the words in the caption and keep the label to two or three.
- A third outcome (timeout, unknown, pending) gets its own small box in the corridor, with the branch's vertical line kept clear of it by at least 20px.
