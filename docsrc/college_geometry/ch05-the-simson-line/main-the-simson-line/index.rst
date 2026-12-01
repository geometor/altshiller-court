:layout: book
:type: section
:order: 1
:title: The Simson Line (Wallace-Simson Theorems & Exercises)
:folio: 0159
:page: 140
:folios: 0159, 0160, 0161, 0162, 0163, 0164, 0165, 0166, 0167, 0168, 0169
:pages: 140–150
:excerpt: Develops the complete synthetic theory of the Wallace–Simson line  (§§ 282–305, Folios 0159–0169, pp. 140–150), discovered by William Wallace  in 1799 and traditionally named after Robert Simson .
:card_image: hero.svg
:media_style: vector

.. _ch05-the-simson-line-main-the-simson-line:

The Simson Line (Wallace-Simson Theorems & Exercises)
=====================================================

.. rubric:: Chapter V: The Simson Line • Articles §§ 282–305 (Folios 0159–0169, pp. 140–150)

.. picture:: hero.svg
   :alt: Triangle ABC with circumcircle point P, orthogonal projections X, Y, Z collinear on the Wallace-Simson line, and midpoint M of PH
   :caption: Wallace–Simson Line X–Y–Z of Circumcircle Point P Bisecting PH at M

Develops the complete synthetic theory of the :term:`Wallace–Simson line <simson-line>` (**§§ 282–305**, Folios ``0159``–``0169``, pp. ``140``–``150``), discovered by :person:`William Wallace <wallace>` in 1799 and traditionally named after :person:`Robert Simson <simson>`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 282–287 — Wallace–Simson Collinearity Criterion**: The feet :math:`X, Y, Z` of the perpendiculars dropped from a point :math:`P` onto the sidelines :math:`BC, CA, AB` of :math:`\triangle ABC` are collinear if and only if :math:`P` lies on the :term:`circumcircle <circumcircle>` of :math:`\triangle ABC`.
* **§§ 288–297 — Angular Rotation & Perpendicular Simson Lines**: As :math:`P` traverses the circumcircle, its Simson line rotates at half the angular rate in the *opposite* sense; the Simson lines of two diametrically opposite points :math:`P, P'` are mutually perpendicular.
* **§§ 298–305 — Bisection of PH on the Nine-Point Circle**: The Simson line of :math:`P` bisects the segment :math:`PH` joining :math:`P` to the :term:`orthocenter <orthocenter>` :math:`H` at a point :math:`M` on the :term:`nine-point circle <nine-point-circle>`, and two diametral Simson lines intersect right on the nine-point circle (:person:`Steiner's <steiner>` three-cusped hypocycloid envelope).

Constructive & Symbolic Connections
-----------------------------------

Verified symbolically in the ``simson_line`` codex hero model (:math:`P = (4, 12)` on the :math:`13\text{–}14\text{–}15` circumcircle), proving collinearity of :math:`X, Y, Z, M` and concyclicity of :math:`M` with the nine-point circle.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. enunciation::

   **282. Theorem.** *(a) The feet of the three perpendiculars dropped from any point on the circumcircle of a triangle to its three sides are collinear.*

   *(b) Conversely. If the feet of the perpendiculars from a point to the sides of a triangle are collinear, then that point lies on the circumcircle of the triangle.*

Let :math:`P` be a point within :math:`\angle ABC` of :math:`\triangle ABC`, and let :math:`L, M, N` be the orthogonal projections of :math:`P` onto sidelines :math:`BC, CA, AB`, respectively (Fig. 82). The circle :math:`(PA)` having :math:`PA` as diameter passes through :math:`M` and :math:`N`, while the circle :math:`(PC)` having :math:`PC` as diameter passes through :math:`M` and :math:`L`. From inscribed angles and the right-angled quadrilateral :math:`BLPN`, we obtain:

.. math::

   (1) \qquad \angle APN = \angle AMN, \qquad \angle CPL = \angle CML, \qquad \angle B + \angle NPL = 180^\circ.

Suppose first that :math:`P` lies on the circumcircle of :math:`\triangle ABC`. Then :math:`\angle APC` is supplementary to :math:`\angle B`, so by (1):

