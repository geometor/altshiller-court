:layout: book
:type: section
:order: 6
:title: Section F — Radical Axis of Two Circles
:folio: 0213
:page: 194
:folios: 0213, 0214, 0215, 0216, 0217, 0218, 0219, 0220
:pages: 194–201
:excerpt: Constructs and characterizes the radical axis  of two non-concentric circles (§§ 421–439, Gaultier 1813, Steiner ): the straight-line locus of points having equal powers  with respect to both circles.
:card_image: hero.svg
:media_style: vector

.. _ch08-circles-f-radical-axis-of-two-circles:

Section F — Radical Axis of Two Circles
=======================================

.. rubric:: Chapter VIII: Circles • Articles §§ 421–439 (Folios 0213–0220, pp. 194–201)

.. picture:: hero.svg
   :alt: Calibrated Fig. 12 diagram of the perpendicular locus generalizing to the radical axis of two circles
   :caption: Fig. 12 — Perpendicular locus of constant difference of squares AM² − BM² = d² (§ 11, Locus 12)

Constructs and characterizes the :term:`radical axis <radical-axis>` of two non-concentric circles (**§§ 421–439**, Gaultier 1813, :person:`Steiner <steiner>`): the straight-line locus of points having equal :term:`powers <power-of-a-point>` with respect to both circles.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 421–428 — Linear Locus & Common Secant/Tangent**: Generalizes Chapter I :ref:`Locus 12 <ch01-locus-12>` (:math:`PO^2 - PO'^2 = R^2 - R'^2`): perpendicular to the line of centers :math:`OO'`, coinciding with the common chord when circles intersect, common internal tangent when tangent, and bisecting all four common tangents.
* **§§ 429–439 — Construction for Non-Intersecting Circles**: Introduces an auxiliary circle cutting both given circles, intersecting their two common chords at a point on the required radical axis, and proves that orthogonal circles have centers on the radical axis.

Constructive & Symbolic Connections
-----------------------------------

Subtracting two circle equations :math:`(x - x_i)^2 + (y - y_i)^2 - R_i^2 = 0` in ``geometor/model`` cancels :math:`x^2 + y^2`, producing the exact linear radical axis over :math:`\mathbb{Q}`.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: SUPPLEMENTARY EXERCISES

1. A variable circle of constant radius remains orthogonal to a fixed circle. Prove that the endpoints of a diameter of fixed direction of the variable circle trace two fixed circles.

2. Two points :math:`M, M'` vary along a fixed line such that the product of their distances from a fixed point on that line remains constant. Prove that the center of the variable circle passing through :math:`M, M'` and a fixed point in the plane describes a straight line.

3. Let the excircle :math:`(I_a)` of triangle :math:`ABC` intersect the circumcircle :math:`(O)` at :math:`D`, and let the line :math:`I_a D` meet :math:`(O)` again at :math:`E`. Prove that :math:`I_a E` equals the diameter of the circumcircle of :math:`ABC`.

4. Construct a triangle given in position its circumcircle, the intersection of one internal angle bisector with the opposite side, and the product of the other two sides.

5. Prove that the square of the radius of the polar circle of a triangle equals half the power of the orthocenter with respect to the circumcircle. (*Hint.* Use §§ 176, 389.)

6. Prove that the sum of the powers, with respect to the circumcircle of a triangle, of the reflections of the orthocenter across the three vertices equals the sum of the squares of the sides of the triangle.

7. Two unequal circles touch internally at :math:`A`. The tangent to the smaller circle at a point :math:`B` intersects the larger circle at :math:`C` and :math:`D`. Prove that :math:`AB` bisects :math:`\angle CAD`.

8. Let the cevians joining the vertices :math:`A, B, C` of triangle :math:`ABC` to a point :math:`S` meet the opposite sides at :math:`L, M, N`, and let the circle :math:`(LMN)` meet those sides again at :math:`L', M', N'`. Prove that :math:`AL', BM', CN'` are concurrent.

.. rubric:: F. THE RADICAL AXIS OF TWO CIRCLES

