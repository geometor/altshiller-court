:layout: book
:type: section
:order: 8
:title: Section E.a — Altitudes: The Orthocenter
:folio: 0113
:page: 94
:folios: 0113, 0114, 0115, 0116
:pages: 94–97
:excerpt: Proves the concurrency of the three altitudes of triangle ABC at the orthocenter  H = X(4) (§§ 175–182) by embedding triangle ABC as the complementary triangle of its anticomplementary triangle .
:card_image: hero.svg
:media_style: vector

.. _ch03-properties-of-the-triangle-e-a-altitudes-a-the-orthocenter:

Section E.a — Altitudes: The Orthocenter
========================================

.. rubric:: Chapter III: Properties of the Triangle • Articles §§ 175–182 (Folios 0113–0116, pp. 94–97)

.. picture:: hero.svg
   :alt: Triangle ABC with altitudes AD, BE, CF meeting at orthocenter H, reflection H' on circumcircle, and Euler line OGH
   :caption: Altitudes, Orthocenter H = X(4), Circumcircle Reflection H', and Euler Line O–G–H

Proves the concurrency of the three altitudes of :math:`\triangle ABC` at the :term:`orthocenter <orthocenter>` :math:`H = X(4)` (**§§ 175–182**) by embedding :math:`\triangle ABC` as the complementary triangle of its :term:`anticomplementary triangle <anticomplementary-triangle>`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§ 175 — Concurrency via Anticomplementary Mediators**: Parallels through :math:`A, B, C` to the opposite sides form a triangle whose perpendicular bisectors (:term:`mediators <mediator>`) are precisely the altitudes of :math:`\triangle ABC`, proving concurrency in one synthetic step.
* **§§ 176–179 — Circumcircle Reflections of the Orthocenter**: The reflection of :math:`H` across any side :math:`BC`—and across the midpoint :math:`A'` of :math:`BC`—lies directly on the :term:`circumcircle <circumcircle>` :math:`(O)`!
* **§§ 180–182 — Equal-Chord & Power Identities**: Establishes :math:`HA \cdot HD = HB \cdot HE = HC \cdot HF` and shows that the circumcircles of :math:`\triangle HBC, \triangle HCA, \triangle HAB` all have radius :math:`R` equal to that of :math:`(ABC)`.

Constructive & Symbolic Connections
-----------------------------------

In ``geometor/model``, :math:`H = X(4)` is constructed over :math:`\mathbb{Q}(A, B, C)` by pure linear intersection of two perpendiculars without any square-root extension.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: E. ALTITUDES

.. rubric:: a. THE ORTHOCENTER

**175. Theorem.** *The three altitudes of a triangle are concurrent.*

Let :math:`H` be the point of intersection of the altitudes :math:`BE, CF` of the triangle :math:`ABC` (Fig. 65), and let the line :math:`AH` meet :math:`BC` in :math:`D`. The points :math:`E, F` lie on the circle having :math:`BC` for diameter, and in the cyclic quadrilateral :math:`BCEF` we have angle :math:`FCB = FEB`. Similarly, in the cyclic quadrilateral :math:`AEHF`, we have angle :math:`FEH = FAH`; therefore:

.. math::

   \angle BAD = FAH = FEH = FEB = FCB.

.. FIG. 65 — Triangle ABC inscribed in circumcircle (O) with altitudes AD, BE, CF concurrent at orthocenter H, orthic triangle DEF, altitude extensions meeting the circumcircle at D', E', F', triangle D'E'F', and radius AO

Thus the two triangles :math:`ABD, BCF` have the angle :math:`B` in common and two other angles equal; hence:

.. math::

   \angle ADB = BFC = 90^\circ,

i.e., :math:`AHD` is the third altitude of the triangle :math:`ABC`.

**176. Definition.** The common point of the three altitudes is called the *orthocenter* of the triangle. It will usually be denoted by the letter :math:`H`.

**177. Theorem.** *In a given triangle the three products of the segments into which the orthocenter divides the altitudes are equal.*

Indeed, in the two similar triangles :math:`BHF, CHE` we have (Fig. 65):

.. math::

   HF : HE = BH : CH, \quad \text{or} \quad CH \cdot HF = BH \cdot HE,

and we may prove, in the same way, that :math:`BH \cdot HE = AH \cdot HD`.

OTHERWISE. In the circle :math:`BCEF` (Fig. 65) we have:

.. math::

   BH \cdot HE = CH \cdot HF.

**178. Theorem.** *The segment of the altitude extended between the orthocenter and the second point of intersection with the circumcircle is bisected by the corresponding side of the triangle.*

Angle :math:`BD'D = C` (Fig. 65), for they intercept the same arc :math:`AB` on the circumcircle, and angle :math:`BHD = C`, because the sides of the two angles are respectively perpendicular; hence the triangle :math:`BHD'` is isosceles, and since :math:`BD` is perpendicular to :math:`HD'`, we have :math:`HD = DD'`.

**179. Corollary.** *The product of the segments into which a side of a triangle is divided by the foot of the altitude is equal to this altitude multiplied by the distance of the side from the orthocenter.*

Indeed, in the circumcircle of :math:`ABC` (Fig. 65) we have :math:`DB \cdot DC = DA \cdot DD'`, and :math:`DD' = DH` (§ 178).

**180. Theorem.** *The circumcircle of the triangle formed by two vertices and the orthocenter of a given triangle is equal to the circumcircle of the given triangle.*

The two triangles :math:`HBC, D'BC` (Fig. 65) are congruent (§ 178), and the circumcircle of :math:`D'BC` coincides with the circumcircle of :math:`ABC`; hence the proposition.

