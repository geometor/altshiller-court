:layout: book
:type: section
:order: 1
:title: Section A — Poles and Polars with Respect to a Triangle (Trilinear Polar)
:folio: 0263
:page: 244
:folios: 0263, 0264, 0265, 0266
:pages: 244–247
:excerpt: Introduces projective duality relative to a reference triangle (§§ 547–557): the trilinear polar  of a point and the trilinear pole of a transversal line.
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-a-poles-and-polars-with-respect-to-a-triangle:

Section A — Poles and Polars with Respect to a Triangle (Trilinear Polar)
=========================================================================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 547–557 (Folios 0263–0266, pp. 244–247)

.. picture:: hero.svg
   :alt: Triangle ABC with symmedians meeting at Lemoine point K, parallels through K cutting the sides in six concyclic points on the First Lemoine Circle, and Brocard circle on diameter OK
   :caption: Symmedians, Lemoine Point K = X(6), First Lemoine Six-Point Circle, and Brocard Circle

Introduces projective duality relative to a reference triangle (**§§ 547–557**): the :term:`trilinear polar <trilinear-polar>` of a point and the *trilinear pole* of a transversal line.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 547–552 — Harmonic Ceva–Menelaus Pairing**: Given point :math:`P` with cevian traces :math:`X, Y, Z` on :math:`BC, CA, AB`, the harmonic conjugates :math:`X', Y', Z'` of :math:`X, Y, Z` are collinear on a Menelaus transversal—the :term:`trilinear polar <trilinear-polar>` of :math:`P`!
* **§§ 553–557 — Notable Trilinear Polars**: Identifies the line at infinity as the trilinear polar of the :term:`centroid <centroid>` :math:`G`, the orthic axis as the trilinear polar of the :term:`orthocenter <orthocenter>` :math:`H`, and the Lemoine axis of circumcircle tangents as the trilinear polar of the :term:`Lemoine point <lemoine-point>` :math:`K`.

Constructive & Symbolic Connections
-----------------------------------

In ``geometor/etc``, trilinear polarity sends point :math:`(u : v : w)` directly to the line :math:`x/u + y/v + z/w = 0` in homogeneous trilinear coordinates.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: CHAPTER X — RECENT GEOMETRY OF THE TRIANGLE

.. rubric:: A. POLES AND POLARS WITH RESPECT TO A TRIANGLE

**547. Harmonic Relations.** (a) Let :math:`P` be a point in the plane of triangle :math:`ABC` (Fig. 133), let :math:`L, M, N` be the traces of cevians :math:`AP, BP, CP` on sidelines :math:`BC, CA, AB`, and let :math:`L', M', N'` be the harmonic conjugates of :math:`L, M, N` with respect to the vertex pairs :math:`(B, C)`, :math:`(C, A)`, :math:`(A, B)`, respectively.

.. FIG. 133: Triangle ABC with cevians APL, BPM, CPN meeting at P, harmonic conjugates L', M', N' lying on the trilinear polar line p, cevian-side intersection D on AP and MN, and anticevian triangle L''M''N'' formed by dashed lines AL', BM', CN'.

**Theorem.** *The points* :math:`L', M', N'` *are collinear.*

(b) Let :math:`p` be a line in the plane of triangle :math:`ABC` intersecting sidelines :math:`BC, CA, AB` in points :math:`L', M', N'`, and let :math:`L, M, N` be the harmonic conjugates of :math:`L', M', N'` with respect to the pairs of vertices :math:`(B, C)`, :math:`(C, A)`, :math:`(A, B)`, respectively.

**Theorem.** *The lines* :math:`AL, BM, CN` *are concurrent.*

In both (a) and (b), the harmonic-conjugate construction yields, in both magnitude and sign:

.. math::

   \frac{BL'}{L'C} = -\frac{BL}{LC}, \qquad \frac{CM'}{M'A} = -\frac{CM}{MA}, \qquad \frac{AN'}{N'B} = -\frac{AN}{NB}.

Multiplying these three equations gives:

.. math::

   \text{(F)} \qquad -\frac{BL' \cdot CM' \cdot AN'}{L'C \cdot M'A \cdot N'B} = \frac{BL \cdot CM \cdot AN}{LC \cdot MA \cdot NB}.

In case (a), Ceva's theorem makes the right-hand side of (F) equal to :math:`1`, whence Menelaus' theorem implies that :math:`L', M', N'` are collinear. In case (b), Menelaus' theorem makes the left-hand side of (F) equal to :math:`1`, whence Ceva's theorem implies that :math:`AL, BM, CN` are concurrent.

**548. Definitions.** The line :math:`p = L'M'N'` (§ 547) is called the *trilinear polar*, or *harmonic line*, of the point :math:`P` with respect to triangle :math:`ABC`, and :math:`P` is called the *trilinear pole*, or *harmonic pole*, of the line :math:`p` with respect to :math:`ABC`.

**549. Theorem.** *The trilinear polar of a point with respect to a triangle is the axis of perspectivity of the triangle and the cevian triangle of that point.*

In Fig. 133, we have the two harmonic ranges:

.. math::

   (ABNN') = -1, \qquad (ACMM') = -1,

sharing the common point :math:`A`. Consequently (§ 357) the lines :math:`BC`, :math:`MN`, and :math:`M'N'` are concurrent, meaning :math:`L'` lies on :math:`MN`. Analogously :math:`M'` lies on :math:`LN` and :math:`N'` lies on :math:`LM`, proving the theorem.

**550. Remark.** Given triangle :math:`ABC` and point :math:`P`, Theorem § 549 provides a simple construction of the trilinear polar :math:`p` of :math:`P` using straightedge alone.

