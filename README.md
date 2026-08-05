# idea

Personal **idea inbox** skill for coding agents.

Capture a rough idea in seconds (seed + optional hints). The agent stores it locally, adds a short interpretation of what it thinks you mean, and stops — no research, no design doc, no tickets until you promote the idea later.

## Install

```bash
npx skills add danielclausmeyer/skills -g
```

List skills in the package without installing:

```bash
npx skills add danielclausmeyer/skills -l
```

Install for specific agents:

```bash
npx skills add danielclausmeyer/skills -g -a claude-code cursor
# or all discovered agents:
npx skills add danielclausmeyer/skills -g -a '*' -y
```

Update later:

```bash
npx skills update idea -g
# or:
npx skills add danielclausmeyer/skills -g -y
```

## Usage

| Intent | Examples |
|--------|----------|
| Capture | `/idea check code for OWASP security issues with AI` · „merk dir die idee …“ |
| List | `/idea list` · „welche ideen habe ich?“ |
| Show | `/idea show owasp` |
| Match | `/idea match` · „hast du eine passende idee zu …?“ |
| Archive | `/idea archive 2026-08-05-…` |

Hints can be bullets or links; they are stored as-is. Research only happens when you explicitly free an idea for it.

## Where ideas are stored

Ideas are **local to each user**, not part of this repository:

```
~/.agents/ideas/
  INDEX.md
  inbox/
  archive/
```

Override the root with:

```bash
export IDEAS_HOME=~/my-ideas
```

Nothing under `~/.agents/ideas` is shared when colleagues install the skill.

## Layout of this repo

```
skills/
  idea/
    SKILL.md
    references/
      idea-template.md
```

Compatible with the open [skills](https://skills.sh) CLI (`npx skills add …`).

## License

MIT
