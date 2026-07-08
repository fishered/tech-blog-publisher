# Visual Asset Guide

## Choosing Visuals

Use a visual when it does at least one job:

- Shows source evidence: demo UI, terminal output, chart, architecture slide, or error state.
- Explains structure: system architecture, data flow, request lifecycle, state machine, deployment topology.
- Compares options: before/after, old/new architecture, tradeoff matrix.
- Guides action: step sequence, troubleshooting flow, checklist.

Skip visuals that are blurry, redundant, decorative, or mostly unreadable text.

## Screenshot Rules

For videos, extract candidate screenshots around:

- Slide changes with architecture or diagrams.
- UI/demo state changes.
- Terminal commands and outputs.
- Error messages and debugging moments.
- Charts, tables, or benchmark results.

Selection criteria:

- Prefer sharp frames with readable text.
- Crop only if it improves focus and does not hide necessary context.
- Do not include sensitive tokens, private URLs, credentials, or customer data.
- Prefer one strong screenshot per concept instead of many similar frames.

Naming:

```text
assets/screenshots/01_architecture-overview.png
assets/screenshots/02_cli-demo-success.png
assets/screenshots/03_error-retry-flow.png
```

## Diagram Rules

Use Excalidraw as the default tool for custom diagrams. Create the diagram in [Excalidraw](https://excalidraw.com/), keep the scene editable when possible, then export PNG or SVG into `assets/diagrams/`.

Use Mermaid only when the target platform directly supports it and text-based portability is more useful than a hand-drawn explanatory diagram.

Common choices:

- Architecture: `flowchart LR`
- Sequence: `sequenceDiagram`
- State transitions: `stateDiagram-v2`
- Pipeline: `flowchart TB`
- Comparison: Markdown table or quadrant diagram

A diagram should have one dominant idea. Split crowded diagrams.

Excalidraw is especially useful for:

- System architecture overviews.
- Data flow and request lifecycle diagrams.
- Before/after comparisons.
- Troubleshooting or decision flows.
- Mental-model sketches adapted from a spoken explanation in a video.

## Icon Rules

Use icons only for compact semantic cues:

- Component type: API, database, queue, cache, user, worker.
- Status: success, warning, failure.
- Section aid in tables or checklists.

Do not fill articles with generic decorative icons.

## Manifest Entry

Every visual should be recorded:

```json
{
  "file": "assets/screenshots/01_architecture-overview.png",
  "type": "screenshot",
  "source": "video",
  "timestamp": "00:01:43",
  "purpose": "Show the high-level LangGraph agent architecture",
  "alt_zh": "LangGraph 智能体架构总览",
  "alt_en": "Overview of the LangGraph agent architecture"
}
```
