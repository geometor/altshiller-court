:layout: book
:type: section
:order: 3
:title: Section C — Poles and Polars
:folio: 0196
:page: 177
:folios: 0196, 0197, 0198, 0199, 0200, 0201, 0202, 0203
:pages: 177–184
:excerpt: Presents the projective-metric duality of poles and polars  with respect to a circle (O, R) (§§ 373–393, Apollonius , Desargues , La Hire , Poncelet ).
:card_image: hero.svg
:media_style: vector

.. _ch08-circles-c-poles-and-polars:

Section C — Poles and Polars
============================

.. rubric:: Chapter VIII: Circles • Articles §§ 373–393 (Folios 0196–0203, pp. 177–184)

.. picture:: hero.svg
   :alt: Reference circle O and orthogonal circle P intersecting perpendicularly at T1, T2 with polar chord T1 T2 through inverse point P'
   :caption: Inverse Points P, P', Polar Line T₁T₂, and Orthogonal Circle (P, PT₁)

Presents the projective-metric duality of :term:`poles and polars <pole-and-polar>` with respect to a circle :math:`(O, R)` (**§§ 373–393**, :person:`Apollonius <apollonius>`, :person:`Desargues <desargues>`, :person:`La Hire <hire>`, :person:`Poncelet <poncelet>`).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 373–378 — Polar Definition & Chord of Contact**: Defines the polar of :math:`P` as the perpendicular to :math:`OP` through its inverse point :math:`P'`; for external :math:`P`, it coincides with the chord of contact :math:`T_1 T_2`, and divides every secant chord through :math:`P` harmonically.
* **§§ 379–385 — La Hire's Reciprocity Theorem**: Point :math:`Q` lies on the polar of :math:`P` if and only if :math:`P` lies on the polar of :math:`Q` (:person:`La Hire <hire>`, :cite:`Sectiones Conicae <lhr>`), translating collinear ranges into concurrent pencils.
* **§§ 386–393 — Conjugate (Self-Polar) Triangles & Salmon's Theorem**: Shows that the orthocenter of an obtuse self-polar triangle is the circle's center :math:`O`, and relates pole distances to polar distances (Salmon's proportional identity).

Constructive & Symbolic Connections
-----------------------------------

Bridges Euclidean circle polarity in ``geometor/model`` with general conic polarity in ``geometor/pappus``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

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

.. rubric:: Fig. 101a

.. rubric:: Fig. 101b

cut by the diameter :math:`AB` of :math:`(O)` are inverse points with respect to :math:`(O)` (§ 368). Thus the point :math:`Q` remains fixed independently of the choice of the secant :math:`PEF` through :math:`P`, proving that the locus of :math:`M` is the straight line through :math:`Q` perpendicular to :math:`AB`.

**374. Definition.** The straight line :math:`MQ` (§ 373) is called the *polar line* (or *polar*) of the point :math:`P` with respect to (or for) the circle, and the point :math:`P` is called the *pole* of the line :math:`MQ`.

**375. Consequences.** *(a) The polar of a given point with respect to a circle is the line perpendicular to the diameter through that point at the inverse of the point with respect to the circle.*

*(b) The pole of a given line with respect to a circle is the inverse of the foot of the perpendicular dropped from the center of the circle onto the given line.*

**376. Remark I.** The polar of any point lying on the circle is the tangent to the circle at that point, and conversely the pole of a tangent is its point of tangency.

Indeed, a point on the circle coincides with its own inverse (§ 358).

**377. Remark II.** Every point in the plane possesses a polar with respect to a given circle, except the center of the circle.

Every line in the plane possesses a pole with respect to a given circle, except the diameters (lines passing through the center of the circle).

**378. Remark III.** When the pole lies inside the circle, its polar does not intersect the circle.

When the pole lies outside the circle, its polar coincides with the chord of contact—the line joining the points of tangency of the two tangents drawn from the pole to the circle.

Indeed, let :math:`P'` (Fig. 102) denote the intersection of the chord of contact :math:`TT'` with the diameter :math:`OP` through the exterior pole :math:`P`. Since triangle :math:`OTP` is right-angled at :math:`T` with altitude :math:`TP'`, we have :math:`OT^2 = OP \cdot OP'`, showing that :math:`P'` is the inverse of :math:`P` with respect to the circle.

**379. Theorem.** *If the polar of the point* :math:`P` *passes through the point* :math:`Q`, *the polar of* :math:`Q` *passes through the point* :math:`P`.

If the line :math:`PQ` meets the circle in two points :math:`C, D`, the proposition is almost obvious. Indeed, if the polar of :math:`P` passes through :math:`Q`, we have :math:`(PQCD) = -1` (§ 373); hence :math:`P` is the harmonic conjugate of :math:`Q` for :math:`C, D`, and the polar of :math:`Q` will pass through :math:`P`.

.. [Fig. 102]

The following proof is valid, whether or not the line :math:`PQ` meets the circle.

The two points :math:`P, Q` and the their inverses :math:`P', Q'` for the given circle :math:`(O, R)` are cyclic, for :math:`OP \cdot OP' = R^2 = OQ \cdot OQ'`; hence the angles :math:`PP'Q, PQ'Q` of the cyclic quadrilateral :math:`PQQ'P'` (Fig. 102) are equal. But :math:`QP'` is the polar of :math:`P`, since it passes through :math:`Q` and through the inverse :math:`P'` of :math:`P`; hence angle :math:`PP'Q = 90^\circ`, and therefore angle :math:`PQ'Q = 90^\circ`. Thus the line :math:`PQ'` passes through the inverse :math:`Q'` of :math:`Q` and is perpendicular to :math:`OQ`, i.e., :math:`PQ'` is the polar of :math:`Q` (§ 375), and since :math:`PQ'` passes through :math:`P`, the proposition is proved.

**380. Definition.** Two points such that the polar of one passes through the other are called *conjugate points* with respect to the circle.

A given point has an infinite number of conjugate points, namely, all the points of its polar.

If two conjugate points are collinear with the center of the circle, they are inverse points for the circle.

**381. Theorem.** *If the pole of the line* :math:`p` *lies on the line* :math:`q`, *the pole of the line* :math:`q` *lies on the line* :math:`p`.

Let :math:`P, Q` be the poles of :math:`p, q`. By hypothesis :math:`P` lies on :math:`q`, i.e., the polar :math:`q` of :math:`Q` passes through :math:`P`; hence (§ 379) the polar :math:`p` of :math:`P` passes through :math:`Q`.

**382. Definition.** Two lines such that the pole of one lies on the other are said to be *conjugate lines* for the circle.

A given line has an infinite number of conjugate lines, namely, all the lines through the pole of the given line.

**383. Theorem.** *(a) The polars of all the points of a given line pass through a fixed point, namely, the pole of the given line.*

*(b) The poles of all the lines passing through a given point lie on a straight line, namely, the polar of the given point.*

**384. Corollary.** *(a) The pole of any line is the point of intersection of the polars of two of its points.*

*(b) The polar of any point joins the poles of two lines passing through the point.*

**385. Theorem.** *If two conjugate lines meet outside the circle, they are harmonic conjugates with respect to the two tangents from their point of intersection to the circle.*

Let the conjugate lines :math:`PQ, PR` meet the chord of contact :math:`TT'` of the tangents from :math:`P` to the circle in the points :math:`Q, R` (Fig. 103). The pole of :math:`PR` lies on :math:`PQ` (§ 382) and on the polar :math:`TT'` of :math:`P` (§ 379), since :math:`PR` passes through :math:`P`; hence :math:`Q` is the pole of :math:`PR`. Thus (§ 373) :math:`(TT'QR) = -1`, and therefore the pencil :math:`P(TT'QR)` is harmonic.

.. [Fig. 103]

**386. Theorem.** *If two circles are orthogonal, any two diametrically opposite points of one circle are conjugate with respect to the other circle.*

The line :math:`PC` (Fig. 104) joining :math:`P` to the center :math:`C` of :math:`(C)` meets :math:`(C')` again in the inverse :math:`S` of :math:`P` with respect to :math:`(C)` (§ 368); hence the polar of :math:`P` with respect to :math:`(C)` is perpendicular to :math:`PC` at :math:`S`, and therefore meets :math:`(C')` again in the diametric opposite :math:`R` of :math:`P` on :math:`(C')`.

**387. Converse Theorem.** *If two diametrically opposite points of one circle are conjugate with respect to another circle, the two circles are orthogonal.*

By assumption, the polar of :math:`P` for :math:`(C)` passes through :math:`R` (Fig. 104); it is also perpendicular to :math:`PC` (§ 375); hence this polar coincides with :math:`RS`, i.e., the point :math:`S` is the inverse of :math:`P` with respect to :math:`(C)` (§ 375); hence the two circles are orthogonal (§ 369).

.. [Fig. 104]

**388. Definition.** A triangle is said to be *self-conjugate*, or *conjugate*, or *self-polar*, or *polar* with respect to a given circle, when each side of the triangle is the polar of the opposite vertex.

It is readily seen that given the circle :math:`(O)`, an infinite number of such triangles may be constructed. Let :math:`P` be an arbitrary point in the plane, and :math:`Q` an arbitrary point on the polar :math:`p` of :math:`P` for :math:`(O)`. The polar :math:`q` of :math:`Q` will pass through :math:`P` (§ 379) and meet :math:`p` in the third vertex :math:`R` of the required triangle :math:`PQR`. The lines :math:`RQ, RP` are the polars of :math:`P, Q`, by construction, and the pole of :math:`PQ` coincides with :math:`R` (§ 384 a).

**389. Remark.** Of the three vertices of a polar triangle one lies inside the circle, and the other two vertices lie outside the circle.

If the vertex :math:`P` of the triangle :math:`PQR`, polar to the circle :math:`(O)`, lies inside of :math:`(O)`, the other two vertices :math:`Q, R` lie on the polar of :math:`P`, and therefore outside of :math:`(O)` (§ 378).

If :math:`P` is taken outside of :math:`(O)`, the polar :math:`p` of :math:`P` cuts :math:`(O)` in two points, say, :math:`E` and :math:`F` (§ 378). The vertices :math:`Q, R` are conjugate with respect to :math:`(O)`, hence they are harmonically separated by :math:`E, F`, and therefore one of them lies inside and the other outside of :math:`(O)`.

**390. Theorem.** *If a triangle is polar with respect to a circle, the center of the circle coincides with the orthocenter of the triangle.*

If the triangle :math:`PQR` is polar for the circle :math:`(O)`, the perpendiculars from :math:`P, Q, R` upon their polars :math:`QR, RP, PQ` pass through the center of :math:`(O)` (§ 375); hence the proposition.

**391. Problem.** *Given a triangle, find a circle with respect to which the triangle is self-polar.*

The center of the required circle must coincide with the orthocenter :math:`H` of the given triangle :math:`ABC` (§ 390). The points :math:`A, B, C` and the feet :math:`D, E, F` will be pairs of inverse points for the required circle; hence the square of the radius of the required circle must be equal to each of the products:

.. math::

   (1) \qquad HA \cdot HD, \quad HB \cdot HE, \quad HC \cdot HF,

and these three products are equal in any triangle (§ 177). But the pairs of inverse points :math:`A, D; B, E; C, F` must lie on the same side of the center :math:`H` of the required circle (§ 358), which condition is satisfied only if :math:`ABC` is obtuse-angled.

Thus the problem has no solution if :math:`ABC` is acute-angled. If :math:`ABC` is obtuse-angled, the problem has a unique solution, the center of the required circle :math:`(H)` being the orthocenter :math:`H` of :math:`ABC`, the square of the radius of :math:`(H)` being equal to one of the products of (1).

**392. Definition.** The circle :math:`(H)` (§ 391) is called the *polar circle*, or the *conjugate circle*, of the triangle :math:`ABC`.

.. rubric:: EXERCISES

1. Show that the angle between two lines is equal to the angle which the segment determined by their poles with respect to a given circle subtends at the center of the circle.

2. Show that the locus of the point whose polars with respect to two given circles are orthogonal is the circle described on the line of centers of the given circles as diameter.

3. (a) :math:`TP, TQ` are the tangents at the extremities of a chord :math:`PQ` of a circle. The tangent at any point :math:`R` of the circle meets :math:`PQ` in :math:`S`; prove that :math:`TR` is the polar of :math:`S`. (b) Given two fixed points :math:`R, S`, an arbitrary circle :math:`(O)` is drawn tangent to :math:`RS` at :math:`R`, and through :math:`S` an arbitrary secant is drawn meeting :math:`(O)` in :math:`P, Q`. If the tangents to :math:`(O)` at :math:`P, Q` meet :math:`RS` in :math:`U, V`, show that the sum of the reciprocals of :math:`RU` and :math:`RV` is constant, independently of the choice of :math:`(O)` and of the secant :math:`RPQ`.

4. If the vertices of a triangle :math:`(P)` have for their polars, with respect to a circle :math:`(O)`, the sides of the triangle :math:`(Q)`, show that the vertices of the triangle :math:`(Q)` have for their polars the sides of the triangle :math:`(P)`.

5. Through a given point to draw a line passing through the inaccessible center of a given circle.

6. A variable circle passes through a fixed point :math:`C`, and two fixed points :math:`H, K` are conjugate with respect to the circle; prove that the center of the circle lies on a straight line perpendicular to the line joining :math:`C` to the midpoint of :math:`HK`.

7. On a given line to find two points which shall be equidistant from a given point on the line, and conjugate with respect to a given circle.

8. Show that (a) the two poles of the common chord of two orthogonal circles with respect to these circles coincide with the centers of the given circles; (b) if :math:`AB, CD` are two harmonic segments, the harmonic conjugate of the midpoint of :math:`AB` with respect to the pair :math:`C, D` coincides with the harmonic conjugate of the midpoint of :math:`CD` with respect to the pair :math:`A, B`.

9. Show that the polar circle of a triangle cuts the sides of the triangle harmonically.

10. Prove that the pole of the line joining two conjugate points is the orthocenter of the triangle determined by the two given points and the center of the circle.

11. If :math:`X` is any point on the side :math:`BC` of the triangle :math:`ABC`, show that the circle on :math:`AX` as diameter is orthogonal to the polar circle of the triangle.

12. A line meets two given circles in two pairs of points. Find two points on this line such that each shall be the point of intersection of the two polars of the other with respect to the two given circles.

13. Infinitely many triangles can be constructed that are self-polar with respect to a given circle and share a common vertex. Prove that: (a) their centroids are collinear; (b) their orthocenter is a fixed point; (c) their circumcenters lie on a fixed straight line.

14. Let :math:`P, Q` be the midpoints of two chords :math:`AB, CD` of a circle. Prove that if :math:`AB` bisects :math:`\angle CPD`, then :math:`CD` bisects :math:`\angle AQB`.

15. Let :math:`A, B` be the orthogonal projections of a point :math:`M` on a circle :math:`(O)` onto two perpendicular diameters :math:`u, v`. Prove that the line joining the projections onto :math:`u, v` of the pole of :math:`AB` with respect to :math:`(O)` is tangent to :math:`(O)`.

16. Let :math:`P, Q` be any two points, and let :math:`PM, QN` be the perpendiculars dropped from each point onto the polar of the other with respect to a circle with center :math:`O`. Prove that :math:`OP : PM = OQ : QN`.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Prove that: (a) the perpendiculars drawn to the mediator of a side of a triangle at the points where that mediator meets the remaining two sides pass through vertices of the tangential triangle; (b) the line :math:`AI` intersects the sides :math:`XY, XZ` in two points :math:`P, Q` that are inverse with respect to the incircle :math:`(I) = XYZ`, and the perpendiculars to :math:`AI` at :math:`P, Q` pass through the vertices :math:`B, C` of the triangle :math:`ABC`.

2. Prove that the perpendiculars drawn from the orthocenter of a triangle to the lines connecting the vertices with a given point intersect the opposite sides of the triangle in three collinear points.

3. Prove that the perpendiculars dropped from the vertices of a triangle to the lines joining the midpoints of the opposite sides to the orthocenter meet those opposite sides in three points lying on a line perpendicular to the Euler line of the triangle.

4. Prove that the perpendiculars to the internal angle bisectors of a triangle erected at the incenter meet the corresponding sides in three points lying on a line perpendicular to the segment joining the incenter and circumcenter.

5. Let :math:`A', B', C'` be the intersections of a transversal with the sides :math:`BC, CA, AB` of triangle :math:`ABC` having orthocenter :math:`H`. Prove that the perpendiculars from :math:`A, B, C` to :math:`HA', HB', HC'`, respectively, are concurrent at a point lying on the perpendicular from :math:`H` to the transversal :math:`A'B'C'`.

6. Prove that the polars of four points forming a harmonic range constitute a harmonic pencil, and conversely.

7. Through the intersection :math:`D` of the tangents :math:`DB, DC` to the circumcircle :math:`(O)` of triangle :math:`ABC`, draw a line parallel to the tangent to :math:`(O)` at :math:`A`, meeting :math:`AB, AC` at :math:`E, F`. Prove that :math:`D` is the midpoint of :math:`EF`.

8. Prove that: (a) if a circle :math:`(P)` is tangent to the sides :math:`AB, AC` of triangle :math:`ABC` at :math:`E, F`, then the chord :math:`EF`, the perpendicular from the center :math:`P` to :math:`BC`, and the median from :math:`A` of :math:`ABC` are concurrent; (b) if :math:`X, Y, Z` and :math:`X_a, Y_a, Z_a` are the points of contact of the sides :math:`BC, CA, AB` of triangle :math:`ABC` with the incircle :math:`(I)` and the excircle :math:`(I_a)`, then the intersections of :math:`YZ` with :math:`IX` and of :math:`Y_a Z_a` with :math:`I_a X_a` are collinear with :math:`A` and the midpoint :math:`A'` of :math:`BC`.

.. rubric:: D. CENTERS OF SIMILITUDE

**393. Converse Problem.** Given a circle, a homothetic center, and a homothetic ratio, we previously constructed a homothetic circle (§ 47), finding that the ratio of the two radii equals the homothetic ratio and that the homothetic center divides the line of centers in that ratio.

Consider now the converse problem: *Given two circles* :math:`(A), (B)` *(Fig. 105), determine a center* :math:`M` *and a ratio* :math:`k` *such that* :math:`(B)` *corresponds to* :math:`(A)` *under the homothecy* :math:`(M, k)`.

From the recalled properties, :math:`k` must equal the ratio :math:`a : b` of the radii :math:`a, b` of :math:`(A), (B)`, and :math:`M` must be one of the two points :math:`S, S'` dividing the line of centers :math:`AB` externally and internally in the ratio :math:`a : b`.

Conversely, under either homothecy :math:`(S, a : b)` or :math:`(S', -a : b)`, the image of :math:`(A)` coincides with :math:`(B)`. Hence: *Two circles are homothetic in two and only two ways.*

----

See :ref:`Commentary on Chapter VIII: Circles <ch08-circles-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
