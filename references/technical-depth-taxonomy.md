# Technical Depth Taxonomy

Use this file when deciding how deep the article should go.

## Beginner

Goal: understand the concept and complete a guided task.

Include:

- Definitions and prerequisites.
- Step-by-step setup.
- One happy-path example.
- Common errors and simple fixes.

Avoid:

- Dense architecture tradeoffs before the reader has a working model.
- Too many alternatives.

## Practitioner

Goal: apply the technique in real projects.

Include:

- Architecture context.
- Code/config walkthrough.
- Tradeoffs and operational notes.
- Debugging and testing advice.
- Practical checklist.

Avoid:

- Explaining every basic term.
- Hiding caveats.

## Senior Engineer

Goal: evaluate design quality and production readiness.

Include:

- Failure modes.
- Observability, reliability, security, cost, and maintainability.
- Migration strategy.
- Performance constraints.
- Design alternatives with tradeoffs.

Avoid:

- Tutorial-only structure.
- Claims without evidence.

## Architect or Tech Lead

Goal: make or review system decisions.

Include:

- Component boundaries and ownership.
- Data flow and dependency risks.
- Cross-team impact.
- Governance, standards, rollback strategy.
- Decision records or option matrix.

Avoid:

- Tool-only framing.
- Overly narrow implementation detail unless it drives the decision.
