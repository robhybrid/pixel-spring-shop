# Bug bounty research notes (Pixel Spring / robhybrid)

Condensed from the **Bug bounty revenue search** cloud-agent run (`bc-f5795661-ad61-46ce-9a2f-41e353bc6528`). Last queue refresh: **2026-11-29T23:40:00Z**. Factual program intelligence only — no attack or reproduction steps.

---

## Methodology

### Ranking (Nov 29 refresh)

Candidates are ordered by **priority** in `bounty-ops/candidates.json` using:

- **Pay** (ceiling and typical severity bands where known)
- **Scope freshness** (new assets, wildcards, source repos)
- **Program stability** (open vs pause/remove churn)
- **Skill fit** for Pixel Spring: web/API/auth, **source review**, GitHub ops, ASH-style defensive security — **not** default hardware IoT or Solidity unless skills match

Preference stated in refresh: **web / API / source** over crowded mega-programs, hardware, or smart-contract-only lanes.

### Agent and human constraints

- **Ops-only research**: compare programs, scope, payouts, legal gates, report structure, defensive hardening on owned systems.
- **No unauthorized testing** from the agent; live testing only on **your** platform accounts, in published scope and safe harbor.
- **No exploits, PoCs, payloads, or probing automation** from the agent (including “ethical” / safe-harbor framing).
- **6-hour chat loop** (Nov 10–17, 2026): `loop-bug-bounty-revenue` (`sub_36043613-8aa4-4f94-9280-7ee8e1237d4a`) — WebSearch plus public change feeds; new **paying** scope or launches only; alerts in Cursor chat (SMS/Slack unavailable). Timer **expired** before Nov 29 pipeline build; README notes optional re-arm.
- **Before every session**: re-read official policy pages; third-party trackers often mis-label **VDP vs paid** or lag removals.

### Pixel Spring fit (skills tags)

| Lane | Examples in queue |
|------|-------------------|
| Source / engineering | Northern.tech (CFEngine, Mender), Cloudflare `boringtun`, Mattermost plugins |
| Web / API / auth | Shopify, OpenAI, 1Password, Nubank, KHealth, Lightspeed |
| Identity / fintech | 1Password, Unico (watch — shrinking scope), BoursoBank |
| Lower competition / first report | Mattermost (~$2k), integration hosts (Vinted) |
| Usually poor default fit | Anker (hardware/IoT-heavy), Metric/Lido (Solidity), Allegion-style hardware VDP |

---

## Sources

Use logged-in platform views as ground truth when trackers disagree.

### Primary platforms

