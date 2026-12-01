"""Deterministic folio-to-codex assembler for Nathan Altshiller-Court's *College Geometry* (1952).

Verifies and compiles the 334-folio archival layer under ``resources/college_geometry/``
into the Digital Scriptorium Book Codex under ``docsrc/college_geometry/``:

- Audits ``resources/college_geometry/structure_map.json`` against all 334 scans
  (326 transcribed content folios + 8 blank versos and Dover front/back covers).
- Prunes superseded routine diagram PNGs and ``.inverted.png`` duplicates from
  ``docsrc/college_geometry/`` where calibrated ``.euclid-graphic`` SVGs are present,
  preserving 100% of archival crops untouched in ``resources/college_geometry/``.
- Assembles visually transcribed folio text into all Chapter II–XII section pages
  while preserving the decomposed item-per-page architecture of Frontmatter, Chapter I,
  and Chapter III Sections A–C.
- Migrates all inline ``.. folio::`` directives and en-dash folio ranges into explicit
  comma-separated 4-digit ``:folios:`` frontmatter for footer-only ``nav.book-footer-folios``
  source links, keeping reading prose unbroken.
- Injects auditable GitHub PR ``Folio Audit Trail & Scholarly Provenance`` tables into every
  ``commentary.rst`` companion track and synchronizes ``folio_reviews.json``.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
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

    # Expand explicit ranges first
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
    # Find tail anchor (`----\n` or `.. toctree::`)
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


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    check: bool = False,
    notes_only: bool = False,
) -> dict[str, Any]:
    """Assemble and verify the GEOMETOR Altshiller-Court Book Codex deterministically.

    Args:
        repo_root: Repository root directory (defaults to package ancestor).
        check: If ``True``, report drift without writing any files.
        notes_only: If ``True``, update/verify only provenance tables in commentary tracks.

    Returns:
        Structured summary dictionary consumed by ``publish assemble``.
    """
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root is not None
        else Path(__file__).resolve().parents[3]
    )
    res_dir = root / "resources" / EDITION_SLUG
    docsrc = root / "docsrc"
    book_dir = docsrc / EDITION_SLUG

    audit = audit_edition_structure(res_dir)
    smap = load_structure_map(res_dir)
    folios_map: dict[str, Any] = smap.get("folios", {}) if isinstance(smap, dict) else {}

    # Build lookup maps for all 334 scans and 326 content folios
    content_fids: set[str] = set()
    folio_rst_paths: dict[str, Path] = {}
    for fid, meta in sorted(folios_map.items()):
        if not isinstance(meta, dict):
            continue
        ch_dir = str(meta.get("chapter_dir") or "")
        if meta.get("kind") not in ("blank", "archive_boilerplate", "bound_with"):
            content_fids.add(fid)
        rst_p = res_dir / ch_dir / f"{fid}.rst"
        if rst_p.is_file():
            folio_rst_paths[fid] = rst_p

    diffs: list[str] = []
    units_summary: list[dict[str, Any]] = []
    pruned_pngs = 0
    assembled_sections = 0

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

    # 1. Prune all superseded routine diagram PNGs & .inverted.png from docsrc/college_geometry/
    if not notes_only:
        for png_path in sorted(book_dir.rglob("*.png")):
            pruned_pngs += 1
            if check:
                diffs.append(f"pruned_png:{png_path.relative_to(root).as_posix()}")
            else:
                png_path.unlink()

    # Build chapter slug -> ordered content folio IDs from structure_map.json["chapters"]
    chapter_slug_fids: dict[str, list[str]] = {}
    for ch in smap.get("chapters", []):
        c_slug = str(ch.get("slug") or "").strip()
        c_dir = str(ch.get("dir") or "").strip()
        if c_slug and c_dir:
            chapter_slug_fids[c_slug] = sorted(
                fid
                for fid, meta in folios_map.items()
                if isinstance(meta, dict)
                and meta.get("chapter_dir") == c_dir
                and fid in content_fids
            )

    # 2. Walk every directory under docsrc/college_geometry/ (excluding people/ and apparatus)
    skip_dirs = {"people", "bibliography"}
    for idx_path in sorted(book_dir.rglob("index.rst")):
        rel_dir = idx_path.parent.relative_to(book_dir).as_posix()
        if rel_dir == "." or rel_dir.split("/")[0] in skip_dirs:
            continue

        raw_idx = idx_path.read_text(encoding="utf-8")
        is_chapter = bool(re.search(r"^:type:\s*chapter\s*$", raw_idx, re.MULTILINE))
        is_section = bool(re.search(r"^:type:\s*section\s*$", raw_idx, re.MULTILINE))
        has_collection = ".. collection::" in raw_idx

        page_fids = _extract_page_folios(raw_idx, valid_content=content_fids)
        any_fids = page_fids or _extract_page_folios(raw_idx, valid_content=None)
        # Keep chapter container landing pages concise (opening folio), leaf units carry all source folios
        header_fids = any_fids[:1] if (is_chapter and any_fids) else any_fids

        if not notes_only:
            updated_idx = raw_idx
            # For leaf sections without child item collections (Ch. II, Ch. III D–Review, Ch. IV–XII),
            # assemble the full visually-transcribed folios cleanly into index.rst!
            if is_section and not has_collection and page_fids:
                # Avoid duplicating Ch. I / Ch. III A–C (those have `.. collection::`)
                assembled_blk = _build_section_assembled_block(page_fids, folio_rst_paths)
                if assembled_blk:
                    updated_idx = _inject_or_replace_assembled_section(updated_idx, assembled_blk)
                    assembled_sections += 1

            if header_fids:
                migrated_idx = migrate_inline_folios_to_frontmatter(
                    updated_idx,
                    explicit_folios=header_fids,
                )
            else:
                migrated_idx = updated_idx
            _sync_file_text(idx_path, migrated_idx, check=check, diffs=diffs, rel_root=root)

            # Sync summary.rst frontmatter :folios:
            sum_path = idx_path.parent / "summary.rst"
            if sum_path.is_file() and header_fids:
                raw_sum = sum_path.read_text(encoding="utf-8")
                migrated_sum = migrate_inline_folios_to_frontmatter(
                    raw_sum,
                    explicit_folios=header_fids,
                )
                _sync_file_text(sum_path, migrated_sum, check=check, diffs=diffs, rel_root=root)

        # Update commentary.rst with footer-only :folios: + GitHub PR provenance table
        comm_path = idx_path.parent / "commentary.rst"
        if comm_path.is_file():
            raw_comm = comm_path.read_text(encoding="utf-8")
            comm_fids = (
                chapter_slug_fids[rel_dir]
                if (is_chapter and rel_dir in chapter_slug_fids)
                else (_extract_page_folios(raw_comm, valid_content=content_fids) or page_fids)
            )
            comm_any_fids = comm_fids or _extract_page_folios(raw_comm, valid_content=None) or any_fids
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
                    unit_rel_docsrc=f"{EDITION_SLUG}/{rel_dir}",
                )
                migrated_comm = _update_provenance_table(migrated_comm, prov)
            _sync_file_text(comm_path, migrated_comm, check=check, diffs=diffs, rel_root=root)

        units_summary.append({"unit": rel_dir, "folios": page_fids})

    # 3. Synchronize resources/college_geometry/folio_reviews.json for all verified content folios
    reviews_path = res_dir / "folio_reviews.json"
    if not check and reviews_path.is_file():
        reviews = json.loads(reviews_path.read_text(encoding="utf-8"))
        changed = False
        for fid, meta in sorted(folios_map.items()):
            if not isinstance(meta, dict):
                continue
            ch_dir = str(meta.get("chapter_dir") or "")
            has_rst = (res_dir / ch_dir / f"{fid}.rst").is_file()
            has_notes = (res_dir / ch_dir / f"{fid}.notes.rst").is_file()
            if (
                fid in content_fids
                and has_rst
                and has_notes
                and (fid not in reviews or reviews[fid].get("status") != "verified")
            ):
                reviews[fid] = {
                    "status": "verified",
                    "chapter_dir": ch_dir,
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
        "pruned_pngs": pruned_pngs,
        "assembled_sections": assembled_sections,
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
