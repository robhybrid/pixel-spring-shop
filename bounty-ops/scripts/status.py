#!/usr/bin/env python3
"""Print ranked bounty candidates from candidates.json (ops tracker only)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "candidates.json"
QUEUE_MD = ROOT / "QUEUE.md"

STATUS_ORDER = {
    "ready": 0,
    "active": 1,
    "watching": 2,
    "submitted": 3,
    "paused": 4,
    "skip": 5,
}


def load() -> dict:
    with CANDIDATES.open(encoding="utf-8") as f:
        return json.load(f)


def ranked(items: list[dict], show_skip: bool) -> list[dict]:
    filtered = [c for c in items if show_skip or c.get("status") != "skip"]
    return sorted(
        filtered,
        key=lambda c: (
            STATUS_ORDER.get(c.get("status", "watching"), 9),
            int(c.get("priority", 999)),
            c.get("name", ""),
        ),
    )


def format_table(data: dict, show_skip: bool) -> str:
    items = data.get("candidates", [])
    lines: list[str] = []
    updated = data.get("updated_at") or data.get("updated", "?")
    note = data.get("updated_note") or data.get("notes", "")
    lines.append(f"Updated: {updated}")
    if note:
        lines.append(f"Notes:   {note}")
    lines.append("")

    rows = ranked(items, show_skip)
    header = f"{'#':>2}  {'Pri':>3}  {'Status':<10}  {'Fit':<8}  {'Name':<32}  Platform / URL"
    lines.append(header)
    lines.append("-" * len(header))

    for i, c in enumerate(rows, 1):
        pri = c.get("priority", "-")
        status = c.get("status", "?")
        fit = c.get("fit", "-")
        name = (c.get("name") or "?")[:32]
        plat = c.get("platform", "")
        url = c.get("url", "")
        lines.append(f"{i:>2}  {pri:>3}  {status:<10}  {fit:<8}  {name:<32}  {plat}  {url}")
        why = c.get("why", "")
        if why:
            lines.append(f"      {why}")

    if not show_skip:
        skipped = sum(1 for c in items if c.get("status") == "skip")
        if skipped:
            lines.append(f"\n({skipped} skipped hidden — pass --all to show)")

    packs = ROOT / "packs"
    if packs.is_dir():
        pack_dirs = sorted(p.name for p in packs.iterdir() if p.is_dir())
        lines.append(f"\nPacks ({len(pack_dirs)}): {', '.join(pack_dirs) or '(none)'}")

    return "\n".join(lines) + "\n"


def write_queue(data: dict) -> None:
    rows = ranked(data.get("candidates", []), show_skip=True)
    updated = data.get("updated_at") or data.get("updated", "?")
    note = data.get("updated_note") or data.get("notes", "")

    lines = [
        "# Bounty queue",
        "",
        f"_Snapshot from `candidates.json` — updated {updated}_",
        "",
    ]
    if note:
        lines.extend([f"> {note}", ""])

    lines.extend(
        [
            "| Pri | Status | Fit | Program | Platform | Why |",
            "|---:|---|---|---|---|---|",
        ]
    )
    for c in rows:
        why = (c.get("why") or "").replace("|", "/").replace("\n", " ")
        lines.append(
            f"| {c.get('priority', '')} | `{c.get('status', '')}` | {c.get('fit', '')} | "
            f"[{c.get('name', '')}]({c.get('url', '')}) | {c.get('platform', '')} | {why} |"
        )

    lines.extend(
        [
            "",
            "Regenerate: `python3 bounty-ops/scripts/status.py --write-queue`",
            "",
        ]
    )
    QUEUE_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {QUEUE_MD}", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(description="Show or export the bounty candidate queue.")
    parser.add_argument("--all", action="store_true", help="Include skip-status candidates")
    parser.add_argument(
        "--write-queue",
        action="store_true",
        help="Write QUEUE.md snapshot from candidates.json",
    )
    args = parser.parse_args()

    data = load()
    if args.write_queue:
        write_queue(data)
    sys.stdout.write(format_table(data, show_skip=args.all))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