.. math::

   (2) \qquad \angle APC = \angle NPL.

Subtracting each of these equal angles from :math:`\angle NPC` gives:

.. math::

   (3) \qquad \angle APN = \angle CPL,

and substituting from (1) yields:

.. math::

   (4) \qquad \angle AMN = \angle CML.

Hence the three feet :math:`L, M, N` are collinear.

Conversely, if :math:`L, M, N` are collinear, then (4) holds; combining (4) with (1) gives (3), which in turn implies (2), so :math:`\angle APC = \angle NPL` is supplementary to :math:`\angle B`, placing :math:`P` on the circumcircle of :math:`\triangle ABC`.

*Note.* The proof of the direct theorem remains valid whether point :math:`P` lies inside :math:`\angle B` (as supposed above) or inside either of the other two angles of :math:`\triangle ABC`, and the same holds for the converse proof. If instead :math:`P` lay inside the vertical angle of an angle of :math:`\triangle ABC`, the three feet :math:`L, M, N` clearly could not be collinear.

.. [FIG. 82 — Circumcircle of triangle ABC with pole P, feet L, M, N defining Simson line NML, circles on diameters PA and PC, second intersections L', M', N', and dashed parallel chords AL', BM', CN']

Observe that line :math:`LMN` necessarily intersects the circumcircle, because point :math:`M` lies in its interior.

**283. Definition.** Line :math:`LMN` (§ 282) is called the *Simson line*—or more briefly the *simson*—of point :math:`P` with respect to (or for) :math:`\triangle ABC`; occasionally :math:`LMN` is called the *pedal line* of :math:`P`.

Line :math:`LMN` is sometimes denoted :math:`P(ABC)`, and point :math:`P` is termed the *pole* of line :math:`LMN` relative to :math:`\triangle ABC`.

.. enunciation::

   **284. Theorem.** *When three chords issuing from a single point on a circle serve as diameters of three circles, the three remaining pairwise intersections of these circles are collinear.*

Indeed, if :math:`PA, PB, PC` (Fig. 82) are three chords of one circle, the circles having :math:`PA, PB, PC` as diameters intersect pairwise at the feet of the perpendiculars from :math:`P` onto sides :math:`BC, CA, AB`, and those three feet are collinear by § 282 a.

.. enunciation::

   **285. Conversely.** *If the three circles constructed on diameters* :math:`PA, PB, PC` *intersect pairwise in three collinear points, then* :math:`P` *is concyclic with* :math:`A, B, C`\ *.*

Indeed, these circles intersect pairwise at the feet of the perpendiculars dropped from :math:`P` onto sidelines :math:`BC, CA, AB`; collinearity of those three feet implies that :math:`P, A, B, C` lie on a circle (§ 282 b).

.. enunciation::

   **286. Theorem.** *If three circles concur at a point on the circumcircle of the triangle of their centers, their remaining three pairwise intersections are collinear.*

Let :math:`A, B, C` be the centers of the three given circles and :math:`P` their common point on circle :math:`(ABC)`. The circles :math:`(A'), (B'), (C')` having :math:`PA, PB, PC` as diameters meet pairwise in three collinear points :math:`D', E', F'` (§ 284). Under the homothecy :math:`(P, 2)`, points :math:`D', E', F'` map onto the pairwise intersections :math:`D, E, F` of the given circles, which are therefore likewise collinear.

.. enunciation::

   **287. Conversely.** *If three circles passing through a common point intersect pairwise in three collinear points, then their common point is concyclic with their three centers.*

If :math:`D, E, F` are collinear, then the corresponding points :math:`D', E', F'` linked by the homothecy :math:`(P, 2)` are also collinear; consequently :math:`P` lies on the circumcircle of :math:`\triangle ABC` (§ 285).

.. enunciation::

   **288. Theorem.** *If the perpendiculars from a point* :math:`P` *of the circumcircle* :math:`(O)` *of* :math:`\triangle ABC` *onto sides* :math:`BC, CA, AB` *meet* :math:`(O)` *again at* :math:`L', M', N'`\ *, then lines* :math:`AL', BM', CN'` *are each parallel to the simson of* :math:`P` *for* :math:`\triangle ABC`\ *.*

