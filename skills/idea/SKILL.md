---
name: idea
description: >
  Capture, list, show, note, match, and steered research for personal
  product/engineering ideas in a durable local inbox. Use when the user wants
  to remember an idea without full elaboration, runs /idea, says "merk dir die
  idee", "idee speichern", "idee notieren", "ergänze die idee", "notiz zur idee",
  "welche ideen habe ich", "zeig idee", "hast du eine passende idee",
  "check my ideas", "recherchiere die idee", "idea research", or asks whether
  stored ideas apply to the current problem or repo. Does not auto-research on
  capture; research only with explicit focus and depth (map|deep).
---

# Idea Inbox

Fast personal idea capture for coding agents. Store a seed (and optional hints),
add a short interpretation, stop. Grow ideas with notes. Research only when the
user sets a **focus** and **depth** — never as a black-box “finish the idea”.

## Storage (generic, local, never in this skill repo)

```
~/.agents/ideas/                    # or $IDEAS_HOME
  INDEX.md
  inbox/
    YYYY-MM-DD-<slug>.md
  archive/
    YYYY-MM-DD-<slug>.md
  work/
    <id>/
      01-map.md
      02-deep-<focus-slug>.md
      …
```

Rules:

- Default root: `~/.agents/ideas` (expand `~`). Override with `IDEAS_HOME`.
- Create `inbox/`, `archive/`, `work/`, and `INDEX.md` on first need.
- Never commit idea files into a project repo or this skill repo.
- Never invent ideas the user did not provide.
- Idea body language follows the **user's language**. Skill instructions stay
  in English for the agent.

## Idea file format

```markdown
---
id: 2026-08-05-owasp-ai-security-scan
title: Short human title
status: inbox
created: 2026-08-05
updated: 2026-08-05
tags: [security, owasp]
projects: []
scope: general
captured_from: /absolute/path/to/cwd-or-git-root
focus: ""
---

## Seed
Raw user idea (verbatim or lightly cleaned).

## Interpretation
2–5 sentences: what the agent believes the user means. Not a design.

## Hints
- Bullet keywords, product names, standards
- Optional URLs (stored only; do not fetch on capture)

## Open questions
- Only if useful; keep short

## Notes
### YYYY-MM-DD
- User thoughts appended over time

## Focus
Current research/attention target (optional; also in frontmatter `focus`).

## Research log
### YYYY-MM-DDTHH:MM — <depth> — focus: <topic>
**Auftrag:** …
**Scope-In:** …
**Scope-Out:** …
**Schritte:**
1. …
**Findings:** …
**Quellen:** …
**Empfehlung:** …
**Nicht entschieden:** …
**Artefakt:** work/<id>/… (if any)
**Nächster sinnvoller Zug:** map | deep | note | stop | (later: spike|plan)

## Next when promoted
- 1–3 bullets for later skill / ticket / plan work
```

Create missing sections when first needed (do not invent fake history).

### Field guide

| Field | Values / notes |
|-------|----------------|
| `id` | `YYYY-MM-DD-<slug>` matching filename stem |
| `status` | `inbox` \| `exploring` \| `researching` \| `ready` \| `done` \| `parked` |
| `tags` | lowercase words / kebab |
| `projects` | optional names, e.g. `[voffice]` |
| `scope` | `general` \| `project` \| `repo-agnostic` |
| `captured_from` | Absolute path of git root (preferred) or cwd at capture |
| `focus` | Current focus string; empty if none |

Template: [references/idea-template.md](references/idea-template.md)  
Research log shape: [references/research-log-template.md](references/research-log-template.md)

## INDEX.md (mandatory, not optional)

`INDEX.md` is a **derived** file. Idea markdown under `inbox/` and `archive/` is
the source of truth. Agents often skip a soft “refresh the index” line — treat
this as a **hard gate**:

### After every mutation

Any write that creates, edits, moves, archives, or status-changes an idea file
is **incomplete** until `INDEX.md` is rebuilt. This includes: capture, note,
hint, focus, research, status, archive.

**Do not** hand-patch a single table row if you can rebuild. Prefer the script:

```bash
python3 <dirname-of-this-SKILL.md>/scripts/rebuild-index.py
# or with explicit root:
python3 <dirname-of-this-SKILL.md>/scripts/rebuild-index.py "$IDEAS_HOME"
```

Resolve `<dirname-of-this-SKILL.md>` from the absolute path of this skill file
(system skills list / install path), not from the project cwd.

If the script is unavailable, rebuild `INDEX.md` manually by scanning every
`inbox/*.md` and `archive/*.md` frontmatter into:

