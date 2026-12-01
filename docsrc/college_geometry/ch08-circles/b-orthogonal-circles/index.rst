:layout: book
:type: section
:order: 2
:title: Section B — Orthogonal Circles
:folio: 0193
:page: 174
:folios: 0193, 0194, 0195, 0196
:pages: 174–177
:excerpt: Develops the geometry of orthogonal circles  (§§ 363–372)—pairs of circles whose tangents (and radii) at their points of intersection meet at right angles.
:card_image: hero.svg
:media_style: vector

.. _ch08-circles-b-orthogonal-circles:

Section B — Orthogonal Circles
==============================

.. rubric:: Chapter VIII: Circles • Articles §§ 363–372 (Folios 0193–0196, pp. 174–177)

.. picture:: hero.svg
   :alt: Reference circle O and orthogonal circle P intersecting perpendicularly at T1, T2 with polar chord T1 T2 through inverse point P'
   :caption: Inverse Points P, P', Polar Line T₁T₂, and Orthogonal Circle (P, PT₁)

Develops the geometry of :term:`orthogonal circles <orthogonal-circles>` (**§§ 363–372**)—pairs of circles whose tangents (and radii) at their points of intersection meet at right angles.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 363–367 — Metric & Tangent Criteria**: Circles :math:`(O, R)` and :math:`(O', R')` are orthogonal if and only if :math:`OO'^2 = R^2 + R'^2`, or equivalently the radius of one to an intersection point is tangent to the other.
* **§§ 368–372 — Fundamental Inversion-Orthogonality Theorem**: A circle cuts :math:`(O, R)` orthogonally if and only if every diameter of :math:`(O, R)` meeting it is divided harmonically—i.e., if and only if it passes through the inverse :math:`P'` of every point :math:`P` it contains!

Constructive & Symbolic Connections
-----------------------------------

Verified symbolically in the ``pole_polar_coaxal`` hero figure with exact Pythagorean radii :math:`6, 8` on center distance :math:`10`.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

If :math:`P, P'` are inverse points with respect to circumcircle :math:`(ABC)`, then the right-hand ratios of these three proportions are equal (§ 360); hence the left-hand ratios are equal as well, establishing the similarity of :math:`DEF` and :math:`D'E'F'` (the direct theorem).

Conversely, if :math:`DEF` and :math:`D'E'F'` are similar, then the left-hand sides of these proportions are equal, so the right-hand ratios :math:`AP : AP' = BP : BP' = CP : CP'` are equal. By locus 11 (§ 11), the points :math:`P, P'` divide a diameter of circle :math:`(ABC)` harmonically and are therefore inverse points for :math:`(ABC)`, establishing the converse.

.. rubric:: EXERCISES

1. Prove that any two pairs of points inverse with respect to the same circle are either concyclic or collinear.
2. From an exterior point :math:`P` tangents are drawn to a circle centered at :math:`O`. Prove that :math:`P` is the inverse of the intersection of line :math:`OP` with the chord of contact.
3. Let circle :math:`(B)` pass through the center :math:`A` of circle :math:`(A)`. If a diameter of :math:`(A)` intersects the common chord of the two circles at :math:`F` and intersects circle :math:`(B)` again at :math:`G`, prove that :math:`F` and :math:`G` are inverse points with respect to circle :math:`(A)`.
4. Prove that: (a) if :math:`P, Q` are inverse points with respect to a circle with center :math:`O` and :math:`M` is any point on the circle, then triangles :math:`OMP` and :math:`OMQ` are similar; (b) if :math:`R, S` is a second pair of inverse points collinear with :math:`P, Q`, then angles :math:`\angle PMR` and :math:`\angle QMS` are either equal or supplementary.

5. Prove that: (a) the two lines connecting any point of a circle to the endpoints of a given chord intersect the diameter perpendicular to that chord in two inverse points; (b) the two lines connecting any point of a circle to two given inverse points meet the circle again in the endpoints of a chord perpendicular to the diameter containing those inverse points; (c) the four lines joining the endpoints of a chord of a circle to two inverse points on the diameter perpendicular to that chord intersect in pairs on the given circle.
6. Let :math:`P, Q` be two inverse points with respect to a circle and let :math:`CD` be a chord perpendicular to the diameter through :math:`P, Q`. Prove that the angles subtended by segments :math:`CP` and :math:`DQ` at any point :math:`M` of the circle are either equal or supplementary.

