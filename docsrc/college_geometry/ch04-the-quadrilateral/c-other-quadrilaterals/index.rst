:layout: book
:type: section
:order: 3
:title: Section C — Other Quadrilaterals (Circumscriptible & Bicentric)
:folio: 0154
:page: 135
:folios: 0154, 0155, 0156, 0157, 0158
:pages: 135–139
:excerpt: Examines quadrilaterals circumscribed about an incircle (circumscriptible) and quadrilaterals simultaneously inscribed and circumscribed (bicentric, §§ 268–281).
:card_image: hero.svg
:media_style: vector

.. _ch04-the-quadrilateral-c-other-quadrilaterals:

Section C — Other Quadrilaterals (Circumscriptible & Bicentric)
===============================================================

.. rubric:: Chapter IV: The Quadrilateral • Articles §§ 268–281 (Folios 0154–0158, pp. 135–139)

.. picture:: hero.svg
   :alt: Cyclic quadrilateral ABCD inscribed in circle O with diagonals AC, BD and Varignon midpoint parallelogram EFGH
   :caption: Cyclic Quadrilateral ABCD, Ptolemy Diagonals AC, BD, and Varignon Parallelogram EFGH

Examines quadrilaterals circumscribed about an incircle (*circumscriptible*) and quadrilaterals simultaneously inscribed and circumscribed (*bicentric*, **§§ 268–281**).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 268–273 — Pitot's Theorem**: A convex quadrilateral admits an inscribed circle if and only if sums of opposite sides are equal (:math:`AB + CD = BC + DA`).
* **§§ 274–277 — Newton's Line**: In any circumscribed quadrilateral, the incenter lies on the straight line joining the midpoints of the two diagonals (:person:`Newton <newton>`).
* **§§ 278–281 — Bicentric Quadrilaterals**: Combines cyclic and tangential conditions (:math:`S = \sqrt{abcd}`), perpendicularity of opposite-contact chords, and Fuss's relation between :math:`R, r`, and center distance.

Constructive & Symbolic Connections
-----------------------------------

Bridges Euclidean circle tangency (``geometor/elements`` :ref:`Book IV <euclid:book-iv>`) with projective Brianchon degeneracies in ``geometor/pappus``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

7. Let :math:`H_a, H_b, H_c, H_d` be the orthocenters of the four triangles formed by the vertices of cyclic quadrilateral :math:`ABCD`. Prove that the vertices :math:`A, B, C, D` are, reciprocally, the orthocenters of the four triangles formed by :math:`H_a, H_b, H_c, H_d`.
8. Prove that for any point on the circumcircle of a cyclic quadrilateral, the product of its distances to one pair of opposite sides equals the product of its distances to the other pair of opposite sides.
9. Prove that the four segments connecting each vertex of a cyclic quadrilateral to the nine-point center of the triangle formed by the remaining three vertices are concurrent.
10. Show that the four nine-point centers of the four triangles determined by the vertices of a cyclic quadrilateral lie on a circle.
11. If three vertices of a variable cyclic quadrilateral remain fixed, find the locus of: (a) its centroid; (b) its anticenter.
12. Let :math:`a, b, c, d` denote the side lengths and :math:`S` the area of a cyclic quadrilateral, with semiperimeter :math:`p = \tfrac{1}{2}(a + b + c + d)`. Prove Brahmagupta's formula:

    .. math::

       S^2 = (p - a)(p - b)(p - c)(p - d).

.. rubric:: C. OTHER QUADRILATERALS

**268. Definition.** A quadrilateral is called *circumscriptible* when all four of its sides are tangent to a single circle.

.. enunciation::

   **269. Theorem.** *In any circumscriptible quadrilateral, the sums of the two pairs of opposite sides are equal.*

Letting :math:`p, q, r, s` denote the lengths of the tangent segments drawn from the four vertices to the inscribed circle, each sum of opposite sides directly equals :math:`p + q + r + s`.

.. enunciation::

   **270. Converse Theorem.** *If the sum of one pair of opposite sides of a quadrilateral equals the sum of the remaining two sides, then the quadrilateral is circumscriptible.*