From Fig. 82 we obtain the angle equality chain:

.. math::

   \angle L'AC = \angle L'PC = \angle LPC = \angle LMC,

which proves :math:`AL' \parallel NLM`. The same proof applies to :math:`BM'` and :math:`CN'`.

.. enunciation::

   **289. Problem.** *Find the pole on the circumcircle whose Simson line for a given triangle has a prescribed direction.*

Through any vertex—say :math:`B`—of :math:`\triangle ABC`, draw the line in the prescribed direction intersecting circumcircle :math:`(O)` a second time at :math:`K` (Fig. 83). Drop perpendicular :math:`KM` from :math:`K` onto opposite side :math:`AC` and extend it to meet :math:`(O)` again at the required pole :math:`P`. The parallel to :math:`KB` drawn through :math:`M` is then the simson of :math:`P` (§ 288).

.. enunciation::

   **290. Theorem.** *The Simson line bisects the segment joining its pole to the orthocenter of the triangle.*

Extend altitude :math:`BE` of :math:`\triangle ABC` (Fig. 83) to meet circumcircle :math:`(O)` a second time at :math:`T`, and draw through orthocenter :math:`H` the parallel to :math:`BK`, meeting line :math:`PMK` at :math:`U`.

From parallelogram :math:`BHUK` and isosceles trapezoid :math:`PTBK` we obtain:

.. math::

   HU = BK, \qquad PT = BK,

so :math:`HUPT` is likewise an isosceles trapezoid. Because :math:`E` is the midpoint of :math:`HT` (§ 178), the perpendicular bisector (mediator) :math:`EA` of base :math:`HT` bisects the opposite base :math:`UP` at :math:`M`.

.. [FIG. 83 — Circumcircle of triangle ABC with pole P, Simson line NML, altitude BHET, chord PMUK, parallelogram BHUK, and isosceles trapezoid HUPT showing NML bisects HP]

Consequently, Simson line :math:`LMN` passes through the midpoint :math:`M` of side :math:`PU` of :math:`\triangle PUH` while remaining parallel to :math:`UH`; it therefore bisects the third side :math:`HP`.

**291. Remark.** The midpoint of segment :math:`HP` lies on the nine-point circle :math:`(N)` of :math:`\triangle ABC` (§ 210).

.. enunciation::

   **292. De la Hire's Problem.** *Construct a triangle given one angle, the sum of its two including sides, and the altitude to the third side* :math:`(A,\; b + c = 2s,\; h_a)`\ *.*

Let :math:`\triangle ABC` (Fig. 84) be the desired triangle; let :math:`W` and :math:`P` be the intersections of the internal bisector :math:`AW` of :math:`\angle A` with side :math:`BC` and with the circumcircle of :math:`\triangle ABC`, respectively; and let :math:`R` and :math:`S` be the orthogonal projections of :math:`P` upon lines :math:`AB` and :math:`AC`. Then:

.. math::

   (1) \qquad AR + AS = (AB + BR) + (AC - SC) = (AB + AC) + (BR - SC).

Since :math:`PB = PC` (§ 122) and :math:`PR = PS`, the congruent right-triangle pairs :math:`\triangle PAR \cong \triangle PAS` and :math:`\triangle PRB \cong \triangle PSC` yield :math:`AR = AS` and :math:`BR = CS`. Substituting into (1) gives:

.. math::

   AR = AS = \tfrac{1}{2}(AB + AC) = s.

In quadrilateral :math:`ASPR` we therefore know :math:`\angle SAR = A`, equal sides :math:`AR = AS = s`, and right angles :math:`\angle ARP = \angle ASP = 90^\circ`. Thus :math:`ASPR` can be constructed directly, and diagonal :math:`AP` is the perpendicular bisector (mediator) of :math:`RS`.

.. [FIG. 84 — Circumcircle of triangle ABC with altitude AD, internal bisector AWP, kite ASPR with right angles at R and S, Simson line RTMS perpendicular to AP at T, and perpendicular PM to BC]