```markdown
# Ideas Index

> Auto-generated from inbox/ and archive/ frontmatter.

| id | title | status | tags | projects | focus | updated |
|----|-------|--------|------|----------|-------|---------|
| 2026-08-05-example | Example | inbox | security | voffice | | 2026-08-05 |
```

### Post-mutation checklist (required)

Before replying to the user after a write:

1. Idea file saved under `inbox/` or `archive/`
2. Frontmatter `updated` set when content/status changed
3. **`INDEX.md` rebuilt** (script or full scan) — verify the idea’s `id` row exists and matches frontmatter
4. Only then send the user-facing summary

If step 3 fails, fix it before ending the turn. Never say “saved” if the index is stale.

### List / match safety

- Prefer `INDEX.md` for speed.
- If INDEX is missing, empty, or a listed id has no file (or a file has no row): **rebuild INDEX first**, then continue.
- `/idea reindex` or “index neu bauen” → run the rebuild script only and confirm row count.

## Resolve idea id

When the user passes a partial id, slug, or title fragment:

1. Search `inbox/` then `archive/` by filename and frontmatter `title` / `id`.
2. One match → use it. Multiple → list and ask. Zero → say so and stop.

## Modes

### 1. Capture (default)

Triggers: `/idea …`, "merk dir die idee", "idee speichern", short seed + optional bullets/links.

Steps:

1. Resolve `$IDEAS_HOME`. Ensure `inbox/` exists.
2. Build `id` = local date + ascii kebab slug from title (max ~60 chars).
3. Detect context:
   - `captured_from`: `git rev-parse --show-toplevel` if in a git work tree, else absolute cwd.
   - `projects`: basename of that path (or obvious product name) when clearly related; leave `[]` if unrelated/ambiguous.
   - `scope`: `project` if `projects` non-empty, else `general`.
4. Write `inbox/<id>.md` with Seed, Interpretation, Hints, optional Open questions / Next, empty Notes/Research log only if useful later (omit empty sections on first write if cleaner — add on first use).
5. **Rebuild INDEX** via `scripts/rebuild-index.py` (hard gate — capture is incomplete without it).
6. Reply briefly: path, title, interpretation (1–2 sentences), `captured_from`, confirm **no research done**.

Capture rules:

- Keep seed close to the user's words.
- Hints are bullets/links only — **do not open URLs**, do not search the web.
- Interpretation is a hypothesis, not a commitment.
- Do not start research, spikes, or implementation from capture.

### 2. List

Triggers: `/idea list`, "welche ideen".

1. Read `INDEX.md` (or scan frontmatter if missing).
2. Default: `inbox`, `exploring`, `researching`. Archive only if asked.
3. Optional filters: tag, project, status, text, focus.
4. Compact table including focus when set.

### 3. Show

Triggers: `/idea show <id|query>`, "zeig idee …".

1. Resolve file. Print full markdown (or clean section render).
2. Multiple matches → list and ask.

### 4. Note

Triggers: `/idea note <id> …`, "ergänze die idee", "notiz zur idee", "mehr gedanken zu …".

1. Resolve idea. Append under `## Notes` a dated subheading:

   ```markdown
   ### YYYY-MM-DD
   - <user content, lightly cleaned>
   ```

2. Optionally add agent clarification as a second bullet prefixed with `Interpretation:` only if it helps; do not overwrite Seed.
3. Set `updated`. **Rebuild INDEX** (hard gate).
4. Reply: what was appended + file path. **No research.**

### 5. Hint

Triggers: `/idea hint <id> …`, "hint zur idee", links/keywords ergänzen.

1. Append bullets under `## Hints` (create section if missing).
2. Do not fetch URLs. Set `updated`. **Rebuild INDEX** (hard gate).
3. Confirm briefly.

### 6. Focus

Triggers: `/idea focus <id> <topic>`, "fokus der idee …".

1. Set frontmatter `focus` to the topic string.
2. Ensure `## Focus` body matches (one short paragraph or the topic line).
3. Does **not** start research by itself. Set `updated`. **Rebuild INDEX** (hard gate).
4. Confirm focus; offer next step: `research --depth map` or `deep`.

### 7. Match (targeted, cheap)

Triggers: `/idea match`, "hast du eine passende idee", planning/approach questions where stored ideas may help.

**Do not** match on routine coding (fixes, commits, small refactors).

1. Load `INDEX.md` only.
2. Prefer active statuses; skip `done` / `parked` unless asked.
3. Score vs cwd/repo name (`captured_from` / `projects`), user problem, tags, focus.
4. Zero hits → one line; stop. 1–3 hits → read those files; one-line why each fits.
5. Do not research or implement unless asked.

