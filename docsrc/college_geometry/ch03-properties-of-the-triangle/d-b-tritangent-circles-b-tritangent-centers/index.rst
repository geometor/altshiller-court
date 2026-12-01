:layout: book
:type: section
:order: 5
:title: Section D.b — Tritangent Circles: Tritangent Centers
:folio: 0092
:page: 73
:folios: 0092, 0093, 0094, 0095, 0096, 0097
:pages: 73–78
:excerpt: Establishes the concurrency of the internal and external angle bisectors at the incenter  I = X(1) and the three excenters I_a, I_b, I_c (§§ 117–130), revealing their orthocentric duality with triangle ABC.
:card_image: hero.svg
:media_style: vector

.. _ch03-properties-of-the-triangle-d-b-tritangent-circles-b-tritangent-centers:

Section D.b — Tritangent Circles: Tritangent Centers
====================================================

.. rubric:: Chapter III: Properties of the Triangle • Articles §§ 117–130 (Folios 0092–0097, pp. 73–78)

.. picture:: hero.svg
   :alt: Triangle ABC with circumcircle, angle bisectors concurring at incenter I, incircle, and contact radii IX, IY, IZ
   :caption: Incircle (I, r), Angle Bisectors, Contact Points X, Y, Z, and Chapple–Euler Relation

Establishes the concurrency of the internal and external angle bisectors at the :term:`incenter <incircle>` :math:`I = X(1)` and the three excenters :math:`I_a, I_b, I_c` (**§§ 117–130**), revealing their orthocentric duality with :math:`\triangle ABC`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 117–121 — Existence of the Four Tritangent Centers**: Three internal bisectors concur at :math:`I`, while each internal bisector concurs with two external bisectors at :math:`I_a, I_b, I_c`, forming an :term:`orthocentric group <orthocentric-quadrilateral>` for which :math:`\triangle ABC` is the :term:`orthic triangle <orthic-triangle>`!
* **§§ 122–126 — Trident (Incenter–Excenter) Lemma**: If the bisector :math:`AII_a` meets the circumcircle at :math:`M`, then :math:`M` is the midpoint of :math:`II_a` and :math:`MB = MC = MI = MI_a`.
* **§§ 127–130 — Circumcircle of the Excentral Triangle**: Shows that the circumcircle of :math:`\triangle I_a I_b I_c` has radius :math:`2R` and is centered at the reflection of :math:`I` across the circumcenter :math:`O` (:math:`X(40)`, the Bevan point).

Constructive & Symbolic Connections
-----------------------------------

Demonstrates in ``geometor/etc`` how the map :math:`\triangle I_a I_b I_c \mapsto \triangle ABC` interchanges excentral/orthic invariants, sending orthocenter to incenter :math:`X(1)` and nine-point circle to circumcircle.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

In :math:`\triangle BFC`, the angle at :math:`C` is smaller than the angle at :math:`B`; consequently :math:`BF < CF`, and hence by (a), :math:`BD < CG < CE`, proving the theorem.

**§ 115. Corollary.** *A triangle having two equal internal angle bisectors is isosceles.*

*Note.* The corresponding statement does not hold for two external angle bisectors.

**Exercises**

1. A variable triangle has one fixed vertex while its opposite side (of variable length) slides along a fixed straight line. Prove that the locus of the orthogonal projections of the fixed vertex onto the angle bisectors of the other two angles is a straight line.
2. Prove that the feet of the perpendiculars from two vertices of a triangle onto the internal (or external) bisector of the third angle, together with the midpoint of the side joining those two vertices, form an isosceles triangle whose equal sides are parallel to the two sides enclosing that bisector.
3. Prove that if the segment connecting the feet of two internal angle bisectors is parallel to the third side, the triangle is isosceles.
4. Prove that the sum of the reciprocals of the three internal angle bisectors of a triangle exceeds the sum of the reciprocals of its three sides.

.. rubric:: b. Tritangent Centers

**§ 116. Theorem.** *The three internal angle bisectors of a triangle concur at a point, the incenter :math:`I` of the triangle.*

**§ 117. Theorem.** *The external bisectors of any two angles of a triangle meet on the internal bisector of the third angle.*

**§ 118. Definitions.** The point :math:`I_a` on the internal bisector :math:`AII_a` (Fig. 50) of :math:`\triangle ABC` is called the *excenter* of the triangle relative to vertex :math:`A` (or simply the excenter of :math:`A`).

Being equidistant from all three sidelines, :math:`I_a` is the center of a circle :math:`(I_a)` tangent to the three sides of :math:`\triangle ABC`, touching the extensions of :math:`AB` and :math:`AC` externally and segment :math:`BC` internally. Accordingly, :math:`(I_a)` and :math:`I_a` are said to be relative to side :math:`BC`, vertex :math:`A`, or angle :math:`A`.

