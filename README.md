# Refracta Design Commons

A public, sanitized derivative design library. It collects design concepts worth drawing inspiration from, rewritten so they can be read, studied, and adapted without exposing private infrastructure, personal identifiers, or secrets.

This is **not** the private working compendium. It is a separate, deliberately reduced library of ideas.

**LICENSE is the binding legal license.** See [LICENSE](./LICENSE). The ethos and expected conduct are in [TERMS_OF_SERVICE.md](./TERMS_OF_SERVICE.md).

## Ethos

In a perfect world, people would credit what they borrow and leave private work private. This library is offered in that spirit, with real license terms underneath it.

Use it for good-faith personal and educational exploration. Credit the source. Credit the pioneers. Do not strip attribution, and do not treat openness as permission to commercialize the work or to train models on it.

## Four-part separation

Every concept note keeps four lanes distinct:

1. **Original Concepts** — design ideas originated by A.J. Rosingana.
2. **Cited Inspirations** — earlier works, papers, and traditions that informed the idea. These are inspirations, not claims of ownership over them.
3. **Open-Source Expansion Corridors** — proposed directions for building open, inspectable versions of the idea. These are proposals, not shipped guarantees.
4. **Pioneers & Credits** — original creators worth crediting, and possible future collaborators. See [CREDITS.md](./CREDITS.md).

## Concepts

| Note | Idea |
| :--- | :--- |
| [01 — Alpharomanumeralics](./concepts/01-alpharomanumeralics.md) | Compact letter + Roman-numeral sigils, bit-flag fingerprints, and tiny timestamps |
| [02 — Deterministic Bulletin Board](./concepts/02-deterministic-bulletin-board.md) | Marked grabs without exclusive lease locks |
| [03 — Geometry Wars Arcade Lessons](./concepts/03-geometry-wars-arcade-lessons.md) | Vector legibility, spring grids, and density valves |
| [04 — Goldilocks Framework](./concepts/04-goldilocks-framework.md) | Adaptive balance across three or more sides |
| [05 — Transparent Desktop Layering](./concepts/05-transparent-desktop-layering.md) | Layer shells, compositors, blend modes, and overlays |
| [06 — Pegboard Drive-In HUD](./concepts/06-pegboard-drive-in-hud.md) | Projected pegboard plus a transparent reflective HUD |
| [07 — Mini-LuX Wayfinder](./concepts/07-mini-lux-wayfinder.md) | Zero-cloud contextual companion guidance |
| [08 — Marauder's Map Pre-Flight](./concepts/08-marauders-map-preflight.md) | Intended steps, expected outcomes, rollback, and trace-back |

## How to derive responsibly

- Start from the concept, not from any private system that inspired it. This library intentionally omits hosts, addresses, paths, accounts, and operational details.
- Keep the four lanes separate. Do not relabel a cited inspiration as an original concept, or a proposal as a finished product.
- Preserve attribution to A.J. Rosingana and to the credited pioneers.
- Keep derivatives non-commercial unless a separate signed written agreement says otherwise. Do not use this material for AI/ML training.
- If you publish a derivative, run a sanitization check of your own before release. [`scripts/audit_public_safety.py`](./scripts/audit_public_safety.py) is included for that purpose.

## Safety check

```bash
python3 scripts/audit_public_safety.py
```

The scanner exits 0 only when it finds no private addresses, private hostnames, local paths, email addresses, or secret-like patterns.