**421. Theorem.** *The locus of a point whose powers with respect to two given circles are equal is a straight line perpendicular to their line of centers.*

For two given circles :math:`(A, a)` and :math:`(B, b)`, any point :math:`X` belonging to the locus satisfies:

.. math::

   XA^2 - a^2 = XB^2 - b^2, \quad \text{or} \quad XA^2 - XB^2 = a^2 - b^2;

whence the locus is a line perpendicular to :math:`AB` (locus 12, § 11).

**422. Definition.** The line obtained in § 421 is called the *radical axis*, or briefly the *axis*, of the two circles.

**423. Corollary.** A point common to two given circles has equal powers with respect to both, since each power equals zero (§ 414 a);

hence: *The radical axis of two intersecting circles is the straight line joining their points of intersection.*

**424. Remark.** (a) Theorem § 421 still holds when :math:`a` or :math:`b` (or both) equals zero (§ 415); accordingly, one may speak of the radical axis of a circle and a point, or of two points, in which latter case the radical axis is the perpendicular bisector (mediator) of the segment connecting them.

(b) The radical axis of two tangent circles is their common tangent at the point of contact.

(c) Two concentric circles possess no (finite) radical axis.

**425. Theorem.** *The pairwise radical axes of three circles whose centers are not collinear are concurrent.*

Let the radical axis of :math:`(A), (B)` intersect the radical axis of :math:`(A), (C)` at :math:`R`, and denote by :math:`R_a, R_b, R_c` the powers of :math:`R` with respect to :math:`(A), (B), (C)`, respectively. Then:

.. math::

   R_a = R_b \quad \text{and} \quad R_a = R_c; \quad \text{hence} \quad R_b = R_c,

meaning :math:`R` also lies on the radical axis of :math:`(B), (C)`, which establishes the theorem.

**426. Problem.** *Construct the radical axis of two given circles.*

(a) When the two circles intersect, the line passing through their points of intersection is their radical axis (§ 423).

(b) When the two given circles :math:`(A)` and :math:`(B)` do not intersect, draw any convenient auxiliary circle :math:`(C)` intersecting both :math:`(A)` and :math:`(B)`. Let :math:`R` be the intersection of the common chord of :math:`(A), (C)` with the common chord of :math:`(B), (C)`. Then the radical axis of :math:`(A)` and :math:`(B)` is the perpendicular from :math:`R` (§ 425) to the line of centers :math:`AB`.

(c) If :math:`(A)` degenerates to a point :math:`A`, draw any auxiliary circle :math:`(C)` passing through :math:`A` and intersecting :math:`(B)`. Let the tangent to :math:`(C)` at :math:`A` intersect the common chord of :math:`(C)` and :math:`(B)` at :math:`R`. The perpendicular from :math:`R` to :math:`AB` is the desired radical axis.

**427. Theorem.** *(a) The locus of a point from which tangents of equal length can be drawn to two circles is the radical axis of those circles (§§ 414 a, 421).*

*(b) When two circles have common tangents, the midpoints of those common tangent segments lie on the radical axis of the two circles.*

**428. Theorem.** *(a) Every circle orthogonal to two given circles has its center on their radical axis.*

*(b) Any circle whose center lies on the radical axis of two given circles and which is orthogonal to one of them is necessarily orthogonal to the other.*

When a circle :math:`(M, m)` is orthogonal to both :math:`(A)` and :math:`(B)`, the power of :math:`M` with respect to each circle equals :math:`m^2` (§ 416 a); consequently, :math:`M` lies on the radical axis of :math:`(A)` and :math:`(B)`.

Similarly, if :math:`(M, m)` is orthogonal to :math:`(A)`, the power of :math:`M` for :math:`(A)` is :math:`m^2`. If :math:`M` also lies on the radical axis of :math:`(A)` and :math:`(B)`, then the power of :math:`M` for :math:`(B)` likewise equals :math:`m^2` (§ 416 a), whence :math:`(M, m)` is orthogonal to :math:`(B)` (§ 416 b).

**429. Theorem.** *The polars of a point on the radical axis of two given circles, taken with respect to those two circles, meet on the radical axis.*

