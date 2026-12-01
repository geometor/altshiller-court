:layout: book
:type: section
:order: 6
:title: Section D.c — Tritangent Circles: Tritangent Radii (Carnot's & Euler's Theorems)
:folio: 0097
:page: 78
:folios: 0097, 0098, 0099, 0100, 0101, 0102, 0103, 0104, 0105, 0106
:pages: 78–87
:excerpt: Derives the classic metric relations linking the inradius r, exradii r_a, r_b, r_c, circumradius R, semiperimeter s, and area S (§§ 131–155), highlighted by Carnot's  and Euler's  theorems.
:card_image: hero.svg
:media_style: vector

.. _ch03-properties-of-the-triangle-d-c-tritangent-circles-c-tritangent-radii:

Section D.c — Tritangent Circles: Tritangent Radii (Carnot's & Euler's Theorems)
================================================================================

.. rubric:: Chapter III: Properties of the Triangle • Articles §§ 131–155 (Folios 0097–0106, pp. 78–87)

.. picture:: hero.svg
   :alt: Triangle ABC with circumcircle, angle bisectors concurring at incenter I, incircle, and contact radii IX, IY, IZ
   :caption: Incircle (I, r), Angle Bisectors, Contact Points X, Y, Z, and Chapple–Euler Relation

Derives the classic metric relations linking the inradius :math:`r`, exradii :math:`r_a, r_b, r_c`, circumradius :math:`R`, semiperimeter :math:`s`, and area :math:`S` (**§§ 131–155**), highlighted by :person:`Carnot's <carnot>` and :person:`Euler's <euler>` theorems.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 131–145 — Area & Reciprocal Radius Identities**: Proves :math:`S = rs = r_a(s - a) = \sqrt{r\,r_a r_b r_c}`, :math:`\frac{1}{r} = \frac{1}{r_a} + \frac{1}{r_b} + \frac{1}{r_c} = \frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}`, and :math:`r_a + r_b + r_c - r = 4R`.
* **§§ 146–149 — Carnot's Theorem**: The signed sum of distances from the circumcenter :math:`O` to the three sides of :math:`\triangle ABC` satisfies :math:`d_a + d_b + d_c = R + r` (:person:`Carnot <carnot>`).
* **§§ 150–155 — Chapple–Euler Distance Theorem**: Proves :math:`OI^2 = R(R - 2r)` and :math:`OI_a^2 = R(R + 2r_a)` (:person:`Chapple <chapple>` 1746; :cite:`Euler 1765 <euler:1765>`), yielding Euler's inequality :math:`R \ge 2r`.

Constructive & Symbolic Connections
-----------------------------------

In ``geometor/wildberger`` and ``geometor/model``, :math:`OI^2 = R(R - 2r)` provides an exact quadrance certificate and triggers Poncelet's porism for bicentric triangles.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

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

**§ 133. Theorem.** *Each exradius of a triangle equals the area divided by the difference between the semiperimeter and the side relative to that exradius.*

*(Fig. 53)*

From Fig. 53 we obtain:

.. math::

   \begin{aligned}
   S &= \text{area } \triangle ABI_a + \text{area } \triangle ACI_a - \text{area } \triangle BCI_a \\
     &= \tfrac{1}{2} c r_a + \tfrac{1}{2} b r_a - \tfrac{1}{2} a r_a = \tfrac{1}{2} r_a(b + c - a) = r_a(p - a).
   \end{aligned}

**§ 134. Corollary I.** *The product of the four tritangent radii of a triangle equals the square of its area.*

.. math::

   r r_a r_b r_c = S^4 : p(p - a)(p - b)(p - c) = S^4 : S^2 = S^2.

**§ 135. Corollary II.** *The reciprocal of the inradius equals the sum of the reciprocals of the three exradii of the triangle.*

.. math::

   \frac{1}{r_a} + \frac{1}{r_b} + \frac{1}{r_c} = \frac{(p - a) + (p - b) + (p - c)}{S} = \frac{p}{S} = \frac{1}{r}.