Analogously, the points :math:`I_b, I_c` and circles :math:`(I_b), (I_c)` are relative to vertices :math:`B, C` or sides :math:`CA, AB` (Fig. 50).

The *inscribed circle* (or *incircle*) :math:`(I)` together with the three *escribed circles* (or *excircles*) :math:`(I_a), (I_b), (I_c)` are collectively called the four *tritangent circles* of :math:`\triangle ABC`,

*(Fig. 50)*

and their centers :math:`I, I_a, I_b, I_c` are the four *tritangent centers* of the triangle.

**§ 119. Corollaries.** The preceding two theorems (§§ 116, 117) imply:

*Corollary I.* *The four tritangent centers of a triangle lie on six lines—namely, the six angle bisectors of the triangle.*

Three of these lines pass through each tritangent center, and each line contains two tritangent centers.

*Corollary II.* *Given the six midpoints of the arcs subtended by the sides of a triangle on its circumcircle, the four tritangent centers can be constructed with a straightedge alone.*

**§ 120. Theorem.** *Any two tritangent centers divide the angle bisector on which they lie harmonically.*

Let :math:`U` be the intersection of the internal bisector :math:`AII_a` with side :math:`BC` (Fig. 51). In :math:`\triangle BAU`, the internal and external bisectors :math:`BI` and :math:`BI_a` of :math:`\angle B` intersect base :math:`AU` at :math:`I` and :math:`I_a`, which therefore divide :math:`AU` harmonically.

The same reasoning applies to every other pair of tritangent centers.

*(Fig. 51)*

**§ 121. Theorem.** *A tritangent center situated on an internal (respectively, external) angle bisector of a triangle divides that bisector segment in the ratio of the sum (respectively, difference) of the two sides enclosing the angle to the side opposite that angle.*

Let :math:`U` and :math:`U'` be the traces of :math:`AI` and :math:`AI_c` on line :math:`BC` (Fig. 51). In :math:`\triangle ABC`:

.. math::

   \begin{aligned}
   BU : CU &= c : b, & BU' : CU' &= c : b, \\
   BU : (BU + CU) &= c : (b + c), & BU' : (CU' - BU') &= c : (b - c), \\
   BU : a &= c : (b + c), & BU' : a &= c : (b - c).
   \end{aligned}

Applying the angle-bisector theorem in :math:`\triangle ABU` and :math:`\triangle ABU'` yields:

.. math::

   AI : IU = c : BU, \qquad AI_c : U'I_c = c : BU'.

Substituting the expressions for :math:`BU` and :math:`BU'` gives:

.. math::

   AI : IU = (b + c) : a, \qquad AI_c : I_cU' = (b - c) : a.

The proof for the remaining bisectors is identical.

**§ 122. Theorem.** *Any two tritangent centers of a triangle form the endpoints of a diameter of a circle passing through the two vertices of the triangle not collinear with those two centers.*

*(Fig. 52)*

(a) Consider the incenter :math:`I` and excenter :math:`I_a`. Since the pairs of angle bisectors :math:`BI \perp BI_a` and :math:`CI \perp CI_a` are orthogonal (Fig. 52), both :math:`B` and :math:`C` lie on the circle with diameter :math:`II_a`.

Moreover, the center of this circle is the intersection of the perpendicular bisector (mediator) of :math:`BC` with line :math:`II_a`. Both lines pass through :math:`K`, the midpoint of the arc :math:`BC` of the circumcircle :math:`(O)` of :math:`\triangle ABC` not containing :math:`A`; thus the center of circle :math:`(II_a)` is :math:`K`.

(b) Consider the two excenters :math:`I_b` and :math:`I_c`. Since :math:`BI_b \perp BI_c` and :math:`CI_b \perp CI_c`, the vertices :math:`B` and :math:`C` lie on the circle with diameter :math:`I_bI_c`.

By the same argument as in (a), the center of circle :math:`(I_bI_c)` is :math:`K'`, the midpoint of the arc :math:`BC` of the circumcircle :math:`(O)` containing :math:`A`.

The points :math:`K, K'` (§ 121) form the endpoints of the diameter of :math:`(O)` perpendicular to :math:`BC`. The diameters :math:`LL'` and :math:`MM'` of :math:`(O)` perpendicular to :math:`AC` and :math:`AB`, respectively, play the same role as :math:`KK'`, completing the proof.

**§ 123. Theorem.** *The four tritangent centers of a triangle lie on six circles that pass through pairs of vertices of the triangle and have as centers the midpoints of the arcs subtended by the corresponding sides on the circumcircle* (Fig. 52).

**§ 124. Corollary.** *Given the six midpoints of the arcs subtended by the sides of a triangle on its circumcircle, the four tritangent centers can be constructed with compass alone.*

