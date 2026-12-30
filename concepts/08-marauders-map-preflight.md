# 08 — Marauder's Map Pre-Flight

## 1. Original Concepts

Before an action that could cause instability, data loss, or a failure that is hard to unwind, write a short pre-flight map. The name is a nod to a map that shows what is where before anyone moves. The practice is ordinary engineering caution, made explicit.

A pre-flight map records:

- **Intended steps.** What will be done, in order.
- **Expected outcomes.** What "success" looks like after each step, including how it will be checked.
- **Rollback points.** How to return to the previous known-good state if a step fails.
- **Trace-back references.** Where the prior state, backup, or log can be found, so a later reader can diagnose or reverse the action.

The map is written before the action, not reconstructed afterward. It is especially useful for builds, service restarts, remote operations, and multi-step workflows.

Safe, in-scope actions do not need ceremonial approval. The map is for reversibility and diagnosis. It is not a substitute for refusing an action that is genuinely unsafe.

## 2. Cited Inspirations

- Pre-flight checklists in aviation and operations: confirm the plan, the expected result, and the abort path before starting.
- Change plans and rollback notes in release engineering.
- The narrative image of a map that reveals the current layout, used here only as a name for situational awareness before acting.

## 3. Open-Source Expansion Corridors

- A small markdown template with the four fields, appended to a local log.
- A check that refuses to start a risky step when rollback or trace-back is blank.
- Pairing with the bulletin board, so a pre-flight entry can also be a visible intention mark. See [02 — Deterministic Bulletin Board](./02-deterministic-bulletin-board.md).

## 4. Pioneers & Credits

- **A.J. Rosingana** — original Marauder's Map pre-flight principle as used for this body of work.
- Checklist discipline is a shared operational tradition, credited as inspiration rather than as a single inventor.
