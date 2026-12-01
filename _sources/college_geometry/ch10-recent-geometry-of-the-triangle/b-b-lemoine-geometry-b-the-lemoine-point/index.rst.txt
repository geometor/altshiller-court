:layout: book
:type: section
:order: 3
:title: Section B.b — Lemoine Geometry: The Lemoine Point
:folio: 0271
:page: 252
:folios: 0271, 0272, 0273, 0274, 0275, 0276
:pages: 252–257
:excerpt: Establishes the concurrency of the three symmedians at the Lemoine (symmedian) point  K = X(6) (§§ 572–587, Grebe  1847; Lemoine 1873 ), the crown jewel of late-nineteenth-century triangle geometry.
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-b-b-lemoine-geometry-b-the-lemoine-point:

Section B.b — Lemoine Geometry: The Lemoine Point
=================================================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 572–587 (Folios 0271–0276, pp. 252–257)

.. picture:: hero.svg
   :alt: Triangle ABC with symmedians meeting at Lemoine point K, parallels through K cutting the sides in six concyclic points on the First Lemoine Circle, and Brocard circle on diameter OK
   :caption: Symmedians, Lemoine Point K = X(6), First Lemoine Six-Point Circle, and Brocard Circle

Establishes the concurrency of the three symmedians at the :term:`Lemoine (symmedian) point <lemoine-point>` :math:`K = X(6)` (**§§ 572–587**, :person:`Grebe <grebe>` 1847; :cite:`Lemoine 1873 <lemoine:1873>`), the crown jewel of late-nineteenth-century triangle geometry.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 572–578 — Concurrency & Gergonne Identification**: Ceva's theorem on :math:`(c^2/b^2)(a^2/c^2)(b^2/a^2) = 1` proves concurrency at :math:`K`, whose distances to :math:`BC, CA, AB` are proportional to :math:`a, b, c`; :math:`K` is the :term:`Gergonne point <gergonne-point>` of the tangential triangle!
* **§§ 579–587 — Gauss–Lemoine Least-Squares Minimum & Centroid Pedal Property**: Among all points in the plane, :math:`K = X(6)` uniquely minimizes the sum of squares of distances :math:`d_a^2 + d_b^2 + d_c^2` to the three sides (**§ 581**), and :math:`K` is the unique point that is the centroid of its own pedal triangle!

Constructive & Symbolic Connections
-----------------------------------

Constructed with exact rational coordinates :math:`K = (a^2 A + b^2 B + c^2 C)/(a^2 + b^2 + c^2)` in ``geometor/etc`` (:math:`X(6)`) and the ``lemoine_symmedian`` hero figure.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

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

**573. Definition.** The point of concurrency of the three symmedians of a triangle is called the *symmedian point*, or the *Lemoine point*, of the triangle, and is customarily denoted by :math:`K`.

**574. Corollary.** *The distances from the Lemoine point :math:`K` to the three sides of the triangle are proportional to the lengths of those sides, and :math:`K` is the unique interior point of the triangle possessing this property. The vertices of the tangential triangle of the given triangle likewise share this property (§§ 565, 560).*

**575. Remark.** The concurrency theorem (§ 572) can also be proved from other properties of symmedians—for instance, by combining § 561 with Ceva's theorem. Further methods will be noted in the sequel.

**576. Definition.** The line passing through the traces, on the sides of a given triangle, of the tangents to its circumcircle at the respective opposite vertices (§ 319) is called the *Lemoine axis* of the triangle.

**577. Theorem.** *The Lemoine point of a triangle is the pole of its Lemoine axis with respect to the circumcircle.*

Let the tangent :math:`AL` to the circumcircle :math:`(O)` of :math:`\triangle ABC` at vertex :math:`A` intersect :math:`BC` at :math:`L` (Fig. 139). The polar of :math:`L` with respect to :math:`(O)` passes through :math:`A` and through the pole :math:`D` of :math:`BC` (§ 379), so this polar is the symmedian :math:`AD` (§ 560). The same holds for the corresponding points :math:`M` and :math:`N`. Since the points :math:`L, M, N` are collinear, it follows

both that the three symmedians :math:`AD, BE, CF` are concurrent and that their point of intersection :math:`K` is the pole of the line :math:`LMN`.

Note further that because the Lemoine point lies inside the triangle, and hence inside its circumcircle, *the Lemoine axis does not intersect the circumcircle*.

**578. Definition.** The diameter of the circumcircle of a triangle passing through the Lemoine point is called the *Brocard diameter* of the triangle.

**579. Corollary.** *The Brocard diameter of a triangle is perpendicular to the Lemoine axis (§ 375 a).*

