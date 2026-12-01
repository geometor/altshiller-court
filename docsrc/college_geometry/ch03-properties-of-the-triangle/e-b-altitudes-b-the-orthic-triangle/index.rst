:layout: book
:type: section
:order: 9
:title: Section E.b — Altitudes: The Orthic Triangle
:folio: 0116
:page: 97
:folios: 0116, 0117, 0118, 0119
:pages: 97–100
:excerpt: Investigates the orthic (pedal) triangle  triangle DEF formed by the feet of the three altitudes (§§ 183–200), uncovering its antiparallel sides, optical reflection law, and Fagnano's  minimum-perimeter theorem.
:card_image: hero.svg
:media_style: vector

.. _ch03-properties-of-the-triangle-e-b-altitudes-b-the-orthic-triangle:

Section E.b — Altitudes: The Orthic Triangle
============================================

.. rubric:: Chapter III: Properties of the Triangle • Articles §§ 183–200 (Folios 0116–0119, pp. 97–100)

.. picture:: hero.svg
   :alt: Acute triangle ABC with altitudes AD, BE, CF meeting at H, highlighted orthic triangle DEF, and circumscribed nine-point circle
   :caption: Orthic Triangle △DEF (Fagnano Minimum-Perimeter Triangle) with Incenter H and Nine-Point Circle

Investigates the :term:`orthic (pedal) triangle <orthic-triangle>` :math:`\triangle DEF` formed by the feet of the three altitudes (**§§ 183–200**), uncovering its antiparallel sides, optical reflection law, and :person:`Fagnano's <fagnano>` minimum-perimeter theorem.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 183–189 — Antiparallel Sides & Altitudes as Bisectors**: Cyclic quadrilaterals :math:`BCEF, CAFD, ABDE` render :math:`EF, FD, DE` antiparallel to :math:`BC, CA, AB`; the altitudes of an acute :math:`\triangle ABC` bisect the interior angles of :math:`\triangle DEF`, making :math:`H` the incenter of :math:`\triangle DEF`!
* **§§ 190–193 — Circumradius perpendicularity**: Each circumradius :math:`OA, OB, OC` is perpendicular to the corresponding orthic side :math:`EF, FD, DE` (:person:`Nagel's <nagel>` theorem).
* **§§ 194–200 — Fagnano's Problem (1775)**: Among all triangles inscribed in an acute triangle :math:`ABC`, the :term:`orthic triangle <orthic-triangle>` :math:`\triangle DEF` uniquely minimizes the perimeter, equal to :math:`2S / R` (:person:`Fagnano <fagnano>`).

Constructive & Symbolic Connections
-----------------------------------

Illustrated symbolically in the ``orthic_fagnano`` hero model via exact Rational Trigonometry spread equality :math:`s(FD, DA) = s(DA, DE)`.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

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

The quadrilateral :math:`BCEF` being cyclic (Fig. 65), we have angle :math:`ABE = ACF`; hence arc :math:`AE' =` arc :math:`AF'`.

Similarly for the vertices :math:`B` and :math:`C`.

**187. Remark.** The line :math:`EF` joins the midpoints of two sides of the triangle :math:`HE'F'`; hence :math:`EF` is parallel to the side :math:`EF'`, and :math:`EF = \tfrac{1}{2} E'F'`. Similarly for the other sides of the orthic triangle :math:`DEF`. Hence the two triangles :math:`DEF, D'E'F'` correspond to each other in the homothecy :math:`(H, \tfrac{1}{2})`.

**188. Theorem.** *The radii of the circumcircle passing through the vertices of a triangle are perpendicular to the corresponding sides of the orthic triangle.*

Indeed, the radius :math:`OA` is perpendicular to the chord :math:`E'F'` (§ 186), and therefore to :math:`EF` (§ 187).

**189. Corollary.** *The angle between a side of* :math:`\triangle ABC` *and the corresponding side of its orthic triangle equals the difference of the two angles of* :math:`\triangle ABC` *adjacent to that side (§ 73).*

**190. Definition.** The triangle bounded by the tangents to the circumcircle of :math:`\triangle ABC` at its vertices :math:`A, B, C` is called the *tangential triangle* of :math:`\triangle ABC`.

**191. Theorem.** *The tangential triangle and the orthic triangle of* :math:`\triangle ABC` *are homothetic.*

Corresponding sides of both triangles are perpendicular to the same circumradius :math:`OA, OB, OC` (§ 188), so corresponding sides are parallel.

**192. Theorem.** *The altitudes of* :math:`\triangle ABC` *are the internal angle bisectors of its orthic triangle* :math:`DEF`.

In Fig. 65, :math:`D'A` bisects :math:`\angle F'D'E'` (§ 186), and :math:`DF \parallel D'F'`, :math:`DE \parallel D'E'` (§ 187); hence :math:`D'DA` bisects :math:`\angle FDE`, and analogously for the remaining altitudes.

OTHERWISE. From the cyclic quadrilaterals :math:`BDHF, BCEF, CDHE` (Fig. 65):

.. math::

   \angle HDF = HBF = EBF = ECF = ECH = EDH.

