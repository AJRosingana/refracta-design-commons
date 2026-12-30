# 07 — Mini-LuX Wayfinder

## 1. Original Concepts

A lightweight companion that guesses what a person is likely looking for from recent context and habits, moves to the relevant option, and explains it briefly.

- **Zero-cloud.** Ranking and guidance run locally. No cloud call is required to point at an option.
- **Contextual companion.** A small pill or sprite can enter a Wayfinder mode instead of remaining only a roaming decoration.
- **Halo highlighting.** The companion moves to the matching control and draws a soft halo or pointer that does not intercept clicks.
- **One-line guides.** Each suggestion gets one plain-language line: what the option is, and how to reach it.
- **A small choice set.** Show at most a few top guesses, with Next and Dismiss, so guidance does not become a pile of options.
- **Opt-in speech.** Spoken guidance is optional and off unless the person asks for it.
- **No focus theft.** The guide points and labels. It does not auto-click, and it does not pull a background task into the foreground.

## 2. Cited Inspirations

- Diegetic spatial guides in games, such as a companion that points at something interactable.
- *HyperCard* guided tours.
- Assistive screen-spotlight and guided-access overlays.
- Desktop companion agents, reimagined so guidance is not a modal interruption.

## 3. Open-Source Expansion Corridors

- A single drop-in script for a local web page: read a small local hints file, score by recency, frequency, and intent tags, move to the element, and draw the halo.
- The same hints schema on a mobile overlay, using on-screen element bounds and a click-through spotlight.
- An optional on-device tie-breaker, still local, if deterministic scoring is not enough.

## 4. Pioneers & Credits

- **A.J. Rosingana** — original Mini-LuX Wayfinder concept.
- **Bill Atkinson** — *HyperCard*.
- **Shigeru Miyamoto** and **Yoshiaki Koizumi** — diegetic spatial targeting cues.
- **Ben Shneiderman** — direct manipulation and cognitive-load principles.
