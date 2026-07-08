---
name: tech-blog-publisher
description: "Use for turning uploaded technical videos, transcripts, slide recordings, demos, conference talks, tutorials, or technical articles into publish-ready technical blog or knowledge-sharing Markdown. Produces Chinese and English versions, selects or creates supporting screenshots, diagrams, icons, and visual asset manifests."
---

# Tech Blog Publisher

Transform technical source material into a polished bilingual technical blog package: `zh.md`, `en.md`, and an `assets/` folder with screenshots, diagrams, icons, and a visual manifest.

## Core Workflow

1. Clarify only missing requirements that affect the output: target audience, publishing platform, desired depth, tone, article length, whether Chinese or English is the source language, and whether screenshots must come from the video.
2. Create a package workspace when file output is requested:
   ```bash
   python scripts/build_blog_workspace.py "my-topic" --root output
   ```
3. Ingest the source:
   - For an article: extract title, thesis, structure, code/config examples, claims, citations, and implied audience.
   - For a video: use transcript/subtitles when available; otherwise transcribe audio with available local tools or ask for a transcript if no ASR tool is available.
   - For videos, inspect key timestamps and run `scripts/extract_video_frames.py` to collect candidate screenshots.
4. Build a content map before drafting:
   - Core thesis and reader payoff.
   - Technical prerequisites.
   - Concept sequence.
   - Code or architecture evidence.
   - Places where visuals reduce cognitive load.
   - Sections that need verification from source material.
5. Read the minimum references needed:
   - `references/content-workflow.md` for source analysis, outline, blog shaping, and final package rules.
   - `references/visual-asset-guide.md` for screenshot selection, Excalidraw-first diagram choices, icon use, and image naming.
   - `references/bilingual-markdown-standards.md` for Chinese/English localization and Markdown conventions.
   - `references/technical-depth-taxonomy.md` when deciding depth for beginner, intermediate, senior, or architecture audiences.
6. Draft `zh.md` first when the user is Chinese or the source is Chinese; otherwise draft the source-language version first. Then create the other language as a localized technical article, not a literal translation.
7. Validate the package:
   ```bash
   python scripts/validate_blog_package.py path/to/package
   ```

## Output Contract

When producing files, use this structure:

```text
topic-slug/
  zh.md
  en.md
  visual-manifest.json
  assets/
    screenshots/
    diagrams/
    icons/
```

Each Markdown version must include:

- A publishable title, subtitle/summary, and tags.
- A clear introduction that names the technical problem and reader payoff.
- A structured body with source-faithful explanations, code blocks, tables, or diagrams where useful.
- Image references using relative paths under `assets/`.
- A conclusion with practical takeaways.
- Optional "Further Reading" only when sources are available or the user asks for citations.

## Video Handling

For technical videos:

1. Prefer user-provided transcript/subtitles for accuracy.
2. If no transcript exists, extract or transcribe audio with available tools. Keep timestamps when possible.
3. Extract screenshots around transitions, demos, terminal output, architecture slides, UI states, benchmark charts, and key visual explanations.
4. Do not use blurry, duplicated, or purely decorative frames. Replace weak frames with diagrams when the concept is better explained structurally.
5. When a custom diagram is needed, draw it in Excalidraw and export the final asset into `assets/diagrams/`.
5. When a video contains copyrighted slides or proprietary UI, use minimal necessary screenshots and summarize rather than reproducing large slide text.

## Visual Standards

Use visuals as evidence or explanation:

- Screenshots: actual UI, terminal output, architecture slide, demo state, or benchmark chart from the source.
- Diagrams: architecture, sequence, data flow, lifecycle, comparison, troubleshooting flow, or mental model. Prefer Excalidraw for custom diagrams.
- Icons: small labels or section markers only; never use them as filler.

Every visual must have:

- Stable filename: `NN_short-purpose.ext`.
- Alt text in both languages.
- Caption when the reader needs context.
- Entry in `visual-manifest.json` with source, timestamp if applicable, purpose, and language-neutral description.

## Quality Rules

- Preserve technical truth over readability. If the source is ambiguous, mark it as an inference or ask.
- Do not invent APIs, benchmarks, product claims, quotes, or configuration defaults.
- Keep code blocks and identifiers identical across languages unless localization is explicitly required.
- Turn long spoken explanations into a tighter written structure; remove filler, repetition, and verbal scaffolding.
- Keep Chinese natural and practical; keep English idiomatic and technically precise.
- Use diagrams for relationships and processes; use screenshots for concrete evidence.
- Prefer Excalidraw when drawing diagrams from scratch, then export PNG or SVG for the article package.
- Ensure `zh.md` and `en.md` are peers: same technical content, equivalent visuals, localized titles and summaries.

## Script Usage

Create a blog package:

```bash
python scripts/build_blog_workspace.py "LangGraph Agent Tutorial" --root output --with-templates
```

Extract candidate video screenshots:

```bash
python scripts/extract_video_frames.py input.mp4 --output output/langgraph/assets/screenshots --interval 30
python scripts/extract_video_frames.py input.mp4 --output output/langgraph/assets/screenshots --timestamps 12.5,48,92.3
```

Validate before final delivery:

```bash
python scripts/validate_blog_package.py output/langgraph
```
