"""Render a concept-board JSON file as standalone HTML using the standard library."""

import argparse
from html import escape
import json
from pathlib import Path
import re


LAYOUTS = {"focused", "split", "workspace", "editorial"}
DENSITIES = {"low", "medium", "high"}
PALETTE_ROLES = ("background", "surface", "text", "accent")
TEXT_LIMITS = {
    "name": 48,
    "typography": 100,
    "interaction": 140,
    "primary_action": 48,
    "tradeoff": 180,
    "responsive": 140,
}

STYLE = """
:root { color-scheme: light; font: 16px/1.5 system-ui, sans-serif; color: #17222a; background: #f4f6f7; }
* { box-sizing: border-box; }
body { margin: 0; padding: clamp(1rem, 4vw, 3rem); }
main { max-width: 90rem; margin: auto; }
h1, h2, h3, p { margin: 0; overflow-wrap: anywhere; }
h1 { font-size: clamp(1.65rem, 2.8vw, 2.6rem); line-height: 1.1; }
header > p { color: #495763; margin-top: .7rem; max-width: 60ch; }
.concepts { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(22rem, 100%), 1fr)); gap: 1.25rem; margin-top: 1.75rem; }
article { background: #fff; border: 1px solid #d6dce0; border-radius: .8rem; padding: 1rem; min-width: 0; }
h2 { font-size: 1.25rem; margin-bottom: .65rem; }
h3 { font-size: .95rem; margin-block: 1rem .4rem; }
.mock { display: grid; gap: .4rem; min-height: 13rem; padding: .65rem; background: var(--bg); border-radius: .45rem; }
.region, .action { display: grid; align-content: center; padding: .45rem; min-width: 0; overflow-wrap: anywhere; font-size: .8rem; }
.region { background: var(--surface); color: var(--surface-ink); border-radius: .2rem; border: 1px solid currentColor; }
.action { justify-self: start; background: var(--accent); color: var(--accent-ink); border-radius: .2rem; font-weight: 700; grid-column: 1 / -1; }
.workspace { grid-template-columns: 1fr 1.45fr 1fr; grid-template-rows: 1fr auto; }
.split { grid-template-columns: .85fr 1.15fr; grid-template-rows: 1fr 1fr auto; }
.split > .region:first-child { grid-row: span 2; }
.editorial { grid-template-columns: 1.2fr 1fr; grid-template-rows: 1.4fr 1fr auto; }
.editorial > .region:first-child { grid-column: 1 / -1; }
.focused { grid-template-columns: 1fr; grid-template-rows: 1.4fr 1fr 1fr auto; }
.swatches { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .5rem; margin: 0; }
.swatch dt { text-transform: capitalize; }
.swatch dd { margin: 0; display: flex; align-items: center; gap: .35rem; }
.chip { width: 1.1rem; height: 1.1rem; border-radius: .2rem; border: 1px solid #8a959e; flex: none; background: var(--swatch); }
.swatch code { font-size: .77rem; }
.details { margin: 1rem 0 0; border-top: 1px solid #d6dce0; }
.detail { display: grid; gap: .15rem; padding: .45rem 0; }
dt { font-size: .78rem; font-weight: 700; color: #465562; }
dd { margin: 0; font-size: .9rem; overflow-wrap: anywhere; }
@media print { body { padding: 0; } article { break-inside: avoid; } * { print-color-adjust: exact; } }
"""


def require_fields(data, fields, label):
    if not isinstance(data, dict) or set(data) != set(fields):
        raise ValueError(f"{label} must contain exactly {', '.join(fields)}")


def require_text(value, limit, label):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"{label} must be nonempty text up to {limit} characters")


