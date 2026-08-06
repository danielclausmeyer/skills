# Research log entry template

Append one block per research run under `## Research log` in the idea file.
Do not remove older entries.

```markdown
### YYYY-MM-DDTHH:MM — <map|deep> — focus: <topic>

**Auftrag:** <what the user asked for this run>

**Scope-In:**
- <in scope>

**Scope-Out:**
- <explicitly not done>

**Schritte:**
1. <what the agent actually did>
2. …

**Findings:**
- <bullet findings; keep scannable>

**Quellen:**
- <urls or doc paths consulted>

**Empfehlung:**
- <recommendation + brief why>

**Nicht entschieden:**
- <open points for the user>

**Artefakt:** work/<id>/NN-….md  <!-- or "—" if none -->

**Nächster sinnvoller Zug:** map | deep | note | stop
```

## Depth cheat sheet

| Depth | Allowed | Forbidden |
|-------|---------|-----------|
| `map` | Landscape, options, tradeoffs, open questions, next-focus suggestion | Implementation, long design, multi-focus sprawl |
| `deep` | Single-focus sources, synthesis, recommendation, risks | Product code, PRs, tickets, depth self-upgrade |

## Artifact naming

Under `$IDEAS_HOME/work/<id>/`:

- `01-map.md`
- `02-deep-<focus-slug>.md`
- `03-deep-<other-focus>.md`

Use the next free `NN` prefix. Link the path in `**Artefakt:**`.
