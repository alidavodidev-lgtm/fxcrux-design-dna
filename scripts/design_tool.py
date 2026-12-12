"""Record Design DNA and compare explicitly supplied design evidence."""

import argparse
import json
import math
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def text(value, label, limit=120):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"{label} must be nonempty text of at most {limit} characters")
    return value.strip()


def record(data, schema, label):
    if not isinstance(data, dict):
        raise ValueError(f"{label} must be an object")
    if set(data) - set(schema["properties"]) or set(schema.get("required", ())) - set(data):
        raise ValueError(f"{label} has missing required fields or unsupported fields")
    return data


def validate(data, schema, label):
    """Validate the structural keywords used by the bundled local schemas."""
    kind = schema.get("type")
    kinds = {
        "object": lambda value: isinstance(value, dict),
        "array": lambda value: isinstance(value, list),
        "string": lambda value: isinstance(value, str),
        "integer": lambda value: type(value) is int,
        "number": lambda value: type(value) is int or (type(value) is float and math.isfinite(value)),
        "null": lambda value: value is None,
    }
    if kind and not any(kinds[name](data) for name in ([kind] if isinstance(kind, str) else kind)):
        raise ValueError(f"{label} has an invalid type")
    if "const" in schema and (data != schema["const"] or type(data) is not type(schema["const"])):
        raise ValueError(f"{label} has an unsupported value")
    if "enum" in schema and data not in schema["enum"]:
        raise ValueError(f"{label} has an unsupported value")
    if isinstance(data, dict) and "properties" in schema:
        record(data, schema, label)
        if len(data) < schema.get("minProperties", 0):
            raise ValueError(f"{label} has too few fields")
        for key, value in data.items():
            validate(value, schema["properties"][key], f"{label}.{key}")
    if isinstance(data, list):
        if not schema.get("minItems", 0) <= len(data) <= schema.get("maxItems", len(data)):
            raise ValueError(f"{label} has an invalid item count")
        for index, value in enumerate(data):
            validate(value, schema["items"], f"{label}[{index}]")
    if isinstance(data, str):
        text(data, label, schema.get("maxLength", max(1, len(data))))
        if len(data) < schema.get("minLength", 0):
            raise ValueError(f"{label} is too short")
        if "pattern" in schema and not re.search(schema["pattern"], data):
            raise ValueError(f"{label} has an invalid format")
    if type(data) in (int, float):
        if data < schema.get("minimum", data) or data > schema.get("maximum", data):
            raise ValueError(f"{label} has an invalid value")


def checked(path, stem):
    data = read(path)
    validate(data, read(ROOT / "assets" / f"{stem}.schema.json"), stem)
    if stem == "design-dna" and (data["status"] == "selected") != ("selection_source" in data):
        raise ValueError("A selected DNA requires a selection source and a proposed DNA omits it")
    return data


def fingerprint(args):
    dna = checked(args.dna, "design-dna")
    experience, visual = dna["experience"], dna["visual"]
    result = {
        "schema_version": 1,
        "project_id": dna["project_id"],
        "scenario": text(args.scenario, "scenario"),
        "viewport": text(args.viewport, "viewport", 48),
        "state": text(args.state, "state", 48),
        "source": "proposal",
        "axes": {
            "layout": experience["layout"],
            "hierarchy": dna.get("composition", {}).get("hierarchy"),
            "navigation": experience["navigation"],
            "task_flow": experience["interaction"],
            "density": visual["density"],
            "geometry": visual["geometry"],
            "typography": visual["typography"],
            "palette": "/".join(visual["palette"][key].upper() for key in ("background", "surface", "text", "accent")),
            "motion": visual["motion"],
        },
    }
    return result


def weighted_report(scores, weights, scale):
    known = {key: scores[key] for key in weights if scores.get(key) is not None}
    covered = sum(weights[key] for key in known)
    return {
        "score_pct": round(100 * sum(weights[key] * score for key, score in known.items()) / (scale * covered), 2) if covered else None,
        "weighted_coverage_pct": round(100 * covered / sum(weights.values()), 2),
        "missing": [key for key in weights if key not in known],
    }


def normalized(value):
    return " ".join(value.casefold().split())