Line :math:`RS` is the simson of :math:`P` for :math:`\triangle ABC` and hence passes through the foot :math:`M` of perpendicular :math:`PM` from :math:`P` to :math:`BC`. Let :math:`T` be the intersection of :math:`RS` with :math:`AWP`. Similar right triangles :math:`PMT` and :math:`ADW` yield:

.. math::

   (2) \qquad PT : AD = PM : AW = PM : (AP - PW),

while in right triangles :math:`PMW` and :math:`APS` we have:

.. math::

   (3) \qquad PM^2 = PT \cdot PW, \qquad PS^2 = PT \cdot PA.

Eliminating :math:`PT` and :math:`PW` between (2) and (3) produces the quadratic equation:

.. math::

   (4) \qquad PM^2 + AD \cdot PM - PS^2 = 0.

Because :math:`AD = h_a` is given and :math:`PS` is known from the constructed quadrilateral :math:`ASPR`, length :math:`PM` is constructible from quadratic equation (4) (§ 67).

Draw circle :math:`(P, PM)` intersecting line :math:`RS` at :math:`M`. The perpendicular to :math:`PM` at :math:`M` intersects sides :math:`AR` and :math:`AS` of quadrilateral :math:`ASPR` at vertices :math:`B` and :math:`C` of the required triangle :math:`ABC`.

No solution exists when :math:`h_a > AT = s \sin \tfrac{1}{2} A`. When :math:`h_a = AT`, the resulting triangle :math:`ABC` is isosceles. When :math:`AD < AT`, the construction produces two solutions symmetric across :math:`AP`.

.. rubric:: EXERCISES

1. Prove that for a point diametrically opposite a vertex of a triangle on its circumcircle, the Simson line coincides with the opposite side of the triangle.
2. Prove that the simson of the second intersection of an altitude with the circumcircle passes through the foot of that altitude and is antiparallel to the corresponding side with respect to the other two sides.
3. Determine whether any points lie on their own Simson lines relative to a given triangle.
4. Let Simson line :math:`P(ABC)` intersect side :math:`BC` at :math:`L` and altitude :math:`AD` at :math:`K`. Prove that :math:`PK \parallel LH`, where :math:`H` is the orthocenter of :math:`\triangle ABC`.
5. Prove that if Simson line :math:`P(ABC)` is parallel to circumradius :math:`OA`, then chord :math:`PA` is parallel to side :math:`BC`.
6. Let perpendiculars from a point :math:`P` on circumcircle :math:`(O)` of :math:`\triangle ABC` onto the three sides meet :math:`(O)` again at :math:`A', B', C'`. Prove that triangles :math:`ABC` and :math:`A'B'C'` are congruent and symmetric with respect to an axis.
7. Let :math:`L, M, N` denote the feet of the perpendiculars from a point :math:`P` on the circumcircle of :math:`\triangle ABC` onto sides :math:`BC, CA, AB`. Prove that: (a) :math:`\triangle PLN \sim \triangle PAC`; (b) :math:`PL \cdot MN`, :math:`PM \cdot NL`, and :math:`PN \cdot LM` are proportional to :math:`BC`, :math:`CA`, and :math:`AB`; (c) :math:`PA \cdot PL = PB \cdot PM = PC \cdot PN`.
8. Inscribe a triangle in a given circle so that the Simson line of a given point on the circle coincides with a given straight line (noting that one vertex may be selected arbitrarily).
9. Construct a triangle given :math:`A, b - c, h_a`.
10. Let :math:`P, Q, R` be the intersections of the internal angle bisectors of :math:`\triangle ABC` with circumcircle :math:`(O)`. Prove that the Simson lines of :math:`P, Q, R` relative to :math:`\triangle ABC` are the external angle bisectors of the medial triangle :math:`(T')` of :math:`\triangle ABC`. Examine the simsons relative to :math:`\triangle ABC` of the intersections :math:`P', Q', R'` of the external bisectors with :math:`(O)`, as well as the intersections of any three concurrent bisectors or of any three bisectors forming a triangle.
11. Prove that the reflections of a point on the circumcircle of a triangle across the three sides lie on a straight line passing through the orthocenter of the triangle.
12. Prove that if the simson of point :math:`P` passes through the point diametrically opposite :math:`P` on the circumcircle of the triangle, then it also passes through the triangle's centroid.

