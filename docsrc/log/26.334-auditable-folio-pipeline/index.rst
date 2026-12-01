:type: log
:date: 2026-11-30
:title: Complete 334-Folio Auditable Pipeline, All Chapters Assembled & Summary Tracks (v0.4.0)

Complete 334-Folio Auditable Pipeline & All Chapters Assembled (v0.4.0)
=======================================================================

.. rubric:: Direct Multimodal Scan Inspection of All 326 Content Folios, Deterministic Assembly & Footer-Only Folio Links

Summary of Changes
------------------

1. **Canonical 334-Folio Archival Layer (``resources/college_geometry/``)**:
   Upgraded ``structure_map.json`` to the canonical folio-keyed dictionary schema covering all 334 scans (326 content folios + 8 blank versos and Dover front/back covers), completed 1-folio-per-turn visual inspection and structured mathematical encoding for all 266 remaining content folios across Chapters II–X, Historical and Bibliographical Notes, and Index, and synchronized ``folio_reviews.json`` (326/326 verified).
2. **Deterministic Assembly & Routine PNG Pruning (``geometor.altshiller_court.assemble``)**:
   Wired ``publish assemble`` to assemble all Chapter II–XII transcribed folios into their owning codex sections, prune all 98 superseded routine diagram ``.png`` and ``.inverted.png`` copies from ``docsrc/college_geometry/`` (keeping 100% of calibrated ``.euclid-graphic`` SVGs in ``docsrc/`` and archival crops in ``resources/``), migrate all inline ``.. folio::`` directives to footer-only ``:folios:`` frontmatter, and inject GitHub PR ``Folio Audit Trail & Scholarly Provenance`` tables into every ``commentary.rst``.
3. **Complete 3-Track Summary Coverage (163 Units)**:
   Authored concise, docutils-verified ``summary.rst`` companion tracks across the book root, Frontmatter, Chapters I–X, all sections, articles, ``§ 11`` loci, Historical and Bibliographical Notes, and Index.
