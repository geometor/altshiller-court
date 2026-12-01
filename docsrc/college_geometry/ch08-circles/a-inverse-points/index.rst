:layout: book
:type: section
:order: 1
:title: Section A — Inverse Points
:folio: 0191
:page: 172
:folios: 0191, 0192, 0193
:pages: 172–174
:excerpt: Defines inverse points  P, P' with respect to a reference circle (O, R) (§§ 358–362) via collinearity on a ray from O and OP cdot OP' = R^2.
:card_image: hero.svg
:media_style: vector

.. _ch08-circles-a-inverse-points:

Section A — Inverse Points
==========================

.. rubric:: Chapter VIII: Circles • Articles §§ 358–362 (Folios 0191–0193, pp. 172–174)

.. picture:: hero.svg
   :alt: Reference circle O and orthogonal circle P intersecting perpendicularly at T1, T2 with polar chord T1 T2 through inverse point P'
   :caption: Inverse Points P, P', Polar Line T₁T₂, and Orthogonal Circle (P, PT₁)

Defines :term:`inverse points <inverse-points>` :math:`P, P'` with respect to a reference circle :math:`(O, R)` (**§§ 358–362**) via collinearity on a ray from :math:`O` and :math:`OP \cdot OP' = R^2`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 358–360 — Harmonic Diameter Separation**: Two points :math:`P, P'` on a diameter line are inverse with respect to :math:`(O, R)` if and only if they divide the endpoints of that diameter :term:`harmonically <harmonic-division>` (§ 63).
* **§§ 361–362 — Ruler-and-Compass Construction & Ratio Property**: Constructs :math:`P'` via right-triangle chords or tangent secants, and shows that :math:`(O, R)` is an :term:`Apollonian circle <apollonian-circle>` for every pair of inverse points :math:`MP / MP' = OP / R`.

Constructive & Symbolic Connections
-----------------------------------

Establishes the point-pair foundation for poles/polars (§ 373) and conformal :term:`inversion <inversion>` (Chapter IX).

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: VIII · CIRCLES

.. rubric:: A. INVERSE POINTS

**358. Definition.** Two points collinear with the center of a given circle such that the product of their signed distances from the center equals the square of the radius are called *inverse points* with respect to (or for) the circle (Fig. 97).

Two inverse points lie on the same side of the center of the circle.

Of two distinct inverse points, one lies inside the circle and the other lies outside the circle.

If a point lies on the circle itself, its inverse coincides with that point.

**359. Theorem.** *Two inverse points divide the diameter passing through them harmonically. Conversely.*

Let :math:`P, Q` (Fig. 97) be two inverse points, :math:`A, B` the endpoints of the diameter through :math:`P, Q`, and :math:`O` the center of the circle. By definition, :math:`OP \cdot OQ = OB^2`, whence :math:`(ABPQ) = -1` (§ 346).

Conversely, if :math:`(ABPQ) = -1`, then by § 347 we have :math:`OP \cdot OQ = OB^2`, so :math:`P, Q` are inverse points for the circle.

.. rubric:: Fig. 97

**360. Theorem.** *The ratio of the distances of a variable point on a circle from two fixed inverse points is constant.*

Let the inverse points :math:`P, Q` lie on diameter :math:`AB` (Fig. 97). By § 359 the range :math:`(ABPQ)` is harmonic, and therefore the pencil :math:`M(ABPQ)` is harmonic for any point :math:`M` on the circle. Because :math:`\angle AMB = 90^\circ`, the conjugate rays :math:`MA, MB` bisect :math:`\angle PMQ` (§ 355), yielding:

.. math::

   MP : MQ = PB : BQ.

**361. Definition.** The triangle whose vertices are the feet of the perpendiculars dropped from a given point onto the sidelines of a given triangle is called the *pedal triangle* of that point with respect to (or for) the given triangle.

**362. Theorem.** *(a) The pedal triangles, with respect to a given triangle, of two points that are inverse with respect to the circumcircle of the triangle are similar.*

.. rubric:: Fig. 98

*(b) Conversely. If two points have similar pedal triangles with respect to a given triangle, then those two points are inverse with respect to the circumcircle of the given triangle.*

Let :math:`DEF` and :math:`D'E'F'` be the pedal triangles of :math:`P` and :math:`P'` with respect to triangle :math:`ABC`. In the two circles constructed on diameters :math:`AP` and :math:`AP'`, the chords :math:`EF` and :math:`E'F'` (Fig. 98) subtend the same angle :math:`A` (or its supplement); consequently, the two isosceles triangles formed by chords :math:`EF, E'F'` with the centers of their respective circles are similar. Therefore:

.. math::

   EF : E'F' = AP : AP'.

Similarly:

.. math::

   FD : F'D' = BP : BP', \qquad DE : D'E' = CP : CP'.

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

----

See :ref:`Commentary on Chapter VIII: Circles <ch08-circles-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
