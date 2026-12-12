---
name: fxcrux-design-dna
description: Create or review distinctive, product-specific UI and UX for a new interface, substantial redesign, or explicit design exploration. Use for design direction, layout and interaction concepts, design previews, or cross-product similarity review. Routine visual fixes follow the existing design.
---

# FXCRUX Design DNA

## Scope and notice

Honor the user's brief, existing product decisions, delivery scope, and applicable project instructions. Before the first tool action for this workflow, briefly state the design work you will do and whether it includes a preview or selection. For chat-only work, put the notice before the design output. Combine notices when two skills apply. Continue immediately with routine authorized work.

## Choose the smallest workflow

- **Focused edit:** Preserve the existing design system and task flow. Use the relevant components or tokens and check the affected states. Skip concept generation and persistent design artifacts.
- **Defined direction or direct implementation:** Apply the supplied direction and resolve routine design choices locally. Use [design decisions](references/design-decisions.md) for a meaningful gap, and verify the implemented surface. An instruction to proceed directly or choose autonomously authorizes proceeding with a suitable direction within scope, including a substantial redesign.
- **Open exploration:** Define users, primary task, environment, required states, success criteria, and constraints. Compare two or three concepts that differ in layout or interaction as well as visual treatment. Use [concept review](references/concept-review.md) for the visual board and approval workflow.
- **Audit or consistency review:** Inspect the requested surface and report actionable evidence. Use [rendered verification](references/verification.md) and optionally [design memory and similarity](references/similarity.md) when comparing actual examples. Only implement revisions within the user's requested scope.

## Decide and validate

Derive visual direction from the tasks, product content, brand, and usage context. Identify the primary action, information hierarchy, navigation, and critical failure states before deciding palette, type, geometry, and motion. Favor conventions users can already operate when the task warrants them. Use purposeful differences across independent products while protecting consistency within each product.

Use [concept review](references/concept-review.md) when the user asks to approve or change a direction, when a preview is requested, or when the user delegates exploration without committing to a direction. Pause for input only for an explicit approval stage or an unresolved material direction that the user needs to decide. Continue direct implementation when the brief supplies the direction or asks you to choose. Respect later decisions and preserve approved choices.

Reuse existing stack and components. This skill owns UX and visual decisions. Universal Infrastructure Architect owns system boundaries and cross-service choices. If both materially contribute, share the brief and task constraints, assign each decision once, and combine the result. Open [companion skills](references/companion-skills.md) only for a specific gap or named recommendation. Announce a selected installed companion before using it. Treat its guidance as advisory within the assigned subtask and avoid recursive skill activation.

## Product DNA and optional engines

For a new independent product in scope, define its own product-specific DNA from the primary tasks, interaction model, composition, and visual identity. If project writes are authorized, persist the chosen direction as `design-dna.json` or in the equivalent canonical design record. In a chat-only proposal, present the proposed direction in the requested response. Reuse the approved DNA for edits to existing products.

Use [workflow routes](references/workflow-routes.md) only when the task needs a specialized module. For a new product, use [Design DNA Generator](engines/design-dna-generator.md) for the record. Use [Diversity](engines/diversity-engine.md) for repeated designs with comparable evidence and [Design Evaluation](engines/design-evaluation.md) for requested benchmarking.

When the task calls for repeatable local evidence, see [local tools](references/tooling.md).

## Budget

Load only the relevant reference. Use one compact concept board per review round and local previews where available. Bundle feedback before revising. Skip new dependencies, external tools, paid image generation, shared memory, and full-site audits unless the task calls for them and the action is authorized. Use existing project tooling for targeted render checks. Mark conclusions supported by inspection or testing and distinguish hypotheses.
