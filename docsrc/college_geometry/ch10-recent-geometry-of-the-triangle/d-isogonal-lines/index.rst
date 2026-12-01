:layout: book
:type: section
:order: 6
:title: Section D — Isogonal Lines (Isogonal Conjugates & Pedal Triangles)
:folio: 0286
:page: 267
:folios: 0286, 0287, 0288, 0289, 0290, 0291, 0292, 0293
:pages: 267–274
:excerpt: Develops the quadratic Cremona transformation of isogonal conjugation  with respect to triangle ABC (§§ 625–648), pairing every interior/exterior point P with its reflection-in-bisectors conjugate P'.
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-d-isogonal-lines:

Section D — Isogonal Lines (Isogonal Conjugates & Pedal Triangles)
==================================================================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 625–648 (Folios 0286–0293, pp. 267–274)

.. picture:: hero.svg
   :alt: Acute triangle ABC with altitudes AD, BE, CF meeting at H, highlighted orthic triangle DEF, and circumscribed nine-point circle
   :caption: Orthic Triangle △DEF (Fagnano Minimum-Perimeter Triangle) with Incenter H and Nine-Point Circle

Develops the quadratic Cremona transformation of :term:`isogonal conjugation <isogonal-conjugates>` with respect to :math:`\triangle ABC` (**§§ 625–648**), pairing every interior/exterior point :math:`P` with its reflection-in-bisectors conjugate :math:`P'`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 625–634 — Existence & Classical Conjugate Pairs**: Reflections of concurrent cevians :math:`AP, BP, CP` across the internal angle bisectors concur at :math:`P'`; incenter/excenters are self-conjugate, :math:`(O, H)` are isogonal conjugates, and :math:`(G, K)` are isogonal conjugates!
* **§§ 635–643 — Shared Pedal Circle Theorem**: The six pedal projections of an isogonal pair :math:`P, P'` onto the three sides lie on a single **pedal circle** centered at the midpoint of :math:`PP'` (specializing for :math:`(O, H)` right back to the :term:`nine-point circle <nine-point-circle>`!).
* **§§ 644–648 — Circumcircle Degeneracy**: Points on the circumcircle have isogonal conjugates at infinity in the direction perpendicular to their :term:`Simson lines <simson-line>`.

Constructive & Symbolic Connections
-----------------------------------

Corresponds to reciprocal trilinear coordinates :math:`(u : v : w) \mapsto (1/u : 1/v : 1/w)` across ``geometor/etc``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

3. Prove that the distances from the vertices of a triangle to an isodynamic point are proportional to the respectively opposite sides.

4. Construct three circles such that the center of each lies on the circle of similitude of the remaining two.

5. Prove that the median issued from a vertex of a triangle intersects the Apollonian circle through that vertex and the circumcircle at two points which, together with the other two vertices of the triangle, form a parallelogram.

6. Prove that the reflections of the Apollonian circles of a triangle across the mediators of the corresponding sides form a coaxial system whose radical axis passes through the circumcenter of the triangle.

.. rubric:: D. ISOGONAL LINES

**625. Definition.** Two lines through the vertex of a given angle that make equal angles with the bisector of that angle are called *isogonal* lines, or *isogonal conjugates*.

For instance, the altitude and the circumdiameter issued from the same vertex of a triangle form a pair of isogonal lines (§ 73 b). Another pair of isogonal conjugates is furnished by the median and the symmedian drawn from the same vertex (§ 558).

An angle bisector is its own isogonal conjugate with respect to that angle.

**626. Theorem.** *The line joining the circumcircle traces of two isogonal lines through a vertex of a triangle is parallel to the side opposite that vertex.*

**627. Theorem.** *The line joining the orthogonal projections of a point onto the two sides of an angle is perpendicular to the isogonal conjugate of the line joining that point to the vertex of the angle.*

Both results generalize the corresponding theorems for symmedians (§§ 559, 568), and their proofs are identical.

**628. Theorem.** *The distances to the sides of an angle from two points lying on a pair of isogonal lines are inversely proportional.*

