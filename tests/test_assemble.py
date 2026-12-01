"""Deterministic folio-assembly, PNG-pruning, and footer-folio tests for ``altshiller_court``."""

from __future__ import annotations

import re
from pathlib import Path

from geometor.altshiller_court.assemble import assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
BOOK_DIR = REPO_ROOT / "docsrc" / "college_geometry"


def test_deterministic_assembly_parity() -> None:
    """Verify all 334 scans, 326 content folios, 32 SVGs, and 0 assembly diffs."""
    res = assemble_edition(REPO_ROOT, check=True)
    assert res["ok"] is True, f"Assembly drift or audit error: {res['diffs'][:10]} | {res['audit']}"
    assert res["diffs"] == []
    assert res["audit"]["total_scans"] == 334
    assert res["audit"]["content_folios"] == 326
    assert res["audit"]["non_content_folios"] == 8
    assert res["audit"]["unmapped_scans"] == []
    assert res["audit"]["missing_rst"] == []
    assert res["audit"]["missing_notes"] == []
    assert res["audit"]["missing_crops"] == []
    assert res["audit"]["missing_svgs"] == []
    assert res["pruned_pngs"] == 0


def test_zero_routine_diagram_pngs_and_zero_inline_folios() -> None:
    """Verify routine diagram PNGs are pruned from docsrc, zero inline .. folio::, and zero sketch SVGs."""
    assert list(BOOK_DIR.rglob("*.png")) == []

    inline_re = re.compile(r"^\.\.\s+folio::", re.MULTILINE)
    for rst in sorted(BOOK_DIR.rglob("*.rst")):
        rel = rst.relative_to(BOOK_DIR).as_posix()
        if rel.startswith("people/"):
            continue
        txt = rst.read_text(encoding="utf-8")
        assert not inline_re.search(txt), f"Inline .. folio:: remains in {rel}"

    # Zero sketch-like SVGs across docsrc/
    for svg in sorted((REPO_ROOT / "docsrc").rglob("*.svg")):
        txt = svg.read_text(encoding="utf-8", errors="ignore")
        n_circ = txt.count("<circle")
        n_poly = txt.count("<polygon")
        n_lines = txt.count("<path") + txt.count("<line")
        assert not (n_circ == 0 and n_poly == 0 and n_lines >= 40), f"Sketch-like SVG: {svg}"
