:layout: book
:type: section
:order: 7
:title: Section D.d — Tritangent Circles: Points of Contact
:folio: 0106
:page: 87
:folios: 0106, 0107, 0108, 0109, 0110, 0111, 0112, 0113
:pages: 87–94
:excerpt: Analyzes the twelve contact points where the incircle  and three excircles touch the sidelines BC, CA, AB (§§ 156–174), expressing every tangent segment cleanly in terms of s, s - a, s - b, s - c.
:card_image: hero.svg
:media_style: vector

.. _ch03-properties-of-the-triangle-d-d-tritangent-circles-d-points-of-contact:

Section D.d — Tritangent Circles: Points of Contact
===================================================

.. rubric:: Chapter III: Properties of the Triangle • Articles §§ 156–174 (Folios 0106–0113, pp. 87–94)

.. picture:: hero.svg
   :alt: Triangle ABC with circumcircle, angle bisectors concurring at incenter I, incircle, and contact radii IX, IY, IZ
   :caption: Incircle (I, r), Angle Bisectors, Contact Points X, Y, Z, and Chapple–Euler Relation

Analyzes the twelve contact points where the :term:`incircle <incircle>` and three excircles touch the sidelines :math:`BC, CA, AB` (**§§ 156–174**), expressing every tangent segment cleanly in terms of :math:`s, s - a, s - b, s - c`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 156–163 — Semiperimeter Tangent Segments**: Incircle contacts cut off segments :math:`s - a, s - b, s - c` from vertices :math:`A, B, C`, whereas the :math:`A`-excircle touches :math:`AB, AC` produced at distance :math:`s` from :math:`A` and touches :math:`BC` at the :term:`isotomic <isotomic-conjugates>` reflection of the incircle contact!
* **§§ 164–170 — Antipodal Incircle–Excircle Property**: If :math:`X` is the contact of :math:`(I)` with :math:`BC` and :math:`X'` its diametrically opposite point on :math:`(I)`, then :math:`A, X', X_a` are collinear—anticipating the :term:`Nagel point <nagel-point>` :math:`X(8)`.
* **§§ 171–174 — Contact Constructions & Heron's Formula**: Applies tangent-segment differences :math:`b - c` and semiperimeter :math:`s` to auxiliary-triangle constructions and :person:`Heron's <heron>` area formula :math:`S = \sqrt{s(s-a)(s-b)(s-c)}`.

Constructive & Symbolic Connections
-----------------------------------

Contact Ceva configurations directly generate Kimberling's :term:`Gergonne point <gergonne-point>` :math:`X(7)` and :term:`Nagel point <nagel-point>` :math:`X(8)` in ``geometor/etc``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: EXERCISES

1. If the inradius of a triangle is equal to half the circumradius, show that the triangle is equilateral.
2. Construct a triangle given the inradius, the circumradius, and the difference of two angles :math:`(r, R, B - C)`. *Hint.* Consider the triangle :math:`AIO`.
3. In a variable triangle having a fixed circumcircle and a fixed incircle the sum of the exradii is constant.
4. Prove the formulas:

   .. math::

      \begin{aligned}
      \text{(a)} &\quad OI^2 + O I_a^2 + O I_b^2 + O I_c^2 = 12 R^2. \\
      \text{(b)} &\quad I I_a^2 + I I_b^2 + I I_c^2 = 8 R(2 R - r). \\
      \text{(c)} &\quad I_a I_b^2 + I_b I_c^2 + I_c I_a^2 = 8 R(4 R + r).
      \end{aligned}

5. If :math:`JJ'` is the diameter of the incircle of a triangle perpendicular to the diameter of that circle passing through the circumcenter :math:`O` of the triangle, show that the perimeter of the triangle :math:`OJJ'` is equal to the circumdiameter of the given triangle.

.. rubric:: d. POINTS OF CONTACT

**156. Notation.** Unless otherwise stated, the points of contact of the four tritangent circles :math:`(I), (I_a), (I_b), (I_c)` of the triangle :math:`ABC` with the side :math:`BC` will be denoted by :math:`X, X_a, X_b, X_c`. The letters :math:`Y` and :math:`Z` will be used for the sides :math:`CA` and :math:`AB`, respectively.

**157. Theorem.** *From any vertex of* :math:`\triangle ABC`, *the tangent segment to the incircle along an adjacent side equals the semiperimeter minus the opposite side length.*

By equal tangents from the vertices (Fig. 59):

.. math::

   AZ = AY, \quad BZ = BX, \quad CX = CY.

Hence:

.. math::

   \begin{aligned}
   AZ + AY &= AB + AC - BZ - CY \\
           &= AB + AC - BX - CX \\
           &= AB + AC - BC = 2p - 2a,
   \end{aligned}

giving:

.. math::

   AZ = AY = p - a,

and analogously:

.. math::

   BZ = BX = p - b, \quad CX = CY = p - c.

**158. Theorem.** *From any vertex of* :math:`\triangle ABC`, *the tangent segment along an adjacent side (produced) to the corresponding excircle equals the semiperimeter* :math:`p`.

.. FIG. 59 — Triangle ABC with sides AB, AC produced to Z_a, Y_a; bisector AIUI_a; dashed incircle radii IX, IY, IZ and contact triangle XYZ; dashed excircle radii I_a X_a, I_a Y_a, I_a Z_a

We have (Fig. 59):

.. math::

   AZ_a = AY_a, \quad BX_a = BZ_a, \quad CX_a = CY_a.

Now:

.. math::

   \begin{aligned}
   AZ_a + AY_a &= AB + AC + BZ_a + CY_a \\
               &= AB + AC + BX_a + CX_a \\
               &= AB + AC + BC = 2p;
   \end{aligned}

hence:

.. math::

   AZ_a = AY_a = p.

Similarly:

.. math::

   BX_b = BZ_b = CX_c = CY_c = p.

**159. Corollary.** *We have* (Fig. 59):

.. math::

   \begin{aligned}
   BX_a &= BZ_a = AZ_a - AB = p - c, \\
   CX_a &= CY_a = AY_a - AC = p - b.
   \end{aligned}

Similarly for the other two sides of the triangle.

**160. Theorem.** *The points of contact of a side of a triangle with the incircle and the excircle relative to this side are two isotomic points (§ 105).*

Indeed, we have (§§ 157, 159):

.. math::

   BX = p - b, \quad CX_a = p - b.

**161. Corollary.** *We have:*

.. math::

   X X_a = BC - BX - CX_a = a - 2(p - b) = b - c.

Similarly:

.. math::

   Y Y_b = a - c, \quad Z Z_c = a - b.

**162. Theorem.** :math:`Z Z_a = Y Y_a = a.` (Fig. 59.)

We have:

.. math::

   Z Z_a = BZ + BZ_a = p - b + p - c = 2p - (b + c);

hence the proposition.

Similarly for the other sides of the triangle.

**163. Theorem.** *The two points of contact of a side of a triangle with the two excircles relative to the other two sides are two isotomic points.*

*The distance between these two points of contact is equal to the sum of the other two sides.*

We have (Fig. 60):

.. math::

   BX_c = CX_c - CB = p - a, \quad CX_b = BX_b - BC = p - a;

hence the points :math:`X_b, X_c` are isotomic.

.. math::

   X_b X_c = X_b C + BC + BX_c = (p - a) + a + (p - a) = b + c,

which proves the second part of the proposition.

Similarly for the other sides of :math:`ABC`.

.. FIG. 60 — Triangle ABC with sides produced, external angle bisector I_c A I_b, and dashed radii from excenters I_c and I_b to contact points X_c, Y_c, Z_c and X_b, Y_b, Z_b

**164. Theorem.** :math:`Y_b Y_c = Z_b Z_c = a.` (Fig. 60.)

We have:

.. math::

   Y_b Y_c = CY_c - CY_b = p - CX_b = p - (p - a);

hence the proposition.

**165. Suggestion.** The six points :math:`B, C, X, X_a, X_b, X_c` on the side :math:`BC` determine :math:`6 \cdot \tfrac{5}{2} = 15` segments. The student is advised to list these segments, with their values, in terms of the sides of the triangle. The same thing may be done for the segments on the other sides of :math:`ABC`.

**166. Datum.** Let the parallel to :math:`BC` through :math:`I` meet :math:`I_a X_a`, produced, in :math:`J` (Fig. 61). We have (§ 73):

.. math::

   \angle J I_a I = \angle X I I_a = \tfrac{1}{2}(B - C).

Thus, considering the right triangle :math:`J I I_a`, we have the datum:

.. math::

   b - c, \quad B - C, \quad r_a + r.

.. FIG. 61 — Triangle ABC with bisectors A I I_a and I_c A I_b, perpendiculars to BC at X_c, X, X_a, X_b, and dashed parallels IJ and I_c J' forming right triangles J I I_a and I_b I_c J'

**167. Datum.** Let the parallel to :math:`BC` through :math:`I_c` meet :math:`I_b X_b` in :math:`J'` (Fig. 61). We have (§ 80):