Let :math:`M` and :math:`N` be points on two isogonal lines :math:`AM` and :math:`AN` (Fig. 145), and let :math:`MQ, MP` and :math:`NR, NS` denote the perpendiculars from :math:`M` and :math:`N` onto sides :math:`AB` and :math:`AC` of :math:`\angle BAC`, respectively.

From the two pairs of similar right triangles :math:`\triangle AMQ \sim \triangle ANS` and :math:`\triangle AMP \sim \triangle ANR`, we obtain

.. math::

   \text{(a)} \qquad MQ : NS = AQ : AS = AM : AN = AP : AR = MP : NR,

and equating the first and last ratios proves the theorem.

**629. Corollary.** *For two points on a pair of isogonal lines, the product of their distances to one side of the angle equals the product of their distances to the other side.*

Indeed, by § 628,

.. math::

   MP \cdot NS = MQ \cdot NR.

**630. Converse Theorem.** *If the distances from two points to the two sides of a given angle are inversely proportional, those points lie on two isogonal conjugate lines.*

By hypothesis (Fig. 145),

.. math::

   MP : MQ = NR : NS,

and the angles :math:`\angle PMQ` and :math:`\angle RNS` are each supplementary to :math:`\angle A`; consequently :math:`\triangle MPQ` and :math:`\triangle NRS` are similar, so :math:`\angle QPM = \angle NRS`.

Now from the two cyclic quadrilaterals :math:`APMQ` and :math:`ARNS` we obtain

.. math::

   \angle QAM = \angle QPM, \qquad \angle NAS = \angle NRS,

which proves the theorem (§ 625).

**631. Theorem.** *The four orthogonal projections onto the sides of an angle of two points lying on a pair of isogonal conjugate lines are concyclic.*

Indeed, formula (a) of § 628 yields

.. math::

   AQ \cdot AR = AP \cdot AS,

whence the four points :math:`P, Q, R, S` lie on a circle.

**632. Corollary.** *The lines :math:`PQ` and :math:`RS` are antiparallel with respect to the sides of :math:`\angle PAQ`.*

**633. Remark.** *The center of the circle :math:`PQRS` (§ 631) is the midpoint of :math:`MN` (Fig. 145).*

Indeed, the center of this circle is the intersection of the mediators of :math:`QR` and :math:`PS`, and both of these mediators pass through the midpoint :math:`O` of :math:`MN`.

**634. Theorem.** *If two lines are antiparallel with respect to an angle, then the perpendiculars dropped to them from the vertex of the angle are isogonal conjugates in that angle.*

Let :math:`PQ` and :math:`RS` be two antiparallels in :math:`\angle PAQ` (Fig. 145), and let :math:`U, V` be the feet of the perpendiculars from :math:`A` onto :math:`PQ, RS`. Since the right triangles :math:`AUP` and :math:`ARV` satisfy :math:`\angle P = \angle R`, it follows that :math:`\angle PAU = \angle RAV`, which proves the theorem.

.. rubric:: EXERCISES

1. Let the isogonal conjugate of the line through :math:`A` parallel to :math:`BC` in :math:`\triangle ABC` meet :math:`BC` at :math:`M`, and let the symmedian :math:`AS` meet :math:`BC` at :math:`S`. Prove that :math:`BM : CM = BS : CS`.

2. *(a)* Prove that if :math:`M` and :math:`N` are the traces on :math:`BC` of two isogonal lines :math:`AM` and :math:`AN`, then :math:`CM \cdot CN : BM \cdot BN = b^2 : c^2`. *(b)* Deduce that the isogonal conjugates of the three lines joining the vertices of a triangle to the intersections of the opposite sides with a transversal meet those sides in three collinear points.

3. Prove that the isogonal conjugate of the line connecting a given point to the vertex of an angle is the mediator of the segment joining the reflections of that point across the two sides of the angle.

4. Two perspective triangles :math:`ABC` and :math:`A'B'C'` are inscribed in the same circle :math:`(O)`. If :math:`A'', B'', C''` denote the traces on :math:`BC, CA, AB` of the isogonal conjugates of :math:`A'A, B'B, C'C`, prove that the lines :math:`AA'', BB'', CC''` are concurrent.

