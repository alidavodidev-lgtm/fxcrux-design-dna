# Rendered verification

Validate the smallest representative path that covers the relevant change. Use the current app's build, test, and browser setup. For new pages or major layout changes, inspect the rendered primary task at appropriate viewport sizes and verify important interactions. Use realistic text and expected data ranges. For a focused fix, cover the affected state and established responsive behavior.

Use checks appropriate to the change.

- **Visual and layout:** Hierarchy, alignment, overflow, wrapping, density, responsiveness, tokens, and the chosen product identity.
- **Behavior:** Primary task, keyboard navigation and visible focus, recovery, and relevant loading, empty, success, and error states.
- **Accessibility and localization:** Semantics, meaningful accessible names, contrast, target sizes, status signals, magnification or reflow, RTL, and reduced motion where applicable.
- **Performance:** Rendering or asset regressions when relevant. Capture test conditions and compare an existing baseline when available.

Report what was rendered or tested and distinguish source inspection, automated checks, and human research. For an audit, attach observed evidence, severity, and a focused fix. A score or finding needs an observable criterion. Use the user's actual tasks, or explicitly label a scenario walkthrough as simulated.

For a requested benchmark, control the model, tool access, token budget, brief, and number of trials. Compare task success, errors, accessibility, consistency, distinctiveness, runtime cost, and time. Set a stop condition and separate blind review from automated measurements. Keep benchmarks outside ordinary editing.