.. math::

   \angle I_b I_c J' = \tfrac{1}{2}(B - C).

Thus, considering the right triangle :math:`I_b I_c J'`, we have the datum:

.. math::

   b + c, \quad B - C, \quad r_b - r_c.

**168. Theorem.** *The ratio of the area of a triangle to the area of the triangle determined by the points of contact of the sides with the incircle is equal to the ratio of the circumdiameter of the given triangle to its inradius.*

In the two triangles :math:`ABC, IYZ` (Fig. 59) the angles at :math:`A` and :math:`I` are supplementary; hence:

.. math::

   \text{area } IYZ : \text{area } ABC = r^2 : bc = r^2 a : abc,

and we have analogous relations for the triangles :math:`IZX` and :math:`IXY`. Adding the three relations, we have:

.. math::

   \text{area } XYZ : \text{area } ABC = r^2(a + b + c) : abc;

hence (§§ 132, 86) the stated result.

As an exercise, state and prove analogous propositions relating to the points of contact with excircles.

**169. Problem.** *Construct a triangle given the perimeter, an angle, and the internal bisector of that angle* :math:`(2p, A, t_a)`.

The triangle :math:`A I_a Z_a` (Fig. 59) may be constructed. On :math:`A I_a` lay off :math:`AU = t_a` and draw the circle :math:`(I_a, I_a Z_a)`. The line :math:`AZ_a`, the second tangent from :math:`A` to this circle, and a tangent drawn to it from the point :math:`U` are the three sides of the required triangle.

