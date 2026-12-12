# FXCRUX Design DNA

Create product-specific UI and UX directions, compare visual concepts, and review designs without adding a default approval gate to everyday work.

## Install for your Codex user account

Clone this repository into your personal Codex skills directory.

### Windows PowerShell

```powershell
$skillPath = Join-Path $env:USERPROFILE '.agents/skills/fxcrux-design-dna'
git clone https://github.com/alidavodidev-lgtm/fxcrux-design-dna.git $skillPath
```

### macOS or Linux

```sh
git clone https://github.com/alidavodidev-lgtm/fxcrux-design-dna.git "$HOME/.agents/skills/fxcrux-design-dna"
```

If you already have a project-local copy, use one installation per project to avoid duplicate entries. If the skill does not appear, restart Codex.

## Use

> Use $fxcrux-design-dna. Propose two distinct layouts for an incident workspace. Show an offline visual comparison and wait for my selection before implementation.

Open the [skill instructions](SKILL.md) and [concept review guide](references/concept-review.md). The local concept board uses Python's standard library. Try the example from the repository root:

```sh
python scripts/render_board.py assets/concept-board.example.json preview.html
```

## Advanced workflows

The [workflow routes](references/workflow-routes.md) map requests to 16 specialized engines. A new independent product gets its own structural, behavioral, and visual design DNA. Small changes reuse the approved design record.

The [local tools](references/tooling.md) validate DNA records, extract proposal fingerprints, compare supplied descriptors and summarize rubric scores. The [benchmark fixtures](benchmarks/briefs.json) contain 20 product briefs. The tools use only Python's standard library.

## Update

Run `git pull --ff-only` from the installed skill directory.
