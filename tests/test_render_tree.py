from __future__ import annotations

from subprocess import CompletedProcess

from scripts import render_tree


def test_tracked_paths_excludes_deleted_index_entries(monkeypatch) -> None:
    responses = iter(
        [
            CompletedProcess([], 0, "kept.txt\ndeleted.txt\nnew.txt\n", ""),
            CompletedProcess([], 0, "deleted.txt\n", ""),
        ]
    )

    monkeypatch.setattr(render_tree.subprocess, "run", lambda *args, **kwargs: next(responses))

    assert render_tree.tracked_paths() == [("kept.txt",), ("new.txt",)]
