#!/usr/bin/env python3
"""Scaffold a research pack for one candidate (templates only — no attack tooling)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "candidates.json"
TEMPLATES = ROOT / "templates"
PACKS = ROOT / "packs"

TEMPLATE_MAP = {
    "legal-gate.md": "00-legal-gate.md",
    "scope-pack.md": "01-scope-pack.md",
    "session-log.md": "02-session-log.md",
    "report.md": "03-report-draft.md",
}

STATUS_ORDER = {
    "ready": 0,
    "active": 1,
    "watching": 2,
    "submitted": 3,
    "paused": 4,
    "skip": 5,
}


def slugify(name: str) -> str:
    s = name.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-") or "program"


def load_data() -> dict:
    with CANDIDATES.open(encoding="utf-8") as f:
        return json.load(f)


def ranked_ready(items: list[dict]) -> list[dict]:
    ready = [c for c in items if c.get("status") == "ready"]
    return sorted(
        ready,
        key=lambda c: (int(c.get("priority", 999)), c.get("name", "")),
    )


def find_candidate(items: list[dict], query: str) -> dict | None:
    q = query.lower().strip()
    for c in items:
        if c.get("id", "").lower() == q or c.get("name", "").lower() == q:
            return c
    for c in items:
        if q in c.get("name", "").lower() or q in c.get("id", "").lower():
            return c
    return None


def fill(text: str, mapping: dict[str, str]) -> str:
    out = text
    for key, val in mapping.items():
        out = out.replace("{{" + key + "}}", val)
    return out


def scaffold(cand: dict, force: bool) -> int:
    slug = cand.get("id") or slugify(cand["name"])
    pack_dir = PACKS / slug
    pack_dir.mkdir(parents=True, exist_ok=True)

    mapping = {
        "PROGRAM_NAME": cand.get("name", slug),
        "PLATFORM": cand.get("platform", ""),
        "POLICY_URL": cand.get("url", ""),
        "DATE": date.today().isoformat(),
    }

    created: list[str] = []
    skipped: list[str] = []
    for src_name, dest_name in TEMPLATE_MAP.items():
        src = TEMPLATES / src_name
        dest = pack_dir / dest_name
        if not src.is_file():
            print(f"Missing template: {src}", file=sys.stderr)
            return 1
        if dest.exists() and not force:
            skipped.append(dest_name)
            continue
        dest.write_text(fill(src.read_text(encoding="utf-8"), mapping), encoding="utf-8")
        created.append(dest_name)

    meta = {
        "id": slug,
        "name": cand.get("name"),
        "platform": cand.get("platform"),
        "url": cand.get("url"),
        "priority": cand.get("priority"),
        "fit": cand.get("fit"),
        "status": cand.get("status"),
        "created": date.today().isoformat(),
    }
    meta_path = pack_dir / "meta.json"
    if not meta_path.exists() or force:
        meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        created.append("meta.json")

    readme = pack_dir / "README.md"
    if not readme.exists() or force:
        assets = cand.get("fresh_assets") or []
        asset_lines = "\n".join(f"- {a}" for a in assets) or "- (pull from live policy)"
        readme.write_text(
            f"# {cand.get('name')} pack\n\n"
            f"- Platform: {cand.get('platform')}\n"
            f"- Policy: {cand.get('url')}\n"
            f"- Priority: {cand.get('priority')} | Fit: {cand.get('fit')}\n"
            f"- Why: {cand.get('why', '')}\n\n"
            f"## Fresh surfaces (from queue — verify live)\n\n{asset_lines}\n\n"
            "## Steps\n\n"
            "1. Complete `00-legal-gate.md`\n"
            "2. Fill `01-scope-pack.md` from the live policy\n"
            "3. Log sessions in `02-session-log.md`\n"
            "4. Draft reports in `03-report-draft.md`\n\n"
            "Ops only — no exploits, scanners, or probing automation in this pack.\n",
            encoding="utf-8",
        )
        created.append("README.md")

    print(f"Pack: {pack_dir}")
    if created:
        print("Created/updated:", ", ".join(created))
    if skipped:
        print("Skipped (exists):", ", ".join(skipped), "— use --force to overwrite")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a bounty research pack from templates.")
    parser.add_argument("program", nargs="?", help="Candidate id or name (substring ok)")
    parser.add_argument("--id", dest="by_id", help="Candidate id")
    parser.add_argument(
        "--top",
        type=int,
        metavar="N",
        help="Scaffold the Nth ready candidate by priority (1 = highest)",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing pack files")
    args = parser.parse_args()

    data = load_data()
    items = data.get("candidates", [])

    cand: dict | None = None
    if args.top is not None:
        ready = ranked_ready(items)
        if args.top < 1 or args.top > len(ready):
            print(
                f"--top {args.top} out of range (1..{len(ready)} ready candidates)",
                file=sys.stderr,
            )
            return 1
        cand = ready[args.top - 1]
    elif args.by_id:
        cand = find_candidate(items, args.by_id)
        if not cand:
            print(f"No candidate id matching {args.by_id!r}", file=sys.stderr)
            return 1
    elif args.program:
        cand = find_candidate(items, args.program)
        if not cand:
            print(f"No candidate matching {args.program!r}. Check candidates.json.", file=sys.stderr)
            return 1
    else:
        parser.error("Provide a program name, --id, or --top N")

    assert cand is not None
    return scaffold(cand, force=args.force)


if __name__ == "__main__":
    raise SystemExit(main())