**181. Theorem.** *Any three equal circles having for centers the vertices of a given triangle cut the respective sides of the medial triangle in six points equidistant from the orthocenter of the given triangle.*

.. FIG. 66 — Triangle ABC with medial triangle A'B'C', altitude AD crossing B'C' at P through orthocenter H, and circle (H) passing through six intersections U, U', V, V', W, W' on the extended sides of A'B'C'

Let :math:`U, U'`; :math:`V, V'`; :math:`W, W'` be the points of intersection of the sides :math:`B'C', C'A', A'B'` of the medial triangle :math:`A'B'C'` of the triangle :math:`ABC` with the three circles, of equal radii, having for centers the vertices :math:`A, B, C` (Fig. 66).

If :math:`H` is the orthocenter of :math:`ABC` and :math:`P` the trace of the altitude :math:`AD` on the side :math:`B'C'`, we have:

.. math::

   PU^2 = PU'^2 = AU^2 - AP^2 = HU^2 - HP^2;

hence:

.. math::

   \begin{aligned}
   AU^2 - HU^2 &= AP^2 - HP^2 = (AP + PH)(AP - PH) \\
               &= AH(PD - PH) = AH \cdot HD,
   \end{aligned}

or:

.. math::

   HU^2 = AU^2 - AH \cdot HD.

Now, by assumption:

.. math::

   AU = BV = CW;

hence (§ 177):

.. math::

   HU = HV = HW.

**182. Problem.** *Construct a triangle, given its altitudes* :math:`(h_a, h_b, h_c)`.

We have:

.. math::

   a h_a = b h_b = c h_c \; (= 2S).

Dividing by :math:`h_a h_b`, we obtain:

.. math::

   a : h_b = b : h_a = c : m,

where :math:`m = h_a h_b : h_c` and is therefore readily constructed as a fourth proportional to the three given altitudes.

The required triangle is thus similar to the triangle :math:`DEF` in which :math:`EF = h_b`, :math:`FD = h_a`, and :math:`DE = m`. On the altitude :math:`DK` of this triangle lay off :math:`DL = h_a`. The parallel through :math:`L` to :math:`EF` meets :math:`DE, DF` in the vertices :math:`B, C` of the required triangle :math:`ABC`, whose third vertex :math:`A` coincides with :math:`D`.

The solution of the proposed problem depends upon the construction of the triangle :math:`DEF`, so that we must have:

.. math::

   h_a + h_b > m > h_a - h_b,

or, replacing :math:`m` by its value and dividing by :math:`h_a h_b`:

.. math::

   \left(\frac{1}{h_b} + \frac{1}{h_a}\right) > \frac{1}{h_c} > \left(\frac{1}{h_b} - \frac{1}{h_a}\right).

.. rubric:: EXERCISES

1. Prove that the circumcenter of a triangle is the orthocenter of its medial triangle.
2. Construct a triangle, given, in position, the orthocenter and a vertex, and the directions of the sides passing through that vertex.
3. Construct a triangle, given, in position, the orthocenter and two vertices.

4. Construct :math:`\triangle ABC` given the positions of the feet of the altitudes to the two lateral sides and the line carrying the base.
5. Let :math:`p, q, r` denote the distances from a point inside :math:`\triangle ABC` to its sides. Prove that:

   .. math::

      (p : h_a) + (q : h_b) + (r : h_c) = 1.

   Determine how the relation must be modified when the point lies outside the triangle.
6. Prove that the three perpendiculars erected to the sides of a triangle at the isotomic conjugates of the altitude feet are concurrent.
7. Prove that the altitudes of a triangle can form the sides of a second triangle if and only if the reciprocal of one side of the given triangle is less than the sum and greater than the difference of the reciprocals of the other two sides.
8. Let the perpendicular at orthocenter :math:`H` to altitude :math:`HC` of :math:`\triangle ABC` meet the circumcircle of :math:`\triangle HBC` at :math:`P`. Prove that :math:`ABPH` is a parallelogram.

Construct a triangle, given:

9. :math:`h_b, h_c, m_a`.
10. :math:`h_a, m_a, h_b`.
11. Determine the locus of the orthocenter of a variable triangle with fixed base and constant vertical angle.
12. To draw the line joining a given point :math:`M` to the inaccessible intersection of two given lines :math:`p, q`, drop perpendiculars :math:`u, v` from :math:`M` onto :math:`p, q` respectively; the required line is the perpendicular from :math:`M` to the line joining points :math:`(uq)` and :math:`(pv)`. Justify this construction.

.. rubric:: b. THE ORTHIC TRIANGLE

**183. Definition.** The triangle whose vertices are the feet of the three altitudes of a given triangle is called its *orthic triangle*.

**184. Theorem.** *The three corner triangles cut off from* :math:`\triangle ABC` *by the sides of its orthic triangle are similar to* :math:`\triangle ABC`.

In Fig. 65, :math:`\angle B = \angle AEF` since each is supplementary to :math:`\angle FEC` in the cyclic quadrilateral :math:`BCEF`; similarly :math:`\angle AFE = C`. Thus :math:`\triangle AEF \sim \triangle ABC`, and likewise for :math:`\triangle BDF` and :math:`\triangle CDE`.

**185. Definition.** Two opposite sides of a cyclic quadrilateral are called *antiparallel* with respect to its other two sides.

Thus in Fig. 65, :math:`EF` and :math:`BC` are antiparallel with respect to :math:`AB, AC`; similarly :math:`FD` and :math:`AC` are antiparallel with respect to :math:`AB, BC`.

**186. Theorem.** *Each vertex of a triangle bisects the circumcircle arc bounded by the extended altitudes issued from the other two vertices.*

----

See :ref:`Commentary on Chapter III: Properties of the Triangle <ch03-properties-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
