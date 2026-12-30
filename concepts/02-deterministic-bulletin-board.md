# 02 — Deterministic Bulletin Board

## 1. Original Concepts

A shared work board that coordinates without exclusive lease locks.

- **No exclusive lease locks.** Do not use a mutex or lease that blocks other participants from seeing or touching a work environment.
- **Single deterministic sort + guaranteed mark indicator.** One deterministic sorter or dispatcher hands out work items and atomically stamps a guaranteed mark before the next grab can read that item.
- **Visible intention and live notes.** Every mark shows the grabber's stated intention and current notes on the pin itself.
- **Autonomous next choice.** A later participant who sees a marked item can inspect the intention and notes, then:
  1. **Supplement or support** the active effort,
  2. **Take an alternate route**, such as a parallel hypothesis, or
  3. **Pass** to the next unmarked item in the sort.

Visibility replaces exclusion. The board stays readable because the mark is guaranteed to be present before the next reader arrives.

## 2. Cited Inspirations

- Classic bulletin-board and Usenet-style threaded boards: chronological, human-readable pinned state with visible attribution.
- Optimistic concurrency and multi-version concurrency control: non-blocking reads and writes, where visibility replaces hard exclusion.
- Stigmergy: lightweight environmental marks that let peers coordinate indirectly.
- Single-writer event logs: one deterministic sequencer that guarantees ordering and mark visibility without lock contention.

## 3. Open-Source Expansion Corridors

- A small board prototype with a single-writer append-only log or write-ahead log. A grab returns the item, the mark sequence, and the current holders with intention, notes, and time, atomically.
- Stamp each grab with an Alpharomanumeralic mark badge.
- Compact resolved pins out of the live board so the visible surface stays small.

## 4. Pioneers & Credits

- **A.J. Rosingana** — original non-locking marked-grab bulletin board.
- **Leslie Lamport** — logical clocks and deterministic ordering.
- **Martin Thompson** — single-writer ring-buffer sequencing.
- **Pierre-Paul Grassé** — stigmergy.
- **H. Penny Nii** — blackboard systems.