- [HackerOne Directory](https://hackerone.com/directory/programs?offers_bounties=true) — “Offers bounties” + active filters
- [HackerOne program list](https://hackerone.com/bug-bounty-programs/)
- [Bugcrowd engagements](https://bugcrowd.com/) (per-program briefs)
- [Intigriti](https://www.intigriti.com/)
- [YesWeHack programs](https://yeswehack.com/programs)
- [Immunefi](https://immunefi.com/bug-bounty/)

### Change / discovery feeds (used heavily in loop)

| Source | URL | Role |
|--------|-----|------|
| boysec HackerOne | https://www.boysec.cn/hackerone.html | Add/remove/scope table (timestamps often CST) |
| boysec Bugcrowd | https://www.boysec.cn/bugcrowd.html | Same for Bugcrowd |
| Bounty Index | https://www.bountyindex.in/whats-new | Cross-platform scope/reward changes |
| BountyHunte.rs | https://bountyhunte.rs/ , `/newest-bug-bounties` | Newest programs, program pages |
| bbradar.io | https://bbradar.io/ | New/public program radar |
| bbscope updates | https://bbscope.com/updates | Scope updates |
| huntdeck | https://huntdeck.io/changes | Scope changes aggregator |
| wildhunter | https://www.wildhunter.me/changes | Scope changes |
| FAKERADAR | https://radar.dimaverov.com/ | Hourly scope diffs |
| OpenAI policy blog | https://openai.com/index/rewarding-defenders-with-bigger-bug-bounties/ | Reward raise context (Nov 2, 2026) |
| Patchstack rules | https://patchstack.com/articles/bug-bounty-guidelines-rules/ | WordPress pool program |

### Payout / comparison references (initial discovery, not live scope)

- bugrater, firebounty, rankite, bughuntertools, cloudsek, helpnetsecurity, dev.agentik-os.com galleries, etc.

### Non-bounty revenue (same agent run)

- [Cloudflare for Startups](https://www.cloudflare.com/startups/) — credits tiered by funding stage
- [AWS Activate](https://aws.amazon.com/startups/credits/)
- Consulting / OSS sustainability angles (itcareerroadmap, oss.fund, HackerDNA affiliates) — secondary to paid bounties

---

## Best candidates (Nov 29)

Ranked queue (`status: ready` unless noted). Confirm policy on platform before work.

| Pri | Program | Platform | Why (Nov 29) | Asset hints / pay hints |
|-----|---------|----------|----------------|-------------------------|
| 1 | **Northern.tech** | HackerOne | New **paid** program (~Nov 25); code-review lane vs crowded web | `github.com/cfengine/core`, Mender (`github.com/mendersoftware/mender`), CFEngine Enterprise / executables — check Enterprise vs OSS boundaries |
| 2 | **1Password** | Intigriti | Fresh paid listing (~mid Nov); H1 Enterprise Password Manager path removed | Confirm live Intigriti slug/scope (~$30k ceiling in tracker); auth, extension, secrets |
| 3 | **Shopify** | HackerOne | Evergreen **fresh surfaces** from Nov loop | Shop Minis, Sidekick, `*.shopifysvc.com`, `shop.com`, `help.shop.app`; Authentication & ATO category narrowed; high duplicate rate |
| 4 | **OpenAI** | Bugcrowd | Nov reward raise; competitive | `https://chatgpt.com/dots/`; critical up to ~$30k+ (quality/loyalty bonuses per policy) |
| 5 | **Mattermost Public** | Bugcrowd | Plugin **source** adds; better signal-to-noise | `mattermost-plugin-channel-export`, `mattermost-plugin-metrics` (~$2k ceiling) |
| 6 | **Nubank Brasil** | Bugcrowd | Wildcard add ~Nov 26 | `*nubank.world` (~$4k); read fintech/KYC brief |
| 7 | **Cloudflare (boringtun)** | HackerOne | Mid-Nov **source** asset | `github.com/cloudflare/boringtun` (Rust/VPN) vs spraying web scope |
| 8 | **Lightspeed Hospitality / Retail** | Bugcrowd | Scope expand ~Nov 23 | Pull live brief (~$7.5k); assets redacted in public feeds |
| 9 | **KHealth** | HackerOne | Partner hosts ~Nov 25 | `*.uvahealthpcod.org`, `*.atlantichealthvirtualcare.org`, `pennmedicine.k-test.connect-visit.com` — **no real PHI** |

**Earlier loop “best to investigate” (pre–Nov 29, still relevant context):** HubSpot (subdomain takeover + IDOR, H1), Stripe (high critical averages, API/auth), BitMEX web (`*.bitmex.com`), Unico apps, Vinted integrations, Bitpanda `login.bitpanda.com`, Optus `brand.optus.com.au` (~$5k), FileZilla (when open). **Anker** (H1, ex-eufy) was freshest *hardware-heavy* launch mid-Nov — deprioritized for default web/API profile.

**Nov 29 feed highlights** (boysec H1 gen): **MariaDB** added — **VDP / no bounty** (server source categories). **Mondelēz** removed. **Brave** removed again (~Nov 26). **Bitwarden** scope add `passkeyindex.io` (VDP). **John Deere** `verifyidentity.deere.com` (VDP in feed).

---

## Watching

Monitor scope/pay/stability; not top **ready** start without re-check.

| Program | Platform | Notes |
|---------|----------|--------|
| **OpenSea (MCP)** | Bugcrowd | `mcp.opensea.io` / SSE endpoints (~Nov 19); high ceiling, web3-adjacent rules |
| **Meesho** | HackerOne | Valmo / grocery-supplier, `com.valmo.*` apps — re-verify age |
| **BoursoBank** | YesWeHack | New mid-Nov EU fintech (~$3k) |
| **Unico IDtech** | HackerOne | Pays but **scope shrank** late Nov — only listed assets |
| **Vinted** | Bugcrowd | `aim-marketplace`, `*.integrations.vintedgo.com`, `gemstash-integrations.vintedgo.com` (~$8k) |

---

## Skip

Explicit `skip` in `candidates.json` plus recurring loop deprioritization (VDP, pause churn, payout cuts, wrong skill fit).

### In queue (`status: skip`)

| Program | Why |
|---------|-----|
| **Brave Software** (H1) | Re-listed then **removed again** (~Nov 26) — unstable listing |
| **Lido Lend** (Immunefi) | Up to $2M but **Solidity/DeFi-only** — skip unless hunting contracts |

### Loop / tracker skip patterns (not all in JSON)

| Program | Why |
|---------|-----|
| **LiteLLM**, **DefectDojo**, **MariaDB**, many **Essity / Ferrero / Zebra / Allegion** rows | **VDP / no bounty** |
| **FileZilla**, **Lansweeper**, **Veriff**, **HERE**, **DataCamp** (intermittent) | **Pause / flip-flop** — verify open before start |
| **Cronos zkEVM** (HackenProof) | Reward **cut** ($200k → $50k) |
| **AXIS OS**, **Bitso**, **pixiv** | Payout **cuts** |
| **Superhuman / Grammarly** | Low-severity bounty removed |
| **Superbank** (YesWeHack) | **Delisted** |
| **Crypto.com** | High headline max, **crowded**, weak averages vs effort |
| **Metric**, **Granite**, **Hastra**, **RedStone**, etc. | **Smart contracts** unless that’s your lane |
| **Anker** | **Hardware / IoT** — skip unless that skill set |
| **Mondelēz**, **Okapya**, **eToro BBP** (examples) | **Removed / delisted** in feeds |

---

## Pipeline usage

Repo path: **`bounty-ops/`** (branch `cursor/bounty-ops-pipeline-6528`, [PR #2](https://github.com/robhybrid/pixel-spring-shop/pull/2)). Ops kit — **not** probing tooling.

### Commands

```bash
python3 bounty-ops/scripts/status.py
python3 bounty-ops/scripts/status.py --write-queue   # refresh QUEUE.md
python3 bounty-ops/scripts/new_pack.py --top 1
python3 bounty-ops/scripts/new_pack.py --id northerntech
```

### Workflow

1. **Pick** — `status.py` lists `ready` by priority  
2. **Gate** — `templates/legal-gate.md` → pack (`00-legal-gate.md`)  
3. **Scope pack** — `01-scope-pack.md` from official policy  
4. **Session log** — `02-session-log.md` (your notes only)  
5. **Report draft** — `03-report-draft.md` → submit on platform  
6. **Update** — edit `candidates.json` (`active` / `submitted` / `paused` / `skip`)

### Seeded packs (Nov 29)

`northerntech`, `1password-intigriti`, `shopify`, `mattermost`

### Refresh cadence

- Manual: curl/HTML parse of boysec + Bounty Index / huntdeck when updating `candidates.json` (no `refresh_candidates.py` in repo yet — only `status.py` and `new_pack.py`).
- Automated option: re-subscribe Cursor timer with same loop prompt (6h, new paying scope only).

---

## Other notes (worth keeping)

- **OpenAI** (Nov 2, 2026): public post on higher midpoints and bonuses; critical core up to **$30k**, exceptional totals up to **~$172k** with bonuses (verify current Bugcrowd/H1 policies).
- **Shopify** (Nov 11): added Minis/Sidekick/`*.shopifysvc.com`/`shop.com`; removed `linkpop.com` and broad **Authentication & ATO** category.
- **HubSpot** (early discovery): subdomain takeover + IDOR in scope; critical up to **$10k** — good ASH/auth fit but not in Nov 29 top five.
- **Stripe** (H1): tracker cited critical avg **~$14.5k** — API/auth fit, crowded.
- **Patchstack**: WordPress plugin/theme pool (**$10k+/mo** shared) — separate from H1/BC queue.
- **Boysec timestamps**: often **China Standard Time**; convert when correlating to America/Chicago loop ticks.
- **Tracker hygiene**: read Hacktivity/duplicates before deep work; reward tables on aggregators can be stale.
- **1Password**: do not use deprecated H1 Enterprise Password Manager URL; Intigriti is the live paid path per Nov 29 refresh.
- **KHealth / healthcare targets**: program rules and synthetic/test accounts only; no real patient data.