Assume quadrilateral :math:`ABCD` (Fig. 80) satisfies:

.. math::

   (1) \qquad AB + CD = AD + BC.

If two adjacent sides of :math:`ABCD` are equal, equation (1) forces the other two adjacent sides to be equal as well, making the proof immediate. Assuming instead that :math:`AB > BC`, relation (1) gives:

.. math::

   (2) \qquad AB - BC = AD - CD.

Choose point :math:`P` between :math:`A` and :math:`B` and point :math:`Q` between :math:`A` and :math:`D` so that:

.. math::

   BP = BC, \qquad DQ = DC;

it then follows from (2) that:

.. math::

   AP = AQ.

This forms three isosceles triangles :math:`APQ`, :math:`BCP`, and :math:`DCQ`. Consequently, the internal angle bisectors of :math:`\angle A`, :math:`\angle B`, and :math:`\angle D` coincide with the perpendicular bisectors (mediators) of the sides of :math:`\triangle PQC`, and therefore concur at the circumcenter :math:`O` of :math:`\triangle PQC`.

.. [FIG. 80 — Circumscriptible quadrilateral ABCD with inscribed circle (O) and dashed auxiliary triangle PQC where BP = BC, DQ = DC, AP = AQ]

Because point :math:`O` lies on the internal bisectors of :math:`\angle A, \angle B, \angle D`, it must lie in the interior of :math:`ABCD` and is equidistant from all four sides of :math:`ABCD`, completing the proof.

**271. Definition.** A quadrilateral whose diagonals are mutually perpendicular is called *orthodiagonal*.

.. enunciation::

   **272. Theorem.** *In an orthodiagonal quadrilateral, the sum of the squares of one pair of opposite sides equals the sum of the squares of the other pair of opposite sides, and conversely.*

Suppose diagonals :math:`AC` and :math:`BD` of quadrilateral :math:`ABCD` intersect perpendicularly at :math:`O`. Then:

.. math::

   \begin{aligned}
   AB^2 + CD^2 &= AO^2 + BO^2 + CO^2 + DO^2, \\
   AD^2 + BC^2 &= AO^2 + DO^2 + BO^2 + CO^2,
   \end{aligned}

whence:

.. math::

   (1) \qquad AB^2 + CD^2 = AD^2 + BC^2.

Conversely, if relation (1) holds, then:

.. math::

   AB^2 - AD^2 = BC^2 - CD^2,

which implies that line :math:`AC` is perpendicular to :math:`BD` (§ 11, locus 12).

.. enunciation::

   **273. Theorem.** *In an orthodiagonal quadrilateral, the two segments connecting the midpoints of the pairs of opposite sides are equal.*

Indeed, the Varignon parallelogram formed by the side midpoints (§ 240) becomes a rectangle when the diagonals are perpendicular, and the two bimedians are its diagonals.

.. enunciation::

   **274. Corollary.** *In any orthodiagonal quadrilateral, the midpoints of the four sides lie on a circle centered at the centroid of the quadrilateral (§§ 242, 243).*

.. enunciation::

   **275. Theorem.** *In a cyclic orthodiagonal quadrilateral, the anticenter coincides with the point of intersection of the diagonals.*

Let :math:`O` and :math:`J` be the circumcenter and centroid of cyclic quadrilateral :math:`ABCD` (Fig. 81), whose diagonals :math:`AC` and :math:`BD` are perpendicular. The orthocenter :math:`H_d` of :math:`\triangle ABC` lies on the perpendicular :math:`BD` to side :math:`AC`. Since line :math:`DH_d` passes through the anticenter :math:`M` (§§ 261, 262), point :math:`M` lies on diagonal :math:`BH_d D`. By symmetry, :math:`M` also lies on diagonal :math:`AC`, so :math:`M` is the intersection of the diagonals.

.. enunciation::

   **276. Theorem of Brahmagupta (c. 628).** *In any cyclic orthodiagonal quadrilateral, the perpendicular from the intersection of the diagonals to a side bisects the opposite side.*