**580. Remark.** Because the circumcircle :math:`(O)` of :math:`\triangle ABC` is the incircle of its tangential triangle :math:`DEF`, it follows both that the symmedians :math:`DA, EB, FC` concur (§ 330) and that the Lemoine point of :math:`\triangle ABC` coincides with the Gergonne point of its tangential triangle :math:`DEF`.

**581. Theorem.** *The Lemoine point of a triangle is the trilinear pole, with respect to that triangle, of its Lemoine axis.*

The trace :math:`L` (Fig. 139) of the Lemoine axis :math:`LMN` on side :math:`BC` is harmonically separated by :math:`B` and :math:`C` from the foot :math:`P` of the symmedian :math:`AP` of :math:`\triangle ABC`. The same holds for the corresponding pairs :math:`M, Q` and :math:`N, R`. Consequently, the symmedians :math:`AP, BQ, CR` are concurrent, and their point of concurrency :math:`K` is the trilinear pole of :math:`LMN` for :math:`\triangle ABC`.

**582. Corollary.** *The vertices of the tangential triangle of a given triangle are the harmonic associates of its Lemoine point.*

**583. Theorem.** *The pedal triangle of the Lemoine point has the Lemoine point itself as its centroid.*

Let :math:`X, Y, Z` (Fig. 140) be the orthogonal projections of the symmedian point :math:`K` of :math:`\triangle ABC` onto sides :math:`BC, CA, AB`, and let the line through :math:`Y` parallel to :math:`KZ` intersect :math:`KX` extended at :math:`X'`.

Because the sides of :math:`\triangle KYX'` are respectively perpendicular to those of :math:`\triangle ABC`, the two triangles are similar, so

.. math::

   KY : AC = YX' : AB.

On the other hand, by § 565,

.. math::

   KY : AC = KZ : AB.

Therefore :math:`YX' = KZ`, so :math:`X'YKZ` is a parallelogram, and the diagonal :math:`KX'` bisects :math:`YZ`; hence :math:`XK` lies along a median of :math:`\triangle XYZ`. The same argument applies to :math:`YK` and :math:`ZK`, proving the theorem.

**584. Corollary.** Because :math:`YX'` and :math:`ZX'` are parallel to :math:`KZ` and :math:`KY`, respectively, they are perpendicular to :math:`AB` and :math:`AC`. Consequently :math:`X'` is the orthocenter of :math:`\triangle AYZ`, so :math:`AX'` is perpendicular to :math:`YZ`; that is, :math:`AX'` is the median of :math:`\triangle ABC` issued from :math:`A` (§ 568).

Moreover, letting :math:`I` be the midpoint of :math:`YZ`, we have

.. math::

   KX' = 2\,KI = KX,

from which it follows that *the reflection, across the Lemoine point, of the projection of the Lemoine point onto any side of a triangle lies on the median corresponding to that side*.

**585. Problem.** *Construct a triangle given, in position, two of its vertices and its Lemoine point.*

*First Solution.* Let :math:`X` be the orthogonal projection of the given symmedian point :math:`K` (Fig. 140) onto the segment joining the two given vertices :math:`B, C`. Both the midpoint :math:`A'` of :math:`BC` and the reflection :math:`X'` of :math:`X` across :math:`K` lie on the median from :math:`A` of the desired :math:`\triangle ABC` (§ 584).

The line connecting the projections :math:`Y, Z` of :math:`K` onto :math:`AC` and :math:`AB` is perpendicular to :math:`AX'A'` (§ 565) and passes through the midpoint :math:`I` of :math:`KX'` (§ 584). Therefore :math:`Z` is obtained as an intersection of the perpendicular drawn from :math:`I` to :math:`A'X'` with the circle having :math:`KB` as diameter. The intersection of :math:`A'X'` and :math:`BZ` then yields the third vertex :math:`A`. Depending on the data, the problem may have two, one, or no solutions.

*Second Solution.* Let :math:`B, C` be the given vertices, :math:`K` the given symmedian point of the required triangle :math:`ABC`, and :math:`G` its centroid.

Let the lines through :math:`A` parallel to :math:`BG` and :math:`CG` intersect :math:`BC` at :math:`D` and :math:`E`, respectively, and let :math:`A'` be the midpoint of :math:`BC`. Then

.. math::

   A'B : BD = A'G : GA = A'C : CE = 1 : 2,

so that

.. math::

   BD = CE = BC = a,

which determines the points :math:`D` and :math:`E` directly.

Moreover, by § 558,

.. math::

   \angle DAB = \angle GBA = \angle KBA', \qquad \angle CAE = \angle GCA = \angle KCA'.

