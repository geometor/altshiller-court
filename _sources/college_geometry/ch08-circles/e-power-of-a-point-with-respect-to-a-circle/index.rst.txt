:layout: book
:type: section
:order: 5
:title: Section E — Power of a Point with Respect to a Circle
:folio: 0209
:page: 190
:folios: 0209, 0210, 0211, 0212, 0213
:pages: 190–194
:excerpt: Formalizes Jakob Steiner's  algebraic-geometric invariant (§§ 410–420): the power of a point  P with respect to circle (O, R).
:card_image: hero.svg
:media_style: vector

.. _ch08-circles-e-power-of-a-point-with-respect-to-a-circle:

Section E — Power of a Point with Respect to a Circle
=====================================================

.. rubric:: Chapter VIII: Circles • Articles §§ 410–420 (Folios 0209–0213, pp. 190–194)

.. picture:: hero.svg
   :alt: Calibrated Fig. 40b diagram illustrating the tangent-secant power product with respect to a circle
   :caption: Fig. 40b — Tangent-secant quadratic product t² = pq (§ 67; Power of a Point)

Formalizes :person:`Jakob Steiner's <steiner>` algebraic-geometric invariant (**§§ 410–420**): the :term:`power of a point <power-of-a-point>` :math:`P` with respect to circle :math:`(O, R)`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 410–415 — Signed Secant Product**: For any line through :math:`P` meeting :math:`(O, R)` in :math:`A, B`, the signed product :math:`PA \cdot PB = PO^2 - R^2` depends solely on :math:`P` (:ref:`Euclid III.35 <euclid:iii.35>`–:ref:`III.36 <euclid:iii.36>`): positive outside (equal to :math:`PT^2`), zero on, and negative inside (:math:`-\text{half-min-chord}^2`).
* **§§ 416–420 — Orthogonal Circle Power Criterion**: The power of the center of one circle with respect to a second circle equals the square of its own radius if and only if the two circles are :term:`orthogonal <orthogonal-circles>`.

Constructive & Symbolic Connections
-----------------------------------

Represented in ``geometor/model`` and ``geometor/wildberger`` as the exact rational polynomial :math:`Q(P, O) - R^2`.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

and prove an analogous proposition for the excircle. (b) If the perpendicular from :math:`A'` to :math:`AI` intersects :math:`AD` at :math:`Q`, prove that :math:`QX` is perpendicular to :math:`A'I`.

10. Keeping the notation of the preceding exercise, prove that :math:`X_a` is the external center of similitude of the incircle and the circle whose diameter is the altitude :math:`AD`.

11. Keeping the same notation, prove that the second tangent from :math:`A'` to :math:`(I)`, the tangent to :math:`(I)` at :math:`X'`, and the chord of contact :math:`YZ` joining the points where :math:`(I)` touches :math:`BA, CA` are concurrent. Formulate and prove an analogous proposition for :math:`(I_a)`.

12. Keeping the same notation, if the lines through :math:`B` and :math:`C` parallel to :math:`AX_a` meet the angle bisectors :math:`CI` and :math:`BI` at :math:`L` and :math:`M`, respectively, prove that :math:`LM` is parallel to :math:`BC`.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Let :math:`PQ` be a variable diameter of a circle with center :math:`A`, and let :math:`B, C` be two fixed points collinear with :math:`A`. Prove that the locus of the intersection :math:`M = (CP, BQ)` is a circle.

2. Construct a straight line whose signed or unsigned distances from the three vertices of a given triangle are proportional to three given segments :math:`p, q, r`.

3. Let :math:`AD, CF` be the external common tangents to two circles :math:`ABC, DEF`, and let :math:`BE` be an internal common tangent. Let the diameters through :math:`B` and :math:`E` meet :math:`AC` and :math:`DF` at :math:`G` and :math:`H`, respectively. Prove that :math:`GH` bisects :math:`BE`, and that the result still holds when "internal" and "external" are swapped.

4. A circle :math:`(O')` passes through the center :math:`O` of a circle :math:`(O)`. If the common tangents to the two circles touch :math:`(O')` at :math:`A` and :math:`B`, prove that :math:`AB` is tangent to :math:`(O)`.

5. Prove that the segment connecting the endpoints of two parallel radii of two intersecting circles subtends a constant angle at either point of intersection of the circles.

.. rubric:: E. THE POWER OF A POINT WITH RESPECT TO A CIRCLE

**410. Theorem.** *For any fixed point—whether interior or exterior to a given circle—the product of its distances to any two points of the circle collinear with it is constant.*

Let :math:`E, F` be any two points of the circle :math:`(O)` collinear with the given point :math:`L` (Fig. 108 *a* and *b*), and let :math:`A, B` be the endpoints of the diameter of :math:`(O)` passing through :math:`L`. Because triangles :math:`LAF` and :math:`LBE` are equiangular, they are similar; hence:

.. math::

   LA : LF = LE : LB \quad \text{or} \quad LE \cdot LF = LA \cdot LB.

Since the right-hand product :math:`LA \cdot LB` is independent of the choice of :math:`E, F`, the theorem follows.

**411. Remark.** If :math:`L` is exterior to :math:`(O)` and :math:`T` is the point of tangency of a tangent from :math:`L` to :math:`(O)` (Fig. 108 *b*), it follows directly that :math:`LE \cdot LF = LT^2`.

.. [Fig. 108a]
.. [Fig. 108b]

**412. Definition.** The constant product (§ 410) is termed the *power of the point* with respect to the circle, or simply its power for the circle.

