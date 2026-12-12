# Component Engineering

**Inputs**

The chosen DNA and the existing component and token system.

**Output**

A component strategy covering behavior, states, appearance, and reuse.

## Procedure

Reuse suitable behavior and accessibility primitives. Keep behavior contracts and appearance tokens independently reviewable. Define loading, empty, error, disabled, focus, selection, and validation where relevant. Compare native, headless, and styled implementations only when the current stack has a concrete gap. Link tokens to semantic roles and use the project's current token format.
