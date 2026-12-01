:layout: book
:type: section
:order: 4
:title: Section B.c — Lemoine Geometry: The Lemoine Circles
:folio: 0276
:page: 257
:folios: 0276, 0277, 0278, 0279
:pages: 257–260
:excerpt: Constructs the two remarkable six-point circles discovered by Émile Lemoine  in 1873 (§§ 588–596, Lemoine 1873 ): the first and second (cosine) Lemoine circles .
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-b-c-lemoine-geometry-c-the-lemoine-circles:

Section B.c — Lemoine Geometry: The Lemoine Circles
===================================================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 588–596 (Folios 0276–0279, pp. 257–260)

.. picture:: hero.svg
   :alt: Triangle ABC with symmedians meeting at Lemoine point K, parallels through K cutting the sides in six concyclic points on the First Lemoine Circle, and Brocard circle on diameter OK
   :caption: Symmedians, Lemoine Point K = X(6), First Lemoine Six-Point Circle, and Brocard Circle

Constructs the two remarkable six-point circles discovered by :person:`Émile Lemoine <lemoine>` in 1873 (**§§ 588–596**, :cite:`Lemoine 1873 <lemoine:1873>`): the first and second (cosine) :term:`Lemoine circles <lemoine-circles>`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 588–592 — The First Lemoine Circle**: Straight lines drawn through the :term:`Lemoine point <lemoine-point>` :math:`K` parallel to the three sides :math:`BC, CA, AB` intersect the sidelines in **six concyclic points** whose circle is centered at the midpoint :math:`X(182)` of segment :math:`OK`!
* **§§ 593–596 — The Second Lemoine (Cosine) Circle**: Antiparallels to the three sides drawn through :math:`K` are bisected at :math:`K` and all have equal length, so their six endpoints lie on a circle centered at :math:`K` itself whose chord intercepts are proportional to :math:`\cos A, \cos B, \cos C`.

Constructive & Symbolic Connections
-----------------------------------

Both the First Lemoine Circle and Brocard Circle appear in exact symbolic precision in the ``lemoine_symmedian`` hero diagram; both belong to the Tucker circle family (§ 684).

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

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

By the same reasoning, each of the quadruples :math:`F, F', D, D'` and :math:`D, D', E, E'` is concyclic. If the resulting three circles were distinct, their radical axes :math:`DD' = BC`, :math:`EE' = CA`, and :math:`FF' = AB` would have to be concurrent (§ 425), which is manifestly false. On the other hand, if any two of these circles coincide, the third evidently coincides with them as well. Consequently, all six points :math:`D, D', E, E', F, F'` lie on a single circle.

**589. Definitions.** The circle passing through these six points (§ 588) is called the *first Lemoine circle* of the triangle.

The three parallels through :math:`K` considered above are often called the *Lemoine parallels*.

**590. Theorem.** *The center of the first Lemoine circle of a triangle is the midpoint of the segment joining the circumcenter and the Lemoine point.*

Let :math:`O` be the circumcenter of :math:`\triangle ABC` (Fig. 141), :math:`L` the midpoint of :math:`OK`, and :math:`M` the common midpoint of :math:`AK` and :math:`E'F`. Because :math:`ML` joins the midpoints of two sides of :math:`\triangle KOA`, it is parallel to the third side :math:`OA`. Now the circumradius :math:`OA` is perpendicular to :math:`E'F`, since :math:`E'F` is antiparallel to :math:`BC` (§§ 185, 188, 588); hence :math:`ML` is the perpendicular bisector (mediator) of :math:`E'F`. By the same argument, the perpendicular bisectors of :math:`DF'` and :math:`D'E` pass through :math:`L`, proving the theorem.

**591. Remark.** *The triangles :math:`DEF` and :math:`D'E'F'` are congruent.*

Indeed, in the first Lemoine circle (Fig. 141),

.. math::

   \angle FDE = \angle FF'E = B, \qquad \angle DEF = \angle DD'F = C,

so :math:`\triangle DEF` is similar to :math:`\triangle ABC`, and similarly :math:`\triangle F'D'E'` is similar to :math:`\triangle ABC`. Being similar triangles inscribed in the same circle, :math:`\triangle DEF` and :math:`\triangle F'D'E'` are congruent.

**592. Theorem.** *The segments intercepted on the sides of a triangle by its first Lemoine circle are proportional to the cubes of the respective side lengths.*

Let :math:`AA_h` and :math:`KX` denote the perpendiculars from :math:`A` and :math:`K` onto :math:`BC` (Fig. 141). From the similar triangles :math:`\triangle ABC` and :math:`\triangle KDD'`,