Let :math:`Q` denote the intersection of the polars of a point :math:`P` on the radical axis :math:`u` of two circles :math:`(A), (B)` with respect to :math:`(A)` and :math:`(B)`. Because :math:`P` and :math:`Q` are conjugate points for both :math:`(A)` and :math:`(B)`, the circle on diameter :math:`PQ` is orthogonal to both :math:`(A)` and :math:`(B)` (§ 387). Hence its center—the midpoint :math:`O` of :math:`PQ`—lies on :math:`u` (§ 428). Since two of the three collinear points :math:`P, O, Q` lie on :math:`u`, the third point :math:`Q` also lies on :math:`u`, establishing the theorem.

This argument holds whether or not the two circles intersect. In the intersecting case with common points :math:`E, F`, the result is immediate because both polars of :math:`P` pass through the harmonic conjugate of :math:`P` with respect to :math:`E, F`.

**430. Corollary.** *If the four tangents are drawn to two circles from a point on their radical axis, the two chords of contact intersect on the radical axis.*

.. rubric:: EXERCISES

1. Prove that increasing or decreasing the squares of the radii of two circles by the same quantity leaves their radical axis unchanged.

2. Prove that if secants are drawn to each of two circles from a point on their radical axis, the four points of intersection are concyclic; and state and prove the converse.

3. Prove that the locus of a point whose difference of powers with respect to two given circles is constant is a straight line parallel to their radical axis.

4. A circle of given radius is drawn in the plane of a fixed circle so that their radical axis passes through a fixed point. Prove that the locus of the center of the variable circle is a circle.

5. Prove that the orthic axis of a triangle coincides with the radical axis of its circumcircle and its nine-point circle.

6. As a point moves along a fixed line perpendicular to the line of centers of two given circles, prove that the intersection of its polars with respect to the two circles traces a straight line parallel to the given line.

7. (a) Let the common chord of a fixed circle and a variable circle passing through a fixed point intersect the tangent to the variable circle at that fixed point in :math:`P`. Prove that the locus of :math:`P` is a straight line. (b) Construct a line through a given point passing through the inaccessible center of a given circle.

8. Through a given point, construct the tangents to a given circle whose center is inaccessible.

9. Prove that each altitude of a triangle is the radical axis of the two circles described on the medians from the other two vertices as diameters.

10. Prove that the radical axis of a point and a circle is the perpendicular bisector (mediator) of the segment joining the point and its inverse with respect to the circle.

11. Prove that any circle orthogonal to two mutually tangent circles is tangent to their line of centers at their point of contact.

12. Prove that the pairwise radical axes of the four tritangent circles of a triangle are the angle bisectors of the medial triangle of the given triangle.

13. Prove that the radical axis of the two circles having the diagonals :math:`AC` and :math:`BD` of a trapezoid :math:`ABCD` as diameters passes through the point of intersection :math:`E` of the nonparallel sides :math:`BC` and :math:`AD`.

.. [Fig. 110]

**431. Theorem.** *The locus of the center of a circle that bisects two given circles is a straight line perpendicular to their line of centers.*

When a circle :math:`(M, m)` bisects two given circles :math:`(A, a)` and :math:`(B, b)` (Fig. 110), we obtain (§ 419):

.. math::

   MA^2 + a^2 = m^2 = MB^2 + b^2;

hence:

.. math::

   (1) \qquad MA^2 - MB^2 = b^2 - a^2,

which establishes the locus as a line perpendicular to :math:`AB` (locus 12, § 11).

**432. Definition.** The line :math:`s` defined by equation (1) (§ 431) is sometimes called the *antiradical axis* of the two given circles.

**433. Remark.** For any point :math:`M'` lying on the radical axis :math:`r` of the circles :math:`(A, a)` and :math:`(B, b)`, we have:

.. math::

   (2) \qquad M'A^2 - M'B^2 = a^2 - b^2.

Comparing equations (1) and (2) shows that the antiradical axis :math:`s` and the radical axis :math:`r` are symmetric with respect to the midpoint of the line of centers :math:`AB`.

