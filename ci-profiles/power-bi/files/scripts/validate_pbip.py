"""Check the files and references of versioned Power BI projects."""
import argparse
import json
from pathlib import Path


def read_json(path, root):
    if not path.resolve().is_relative_to(root):
        raise ValueError(f"{path}: path leaves project")
    try:
        value = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path}: invalid JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected JSON object")
    return value


def referenced_path(base, reference, root):
    if not isinstance(reference, str) or not reference or Path(reference).is_absolute():
        raise ValueError(f"{base}: invalid relative path: {reference!r}")
    path = (base / reference).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"{base}: path leaves project: {reference}")
    return path


def validate(root):
    root = root.resolve()
    projects = sorted(root.glob("*.pbip"))
    if not projects:
        raise ValueError(f"{root}: no .pbip project found")
    definitions = set()
    for project in projects:
        artifacts = read_json(project, root).get("artifacts")
        if not isinstance(artifacts, list) or not artifacts:
            raise ValueError(f"{project}: no report artifacts")
        for artifact in artifacts:
            if not isinstance(artifact, dict) or not isinstance(artifact.get("report"), dict):
                raise ValueError(f"{project}: invalid report artifact")
            report = referenced_path(root, artifact["report"].get("path"), root)
            metadata = read_json(report / "definition.pbir", root)
            reference = metadata.get("datasetReference")
            if not isinstance(reference, dict) or not isinstance(reference.get("byPath"), dict):
                raise ValueError(f"{report}: expected a local semantic model")
            model = referenced_path(report, reference["byPath"].get("path"), root)
            read_json(model / "definition.pbism", root)
            definition = model / "definition"
            tmdl_files = list(definition.rglob("*.tmdl"))
            if not (definition / "model.tmdl").is_file() or not tmdl_files:
                raise ValueError(f"{definition}: missing model TMDL")
            for path in tmdl_files:
                if not path.resolve().is_relative_to(root):
                    raise ValueError(f"{path}: path leaves project")
                if not path.read_text(encoding="utf-8-sig").strip():
                    raise ValueError(f"{path}: empty TMDL")
            definitions.add(definition)

            report_definition = report / "definition"
            json_files = list(report_definition.rglob("*.json"))
            if not json_files:
                raise ValueError(f"{report_definition}: no report JSON")
            for path in json_files:
                read_json(path, root)
            pages = report_definition / "pages"
            page_index = read_json(pages / "pages.json", root)
            order = page_index.get("pageOrder")
            if not isinstance(order, list) or not order or any(not isinstance(name, str) for name in order):
                raise ValueError(f"{pages}: invalid pageOrder")
            if len(order) != len(set(order)):
                raise ValueError(f"{pages}: duplicate pageOrder")
            actual = {path.parent.name for path in pages.glob("*/page.json")}
            if set(order) != actual:
                raise ValueError(f"{pages}: pageOrder differs from page files")
            for name in order:
                page = read_json(pages / name / "page.json", root)
                if page.get("name") != name:
                    raise ValueError(f"{pages / name}: page name differs from directory")
            for key in ("activePageName", "landingPageName"):
                if page_index.get(key) not in order:
                    raise ValueError(f"{pages}: {key} does not reference a page")
    return sorted(definitions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--definitions", action="store_true")
    args = parser.parse_args()
    try:
        definitions = validate(Path(args.root))
    except (ValueError, OSError, UnicodeError) as exc:
        parser.exit(1, f"PBIP INVALID: {exc}\n")
    if args.definitions:
        for definition in definitions:
            print(definition)
    else:
        print(f"PBIP OK: {len(definitions)} semantic model definition(s)")