**§ 136. Theorem.** *The reciprocal of the inradius of a triangle equals the sum of the reciprocals of its three altitudes.*

We have:

.. math::

   2 S = 2 pr = a h_a = b h_b = c h_c,

.. math::

   \begin{aligned}
   2 p : \frac{1}{r} = a : \frac{1}{h_a} = b : \frac{1}{h_b} = c : \frac{1}{h_c}
   &= (a + b + c) : \left(\frac{1}{h_a} + \frac{1}{h_b} + \frac{1}{h_c}\right),
   \end{aligned}

and since :math:`2p = a + b + c`, the proposition is proved.

**137. Corollary.** *The sum of the reciprocals of the exradii of a triangle is equal to the sum of the reciprocals of the altitudes.*

**138. Theorem.** *If on an arbitrary line the segments* :math:`DP = r`, :math:`DQ = r_a` *are laid off in opposite senses, and the harmonic conjugate* :math:`A` *of* :math:`D` *with respect to* :math:`P, Q` *is constructed (§ 60), the segment* :math:`AD` *is equal to the altitude* :math:`h_a` *of the triangle relative to the same side as the exradius considered.*

.. FIG. 54 — Harmonic division of altitude AD by feet P, Q of perpendiculars from I, I_a, and feet R, S from I_b, I_c

The feet :math:`P, Q` of the perpendiculars dropped from the points :math:`I, I_a` (Fig. 54) upon the altitude :math:`AD` of the triangle :math:`ABC` divide the segment :math:`AD` harmonically (§ 61), and :math:`DP = r`, :math:`DQ = r_a`; hence the proposition.

**139. Corollary I.** *Given any two of the three segments in one of the groups:*

.. math::

   r, r_a, h_a; \quad r, r_b, h_b; \quad r, r_c, h_c,

*the third segment of the group may be constructed.*

For, given any three of the four harmonic points :math:`A, P, D, Q`, the fourth point is determined (§ 60).

**140. Corollary II.** *The point* :math:`D` *obviously divides the segment* :math:`QP` *internally in the ratio* :math:`QD : DP = r_a : r`; *hence (§ 58):*

.. math::

   \begin{aligned}
   h_a &= 2(r_a + r) r_a r : (r_a^2 - r^2) \\
       &= 2 r r_a : (r_a - r).
   \end{aligned}

We have analogous formulas for :math:`h_b` and :math:`h_c`.

OTHERWISE. We have (§§ 132, 133):

.. math::

   2 S = a h_a = 2 p r, \quad \text{and} \quad 2 S = a h_a = 2(p - a) r_a;

hence:

.. math::

   a(h_a - r) = (b + c) r, \quad a(h_a + r_a) = (b + c) r_a,

or:

.. math::

   (h_a - r) : (h_a + r_a) = r : r_a.

Solving for :math:`h_a` we obtain the same value as above.

*Note.* The points :math:`P, Q` divide the altitude :math:`AD` internally and externally in the ratio (§ 57):

.. math::

   (r_a - r) : (r_a + r).

**141. Theorem.** *If on an arbitrary line the segments* :math:`DR = r_b`, :math:`DS = r_c` *are laid off, in the same sense, and the harmonic conjugate* :math:`A` *of* :math:`D` *with respect to* :math:`R, S` *is constructed (§ 60), the segment* :math:`AD` *is equal to the altitude to the side joining the two vertices of the triangle relative to the exradii considered.*

The feet :math:`R, S` of the perpendiculars from the points :math:`I_b, I_c` upon :math:`AD` (Fig. 54) divide the segment :math:`AD` harmonically (§ 61), and :math:`DR = r_b`, :math:`DS = r_c`; hence the proposition.

**142. Corollary I.** *Given any two of the segments in one of the groups:*

.. math::

   h_a, r_b, r_c; \quad h_b, r_c, r_a; \quad h_c, r_a, r_b,

*the third segment of the group may be constructed.*

For given any three of the four harmonic points :math:`D, S, A, R`, the fourth point is determined.

