# Content Workflow

## Intake

Capture only requirements that change the artifact:

- Source type: video, transcript, article, slides, repo, or mixed materials.
- Target platform: personal blog, WeChat, Medium, dev.to, company wiki, GitHub README, or conference handout.
- Audience: beginner, practitioner, senior engineer, architect, manager, or mixed.
- Desired length: quick note, standard blog, deep dive, or share deck companion.
- Publishing constraints: citations, image size, brand tone, SEO keywords, forbidden topics, or confidentiality.

## Source Analysis

Extract these notes before writing:

- Main claim: what the reader should understand or be able to do after reading.
- Technical objects: libraries, frameworks, commands, APIs, config files, architecture components.
- Evidence: demo result, benchmark, error message, code snippet, diagram, slide, product behavior.
- Sequence: setup -> concept -> implementation -> pitfalls -> result.
- Missing pieces: undefined terms, unsupported claims, unclear version numbers, absent code, ambiguous screenshots.

For video, keep timestamped notes:

```text
00:12 problem framing
01:43 architecture overview slide
03:20 CLI demo starts
05:18 failure mode and retry logic
08:41 final result
```

## Blog Shaping

Prefer a reader journey over a transcript summary:

1. Hook with the practical problem.
2. Establish prerequisites and scope.
3. Explain the mental model before details.
4. Walk through implementation or architecture.
5. Call out pitfalls, tradeoffs, and debugging signals.
6. End with a compact checklist or takeaways.

When the source explains relationships or flow better than a screenshot can show, plan an Excalidraw diagram instead of forcing a weak screenshot.

Use this section pattern when unsure:

```markdown
# Title

> Summary: one to three sentences.

Tags: tag1, tag2, tag3

## Why This Matters
## Core Idea
## How It Works
## Implementation Walkthrough
## Pitfalls and Tradeoffs
## Practical Checklist
## Conclusion
```

## Source Fidelity

- Treat the source as evidence, not raw prose to rewrite.
- Attribute claims to the source when they are not generally known.
- If a claim depends on a specific version, include that version or mark it as needing confirmation.
- Do not turn an exploratory demo into production guidance without caveats.

## Final Package

Deliver these files when the user asks for Markdown output:

- `zh.md`: Chinese publish-ready article.
- `en.md`: English publish-ready article.
- `visual-manifest.json`: asset inventory and source mapping.
- `assets/screenshots/`: selected screenshots from video or source material.
- `assets/diagrams/`: Excalidraw exports or other generated diagrams in PNG/SVG form.
- `assets/icons/`: icons only when useful for compact labels.
