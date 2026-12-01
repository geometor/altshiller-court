:layout: book
:type: commentary
:title: Commentary on Chapter I: Geometric Constructions
:folio: 0020
:page: 1
:folios: 0020
:pages: 1–33

.. _ch01-geometric-constructions-commentary:

Commentary on Chapter I: Geometric Constructions
================================================

Back to :ref:`Chapter I: Geometric Constructions <ch01-geometric-constructions>`.

.. rubric:: Constructive Analysis, Historical Provenance & GEOMETOR Notes (0020–0052, pp. 1–33)

Constructive Architecture & Symbolic Modeling (§§ 1–22)
-------------------------------------------------------

Chapter I lays down the operational grammar of the entire book across 33 verified folios (``0020``–``0052``, pp. ``1``–``33``), 22 interactive ``.euclid-graphic`` diagrams (``Figs. 1–22``), and 167 exercises. Every ruler-and-compass construction is governed by :person:`Pappus' <pappus>` four-stage :term:`analytic method <analytic-method>` (:cite:`Collection, Book VII <pappus:collection:VII>`):

1. :term:`Analysis <analysis-step>` — Assume the required configuration already exists and trace algebraic/synthetic incidences back to known data.
2. :term:`Construction <construction-step>` — Execute elementary straightedge (``line(P, Q)``) and compass (``circle(A, r)``) steps in forward topological order.
3. :term:`Proof <proof-step>` — Verify deductively that the constructed object satisfies every hypothesis.
4. :term:`Discussion <discussion-step>` (*Diorismos*) — Determine exact existence inequalities (``s < 2 OE``, ``a < b + c``, ``a > b - c``), count multiplicity of solutions (``0, 1, 2, 3, 4, 6``, or :math:`\infty`), and identify poristic degeneracies (as in :ref:`§ 9 <ch01-art-009>` when :math:`AC \perp BD` and :math:`AC = BD`).

Mapping Chapter I to ``geometor.model`` & ``geometor.elements``
---------------------------------------------------------------

* **Symbolic DAG Representation**: Altshiller-Court's :ref:`§ 1 <ch01-art-001>` notation—circles :math:`(A, r)` and line intersections :math:`M = (PQ, RS)`—maps one-to-one onto ``geometor.model`` primitives, where every constructed point retains its exact SymPy algebraic coordinates in a quadratic extension tower of :math:`\mathbb{Q}`.
* **The Twelve Fundamental Loci (:ref:`§ 11 <ch01-art-011>`, Folios ``0030``–``0036``)**:
  - *Linear Loci*: Parallel pair (:ref:`Locus 3 <ch01-locus-03>`), :term:`mediator <mediator>` (:ref:`Locus 4 <ch01-locus-04>`, :ref:`Euclid I.10 <euclid:i.10>`–:ref:`I.11 <euclid:i.11>`), angle bisectors (:ref:`Locus 5 <ch01-locus-05>`), and constant difference of squares :math:`AM^2 - BM^2 = d^2` (:ref:`Locus 12 <ch01-locus-12>` — point-circle precursor of the :term:`radical axis <radical-axis>` in Chapter VIII, § 422).
  - *Circular Loci*: Circle :math:`(A, r)` (:ref:`Locus 1 <ch01-locus-01>`), concentric tangent-length & subtended-angle circles (:ref:`Loci 2 <ch01-locus-02>`, :ref:`6 <ch01-locus-06>`, :ref:`9 <ch01-locus-09>`), :term:`capable arc <subtended-angle-locus>` & Thales' circle (:ref:`Locus 7 <ch01-locus-07>`, :ref:`Euclid III.21 <euclid:iii.21>`, :ref:`III.31 <euclid:iii.31>`), chord-midpoint circle on :math:`OP` (:ref:`Locus 8 <ch01-locus-08>`), Apollonius' median circle :math:`OM^2 = \tfrac{1}{2}s^2 - a^2` (:ref:`Locus 10 <ch01-locus-10>`), and the :term:`Apollonian circle <apollonian-circle>` :math:`AM : MB = p : q` (:ref:`Locus 11 <ch01-locus-11>`, :person:`Apollonius <apollonius>`).
