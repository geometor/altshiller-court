:layout: book
:type: section
:order: 2
:title: Section B.a — Lemoine Geometry: Symmedians
:folio: 0266
:page: 247
:folios: 0266, 0267, 0268, 0269, 0270, 0271
:pages: 247–252
:excerpt: Develops the theory of symmedians  (§§ 558–571, Maurice d'Ocagne , Émile Lemoine ): the reflections of the medians of a triangle across the corresponding internal angle bisectors.
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-b-a-lemoine-geometry-a-symmedians:

Section B.a — Lemoine Geometry: Symmedians
==========================================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 558–571 (Folios 0266–0271, pp. 247–252)

.. picture:: hero.svg
   :alt: Triangle ABC with symmedians meeting at Lemoine point K, parallels through K cutting the sides in six concyclic points on the First Lemoine Circle, and Brocard circle on diameter OK
   :caption: Symmedians, Lemoine Point K = X(6), First Lemoine Six-Point Circle, and Brocard Circle

Develops the theory of :term:`symmedians <symmedian>` (**§§ 558–571**, :person:`Maurice d'Ocagne <docagne>`, :person:`Émile Lemoine <lemoine>`): the reflections of the medians of a triangle across the corresponding internal angle bisectors.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 558–564 — Antiparallel Bisection & Harmonic Tangents**: A symmedian from :math:`A` bisects every antiparallel to :math:`BC`, passes through the pole of :math:`BC` with respect to the :term:`circumcircle <circumcircle>` (intersection of tangents at :math:`B` and :math:`C`), and divides :math:`BC` in the squared side ratio :math:`c^2 : b^2`!
* **§§ 565–571 — Distances Proportional to Sides**: Points on the :math:`A`-symmedian have perpendicular distances to sides :math:`AB, AC` proportional to the side lengths :math:`c : b`.

Constructive & Symbolic Connections
-----------------------------------

Because symmedians divide opposite sides in squared ratios :math:`c^2 : b^2` (*quadrances*!), symmedian geometry is 100% rational over :math:`\mathbb{Q}(A, B, C)` in ``geometor/wildberger``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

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

**560. Theorem.** *The symmedian from any vertex of a triangle passes through the intersection of the tangents to the circumcircle at the other two vertices.*

Let :math:`D` be the point where the tangents :math:`DB, DC` to the circumcircle :math:`(O)` of :math:`\triangle ABC` at :math:`B` and :math:`C` meet. Since :math:`D` is the pole of :math:`BC` with respect to :math:`(O)`, the diameter :math:`II'` of :math:`(O)` through :math:`D` (Fig. 135) is the perpendicular bisector (mediator) of :math:`BC`, meeting :math:`BC` at its midpoint :math:`A'`. Consequently :math:`(DA'II') = -1`, which gives the harmonic pencil :math:`A(DA'II') = -1`.

Because :math:`\angle IAI'` is a right angle, the rays :math:`AI` and :math:`AI'` bisect :math:`\angle DAA'` (§ 355). Now :math:`AI` is the internal angle bisector of :math:`\angle A` and :math:`AA'` is the median of :math:`\triangle ABC`; by definition, :math:`AD` is therefore the symmedian of :math:`\triangle ABC` issued from :math:`A`.

**561. Theorem.** *The segments into which a symmedian divides the opposite side of a triangle are proportional to the squares of the two adjacent sides.*

The polar :math:`BC` of :math:`D` (Fig. 135) intersects the tangent :math:`AT_a` to the circumcircle :math:`(O)` at :math:`A` in the pole :math:`T_a` of the symmedian :math:`AD`. Therefore the trace :math:`S` of :math:`AD` on :math:`BC` is separated harmonically from :math:`T_a` by the points :math:`B, C` on :math:`(O)`. Since :math:`T_a` divides the segment :math:`BC` externally in the ratio :math:`AB^2 : AC^2` (§ 319), :math:`S` divides :math:`BC` internally in the same ratio :math:`AB^2 : AC^2`, which proves the theorem.

**562. Remark.** This argument also shows that *a symmedian of a triangle is the harmonic conjugate of the tangent to the circumcircle at that vertex with respect to the two sides passing through that vertex.*

**563. Definition.** The tangents drawn to the circumcircle of a triangle at its vertices are sometimes called the *external symmedians* of the triangle.

**564. Theorem.** *(a) Any symmedian of a triangle bisects every antiparallel to the opposite side of the triangle.*

Indeed, every antiparallel to :math:`BC` with respect to :math:`AB, AC` (Fig. 135) is parallel to the circumcircle tangent :math:`AT_a` (§§ 185, 191), from which the result follows (§ 351).

*(b) Conversely, if a segment whose endpoints lie on two sides of a triangle is bisected by the corresponding symmedian, then that segment is antiparallel to the third side with respect to those two sides.*

Indeed, the construction problem of § 41 has a unique solution.

**565. Theorem.** *The perpendicular distances from any point on a symmedian of a triangle to the two including sides are proportional to those sides.*

Let :math:`x, y` be the distances from the foot :math:`S` of the symmedian :math:`AS` (Fig. 136) to the sides :math:`AC, AB` of :math:`\triangle ABC`. Because the triangles :math:`ASC` and :math:`ASB` share a common altitude from :math:`A`, we obtain

.. math::

   bx : cy = \operatorname{area} ASC : \operatorname{area} ASB = SC : SB = b^2 : c^2 \qquad (\S\,561),

and therefore

.. math::

   x : y = b : c.

Since the distances from any point on :math:`AS` to :math:`AC` and :math:`AB` remain in the same ratio as :math:`x : y`, the theorem is proved.

**566. Remark.** The property of § 565 holds equally for every point on an external symmedian of the triangle; the proof is entirely analogous.

**567. Theorem.** *If a point has perpendicular distances to two sides of a triangle proportional to those two sides, then the point lies on the symmedian corresponding to the third side.*

Here the point is assumed to lie inside the angle formed by the two sides under consideration.

Suppose :math:`M` is a point whose distances to :math:`b` and :math:`c` are proportional to :math:`b` and :math:`c`, and let :math:`S` be the trace of :math:`AM` on :math:`BC` (Fig. 136). Then the distances from :math:`S` to :math:`b` and :math:`c` are likewise proportional to :math:`b` and :math:`c`, so :math:`S` divides :math:`BC` into segments in the ratio :math:`b^2 : c^2`, by the argument of § 565. Because there is a unique internal point dividing :math:`BC` in this ratio, :math:`S` is the foot of the symmedian, proving the theorem.

**568. Theorem.** *If perpendiculars are dropped from a point on a symmedian (respectively, median) to the two including sides of a triangle, then the line joining the feet of these perpendiculars is perpendicular to the corresponding median (respectively, symmedian).*

In :math:`\triangle ABC`, let :math:`AA'` and :math:`AS` denote the median and the symmedian issued from :math:`A` (Fig. 137). If :math:`MD, ME` are the perpendiculars to :math:`AB, AC` from a point :math:`M` on :math:`AS`, then quadrilateral :math:`ADME` is cyclic, and therefore

.. math::

   \angle DEM = \angle DAM = \angle EAA'.

Because :math:`ME \perp AE`, it follows that :math:`ED \perp AA'`. By an analogous argument, :math:`GH \perp AS` (where :math:`NG \perp AB` and :math:`NH \perp AC` for a point :math:`N` on :math:`AA'`).

**569. Theorem.** *If two antiparallels to two sides of a triangle are equal in length, they intersect on the symmedian relative to the third side of the triangle.*

Let :math:`DE` and :math:`FH` (Fig. 138) be antiparallels to the sides :math:`AC` and :math:`AB`, respectively, of :math:`\triangle ABC`, intersecting at :math:`M`. Then

.. math::

   \angle HFC = \angle DEB = A,

so :math:`\triangle FME` is isosceles. Consequently

.. math::

   FM = EM, \qquad ED = FH; \qquad \text{hence } DM = HM.

Let :math:`S` denote the trace of :math:`AM` on :math:`BC`, and draw :math:`SQ \parallel DE` and :math:`SP \parallel FH` through :math:`S`. From similar triangles we obtain

.. math::

   SQ : MD = AS : AM = SP : MH,

and because :math:`MD = MH`, it follows that :math:`SQ = SP`.

Both triangles :math:`BSQ` and :math:`CSP` are similar to :math:`\triangle ABC`, giving

.. math::

   BS : SQ = c : b, \qquad SP : SC = c : b.

Multiplying these two proportions and using :math:`SQ = SP`, we find

.. math::

   BS : SC = c^2 : b^2,

which shows that :math:`S` is the foot of the symmedian from :math:`A` (§ 561).

**570. Converse Theorem.** *The two antiparallels to two sides of a triangle drawn through any point on the symmedian relative to the third side have equal length.*

This converse follows by reversing the steps of the direct proof.

**571. Corollary.** *The symmedian corresponding to a given side of a triangle is the locus of points through which equal-length antiparallels may be drawn to the other two sides of the triangle.*

.. rubric:: EXERCISES

1. Mark :math:`B'` on side :math:`AB` and :math:`C'` on side :math:`AC` of :math:`\triangle ABC` such that :math:`AB' = AC` and :math:`AC' = AB`. Prove that the midpoint of :math:`B'C'` lies on the symmedian of :math:`\triangle ABC` from :math:`A`.

2. Construct squares externally on sides :math:`AB` and :math:`AC` of :math:`\triangle ABC`. Prove that the sides of these squares opposite :math:`AB` and :math:`AC` intersect on the symmedian of :math:`\triangle ABC` from :math:`A`.

3. Construct a triangle given the altitude, the median, and the symmedian issued from the same vertex.

4. Prove that the line connecting the feet of the perpendiculars dropped from the midpoint of one side of a triangle to the other two sides is perpendicular to the symmedian relative to the first side.

5. Prove that a side of a triangle and its corresponding symmedian are conjugate with respect to the circumcircle.

6. Locate a point :math:`D` on side :math:`BC` of :math:`\triangle ABC` such that if the parallels through :math:`D` to :math:`AB` and :math:`AC` intersect :math:`AC` and :math:`AB` at :math:`E` and :math:`F`, respectively, then :math:`EF` is antiparallel to :math:`BC`.

7. Let the symmedian from vertex :math:`A` of :math:`\triangle ABC` meet the circumcircle at :math:`D`, and let :math:`P, Q, R` be the orthogonal projections of :math:`D` onto :math:`BC, CA, AB`, respectively. Prove that :math:`PQ = PR`.

8. Prove that the following three lines are concurrent: the line through :math:`A` parallel to :math:`BC` in :math:`\triangle ABC`, the perpendicular from the circumcenter :math:`O` to the symmedian from :math:`A`, and the perpendicular to :math:`AO` drawn from the intersection :math:`T` of the circumcircle tangents at :math:`B` and :math:`C`.

9. If :math:`A'` and :math:`B'` are the inverses of :math:`A` and :math:`B` under inversion with center :math:`O`, prove that the median and symmedian from :math:`O` of :math:`\triangle AOB` coincide respectively with the symmedian and median from :math:`O` of :math:`\triangle A'OB'`.

10. Prove that the three second intersections of the symmedians of a triangle with its circumcircle determine a triangle having the same symmedians as the original triangle.

11. Let the median and the symmedian issued from :math:`A` of :math:`\triangle ABC` intersect the circumcircle in :math:`M'` and :math:`N'`, respectively. Prove that the Simson lines of :math:`M'` and :math:`N'` are perpendicular to :math:`AN'` and :math:`AM'`, respectively.

.. rubric:: b. THE LEMOINE POINT

**572. Theorem.** *The three symmedians of a triangle are concurrent.*

Let :math:`K` be the point of intersection of the two symmedians :math:`BK` and :math:`AK` (Fig. 139) of :math:`\triangle ABC`, and let :math:`p, q, r` denote the perpendicular distances from :math:`K` to sides :math:`a, b, c` of :math:`\triangle ABC`. By § 565,

.. math::

   p : r = a : c, \qquad q : r = b : c; \qquad \text{hence } p : q = a : b,

and consequently :math:`CK` is the third symmedian of :math:`\triangle ABC` (§ 567).

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