5. Let :math:`P` be the common point of the circumcircles of the four triangles formed by four given lines (§ 297). Prove that the isogonal conjugates of the six lines connecting :math:`P` to the six intersections of the four lines are parallel.

6. Given two isogonal conjugate lines through a vertex of a triangle, prove that the product of the segment bounded on one line by that vertex and the opposite side with the chord intercepted on the other line by the circumcircle equals the product of the two sides of the triangle meeting at that vertex.

7. Prove that the four perpendiculars drawn to the sides of an angle at four concyclic points bound a parallelogram whose opposite vertices lie on a pair of isogonal conjugate lines for that angle.

**635. Theorem.** *The isogonal conjugates of the three lines connecting any given point to the vertices of a triangle are concurrent.*

Let :math:`M'` (Fig. 146) denote the intersection of the isogonal conjugates :math:`AM'` and :math:`BM'` of :math:`AM` and :math:`BM`. By § 628,

.. math::

   ME : MF = M'F' : M'E', \qquad MF : MD = M'D' : M'F'.

Multiplying these proportions gives

.. math::

   ME : MD = M'D' : M'E',

showing that :math:`CM` and :math:`CM'` are isogonal conjugates (§ 630), which proves the theorem.

**636. Definition.** The points :math:`M` and :math:`M'` are called *isogonal conjugate points*, or *isogonal points*, with respect to :math:`\triangle ABC`.

Thus, with respect to a triangle, the orthocenter and the circumcenter form one pair of isogonal conjugate points, while the centroid and the symmedian point form another.

Every tritangent center of a triangle is its own isogonal conjugate with respect to that triangle.

**637. Corollary.** *The perpendiculars drawn from the vertices of a triangle onto the corresponding sides of the pedal triangle of any given point are concurrent.*

Indeed, the lines :math:`AM', BM', CM'` (Fig. 146) are perpendicular to :math:`EF, FD, DE`, respectively (§ 627).

**638. Remark.** *If the point :math:`M` (§ 635) lies on the circumcircle of the triangle, the isogonal conjugates of :math:`AM, BM, CM` are parallel.* Conversely,

*if the isogonal conjugates of :math:`AM, BM, CM` are parallel, then :math:`M` lies on the circumcircle of the triangle.*

Let :math:`X, Y, Z` denote the orthogonal projections of :math:`M` onto the sides of :math:`\triangle ABC`. The isogonal conjugates :math:`p, q, r` of :math:`AM, BM, CM` are perpendicular to :math:`YZ, ZX, XY`, respectively (§ 627). If :math:`M` lies on the circumcircle :math:`(O)` of :math:`\triangle ABC`, then :math:`X, Y, Z` are collinear (§ 282 a), so :math:`p, q, r` are parallel.

Conversely, if :math:`p, q, r` are parallel, then :math:`YZ, ZX, XY` are likewise parallel (§ 627); hence :math:`X, Y, Z` are collinear, and :math:`M` must lie on :math:`(O)` (§ 282 b).

**639. Definition.** The perpendiculars drawn at the vertices of a triangle to the lines joining those vertices to a given point form a triangle called the *antipedal triangle* of the given point with respect to the given triangle.

**640. Theorem.** *If two points are isogonal conjugates with respect to a triangle, the pedal triangle of either point is homothetic to the antipedal triangle of the other.*

Let :math:`E, F` be the feet of the perpendiculars dropped from a given point :math:`M` onto sides :math:`AC, AB` of :math:`\triangle ABC`. Then :math:`EF` is perpendicular to the isogonal conjugate of :math:`AM` in :math:`\angle A` (§ 627), and that line passes through the isogonal conjugate :math:`M'` of :math:`M` with respect to :math:`\triangle ABC`. Consequently :math:`EF` is parallel to the side of the antipedal triangle of :math:`M'` passing through :math:`A`. The same holds for the remaining two pairs of corresponding sides of the pedal triangle of :math:`M` and the antipedal triangle of :math:`M'`, proving the theorem.

**641. Theorem.** *The six orthogonal projections of two isogonal conjugate points onto the sides of a triangle are concyclic.*