* **Indirect Elements & Auxiliary Triangles (:ref:`Section D <ch01-d-indirect-elements>`, §§ 15–22)**: Unfolding perimeter :math:`2p` into :math:`\triangle AEF` (:ref:`§ 15 <ch01-art-015>`), side sums :math:`b + c` into :math:`\triangle BCD` (:ref:`§ 17 <ch01-art-017>`), side differences :math:`b - c` into :math:`\triangle BCD` and :math:`\triangle BCE` (:ref:`§ 18 <ch01-art-018>`, :ref:`§ 19 <ch01-art-019>`), and altitude sums/differences :math:`h_b \pm h_c` into right triangles :math:`\triangle BGH` and :math:`\triangle CGH` (:ref:`§ 20 <ch01-art-020>`, :ref:`§ 22 <ch01-art-022>`), formalizing two-element :term:`data <datum>` (:ref:`§ 21 <ch01-art-021>`).

Section & Item Commentary Index
-------------------------------

* :ref:`Section A — Preliminaries <ch01-a-preliminaries>`
  - :ref:`Commentary on § 1. Notation <ch01-art-001-commentary>`
  - :ref:`Commentary on § 2. Basic Constructions <ch01-art-002-commentary>`
  - :ref:`Commentary on § 2. Exercises (1–24) <ch01-art-002-exercises-commentary>`
  - :ref:`Commentary on § 3. Suggestion <ch01-art-003-commentary>`
* :ref:`Section B — General Method of Solution of Construction Problems <ch01-b-general-method>`
  - :ref:`Commentary on § 4. Analytic Method <ch01-art-004-commentary>`
  - :ref:`Commentary on § 5. Problem <ch01-art-005-commentary>`
  - :ref:`Commentary on § 6. Problem <ch01-art-006-commentary>`
  - :ref:`Commentary on § 7. Problem <ch01-art-007-commentary>`
  - :ref:`Commentary on § 8. Problem <ch01-art-008-commentary>`
  - :ref:`Commentary on § 9. Problem <ch01-art-009-commentary>`
  - :ref:`Commentary on § 10. Suggestions <ch01-art-010-commentary>`
  - :ref:`Commentary on § 10. Exercises (1–14) <ch01-art-010-exercises-commentary>`
* :ref:`Section C — Geometric Loci <ch01-c-geometric-loci>`
  - :ref:`Commentary on § 11. Important Loci <ch01-art-011-commentary>`
  - :ref:`Commentary on § 11. Exercises (1–4) <ch01-art-011-exercises-commentary>`
  - :ref:`Commentary on § 12. Problem <ch01-art-012-commentary>`
  - :ref:`Commentary on § 13. Problem <ch01-art-013-commentary>`
  - :ref:`Commentary on § 14. Problem <ch01-art-014-commentary>`
  - :ref:`Commentary on § 14. Exercises (1–23) <ch01-art-014-exercises-commentary>`
* :ref:`Section D — Indirect Elements <ch01-d-indirect-elements>`
  - :ref:`Commentary on § 15. Problem <ch01-art-015-commentary>`
  - :ref:`Commentary on § 16. Remark <ch01-art-016-commentary>`
  - :ref:`Commentary on § 16. Exercises (1–2) <ch01-art-016-exercises-commentary>`
  - :ref:`Commentary on § 17. Problem <ch01-art-017-commentary>`
  - :ref:`Commentary on § 17. Exercises (1–9) <ch01-art-017-exercises-commentary>`
  - :ref:`Commentary on § 18. Problem <ch01-art-018-commentary>`
  - :ref:`Commentary on § 18. Exercises (1–6) <ch01-art-018-exercises-commentary>`
  - :ref:`Commentary on § 19. Problem <ch01-art-019-commentary>`
  - :ref:`Commentary on § 19. Exercises (1–3) <ch01-art-019-exercises-commentary>`
  - :ref:`Commentary on § 20. Problem <ch01-art-020-commentary>`
  - :ref:`Commentary on § 21. Definition <ch01-art-021-commentary>`
  - :ref:`Commentary on § 21. Exercises (1–6) <ch01-art-021-exercises-commentary>`
  - :ref:`Commentary on § 22. Problem <ch01-art-022-commentary>`
  - :ref:`Commentary on § 22. Exercises (1–4) <ch01-art-022-exercises-commentary>`
  - :ref:`Commentary on Supplementary Exercises (1–16) <ch01-supplementary-exercises-commentary>`
