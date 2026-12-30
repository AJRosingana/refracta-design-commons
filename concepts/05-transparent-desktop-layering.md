# 05 — Transparent Desktop Layering

## 1. Original Concepts

A companion surface can sit above ordinary windows without becoming the window the person is working in. The useful design is a transparent layer: visible, optionally click-through, and separate from the main application underneath.

The layer should be able to:

- Draw highlights, guides, and status marks over existing content.
- Avoid stealing focus from the foreground task.
- Let input pass through when the layer is only pointing, and accept input only on its own small controls.
- Stay independent of the tool it annotates, unless there is a strong reason to combine them.

## 2. Cited Inspirations

- Desktop compositors, which already combine windows into one displayed image.
- Wayland layer-shell ideas: surfaces assigned to background, bottom, top, or overlay layers, with control over keyboard focus and exclusive zones.
- CSS blend modes and translucent overlays on the web, where a guide can be painted above a page without rewriting that page.
- Android overlay windows, including click-through overlay flags, used for a floating companion that does not take over the main display.

## 3. Open-Source Expansion Corridors

- A small overlay client that uses a layer-shell surface on a Wayland compositor, with input regions limited to its controls.
- A web equivalent: a fixed, pointer-transparent layer that draws halos and one-line guides, with buttons that opt back into pointer events.
- A mobile equivalent: an overlay that can move a marker to an on-screen target and label it without switching the foreground app.

## 4. Pioneers & Credits

- **A.J. Rosingana** — original preference for a companion layer that lives as its own surface and does not seize the foreground.
- The Wayland project and layer-shell protocol authors, credited as the public implementation corridor.
- See [07 — Mini-LuX Wayfinder](./07-mini-lux-wayfinder.md) for the guidance behavior that can ride on such a layer.