.. enunciation::

   **293. Theorem.** *The angle between the Simson lines of two points with respect to the same triangle is measured by one-half the circumcircle arc between those two points.*

Let :math:`P` and :math:`P'` be the two given points (Fig. 85), and let :math:`K` and :math:`K'` be the second intersections with the circumcircle of :math:`\triangle ABC` of the perpendiculars from :math:`P` and :math:`P'` to side :math:`AC`. Since the simsons of :math:`P` and :math:`P'` are parallel to chords :math:`BK` and :math:`BK'`, respectively, the angle between the two simsons equals :math:`\angle KBK'`.

Now the inscribed angle :math:`KBK'` is measured by half the arc :math:`KK'`, and :math:`\text{arc } KK' = \text{arc } PP'`; hence the proposition.

.. rubric:: Fig. 85

**294. Corollary.** *The perpendiculars (or parallels) through the points* :math:`P, P'` *to the Simson lines* :math:`P'(ABC), P(ABC)`, *respectively, intersect on the circumcircle of the triangle* :math:`ABC`.

**295. Theorem.** *The Simson lines of two diametrically opposite points are perpendicular to each other and intersect on the nine-point circle of the triangle.*

If the points :math:`P, P'` (Fig. 85) are diametrically opposite, the angle between their simsons :math:`p, p'` is measured by one fourth of the circumference (§ 293).

The midpoints :math:`Q, Q'` of the segments :math:`HP, HP'` correspond to the points :math:`P, P'` in the homothecy :math:`(H, \frac{1}{2})`; hence the line :math:`QQ'` corresponds to :math:`PP'` in this homothecy, and therefore :math:`QQ'` is a diameter of the nine-point circle :math:`(N)` of :math:`ABC` (§ 210). Now the two rectangular simsons :math:`p, p'` pass through the points :math:`Q, Q'`, respectively (§ 290), hence they intersect on the circle :math:`(N)`.

**296. Remark.** *Two rectangular Simson lines meet a side of the triangle in two isotomic points.*

For these two points are the projections upon the side considered of the ends of a diameter of the circumcircle of the triangle.

**297. Corollary.** *For a triangle* :math:`ABC`, *the nine-point circle is the locus of intersections of pairs of Simson lines* :math:`P(ABC), P'(ABC)` *belonging to diametrically opposite points* :math:`P, P'` *on its circumcircle.*

**298. Theorem.** *The angle formed by the two Simson lines of the same point with respect to two triangles inscribed in the same circle is the same for all positions of the point on the circle.*

Let :math:`ABC, DEF` be the two triangles inscribed in the same circle :math:`(O)` (Fig. 86) and let the perpendiculars to :math:`AC` and :math:`DF` from any point :math:`P` of :math:`(O)` meet :math:`(O)` again in the points :math:`K` and :math:`K'`.

.. rubric:: Fig. 86

The simsons :math:`p, p'` of :math:`P` for :math:`ABC, DEF` are parallel to the lines :math:`BK, EK'`, respectively (§ 288). Now the angle between :math:`BK` and :math:`EK'` is measured by:

.. math::

   (1) \qquad \frac{1}{2}(\text{arc } KK' - \text{arc } BE) = \frac{1}{2}(\text{arc } AD + \text{arc } CF - \text{arc } BE).

Since this expression does not depend upon :math:`P`, the proposition is proved.

*Note.* In the figure considered the lines :math:`BK, EK'` meet outside the circle :math:`(O)`, and the lines :math:`AC, DF` meet inside of :math:`(O)`. It may, however, be shown that the proposition remains valid if either of these intersections, or both, change to the opposite.

**299. Theorem.** *The four circumcircles of the four triangles determined by four given straight lines, taken three at a time, have a point in common.*

Let :math:`p, q, r, s` be the four given lines. The circumcircles :math:`(pqr), (pqs)` of the two triangles :math:`pqr, pqs` have the point :math:`pq` in common; hence they meet in a second point, :math:`M`. Now if :math:`P, Q, R, S` are the projections of :math:`M` upon the lines :math:`p, q, r, s`, the points in each of the two triads :math:`P, Q, R` and :math:`P, Q, S` are collinear (§ 282 a); hence the four points :math:`P, Q, R, S` lie on the same line.

The projections of the point :math:`M` upon the sides of the triangle :math:`qrs` are

thus collinear; hence :math:`M` lies on the circumcircle of this triangle (§ 282 b), and also on the circumcircle of :math:`prs`, for similar reasons.

**300. Definition.** The point :math:`M` (§ 299) is called the *Miquel point* of the four lines :math:`p, q, r, s`.

**301. Remark.** Given four lines (no two parallel, no three concurrent), there is a point, and only one, whose projections upon these lines are collinear.

**302. Corollary.** *The centers of the four circles* :math:`(pqr), (qrs), (rsp), (spq)` *and the point* :math:`M` *lie on the same circle* (§§ 287, 299).

Indeed, the four points :math:`P, Q, R, S` being collinear, the point :math:`M` is concyclic with any three of these four centers (§ 287); hence the five points are concyclic.

**303. Theorem.** *For a cyclic quadrilateral* :math:`ABCD` *and a point* :math:`P` *on its circumcircle, the four Simson lines of* :math:`P` *with respect to the four triangles* :math:`DAB, DBC, DCA, ABC` *have* :math:`P` *as their Miquel point.*

Let :math:`A', B', C'` denote the orthogonal projections of :math:`P` onto the lines :math:`DA, DB, DC`, respectively. Then the lines :math:`A'B', B'C', C'A'` are the Simson lines of :math:`P` for the three triangles :math:`DAB, DBC, DCA`. Because :math:`\angle PA'D = \angle PB'D = \angle PC'D = 90^\circ`, the four points :math:`P, A', B', C'` lie on the circle having diameter :math:`PD`; thus :math:`P` lies on the circumcircle of triangle :math:`A'B'C'`.

By symmetry, :math:`P` is concyclic with the vertices of the triangle formed by any other three of the four Simson lines, establishing that :math:`P` is their common Miquel point (§§ 299, 300).

**304. Theorem.** *The four Simson lines of four concyclic points* :math:`A, B, C, D`, *each taken with respect to the triangle formed by the remaining three points, are concurrent.*

Let :math:`ABCD` be the cyclic quadrilateral formed by the four points. By § 290, the Simson line :math:`D(ABC)` passes through the midpoint of the segment connecting :math:`D` to the orthocenter of :math:`ABC`—which is the anticenter of the cyclic quadrilateral :math:`ABCD` (§ 262). The same argument shows that :math:`A(BCD)`, :math:`B(CDA)`, and :math:`C(DAB)` all pass through this anticenter.

**305. Theorem.** *The orthocenters of the four triangles determined by four straight lines* :math:`p, q, r, s` *taken three at a time are collinear.*

Let :math:`M` be the Miquel point of the four lines :math:`p, q, r, s` (§ 300). The segments connecting :math:`M` to the orthocenters of the four triangles :math:`pqr, qrs, rsp, spq` are all bisected (§ 290) by the common Simson line :math:`PQRS` of :math:`M` with respect to those four triangles (§ 299). Consequently, all four orthocenters lie on the image of the line :math:`PQRS` under the homothecy :math:`(M, 2)`.

.. rubric:: EXERCISES

1. Let two triangles inscribed in the same circle :math:`(O)` be symmetric to each other with respect to the center :math:`O`. Prove that for any point :math:`P` on :math:`(O)`, its two Simson lines with respect to these triangles are perpendicular.
2. Suppose vertices :math:`B, C` and the circumcircle :math:`(O)` of a variable triangle :math:`ABC` remain fixed, and :math:`P, P'` are two fixed points on :math:`(O)`. Prove that the intersection of the Simson lines :math:`P(ABC)` and :math:`P'(ABC)` moves along a circle.
3. Let the altitudes of a triangle meet its circumcircle again in three points. Prove that the Simson lines of these three points form a triangle homothetic to the orthic triangle, and that the circumcenter of this new triangle coincides with the orthocenter of the orthic triangle.
4. On a given circle, chords :math:`PA, PB, PC` serve as diameters of three circles :math:`(PA), (PB), (PC)`. Circle :math:`(PA)` intersects lines :math:`PB, PC` in :math:`A', A''`; circle :math:`(PB)` intersects :math:`PA, PC` in :math:`B', B''`; circle :math:`(PC)` intersects :math:`PA, PB` in :math:`C', C''`. Prove that the three lines :math:`A'A'', B'B'', C'C''` are concurrent.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Suppose a variable triangle maintains a fixed circumcircle and a fixed centroid. Prove that the Simson line of a fixed point on this circumcircle passes through a fixed point.
2. Consider a variable triangle :math:`ABC` inscribed in a fixed circle, where the vertex :math:`A` and the direction of the internal bisector of :math:`\angle A` are fixed. Prove that the Simson line of a fixed point :math:`P` on the circle with respect to :math:`ABC` retains a fixed direction.
3. A variable circle passing through two fixed points :math:`A, D` intersects two fixed lines through :math:`A` at :math:`B` and :math:`C`. Determine the locus of the orthocenter of triangle :math:`ABC`.
4. A variable triangle has a fixed circumcircle and a fixed vertex, while its variable opposite side passes through a fixed point. Prove that the Simson line of a given point on the circumcircle with respect to this triangle passes through a fixed point.
5. A variable circle centered on the base :math:`BC` of an isosceles triangle :math:`ABC` and passing through :math:`A` meets sides :math:`AB, AC` at :math:`Q, R`. Determine the locus of the midpoint of segment :math:`QR`.
6. Given a circle, a fixed point on it, and a fixed line, infinitely many triangles can be inscribed in the circle so that the Simson line of the given point coincides with the given line. Determine the locus of the centroids of these triangles.
7. From a point :math:`P` on the circumcircle of triangle :math:`ABC`, perpendiculars dropped to the sides :math:`BC, CA, AB` meet these sides at :math:`L, M, N` and meet the circle again at :math:`A', B', C'`. The Simson line :math:`LMN` intersects :math:`B'C', C'A', A'B'` at :math:`L', M', N'`. Prove that the lines :math:`AL', BM', CN'` are concurrent.
8. Determine the locus of the orthogonal projection of the foot of the altitude to the base of a triangle onto the line connecting the projections of a variable point on the base onto the other two sides.
9. Prove that if the Simson line of a point on the circumcircle of a triangle passes through the diametrically opposite point, then it also passes through the centroid of the triangle; and establish the converse.

10. Construct an equilateral triangle such that its three sides pass, respectively, through three given collinear points, while its circumcircle passes through a fourth given point.
11. Let the circumradius :math:`OP` of triangle :math:`ABC` intersect the sidelines of the triangle at points :math:`A', B', C'`. Prove that the orthogonal projections :math:`A'', B'', C''` of :math:`A', B', C'` onto the lines :math:`AP, BP, CP` lie on the Simson line of :math:`P` with respect to :math:`ABC`.
12. Let :math:`L, M, N` be the orthogonal projections of a point :math:`P` on the circumcircle of triangle :math:`ABC` onto the sides :math:`BC, CA, AB`, and let the Simson line :math:`LMN` intersect the altitudes :math:`AD, BE, CF` at :math:`L', M', N'`. Prove that: (a) each of the segments :math:`LM` and :math:`L'M'` is equal in length to the orthogonal projection of side :math:`AB` onto the Simson line; (b) the orthogonal projections of the segments :math:`AL', BM', CN'` onto :math:`LMN` are all equal.
13. Through two diametrically opposite points of a circle, draw lines parallel respectively to the Simson lines of those points with respect to a given inscribed triangle. Prove that the midpoints of the segments intercepted by these two lines on the three sidelines of the triangle are collinear.
14. Prove that when three triangles are inscribed in the same circle, the three Simson lines of a variable point on the circle form a triangle of fixed species (similar to a fixed triangle). Examine special cases.

----

See :ref:`Commentary on Chapter V: The Simson Line <ch05-the-simson-line-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
