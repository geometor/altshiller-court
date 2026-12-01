:layout: book
:type: section
:order: 11
:title: Section F — The Nine-Point Circle (incl. Feuerbach's Theorem § 215)
:folio: 0122
:page: 103
:folios: 0122, 0123, 0124, 0125, 0126, 0127
:pages: 103–108
:excerpt: Presents two jewels of nineteenth-century synthetic geometry (§§ 206–219): the nine-point circle  (Euler , Brianchon , Poncelet ) and Feuerbach's theorem  (§ 215, Feuerbach 1822 ).
:card_image: hero.svg
:media_style: vector

.. _ch03-properties-of-the-triangle-f-the-nine-point-circle:

Section F — The Nine-Point Circle (incl. Feuerbach's Theorem § 215)
===================================================================

.. rubric:: Chapter III: Properties of the Triangle • Articles §§ 206–219 (Folios 0122–0127, pp. 103–108)

.. picture:: hero.svg
   :alt: Exact symbolic diagram of triangle ABC with circumcircle, Euler line OGNH, nine-point circle, incircle, and Feuerbach tangency point Fe
   :caption: Euler Line O–G–N–H, Nine-Point Circle (N), Incircle (I), and Feuerbach Point X(11)

Presents two jewels of nineteenth-century synthetic geometry (**§§ 206–219**): the :term:`nine-point circle <nine-point-circle>` (:person:`Euler <euler>`, :person:`Brianchon <brianchon>`, :person:`Poncelet <poncelet>`) and :term:`Feuerbach's theorem <feuerbach-theorem>` (**§ 215**, :cite:`Feuerbach 1822 <feuerbach:1822>`).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 206–210 — The Nine-Point Circle**: The three side midpoints :math:`A', B', C'`, the three altitude feet :math:`D, E, F`, and the three Euler points (midpoints of :math:`HA, HB, HC`) lie on a single circle of radius :math:`R/2` centered at :math:`N = X(5)`, the midpoint of :math:`OH`.
* **§§ 211–214 — Homothecy from H and G**: The nine-point circle is homothetic to the circumcircle from :math:`H` with ratio :math:`+\tfrac{1}{2}` (bisecting every segment from :math:`H` to :math:`(O)`) and from :math:`G` with ratio :math:`-\tfrac{1}{2}`.
* **§§ 215–219 — Feuerbach's Theorem (1822)**: The nine-point circle of a triangle is internally tangent to the :term:`incircle <incircle>` at the Feuerbach point :math:`Fe = X(11)` (:math:`NI = \tfrac{1}{2}R - r`) and externally tangent to each of the three excircles (:math:`NI_a = \tfrac{1}{2}R + r_a`).

Constructive & Symbolic Connections
-----------------------------------

Rendered with 100% exact coordinates in the ``euler_feuerbach`` codex hero model on the Heronian :math:`13\text{–}14\text{–}15` triangle, where :math:`Fe = (1, 8)`, :math:`I = (1, 4)`, and :math:`N = (15/16, 49/16)`.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

4. The Euler line of a triangle passes through a vertex of the triangle only if the triangle is either isosceles, or right-angled.
5. The line joining the centroid of a triangle to a point :math:`P` on the circumcircle bisects the line joining the diametric opposite of :math:`P` to the orthocenter.

.. rubric:: F. THE NINE-POINT CIRCLE

**206. Definition.** The midpoints of the segments joining the orthocenter of a triangle to its vertices are called the *Euler points* of the triangle.

The three Euler points determine the *Euler triangle* of the given triangle.

**207. Theorem.** *In a triangle the midpoints of the sides, the feet of the altitudes, and the Euler points lie on the same circle.*

.. FIG. 68 — Triangle ABC in circumcircle (O) with altitudes AHD D', BHE E', CHF F', side midpoints A', B', C', Euler points P, Q, R, nine-point circle (N) through all nine points, Euler segment HO with midpoint N, and rectangle B'C'QR with dashed diagonals QB', RC'

Let :math:`P, Q, R` be the Euler points of the triangle :math:`ABC` (Fig. 68). The segments :math:`QC', RB'` are equal and parallel, for they join the midpoints of the lateral sides of the two triangles :math:`AHB, AHC` having :math:`AH` for common base; moreover, these segments make right angles with the line :math:`B'C'`, for :math:`AH` is perpendicular to :math:`B'C'`. Thus :math:`B'C'QR` is a rectangle; therefore :math:`QB', RC'` are equal and bisect each other, say, in the point :math:`N`. In the same manner it may be shown that :math:`PA'` is equal to :math:`QB'` and has :math:`N` for its midpoint.

Thus :math:`N` is the center of a circle :math:`(N)` passing through :math:`A', B', C', P, Q, R`, and also through the points :math:`D, E, F`, for the diameters :math:`PA', QB', RC'` of :math:`(N)` subtend right angles at these three points, respectively.

**208. Definition.** The circle :math:`(N)` (§ 207) is often referred to as the *nine-point circle*, and the point :math:`N` as the *nine-point center* of the given triangle.

**209. Theorem.** *(a) The radius of the nine-point circle is equal to half the circumradius of the triangle.*

*(b) The nine-point center lies on the Euler line, midway between the circumcenter and the orthocenter.*

We have (§ 195):

.. math::

   OA' = \tfrac{1}{2} AH = AP = PH;

hence :math:`APA'O` and :math:`PHA'O` are parallelograms. From the first it follows that the diameter :math:`PA'` of the circle :math:`(N)` is equal to the circumradius :math:`AO` of :math:`ABC`, and from the second that the diagonal :math:`HO` passes through the midpoint :math:`N` of the diagonal :math:`PA'` and is bisected by :math:`N`.

OTHERWISE. The triangles :math:`ABC, A'B'C'` correspond to each other in the homothecy :math:`(G, -2)` (§ 98); hence the circumradius of :math:`ABC` is equal to twice that of :math:`A'B'C'` and the circumcenters :math:`O, N` of :math:`ABC, A'B'C'` lie on opposite sides of :math:`G`. Thus :math:`OG : GN = 2`. Now (§ 201) :math:`2 OG = GH`; hence :math:`ON = NH`.

**210. Remark.** The two pairs of points :math:`O` and :math:`N`, :math:`G` and :math:`H` separate each other harmonically.

Indeed, the points :math:`N, O` divide the segment :math:`HG` internally and externally in the ratio :math:`2 : 1`.

Consequently, the nine-point circle :math:`(N)` corresponds to the circumcircle :math:`(O)` in the homothecy :math:`(H, 2 : 1)`, as well as in the homothecy :math:`(G, -2 : 1)`.

**211. Theorem.** *The circumcenter of the tangential triangle of a given triangle lies on the Euler line of the given triangle.*

The circumcenter :math:`O''` of the tangential triangle :math:`(T)` of :math:`ABC` and the circumcenter :math:`N` of the orthic triangle :math:`DEF` of :math:`ABC` are corresponding points in the homothecy in which :math:`(T)` and :math:`DEF` correspond to each other (§ 191). Now the center of this homothecy lies on the Euler line (§ 205), and so does the point :math:`N` (§ 209 b); hence :math:`O''` also lies on this line.

**212. Corollary.** *Let* :math:`p` *be the inradius of* :math:`DEF`, *and* :math:`R, q`, *the circumradii of the triangles* :math:`ABC, (T)`. *The homothetic ratio of the triangles* :math:`(T), DEF` *is equal to the ratio* :math:`R : P` *of their inradii, and also to the ratio* :math:`q : \tfrac{1}{2} R` *of their circumradii; hence:*

.. math::

   R : p = q : \tfrac{1}{2} R, \quad \text{or} \quad R^2 = 2 pq.

As an exercise, state this result verbally.

**213. Theorem.** *The circumcenter of* :math:`\triangle ABC` *lies on the Euler line of its incircle contact triangle* :math:`XYZ`.

Because :math:`\triangle ABC` is the tangential triangle of :math:`\triangle XYZ`, the result follows immediately from § 211.

*Note.* The same theorem holds for the contact triangles of the three excircles.

**214. Theorem.** *The orthogonal projections* :math:`J, J'` *of the orthocenter* :math:`H` *onto the internal and external bisectors of angle* :math:`A` *lie on the line* :math:`A'N` *joining the midpoint* :math:`A'` *of* :math:`BC` *to the nine-point center* :math:`N`.

.. FIG. 69 — Triangle ABC in circumcircle (O) with midpoint A' of BC, perpendicular OA', altitudes BE, CF meeting at H, circle (AH) on diameter AH passing through A, E, H, F and projections J, J' of H onto the bisectors AJ, AJ', and line J' J N A' perpendicular to EF

Let :math:`J, J'` be the feet of the perpendiculars dropped from :math:`H` onto the bisectors :math:`AJ, AJ'` of :math:`\angle A` (Fig. 69). Both :math:`J` and :math:`J'` lie on the circle :math:`(AH)` with diameter :math:`AH`, where they form the endpoints of the diameter of the circumcircle :math:`(AH)` of :math:`\triangle AEF` perpendicular to :math:`EF` (§ 79). Because the circle on diameter :math:`BC` (center :math:`A'`, § 175) and the nine-point circle (center :math:`N`, § 207) both pass through :math:`E` and :math:`F`, their centers :math:`A'` and :math:`N` lie on the perpendicular bisector :math:`JJ'` of :math:`EF`, proving the claim.

**215. Feuerbach's Theorem.** *The nine-point circle of a triangle is tangent to each of its four tritangent circles.*

In :math:`\triangle ABC` (Fig. 70), the incenter :math:`I` and excenter :math:`I_a` harmonically separate vertex :math:`A` and the trace :math:`U` of the internal bisector :math:`AI` on :math:`BC` (§ 120). Projecting orthogonally onto :math:`BC`, the contact points :math:`X, X_a` of :math:`(I)` and :math:`(I_a)` with :math:`BC` harmonically separate :math:`U` and the foot :math:`D` of altitude :math:`AD` (§ 61).

.. FIG. 70 — Proof of Feuerbach's Theorem: triangle ABC in circumcircle (O) with incircle (I), base points B, D, X, U, A', X_a, C, altitude AD with Euler point P, bisector AIU, circumradius AO, nine-point diameter PA' perpendicular to second tangent UTV, secant A'TK, line PMK, and diameter TM of (I)

The midpoint of :math:`X X_a` coincides with the midpoint :math:`A'` of :math:`BC` (§ 160); therefore (§ 63):

.. math::

   \text{(1)} \qquad A'U \cdot A'D = A'X^2.

Let :math:`T` be the point of contact of the second tangent :math:`UT` from :math:`U` to the incircle :math:`(I)`. The lines :math:`UT, UX = BC` are symmetric with respect to :math:`AU`, and so are the circumdiameter :math:`AO` of :math:`ABC` and the altitude :math:`AD` (§ 73 b); hence :math:`UT` is perpendicular to :math:`AO` and therefore also to the diameter :math:`A'P` of the nine-point circle :math:`(N)` of :math:`ABC`, where :math:`P` is the Euler point of the altitude :math:`AD` (§ 207).

Let :math:`K` be the second point of intersection of :math:`(I)` with :math:`A'T` and :math:`V = (A'P, UT)`. From the two similar right triangles :math:`A'DP, A'VU` we have, using the relation (1):

.. math::

   A'V \cdot A'P = A'D \cdot A'U = A'X^2 = A'T \cdot A'K;

hence the two pairs of points :math:`V, P`; :math:`T, K` are concyclic; thus angle :math:`PKT = TVA'`, i.e., :math:`PK` is perpendicular to :math:`KTA'`, and therefore :math:`K` lies on the nine-point circle :math:`(N)`, since :math:`PA'` is a diameter of :math:`(N)` (§ 207). Moreover, the second point of intersection :math:`M` of :math:`PK` with :math:`(I)` is the diametric opposite of :math:`T` on :math:`(I)`.

The lines :math:`TM, A'VP` are parallel, for both are perpendicular to :math:`UTV`; hence the point :math:`K = (PM, A'T)` is collinear with the midpoints

of the segments :math:`TM, A'P`. Now :math:`TM, A'P` are diameters of the circles :math:`(I), (N)`, respectively, and :math:`K` is a point common to these two circles; hence :math:`(I), (N)` touch each other at the point :math:`K`.

**216. Remark I.** The point :math:`K` is called the *Feuerbach point* of the circle :math:`(I)`.

From the above proof it follows that if :math:`T` is the symmetric of :math:`X` with respect to the bisector :math:`AU`, the foot of the perpendicular from the Euler point :math:`P` upon the line :math:`A'T` is the Feuerbach point of :math:`(I)`.

**217. Remark II.** It may be shown in a similar manner that if :math:`T_a` is the symmetric of :math:`X_a` with respect to :math:`AU`, the foot :math:`K_a` of the perpendicular :math:`PK_a` from :math:`P` upon the line :math:`A'T_a` is the Feuerbach point of the excircle :math:`(I_a)`.

Similarly for the other two excircles.

**218. Problem.** *Construct a triangle, given, in position, the nine-point center* :math:`N` *and one vertex,* :math:`A`, *and the directions of the internal bisector* :math:`t` *and of the altitude* :math:`h` *passing through the given vertex* :math:`A`.

The circumcenter :math:`O` lies on the symmetric :math:`d` of the line :math:`h` with respect to :math:`t` (§ 73 b), and also on the symmetric :math:`h'` of :math:`h` with respect to :math:`N` (§ 209 b); hence :math:`O` is determined, and also :math:`H`, on the line :math:`h`.

If :math:`D'` is the second point of intersection of :math:`AH` with the circle :math:`(O, OA)`, the mediator of :math:`HD'` meets this circle in the other two vertices :math:`B, C` of the required triangle :math:`ABC`.

.. FIG. 71 — Triangle ABC with medial triangle A'B'C', nine-point circle (N), and dashed radii NB', NC'

**219. Problem.** *Construct a triangle given the position of the nine-point center, and one angle, both in magnitude and position.*

Let :math:`ABC` be the required triangle, with the given angle at :math:`A` (Fig. 71). We have:

.. math::

   \angle B'NC' = 2 B'A'C' = 2 A;

hence the angles of the isosceles triangle :math:`NB'C'` are known. Keeping :math:`N` fixed while :math:`B'` varies along the given line :math:`AC` and :math:`\triangle NB'C'` stays similar to itself, the locus of :math:`C'` is a straight line (§ 51), whose intersection with the given line :math:`AB` yields :math:`C'`. Drawing the quadrilateral :math:`AC'NB'` with :math:`\angle C'NB' = 2A` then completes the construction.

.. rubric:: EXERCISES

1. Prove that the medial (complementary) triangle and the Euler triangle of a given triangle are congruent.
2. Prove that :math:`\triangle DB'C'` is congruent to the Euler triangle (Fig. 68).
3. Prove that the median :math:`AA'` bisects the segment :math:`OP` (Fig. 68).
4. Let :math:`P` be the reflection of vertex :math:`A` across side :math:`BC`. Prove that :math:`HP` equals four times the distance from the nine-point center :math:`N` to :math:`BC`.
5. Prove that the square of the length of the tangent from a vertex of :math:`\triangle ABC` to the nine-point circle equals the product of the altitude from that vertex and the distance of the opposite side from the circumcenter.
6. Prove that line :math:`HA'` passes through the diametric opposite of :math:`A` on the circumcircle.
7. Through the vertices of :math:`\triangle ABC`, draw three parallel lines of arbitrary direction and the three lines perpendicular to them through :math:`A, B, C`, forming three rectangles having sides :math:`BC, CA, AB` respectively as diagonals. Prove that the remaining three diagonals of these rectangles are concurrent at a point on the nine-point circle of :math:`\triangle ABC`.
8. Construct :math:`\triangle ABC` given the positions of one vertex, the orthocenter, and the nine-point center.
9. Construct :math:`\triangle ABC` given the positions of two vertices and the nine-point center.
10. Construct :math:`\triangle ABC` given the positions of the circumcenter and one vertex, together with the distances from that vertex to the orthocenter and to the centroid.
11. Construct :math:`\triangle ABC` given the positions of the nine-point circle and the centroid, together with the difference of two angles.
12. Construct :math:`\triangle ABC` given the positions of the nine-point center, one vertex, and the foot of the altitude to a side passing through that vertex.
13. Construct :math:`\triangle ABC` given the positions of the nine-point center, one vertex, and the orthogonal projection of that vertex onto the opposite side.
14. Construct :math:`\triangle ABC` given the positions of the midpoint of the base, the midpoint of one of the circumcircle arcs subtended by the base, and the Euler point corresponding to the vertex opposite the base.
15. Prove that if a variable triangle has a fixed base and constant circumradius, its nine-point circle remains tangent to a fixed circle.
16. Prove that if a variable triangle has a fixed vertex and a fixed nine-point circle, its orthocenter moves along a circle.
17. A variable triangle has fixed orthocenter, fixed base midpoint, and fixed base direction. Determine the locus of its nine-point center.

----

See :ref:`Commentary on Chapter III: Properties of the Triangle <ch03-properties-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