* :ref:`Review Exercises <ch01-review-exercises>`
  - :ref:`Commentary on Constructions (1–27) <ch01-review-constructions-commentary>`
  - :ref:`Commentary on Propositions (28–58) <ch01-review-propositions-commentary>`
  - :ref:`Commentary on Loci (59–67) <ch01-review-loci-commentary>`

Cross-Repository GEOMETOR Links
-------------------------------

* ``geometor/elements (I.1–I.47, III.20–III.36, IV.2–IV.5, VI.9–VI.13)``
* ``geometor/fundamentals``
* ``geometor/pappus (Book VII Analysis/Synthesis)``

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Every paragraph and figure in this section is compiled directly from visually vetted per-folio transcriptions. Scholars can inspect the original 300-DPI scan, diplomatic transcription, and philological decision log for each folio below, or propose refinements directly via a GitHub Pull Request:

.. list-table:: Primary-Source Folio Traceability
   :header-rows: 1
   :widths: 14 14 14 58

   * - Folio
     - Printed Page
     - Signature
     - Source Witness & Decision Log (GitHub)
   * - ``0020``
     - 1
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0020.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0020.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0020.notes.rst>`_
   * - ``0021``
     - 2
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0021.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0021.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0021.notes.rst>`_
   * - ``0022``
     - 3
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0022.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0022.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0022.notes.rst>`_
   * - ``0023``
     - 4
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0023.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0023.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0023.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0023.json>`_
   * - ``0024``
     - 5
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0024.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0024.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0024.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0024.json>`_
   * - ``0025``
     - 6
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0025.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0025.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0025.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0025.json>`_
   * - ``0026``
     - 7
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0026.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0026.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0026.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0026.json>`_
   * - ``0027``
     - 8
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0027.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0027.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0027.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0027.json>`_
   * - ``0028``
     - 9
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0028.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0028.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0028.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0028.json>`_
   * - ``0029``
     - 10
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0029.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0029.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0029.notes.rst>`_
   * - ``0030``
     - 11
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0030.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0030.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0030.notes.rst>`_
   * - ``0031``
     - 12
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0031.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0031.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0031.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0031.json>`_
   * - ``0032``
     - 13
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0032.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0032.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0032.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0032.json>`_
   * - ``0033``
     - 14
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0033.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0033.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0033.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0033.json>`_
   * - ``0034``
     - 15
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0034.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0034.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0034.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0034.json>`_
   * - ``0035``
     - 16
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0035.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0035.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0035.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0035.json>`_
   * - ``0036``
     - 17
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0036.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0036.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0036.notes.rst>`_
   * - ``0037``
     - 18
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0037.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0037.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0037.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0037.json>`_
   * - ``0038``
     - 19
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0038.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0038.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0038.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0038.json>`_
   * - ``0039``
     - 20
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0039.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0039.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0039.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0039.json>`_
   * - ``0040``
     - 21
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0040.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0040.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0040.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0040.json>`_
   * - ``0041``
     - 22
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0041.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0041.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0041.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0041.json>`_
   * - ``0042``
     - 23
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0042.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0042.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0042.notes.rst>`_
   * - ``0043``
     - 24
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0043.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0043.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0043.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0043.json>`_
   * - ``0044``
     - 25
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0044.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0044.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0044.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0044.json>`_
   * - ``0045``
     - 26
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0045.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0045.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0045.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0045.json>`_
   * - ``0046``
     - 27
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0046.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0046.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0046.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0046.json>`_
   * - ``0047``
     - 28
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0047.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0047.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0047.notes.rst>`_
   * - ``0048``
     - 29
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0048.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0048.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0048.notes.rst>`_
   * - ``0049``
     - 30
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0049.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0049.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0049.notes.rst>`_
   * - ``0050``
     - 31
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0050.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0050.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0050.notes.rst>`_
   * - ``0051``
     - 32
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0051.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0051.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0051.notes.rst>`_
   * - ``0052``
     - 33
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/01_geometric_constructions/0052.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0052.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/01_geometric_constructions/0052.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `college_geometry/ch01-geometric-constructions <https://github.com/geometor/altshiller-court/blob/main/docsrc/college_geometry/ch01-geometric-constructions>`_.
