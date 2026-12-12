# Concept preview and review

1. State the review scope and assumptions. Choose a representative screen and use the same task and sample content in each alternative. Propose two or three directions when meaningful. Give each an explicit difference in information architecture or interaction.
2. Show the core layout, named swatches, typography, density, primary action, and one relevant state or responsive implication. Explain the central trade-off in one sentence per option. Ask for the selection or concrete changes when review is a required stage. Use one question for the whole board.
3. Update the requested part of the board as feedback arrives. Record the chosen direction when appropriate and implement it only when the request grants implementation authority. Treat concept approval and implementation authorization according to the task the user gave.

## Preview methods

Default to a low-cost, local board. Use the host's existing preview tool or the bundled HTML renderer. Prepare input using [board schema](../assets/concept-board.schema.json) and [example input](../assets/concept-board.example.json). Copy the schema or example content conceptually by making a task-specific JSON input. Use safe sample data with locally installed fonts. Run from any directory with the paths adjusted for the workspace.

```text
python <skill-dir>/scripts/render_board.py <board.json> <preview.html>
```

The self-contained board offers a structure diagram and exact swatch values. It has no external assets, scripts, or network requests. Open it locally or use the existing browser tools to capture a PNG when the user requests an image and rendering is available. Explain that a review board is a concept preview. Keep the board within the user's requested workspace and share the preview through an available artifact or link.

Use an image-generation tool when the user requests generated visuals or when a high-fidelity mood board is appropriate and authorized. Start with one composite image and safe content. Keep the written design brief and validated tokens as the source for precise text and colors. If no image or browser preview is available, provide a labeled wireframe and palette values in chat or link the HTML board. Report the form of preview delivered.

## Decide whether to wait

Wait when the user explicitly asked to approve the preview before implementation, or when the design direction is a material unresolved choice requiring their decision. A preview-only request ends with the preview and the relevant feedback prompt. If the user already set the direction or asked you to choose and build, proceed within scope. Do not create an approval stage for small changes.