Taken four at a time, the six projections lie on three circles all having the same center—the midpoint of the segment joining the two isogonal points (§§ 631, 633); hence the three circles coincide.

**642. Definition.** This common circle (§ 641) is often called the *pedal circle* of the two isogonal conjugate points.

**643. Converse Theorem.** *The circumcircle of the pedal triangle of a point with respect to a given triangle intersects the sides of that triangle a second time in the vertices of the pedal triangle of a second point, which is the isogonal conjugate of the first point with respect to the triangle.*

Let :math:`(L)` be the circumcircle of the pedal triangle :math:`XYZ` of point :math:`M` with respect to :math:`\triangle ABC`. If :math:`X'Y'Z'` is the pedal triangle for :math:`\triangle ABC` of the isogonal conjugate :math:`M'` of :math:`M`, then all six points :math:`X, Y, Z, X', Y', Z'` lie on a single circle (§ 641) which coincides with :math:`(L)`,

since the two circles share the three points :math:`X, Y, Z`. This establishes the theorem.

**644. Theorem.** *If two points are isogonal conjugates with respect to a triangle, each point is the center of the circle passing through the reflections of the other point across the three sides of the triangle.*

Let :math:`D, E, F` be the orthogonal projections of a point :math:`M` onto the sides of :math:`\triangle ABC`, and let :math:`D', E', F'` be the reflections of :math:`M` across those sides. Then :math:`M` is the homothetic center of triangles :math:`DEF` and :math:`D'E'F'` with homothetic ratio :math:`1 : 2`. Accordingly, if :math:`L` and :math:`L'` are the circumcenters of :math:`DEF` and :math:`D'E'F'`, then :math:`ML : ML' = 1 : 2`; hence :math:`L'` is the reflection of :math:`M` across :math:`L`, and therefore coincides with the isogonal conjugate :math:`M'` of :math:`M` for :math:`\triangle ABC` (§ 641).

**645. Theorem.** *The radical center of the three circles drawn on diameters equal to the segments cut off on the sides of a triangle by a given circle is the isogonal conjugate of the center of the given circle with respect to the triangle.*

Let :math:`D, E, F` be the midpoints of the chords cut by a circle :math:`(M)` on sides :math:`BC, CA, AB` of :math:`\triangle ABC`, and let :math:`(D), (E), (F)` denote the circles constructed on those chords as diameters. Because :math:`AB` and :math:`AC` are the radical axes of :math:`(M), (F)` and :math:`(M), (E)`, respectively, vertex :math:`A` lies on the radical axis of :math:`(E)` and :math:`(F)` (§ 425). Hence the radical axis of :math:`(E)` and :math:`(F)` is the perpendicular dropped from :math:`A` onto side :math:`EF` of the pedal triangle :math:`DEF` of :math:`M` for :math:`\triangle ABC`. The same holds for the radical axes of :math:`(F), (D)` and :math:`(D), (E)`, proving the theorem (§ 637).

**646. Theorem.** *If two isogonal conjugate points with respect to a triangle are collinear with the circumcenter, then their pedal circle is tangent to the nine-point circle of the triangle.*

Let :math:`X, Y` be the endpoints of a circumdiameter of :math:`\triangle ABC`. Their Simson lines :math:`x, y` are perpendicular, and their intersection :math:`L = x \cap y` lies on the nine-point circle :math:`(N)` of :math:`\triangle ABC` (§ 295). The projections :math:`X', Y'` of :math:`X, Y` onto :math:`BC` lie on :math:`x, y`, respectively, and are symmetric with respect to the midpoint :math:`A'` of :math:`BC`; therefore the circle :math:`(X'Y')` having :math:`X'Y'` as diameter passes through :math:`L`.

Now let :math:`P, P'` be *any* two points on the diameter :math:`XY`, and let :math:`D, D'` be their projections onto :math:`BC`. Letting :math:`O` be the circumcenter and :math:`R` the circumradius of :math:`\triangle ABC`, we obtain

.. math::

   A'D : A'X' = OP : R, \qquad A'D' : A'X' = OP' : R;

hence, multiplying,

.. math::

   A'D \cdot A'D' : A'X'^2 = OP \cdot OP' : R^2,

