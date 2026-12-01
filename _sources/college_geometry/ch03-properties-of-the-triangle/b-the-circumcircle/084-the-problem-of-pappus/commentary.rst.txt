:layout: book
:type: commentary
:canonical_id: Ch.III.84.commentary
:title: Commentary on § 84. The Problem of Pappus
:folio: 0082
:page: 63
:folios: 0082, 0083
:pages: 63, 64

.. _ch03-art-084-commentary:

Commentary on § 84. The Problem of Pappus
=========================================

Back to :ref:`§ 84. The Problem of Pappus <ch03-art-084>`.

Folio 0082 (Page 63) — Diplomatic & Mathematical Notes
------------------------------------------------------

Summary & Folio Continuity
~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Preceding Folio**: Folio 0081 (Page 62, §§ 79–81, Fig. 45)
- **Current Folio** (``0082.rst``): Page ``63``, Chapter III [``03_properties_of_the_triangle``] — Status: ``ok``
- **Following Folio**: Folio 0083 (Page 64, §§ 84–86, Exercises 1–10)

Structural & Diplomatic Observations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Overview**: Page ``63`` (running header ``Ch. III, §§ 82, 83, 84] / THE CIRCUMCIRCLE / 63``), completing the right-triangle bisector datum in Corollary II (§ 82), solving the circular secant insertion problem (§ 83) with ``FIG. 46`` (``0082.g1.png``), and stating the enunciation of :person:`Pappus <pappus>`'s celebrated insertion problem (**§ 84. The Problem of Pappus**).
- **Document Headings on Folio**: ``82. COROLLARY II.``, ``83. Problem.``, ``84. The Problem of Pappus.``

Calibrated Diagrams on Folio
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- ``0082.g1.png`` (bbox ``[448, 646, 526, 546]``, white-point ``238``): Fig. 46. Secant EUA through arc midpoint E with intercepted segment AU = t, and the Problem of Pappus (§§ 83–84).

Mathematical & Constructive Commentary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Articles §§ 83–84 demonstrate how Greek *neusis* (verging/insertion) problems reduce to Euclidean ruler-and-compass constructions when symmetry is present:

- In **§ 83**, because :math:`E` bisects arc :math:`BEC`, the diameter :math:`EMF` bisects chord :math:`BC` perpendicularly at :math:`M`, making :math:`\triangle EUM \sim \triangle EFA` (:ref:`Euclid III.31 <euclid:iii.31>`). The product :math:`EU \cdot EA = EM \cdot EF` reduces :math:`x(x + t) = 2Rm` directly to the tangent-secant quadratic construction of **§ 67** (Fig. 40b).
- **§ 84 (The Problem of Pappus)** (:cite:`pappus:collection:VII`; :cite:`rouche`) is the symmetric case of inserting a segment of given length :math:`a` between the sides of a given angle :math:`\angle BAC` through a point :math:`U` on its internal bisector (the general asymmetric point requires a conic/cubic *neusis*, whereas placement on the angle bisector makes the construction purely quadratic via § 83!).

Scan Quality & Verification
~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Archival Scan**: ``03_properties_of_the_triangle/0082.png`` (300 DPI, ``1421 × 2225`` px)
- **Verification Status**: ``ok`` (visually verified against raster scan; SVG overlap ``100.0%``)

Folio 0083 (Page 64) — Diplomatic & Mathematical Notes
------------------------------------------------------

Summary & Folio Continuity
~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Preceding Folio**: Folio 0082 (Page 63, §§ 82–84, Fig. 46)
- **Current Folio** (``0083.rst``): Page ``64``, Chapter III [``03_properties_of_the_triangle``] — Status: ``ok``
- **Following Folio**: Folio 0084 (Page 65, §§ 86–88, Fig. 47)

Structural & Diplomatic Observations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Overview**: Page ``64`` (running header ``64 / PROPERTIES OF THE TRIANGLE / [Ch. III, §§ 84, 85, 86``), presenting the complete solution of **§ 84 (The Problem of Pappus)** via Fig. 46, a ten-problem ``EXERCISES`` set (1–7 in two columns, 8–10 full width), **§ 85 (Theorem)** proving :math:`bc = 2R \cdot h_a` via Fig. 44, and the enunciation of **§ 86 (Corollary)**.
- **Document Headings on Folio**: ``EXERCISES``, ``85. Theorem.``, ``86. COROLLARY.``
- **Line-Break Hyphenations Resolved**: ``mid-point`` -> ``midpoint`` (§ 84).

Mathematical & Constructive Commentary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Construction of the Problem of Pappus (§ 84)**: Since the position of the required triangle is not yet fixed on the sides of :math:`\angle BAC`, :person:`Altshiller-Court <altshiller-court>` constructs a congruent auxiliary configuration on an arbitrary segment :math:`B'C' = a` via the capable-arc locus (**§ 11, Locus 7**) and circular secant insertion (**§ 83**), then transfers the angle :math:`\angle B'U'A'` back to the given bisector at :math:`U`. Reflection across the bisector yields the two symmetric solutions.
- **Equal Internal and External Bisectors (Exercises 8–10)**: In :math:`\triangle ABC`, :math:`t_a = t_a'` holds if and only if right triangle :math:`UAU'` is isosceles, i.e. :math:`|B - C| = 90^\circ`, which is equivalent to :math:`AO \parallel BC` (since :math:`\angle BAO = 90^\circ - C`).
- **Circumdiameter Product Formula (§ 85)**: Similar right triangles :math:`\triangle ABD \sim \triangle AKC` (:ref:`Euclid VI.C (Simson) <euclid:vi.16.commentary.prop_c>`) immediately yield :math:`bc = 2Rh_a`, one of the cornerstones of classical and modern triangle metric geometry.

Scan Quality & Verification
~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Archival Scan**: ``03_properties_of_the_triangle/0083.png`` (300 DPI, ``1421 × 2225`` px)
- **Verification Status**: ``ok`` (visually verified against raster scan)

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
   * - ``0082``
     - 63
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/03_properties_of_the_triangle/0082.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/03_properties_of_the_triangle/0082.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/03_properties_of_the_triangle/0082.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/03_properties_of_the_triangle/0082.json>`_
   * - ``0083``
     - 64
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/altshiller-court/main/resources/college_geometry/03_properties_of_the_triangle/0083.png>`_ · `Transcription (.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/03_properties_of_the_triangle/0083.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/altshiller-court/blob/main/resources/college_geometry/03_properties_of_the_triangle/0083.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `college_geometry/ch03-properties-of-the-triangle/b-the-circumcircle/084-the-problem-of-pappus <https://github.com/geometor/altshiller-court/blob/main/docsrc/college_geometry/ch03-properties-of-the-triangle/b-the-circumcircle/084-the-problem-of-pappus>`_.
