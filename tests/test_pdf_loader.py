"""PDF loader input validation."""

import pytest

from src.ingestion.pdf_loader import load_pdf


def test_load_nonexistent_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_pdf(tmp_path / "missing.pdf")