or, because :math:`L` lies on the circle :math:`(X'Y')`,

.. math::

   A'D \cdot A'D' : A'L^2 = OP \cdot OP' : R^2.

Neither the right-hand ratio nor the point :math:`L = xy` depends on which side :math:`BC` is chosen. Letting :math:`B', C'` be the midpoints of :math:`AC, AB` and :math:`E, E'; F, F'` the projections of :math:`P, P'` onto those sides, we therefore obtain

.. math::

   \text{(a)} \qquad A'D \cdot A'D' : A'L^2 = B'E \cdot B'E' : B'L^2 = C'F \cdot C'F' : C'L^2.

Now assume that :math:`P` and :math:`P'` are isogonal conjugates with respect to :math:`\triangle ABC`. Their six projections :math:`D, D', \ldots` lie on a pedal circle :math:`(S)` (§ 641), and the products :math:`A'D \cdot A'D', \ldots` equal the powers of :math:`A', B', C'` with respect to :math:`(S)`. Treating :math:`A'L^2, \ldots` as the powers of :math:`A', B', C'` with respect to the point-circle :math:`(L)`, relation (a) implies that the nine-point circle :math:`(N)` is coaxial with :math:`(S)` and :math:`(L)` (§ 475); hence the center :math:`N` of :math:`(N)` is collinear with :math:`L` and the center :math:`S` of :math:`(S)`. Furthermore, because :math:`L` lies on :math:`(N)`, the radical axis of this coaxial system is the tangent to :math:`(N)` at :math:`L`; therefore :math:`(S)` passes through :math:`L` and touches :math:`(N)` at :math:`L`, proving the theorem.

**647. Corollary.** When the isogonal points :math:`P, P'` coincide at a tritangent center of :math:`\triangle ABC` (§ 634), the circle :math:`(S)` becomes the corresponding tritangent circle; thus: *Every tritangent circle of a triangle is tangent to the nine-point circle of that triangle.*

This is Feuerbach's theorem (§ 215).

**648. Remark.** It follows from the proof of the preceding theorem (§ 644) that the Feuerbach point (§§ 214, 215) belonging to a given tritangent circle is the intersection of the Simson lines of the endpoints of the circumdiameter through that tritangent center. The Feuerbach points can thus be located without using either the nine-point circle or the tritangent circles.

.. rubric:: EXERCISES

1. Given two isogonal conjugate points with respect to a triangle, prove that the product of their perpendicular distances from one side of the triangle equals the analogous product for each of the other two sides.

2. Prove that the sum of the angles subtended by a side of a triangle at two isogonal conjugate points equals a straight angle increased by the angle of the triangle opposite that side.

3. Prove that the vertices of the tangential triangle of :math:`\triangle ABC` are the isogonal conjugates of the vertices of the anticomplementary triangle of :math:`\triangle ABC`.

4. Prove that the lines connecting the vertices of a triangle to the orthogonal projections of its incenter onto the mediators of the respective opposite sides concur in a point, namely the isotomic conjugate of the Gergonne point of the triangle.

5. Prove that the radical center of the three reflections of a given circle across the sides of a triangle is the isogonal conjugate of the center of that circle with respect to the triangle.

.. rubric:: E. BROCARD GEOMETRY

.. rubric:: a. THE BROCARD POINTS

**649. Definition.** Consider the circle :math:`(AB)` passing through vertices :math:`A` and :math:`B` of :math:`\triangle ABC` (Fig. 147) and tangent at :math:`B` to side :math:`BC`. In the same way, construct the circle :math:`(BC)` on chord :math:`BC` tangent at :math:`C` to :math:`CA`, and the circle :math:`(CA)` on chord :math:`CA` tangent at :math:`A` to :math:`AB`. These three circles are referred to as the *direct group of adjoint circles*.

Taking the vertices :math:`A, B, C` in pairs in the cyclic order :math:`BAC` yields the *indirect group of adjoint circles* :math:`(BA), (AC), (CB)`, where :math:`(BA)` passes through :math:`B` and :math:`A` and is tangent at :math:`A` to :math:`AC`, and similarly for the other two circles.

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