.. rubric:: B. ORTHOGONAL CIRCLES

**363. Definition.** Two circles are said to be *orthogonal* if the square of the distance between their centers (their line of centers) equals the sum of the squares of their radii.

**364. Theorem.** *(a) In two orthogonal circles, the two radii drawn to a common point of intersection are perpendicular (rectangular).*

*(b) Conversely. If the two radii drawn to a common point of two circles are perpendicular, then the two circles are orthogonal.*

**365. Theorem.** *(a) If two circles are orthogonal, the circle constructed on their line of centers as diameter passes through their points of intersection.*

*(b) Conversely. If the circle constructed on the line of centers of two circles as diameter passes through their common points, the two circles are orthogonal.*

**366. Theorem.** *When two circles are orthogonal, the radius of either circle drawn to a point of intersection is tangent to the other circle.*

Let :math:`C` be a common point of two orthogonal circles :math:`(A)` and :math:`(B)`. The tangent to :math:`(B)` at :math:`C` is perpendicular to radius :math:`BC`, and therefore coincides with radius :math:`AC` of :math:`(A)` (§ 364 a).

**367. Converse Theorem.** *If two intersecting circles are such that the radius of one circle drawn to a common point is tangent to the second circle, then the two circles are orthogonal.*

Because the two radii drawn to that common point are perpendicular, the two circles are orthogonal (§ 364 b).

**368. Theorem.** *If two circles are orthogonal, any two points on one circle that are collinear with the center of the other circle are inverse points with respect to the second circle.*

Let :math:`(A)` and :math:`(B)` (Fig. 99) be two orthogonal circles, let :math:`E, F` be two points on :math:`(B)` collinear with the center :math:`A` of :math:`(A)`, and let :math:`C, D` be the endpoints of diameter :math:`AEF` of :math:`(A)`.

.. rubric:: Fig. 99

Let :math:`M` be a common point of :math:`(A)` and :math:`(B)`. Because :math:`AM` is tangent to :math:`(B)` (§ 366), we have :math:`AM^2 = AE \cdot AF`. Since :math:`AM = AC = AD`, it follows from § 347 that :math:`(CDEF) = -1`, whence :math:`E, F` are inverse points for :math:`(A)` (§ 359).

**369. Converse Theorem.** *If two points on one circle are inverse points with respect to a second circle, then the two circles are orthogonal.*

By hypothesis, the two points :math:`E, F` on circle :math:`(B)` (§ 368) are collinear with center :math:`A` (Fig. 99) and are inverse with respect to :math:`(A)`; therefore

.. math::

   AC^2 = AE \cdot AF; \qquad \text{hence} \qquad AM^2 = AE \cdot AF.

Consequently, :math:`AM` is tangent to circle :math:`(B)`, proving that circles :math:`(A)` and :math:`(B)` are orthogonal (§ 367).

**370. Corollary.** *If* :math:`(ABCD) = -1`, *the circle constructed on* :math:`AB` *as diameter is orthogonal to every circle passing through* :math:`C` *and* :math:`D`.

**371. Problem.** *Construct a circle passing through two given points and orthogonal to a given circle.*

The two given points :math:`A, B` together with the inverse :math:`A'` of one of them (say :math:`A`) with respect to the given circle :math:`(O)` uniquely determine the required circle :math:`(S)`.

In general the problem admits a unique solution, because the inverse :math:`B'` of :math:`B` automatically lies on :math:`(S)` *(printed: :math:`(O)`)* as well (§ 368).

If :math:`A` and :math:`B` are collinear with the center :math:`O` of :math:`(O)`, the problem has either infinitely many solutions or no solution, according as :math:`A, B` are or are not inverse points for :math:`(O)`.