**§ 125. Theorem.** *When a variable triangle has a fixed base and a fixed circumcircle, its four tritangent centers trace two fixed circles passing through the two fixed vertices and centered at the endpoints of the circumdiameter perpendicular to the fixed side.*

Indeed, once the circumcircle :math:`(O)` and side :math:`BC` of :math:`\triangle ABC` are fixed, both circles :math:`(II_a)` and :math:`(I_bI_c)` (§ 122) are completely determined independently of vertex :math:`A`.

**§ 126. Theorem.** *The midpoints of the six segments joining the four tritangent centers of a triangle are concyclic, lying on the circumcircle of the triangle* (Fig. 52).

**§ 127. Theorem.** *The product of the distances from a vertex of a triangle to the two tritangent centers collinear with it equals the product of the two sides meeting at that vertex.*

Let side :math:`AB` meet circle :math:`(II_a)` again at :math:`B'`. By power of a point:

.. math::

   AI \cdot AI_a = AB \cdot AB'.

Since lines :math:`AB` and :math:`AC` make equal angles with the diameter :math:`AII_a` of :math:`(II_a)`, symmetry gives :math:`AB' = AC`, whence:

.. math::

   AI \cdot AI_a = AB \cdot AC.

The same argument applies to all other pairs of tritangent centers.

**§ 128. Observation.** The two tritangent centers lying on an internal bisector of a triangle fall on the same side of the vertex, whereas the two tritangent centers on an external bisector fall on opposite sides of the vertex.

**§ 129. Problem.** *Construct a triangle given its base, the internal angle bisector of the opposite angle, and the sum of the two lateral sides* (:math:`a, t_a, b + c = s`).

Since :math:`s` and :math:`a` are known, their ratio :math:`s : a` is known. Divide the given segment :math:`AU = t_a` internally and externally in the ratio :math:`s : a` to obtain :math:`I` and :math:`I_a` (§ 121). In the circle :math:`(II_a)` with diameter :math:`II_a`, draw a chord :math:`BC` of given length :math:`a` passing through :math:`U` (§ 11, locus 8). Then :math:`\triangle ABC` is the desired triangle. The problem admits two solutions.

**§ 130. Problem.** *Construct a triangle given the positions of the three points where its produced internal angle bisectors meet its circumcircle.*

The three given points :math:`K, L, M` (Fig. 52) uniquely fix the circumcircle :math:`(O)` of the required :math:`\triangle ABC` and are the midpoints of the three arcs subtended by the sides of :math:`\triangle ABC` on :math:`(O)`.

Because :math:`L` and :math:`M` are the centers of two circles passing through both :math:`A` and the incenter :math:`I` of :math:`\triangle ABC` (§ 122), their common chord :math:`AIK` is perpendicular to their line of centers :math:`LM`. Hence :math:`A` is the second intersection of :math:`(O)` with the perpendicular dropped from :math:`K` onto :math:`LM`. Similarly, the perpendiculars from :math:`L` to :math:`MK` and from :math:`M` to :math:`KL` intersect :math:`(O)` at the remaining two vertices :math:`B` and :math:`C`.

**Exercises**

1. Prove that an external angle bisector of a triangle is parallel to the chord joining the two points where the circumcircle is met by the external (or by the internal) bisectors of the remaining two angles.
2. Construct a triangle given the three points where its external angle bisectors intersect its circumcircle.

Construct a triangle given, in position:

3. :math:`I_a, I_b, I_c`.
4. :math:`I, I_b, I_c`.
5. :math:`O, I, I_a`.
6. Construct a triangle given its base, the external angle bisector of the opposite angle, and the difference of the other two sides (:math:`a, t_a', b - c`).
7. Construct a triangle given two sides and the distance from their common vertex to the incenter (:math:`b, c, AI`).

.. rubric:: c. Tritangent Radii

**§ 131. Notation.** Unless otherwise specified, the radius of the inscribed circle—or *inradius*—of :math:`\triangle ABC` is denoted by :math:`r`, while the radii of the escribed circles—or *exradii*—relative to vertices :math:`A, B, C` are denoted by :math:`r_a, r_b, r_c`, respectively.

Collectively, these four radii are called the *tritangent radii* of :math:`\triangle ABC`.

**§ 132. Theorem.** *The inradius of a triangle equals its area divided by its semiperimeter.*

Denoting the area of :math:`\triangle ABC` by :math:`S` (Fig. 53):

.. math::

   \begin{aligned}
   S &= \text{area } \triangle ABI + \text{area } \triangle BCI + \text{area } \triangle CAI \\
     &= \tfrac{1}{2} rc + \tfrac{1}{2} ra + \tfrac{1}{2} rb = \tfrac{1}{2} r(a + b + c) = pr.
   \end{aligned}

----

See :ref:`Commentary on Chapter III: Properties of the Triangle <ch03-properties-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
