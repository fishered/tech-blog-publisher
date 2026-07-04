# Bilingual Markdown Standards

## Localization

Create equivalent articles, not word-for-word translations.

Chinese:

- Use direct, practical phrasing.
- Keep technical identifiers in English when that is how engineers search for them.
- Explain abbreviations the first time they appear.
- Avoid empty promotional language.

English:

- Use idiomatic technical prose.
- Preserve concrete examples, code, commands, and configuration.
- Avoid awkward translation of Chinese rhetorical structures.
- Keep claims precise and bounded.

## Structure Parity

`zh.md` and `en.md` should have matching technical scope:

- Same concepts and claims.
- Same code blocks.
- Same visuals, unless a platform-specific reason requires otherwise.
- Localized headings are allowed; the heading hierarchy should remain parallel.

## Markdown

Use portable Markdown:

- Fenced code blocks with language identifiers.
- Relative image paths under `assets/`.
- Tables only when they improve scanning.
- No raw HTML unless the target platform requires it.
- Keep frontmatter only when requested by the platform.

Image format:

```markdown
![Alt text](assets/screenshots/01_architecture-overview.png)

Caption: short context sentence.
```

## Technical Text

- Never translate function names, classes, package names, CLI flags, environment variables, or file paths.
- Translate explanatory comments only if they are prose.
- Preserve version numbers and commands exactly.
- If source versions are unknown, say so or omit version-specific claims.

## Publishing Polish

Before finalizing:

- Remove transcript filler and repeated points.
- Make introductions shorter than spoken openings.
- Make section transitions explicit.
- Check every image link.
- Ensure the conclusion gives practical next steps.