Thus the known segments :math:`BD` and :math:`CE` subtend known angles at :math:`A`, so :math:`A` lies on two known circular arcs (locus 7, § 11). Accordingly, the problem may admit two, one, or no solutions.

**586. Theorem.** *The Lemoine point of a triangle is the common point of the lines joining the midpoints of the sides to the midpoints of the corresponding altitudes.*

Vertex :math:`A` and the foot :math:`P` of the symmedian :math:`AP` harmonically separate the symmedian point :math:`K` from the pole :math:`D` of :math:`BC` with respect to the circumcircle :math:`(O)` of :math:`\triangle ABC` (§ 582). Hence :math:`A'(APKD) = -1`, where :math:`A'` is the midpoint of :math:`BC`. Since the altitude :math:`AA_h` is parallel to :math:`A'D`, the line :math:`A'K` bisects :math:`AA_h` (§ 351). The same holds for the other two altitudes.

**587. Theorem.** *The isotomic conjugate of the orthocenter of a triangle is the Lemoine point of its anticomplementary triangle.*

The altitude :math:`A'D'` of the anticomplementary triangle :math:`A'B'C'` of :math:`\triangle ABC` intersects :math:`BC` at the isotomic point :math:`P` of the foot :math:`D` of altitude :math:`AD` of :math:`\triangle ABC`, and :math:`P` is the midpoint of :math:`A'D'`. At the same time, :math:`A` is the midpoint of :math:`B'C'`. Therefore, in :math:`\triangle ABC`, :math:`AP` is the isotomic cevian of :math:`AD`, while in :math:`\triangle A'B'C'`, :math:`AP` joins the midpoint :math:`A` of side :math:`B'C'` to the midpoint :math:`P` of altitude :math:`A'D'`. The same reasoning applies to :math:`BQ` and :math:`CR`, proving the theorem (§ 586).

.. rubric:: EXERCISES

1. Let :math:`DEF` be the orthic triangle of :math:`\triangle ABC`. Prove that the symmedian points of triangles :math:`AEF, BFD, CDE` lie on the medians of :math:`\triangle ABC`.

2. Given :math:`\triangle ABC`, prove that there exist three other triangles :math:`A'BC, B'CA, C'AB`, each sharing one side and the Lemoine point :math:`K` with :math:`\triangle ABC`, and prove that the lines :math:`AA', BB', CC'` are concurrent.

3. Prove that the perpendicular distances from the vertices of a triangle to its Lemoine axis are proportional to the squares of the corresponding altitudes.

4. Construct a triangle given, in position, the orthogonal projections of its Lemoine point onto the three sides.

5. Construct a triangle given, in position, one vertex, the centroid, and the symmedian point.

6. Construct :math:`\triangle ABC` given, in position, the extended side lines :math:`AB` and :math:`AC` together with the symmedian point :math:`K`.

7. Prove that the sides of the pedal triangle of the symmedian point of a triangle are proportional to the medians of the original triangle, and that the angles of this pedal triangle equal the angles between those medians.

8. Draw perpendiculars to the medians of a triangle through its respective vertices. Prove that the symmedian point of the triangle bounded by these three lines coincides with the centroid of the given triangle.

9. Through vertices :math:`B` and :math:`C` of :math:`\triangle ABC`, draw parallels to the tangent to the circumcircle :math:`(O)` at :math:`A`, intersecting :math:`AC` and :math:`AB` at :math:`A'` and :math:`A''`, respectively, and let :math:`A'A''` meet :math:`BC` at :math:`U`. Prove that :math:`AU` and its analogues :math:`BV, CW` are concurrent.

10. Erect squares externally on each of the three sides of a triangle. Prove that the lines connecting the vertices of the triangle formed by the extended outer sides of these three squares to the corresponding vertices of the base triangle concur in a single point (which coincides with the Lemoine point of the base triangle).

.. rubric:: c. THE LEMOINE CIRCLES

**588. Theorem.** *The three lines through the Lemoine point of a triangle parallel to its sides cut those sides in six concyclic points.*

Let the three parallels :math:`EKF'`, :math:`D'KF`, :math:`DKE'` through the symmedian point :math:`K` (Fig. 141) to sides :math:`BC, CA, AB` of :math:`\triangle ABC` intersect those sides at :math:`D, D'`; :math:`E, E'`; and :math:`F, F'`, respectively. Since :math:`AFKE'` is a parallelogram, the segment :math:`E'F` is bisected by the symmedian :math:`AK` and is therefore antiparallel to :math:`BC` (§ 564 b), and consequently antiparallel to :math:`EF'`; hence the four points :math:`E, E', F, F'` are concyclic.

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