def validate(board):
    require_fields(board, ("schema_version", "title", "scenario", "concepts"), "Board")
    if type(board["schema_version"]) is not int or board["schema_version"] != 1:
        raise ValueError("schema_version must be 1")
    require_text(board["title"], 96, "title")
    require_text(board["scenario"], 240, "scenario")

    concepts = board["concepts"]
    if not isinstance(concepts, list) or not 1 <= len(concepts) <= 3:
        raise ValueError("concepts must contain one to three concepts")

    ids = set()
    for position, concept in enumerate(concepts, start=1):
        label = f"Concept {position}"
        require_fields(
            concept,
            ("id", "layout", "regions", "palette", "density", *TEXT_LIMITS),
            label,
        )
        concept_id = concept["id"]
        require_text(concept_id, 48, f"{label} id")
        if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", concept_id):
            raise ValueError(f"{label} id must be lowercase words or digits separated by hyphens")
        if concept_id in ids:
            raise ValueError(f"Duplicate concept id {concept_id!r}")
        ids.add(concept_id)

        for field, limit in TEXT_LIMITS.items():
            require_text(concept[field], limit, f"{label} {field}")
        for field, options in (("layout", LAYOUTS), ("density", DENSITIES)):
            require_text(concept[field], 32, f"{label} {field}")
            if concept[field] not in options:
                raise ValueError(f"{label} {field} must be one of {', '.join(sorted(options))}")

        regions = concept["regions"]
        if not isinstance(regions, list) or len(regions) != 3:
            raise ValueError(f"{label} regions must contain three labels")
        for region in regions:
            require_text(region, 32, f"{label} region")

        palette = concept["palette"]
        require_fields(palette, PALETTE_ROLES, f"{label} palette")
        for role, color in palette.items():
            if not isinstance(color, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", color):
                raise ValueError(f"{label} {role} must be a six-digit hex color")


def relative_luminance(color):
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [
        channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4
        for channel in channels
    ]
    return sum(channel * weight for channel, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def readable_ink(background, preferred):
    bg, fg = relative_luminance(background), relative_luminance(preferred)
    if (max(bg, fg) + 0.05) / (min(bg, fg) + 0.05) >= 4.5:
        return preferred
    return "#000000" if bg >= 0.18 else "#FFFFFF"


def render_concept(concept):
    colors = concept["palette"]
    surface_ink = readable_ink(colors["surface"], colors["text"])
    accent_ink = readable_ink(colors["accent"], colors["text"])
    css = (
        f"--bg:{colors['background']};--surface:{colors['surface']};"
        f"--surface-ink:{surface_ink};--accent:{colors['accent']};--accent-ink:{accent_ink}"
    )
    regions = "".join(f'<div class="region">{escape(region)}</div>' for region in concept["regions"])
    swatches = "".join(
        f'<div class="swatch"><dt>{role}</dt><dd>'
        f'<span class="chip" aria-hidden="true" style="--swatch:{colors[role]}"></span>'
        f'<code>{colors[role].upper()}</code></dd></div>'
        for role in PALETTE_ROLES
    )

    details = (
        ("Typography", concept["typography"]),
        ("Density", concept["density"]),
        ("Interaction", concept["interaction"]),
        ("Small screen", concept["responsive"]),
        ("Trade-off", concept["tradeoff"]),
    )
    description = "".join(
        f'<div class="detail"><dt>{label}</dt><dd>{escape(value)}</dd></div>'
        for label, value in details
    )
    return f'''
<article id="{concept['id']}">
  <h2>{escape(concept['name'])}</h2>
  <div class="mock {concept['layout']}" style="{css}">
    {regions}<span class="action">{escape(concept['primary_action'])}</span>
  </div>
  <h3>Palette</h3>
  <dl class="swatches">{swatches}</dl>
  <dl class="details">{description}</dl>
</article>'''


def render(board):
    validate(board)
    title = escape(board["title"])
    scenario = escape(board["scenario"])
    concepts = "\n".join(render_concept(concept) for concept in board["concepts"])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Concept board</title>
<style>{STYLE}</style>
</head>
<body>
<main>
  <header><h1>{title}</h1><p>{scenario}</p></header>
  <section class="concepts" aria-label="Design concepts">{concepts}</section>
</main>
</body>
</html>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path, help="Input board JSON")
    parser.add_argument("output", type=Path, help="Output HTML in an existing directory")
    args = parser.parse_args()
    try:
        if args.board.resolve() == args.output.resolve():
            raise ValueError("Input and output must be different files")
        if args.output.exists() and args.output.samefile(args.board):
            raise ValueError("Input and output must be different files")
        if args.output.suffix.lower() != ".html":
            raise ValueError("Output must have an .html extension")
        board = json.loads(args.board.read_text(encoding="utf-8-sig"))
        args.output.write_text(render(board), encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.exit(2, f"render_board: {error}\n")


if __name__ == "__main__":
    main()