**143. Corollary II.** *The point* :math:`D` *obviously divides the segment* :math:`RS = r_b - r_c` *externally in the ratio* :math:`RD : RS = r_b : r_c`; *hence (§ 58):*

.. math::

   \begin{aligned}
   h_a &= 2(r_b - r_c) r_b r_c : (r_b^2 - r_c^2) \\
       &= 2 r_b r_c : (r_b + r_c).
   \end{aligned}

We have two analogous formulas for :math:`h_b` and :math:`h_c`.

OTHERWISE. We have (§ 133):

.. math::

   2 S = a h_a = (a + c - b) r_b, \quad 2 S = a h_a = (a + b - c) r_c;

hence:

.. math::

   a(h_a - r_b) = (c - b) r_b, \quad a(r_c - h_a) = (c - b) r_c,

or:

.. math::

   (h_a - r_b) : (r_c - h_a) = r_b : r_c.

Solving for :math:`h_a`, we obtain the same value as above.

*Note.* The points :math:`S, R` divide the altitude :math:`AD` internally and externally in the ratio (§ 57)

.. math::

   (r_b - r_c) : (r_b + r_c).

**144. Data.** Let :math:`A'` be the midpoint of the side :math:`BC` (Fig. 55), and let :math:`X, X_a, X_b, X_c` be the feet of the perpendiculars from the tritangent centers :math:`I, I_a, I_b, I_c` upon the side :math:`BC`. Let the parallel to :math:`BC` through :math:`I` intersect the diameter :math:`KK'` in :math:`K''` and :math:`I_a X_a`, produced, in :math:`J`.

.. FIG. 55 — Circumcircle (O) of triangle ABC, perpendicular diameter KK' through A', tritangent centers I, I_a, I_b, I_c with feet X, X_a, X_b, X_c on line BC, and dashed parallel IK''J to BC

(a) The point :math:`K` being the midpoint of the side :math:`I I_a` of the triangle :math:`I J I_a`, we have:

.. math::

   K A' + A' K'' = K K'' = \tfrac{1}{2} I_a J = \tfrac{1}{2}(I_a X_a + X_a J),

and:

.. math::

   A' K'' = X_a J = r;

hence:

.. math::

   A' K = \tfrac{1}{2}(r_a - r).

Now when :math:`R` and :math:`a` are given, the segment :math:`A' K` is determined; hence we have the datum:

.. math::

   R, \quad a, \quad r_a - r.

(b) The point :math:`K'` being the midpoint of the side :math:`I_b I_c` of the trapezoid :math:`I_b I_c X_c X_b`, we have:

.. math::

   A'K' = \tfrac{1}{2}(I_b X_b + I_c X_c) = \tfrac{1}{2}(r_b + r_c).

Thus we have the datum:

.. math::

   R, \quad a, \quad r_b + r_c.

Analogous results are obtained considering the sides :math:`CA, AB` of the triangle and the circumdiameters perpendicular to these sides.

**145. Corollary.** *The sum of the exradii of a triangle is equal to the inradius increased by four times the circumradius.*

Indeed, :math:`KK' = KA' + A'K'`.

**146. Carnot's Theorem.** *The sum of the distances of the circumcenter of a triangle from the three sides of the triangle is equal to the circumradius increased by the inradius.*

Indeed, we have (Fig. 55):

.. math::

   OA' = OK - A'K = R - \tfrac{1}{2}(r_a - r),

and similarly:

.. math::

   OB' = R - \tfrac{1}{2}(r_b - r), \quad OC' = R - \tfrac{1}{2}(r_c - r).

Adding these three segments and taking into account the preceding proposition (§ 145), we obtain the stated result.

*Note.* In the case of an obtuse-angled triangle the distance from the circumcenter to the side opposite the obtuse angle is to be taken negatively.

**147. Problem.** *Construct a triangle given one side, the circumradius, and the inradius* :math:`(a, R, r)`.