def context_key(fingerprint):
    return tuple(normalized(fingerprint[key]) for key in ("scenario", "viewport", "state"))


def compare(left, right, weights):
    if context_key(left) != context_key(right):
        raise ValueError("Match the scenario, viewport, and state before comparing")
    scores = {}
    for key in weights:
        a, b = (item["axes"].get(key) for item in (left, right))
        scores[key] = int(normalized(a) == normalized(b)) if a and b else None
    return {
        "method": "normalized descriptor equality",
        "sources": [left["source"], right["source"]],
        "axis_scores": scores,
        **weighted_report(scores, weights, 1),
    }


def compare_registry(args, weights):
    target = checked(args.target, "design-fingerprint")
    registry = read(args.registry)
    schema = read(ROOT / "assets/design-registry.schema.json")
    registry = record(registry, schema, "registry")
    if type(registry["schema_version"]) is not int or registry["schema_version"] != 1:
        raise ValueError("Unsupported registry schema version")
    if not isinstance(registry["fingerprints"], list):
        raise ValueError("Registry fingerprints must be an array")
    fingerprint_schema = read(ROOT / "assets/design-fingerprint.schema.json")
    results = []
    seen = set()
    for item in registry["fingerprints"]:
        validate(item, fingerprint_schema, "registry fingerprint")
        project = item["project_id"].strip().casefold()
        identity = (project, context_key(item))
        if identity in seen:
            raise ValueError("Duplicate project fingerprint for the same scenario, viewport, and state")
        seen.add(identity)
        if project != target["project_id"].strip().casefold() and context_key(item) == context_key(target):
            result = compare(target, item, weights)
            results.append({"project_id": item["project_id"], **result})
    # Keep the results with the strongest evidence first.
    results.sort(key=lambda item: (-item["weighted_coverage_pct"], -(item["score_pct"] or 0), item["project_id"]))
    return {"comparable_projects": len(results), "results": results[:args.limit]}


def evaluate(args):
    entry = checked(args.input, "evaluation")
    rubric = read(ROOT / "benchmarks" / "rubric.json")
    return {
        "brief_id": entry["brief_id"],
        "method": entry["method"],
        **weighted_report(entry["scores"], rubric["criteria"], max(rubric["scale"])),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    dna = commands.add_parser("dna", help="Validate and normalize an authored DNA record")
    dna.add_argument("input", type=Path)
    fingerprint_cmd = commands.add_parser("fingerprint", help="Extract a proposal fingerprint from a DNA record")
    fingerprint_cmd.add_argument("dna", type=Path)
    fingerprint_cmd.add_argument("--scenario", required=True)
    fingerprint_cmd.add_argument("--viewport", required=True)
    fingerprint_cmd.add_argument("--state", default="default")
    compare_cmd = commands.add_parser("compare", help="Compare comparable fingerprint records")
    compare_cmd.add_argument("left", type=Path)
    compare_cmd.add_argument("right", type=Path)
    portfolio = commands.add_parser("portfolio", help="Compare with matching authorized local project fingerprints")
    portfolio.add_argument("target", type=Path)
    portfolio.add_argument("registry", type=Path)
    portfolio.add_argument("--limit", type=int, choices=range(1, 26), default=5, metavar="1-25")
    evaluate_cmd = commands.add_parser("evaluate", help="Summarize evidence entered against the benchmark rubric")
    evaluate_cmd.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "dna":
            result = checked(args.input, "design-dna")
        elif args.command == "fingerprint":
            result = fingerprint(args)
            validate(result, read(ROOT / "assets/design-fingerprint.schema.json"), "fingerprint")
        elif args.command == "compare":
            weights = read(ROOT / "knowledge" / "similarity-weights.json")
            result = compare(checked(args.left, "design-fingerprint"), checked(args.right, "design-fingerprint"), weights)
        elif args.command == "portfolio":
            result = compare_registry(args, read(ROOT / "knowledge" / "similarity-weights.json"))
        else:
            result = evaluate(args)
        print(json.dumps(result, indent=2, ensure_ascii=True))
    except (OSError, ValueError) as error:
        parser.exit(2, f"design_tool: {error}\n")


if __name__ == "__main__":
    main()
