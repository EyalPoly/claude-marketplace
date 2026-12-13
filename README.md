# eyal-toolbox

A personal [Claude Code plugin marketplace](https://code.claude.com/docs/en/plugin-marketplaces): the skills and plugins I use across projects, installable with two commands on any machine.

| Plugin | What it does | Lives in |
| --- | --- | --- |
| `plan-walkthrough` | Alongside every implementation plan, design spec or architecture proposal, Claude also produces a visual, engineer-oriented walkthrough page: pipeline and module diagrams, build order, decisions, risks and what it needs from you. | this repo, `plugins/plan-walkthrough/` |
| `capturing-browser-traffic` | Reverse-engineer an undocumented HTTP API by recording a real browser flow to HAR, then extracting request and response shapes with secrets redacted. | its own repo, [EyalPoly/capturing-browser-traffic](https://github.com/EyalPoly/capturing-browser-traffic) |

## Add the marketplace

In a Claude Code session:

```text
/plugin marketplace add EyalPoly/claude-marketplace
```

or from a shell: `claude plugin marketplace add EyalPoly/claude-marketplace`.

Claude Code clones over SSH when `ssh -T git@github.com` works and falls back to HTTPS otherwise. On a machine with no GitHub SSH key, `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` skips the SSH attempt.

## Install a plugin

```text
/plugin install plan-walkthrough@eyal-toolbox
/plugin install capturing-browser-traffic@eyal-toolbox
```

Then run `/reload-plugins` or start a new session.

- `plan-walkthrough` triggers on its own whenever Claude finishes a plan or spec, or when you ask to see a plan visually. To run it by hand: `/plan-walkthrough:plan-walkthrough`.
- `capturing-browser-traffic` needs Python and Playwright: `pip install playwright && playwright install chromium`. If you copied the skill into `~/.claude/skills/` before, delete that copy after installing the plugin, or the same skill loads twice.

## Updates and versions

Third-party marketplaces don't auto-update by default. Either turn auto-update on under `/plugin` → Marketplaces → `eyal-toolbox`, or update by hand:

```text
/plugin marketplace update eyal-toolbox
```

No plugin here sets a `version`, so each one's version is the commit SHA of the repo it comes from, and every pushed commit is a new version: no bump needed. `plan-walkthrough` follows this repo's commits; `capturing-browser-traffic` follows its own repo's default branch. `claude plugin validate` warns about the missing version; that is expected.

If you ever add `version` to a `plugin.json`, installed copies update only when you bump it. Don't set it both there and in the `marketplace.json` entry; `plugin.json` wins and the validator warns.

## Work on it locally

On the machine where you edit these plugins, add the local folder instead of GitHub:

```bash
claude plugin marketplace add ~/claude-marketplace
```

Plugins with a relative-path source then load in place from this folder: edits apply at the next session or `/reload-plugins`, with no extra step. A user can't register two marketplaces with the same name, so remove the GitHub one first (`claude plugin marketplace remove eyal-toolbox`; this also uninstalls its plugins).

Validate after every change:

```bash
claude plugin validate .
claude plugin validate ./plugins/plan-walkthrough
```

## Add a skill or plugin

A skill that lives in this repo:

1. Create `plugins/<name>/.claude-plugin/plugin.json` with at least `name` (kebab-case, matching the folder) and `description`; leave `version` out so each commit counts as an update.
2. Put the skill at `plugins/<name>/skills/<name>/SKILL.md`, with supporting files beside it.
3. Add an entry to `.claude-plugin/marketplace.json`: `{ "name": "<name>", "source": "./plugins/<name>", "description": "…" }`. The entry `name` must equal the `plugin.json` name.
4. Run `claude plugin validate .`, commit, push.

A plugin that lives in its own GitHub repo: add an entry whose `source` points at it, as `capturing-browser-traffic` does:

```json
{ "name": "<name>", "source": { "source": "url", "url": "https://github.com/EyalPoly/<repo>.git" }, "description": "…" }
```

Add `"ref"` (a branch or tag) or `"sha"` (a full commit) to hold it on one version. A repo whose skills sit in `skills/<skill>/SKILL.md` loads as a plugin without a `plugin.json`; the marketplace entry then serves as its manifest.

To rename or remove a plugin without breaking installs, add a top-level `"renames": { "<old>": "<new or null>" }` map to `marketplace.json`.

## Layout

```text
.claude-plugin/marketplace.json          the catalog: marketplace name, owner, plugin entries
plugins/plan-walkthrough/
  .claude-plugin/plugin.json             manifest (name, description)
  skills/plan-walkthrough/
    SKILL.md                             when to run and the steps
    references/page-skeleton.html        page template: tokens, classes, an example plan
    references/diagram-patterns.md       three SVG patterns and the geometry rules
    references/checklist.md              pre-handover checklist
    scripts/check_page.py                static check for a finished page
```
