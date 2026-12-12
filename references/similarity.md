# Design memory and similarity

Project memory belongs with the approved design system. Preserve an existing source of truth, and use a product-specific Design DNA for lifecycle decisions. Cross-project comparison uses examples the user supplies or explicitly authorizes. Cross-project persistence is optional and uses approved local storage. Retain structural descriptors, case identifiers, and provenance only to the extent needed for comparison.

## Compare relevant surfaces

Match the task, viewport, and interaction state before comparing. Describe each design along layout, hierarchy, navigation, task flow, component rhythm, density, geometry, typography, palette and motion. Pull evidence from renders and tool output when accessible. Mark missing axes as unknown. Avoid treating a generic structure or hue label as proof of visual duplication.

Describe unavoidable similarity from shared platforms, brand, or user conventions. For independent products, distinguish surface styling from layout and interaction. Point to the overlapping traits that matter and give one targeted differentiator consistent with user tasks. Keep product-family consistency when it was intentional.

## Optional scoring

Use scoring when repeated comparisons need consistent reporting. Score each known axis from 0 (different) through 0.5 (mixed) to 1 (similar). Apply stated weights over the known axes and report coverage, which is the known weight divided by the total planned weight. Record the axes you omitted. For comparisons intended to catch repetitive UX, use higher weights for task flow, navigation, hierarchy and layout than for palette alone. Validate the weights and any thresholds with labeled examples before issuing categorical conclusions. Same-product regression and cross-product diversity are different comparison goals.

DOM structure, geometry, rendered screenshots, descriptive tokens, and behavioral evidence are complementary. Image hashes and embedding comparisons may help at scale when specifically requested and authorized. A low visual similarity score does not by itself establish usable interaction or intentional design.

The [local tool](tooling.md) uses descriptor equality and reports 0 for different normalized descriptors and 1 for equal descriptors. The mixed score above is for an evidence-based manual assessment.