### 8. Research (steered — map | deep only in this version)

Triggers: `/idea research <id> …`, "recherchiere die idee", "arbeit X an der idee aus".

**Hard rules:**

- Research runs **only** when the user explicitly asks.
- Require a **focus** (from args, existing `focus` field, or one clarifying question if missing).
- Require a **depth**: `map` or `deep`. Default to **`map`** if depth omitted.
- **Never** self-upgrade depth (map ↛ deep ↛ build).
- **Never** implement product code, open PRs, create OpenSpec/tickets, or install infra in this mode.
- One focus per run. Extra topics → list as "out of scope" and suggest a follow-up run.
- Always append a **Research log** entry to the idea file. Incomplete without it.
- Stop after the run and propose the next move; do not continue into another depth without a new user go.

#### Depth: `map`

Landscape only:

- 5–10 options / angles / sources related to the focus
- Tradeoffs in short bullets
- Open questions
- Recommended next focus for a possible `deep` run
- **No** long design, **no** prototype, **no** implementation

Write optional artifact: `$IDEAS_HOME/work/<id>/NN-map.md` (NN = next zero-padded sequence).  
Link it from the Research log (`**Artefakt:** …`).

#### Depth: `deep`

Single focus deep-dive:

- Read stored Hints/URLs and search as needed **within the focus**
- Summary of findings, recommendation + alternatives, risks
- Explicit Scope-Out
- Still **no** product implementation; no spike/build in this skill version

Write optional artifact: `$IDEAS_HOME/work/<id>/NN-deep-<focus-slug>.md`.

#### Research log entry (mandatory)

Append under `## Research log` using the structure in
[references/research-log-template.md](references/research-log-template.md).

Also set:

- `status` → `exploring` on first map if still `inbox`; → `researching` on deep (unless user set something else)
- `focus` → the focus used this run
- `updated` → today
- **Rebuild INDEX** (hard gate — research write is incomplete without it)

#### Research reply to user

1. Focus + depth used  
2. Short findings (not the whole artifact)  
3. Path to idea file + artifact path if any  
4. Scope-Out (what was not done)  
5. Suggested next: another `deep`, different focus, `note`, or `stop`  
6. Do **not** start the next step unless the user asks  

### 9. Archive / status

Triggers: `/idea archive <id>`, `/idea status <id> <status>`, "idee erledigt".

1. Archive: move to `archive/`. Or update `status` in place.
2. **Rebuild INDEX** (hard gate). Confirm.

### 10. Reindex

Triggers: `/idea reindex`, "index neu bauen", "ideas index rebuild".

1. Run `scripts/rebuild-index.py` against `$IDEAS_HOME`.
2. Report path and idea count. No other changes.

### 11. Promote / spike / plan / build (not in this version)

If the user asks to prototype, plan end-to-end, or fully implement from an idea:

- Do **not** pretend research depth covers it.
- Say that spike/plan/build are not part of this skill version yet.
- Offer a `map` or `deep` research run, or a normal implementation task **outside** the idea skill with an explicit separate go.

## Slash command shapes

```
/idea <seed text…>                         → capture
/idea list [filter]                        → list
/idea show <id|query>                      → show
/idea note <id> <text…>                    → note
/idea hint <id> <text…>                    → hint
/idea focus <id> <topic>                   → focus only (no research)
/idea research <id> [--focus t] [--depth map|deep] [extra context]
/idea match [problem text]                 → match
/idea status <id> <status>                 → status
/idea archive <id>                         → archive
/idea reindex                              → rebuild INDEX.md from disk
```

Natural language in the user's language is equally valid. Parse focus/depth from prose ("nur landscape", "map", "deep dive zu skill-scanner").

## Agent compatibility

Installable via the open skills CLI. Works with agents that load `SKILL.md` from standard skill directories. Data path: `~/.agents/ideas` or `IDEAS_HOME`.

## Hard rules

- Capture and note are local and cheap; no network required.
- Research may use network only in mode 8 with explicit user request.
- Never mix this inbox with agent memory/`/remember` unless the user asks.
- Never leak idea contents into git commits, PRs, or shared project docs unless the user explicitly wants that.
- Never silently use another path if `$IDEAS_HOME` is unreadable/unwritable — report and stop.
- **INDEX is mandatory:** after every idea-file mutation, rebuild via `scripts/rebuild-index.py` (or full frontmatter scan). Do not end the turn with a stale INDEX. Do not only hand-edit one row when a full rebuild is possible.
- Transparency over completeness: a partial map with a clear log beats a finished design without process trail.
