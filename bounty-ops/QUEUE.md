# Bounty queue

_Snapshot from `candidates.json` — updated 2026-11-29T23:40:00Z_

> Refresh after ~2 week gap. Brave removed again; Northern.tech and 1Password (Intigriti) are fresh paid leads. Prefer web/API/source over hardware/Solidity unless skills match.

| Pri | Status | Fit | Program | Platform | Why |
|---:|---|---|---|---|---|
| 1 | `ready` | high | [Northern.tech](https://hackerone.com/northerntechhq) | hackerone | New paying program (~Nov 25): CFEngine + Mender source/executables. Code-review path fits Pixel Spring engineering profile better than crowded public web apps. |
| 2 | `ready` | high | [1Password Bug Bounty Program](https://www.intigriti.com/) | intigriti | Fresh Intigriti listing (~mid Nov). H1 Enterprise Password Manager listing was removed earlier — use Intigriti as the live paid path. Confirm current scope on Intigriti before testing. |
| 3 | `ready` | high | [Shopify](https://hackerone.com/shopify) | hackerone | Still the strongest evergreen web surface from the Nov loop: Shop Minis, Sidekick, *.shopifysvc.com, shop.com, help.shop.app. Crowded but fresh assets age well. |
| 4 | `ready` | high | [OpenAI](https://bugcrowd.com/engagements/openai) | bugcrowd | Raised rewards in early Nov; chatgpt.com/dots/ still a relatively new surface. Very competitive. |
| 5 | `ready` | high | [Mattermost Public](https://bugcrowd.com/engagements/mattermost-mbb-public) | bugcrowd | Recent plugin source adds (channel-export, metrics). Lower pay, better signal-to-noise for a first valid report. |
| 6 | `ready` | medium | [Nubank Brasil](https://bugcrowd.com/engagements/nubank) | bugcrowd | Fresh wildcard *nubank.world (~Nov 26). Fintech auth/IDOR patterns. |
| 7 | `ready` | high | [Cloudflare (boringtun source)](https://hackerone.com/cloudflare) | hackerone | boringtun GitHub asset added in mid-Nov — source review lane vs spraying Cloudflare web. |
| 9 | `ready` | medium | [Lightspeed Hospitality / Retail](https://bugcrowd.com/engagements/lightspeed-hospitality) | bugcrowd | Both Hospitality and Retail programs expanded scope ~Nov 23 (assets redacted in public feeds — pull live brief). |
| 10 | `ready` | medium | [KHealth](https://hackerone.com/khealth) | hackerone | New partner wildcards/hosts (~Nov 25) including uvahealthpcod / atlantichealthvirtualcare / pennmedicine k-test. |
| 8 | `watching` | medium | [OpenSea (MCP surface)](https://bugcrowd.com/engagements/opensea) | bugcrowd | Added mcp.opensea.io MCP/SSE endpoints (~Nov 19). High ceiling if you do API/auth on new agent surfaces. |
| 11 | `watching` | medium | [Meesho](https://hackerone.com/meesho_bbp) | hackerone | Valmo / grocery-supplier surfaces added mid-Nov. |
| 12 | `watching` | medium | [BoursoBank](https://yeswehack.com/programs) | yeswehack | New YesWeHack program mid-Nov; smaller EU bank surface. |
| 13 | `watching` | medium | [Unico IDtech](https://hackerone.com/unico_idtech) | hackerone | Still pays, but late-Nov scope removals dropped many unico.io / uat hosts. Only work remaining listed assets. |
| 14 | `watching` | medium | [Vinted](https://bugcrowd.com/engagements/vinted-uab-mbb) | bugcrowd | Integration hosts added mid-Nov; still relevant if not saturated. |
| 90 | `skip` | high | [Brave Software](https://hackerone.com/brave) | hackerone | Re-listed then removed again (~Nov 26). Unstable — do not start until it is stably public again. |
| 91 | `skip` | low | [Lido Lend](https://immunefi.com/) | immunefi | Huge ceiling but Solidity/DeFi-only. Skip unless you hunt smart contracts. |

Regenerate: `python3 bounty-ops/scripts/status.py --write-queue`
