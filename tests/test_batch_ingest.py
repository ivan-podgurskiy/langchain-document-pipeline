"""Batch discovery and recursive CLI behavior."""

from pathlib import Path

import pytest

from scripts import batch_ingest


@pytest.mark.parametrize("recursive", [False, True])
async def test_batch_only_visits_nested_pdfs_when_requested(tmp_path, monkeypatch, recursive):
    root_pdf = tmp_path / "root.pdf"
    root_pdf.write_bytes(b"root")
    nested = tmp_path / "nested"
    nested.mkdir()
    nested_pdf = nested / "child.pdf"
    nested_pdf.write_bytes(b"child")
    (nested / "notes.txt").write_text("not a PDF")
    visited = []

    async def fake_ingest_file(path, base_url):
        visited.append(path)
        return {"status": "done"}

    monkeypatch.setattr(batch_ingest, "ingest_file", fake_ingest_file)
    kwargs = {"recursive": True} if recursive else {}
    result = await batch_ingest.run_batch(tmp_path, "http://unused", **kwargs)

    expected = {root_pdf, nested_pdf} if recursive else {root_pdf}
    assert set(visited) == expected
    assert result == {"total": len(expected), "done": len(expected), "skipped": 0, "failed": 0}


def test_cli_passes_recursive_flag(tmp_path, monkeypatch):
    received = {}

    async def fake_run_batch(directory, base_url, concurrency, recursive=False):
        received.update(directory=directory, recursive=recursive)
        return {"total": 0, "done": 0, "skipped": 0, "failed": 0}

    monkeypatch.setattr(batch_ingest, "run_batch", fake_run_batch)
    monkeypatch.setattr("sys.argv", ["batch_ingest", str(tmp_path), "--recursive"])
    batch_ingest.main()

    assert received == {"directory": Path(tmp_path), "recursive": True}