**193. Corollary.** *The sides of* :math:`\triangle ABC` *bisect the exterior angles of its orthic triangle* :math:`DEF`; *consequently* :math:`A, B, C, H` *are the four tritangent centers of* :math:`\triangle DEF`.

**194. Problem.** *Construct* :math:`\triangle ABC` *given the positions of the points* :math:`D', E', F'` *where the extended altitudes meet the circumcircle.*

The points :math:`D', E', F'` determine the circumcircle :math:`(O)` of

the required triangle :math:`ABC` whose vertices are the midpoints of the arcs :math:`D'E', E'F', F'E'` (§ 186).

How many solutions may the problem have?

.. rubric:: EXERCISES

1. Let :math:`O` be the circumcenter and :math:`H` the orthocenter of :math:`\triangle ABC`, and let :math:`AH, BH, CH` meet the circumcircle again at :math:`D', E', F'`. Prove that the lines through :math:`D', E', F'` parallel to :math:`OA, OB, OC` respectively are concurrent.
2. Prove that: (a) the product of the two segments into which an altitude foot divides its side of :math:`\triangle ABC` equals the product of the two orthic-triangle sides meeting at that foot; (b) the product of all six side-segments cut by the altitude feet equals the square of the product of the three sides of the orthic triangle.
3. Let :math:`P, Q` be the feet of the perpendiculars from :math:`B, C` onto sides :math:`DF, DE` respectively of the orthic triangle :math:`DEF`. Prove that :math:`EQ = FP`. *Hint.* Use § 193.
4. Let :math:`DP, DQ` be the perpendiculars from altitude foot :math:`D` of :math:`AD` onto sides :math:`AC, AB` respectively. Prove that :math:`B, C, P, Q` are concyclic and :math:`\angle DPB = \angle CQD`.
5. Prove that the four projections of an altitude foot onto the other two sides and the other two altitudes are collinear. *Hint.* Use §§ 193, 135.
6. Prove that the perimeter of the orthic triangle of an acute-angled :math:`\triangle ABC` is less than twice any altitude of :math:`\triangle ABC`. *Hint.* Use § 192.

.. FIG. 67 — Triangle ABC in circumcircle (O) with altitudes AD, BE, CF concurrent at H, midpoint A' of BC, perpendicular OA', dashed diameter COL, dashed chords LA and LB, and dashed segment FE

**195. Theorem.** *The distance of a side of a triangle from the circumcenter is equal to half the distance of the opposite vertex from the orthocenter.*

Let :math:`L` be the diametric opposite of the vertex :math:`C` on the circumcircle (Fig. 67); the segment :math:`OA'` joins the midpoints of two sides of the right triangle :math:`BCL`; hence :math:`OA' = \tfrac{1}{2} BL`.

On the other hand, the pairs of opposite sides of the quadrilateral :math:`ALBH` are respectively perpendicular to the lines :math:`AC, BC`; hence :math:`ALBH` is a parallelogram, and :math:`BL = AH`, which proves the proposition.

**196. Theorem.** *In a triangle the distances of the vertices from the orthocenter, increased by the corresponding exradii, are equal* (Fig. 55).

We have (§ 144):

.. math::

   r_a - r = 2 KA' = 2(KO - OA');

hence (§ 195):

.. math::

   2 OA' + r_a = AH + r_a = 2 KO + r = 2 R + r,

and similarly:

.. math::

   BH + r_b = CH + r_c = 2 R + r.

**197. Theorem.** *The ratio of a side of a triangle to the corresponding side of the orthic triangle is equal to the ratio of the circumradius to the distance of the side considered from the circumcenter.*

The segment :math:`AH` (Fig. 67) is the circumdiameter of the triangle :math:`AEF`, and the lines :math:`BC, EF` are corresponding sides in the two similar triangles :math:`AEF, ABC` (§ 184); hence (§ 195):

.. math::

   BC : EF = 2R : AH = R : OA'.

**198. Corollary.** *The sum of the ratios of the sides of the orthic triangle to the corresponding sides of a given acute-angled triangle is equal to the ratio of the sum of the circumradius and the inradius of the given triangle to the circumradius of the same triangle.*

Indeed, the sum of these ratios is equal to the sum of the distance of the sides of the given triangle from the circumcenter divided by the circumradius; hence (§ 146) the proposition.

**199. Theorem.** *The perimeter of the orthic triangle of an acute-angled triangle is equal to the doubled area of the given triangle divided by the circumradius of the given triangle.*

If :math:`e, f, g` are the sides of the orthic triangle of the triangle :math:`ABC`, we have (§ 197):

.. math::

   e + f + g = (a \cdot OA' + b \cdot OB' + c \cdot OC') : R,

and the sum in the parentheses represents the double area of :math:`ABC`; hence the proposition.

**200. Problem.** *Construct a triangle given, in position, the traces* :math:`D, U, A'` *on the base of the triangle of the altitude, the internal bisector, and the*

----

See :ref:`Commentary on Chapter III: Properties of the Triangle <ch03-properties-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