**413. Consequence.** *Setting* :math:`OA = OB = r` *and* :math:`LO = d`, *we obtain in Fig. 108 a:*

.. math::

   LA \cdot LB = (LO + OA)(OB - OL) = r^2 - d^2,

*and in Fig. 108 b:*

.. math::

   LA \cdot LB = (LO + OA)(LO - OB) = d^2 - r^2.

Adopting directed (signed) magnitudes, both formulas combine into a single statement: *Both in magnitude and in sign, the power of a point with respect to a circle equals the square of the point's distance from the circle's center minus the square of the radius.*

**414. Remark I.** (a) A point's power with respect to a circle is positive, zero, or negative according as the point lies exterior to, on, or interior to the circle.

(b) For an exterior point, its power with respect to the circle equals the square of the length of the tangent drawn from the point to the circle.

(c) For an interior point, its power with respect to the circle equals the negative of the square of half the chord perpendicular to the diameter through that point.

(d) The power of the center of a circle with respect to the circle itself equals the negative of the square of the radius.

**415. Remark II.** Suppose the point :math:`L` and the center :math:`O` of the circle :math:`(O)` are held fixed while the radius :math:`r` decreases to zero. Then :math:`(O)` degenerates into a *point-circle*, yet the notion of the power of a

point with respect to a circle, as defined in § 413, remains valid for this point-circle.

**416. Theorem.** *(a) When two circles are orthogonal, the square of either circle's radius equals the power of its center with respect to the other circle.*

*(b) Conversely, if the square of a circle's radius equals the power of its center with respect to another circle, the two circles are orthogonal.*

If the two circles :math:`(A, a)` and :math:`(B, b)` are orthogonal, then (§ 363):

.. math::

   AB^2 = a^2 + b^2;

hence:

.. math::

   a^2 = AB^2 - b^2, \quad b^2 = AB^2 - a^2,

establishing the direct theorem.

Conversely, if:

.. math::

   a^2 = AB^2 - b^2, \quad \text{then} \quad AB^2 = a^2 + b^2,

showing that the two circles are orthogonal (§ 363).

**417. Corollary.** *For a point exterior to a given circle, its power with respect to that circle equals the square of the radius of the circle centered at the given point and orthogonal to the given circle.*

**418. Definition.** When the common chord of two intersecting circles :math:`(A), (B)` is a diameter of :math:`(B)`, the circle :math:`(B)` is said to *be bisected* by :math:`(A)`, and :math:`(A)` is said to *bisect* :math:`(B)` (Fig. 109).

.. [Fig. 109]

**419. Theorem.** *When one circle is bisected by another circle, the square of the radius of the bisected circle equals the negative of the power of its center with respect to the bisecting circle.*

When the circle :math:`(B)` is bisected by the given circle :math:`(A)` and :math:`E, F` denote the endpoints of their common chord, we have (Fig. 109):

.. math::

   AE^2 = BE^2 + AB^2, \quad \text{or} \quad BE^2 = AE^2 - AB^2 = -(AB^2 - AE^2),

establishing the theorem.

**420. Corollary.** *For a given circle* :math:`(A)` *and a point* :math:`B`: *if* :math:`B` *lies exterior to* :math:`(A)`, *then* :math:`B` *is the center of a circle orthogonal to* :math:`(A)`; *if* :math:`B` *lies interior to* :math:`(A)`, *then* :math:`B` *is the center of a circle bisected by* :math:`(A)`. *In the former case, the square of the radius of* :math:`(B)` *equals the power of* :math:`B` *with respect to* :math:`(A)`; *in the latter case, it equals the negative of the power of* :math:`B` *with respect to* :math:`(A)`.

.. rubric:: EXERCISES

1. Prove that: (a) the locus of a point having constant power with respect to a given circle is a circle concentric with the given circle; (b) the locus of the center of a circle of given radius orthogonal to a given circle is a circle concentric with the given circle.

2. Prove that if the sum of the powers of the center of one of two given circles with respect to both circles vanishes, then the two circles are orthogonal.

3. Prove that: (a) the locus of a point whose sum of powers with respect to two given circles is constant is a circle centered at the midpoint of their line of centers, and conversely; (b) the locus of a point whose sum of powers with respect to three given circles is constant is a circle centered at the centroid of the triangle formed by their centers, and conversely.

4. Suppose the square of the distance between a fixed point and a variable point equals the sum (or the difference) of the powers of those two points with respect to a fixed circle. Determine the locus of the variable point.

5. For two points inverse with respect to a circle, prove that: (a) the sum of their powers with respect to the circle equals the square of the distance between them; (b) the product of their powers with respect to the circle equals the negative of the product of the square of the circle's radius and the square of the distance between the two points.

6. Prove that the sum of the reciprocals of the powers, with respect to a given circle, of any two points inverse for that circle equals the negative of the reciprocal of the square of its radius.

7. Prove that the power of the orthocenter of a triangle with respect to its circumcircle is four times its power with respect to the triangle's nine-point circle.

8. Prove that the sum of the powers of the three vertices of a triangle with respect to its nine-point circle equals one-fourth the sum of the squares of the sides of the triangle.

9. Let :math:`ABCD` be a rectangle inscribed in a circle of center :math:`O`, and let :math:`PX, PX', PY, PY'` be the perpendiculars dropped from an arbitrary point :math:`P` onto the sides :math:`AB, CD, AD, BC`, respectively. Prove that :math:`PX \cdot PX' + PY \cdot PY'` equals the power of :math:`P` with respect to the circle :math:`O`.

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

----

See :ref:`Commentary on Chapter VIII: Circles <ch08-circles-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
