# Design decisions

## Gather only the context needed

Read the existing design system and the normal entry point for the surface when present. Capture the primary task, audience and expertise, content hierarchy, task frequency, consequence of mistakes, device and input, session length, localization, accessibility, platform, and performance needs. Include brand constraints that constrain actual design choices. Ask about unknowns only if they materially alter the direction.

Translate each requirement into a decision with a reason. A dense monitoring product may need predictable landmarks, scannable numerals, and low-distraction alerts. A first-use application may need one clear next action, progressive disclosure, and inline recovery. Similar industries can need very different workflows.

## Design across the axes that matter

| Axis | Useful candidates and constraints |
|---|---|
| Information architecture | Task flow, object hierarchy, workspace, contextual tools, primary and secondary actions. Validate entry, exit, and confirmation points. |
| Composition | Focused column, master/detail, split pane, timeline, editorial grid, canvas, multi-pane workspace. Adapt hierarchy for small screens instead of squeezing desktop. |
| Interaction | Search, browsing, direct manipulation, keyboard shortcuts, guided steps, contextual actions, touch. Confirm discoverability, feedback, and recovery. |
| Color | Semantic roles, neutral and accent hierarchy, status pairs, perception and contrast. Preserve status meaning across themes and avoid color-only signals. |
| Typography | Hierarchy, language coverage, readability, optical size, tabular numerals, variable or system fonts, performance. |
| Geometry and depth | Spacing scale, alignment, density, borders, corner treatment, layering, and focus. Apply them consistently within the product. |
| Visual content | Product imagery, data, illustrations, and references serving the primary task. Extract a principle from a reference and design an original result. |
| Motion | State change, continuity, feedback, and orientation. Respect reduced motion and avoid delaying interaction. |
| Components | Separate behavior from appearance. Reuse the product's accessible primitives when suitable and add styles that express the selected direction. |
| Adaptation | Keyboard and touch, wide screens, localization and RTL, loading affordances, weak connections, smaller screens, and assistive technology. |

## Capture a durable direction only when useful

Use the user's existing design document location or agree on a project-local location when design persistence is requested. Establish a proposed DNA for each independent product designed under this workflow. When a direction is selected and project writes are in scope, save it to `design-dna.json` or an existing equivalent design record. For an existing product, preserve and revise only the relevant established decisions. Use the [schema](../assets/design-dna.schema.json) and [example](../assets/design-dna.example.json). Keep proposal and selected state distinguishable. Record the rationale, optional rejected alternatives, required states, and the source of selection. An agent-directed implementation can use `selection_source: "delegated"` when the user has delegated choice. Use `"user"` only for an actual user decision. Keep stable identifiers during revisions.

When an approved design system already exists, update the current source of truth within scope and use its own token format. Avoid a second canonical copy. Preserve approved decisions and touch only affected surfaces or tokens.