Moreover, :math:`s` coincides with the radical axis of the two circles :math:`(A, b)` and :math:`(B, a)` (Fig. 110).

**434. Theorem.** *Any two antihomologous chords of two circles intersect on the radical axis of those circles.*

Let :math:`M, Q` be two points on circle :math:`(O)`, and let :math:`N', P'` be their antihomologous points on circle :math:`(O')` relative to the same center of similitude. Then the four points :math:`M, Q, N', P'` are concyclic on some circle :math:`(S)` (§ 401).

Because the chords :math:`MQ` and :math:`N'P'` are the radical axes of the pairs :math:`(S), (O)` and :math:`(S), (O')`, respectively, they must meet on the radical axis of :math:`(O)` and :math:`(O')` (§ 425).

**435. Theorem.** *When two tangents to two circles meet on their radical axis, the two points of tangency are antihomologous points on the given circles.*

Let the tangents :math:`RE, RF` (Fig. 111) to circles :math:`(A), (B)` at :math:`E, F` intersect at a point :math:`R` on the radical axis of :math:`(A), (B)`, and let the lines :math:`EA, BF` meet at :math:`L`.

.. [Fig. 111]

Since the tangents :math:`RE` and :math:`RF` are equal (§ 427 a), the right triangles :math:`REL` and :math:`RFL` are congruent, giving :math:`LE = LF`. Consequently, the circle centered at :math:`L` with radius :math:`LE = LF` is tangent to both :math:`(A)` and :math:`(B)` at :math:`E` and :math:`F`, whence :math:`E, F` are antihomologous points (§ 409).

**436. Converse Theorem.** *When two points on two circles are antihomologous, the tangents to the circles at those two points meet on the radical axis of the circles.*

Let the tangent to circle :math:`(A)` at :math:`E` (Fig. 112) intersect the radical axis of circles :math:`(A)` and :math:`(B)` at :math:`R`. The circle :math:`(R, RE)` is orthogonal to both :math:`(A)` and :math:`(B)` (§§ 364 b, 428 b); consequently, the tangents to :math:`(B)` at the two intersection points :math:`F, G` of :math:`(B)` with :math:`(R, RE)` pass through :math:`R` (§ 366).

.. [Fig. 112]

By the direct theorem, the pairs :math:`E, F` and :math:`E, G` are antihomologous points on :math:`(A), (B)`. Because a given point :math:`E` on :math:`(A)` possesses only two antihomologous points on :math:`(B)`, they must be :math:`F` and :math:`G`, establishing the converse for both pairs :math:`E, F` and :math:`E, G`.

**437. Corollary.** *The four points in which a circle orthogonal to two given circles intersects them determine three pairs of straight lines: one pair meets on the radical axis, while the remaining two pairs meet at the two centers of similitude of the given circles.*

**438. Theorem.** *The inverses of a point on the circle of similitude of two given circles, taken with respect to those two circles, are symmetric with respect to their radical axis.*

Let :math:`P, Q` (Fig. 113) be the inverses of a point :math:`W` with respect to the circles :math:`(A, a)` and :math:`(B, b)`; then:

.. math::

   AP \cdot AW = a^2, \quad BQ \cdot BW = b^2;

and since :math:`W` lies on the circle of similitude of :math:`(A, a)` and :math:`(B, b)`, we also have (§ 403):

.. math::

   WA : WB = a : b.

Dividing the first two relations and substituting the third yields:

.. math::

   AP : BQ = AW : BW,

which shows that the lines :math:`AB` and :math:`PQ` are parallel.

Now the circle :math:`WPQ` is orthogonal to both given circles (§ 369); therefore the perpendicular from its center :math:`O` to :math:`AB` is the radical axis of :math:`(A, a)` and :math:`(B, b)`. Because :math:`PQ \parallel AB`, this perpendicular is also the perpendicular bisector (mediator) of the chord :math:`PQ` of circle :math:`WPQ`, proving that :math:`P` and :math:`Q` are symmetric across the radical axis.

.. [Fig. 113]

