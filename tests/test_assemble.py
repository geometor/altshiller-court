"""Deterministic flat-folio, source-first assembly, and cold-rebuild tests for ``altshiller_court``."""

from __future__ import annotations

import json
import re
from pathlib import Path

from geometor.altshiller_court.assemble import EDITION_SLUG, assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
RES_DIR = REPO_ROOT / "resources" / EDITION_SLUG
FOLIOS_DIR = RES_DIR / "folios"
BOOK_DIR = REPO_ROOT / "docsrc" / EDITION_SLUG


def test_flat_folios_and_folio_map_integrity() -> None:
    """Verify canonical flat folios/ directory, folio_map.json URLs, and structure_map.json paths."""
    # Zero legacy nested chapter directories remain under resources/college_geometry/
    legacy_dirs = [
        p.name
        for p in RES_DIR.iterdir()
        if p.is_dir() and re.match(r"^\d{2}_", p.name)
    ]
    assert legacy_dirs == [], f"Legacy nested chapter directories remain: {legacy_dirs}"

    # All 334 scans live directly in resources/college_geometry/folios/
    disk_scans = sorted(p.stem for p in FOLIOS_DIR.glob("[0-9][0-9][0-9][0-9].png"))
    assert len(disk_scans) == 334
    assert disk_scans[0] == "0001"
    assert disk_scans[-1] == "0334"
    assert list(RES_DIR.glob("[0-9][0-9][0-9][0-9].png")) == []

    # folio_map.json maps every single scan to canonical raw GitHub flat folios/ URL
    fmap = json.loads((RES_DIR / "folio_map.json").read_text(encoding="utf-8"))
    fmap_folios = fmap["folios"]
    assert len(fmap_folios) == 334
    expected_base = (
        "https://raw.githubusercontent.com/geometor/altshiller-court/main/"
        "resources/college_geometry/folios"
    )
    for fid in disk_scans:
        assert fmap_folios[fid] == f"{expected_base}/{fid}.png"

    # structure_map.json points all folios to flat folios/ while preserving chapters & collections
    smap = json.loads((RES_DIR / "structure_map.json").read_text(encoding="utf-8"))
    assert smap["scan_dir"] == "folios"
    assert len(smap["chapters"]) == 13
    assert len(smap["collections"]) == 23
    assert len(smap["heroes"]) == 68
    assert set(smap["folios"].keys()) == set(disk_scans)
    for fid, entry in smap["folios"].items():
        assert entry["dir"] == "folios"
        assert entry["scan"] == f"folios/{fid}.png"
        assert entry["chapter_slug"]


def test_resources_source_layers_complete() -> None:
    """Verify canonical source-first folders under resources/college_geometry/."""
    en_dir = RES_DIR / "en"
    sum_dir = RES_DIR / "summaries"
    notes_dir = RES_DIR / "notes"
    app_dir = RES_DIR / "apparatus"
    heroes_dir = RES_DIR / "heroes"

    en_files = sorted(en_dir.rglob("*.rst"))
    sum_files = sorted(sum_dir.rglob("*.rst"))
    note_files = sorted(notes_dir.rglob("*.rst"))
    app_files = sorted(app_dir.rglob("*.rst"))
    hero_files = sorted(heroes_dir.glob("*.svg"))

    assert len(en_files) == 140
    assert len(sum_files) == 163
    assert len(note_files) == 107
    assert len(app_files) == 70
    assert len(hero_files) == 14

    # Generated folio-assembly blocks must not leak into en/ sources
    for p in en_files:
        txt = p.read_text(encoding="utf-8")
        assert "Transcribed Source Folios (1952 Second Edition)" not in txt, (
            f"Generated folio block leaked into en/ source {p}"
        )

    # Generated provenance tables must not leak into notes/ sources
    for p in note_files:
        txt = p.read_text(encoding="utf-8")
        assert "Folio Audit Trail & Scholarly Provenance" not in txt, (
            f"Generated provenance table leaked into notes/ source {p}"
        )

    assert (sum_dir / "index.rst").is_file()
    assert (app_dir / "glossary.rst").is_file()
    assert (app_dir / "scan-inventory.rst").is_file()
    assert (app_dir / "people" / "index.rst").is_file()


def test_deterministic_assembly_parity() -> None:
    """Verify all 334 scans, 326 content folios, 32 SVGs, 23 collections, and 0 assembly diffs."""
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
    assert res["collections_count"] == 23
    assert res["assembled_sections"] == 46
    assert res["synced_en"] == 140
    assert res["synced_summaries"] == 163
    assert res["synced_notes"] == 107
    assert res["synced_apparatus"] == 70
    assert res["synced_heroes"] == 68
    assert res["synced_svgs"] == 49
    assert res["expected_files_count"] == 620
    assert res["pruned_pngs"] == 0


def test_cold_source_first_rebuild_from_resources(tmp_path: Path) -> None:
    """Cold rebuild into an empty directory from resources/ reproduces 100% of docsrc/ byte-for-byte."""
    out_dir = tmp_path / EDITION_SLUG
    built = assemble_edition(REPO_ROOT, check=False, output_dir=out_dir)
    assert built["ok"] is True, built["diffs"]
    assert built["diffs"] == []
    assert built["expected_files_count"] == 620

    rebuilt_files = {p.relative_to(out_dir).as_posix() for p in out_dir.rglob("*") if p.is_file()}
    docsrc_files = {p.relative_to(BOOK_DIR).as_posix() for p in BOOK_DIR.rglob("*") if p.is_file()}
    assert rebuilt_files == docsrc_files
    assert len(rebuilt_files) == 620

    for rel in sorted(docsrc_files):
        assert (out_dir / rel).read_bytes() == (BOOK_DIR / rel).read_bytes(), f"Byte drift on {rel}"

    # Verify all generated GitHub provenance links point to canonical flat folios/
    legacy_url_re = re.compile(r"resources/college_geometry/\d{2}_")
    for comm in sorted(out_dir.rglob("commentary.rst")):
        txt = comm.read_text(encoding="utf-8")
        assert not legacy_url_re.search(txt), f"Legacy chapter URL in {comm}"
        if "Folio Audit Trail & Scholarly Provenance" in txt:
            assert "resources/college_geometry/folios/" in txt

    # Verify strict check-mode idempotence on the cold rebuild
    checked = assemble_edition(REPO_ROOT, check=True, output_dir=out_dir)
    assert checked["ok"] is True, checked["diffs"]
    assert checked["diffs"] == []

    # Verify notes_only check mode passes cleanly
    notes_chk = assemble_edition(REPO_ROOT, check=True, notes_only=True, output_dir=out_dir)
    assert notes_chk["ok"] is True, notes_chk["diffs"]
    assert notes_chk["diffs"] == []

    # Verify untracked stray files are caught by --check
    stray = out_dir / "stray_untracked.rst"
    stray.write_text("stray\n", encoding="utf-8")
    drift = assemble_edition(REPO_ROOT, check=True, output_dir=out_dir)
    assert drift["ok"] is False
    assert "untracked_docsrc:stray_untracked.rst" in drift["diffs"]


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
