"""Offline checks for Fabric Git .platform v2, Notebook and DataPipeline files."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from uuid import UUID


def read_object(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(value, dict):
        raise ValueError(f"{path.name}: expected JSON object")
    return value


def text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    ids: set[UUID] = set()
    platforms: list[Path] = []
    # Do not follow links or read content outside the selected project.
    for path in root.rglob("*"):
        if any(part in {".git", ".ai", "node_modules", ".venv"} for part in path.relative_to(root).parts):
            continue
        if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
            errors.append(f"{path.relative_to(root)}: unsupported link/junction")
            continue
        if ((path.is_dir() and path.suffix in {".Notebook", ".DataPipeline"})
                or path.name == "pipeline-content.json" or path.name.startswith("notebook-content.")):
            folder = path if path.is_dir() else path.parent
            if not (folder / ".platform").is_file():
                errors.append(f"{folder.relative_to(root)}: missing .platform")
        if path.name in {"item.metadata.json", "item.config.json"}:
            errors.append(f"{path.relative_to(root)}: unsupported legacy Fabric metadata")
        if path.name == ".platform":
            platforms.append(path)
    if not platforms:
        errors.append("No Fabric .platform items found")
    if errors:
        return errors
    for platform in sorted(platforms):
        folder = platform.parent
        try:
            data = read_object(platform)
            metadata, config = data.get("metadata"), data.get("config")
            if not isinstance(metadata, dict) or not isinstance(config, dict):
                raise ValueError("metadata and config must be objects")
            if not text(metadata.get("displayName")) or not text(metadata.get("type")):
                raise ValueError("metadata.type and displayName must be nonempty strings")
            if config.get("version") != "2.0":
                raise ValueError("unsupported .platform config.version (expected 2.0)")
            logical_id = config.get("logicalId")
            if not isinstance(logical_id, str):
                raise ValueError("logicalId must be a UUID string")
            identity = UUID(logical_id)
            if identity in ids:
                raise ValueError("duplicate logicalId")
            ids.add(identity)
            kind = metadata["type"]
            if kind == "Notebook":
                sources = [folder / f"notebook-content.{suffix}" for suffix in ("py", "sql", "scala", "r", "ipynb")]
                sources = [source for source in sources if source.is_file()]
                if len(sources) != 1:
                    raise ValueError("Notebook requires exactly one supported notebook-content file")
                source = sources[0]
                if source.suffix == ".ipynb":
                    if not isinstance(read_object(source).get("cells"), list):
                        raise ValueError("Notebook ipynb.cells must be an array")
                elif not source.read_text(encoding="utf-8-sig").strip():
                    raise ValueError("Notebook content must not be empty")
            elif kind == "DataPipeline":
                properties = read_object(folder / "pipeline-content.json").get("properties")
                if not isinstance(properties, dict):
                    raise ValueError("DataPipeline properties must be an object")
                activities = properties.get("activities", [])
                if not isinstance(activities, list):
                    raise ValueError("DataPipeline activities must be an array")
                for activity in activities:
                    if (not isinstance(activity, dict) or not text(activity.get("name"))
                            or not text(activity.get("type")) or not isinstance(activity.get("typeProperties"), dict)):
                        raise ValueError("DataPipeline activity requires name, type and typeProperties object")
            else:
                raise ValueError(f"unsupported Fabric item type: {kind}")
        except (OSError, ValueError) as exc:
            errors.append(f"{platform.relative_to(root)}: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("root must be a directory")
    errors = validate(args.root.resolve())
    for error in errors:
        print(error)
    if not errors:
        print("Fabric static checks passed (Notebook/DataPipeline only; no runtime or remote validation)")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