In the circle of radius :math:`R` construct a chord :math:`BC = a`. The angle :math:`A` is now determined (§ 69), and at the point :math:`I` the side :math:`BC` subtends an angle of :math:`90^\circ + \tfrac{1}{2} A` (§ 111); hence we have a locus for :math:`I` (§ 11, locus 7). A second locus for :math:`I` is the parallel to :math:`BC` at a distance :math:`r` from it. The problem may have two solutions.

**148. Problem.** *Construct a triangle given one base angle, the sum of the two lateral sides, and the inradius* :math:`(B, b + c, r)`.

Produce :math:`BA` (Fig. 56) and lay off :math:`AD = AC`. The triangle :math:`BID` may be constructed for we know the base :math:`BD = b + c`, the angle :math:`IBD = \tfrac{1}{2} B`, and the altitude to :math:`BD = r`. Now:

.. math::

   \angle DCI = DCA + ACI = \tfrac{1}{2} A + \tfrac{1}{2} C = 90^\circ - \tfrac{1}{2} B;

hence :math:`C` lies on a circle described on :math:`DI` as a chord (§ 11, locus 7). This circle is met by the second tangent, besides :math:`BD`, from :math:`B` to the circle :math:`(I, r)` in the vertex :math:`C` of the required triangle :math:`ABC`. The third vertex :math:`A` of :math:`ABC` is the intersection of :math:`BD` with the second tangent from :math:`C` to the incircle :math:`(I, r)`.

.. FIG. 56 — Triangle ABC with side BA produced to D (AD = AC) and lines joining incenter I to A, B, C, D

.. FIG. 57 — Construction of triangle ABC from (r, r_a, m_a) using harmonic points A, P, D, Q on altitude AD, arc (A, m_a) at midpoint A', circumcircle (O), and circle (K) on diameter I I_a

**149. Problem.** *Construct a triangle given the inradius, and exradius, and a median relative to the same side of the triangle* :math:`(r, r_a, m_a)`.

On an arbitrary line lay off :math:`DP = r` (Fig. 57), and in the opposite sense lay off :math:`DQ = r_a`. If :math:`A` is the harmonic conjugate of :math:`D` with respect to :math:`P, Q`, the segment :math:`AD` is the altitude relative to the side :math:`BC` of the required triangle :math:`ABC` (§ 138).

Let the circle :math:`(A, m_a)` meet the perpendicular to :math:`AD` at :math:`D` in :math:`A'`; draw the perpendicular to :math:`DA'` at :math:`A'` and lay off, on the same side of :math:`DA'` as :math:`DQ`, the segment :math:`A'K = \tfrac{1}{2}(r_a - r)` (§ 142 a). The mediator of :math:`AK` meets :math:`A'K`, produced, in the circumcenter :math:`O` of :math:`ABC`. The circle :math:`(O, OA)` meets :math:`DA'` in the vertices :math:`B, C` of :math:`ABC`.

**150. Problem.** *Construct a triangle given, in position,* :math:`I, I_a`, *and the length of the altitude* :math:`h_a`, *as well as the ratio* :math:`r_a : r`.

The points which divide the segment :math:`I I_a` externally and internally in the given ratio are, obviously, the vertex :math:`A` and the trace :math:`U` on the side :math:`BC` of the bisector :math:`AI`. A tangent from :math:`U` to the circle :math:`(A, h_a)` meets the circle on :math:`I I_a` as diameter in the remaining two vertices of the required triangle :math:`ABC`. The problem may have two solutions, one solution, or none.

**151. Problem.** *Construct a triangle given the base, the altitude to the base, and the sum of the other two sides* :math:`(a, h_a, b + c)`.

The relation (§ 132):

.. math::

   a h_a = (a + b + c) r

determines :math:`r` as a fourth proportional, and :math:`h_a, r` determine :math:`r_a` (§ 139). Again, :math:`a` and :math:`r_a - r` determine the circumdiameter (§ 146). The triangle is now readily constructed, since we have :math:`a, h_a`, and :math:`R`.

