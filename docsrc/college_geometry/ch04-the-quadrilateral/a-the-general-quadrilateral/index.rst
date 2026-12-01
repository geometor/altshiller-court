:layout: book
:type: section
:order: 1
:title: Section A — The General Quadrilateral
:folio: 0143
:page: 124
:folios: 0143, 0144, 0145, 0146
:pages: 124–127
:excerpt: Opens the 1952 Second Edition's new Chapter IV (§§ 240–250) by developing affine and metric properties valid for any planar quadrilateral ABCD—convex, re-entrant, or crossed.
:card_image: hero.svg
:media_style: vector

.. _ch04-the-quadrilateral-a-the-general-quadrilateral:

Section A — The General Quadrilateral
=====================================

.. rubric:: Chapter IV: The Quadrilateral • Articles §§ 240–250 (Folios 0143–0146, pp. 124–127)

.. picture:: hero.svg
   :alt: Cyclic quadrilateral ABCD inscribed in circle O with diagonals AC, BD and Varignon midpoint parallelogram EFGH
   :caption: Cyclic Quadrilateral ABCD, Ptolemy Diagonals AC, BD, and Varignon Parallelogram EFGH

Opens the 1952 Second Edition's new Chapter IV (**§§ 240–250**) by developing affine and metric properties valid for *any* planar quadrilateral :math:`ABCD`—convex, re-entrant, or crossed.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 240–244 — Varignon's Parallelogram & Bimedians**: The midpoints :math:`E, F, G, H` of the four sides form :person:`Varignon's <varignon>` parallelogram whose sides are parallel to and half the diagonals :math:`AC, BD`, and whose area equals half the area of :math:`ABCD`; the two bimedians and the segment joining the diagonal midpoints bisect one another at the vertex centroid.
* **§§ 245–247 — Euler's Quadrilateral Identity**: The sum of the squares of the four sides equals the sum of the squares of the two diagonals plus four times the square of the segment joining the midpoints of the diagonals (:person:`Euler <euler>` 1748).
* **§§ 248–250 — Area & Orthodiagonal Characterization**: Area via :math:`\tfrac{1}{2} AC \cdot BD \sin\theta`, and proof that :math:`AB^2 + CD^2 = BC^2 + DA^2` holds if and only if :math:`AC \perp BD`.

Constructive & Symbolic Connections
-----------------------------------

Modeled with exact integer coordinates in the ``cyclic_quadrilateral`` hero diagram, verifying parallelism of opposite Varignon sides symbolically.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: A. THE GENERAL QUADRILATERAL

.. enunciation::

   **240. Theorem.** *The midpoints of the four sides of a quadrilateral form the vertices of a parallelogram.*

In the given quadrilateral :math:`ABCD` (Fig. 74), the segment :math:`PS` connecting the midpoints :math:`P, S` of sides :math:`AB, AD` and the segment :math:`QR` connecting the midpoints :math:`Q, R` of sides :math:`CB, CD` are each parallel to diagonal :math:`BD` and equal to :math:`\tfrac{1}{2} BD`. Thus :math:`PS` and :math:`QR` are equal and parallel, establishing the theorem.

.. [FIG. 74 — Quadrilateral ABCD with diagonals AC, BD, Varignon parallelogram PQRS, diagonal midpoints U, V, parallelogram PVRU, and concurrent dashed bimedians PR, QS, UV meeting at J]

.. enunciation::

   **241. Corollary.** *(a) The perimeter of the midpoint parallelogram* :math:`PQRS` *equals the sum of the diagonals of the given quadrilateral (Fig. 74).*

   *(b) The area of parallelogram* :math:`PQRS` *equals one-half the area of the given quadrilateral.*

The proof is left to the student.

Under what conditions does this parallelogram become a rectangle, a rhombus, or a square?

.. enunciation::

   **242. Theorem.** *The two bimedians joining the midpoints of opposite sides of a quadrilateral and the segment joining the midpoints of its diagonals concur at a point that bisects all three segments.*

