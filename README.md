# idea

Personal **idea inbox** skill for coding agents.

Capture a rough idea in seconds. Add notes over time. Run **steered research**
with an explicit focus and depth (`map` or `deep`) — never a black-box “finish
the whole idea”. Process is logged on the idea so you always see how findings
were produced.

## Install

```bash
npx skills add danielclausmeyer/skills -g
```

List skills without installing:

```bash
npx skills add danielclausmeyer/skills -l
```

Install for specific agents:

```bash
npx skills add danielclausmeyer/skills -g -a claude-code cursor
# or all discovered agents:
npx skills add danielclausmeyer/skills -g -a '*' -y
```

Update:

```bash
npx skills update idea -g
# or:
npx skills add danielclausmeyer/skills -g -y
```

## Usage

| Intent | Examples |
|--------|----------|
| Capture | `/idea check code for OWASP issues with AI` · „merk dir die idee …“ |
| List | `/idea list` · „welche ideen habe ich?“ |
| Show | `/idea show owasp` |
| Note | `/idea note owasp eher CI auf Diffs` · „ergänze die idee …“ |
| Hint | `/idea hint owasp OWASP ASVS` |
| Focus | `/idea focus owasp skill-scanner integration` |
| Research (map) | `/idea research owasp --depth map` · „nur landscape zu …“ |
| Research (deep) | `/idea research owasp --focus skill-scanner --depth deep` |
| Match | `/idea match` · „hast du eine passende idee zu …?“ |
| Archive | `/idea archive 2026-08-05-…` |
| Reindex | `/idea reindex` · rebuild `INDEX.md` from all idea files |

`INDEX.md` is **derived** from `inbox/` + `archive/` frontmatter. After every
create/edit/archive the agent must rebuild it (script
`skills/idea/scripts/rebuild-index.py`). If the table looks wrong, run reindex.

### Research depths

| Depth | Result |
|-------|--------|
| **map** (default) | Landscape: options, tradeoffs, open questions. No build. |
| **deep** | One focus: sources, synthesis, recommendation. Still no product implementation. |

Each research run appends a **Research log** entry (scope-in/out, steps, findings,
sources, next move) and may write an artifact under `~/.agents/ideas/work/<id>/`.

Spike / full plan / build are **not** part of this skill version — ask for a
normal implementation task separately if you want code.

## Where ideas are stored

Ideas are **local per user**, not in this repository:

```
~/.agents/ideas/
  INDEX.md
  inbox/
  archive/
  work/<id>/          # research artifacts
```

Override:

```bash
export IDEAS_HOME=~/my-ideas
```

On capture, the skill records `captured_from` (git root or cwd) so match can
tie ideas back to a workspace without storing secrets from the repo.

## Layout of this repo

```
skills/
  idea/
    SKILL.md
    references/
      idea-template.md
      research-log-template.md
```

Compatible with the open [skills](https://skills.sh) CLI (`npx skills add …`).

## License

MIT