**372. Theorem.** *The two lines connecting the points of intersection of two orthogonal circles to any point on one circle meet the other circle again in two diametrically opposite points.*

.. rubric:: Fig. 100

Let the lines :math:`EA` and :math:`FA` connecting the common points :math:`E, F` of two orthogonal circles :math:`(P)` and :math:`(Q)` to a point :math:`A` on :math:`(P)` intersect :math:`(Q)` again at :math:`C` and :math:`D`, respectively (Fig. 100). By inscribed-angle and symmetry relations:

.. math::

   \angle EAF = \frac{1}{2}\,\angle EPF = \angle EPQ, \qquad
   \angle ECF = \frac{1}{2}\,\angle EQF = \angle EQP;

adding these gives

.. math::

   \angle EAF + \angle ECF = \angle EPQ + \angle EQP = 90^\circ,

so triangle :math:`CAF` is right-angled at :math:`F`. Hence chord :math:`CD` subtends a right angle at :math:`F` and is therefore a diameter of :math:`(Q)`.

.. rubric:: EXERCISES

1. Construct a circle with a given center that is orthogonal to a given circle.
2. Prove that if the quadrilateral whose vertices are the centers and the two points of intersection of two circles is cyclic, then the two circles are orthogonal.
3. Prove that if the sum of the inscribed angles in the circular segments of two intersecting circles lying on opposite sides of their common chord equals :math:`90^\circ` or :math:`270^\circ`, then the two circles are orthogonal.
4. Construct a circle passing through a given point and orthogonal to two given circles.
5. Prove that the product of the radii of two orthogonal circles equals half the product of their common chord and the distance between their centers.
6. Construct a circle orthogonal to a given circle that encloses one third of the circumference of the given circle.
7. (a) Three circles centered at the vertices :math:`A, B, C` of a given triangle are pairwise orthogonal. Express their radii in terms of the side lengths of triangle :math:`ABC`. (b) Prove that the squares of these three radii equal :math:`AH \cdot AD`, :math:`BH \cdot BE`, and :math:`CH \cdot CF`, respectively.

8. Prove that in triangle :math:`ABC`: (a) the circles constructed on :math:`AH` and :math:`BC` as diameters are orthogonal; (b) the circle :math:`IBC` is orthogonal to the circle constructed on :math:`I_b I_c` as diameter.
9. Prove that the locus of the centers of all circles passing through a fixed point and orthogonal to a given circle is a straight line.
10. Let :math:`AB` be a diameter and :math:`M` any point on a circle with center :math:`O`. Prove that the two circles :math:`AMO` and :math:`BMO` are orthogonal.
11. Through a given point outside a given circle, draw a secant such that the product of the perpendicular distances from its two intersections with the circle to the diameter passing through the given point attains a given value.
12. Prove that: (a) given two perpendicular diameters of two orthogonal circles, the lines joining an endpoint of one diameter to the endpoints of the other pass through the two common points of the circles; (b) the four endpoints of two perpendicular diameters of two orthogonal circles form an orthocentric group; and establish the converse.

.. rubric:: C. POLES AND POLARS

**373. Theorem.** *The locus of the harmonic conjugate of a fixed point with respect to the variable pair of intersections of a secant through that fixed point with a given circle is a straight line.*

Let a variable line through a fixed point :math:`P` intersect a given circle :math:`(O)` at :math:`E` and :math:`F` (Fig. 101 *a* and *b*). Let :math:`M` be the harmonic conjugate of :math:`P` with respect to :math:`E, F`, and let :math:`Q` be the orthogonal projection of :math:`M` onto the diameter :math:`AB` of :math:`(O)` passing through :math:`P`.

Because :math:`\angle PQM = 90^\circ`, the circle :math:`PMQ` has :math:`PM` as diameter; since :math:`E, F` separate :math:`P, M` harmonically, circles :math:`(O)` and :math:`PQM` are orthogonal (§ 369). Consequently, the points :math:`P, Q` in which circle :math:`PMQ` is

----

See :ref:`Commentary on Chapter VIII: Circles <ch08-circles-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
