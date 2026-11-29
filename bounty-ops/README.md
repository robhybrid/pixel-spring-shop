# Bounty ops pipeline

Research **operations** kit for Pixel Spring / robhybrid: pick targets, stay in scope, log work, draft reports.

This is **not** a probing or exploit toolkit. Live testing stays on your accounts, inside each program’s published scope and safe harbor.

## Quick start

```bash
# See ranked queue
python3 bounty-ops/scripts/status.py

# Scaffold a scope pack for the #1 candidate
python3 bounty-ops/scripts/new_pack.py --top 1

# Or by id
python3 bounty-ops/scripts/new_pack.py --id northerntech
```

## Layout

| Path | Purpose |
|---|---|
| `candidates.json` | Source of truth for the queue |
| `QUEUE.md` | Human snapshot of priorities (regenerate via `status.py --write-queue`) |
| `packs/<id>/` | Per-program scope notes, session logs, draft reports |
| `templates/` | Blank scope pack, legal gate, report, session log |
| `scripts/` | Queue status + pack scaffolding |

## Workflow

1. **Pick** — `status.py` shows `ready` candidates by priority.
2. **Gate** — copy `templates/legal-gate.md` into the pack; confirm platform account, scope, safe harbor, test accounts.
3. **Pack** — fill `01-scope-pack.md` with in-scope assets, exclusions, and “ask first” gray areas from the official policy.
4. **Session** — log what you read / tested in `02-session-log.md` (your notes only).
5. **Report** — if you have a valid finding, draft with `03-report-draft.md` and submit on the platform.
6. **Update queue** — set candidate `status` to `active`, `submitted`, `paused`, or `skip` in `candidates.json`.

## Status values

- `ready` — worth starting
- `active` — you are working it
- `watching` — monitor for scope/pay changes
- `paused` — program paused or unstable
- `skip` — removed, VDP-only, or bad fit
- `submitted` — report in flight

## Refresh cadence

Re-check official program pages before each session. Public trackers lag and mis-label VDP vs paid.

Suggested sources (browser, logged into your hunter accounts):

- HackerOne / Bugcrowd / Intigriti / YesWeHack opportunity feeds
- Program policy pages for candidates in `candidates.json`

Optional: re-arm the Cursor `/loop` bounty watcher when you want automated chat digests again.