The segments :math:`PR` and :math:`QS` (Fig. 74) bisect each other at a point :math:`J`, being the diagonals of parallelogram :math:`PQRS` (§ 240). Let :math:`U` and :math:`V` be the midpoints of diagonals :math:`AC` and :math:`BD`. Since both :math:`PV` and :math:`RU` are parallel to :math:`AD` and equal to :math:`\tfrac{1}{2} AD`, figure :math:`PURV` is a parallelogram; consequently its diagonal :math:`UV` is bisected by the midpoint :math:`J` of its other diagonal :math:`PR`.

**243. Definition.** The common point :math:`J` (§ 242) is called the *centroid* of the quadrilateral :math:`ABCD`.

.. enunciation::

   **244. Theorem.** *The four lines connecting each vertex of a quadrilateral to the centroid of the triangle formed by the remaining three vertices are concurrent.*

.. [FIG. 75 — Quadrilateral ABCD with diagonals AC, BD, midpoints P, Q, R, S, dashed sub-triangle medians and bimedians PR, QS meeting at J, homothetic centroid quadrilateral A'B'C'D', and midpoint S' on A'D' and QS]

Let :math:`ABCD` be the given quadrilateral (Fig. 75), and let :math:`A', B', C', D'` denote the centroids of triangles :math:`BCD, CDA, DAB, ABC`, respectively. By § 88:

.. math::

   PC' : PD = PD' : PC = 1 : 3;

it follows that :math:`C'D' \parallel CD` and :math:`C'D' : CD = 1 : 3`.

Applying the same reasoning to each side shows that the sides of quadrilateral :math:`A'B'C'D'` are parallel and proportional (in the constant ratio :math:`1 : 3`) to the corresponding sides of :math:`ABCD`. Hence the two quadrilaterals are homothetic, and the four lines :math:`AA', BB', CC', DD'` concur at their homothetic center.

**245. Remark.** (a) The homothetic center of quadrilaterals :math:`ABCD` and :math:`A'B'C'D'` (§ 244) coincides with the centroid :math:`J` of :math:`ABCD`.

In :math:`\triangle QAD` (Fig. 75), the median :math:`QS` bisects the segment :math:`D'A'` (which is parallel to base :math:`DA`) at :math:`S'`. Consequently :math:`S` and :math:`S'` are homologous points in the two homothetic quadrilaterals, so line :math:`SS'Q` passes through their center of homothecy. The same holds for line :math:`PR`, proving that their intersection :math:`J` is the homothetic center.

(b) As seen in the figure, the vectors :math:`A'D'` and :math:`AD` have opposite senses; therefore the two quadrilaterals are inversely homothetic, corresponding points such as :math:`A` and :math:`A'` lie on opposite sides of :math:`J`, and :math:`JA : JA' = -3 : 1`.

.. enunciation::

   **246. Theorem.** *The sum of the squares of the four sides of a quadrilateral equals the sum of the squares of its diagonals plus four times the square of the segment connecting the midpoints of the diagonals.*

Applying the median-length formula (§ 106) to triangles :math:`ABD`, :math:`CBD`, and :math:`VAC` (Fig. 74) gives:

.. math::

   \begin{aligned}
   2 AV^2 &= AB^2 + AD^2 - \tfrac{1}{2} BD^2, \\
   2 CV^2 &= BC^2 + CD^2 - \tfrac{1}{2} BD^2, \\
   2 UV^2 &= AV^2 + CV^2 - \tfrac{1}{2} AC^2.
   \end{aligned}

Multiplying the third equation by :math:`2` and adding the first two equations gives, upon simplification:

.. math::

   4 UV^2 = AB^2 + AD^2 + BC^2 + CD^2 - AC^2 - BD^2.

.. enunciation::

   **247. Corollary.** *The sum of the squares of the sides of a parallelogram equals the sum of the squares of its diagonals.*

.. enunciation::

   **248. Theorem.** *The sum of the squares of the diagonals of a quadrilateral equals twice the sum of the squares of the two segments joining the midpoints of opposite sides.*

The bimedians :math:`PR` and :math:`QS` (Fig. 74) form the diagonals of parallelogram :math:`PQRS` (§ 240), whose sides are half as long as the respective diagonals of :math:`ABCD`. Applying § 247 to :math:`PQRS` immediately yields the theorem.

.. enunciation::

   **249. Problem.** *Construct a quadrilateral given its four sides and the segment joining the midpoints of one pair of opposite sides.*

Given the side lengths of :math:`ABCD` (Fig. 74) and the bimedian :math:`PR`, we can construct parallelogram :math:`PURV` from its diagonal :math:`PR` and its side lengths:

.. math::

   PU = RV = \tfrac{1}{2} BC, \qquad PV = RU = \tfrac{1}{2} AD.

This locates diagonal :math:`UV` of parallelogram :math:`QUSV`, allowing :math:`QUSV` to be constructed similarly. Once the four side midpoints :math:`P, Q, R, S` are determined, triangles :math:`SPA, PQB, \dots` can be completed, yielding quadrilateral :math:`ABCD`.

.. enunciation::

   **250. Problem.** *Construct a quadrilateral given two opposite angles, both diagonals, and the angle between the diagonals.*

Take the given diagonal :math:`AC` of the required quadrilateral :math:`ABCD` as a chord, and construct on it the two circular arcs from which :math:`AC` subtends the given angles :math:`B` and :math:`D`. Since the second diagonal is known in both length and direction (via the angle between the diagonals), the construction reduces to translating a segment of given length and direction so that its endpoints lie on those two circles (§ 8).

.. enunciation::

   **251. Theorem.** *The internal angle bisectors of a quadrilateral bound a cyclic quadrilateral.*

Let the internal bisectors of :math:`\angle A, \angle D` of quadrilateral :math:`ABCD` intersect at :math:`P`, and let those of :math:`\angle B, \angle C` intersect at :math:`Q`. Then:

.. math::

   \angle APD = 180^\circ - \tfrac{1}{2}(A + D), \qquad \angle BQC = 180^\circ - \tfrac{1}{2}(B + C),

and adding yields:

.. math::

   \angle APD + \angle BQC = 360^\circ - \tfrac{1}{2}(A + B + C + D) = 360^\circ - 180^\circ = 180^\circ.

As an exercise, state and prove the analogous theorem for the external angle bisectors.

.. rubric:: EXERCISES

1. Prove that the internal bisectors of two consecutive angles of a quadrilateral intersect at an angle equal to half the sum of the other two angles. Formulate and prove an analogous proposition for the external bisectors.
2. In quadrilateral :math:`ABCD`, let :math:`P, Q, R, S` be the midpoints of the consecutive sides, :math:`U, V` the midpoints of the diagonals, and :math:`O` any point in the plane. If rays :math:`OP, OQ, OR, OS, OU, OV` are divided in the same ratio at :math:`P', Q', R', S', U', V'`, prove that lines :math:`P'R', Q'S', U'V'` are concurrent.
3. For a given quadrilateral :math:`ABCD`, prove that the locus of a point :math:`M` satisfying:

   .. math::

      \text{area } MAB + \text{area } MCD = \text{area } MAC + \text{area } MBD

   is the straight line connecting the midpoints of the diagonals.
4. Construct a quadrilateral given the lengths of all four sides and the length of the segment joining the midpoints of its diagonals.

.. rubric:: B. THE CYCLIC QUADRILATERAL

**252. Definition.** A quadrilateral whose four vertices lie on one circle is called *inscriptible* or *cyclic*.

.. enunciation::

   **253. Theorem.** *In any cyclic quadrilateral: (a) opposite angles are supplementary; (b) the angle formed by a side and a diagonal equals the angle formed by the opposite side and the other diagonal. Conversely.*

----

See :ref:`Commentary on Chapter IV: The Quadrilateral <ch04-the-quadrilateral-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