The problem may have two, one, or no solutions.

**170. Problem.** *Construct a triangle given an angle, the sum of the two including sides, and the inradius* :math:`(A, b + c = s, r)`.

The triangle :math:`AIZ` (Fig. 59) may be constructed. We have thus :math:`AZ = p - a = \tfrac{1}{2}(b + c - a)`, and since :math:`b + c` is given, we have :math:`a`, and the problem is reduced to :math:`(a, A, r)`.

**171. Problem.** *Construct a triangle given the difference of the two lateral sides, a base angle, and the inradius* :math:`(b - c, B, r)`.

The triangle :math:`BIX` (Fig. 59) may be constructed. Producing :math:`BX` by the length :math:`\tfrac{1}{2}(b - c)` we obtain the midpoint :math:`A'` of :math:`BC` (§§ 160, 161); hence the vertex :math:`C`. The two tangents from the points :math:`B, C` to the circle :math:`(I, r)` intersect in the third vertex of the required triangle :math:`ABC`.

**172. Problem.** *Construct a triangle given the difference of two sides, the altitude to one of these sides, and the inradius* :math:`(b - c, h_b, r)`.

The triangle :math:`I X X_a` (Fig. 62) may be constructed. Since the midpoint :math:`A'` of :math:`X X_a` is also the midpoint of :math:`BC`, the perpendicular from :math:`A'` to :math:`AC` is equal to :math:`\tfrac{1}{2} h_b`. Draw the circles :math:`(I, r)` and :math:`(A', \tfrac{1}{2} h_b)`. A common external tangent to these two circles meets :math:`X A' X_a` in the vertex :math:`C` of the required triangle, and the symmetric :math:`B` of :math:`C` with respect to :math:`A'` is a second vertex of the triangle; the third vertex :math:`A` is the trace of the tangent from :math:`B` to :math:`(I, r)` on the common tangent considered.

.. FIG. 62 — Triangle ABC with incircle (I), contact points X, X_a, midpoint A' of BC, dashed right triangle I X X_a, and arc of circle (A', h_b / 2) tangent to AC

.. FIG. 63 — Triangle ABC with altitude AD, internal bisector AU, external bisector U' I_c A I_b, and vertical perpendiculars I_c X_c and I_b X_b to line U' X_b

**173. Problem.** *Construct a triangle given the internal and external bisectors of an angle, and the sum of the sides including that angle* :math:`(t_a, t_a', b + c)`.

Let :math:`ABC` be the required triangle (Fig. 63). The right triangle :math:`A U U'` may be constructed, and the altitude :math:`AD` of :math:`ABC` is also the altitude of :math:`A U U'`. Now the tritangent centers :math:`I_b, I_c` are separated harmonically by the points :math:`A, U'`, hence the points :math:`X_b, X_c` are separated harmonically by the points :math:`D` and :math:`U'` (§ 61). But :math:`X_b X_c = b + c` (§ 163); hence the points :math:`X_b, X_c` are determined by placing on the line :math:`U D U'` the segment of given length :math:`b + c` so that it shall be harmonic to the segment :math:`D U'` (§ 66).

