# Local tools

Use the existing project tooling for browser inspection, screenshot capture, or accessibility checks. These Python helpers run only when called and require only the standard library.

```sh
python scripts/render_board.py assets/concept-board.example.json preview.html
python scripts/design_tool.py dna assets/design-dna.example.json
python scripts/design_tool.py fingerprint assets/design-dna.example.json --scenario triage --viewport desktop
python scripts/design_tool.py compare first-fingerprint.json second-fingerprint.json
python scripts/design_tool.py portfolio assets/design-fingerprint.example.json assets/design-registry.example.json
python scripts/design_tool.py evaluate benchmarks/simulated-evaluation.json
```

The DNA command validates authored content and prints normalized JSON. The fingerprint command extracts a proposal fingerprint, whose source remains labeled proposal. For rendered designs, use actual UI evidence from the existing browser tooling and encode observed descriptors under the [fingerprint schema](../assets/design-fingerprint.schema.json). Use a consistent descriptor vocabulary across samples. The compare command measures matches between known descriptors for a matched scenario, viewport, and state. It reports coverage separately and does not imply pixel or semantic similarity. The evaluation command summarizes supplied observations using the [rubric](../benchmarks/rubric.json). It does not perform or simulate user tests.

Files and memory stay local. The helper tools print to stdout unless an explicit HTML output path is supplied. Persist fingerprints to a user-approved local path only when requested. The [20 benchmark briefs](../benchmarks/briefs.json) are fixtures for evaluation and carry no measured claims.

For repeated comparisons, use the [local registry format](../assets/design-registry.example.json). Keep one current compact fingerprint per product and matched scenario, viewport, and state. The portfolio command skips the same product and unrelated contexts, ranks matching records by evidence coverage first, and caps the report size. It never scans the workspace or writes the registry.
