"""Deterministic 100% source-first folio-to-codex assembler for Nathan Altshiller-Court's *College Geometry* (1952).

Compiles 100% of ``docsrc/college_geometry/`` strictly from canonical primary sources
under ``resources/college_geometry/`` (never reading generated pages back from ``docsrc/``):

- ``structure_map.json``: Audits all 334 archival scans (326 visually transcribed
  content folios + 8 blank versos and Dover front/back covers), compiles all 23
  ``.. collection::`` container ``index.rst`` pages via ``assemble_collection_containers``,
  and maps all 68 chapter/section ``hero.svg`` diagrams.
- ``folios/``: Canonical flat archival folio directory holding all 334 scans
  (``<NNNN>.png``), 331 diplomatic ``<NNNN>.rst`` transcriptions + ``<NNNN>.notes.rst``
  decision logs, 29 ``<NNNN>.json`` manifests, 32 calibrated ``.euclid-graphic`` vector
  SVGs (``<NNNN>.g<k>.svg``), and archival bitmap crops. Compiles live transcribed folio
  blocks into all Chapter II–XII leaf sections, syncs all 49 co-located calibrated SVGs,
  and powers GitHub PR ``Folio Audit Trail & Scholarly Provenance`` tables pointing to
  ``resources/college_geometry/folios/<NNNN>.*``.
- ``en/``: 140 non-collection primary English unit sources (93 decomposed item-per-page
  Frontmatter / Chapter I / Chapter III A–C leaves + 47 Chapter II–XII leaf-section
  editorial frames into which live ``folios/<NNNN>.rst`` transcriptions are injected).
- ``summaries/``: All 163 container and leaf ``summary.rst`` tracks (book root, 22
  sub-containers, and 140 leaf units).
- ``notes/``: All 107 clean prose commentary sources (13 chapter + 94 item commentaries,
  stripped of generated provenance tables) into which auditable GitHub PR provenance
  tables are freshly compiled during assembly.
- ``apparatus/``: All 70 book-embedded scholarly apparatus pages (``glossary.rst``,
  ``scan-inventory.rst``, ``people/index.rst``, and 67 biographical ``people/*.rst``).
- ``heroes/``: 14 exact symbolic ``.euclid-graphic`` hero SVGs (paired with 13 calibrated
  folio SVGs in ``folios/`` to populate all 68 chapter and section ``hero.svg`` assets).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout in monorepo
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
    )

EDITION_SLUG = "college_geometry"
GH_ORG = "geometor"
GH_REPO = "altshiller-court"
GH_BRANCH = "main"

_PROVENANCE_HEADING = "Folio Audit Trail & Scholarly Provenance"
_ASSEMBLED_HEADING = "Transcribed Source Folios (1952 Second Edition)"
_INLINE_FOLIO_RE = re.compile(r"^\.\.\s+folio::\s*(\d{4})\b", re.MULTILINE)
_HEADER_FOLIO_RE = re.compile(r"^:folio:\s*(\d{4})\b", re.MULTILINE)
_HEADER_FOLIOS_RE = re.compile(r"^:folios:\s*(.+)$", re.MULTILINE)
_RANGE_RE = re.compile(r"(\d{4})\s*[–—-]\s*(\d{4})")
_HEADING_UNDERLINE_RE = re.compile(r"^[=\-~^\"+#`':.*]{2,}\s*$")
_SYNTHETIC_TITLE_RE = re.compile(r"^(?:Folio\s+\d{4}\b|\d+\s*·\s*)", re.IGNORECASE)
_PICTURE_FOLIO_SVG_RE = re.compile(r"^\.\.\s+picture::\s+(\d{4}\.g\d+\.svg)\s*$", re.MULTILINE)


def _sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of ``path``."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _sync_file_text(
    path: Path,
    expected: str,
    *,
    check: bool,
    diffs: list[str],
    rel_root: Path,
) -> None:
    """Write ``expected`` to ``path`` or record a diff in ``check`` mode."""
    current = path.read_text(encoding="utf-8") if path.is_file() else None
    if current != expected:
        if check:
            diffs.append(f"text_drift:{path.relative_to(rel_root).as_posix()}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


def _sync_asset(
    src: Path,
    dst: Path,
    *,
    check: bool,
    diffs: list[str],
    rel_root: Path,
) -> None:
    """Copy ``src`` to ``dst`` deterministically or record drift in ``check`` mode."""
    same = dst.is_file() and _sha256_file(src) == _sha256_file(dst)
    if not same:
        if check:
            diffs.append(f"asset_drift:{dst.relative_to(rel_root).as_posix()}")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


def _expand_folio_spec(raw_spec: str, valid_content: set[str] | None = None) -> list[str]:
    """Expand ``0053–0057`` or ``0020, 0021`` into ordered unique 4-digit folio IDs."""
    found: list[str] = []
    seen: set[str] = set()

    def _add(fid: str) -> None:
        if valid_content is not None and fid not in valid_content:
            return
        if fid not in seen:
            seen.add(fid)
            found.append(fid)

    consumed = raw_spec
    for m in _RANGE_RE.finditer(raw_spec):
        start, end = int(m.group(1)), int(m.group(2))
        if 1 <= start <= end <= 9999 and (end - start) <= 400:
            for n in range(start, end + 1):
                _add(f"{n:04d}")
        consumed = consumed.replace(m.group(0), " ")
    for tok in re.findall(r"\d{4}", consumed):
        _add(tok)
    return found


def _extract_page_folios(rst_text: str, valid_content: set[str] | None = None) -> list[str]:
    """Collect ordered 4-digit folio IDs from ``:folios:``, inline directives, or ``:folio:``."""
    found: list[str] = []
    seen: set[str] = set()

    def _extend(items: list[str]) -> None:
        for fid in items:
            if fid not in seen:
                seen.add(fid)
                found.append(fid)

    m_folios = _HEADER_FOLIOS_RE.search(rst_text)
    if m_folios:
        _extend(_expand_folio_spec(m_folios.group(1), valid_content))
    for m in _INLINE_FOLIO_RE.finditer(rst_text):
        fid = m.group(1)
        if valid_content is None or fid in valid_content:
            _extend([fid])
    if not found:
        m_single = _HEADER_FOLIO_RE.search(rst_text)
        if m_single:
            fid = m_single.group(1)
            if valid_content is None or fid in valid_content:
                _extend([fid])
    return sorted(found)


def _clean_folio_body_for_section(raw_rst: str) -> str:
    """Strip frontmatter and demote folio headings to safe rubrics/subsections inside a section."""
    lines = raw_rst.splitlines()
    idx = 0
    while idx < len(lines) and (not lines[idx].strip() or lines[idx].startswith(":")):
        idx += 1

    # Strip synthetic top-level chapter/folio title if present
    if (
        idx + 1 < len(lines)
        and _HEADING_UNDERLINE_RE.match(lines[idx + 1].strip())
        and _SYNTHETIC_TITLE_RE.match(lines[idx].strip())
    ):
        idx += 2
        while idx < len(lines) and not lines[idx].strip():
            idx += 1

    out: list[str] = []
    while idx < len(lines):
        line = lines[idx]
        if re.match(r"^\.\.\s+folio::\b", line.strip()):
            idx += 1
            while idx < len(lines) and (lines[idx].startswith("   ") or not lines[idx].strip()):
                if not lines[idx].strip():
                    idx += 1
                    break
                idx += 1
            continue
        # Convert any heading + underline inside folio RST into a safe `.. rubric::`
        if (
            idx + 1 < len(lines)
            and line.strip()
            and not line.startswith(" ")
            and not line.startswith("..")
            and not line.startswith("*")
            and not line.startswith("-")
            and _HEADING_UNDERLINE_RE.match(lines[idx + 1].strip())
            and len(lines[idx + 1].strip()) >= max(2, len(line.strip()) - 2)
        ):
            out.append(f".. rubric:: {line.strip()}")
            out.append("")
            idx += 2
            continue
        out.append(line)
        idx += 1

    text = "\n".join(out).strip()
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def _build_section_assembled_block(
    fids: list[str],
    folio_paths: dict[str, Path],
) -> str:
    """Assemble contiguous transcribed folios cleanly under ``_ASSEMBLED_HEADING``."""
    chunks: list[str] = []
    for fid in fids:
        rst_path = folio_paths.get(fid)
        if rst_path is None or not rst_path.is_file():
            continue
        body = _clean_folio_body_for_section(rst_path.read_text(encoding="utf-8"))
        if body:
            chunks.append(body)
    if not chunks:
        return ""
    joined = "\n\n".join(chunks).strip()
    return f"{_ASSEMBLED_HEADING}\n{'-' * len(_ASSEMBLED_HEADING)}\n\n{joined}\n"


def _inject_or_replace_assembled_section(rst_text: str, assembled_block: str) -> str:
    """Idempotently inject or replace the assembled folio transcription block before footer/toctree."""
    if not assembled_block:
        return rst_text

    marker = f"\n{_ASSEMBLED_HEADING}\n"
    tail_split_re = re.compile(r"\n(?:----\n|\.\.\s+toctree::\n)")

    if marker in rst_text:
        head, after_marker = rst_text.split(marker, 1)
        m_tail = tail_split_re.search(after_marker)
        tail = after_marker[m_tail.start() :].lstrip("\n") if m_tail else ""
        if tail:
            return f"{head.rstrip()}\n\n{assembled_block.rstrip()}\n\n{tail}\n"
        return f"{head.rstrip()}\n\n{assembled_block.rstrip()}\n"

    m_tail = tail_split_re.search(rst_text)
    if m_tail:
        head = rst_text[: m_tail.start()].rstrip()
        tail = rst_text[m_tail.start() :].lstrip("\n")
        return f"{head}\n\n{assembled_block.rstrip()}\n\n{tail}\n"
    return f"{rst_text.rstrip()}\n\n{assembled_block.rstrip()}\n"


def _update_provenance_table(notes_text: str, provenance_block: str) -> str:
    """Replace or append the auditable GitHub PR provenance table."""
    marker = f"\n{_PROVENANCE_HEADING}\n"
    if marker in notes_text:
        head = notes_text.split(marker, 1)[0].rstrip()
        return f"{head}\n\n{provenance_block.strip()}\n"
    if notes_text.startswith(f"{_PROVENANCE_HEADING}\n"):
        return f"{provenance_block.strip()}\n"
    return f"{notes_text.rstrip()}\n\n{provenance_block.strip()}\n"


def _extract_collection_folios(spec: dict[str, Any], valid_content: set[str] | None = None) -> list[str]:
    """Extract ordered 4-digit folio IDs from a ``structure_map.json['collections']`` entry."""
    meta = spec.get("meta") if isinstance(spec.get("meta"), dict) else {}
    raw_folios = str(meta.get("folios") or spec.get("folios") or "")
    if raw_folios:
        found = _expand_folio_spec(raw_folios, valid_content)
        if found:
            return sorted(found)
    raw_single = str(meta.get("folio") or spec.get("folio") or "")
    if raw_single:
        found = _expand_folio_spec(raw_single, valid_content)
        if found:
            return sorted(found)
    return []


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    check: bool = False,
    notes_only: bool = False,
    output_dir: Path | str | None = None,
) -> dict[str, Any]:
    """Assemble and verify the GEOMETOR Altshiller-Court Book Codex deterministically.

    Compiles 100% of ``docsrc/college_geometry/`` strictly from canonical source layers
    under ``resources/college_geometry/`` (``structure_map.json``, ``folios/``, ``en/``,
    ``summaries/``, ``notes/``, ``apparatus/``, and ``heroes/``), never reading generated
    files back from ``docsrc/`` as inputs.

    Args:
        repo_root: Repository root directory (defaults to package ancestor).
        check: If ``True``, report drift without writing any files.
        notes_only: If ``True``, update/verify only commentary tracks and provenance tables.
        output_dir: Optional override for the compiled book output directory
            (defaults to ``<repo_root>/docsrc/college_geometry``).

    Returns:
        Structured summary dictionary consumed by ``publish assemble``.
    """
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root is not None
        else Path(__file__).resolve().parents[3]
    )
    res_dir = root / "resources" / EDITION_SLUG
    folios_dir = res_dir / "folios"
    en_dir = res_dir / "en"
    summaries_dir = res_dir / "summaries"
    notes_dir = res_dir / "notes"
    apparatus_dir = res_dir / "apparatus"
    book_dir = (
        Path(output_dir).expanduser().resolve()
        if output_dir is not None
        else root / "docsrc" / EDITION_SLUG
    )
    rel_root = root if output_dir is None else book_dir

    audit = audit_edition_structure(res_dir)
    smap = load_structure_map(res_dir)
    folios_map: dict[str, Any] = smap.get("folios", {}) if isinstance(smap, dict) else {}

    # Build lookup maps for all 334 flat scans and 326 content folios
    content_fids: set[str] = set()
    folio_rst_paths: dict[str, Path] = {}
    for fid, meta in sorted(folios_map.items()):
        if not isinstance(meta, dict):
            continue
        if meta.get("kind") not in ("blank", "archive_boilerplate", "bound_with"):
            content_fids.add(fid)
        rst_p = folios_dir / f"{fid}.rst"
        if rst_p.is_file():
            folio_rst_paths[fid] = rst_p

    # Build chapter slug -> ordered content folio IDs from structure_map.json["chapters"]
    chapter_slug_fids: dict[str, list[str]] = {}
    for ch in smap.get("chapters", []):
        c_slug = str(ch.get("slug") or "").strip()
        c_id = str(ch.get("chapter_id") or "").strip()
        if c_slug:
            chapter_slug_fids[c_slug] = sorted(
                fid
                for fid, meta in folios_map.items()
                if isinstance(meta, dict)
                and (meta.get("chapter_slug") == c_slug or (c_id and meta.get("chapter_id") == c_id))
                and fid in content_fids
            )

    diffs: list[str] = []
    units_summary: list[dict[str, Any]] = []
    collections_res: list[dict[str, Any]] = []
    expected_files: set[Path] = set()
    pruned_pngs = 0
    assembled_sections = 0
    synced_en = 0
    synced_summaries = 0
    synced_notes = 0
    synced_apparatus = 0
    synced_heroes = 0
    synced_svgs = 0

    record_cache: dict[str, FolioRecord] = {}

    def _get_record(fid: str) -> FolioRecord | None:
        if fid not in folio_rst_paths:
            return None
        if fid not in record_cache:
            record_cache[fid] = parse_folio_rst(
                folio_rst_paths[fid],
                structure_entry=folios_map.get(fid, {}),
            )
        return record_cache[fid]

    # Map each node rel_dir -> header/content folios strictly from resources/
    node_header_fids: dict[str, list[str]] = {}
    node_content_fids: dict[str, list[str]] = {}

    for col_spec in smap.get("collections", []):
        if not isinstance(col_spec, dict):
            continue
        rel = str(col_spec.get("path") or "").strip().strip("/")
        is_chapter = str((col_spec.get("meta") or {}).get("type") or "") == "chapter"
        c_fids = _extract_collection_folios(col_spec, valid_content=content_fids)
        a_fids = c_fids or _extract_collection_folios(col_spec, valid_content=None)
        h_fids = a_fids[:1] if (is_chapter and a_fids) else a_fids
        if rel:
            node_header_fids[rel] = h_fids
            node_content_fids[rel] = c_fids

    # 1. Prune PNGs, compile declarative collections, heroes, apparatus, en/ units, and summaries
    if not notes_only:
        if book_dir.is_dir():
            for png_path in sorted(book_dir.rglob("*.png")):
                pruned_pngs += 1
                if check:
                    diffs.append(f"pruned_png:{png_path.relative_to(rel_root).as_posix()}")
                else:
                    png_path.unlink()

        # 1a. Declarative .. collection:: container pages from structure_map.json["collections"]
        collections_res = assemble_collection_containers(res_dir, book_dir, write=not check)
        for col_res in collections_res:
            target = Path(col_res["target"]).resolve()
            expected_files.add(target)
            if check and col_res.get("changed"):
                diffs.append(f"collection_drift:{col_res['path']}")

        # 1b. Chapter & section hero.svg assets from structure_map.json["heroes"]
        heroes_map = smap.get("heroes") or {}
        if not isinstance(heroes_map, dict) or not heroes_map:
            diffs.append("missing_source:resources/college_geometry/structure_map.json#heroes")
        else:
            for rel_dir, src_rel in sorted(heroes_map.items()):
                src_svg = res_dir / str(src_rel)
                dst_svg = book_dir / rel_dir / "hero.svg"
                expected_files.add(dst_svg.resolve())
                if not src_svg.is_file():
                    diffs.append(f"missing_source:{src_svg.relative_to(root).as_posix()}")
                else:
                    _sync_asset(src_svg, dst_svg, check=check, diffs=diffs, rel_root=rel_root)
                    synced_heroes += 1

        # 1c. Book-embedded scholarly apparatus (glossary, scan-inventory, people/*)
        app_sources = sorted(apparatus_dir.rglob("*.rst")) if apparatus_dir.is_dir() else []
        if not app_sources:
            diffs.append(f"missing_source:{apparatus_dir.relative_to(root).as_posix()}")
        for src_app in app_sources:
            rel_app = src_app.relative_to(apparatus_dir)
            dst_app = book_dir / rel_app
            expected_files.add(dst_app.resolve())
            _sync_file_text(
                dst_app,
                src_app.read_text(encoding="utf-8"),
                check=check,
                diffs=diffs,
                rel_root=rel_root,
            )
            synced_apparatus += 1

        # 1d. All 140 non-collection primary English units (en/ + live folios/ assembly + SVGs)
        en_sources = sorted(en_dir.rglob("*.rst")) if en_dir.is_dir() else []
        if not en_sources:
            diffs.append(f"missing_source:{en_dir.relative_to(root).as_posix()}")
        for en_src in en_sources:
            rel_unit = en_src.relative_to(en_dir).with_suffix("").as_posix()
            raw_idx = en_src.read_text(encoding="utf-8")
            is_section = bool(re.search(r"^:type:\s*section\s*$", raw_idx, re.MULTILINE))
            has_collection = ".. collection::" in raw_idx

            page_fids = _extract_page_folios(raw_idx, valid_content=content_fids)
            any_fids = page_fids or _extract_page_folios(raw_idx, valid_content=None)
            node_header_fids[rel_unit] = any_fids
            node_content_fids[rel_unit] = page_fids

            updated_idx = raw_idx
            if is_section and not has_collection and page_fids:
                assembled_blk = _build_section_assembled_block(page_fids, folio_rst_paths)
                if assembled_blk:
                    updated_idx = _inject_or_replace_assembled_section(updated_idx, assembled_blk)
                    assembled_sections += 1

            migrated_idx = (
                migrate_inline_folios_to_frontmatter(updated_idx, explicit_folios=any_fids)
                if any_fids
                else updated_idx
            )
            dst_idx = book_dir / rel_unit / "index.rst"
            expected_files.add(dst_idx.resolve())
            _sync_file_text(dst_idx, migrated_idx, check=check, diffs=diffs, rel_root=rel_root)
            synced_en += 1

            # Sync all referenced calibrated <NNNN>.g<k>.svg diagrams from folios/
            seen_svgs: set[str] = set()
            for svg_name in _PICTURE_FOLIO_SVG_RE.findall(migrated_idx):
                if svg_name in seen_svgs:
                    continue
                seen_svgs.add(svg_name)
                src_svg = folios_dir / svg_name
                dst_svg = book_dir / rel_unit / svg_name
                expected_files.add(dst_svg.resolve())
                if not src_svg.is_file():
                    diffs.append(f"missing_source:{src_svg.relative_to(root).as_posix()}")
                else:
                    _sync_asset(src_svg, dst_svg, check=check, diffs=diffs, rel_root=rel_root)
                    synced_svgs += 1

            units_summary.append({"unit": rel_unit, "folios": page_fids})

        # 1e. All 163 container and unit summaries from resources/college_geometry/summaries/
        sum_sources = sorted(summaries_dir.rglob("*.rst")) if summaries_dir.is_dir() else []
        if not sum_sources:
            diffs.append(f"missing_source:{summaries_dir.relative_to(root).as_posix()}")
        for sum_src in sum_sources:
            rel_stem = sum_src.relative_to(summaries_dir).with_suffix("").as_posix()
            raw_sum = sum_src.read_text(encoding="utf-8")
            if rel_stem == "index":
                dst_sum = book_dir / "summary.rst"
                migrated_sum = raw_sum
            else:
                dst_sum = book_dir / rel_stem / "summary.rst"
                h_fids = node_header_fids.get(rel_stem) or _extract_page_folios(
                    raw_sum, valid_content=None
                )
                migrated_sum = (
                    migrate_inline_folios_to_frontmatter(raw_sum, explicit_folios=h_fids)
                    if h_fids
                    else raw_sum
                )
            expected_files.add(dst_sum.resolve())
            _sync_file_text(dst_sum, migrated_sum, check=check, diffs=diffs, rel_root=rel_root)
            synced_summaries += 1
    else:
        # In notes_only mode, populate node folio maps from resources/en/ without writing
        if en_dir.is_dir():
            for en_src in sorted(en_dir.rglob("*.rst")):
                rel_unit = en_src.relative_to(en_dir).with_suffix("").as_posix()
                raw_idx = en_src.read_text(encoding="utf-8")
                page_fids = _extract_page_folios(raw_idx, valid_content=content_fids)
                any_fids = page_fids or _extract_page_folios(raw_idx, valid_content=None)
                node_header_fids[rel_unit] = any_fids
                node_content_fids[rel_unit] = page_fids

    # 2. Compile all 107 commentary.rst tracks from resources/college_geometry/notes/ + provenance tables
    note_sources = sorted(notes_dir.rglob("*.rst")) if notes_dir.is_dir() else []
    if not note_sources:
        diffs.append(f"missing_source:{notes_dir.relative_to(root).as_posix()}")
    for note_src in note_sources:
        rel_unit = note_src.relative_to(notes_dir).with_suffix("").as_posix()
        raw_comm = note_src.read_text(encoding="utf-8")
        is_chapter = rel_unit in chapter_slug_fids
        comm_fids = (
            chapter_slug_fids[rel_unit]
            if is_chapter
            else (
                _extract_page_folios(raw_comm, valid_content=content_fids)
                or node_content_fids.get(rel_unit, [])
            )
        )
        comm_any_fids = (
            comm_fids
            or _extract_page_folios(raw_comm, valid_content=None)
            or node_header_fids.get(rel_unit, [])
        )
        comm_header_fids = (
            comm_any_fids[:1] if (is_chapter and comm_any_fids) else comm_any_fids
        )
        migrated_comm = (
            migrate_inline_folios_to_frontmatter(raw_comm, explicit_folios=comm_header_fids)
            if comm_header_fids
            else raw_comm
        )
        recs = [r for fid in comm_fids if (r := _get_record(fid)) is not None]
        if recs:
            prov = render_provenance_table(
                recs,
                repo_root=root,
                gh_org=GH_ORG,
                gh_repo=GH_REPO,
                gh_branch=GH_BRANCH,
                unit_rel_docsrc=f"{EDITION_SLUG}/{rel_unit}",
            )
            migrated_comm = _update_provenance_table(migrated_comm, prov)

        dst_comm = book_dir / rel_unit / "commentary.rst"
        expected_files.add(dst_comm.resolve())
        _sync_file_text(dst_comm, migrated_comm, check=check, diffs=diffs, rel_root=rel_root)
        synced_notes += 1

    # Add collection containers into units_summary for reporting consistency
    for col_spec in smap.get("collections", []):
        if isinstance(col_spec, dict):
            rel = str(col_spec.get("path") or "").strip().strip("/")
            if rel:
                units_summary.append({"unit": rel, "folios": node_content_fids.get(rel, [])})
    units_summary.sort(key=lambda u: u["unit"])

    # 3. Verify 100% source-first ownership: zero untracked/orphan files in compiled book_dir
    if not notes_only and book_dir.is_dir():
        for existing in sorted(book_dir.rglob("*")):
            if not existing.is_file():
                continue
            if existing.suffix == ".png":
                continue
            if existing.resolve() not in expected_files:
                diffs.append(f"untracked_docsrc:{existing.relative_to(rel_root).as_posix()}")

    # 4. Synchronize resources/college_geometry/folio_reviews.json for verified flat folios
    reviews_path = res_dir / "folio_reviews.json"
    if not check and output_dir is None and reviews_path.is_file():
        reviews = json.loads(reviews_path.read_text(encoding="utf-8"))
        changed = False
        for fid, meta in sorted(folios_map.items()):
            if not isinstance(meta, dict):
                continue
            has_rst = (folios_dir / f"{fid}.rst").is_file()
            has_notes = (folios_dir / f"{fid}.notes.rst").is_file()
            if (
                fid in content_fids
                and has_rst
                and has_notes
                and (
                    fid not in reviews
                    or reviews[fid].get("status") != "verified"
                    or reviews[fid].get("dir") != "folios"
                )
            ):
                reviews[fid] = {
                    "status": "verified",
                    "dir": "folios",
                    "chapter_slug": meta.get("chapter_slug", ""),
                    "printed_page": meta.get("printed_page", ""),
                }
                changed = True
        if changed:
            reviews_path.write_text(
                json.dumps(dict(sorted(reviews.items())), indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )

    return {
        "edition": EDITION_SLUG,
        "ok": bool(audit.get("ok")) and not diffs,
        "mode": "check" if check else "assembled",
        "audit": audit,
        "units": units_summary,
        "collections": collections_res,
        "collections_count": len(collections_res),
        "assembled_sections": assembled_sections,
        "synced_en": synced_en,
        "synced_summaries": synced_summaries,
        "synced_notes": synced_notes,
        "synced_apparatus": synced_apparatus,
        "synced_heroes": synced_heroes,
        "synced_svgs": synced_svgs,
        "pruned_pngs": pruned_pngs,
        "expected_files_count": len(expected_files),
        "diffs": diffs,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for ``python -m geometor.altshiller_court.assemble``."""
    parser = argparse.ArgumentParser(
        description="Assemble and verify GEOMETOR Altshiller-Court codex."
    )
    parser.add_argument("--repo", default=None, help="Repository root path")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify deterministic parity without modifying files",
    )
    parser.add_argument(
        "--notes-only",
        action="store_true",
        help="Update/verify provenance tables in commentary tracks only",
    )
    args = parser.parse_args(argv)
    res = assemble_edition(args.repo, check=args.check, notes_only=args.notes_only)
    print(json.dumps({k: v for k, v in res.items() if k != "units"}, indent=2))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
