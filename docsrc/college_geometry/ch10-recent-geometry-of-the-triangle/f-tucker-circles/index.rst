:layout: book
:type: section
:order: 9
:title: Section F — Tucker Circles (incl. Taylor Circle § 689)
:folio: 0303
:page: 284
:folios: 0303, 0304, 0305, 0306
:pages: 284–287
:excerpt: Generalizes the circumcircle, first and second Lemoine circles, and three-point pedal circles into the one-parameter family of Tucker circles  (§§ 684–689, Robert Tucker  1883), highlighted by the Taylor  circle (§ 689).
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-f-tucker-circles:

Section F — Tucker Circles (incl. Taylor Circle § 689)
======================================================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 684–689 (Folios 0303–0306, pp. 284–287)

.. picture:: hero.svg
   :alt: Triangle ABC with symmedians meeting at Lemoine point K, parallels through K cutting the sides in six concyclic points on the First Lemoine Circle, and Brocard circle on diameter OK
   :caption: Symmedians, Lemoine Point K = X(6), First Lemoine Six-Point Circle, and Brocard Circle

Generalizes the circumcircle, first and second Lemoine circles, and three-point pedal circles into the one-parameter family of :term:`Tucker circles <tucker-circles>` (**§§ 684–689**, :person:`Robert Tucker <tucker>` 1883), highlighted by the :person:`Taylor <taylor>` circle (**§ 689**).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 684–688 — Six-Point Antiparallel-Parallel Hexagon**: If a triangle homothetic to :math:`\triangle ABC` from the :term:`Lemoine point <lemoine-point>` :math:`K` has its sides extended to meet :math:`BC, CA, AB`, the six resulting intercepts have alternating parallel and equal antiparallel chords and lie on a **Tucker circle** whose center lies on segment :math:`OK`!
* **§ 689 — The Taylor Circle**: The six orthogonal projections of the altitude feet :math:`D, E, F` onto the other two sides of :math:`\triangle ABC` lie on a distinguished Tucker circle discovered by :person:`H. M. Taylor <taylor>` (centered at :math:`X(389)`).

Constructive & Symbolic Connections
-----------------------------------

Provides a continuous affine family parameterized along the Brocard axis :math:`OK` in ``geometor/etc``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

*(Continuation of § 683 from p. 283.)*

- From :math:`\angle BCA = \angle ECD`, the chords :math:`AB` and :math:`DE` are equal; consequently :math:`\triangle UAB \cong \triangle UDE`, giving :math:`AU = UD`.
- Since :math:`\triangle UAB \sim \triangle UAC`, the distances (altitudes) from :math:`U` to :math:`AB` and :math:`AC` stand in the ratio :math:`AB : AC`, so :math:`U` lies on the symmedian from :math:`A` (§ 567). Together with :math:`AU = UD` and § 682, this establishes the theorem.

.. rubric:: EXERCISES

1. Prove that the polar of the circumcenter of a triangle with respect to its second Lemoine circle coincides with the radical axis of the second Lemoine circle and the Brocard circle.
2. Prove that the lines connecting the vertices of a triangle to the corresponding vertices of its first Brocard triangle divide the respective sides of the triangle inversely as the squares of the other two sides.
3. Prove that the Lemoine axis and the Brocard circle are mutually inverse under inversion in the circumcircle of the triangle.
4. Prove that the segments connecting the symmedian point to the vertices of the first Brocard triangle are bisected by the corresponding medians of the given triangle.
5. Prove that the line joining the symmedian point :math:`K` of a triangle to its nine-point center :math:`O'` passes through the center :math:`Z'` of the Brocard circle of the anticomplementary triangle, and satisfies :math:`KO' = O'Z'`.
6. Prove that the circumcenter :math:`O` of :math:`\triangle ABC`, the Lemoine point :math:`K_1` of the medial triangle :math:`A_1 B_1 C_1`, and the circumcenter :math:`Z'` of the anticomplementary triangle :math:`A'B'C'` are collinear with :math:`OK_1 = K_1 Z'`.
7. Prove that the symmedian point and the circumcenter of a triangle serve respectively as the Steiner point and the Tarry point of its first Brocard triangle.
8. Prove that the Simson line of either intersection of the Brocard diameter with the circumcircle is either parallel or perpendicular to the bisector of the angle formed by a side of the triangle and the corresponding side of its first Brocard triangle.

.. rubric:: F. TUCKER CIRCLES

**§ 684. Concyclic Points.** Let :math:`\triangle A'B'C'` be directly homothetic to :math:`\triangle ABC` with the Lemoine point :math:`K` as center of homothety (Fig. 152), and define the six side-intersections:

- :math:`E = B'C' \cap AC`, :math:`F' = B'C' \cap AB`;
- :math:`F = C'A' \cap BA`, :math:`D' = C'A' \cap BC`;
- :math:`D = A'B' \cap CB`, :math:`E' = A'B' \cap CA`.

*Theorem.* The six points :math:`D, E, F, D', E', F'` are concyclic.

- *Proof (start)*: In parallelogram :math:`AE'A'F`, diagonal :math:`E'F` is bisected at :math:`U` by diagonal :math:`AA'`, which lies on the symmedian :math:`AA'K` of :math:`\triangle ABC`; therefore :math:`E'F` is antiparallel to :math:`BC`. Analogously, :math:`F'D` is antiparallel to :math:`AC`, and :math:`D'E` is antiparallel to :math:`AB` *(continues on p. 285)*.

*(Continuation of § 684 from p. 284.)*

- The parallel segments :math:`DD'` and :math:`EF'`, combined with the antiparallels :math:`DF'` (to :math:`AC`) and :math:`D'E` (to :math:`AB`), form an isosceles trapezoid; hence :math:`D, D', E, F'` are concyclic.
- Symmetrically, :math:`E, E', F, D'` lie on a circle, and :math:`F, F', D, E'` lie on a circle.
- *Diagram*: **Fig. 152** depicts :math:`\triangle ABC`, the homothetic triangle :math:`\triangle A'B'C'` centered at :math:`K`, the six points :math:`D, D', E, E', F, F'`, midpoint :math:`U` of :math:`AA'` and :math:`E'F`, circumcenters :math:`O` (of :math:`ABC`) and :math:`O'` (of :math:`A'B'C'`), and midpoint :math:`T` of :math:`OO'` on line :math:`OK`.
- *Uniqueness of the circle*: These three circles cannot be pairwise distinct; otherwise their pairwise radical axes would be the lines :math:`ED'`, :math:`FE'`, and :math:`DF'`, which form a triangle instead of concurring as required for three distinct circles (§ 425). Thus at least two circles coincide, forcing all three to merge into a single circle passing through all six points.

**§ 685. Definition.** The six-point circle of § 684 is called a *Tucker circle* of :math:`\triangle ABC`.

- Since the homothetic ratio of :math:`\triangle ABC` and :math:`\triangle A'B'C'` is arbitrary, :math:`\triangle ABC` admits infinitely many Tucker circles.
- Selecting any point :math:`A'` on the symmedian :math:`AK` fixes the homothetic ratio and determines a unique Tucker circle.
- *Limiting/special cases*:
  - Taking :math:`A' = A` yields the circumcircle of :math:`\triangle ABC`.
  - Taking :math:`A' = K` (so that the lines :math:`D'F, \ldots` pass through :math:`K`) yields the first Lemoine circle of :math:`\triangle ABC`.

**§ 686. Theorem.** *The centers of all Tucker circles of a triangle lie on its Brocard diameter.*

- *Proof (start)*: In Fig. 152, the circumradius :math:`O'A'` of :math:`\triangle A'B'C'` is parallel to the circumradius :math:`OA` of :math:`\triangle ABC`, and :math:`O'` lies on line :math:`KO` (§ 47).
- Therefore, the line :math:`UT` through the midpoint :math:`U` of :math:`AA'` parallel to :math:`OA` meets :math:`OO'` at its midpoint :math:`T`.
- Now :math:`OA` is perpendicular to *(continues on p. 286)*.

*(Continuation of § 686 from p. 285.)*

- :math:`E'F` (§§ 185, 188); therefore :math:`UT` is the perpendicular bisector (mediator) of chord :math:`E'F` of the Tucker circle. By symmetry, the mediators of chords :math:`DF'` and :math:`D'E` also pass through :math:`T`. Consequently :math:`T`, which lies on :math:`OK`, is the center of the Tucker circle.

**§ 687. Theorem.** *The center* :math:`T` *of a Tucker circle (§ 686) is the incenter of the triangle* :math:`A''B''C''` *bounded by the extended lines* :math:`E'F, F'D, D'E`.

- *Proof*: Because the segments :math:`E'F, F'D, D'E` are equal (cited as § 682 in the source), these three chords of the Tucker circle are equidistant from its center :math:`T`, establishing the claim.

**§ 688. Theorem.** *The triangle* :math:`A''B''C''` *(§ 687) is homothetic to the tangential triangle* :math:`(Q)` *of* :math:`\triangle ABC`, *with the Lemoine point* :math:`K` *of* :math:`\triangle ABC` *as homothetic center.*