.. math::

   DD' : KX = BC : AA_h = BC^2 : 2S,

where :math:`S` is the area of :math:`\triangle ABC`. Since :math:`KX` and its two analogues are proportional to the corresponding sides of :math:`\triangle ABC` (§ 574), the theorem follows.

**593. Theorem.** *The three antiparallels to the sides of a triangle drawn through its Lemoine point cut out, on the respective pairs of non-corresponding sides, six points lying on a circle whose center is the Lemoine point.*

The three antiparallels are equal in length (§ 570) and are bisected by the symmedian point :math:`K` (§ 564). Hence :math:`K` is equidistant from all six endpoints of these antiparallels and is therefore the center of a circle passing through the six points (Fig. 142).

**594. Definitions.** The three antiparallels introduced in § 593 are often called the *Lemoine antiparallels*.

The circle passing through their six endpoints is called the *second Lemoine circle*, or the *cosine circle*, of the triangle; the latter name is suggested by the next theorem.

**595. Theorem.** *The chords intercepted on the sides of a triangle by its second Lemoine circle are proportional to the cosines of the respective opposite angles of the triangle.*

Let the three antiparallels :math:`EKF'`, :math:`D'KF`, :math:`DKE'` (Fig. 142) through the symmedian point :math:`K` to sides :math:`BC, CA, AB` of :math:`\triangle ABC` intersect those sides at :math:`D, D'`; :math:`E, E'`; and :math:`F, F'`, respectively. Since the antiparallel :math:`DE'` is a diameter of the circle :math:`(K)` (§ 593), the right triangle :math:`D'DE'` yields

.. math::

   DD' = DE' \cos D'DE' = DE' \cos A.

In the same way,

.. math::

   EE' = EF' \cos B, \qquad FF' = FD' \cos C.

Because :math:`DE' = EF' = FD'` (§ 593), the theorem follows.

**596. Theorem.** *The first Lemoine circle bisects the second Lemoine circle.*

Through the symmedian point :math:`K` of :math:`\triangle ABC`, draw the parallel :math:`B'C'` and the antiparallel :math:`B''C''` to :math:`BC` within angle :math:`A`. Because the four points :math:`B', C', B'', C''` are concyclic,

.. math::

   KB' \cdot KC' = KB'' \cdot KC'',

which means that :math:`K` lies on the radical axis of the two Lemoine circles. Since :math:`K` is the center of the second Lemoine circle, the theorem is established.

.. rubric:: EXERCISES

1. Prove that the segments :math:`E'F, F'D, D'E` (Fig. 141) are equal in length.

2. Prove that the extended lines :math:`E'F, F'D, D'E` (Fig. 141) form a triangle whose incircle is concentric with the first Lemoine circle of :math:`\triangle ABC` and equal to the nine-point circle of :math:`\triangle ABC`.

3. Prove that the sum of the areas of triangles :math:`AE'F, BF'D, CD'E` (Fig. 141) equals the area of :math:`\triangle DEF`.

4. Prove that the lines :math:`E'F, F'D, D'E` intersect :math:`BC, CA, AB`, respectively (Fig. 141), on the radical axis of the circumcircle and the first Lemoine circle of :math:`\triangle ABC`.

5. Prove that the radical axis of the first Lemoine circle and the nine-point circle of a triangle passes through the points where the Lemoine parallels meet the corresponding sides of the orthic triangle.

6. Prove that the radical axis of the second Lemoine circle and the nine-point circle of a triangle passes through the points where the Lemoine antiparallels meet the corresponding sides of the medial triangle.

.. rubric:: C. THE APOLLONIAN CIRCLES

**597. Definition.** Let the internal and external bisectors of angles :math:`A, B, C` of :math:`\triangle ABC` intersect the opposite sides :math:`BC, CA, AB` at :math:`U, U'`; :math:`V, V'`; and :math:`W, W'`, respectively. The circles drawn on diameters :math:`UU', VV', WW'` are called the *Apollonian circles*, or the *circles of Apollonius*, of :math:`\triangle ABC` (Fig. 143).

**598. Theorem.** *Each Apollonian circle passes through the corresponding vertex of the triangle.*

The circle :math:`(L)` having diameter :math:`UU'` is the locus of points whose distances to :math:`B` and :math:`C` stand in the ratio (locus 11, § 11)

.. math::

   BU : CU = BU' : CU'.

Since :math:`AB : AC = BU : CU`, vertex :math:`A` belongs to this locus. The same argument applies to the other two Apollonian circles :math:`(M)` and :math:`(N)`.

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
