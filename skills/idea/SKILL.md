---
name: idea
description: >
  Capture, list, show, and match personal product/engineering ideas in a durable
  local inbox without elaborating them yet. Use when the user wants to remember
  an idea, runs /idea, says "merk dir die idee", "idee speichern", "idee notieren",
  "welche ideen habe ich", "zeig idee", "hast du eine passende idee",
  "check my ideas", or asks whether stored ideas apply to the current problem or repo.
---

# Idea Inbox

Fast personal idea capture for coding agents. Store a seed (and optional hints),
add a short interpretation, stop. No research, no design doc, no tickets until
the user promotes an idea later.

## Storage (generic, local, never in this skill repo)

Ideas live on the **user's machine**, not in the skill package:

```
~/.agents/ideas/
  INDEX.md
  inbox/
    YYYY-MM-DD-<slug>.md
  archive/
    YYYY-MM-DD-<slug>.md
```

Rules:

- Default root: `~/.agents/ideas` (expand `~` to the user home directory).
- Override with env `IDEAS_HOME` when set (absolute or `~/…` path).
- Create `inbox/`, `archive/`, and `INDEX.md` on first write if missing.
- Never commit idea files into a project repo or this skill repo.
- Never invent ideas the user did not provide.
- Idea body language follows the **user's language** (as they write and think).
  Skill instructions stay in English for the agent.

## Idea file format

Each idea is one markdown file with YAML frontmatter:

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

## Next when promoted
- 1–3 bullets for later research / skill / ticket work
```

### Field guide

| Field | Values / notes |
|-------|----------------|
| `id` | `YYYY-MM-DD-<slug>` matching filename stem |
| `status` | `inbox` \| `researching` \| `ready` \| `done` \| `parked` |
| `tags` | lowercase kebab or single words |
| `projects` | optional repo/product names, e.g. `[voffice]` — empty = general |
| `scope` | `general` \| `project` \| `repo-agnostic` |

Template: [references/idea-template.md](references/idea-template.md)

## INDEX.md

Keep a short index at `$IDEAS_HOME/INDEX.md`. Rebuild or patch it whenever an idea is created, status-changed, or archived.

```markdown
# Ideas Index

| id | title | status | tags | projects | updated |
|----|-------|--------|------|----------|---------|
| 2026-08-05-example | Example title | inbox | security | | 2026-08-05 |
```

Only index rows — no full bodies.

## Modes

Detect the mode from the user message / `/idea` arguments.

### 1. Capture (default)

Triggers: `/idea …`, "merk dir die idee", "idee speichern", a short idea with optional bullets/links.

Steps:

1. Resolve `$IDEAS_HOME` (env or `~/.agents/ideas`). Ensure `inbox/` exists.
2. Build `id` = today UTC or local date + slug from title (ascii kebab, max ~60 chars).
3. Write `inbox/<id>.md` with Seed, Interpretation, Hints, optional Open questions / Next.
4. Update `INDEX.md`.
5. Reply briefly: path, title, 1–2 sentence interpretation, confirm **no research done**.

Capture rules:

- Keep seed close to the user's words.
- Hints stay as bullets/links — **do not open URLs**, do not search the web.
- Interpretation is a hypothesis, not a commitment.
- If only a one-liner is given, still write a useful interpretation.
- Optional context: current repo name may go into `projects` only if clearly related; ask only if ambiguous and it matters.

### 2. List

Triggers: `/idea list`, "welche ideen", "list ideas".

1. Read `INDEX.md` (or scan `inbox/` + `archive/` frontmatter if index missing).
2. Default: `status: inbox` (and maybe `researching`). Include archive only if asked.
3. Filters if provided: tag, project, status, text query.
4. Show a compact table: id, title, status, tags, projects, updated.

### 3. Show

Triggers: `/idea show <id|slug|title fragment>`, "zeig idee …".

1. Resolve file under `inbox/` then `archive/`.
2. Print the full markdown (or a clean rendering of all sections).
3. If multiple matches, list them and ask which one.

### 4. Match (targeted, cheap)

Triggers: `/idea match`, "hast du eine passende idee", "check ideas for this", or when the user is **choosing an approach / planning** and stored ideas might help.

**Do not** match on every coding turn (fixes, commits, small refactors, pure implementation).

Cheap path (always):

1. Load `INDEX.md` only (titles, tags, projects, status).
2. Filter: prefer `inbox` / `researching`; drop `done` / `parked` unless asked.
3. Score lightly against current cwd/repo name, user problem statement, and tags.
4. If zero plausible hits → say so in one line; stop.
5. If 1–3 hits → read those full files and propose them with a one-line "why it fits".
6. Do **not** start research or implementation unless the user asks.

Cost intent: one small index read; full files only for candidates. Avoid loading the entire inbox body every time.

### 5. Archive / status (light)

Triggers: `/idea archive <id>`, "idee erledigt", status change.

1. Move file to `archive/` when archiving, or update `status` in place.
2. Refresh `INDEX.md`.
3. Confirm.

### 6. Research / promote (not automatic)

Only when the user explicitly frees an idea for research or skill/design work:

- May open stored URLs and search using the Hints.
- Still ask before creating tickets, OpenSpec changes, or new skills.

## Slash command shapes

```
/idea <seed text…>              → capture
/idea list [filter]             → list
/idea show <id|query>           → show
/idea match [problem text]      → match
/idea archive <id>              → archive
```

Natural language in the user's language is equally valid.

## Agent compatibility

This skill is installable via the open skills CLI and works with agents that load `SKILL.md` from standard skill directories (e.g. `~/.agents/skills`, `~/.claude/skills`, `~/.grok/skills`, project-local variants).

Data path stays agent-agnostic under `~/.agents/ideas` (or `IDEAS_HOME`).

## Hard rules

- Capture is cheap and local; never block on network.
- Do not mix this inbox with agent "memory" / `/remember` systems unless the user asks.
- Do not leak idea contents into git commits, PRs, or shared project docs unless the user explicitly wants that.
- Prefer updating INDEX on every mutation so `match` stays fast.
- If `$IDEAS_HOME` is unreadable/unwritable, report the error and stop; do not silently use another path.