Indeed, the perpendicular :math:`RP'` dropped from the midpoint :math:`R` of side :math:`CD` (Fig. 81) onto the opposite side :math:`AB` passes through anticenter :math:`M` (§§ 258, 275).

.. enunciation::

   **277. Corollary.** *In a cyclic orthodiagonal quadrilateral, the orthogonal projections of the intersection of the diagonals onto the four sides lie on the circle determined by the midpoints of the four sides.*

.. [FIG. 81 — Cyclic orthodiagonal quadrilateral ABCD with circumcenter O, diagonal intersection M, centroid J, eight-point circle (J), maltitude RMP', and dashed parallelogram MPOR]

Indeed, letting :math:`P` (Fig. 81) be the midpoint of side :math:`AB`, the diameter :math:`PR` of the midpoint circle (§ 273) subtends a right angle at :math:`P'`; hence :math:`P'` lies on that circle, and similarly for the other three projections of :math:`M`.

.. enunciation::

   **278. Theorem.** *In a cyclic orthodiagonal quadrilateral, the distance from the circumcenter to any side equals one-half the length of the opposite side.*

Because segment :math:`OM` (Fig. 81) and bimedian :math:`PR` (connecting the midpoints :math:`P, R` of opposite sides :math:`AB, CD`) bisect each other at centroid :math:`J` (§ 242), figure :math:`PMRO` is a parallelogram, so :math:`OP = MR`. Since :math:`OP` is perpendicular to chord :math:`AB`, and :math:`MR` is the median to the hypotenuse :math:`CD` of right triangle :math:`CMD`, we obtain :math:`OP = \tfrac{1}{2} CD`.

.. enunciation::

   **279. Theorem.** *In a cyclic orthodiagonal quadrilateral, the sum of the squares of two opposite sides equals the square of the circumdiameter.*

Indeed, in right triangle :math:`AOP` (Fig. 81), applying § 278 gives:

.. math::

   OA^2 = AP^2 + OP^2 = \tfrac{1}{4} AB^2 + \tfrac{1}{4} CD^2.

.. enunciation::

   **280. Corollary I.** *In parallelogram* :math:`PMRO` *(Fig. 81) we have (§ 245):*

.. math::

   PR^2 + OM^2 = OP^2 + PM^2 + MR^2 + RO^2 = 2(OP^2 + OR^2),

and combining this with § 279 yields:

.. math::

   PR^2 = \tfrac{1}{2}(AB^2 + CD^2) - OM^2 = 2OA^2 - OM^2.

This expression determines the diameter of the circle of § 277 and shows that the circle depends solely upon the circumradius and the intersection point :math:`M` of the diagonals.

.. enunciation::

   **281. Corollary II.** *In any cyclic orthodiagonal quadrilateral, the sum of the squares of its four sides equals eight times the square of its circumradius.*

.. rubric:: EXERCISES

1. Prove that the segment joining the midpoints of the diagonals of a cyclic orthodiagonal quadrilateral equals the distance between the circumcenter and the point of intersection of the diagonals.
2. If the diagonals of cyclic quadrilateral :math:`ABCD` are perpendicular, and :math:`E` is the point diametrically opposite :math:`D` on its circumcircle, prove that :math:`AE = CB`.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Construct a quadrilateral given the lengths of its four sides and the sum of one pair of opposite angles.
2. Construct a quadrilateral given the positions of the orthogonal projections of the intersection of its diagonals onto all four sides.
3. Circumscribe about a given quadrilateral a rhombus similar to a given rhombus.

4. Construct a rectangle similar to a given rectangle whose sides are tangent, respectively, to four given circles.
5. In a variable triangle :math:`ABC` having a fixed base :math:`BC` and a constant opposite angle :math:`A`, mark off on the internal bisector of :math:`\angle A` a segment :math:`AL = \tfrac{1}{2}(AB + AC)`. Prove that the locus of :math:`L` is a circle.
6. Prove that for a bicentric quadrilateral (one that is simultaneously cyclic and circumscriptible), the square of its area equals the product of its four side lengths.

----

See :ref:`Commentary on Chapter IV: The Quadrilateral <ch04-the-quadrilateral-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
