:layout: book
:type: section
:order: 10
:title: Section E.c — Altitudes: The Euler Line
:folio: 0120
:page: 101
:folios: 0120, 0121
:pages: 101–102
:excerpt: Establishes Leonhard Euler's  1765 discovery (§§ 201–205, Euler 1765 ) that the circumcenter  O, centroid  G, and orthocenter  H of any non-equilateral triangle are collinear on the Euler line .
:card_image: hero.svg
:media_style: vector

.. _ch03-properties-of-the-triangle-e-c-altitudes-c-the-euler-line:

Section E.c — Altitudes: The Euler Line
=======================================

.. rubric:: Chapter III: Properties of the Triangle • Articles §§ 201–205 (Folios 0120–0121, pp. 101–102)

.. picture:: hero.svg
   :alt: Triangle ABC with altitudes AD, BE, CF meeting at orthocenter H, reflection H' on circumcircle, and Euler line OGH
   :caption: Altitudes, Orthocenter H = X(4), Circumcircle Reflection H', and Euler Line O–G–H

Establishes :person:`Leonhard Euler's <euler>` 1765 discovery (**§§ 201–205**, :cite:`Euler 1765 <euler:1765>`) that the :term:`circumcenter <circumcircle>` :math:`O`, :term:`centroid <centroid>` :math:`G`, and :term:`orthocenter <orthocenter>` :math:`H` of any non-equilateral triangle are collinear on the :term:`Euler line <euler-line>`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 201–202 — Homothetic Proof of the Euler Line**: Because :math:`O` is the orthocenter of the complementary triangle :math:`\triangle A'B'C'` and :math:`\mathcal{H}(G, -2)` maps :math:`\triangle A'B'C'` onto :math:`\triangle ABC`, we obtain immediately :math:`AH = 2\,OA'` and :math:`GH = -2\,GO`.
* **§§ 203–205 — Orthocenter–Circumcenter Distance & Reconstruction**: Derives :math:`OH^2 = 9R^2 - (a^2 + b^2 + c^2)` and solves reconstruction problems given subsets of :math:`(O, G, H, A)`.

Constructive & Symbolic Connections
-----------------------------------

Forms the central spine of Kimberling's ETC (`geometor/etc`): :math:`X(2), X(3), X(4), X(5), X(20), X(30)` all lie on the Euler line with exact integer/rational barycentric combinations.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

*median issued from the opposite vertex, and the distance,* :math:`d`, *of that vertex from the orthocenter.*

On the perpendicular to :math:`DUA'` at :math:`A'` lay off :math:`A'O = \tfrac{1}{2} d`, and :math:`O` is the circumcenter of the required triangle :math:`ABC` (§ 193). The point :math:`A` lies on the perpendicular to :math:`DUA'` at :math:`D`. Now the bisector of the angle :math:`A` is also the bisector of the angle :math:`DAO` (§ 73); hence the point :math:`A` lies on a tangent from :math:`O` to the circle :math:`(U, UD)`. Thus :math:`A` may be determined.

The circle :math:`(O, OA)` meets the line :math:`DUA'` in the two vertices :math:`B, C` of :math:`ABC`.

.. rubric:: EXERCISES

1. In the triangle :math:`ABC` show that: :math:`AH^2 + BC^2 = 4 OA^2`.
2. Construct a triangle given, in position, a vertex, the midpoint of the opposite side, and the orthocenter.
3. Construct a triangle given, in position, the circumcircle and the orthocenter, and the length of one side.
4. Construct a triangle given the circumradius, the distance of a vertex from the orthocenter, and the median issued from that vertex.
5. Construct a triangle given the base, the distance of the opposite vertex from the orthocenter, and the radius of the inscribed circle.
6. A variable line of constant length has its extremities on two fixed intersecting lines. Prove that the locus of the orthocenter of the variable triangle formed by the three lines is a circle.
7. The base :math:`BC` and the circumcircle :math:`(O)` of a variable triangle :math:`ABC` are fixed. Find the locus of the orthocenter of the triangle having for vertices the traces on :math:`(O)` of the internal bisectors of the angles of :math:`ABC`.

.. rubric:: c. THE EULER LINE

**201. Theorem.** *In any triangle, the circumcenter* :math:`O`, *centroid* :math:`G`, *and orthocenter* :math:`H` *are collinear, with* :math:`GH = 2 GO`.

Let :math:`Q` denote the intersection of altitude :math:`AD` with the line :math:`OG`. Because :math:`AD \parallel OA'`, triangles :math:`AGQ` and :math:`OGA'` are similar, so:

.. math::

   GQ : OG = AG : GA' = 2 : 1.

Since any other altitude meets :math:`OG` at the unique point :math:`Q` on ray :math:`OG` satisfying :math:`GQ = 2 OG`, :math:`Q` coincides with the orthocenter :math:`H`, giving :math:`GH = 2 GO`.

It should be noticed that we have here a new proof that the altitudes of a triangle meet in a point (§ 173), and also that :math:`AH = 2 OA'` (§ 195).

**202. Definition.** The straight line containing the circumcenter, the orthocenter, and the centroid of a triangle is called the *Euler line* of the triangle.

**203. Theorem.** *We have:*

.. math::

   \begin{aligned}
   OH^2 &= 9 R^2 - (a^2 + b^2 + c^2), \\
   GH^2 &= 4 R^2 - 4(a^2 + b^2 + c^2).
   \end{aligned}

Indeed, we have :math:`OH = 3 OG, GH = 2 OG` (§ 201); hence the formulas (§ 110).

**204. Theorem.** *The sum of the squared distances from the orthocenter* :math:`H` *to the vertices of* :math:`\triangle ABC` *equals* :math:`12 R^2` *minus the sum of the squares of its sides:*

.. math::

   HA^2 + HB^2 + HC^2 = 12 R^2 - (a^2 + b^2 + c^2).

This identity follows directly from §§ 108, 109, and 203.

**205. Theorem.** *The center of homothety of the orthic triangle and the tangential triangle (§ 191) lies on the Euler line of* :math:`\triangle ABC`.

For acute :math:`\triangle ABC`, the circumcenter :math:`O` and orthocenter :math:`H` (§ 193) are the respective incenters of the tangential triangle :math:`(T)` and the orthic triangle :math:`DEF`, hence corresponding points of the two homothetic figures; therefore :math:`O`, :math:`H`, and the homothetic center are collinear. If :math:`\triangle ABC` is obtuse, :math:`O` and :math:`H` are corresponding excenters of :math:`(T)` and :math:`DEF`.

.. rubric:: EXERCISES

1. Construct :math:`\triangle ABC` given the positions of :math:`O` and :math:`A` together with the lengths :math:`HA` and :math:`GA`.
2. Construct :math:`\triangle ABC` given the positions of its circumcircle and centroid :math:`G` together with the difference of two angles.
3. Two perpendicular chords :math:`AB, CD` of a circle rotate about a fixed point :math:`P`. Prove that the orthocenters of the variable triangles :math:`ABC` and :math:`ABD` trace the same circle, and find the loci of their centroids.

----

See :ref:`Commentary on Chapter III: Properties of the Triangle <ch03-properties-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