**551. Theorem.** *The trilinear polar of a point with respect to a triangle is also its trilinear polar with respect to the cevian triangle of that point.*

From the harmonic pencil :math:`A(BCLL') = -1` (Fig. 133), the point :math:`L'` is the harmonic conjugate with respect to :math:`M, N` of the intersection :math:`D` of line :math:`APL` with line :math:`L'MN` (§ 353). Hence :math:`L'` lies on the trilinear polar of :math:`P` for triangle :math:`LMN`, and similarly for :math:`M'` and :math:`N'`.

**552. Definition.** The vertices :math:`L'' = (BM', CN')`, :math:`M'' = (CN', AL')`, and :math:`N'' = (AL', BM')` of the triangle bounded by the lines :math:`AL', BM', CN'` (§ 547) are called the *harmonic associates* of :math:`P` with respect to triangle :math:`ABC`.

**553. Theorem.** *The harmonic associates of* :math:`P` *(§ 552) lie on the lines* :math:`AP, BP, CP` *and are harmonically separated from* :math:`P` *by the vertex-trace pairs* :math:`(A, L)`, :math:`(B, M)`, *and* :math:`(C, N)`, *respectively.*

Cutting the two harmonic pencils (Fig. 133)

.. math::

   B(ACMM') = -1, \qquad C(ABNN') = -1

by the transversal :math:`APL` shows that both :math:`BM'` and :math:`CN'` pass through the harmonic conjugate of :math:`P` with respect to :math:`A` and :math:`L`. Thus that harmonic conjugate coincides with :math:`L'' = BM' \cap CN'`, and similarly for :math:`M''` and :math:`N''`.

**554. Corollary.** *The triangle* :math:`L''M''N''` *of harmonic associates of* :math:`P` *is perspective to* :math:`ABC` *with center of perspectivity* :math:`P` *and axis of perspectivity equal to the trilinear polar of* :math:`P` *for* :math:`ABC`.

**555. Remark.** Given triangle :math:`ABC` and a line :math:`p = L'M'N'`, the lines :math:`AL', BM', CN'` form triangle :math:`L''M''N''`, and the lines :math:`AL'', BM'', CN''` concur at the harmonic pole :math:`P` of :math:`p` with respect to :math:`ABC`.

**556. Theorem.** *The point* :math:`P` *and its three harmonic associates* :math:`L'', M'', N''` *with respect to triangle* :math:`ABC` *form a four-point group such that any three determine a triangle circumscribed about and perspective to* :math:`ABC`, *with the fourth point as center of perspectivity.*

The corresponding axes of perspectivity are :math:`L'MN`, :math:`LM'N`, and :math:`LMN'` (together with :math:`L'M'N'`), as follows directly from Fig. 133.

**557. Remark.** Although Fig. 133 was built starting from :math:`ABC` and :math:`P`, starting instead from :math:`ABC` and any one harmonic associate, say :math:`L''`, reproduces the exact same configuration, because the harmonic conjugate of :math:`L''` with respect to :math:`A, L` recovers :math:`P`.

.. rubric:: EXERCISES

1. Prove that the orthic axis of a triangle is the trilinear polar of the orthocenter with respect to both the given triangle and its orthic triangle, and that the vertices of the given triangle are the harmonic associates of the orthocenter with respect to the orthic triangle.
2. Prove that the trilinear polar of the incenter of a triangle passes through the feet of the external angle bisectors, and that this line is perpendicular to the line joining the

incenter to the circumcenter; the excenters of the triangle are the harmonic associates of the incenter.

3. Construct the harmonic associates of the centroid. Does the centroid have a trilinear polar?

4. If :math:`L, M, N` are the traces of the lines :math:`AP, BP, CP` on the sides :math:`BC, CA, AB` of the triangle :math:`ABC`, and :math:`L', M', N'` the traces, on the same sides, of the trilinear polar of :math:`P` for :math:`ABC`, show that the midpoints of the segments :math:`LL', MM', NN'` are collinear.

5. If :math:`A'` is the point of intersection of the side :math:`BC` of the triangle :math:`ABC` with the trilinear polar :math:`p` of a point :math:`P` on the circumcircle of :math:`ABC`, show that the circle :math:`APA'` passes through the midpoint of :math:`BC`.

6. Show that with the vertices of a given triangle as centers, three circles can be drawn whose centers of similitude in pairs are the feet of three given concurrent cevians.

7. Given concurrent cevians :math:`AP, BP, CP` of :math:`\triangle ABC` with feet :math:`L, M, N`, and a point :math:`P'` on the trilinear polar of :math:`P` with respect to :math:`\triangle ABC`, let :math:`AP', BP', CP'` intersect :math:`MN, NL, LM` at :math:`X, Y, Z`, respectively. Prove that :math:`\triangle XYZ` circumscribes :math:`\triangle ABC`.

.. rubric:: B. LEMOINE GEOMETRY

.. rubric:: a. SYMMEDIANS

**558. Definition.** The reflection of a median of a triangle across the internal angle bisector from the same vertex is called a *symmedian* of the triangle.

Every triangle possesses three symmedians. Note that a median and its corresponding symmedian are likewise reflections of one another across the external angle bisector at that vertex.

**559. Theorem.** *The points where a median and the corresponding symmedian meet the circumcircle of a triangle define a chord parallel to the side opposite that vertex.*

Indeed, in Fig. 134, on the circumcircle of :math:`\triangle ABC`, the arc :math:`PQ` cut off by the median :math:`AP` and the symmedian :math:`AQ` shares its midpoint :math:`M` with the arc subtended by side :math:`BC`. Consequently :math:`QP \parallel BC`, providing an immediate ruler-and-compass construction for the symmedians of a triangle.

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