**439. Corollary.** *The two polars of either center of similitude of two given circles, taken with respect to those two circles, are symmetric with respect to the radical axis of the two circles.*

.. rubric:: EXERCISES

1. Prove that the locus of the center of a circle passing through a given point and bisecting a given circle is a straight line.

2. Construct a circle passing through two given points and bisecting a given circle.

3. Construct a circle passing through a given point and bisecting two given circles.

4. Prove that the locus of the center of a circle that cuts one given circle orthogonally and bisects a second given circle is a straight line perpendicular to the line of centers of the two given circles.

5. Construct a circle orthogonal to two given circles and bisecting a third given circle.

6. Construct a circle passing through a given point, bisecting one given circle, and orthogonal to a second given circle.

7. Given two circles :math:`(O), (O')`, prove that the lines joining an arbitrary point :math:`M` on :math:`(O)` to the two centers of similitude of :math:`(O), (O')` intersect :math:`(O')` in four points, two of which are diametrically opposite on :math:`(O')` while the remaining two are collinear with a fixed point independent of the choice of :math:`M`.

8. If a circle :math:`(L)` is orthogonal to two given circles :math:`(A)` and :math:`(B)`, prove that the radical axes of the pairs :math:`(L), (A)` and :math:`(L), (B)` intersect at the pole of the line of centers :math:`AB` with respect to :math:`(L)` and meet :math:`AB` at the poles of the radical axis of :math:`(A), (B)` with respect to :math:`(A)` and :math:`(B)`, respectively.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Prove that the radical axis of two circles is equidistant from the two radical axes formed by each of those circles with the circle described on their line of centers as diameter.

2. Prove that if a straight line intersects two orthogonal circles in two harmonically separated pairs of points, it must pass through the center of at least one of the two circles (or both).

3. Two variable circles remain mutually tangent while touching a given straight line at two fixed points. Prove that the midpoint of their second external common tangent traces a circle.

4. Two variable circles whose radii maintain a constant ratio are tangent to a given straight line at two fixed points on the same side of the line. Find the locus of the intersection of their other external common tangent with their radical axis.

5. A line antiparallel to the base :math:`BC` of triangle :math:`ABC` meets :math:`AB, AC` at :math:`P, Q`, while a line parallel to :math:`BC` meets :math:`AB, AC` at :math:`E, F`. Prove that as :math:`EF` varies, the radical axis of the circles :math:`BFQ` and :math:`CEP` remains fixed.

6. Given points :math:`A` on circle :math:`(P)` and :math:`B` on circle :math:`(Q)`, construct a point :math:`C` on their radical axis :math:`r` such that if :math:`CA, CB` meet :math:`(P), (Q)` again at :math:`E, F`, respectively, then :math:`EF` is perpendicular to :math:`r`.

7. Let :math:`R, R'` be the midpoints of the tangents :math:`OP, OP'` drawn from :math:`O` to a given circle. If the chord of contact of the tangents from a point :math:`T` on :math:`RR'` to the circle intersects :math:`RR'` at :math:`U`, prove that :math:`\angle TOU` is a right angle.

.. rubric:: G. COAXAL CIRCLES

**440. Definition.** A family of circles is said to form a *coaxal pencil* when every pair of circles in the family shares the same fixed line as its radical axis.

That common fixed line is called the *radical axis*, or briefly the *axis*, of the coaxal pencil.

**441. Determination of a Coaxal Pencil.** To specify a coaxal pencil, one circle :math:`(A)` and the radical axis :math:`r` may be chosen arbitrarily. Another circle :math:`(B)` belongs to this pencil if and only if the radical axis of :math:`(A)` and :math:`(B)` coincides with :math:`r`; indeed, if a third circle :math:`(C)` likewise shares the radical axis :math:`r` with :math:`(A)`, then :math:`r` is automatically the radical axis of :math:`(B)` and :math:`(C)`.

Equivalently, a coaxal pencil is uniquely determined by choosing two arbitrary circles :math:`(A)` and :math:`(B)`, whose radical axis serves as the radical axis of the entire pencil.

----

See :ref:`Commentary on Chapter VIII: Circles <ch08-circles-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