Let :math:`I_b, I_c` be the points of intersection of the line :math:`A U'` with the perpendiculars to :math:`U U'` at :math:`X_b, X_c`; draw the circles :math:`(I_b, I_b X_b)`, :math:`(I_c, I_c X_c)`. The common internal tangents of these two circles will pass through :math:`A` and form with :math:`U U'` the required triangle :math:`ABC`.

.. FIG. 64 — Triangle ABC on base line DBXUX_a C with altitude AD, internal bisector AIUI_a, and perpendiculars IX and I_a X_a

**174. Problem.** *Construct a triangle given, in position, a vertex and the points of contact of the opposite side with the incircle and the excircle relative to that side* :math:`(A, X, X_a)`.

Let :math:`ABC` be the required triangle (Fig. 64). The tritangent centers :math:`I, I_a` are separated harmonically by :math:`A` and :math:`U` (§ 120); hence the foot :math:`D` of the perpendicular :math:`AD` from :math:`A` to the base :math:`X X_a` is separated harmonically from :math:`U` by the points :math:`X, X_a`, and therefore the point :math:`U` may be constructed (§ 60).

Let the perpendiculars at :math:`X, X_a` to :math:`X X_a` meet the line :math:`AU` in :math:`I, I_a`. The common external tangents of the circles :math:`(I, IX), (I_a, I_a X_a)` will pass through :math:`A` and will form with :math:`X X_a` the required triangle.

.. rubric:: EXERCISES

Construct a triangle, given:

1. :math:`2p, A, r`.
2. :math:`2p, R, r_a`.
3. :math:`b - c, r, r_a`.
4. :math:`b + c, r_b, r_c`.
5. :math:`b - c, h_a, r_a`.
6. :math:`b + c, A, r_a`.
7. :math:`b + c, B - C, r_c`.
8. :math:`b + c, h_b + h_c, r`. *Hint.* :math:`b + c` and :math:`h_b + h_c` determine the angle :math:`A` (§ 21).
9. :math:`b - c, h_c - h_b, r`.
10. :math:`b + c, r_c, h_c`.
11. Construct :math:`\triangle ABC` given the positions of vertex :math:`A` and the contact points :math:`X_b, X_c` of side :math:`BC` with excircles :math:`(I_b), (I_c)`.
12. Prove that the cevian joining a vertex (e.g., :math:`A`) to the excircle contact point (:math:`X_a`) on the opposite side divides the triangle's perimeter in half.
13. Prove that the three circles centered at :math:`A, B, C` with radii :math:`AZ = AY = p - a`, :math:`BX = BZ = p - b`, and :math:`CY = CX = p - c` (passing through the incircle contact points :math:`X, Y, Z`) are pairwise externally tangent.
14. Prove that a segment through any tritangent center parallel to one side of :math:`\triangle ABC` and bounded by the other two sides equals the sum or difference of the two segments intercepted on those sides between the two parallels.
15. Prove that the tangents to the incircle parallel to the sides of :math:`\triangle ABC` cut off three corner triangles whose perimeters sum to :math:`2p`.
16. Draw a line through a given point cutting the sides of a given angle to form a triangle of given perimeter :math:`2p`.
17. Prove that :math:`AZ \cdot BX \cdot CY = r S`.
18. Construct :math:`\triangle ABC` given the position of excenter :math:`I_a`, the line :math:`s` carrying side :math:`BC`, the inradius :math:`r`, and the circumradius :math:`R`. *Hint.* :math:`d(I_a, s) = r_a`, so :math:`I I_a` follows from § 154, and the midpoint of :math:`I I_a` lies at distance :math:`\tfrac{1}{2}(r_a - r)` from :math:`s` (§ 144 a).
19. In a right triangle, prove that: (a) the sum of the legs minus the hypotenuse equals :math:`2r`; (b) the altitude to the hypotenuse equals :math:`r` plus the sum of the inradii of the two right sub-triangles cut by that altitude.
20. Prove that the area of a right triangle equals the product of the two segments into which the incircle's contact point divides the hypotenuse.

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

----

See :ref:`Commentary on Chapter III: Properties of the Triangle <ch03-properties-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