- *Proof*: Since the antiparallels :math:`D'E` (to :math:`AB`) and :math:`DF'` (to :math:`AC`) have equal length, their intersection—vertex :math:`A''` of :math:`\triangle A''B''C''`—lies on the symmedian :math:`AK` (§ 569), and likewise :math:`B'', C''` lie on :math:`BK, CK`. Furthermore, lines :math:`D'E, E'F, F'D` are parallel to the sides of the tangential triangle :math:`(Q)`, whose vertices also lie on the symmedians of :math:`\triangle ABC` (§ 560). Hence :math:`\triangle A''B''C''` and :math:`(Q)` are homothetic from :math:`K`.

**§ 689. Theorem.** *The six orthogonal projections of the vertices of the orthic triangle onto the sides of the given triangle are concyclic.*

- *Diagram*: **Fig. 153** illustrates :math:`\triangle ABC` with orthocenter :math:`H`, orthic triangle :math:`DEF`, the six projections :math:`X, X'` on :math:`BC`, :math:`Y', Y` on :math:`CA`, :math:`Z, Z'` on :math:`AB`, and the enclosing triangle :math:`A'B'C'` formed by the extended lines :math:`XY', YZ', ZX'`.
- *Proof (start)*: Let :math:`H` be the orthocenter and :math:`DEF` the orthic triangle of :math:`\triangle ABC` (Fig. 153). Let:
  - :math:`X, X'` be the feet of the perpendiculars from :math:`E, F` to :math:`BC`;
  - :math:`Y', Y` be the feet of the perpendiculars from :math:`D, F` to :math:`CA`;
  - :math:`Z, Z'` be the feet of the perpendiculars from :math:`D, E` to :math:`AB`.
- In :math:`\triangle AEF`, line :math:`YZ'` joins the feet of the altitudes :math:`EZ'`, *(continues on p. 287)*.

*(Continuation of § 689 from p. 286.)*

- :math:`FY`; consequently :math:`YZ'` is antiparallel to :math:`EF`, and because :math:`EF` is antiparallel to :math:`BC`, it follows that :math:`YZ' \parallel BC`. By symmetry, :math:`ZX' \parallel CA` and :math:`XY' \parallel AB`; hence the extensions of :math:`YZ', ZX', XY'` form a triangle :math:`A'B'C'` homothetic to :math:`\triangle ABC`.
- Line :math:`AA'` bisects :math:`Y'Z` since both are diagonals of parallelogram :math:`AZA'Y'`. From the similarity :math:`\triangle DY'Z \sim \triangle HEF`, :math:`Y'Z \parallel EF`, making :math:`Y'Z` antiparallel to :math:`BC`; therefore :math:`AA'` is a symmedian of :math:`\triangle ABC`, and similarly so are :math:`BB'` and :math:`CC'`.
- Hence the homothetic center of :math:`\triangle ABC` and :math:`\triangle A'B'C'` is the symmedian point :math:`K`, and by § 684 the six points :math:`X, X', Y, Y', Z, Z'` are concyclic.

**§ 690. Definition.** The circle of § 689 is called the *Taylor circle* of :math:`\triangle ABC`.

- The proof above shows that the Taylor circle is a member of the Tucker family of circles.

.. rubric:: G. THE ORTHOPOLE

**§ 691. Theorem.** *The perpendiculars dropped onto the sides of* :math:`\triangle ABC` *from the orthogonal projections of the opposite vertices onto a given line* :math:`m` *are concurrent.*

- *Proof*: Let :math:`A', B', C'` (Fig. 154) be the orthogonal projections of :math:`A, B, C` onto line :math:`m`, and let :math:`A'A'', B'B'', C'C''` be the perpendiculars from :math:`A', B', C'` to :math:`BC, CA, AB`, respectively.
- Let :math:`B'B''` and :math:`C'C''` meet :math:`A'A''` at :math:`M` and :math:`N`, and let :math:`AA'` intersect :math:`BC` at :math:`K`.
- Since the pairs :math:`(\triangle KAC, \triangle A'B'M)` and :math:`(\triangle KAB, \triangle A'C'N)` have mutually perpendicular sides, they are similar and satisfy

  .. math::

     A'M : A'B' = CK : AK, \qquad A'C' : A'N = AK : BK.

- Because :math:`AA' \parallel BB' \parallel CC'`,

  .. math::

     A'B' : A'C' = BK : CK.

- Multiplying these three ratios yields :math:`A'M = A'N`, so :math:`N` coincides with :math:`M`, establishing concurrency.

**§ 692. Definition.** The concurrency point :math:`M` (§ 691) is the *orthopole* of line :math:`m` with respect to (or for) :math:`\triangle ABC`.

**§ 693. Remark.** The orthopoles of two parallel lines lie on a common perpendicular to those two lines, and the distance between the two orthopoles equals the perpendicular distance between the two parallel lines.

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