.. rubric:: EXERCISES

Construct a triangle, given:

1. :math:`a, 2p, S`.
2. :math:`R, r, r_a`.
3. :math:`a, R, r_a`.
4. :math:`h_a, B - C, r`.
5. :math:`h_a, B - C, r_a`.
6. :math:`h_a, t_a, r` (or :math:`r_a`).
7. :math:`h_a, r, b + c`.
8. :math:`h_a, r_a, b + c`.
9. :math:`h_a, B - C, r_a`.
10. :math:`r_a, r, 2p`.
11. :math:`A, r_b, r_c`. *Hint.* The centers :math:`I_b, I_c` are readily determined on the external bisector of :math:`A` by parallels to the sides of this angle.
12. :math:`a, r_b, r_c`.
13. Show that in a variable triangle having a fixed incircle the sum of the reciprocals of the exradii is constant.

.. FIG. 58 — Triangle ABC with circumcircle (O), incircle (I) touching AB at Z, bisector AIK, circumdiameters KK' and VOIU, and chords CK, CK'

**152. Euler's Theorem.** *The distance,* :math:`d`, *between the circumcenter and the incenter of a triangle is given by the relation:*

.. math::

   d^2 = R(R - 2r),

*where* :math:`R` *and* :math:`r` *are the circumradius and the inradius, respectively.*

We have (Fig. 58):

.. math::

   AI \cdot IK = IU \cdot IV = (R + d)(R - d),

and (§ 122 a):

.. math::

   IK = KC = BK;

hence:

.. math::

   \text{(a)} \qquad R^2 - d^2 = AI \cdot KC.

On the other hand, the two right triangles :math:`AIZ, KK'C` are similar, for angle :math:`IAZ = K'`; hence:

.. math::

   \text{(b)} \qquad AI \cdot CK = IZ \cdot KK' = 2 R r,

and the announced relation follows from (a) and (b).

**153. Theorem.** *The distances between the circumcenter and the excenters* :math:`I_a, I_b, I_c` *of the triangle* :math:`ABC` *are given by the relations:*

.. math::

   O I_a^2 = R(R + 2 r_a), \quad O I_b^2 = R(R + 2 r_b), \quad O I_c^2 = R(R + 2 r_c).

The proofs are analogous to the preceding one (§ 152).

**154. Corollary.**

.. math::

   I I_a^2 = 4 R(r_a - r), \quad I_b I_c^2 = 4 R(r_b + r_c).

Indeed, applying the formula for the median (§ 106) to the two triangles :math:`O I I_a, O I_b I_c`, we have:

.. math::

   OI^2 + O I_a^2 = 2 OK^2 + \tfrac{1}{2} I I_a^2, \quad O I_b^2 + O I_c^2 = 2 OK'^2 + \tfrac{1}{2} I_b I_c^2,

and using the preceding formulas (§ 153) we obtain the announced relations.

We have analogous formulas for the segments :math:`I I_b, I I_c, I_a I_b, I_a I_c`.

**155. Theorem.** *If the line of centers* :math:`d` *of two given circles* :math:`(O, R), (I, r)` *satisfies the relation:*

.. math::

   OI^2 = d^2 = R(R - 2r),

*an infinite number of triangles may be circumscribed about the circle* :math:`(I, r)` *which shall also be inscribed in the circle* :math:`(O, R)`.

From any point :math:`A` (Fig. 58) of the circle :math:`(O, R)` draw two tangents :math:`AB, AC` to the circle :math:`(I, r)`. The line :math:`AI` bisects the angle :math:`BAC`, and it follows from the given relation that:

.. math::

   AI \cdot IK = 2 R r;

from the similar triangles :math:`AIZ, KK'C` we have:

.. math::

   AI \cdot CK = 2 R r,

and therefore :math:`IK = KC`. Thus :math:`I` is the incenter of the triangle :math:`ABC` (§ 122 a), which proves the proposition.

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

----

See :ref:`Commentary on Chapter III: Properties of the Triangle <ch03-properties-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
