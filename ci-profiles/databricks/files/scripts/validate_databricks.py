"""Offline checks for local Databricks bundle jobs; no runtime or remote validation."""
from __future__ import annotations

import argparse
import fnmatch
from pathlib import Path, PureWindowsPath

import yaml


class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate keys instead of silently replacing earlier settings."""


def unique_mapping(loader, node):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if not isinstance(key, str) or key in mapping:
            raise ValueError("mapping keys must be unique strings")
        mapping[key] = loader.construct_object(value_node)
    return mapping


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def reject_dynamic_python(config: dict) -> None:
    experimental = config.get("experimental", {})
    if not isinstance(experimental, dict):
        raise ValueError("experimental must be an object")
    if "python" in config or "python" in experimental:
        raise ValueError("unsupported dynamic Python bundle configuration")


def safe_path(root: Path, path: Path) -> Path:
    # Check links before resolving: resolving first would conceal internal links.
    if not path.is_absolute():
        path = root / path
    if not path.is_relative_to(root):
        raise ValueError("path escapes project")
    current = root
    for part in path.relative_to(root).parts:
        if part == "..":
            current = current.parent
        elif part != ".":
            current = current / part
        if not current.is_relative_to(root):
            raise ValueError("path escapes project")
        if current.is_symlink() or (hasattr(current, "is_junction") and current.is_junction()):
            raise ValueError("unsupported link/junction")
    if not path.resolve().is_relative_to(root):
        raise ValueError("path escapes project")
    return path


def local_reference(value: object) -> str:
    if not text(value):
        raise ValueError("local path must be a nonempty string")
    if ("$" in value or ":" in value or "\\" in value or value.startswith("/")
            or PureWindowsPath(value).drive):
        raise ValueError("unsupported remote, absolute or substituted path")
    return value


def include_files(root: Path, pattern: object) -> list[Path]:
    pattern = local_reference(pattern)
    parts = pattern.split("/")
    if any(part in {"..", ""} for part in parts):
        raise ValueError("include must remain inside project")
    pending = [(root, 0)]
    found = set()
    while pending:
        folder, index = pending.pop()
        if index == len(parts):
            if folder.is_file():
                found.add(folder)
            continue
        if not folder.is_dir():
            continue
        part = parts[index]
        if part == "**":
            pending.append((folder, index + 1))
        for entry in folder.iterdir():
            if part == "**" or fnmatch.fnmatchcase(entry.name, part):
                safe_path(root, entry)
                if part == "**":
                    if entry.is_dir():
                        pending.append((entry, index))
                else:
                    pending.append((entry, index + 1))
    if not found:
        raise ValueError("include pattern has no matching files")
    return sorted(found)


def check_job(root: Path, source: Path, job: object) -> None:
    if not isinstance(job, dict) or not isinstance(job.get("tasks"), list) or not job["tasks"]:
        raise ValueError("job requires a nonempty tasks list")
    tasks = {}
    for task in job["tasks"]:
        if not isinstance(task, dict) or not text(task.get("task_key")):
            raise ValueError("task_key must be a nonempty string")
        key = task["task_key"]
        if key in tasks:
            raise ValueError("duplicate task_key")
        tasks[key] = task
        kinds = [key for key in task if key.endswith("_task")]
        if len(kinds) != 1 or kinds[0] not in {"notebook_task", "spark_python_task"}:
            raise ValueError("unsupported task type (local notebook/python only)")
        kind = kinds[0]
        config = task[kind]
        if not isinstance(config, dict):
            raise ValueError("task configuration must be an object")
        if config.get("source", "WORKSPACE") != "WORKSPACE" or "git_source" in job:
            raise ValueError("unsupported GIT task source")
        field = "notebook_path" if kind == "notebook_task" else "python_file"
        value = local_reference(config.get(field))
        if any(mark in value for mark in "*?["):
            raise ValueError("unsupported wildcard in task path")
        path = safe_path(root, source.parent / value)
        if not path.is_file():
            raise ValueError("referenced notebook/script is missing")
    edges = {}
    for key, task in tasks.items():
        dependencies = task.get("depends_on", [])
        if not isinstance(dependencies, list):
            raise ValueError("depends_on must be a list")
        edges[key] = set()
        for dependency in dependencies:
            if not isinstance(dependency, dict) or not text(dependency.get("task_key")):
                raise ValueError("depends_on requires task_key")
            target = dependency["task_key"]
            if target not in tasks:
                raise ValueError("depends_on references unknown task_key")
            edges[key].add(target)
    # Remove ready tasks until only a cycle (if any) remains.
    completed = set()
    while len(completed) < len(edges):
        ready = {key for key, dependencies in edges.items() if key not in completed and dependencies <= completed}
        if not ready:
            raise ValueError("task dependency cycle")
        completed.update(ready)


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    if root.is_symlink() or (hasattr(root, "is_junction") and root.is_junction()):
        return ["unsupported project root link/junction"]
    root = root.resolve()
    pending = [root / "databricks.yml"]
    visited = set()
    jobs_seen = set()
    while pending:
        source = pending.pop()
        try:
            safe_path(root, source)
            source = source.resolve()
            if source in visited:
                continue
            visited.add(source)
            if not source.is_file():
                raise ValueError("missing databricks.yml at project root or included file")
            try:
                data = yaml.load(source.read_text(encoding="utf-8-sig"), Loader=UniqueLoader)
            except (yaml.YAMLError, ValueError, RecursionError):
                raise ValueError("invalid YAML or duplicate/non-string mapping keys") from None
            if not isinstance(data, dict):
                raise ValueError("YAML document must be an object")
            reject_dynamic_python(data)
            if source == root / "databricks.yml":
                bundle = data.get("bundle")
                if not isinstance(bundle, dict) or not text(bundle.get("name")):
                    raise ValueError("bundle.name must be a nonempty string")
            includes = data.get("include", [])
            if not isinstance(includes, list):
                raise ValueError("include must be a list")
            for pattern in includes:
                pending.extend(include_files(root, pattern))
            targets = data.get("targets", {})
            if not isinstance(targets, dict):
                raise ValueError("targets must be an object")
            for target in targets.values():
                if not isinstance(target, dict):
                    raise ValueError("target must be an object")
                reject_dynamic_python(target)
                # shortcut: target resource merging unsupported; use CLI validation when extending scope.
                if "resources" in target:
                    raise ValueError("unsupported target resources overrides")
            resources = data.get("resources", {})
            if not isinstance(resources, dict):
                raise ValueError("resources must be an object")
            if set(resources) - {"jobs"}:
                raise ValueError("unsupported resource type (jobs only)")
            jobs = resources.get("jobs", {})
            if not isinstance(jobs, dict):
                raise ValueError("resources.jobs must be an object")
            for name, job in jobs.items():
                if not text(name):
                    raise ValueError("job resource key must be a nonempty string")
                if name in jobs_seen:
                    raise ValueError("unsupported job definitions split across files")
                jobs_seen.add(name)
                check_job(root, source, job)
        except (OSError, UnicodeError):
            errors.append(f"{source.relative_to(root)}: cannot read project file")
        except ValueError as exc:
            errors.append(f"{source.relative_to(root)}: {exc}")
    if not jobs_seen and not errors:
        errors.append("No Databricks jobs found")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("root must be a directory")
    errors = validate(args.root)
    for error in errors:
        print(error)
    if not errors:
        print("Databricks static checks passed (local notebook/python jobs; no schema, runtime or remote validation)")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
