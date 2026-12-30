# 01 — Alpharomanumeralics

## 1. Original Concepts

Alpharomanumeralics are compact sigils built from letters, Roman numerals, and a short fingerprint. They are meant to be readable by a person at a glance and stable enough for a local program to compare.

The idea combines:

- **Letter + Roman-numeral runes.** A short glyph such as a letter paired with a Roman numeral, used as a label rather than as prose.
- **Bit-flag fingerprints.** A compact 32-bit flag set that records which modes or traits are active, so a badge can show state without a sentence.
- **Tiny Roman-numeral timestamps.** Small chronological marks, readable as ornament and as time.
- **Four rotating selection modes.** Instead of repeating one fixed format, a lightweight bit-flag shuffle rotates deterministically across:
  1. **Roman Chrono** — time expressed in compact Roman numerals.
  2. **Alpha-Rune Compact** — a short letter-and-rune label.
  3. **Gem / Pearl Sigil** — a sigil accompanied by a short hex tag.
  4. **Vector / Emojicon Pulse** — a small pictorial pulse used as a status mark.

Deterministic rotation means the same inputs choose the same mode. The variety is for legibility and rhythm, not for randomness that cannot be reproduced.

## 2. Cited Inspirations

- Roman numerals as compact ordinal and chronological notation.
- Heraldic and typographic sigils, where a small mark stands for a longer identity.
- Bit flags as a classic way to pack several boolean states into one value.
- Arcade vector marks, where shape and a short label carry meaning without a paragraph. See [03 — Geometry Wars Arcade Lessons](./03-geometry-wars-arcade-lessons.md).

## 3. Open-Source Expansion Corridors

- A tiny pure-function encoder that turns a timestamp, a mode index, and a flag set into one sigil, with a matching decoder for the flag set.
- Use the sigils as mark badges on a shared board, so a person can see how many holders are active and in what mode. See [02 — Deterministic Bulletin Board](./02-deterministic-bulletin-board.md).
- Keep rendering local and inexpensive: text, a small SVG, or a few canvas strokes.

## 4. Pioneers & Credits

- **A.J. Rosingana** — original Alpharomanumeralics concept.
- Roman numeral notation is a public historical convention, not a modern invention.
- See [CREDITS.md](../CREDITS.md).
