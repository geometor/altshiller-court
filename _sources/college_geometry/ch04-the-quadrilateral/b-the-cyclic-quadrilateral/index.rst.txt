:layout: book
:type: section
:order: 2
:title: Section B — The Cyclic Quadrilateral (incl. Ptolemy's Theorem § 255 & Anticenter)
:folio: 0146
:page: 127
:folios: 0146, 0147, 0148, 0149, 0150, 0151, 0152, 0153, 0154
:pages: 127–135
:excerpt: Studies quadrilaterals inscribed in a circle (§§ 251–267), uniting Ptolemy's  diagonal theorems, Brahmagupta's  area and orthodiagonal theorems, and Mathot's anticenter .
:card_image: hero.svg
:media_style: vector

.. _ch04-the-quadrilateral-b-the-cyclic-quadrilateral:

Section B — The Cyclic Quadrilateral (incl. Ptolemy's Theorem § 255 & Anticenter)
=================================================================================

.. rubric:: Chapter IV: The Quadrilateral • Articles §§ 251–267 (Folios 0146–0154, pp. 127–135)

.. picture:: hero.svg
   :alt: Cyclic quadrilateral ABCD inscribed in circle O with diagonals AC, BD and Varignon midpoint parallelogram EFGH
   :caption: Cyclic Quadrilateral ABCD, Ptolemy Diagonals AC, BD, and Varignon Parallelogram EFGH

Studies quadrilaterals inscribed in a circle (**§§ 251–267**), uniting :person:`Ptolemy's <ptolemy>` diagonal theorems, :person:`Brahmagupta's <brahmagupta>` area and orthodiagonal theorems, and Mathot's :term:`anticenter <anticenter>`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 251–257 — Ptolemy's First & Second Theorems**: In a cyclic quadrilateral :math:`ABCD`, :math:`AC \cdot BD = AB \cdot CD + BC \cdot DA` (**§ 255**, :person:`Ptolemy <ptolemy>`) and :math:`AC / BD = (AB \cdot DA + BC \cdot CD) / (AB \cdot BC + CD \cdot DA)`, determining individual diagonal lengths directly from the four sides.
* **§§ 258–260 — The Anticenter (Mathot Point)**: Lines drawn through the midpoint of each side perpendicular to the *opposite* side concur at the :term:`anticenter <anticenter>`, symmetric of the circumcenter across the vertex centroid!
* **§§ 261–267 — Brahmagupta's Theorems**: Establishes :math:`S = \sqrt{(s-a)(s-b)(s-c)(s-d)}` and proves that if the diagonals of a cyclic quadrilateral are perpendicular at :math:`P`, the line through :math:`P` bisecting one side is perpendicular to the opposite side (:person:`Brahmagupta <brahmagupta>`).

Constructive & Symbolic Connections
-----------------------------------

Ptolemy's relation reappears under conformal :term:`inversion <inversion>` in Chapter IX (§ 535) and generalizes to four tangent circles in :person:`Casey's <casey>` theorem (§ 471).

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. enunciation::

   **250. Problem.** *Construct a quadrilateral given two opposite angles, both diagonals, and the angle between the diagonals.*

Take the given diagonal :math:`AC` of the required quadrilateral :math:`ABCD` as a chord, and construct on it the two circular arcs from which :math:`AC` subtends the given angles :math:`B` and :math:`D`. Since the second diagonal is known in both length and direction (via the angle between the diagonals), the construction reduces to translating a segment of given length and direction so that its endpoints lie on those two circles (§ 8).

.. enunciation::

   **251. Theorem.** *The internal angle bisectors of a quadrilateral bound a cyclic quadrilateral.*

Let the internal bisectors of :math:`\angle A, \angle D` of quadrilateral :math:`ABCD` intersect at :math:`P`, and let those of :math:`\angle B, \angle C` intersect at :math:`Q`. Then:

.. math::

   \angle APD = 180^\circ - \tfrac{1}{2}(A + D), \qquad \angle BQC = 180^\circ - \tfrac{1}{2}(B + C),

and adding yields:

.. math::

   \angle APD + \angle BQC = 360^\circ - \tfrac{1}{2}(A + B + C + D) = 360^\circ - 180^\circ = 180^\circ.

As an exercise, state and prove the analogous theorem for the external angle bisectors.

.. rubric:: EXERCISES

1. Prove that the internal bisectors of two consecutive angles of a quadrilateral intersect at an angle equal to half the sum of the other two angles. Formulate and prove an analogous proposition for the external bisectors.
2. In quadrilateral :math:`ABCD`, let :math:`P, Q, R, S` be the midpoints of the consecutive sides, :math:`U, V` the midpoints of the diagonals, and :math:`O` any point in the plane. If rays :math:`OP, OQ, OR, OS, OU, OV` are divided in the same ratio at :math:`P', Q', R', S', U', V'`, prove that lines :math:`P'R', Q'S', U'V'` are concurrent.
3. For a given quadrilateral :math:`ABCD`, prove that the locus of a point :math:`M` satisfying:

   .. math::

      \text{area } MAB + \text{area } MCD = \text{area } MAC + \text{area } MBD

   is the straight line connecting the midpoints of the diagonals.
4. Construct a quadrilateral given the lengths of all four sides and the length of the segment joining the midpoints of its diagonals.

.. rubric:: B. THE CYCLIC QUADRILATERAL

**252. Definition.** A quadrilateral whose four vertices lie on one circle is called *inscriptible* or *cyclic*.

.. enunciation::

   **253. Theorem.** *In any cyclic quadrilateral: (a) opposite angles are supplementary; (b) the angle formed by a side and a diagonal equals the angle formed by the opposite side and the other diagonal. Conversely.*

.. enunciation::

   **254. Theorem.** *In a cyclic quadrilateral, the line connecting the midpoints of the two circumcircle arcs subtended by one pair of opposite sides is perpendicular to the line connecting the midpoints of the two arcs subtended by the other pair of opposite sides.*

Let :math:`E, F, G, H` denote the midpoints of the arcs subtended by sides :math:`AB, BC, CD, DA` of cyclic quadrilateral :math:`ABCD`, each midpoint chosen on the side of its chord opposite the remaining two vertices (for instance, :math:`E` lies on the side of chord :math:`AB` opposite :math:`C, D`). Let :math:`M` be the intersection of diagonals :math:`AC` and :math:`BD`.

The interior angle :math:`\angle AMD` is measured by half the sum of arcs :math:`AD` and :math:`BC`. Line :math:`HF` intersects diagonal :math:`BD` at an interior point :math:`S` of circle :math:`(O)`; therefore :math:`\angle HSD` is measured by half the sum of arcs :math:`HD` and :math:`BF`, making it equal to :math:`\tfrac{1}{2}\angle AMD`. Thus :math:`FH` is parallel to the internal bisector of :math:`\angle AMD`.

By the same argument, :math:`EG` is parallel to the internal bisector of :math:`\angle AMB`. Since the bisectors of supplementary angles are perpendicular, :math:`FH \perp EG`.

.. enunciation::

   **255. Ptolemy's Theorem.** *In a cyclic quadrilateral, the product of the two diagonals equals the sum of the products of the two pairs of opposite sides. Conversely.*

Consider a quadrilateral :math:`ABCD` (Fig. 76 a and b) having sides :math:`AB = a`, :math:`BC = b`, :math:`CD = c`, :math:`DA = d` and diagonals :math:`AC = x`, :math:`BD = y`. Let line :math:`m` be the reflection of side :math:`AD` across the bisector of :math:`\angle BAC`.

.. [FIG. 76a & FIG. 76b — Cyclic and non-cyclic cases for Ptolemy's Theorem with reflected ray m and auxiliary point O]

On line :math:`m` there exists a unique point :math:`O` satisfying :math:`\angle AOB = \angle ACD`. Comparing triangles :math:`ACD` and :math:`AOB`, we obtain :math:`\angle ABO = \angle ADC`. Consequently, if :math:`ABCD` is cyclic, point :math:`O` lies on line :math:`BC` (specifically on :math:`CB` produced); conversely, if :math:`O` lies on :math:`BC`, then :math:`ABCD` is immediately seen to be cyclic (Fig. 76 a).

Whether or not :math:`O` lies on :math:`BC`, triangles :math:`AOB` and :math:`ACD` are similar, giving:

.. math::

   (1) \qquad AO : AC = AB : AD = OB : CD.

Furthermore, triangles :math:`OAC` and :math:`BAD` are similar because :math:`\angle OAC = \angle BAD` and their including sides are proportional by (1); hence:

.. math::

   (2) \qquad OC : BD = AC : AD.

When :math:`ABCD` is cyclic (Fig. 76 a), :math:`O, B, C` are collinear with :math:`OC = OB + BC`. Using :math:`BC = b` together with :math:`OB = ac : d` and :math:`OC = xy : d` from (1) and (2), substitution and simplification give:

.. math::

   (3) \qquad xy = ac + bd,

which establishes the direct proposition.

When :math:`ABCD` is not cyclic (Fig. 76 b), the triangle inequality gives :math:`OC < OB + BC`, and the same substitutions yield:

.. math::

   xy < ac + bd,

so in any noncyclic quadrilateral the product of the diagonals is strictly smaller than the sum of the products of the opposite sides. Combined with the direct theorem, this proves the converse: *If the product of the diagonals of a quadrilateral equals the sum of the products of its opposite sides, then the quadrilateral is cyclic.*

.. enunciation::

   **256. Problem.** *Construct a cyclic quadrilateral given its four sides* :math:`a, b, c, d`\ *.*

The proof of § 255 suggests the following construction. Suppose :math:`b` and :math:`d` are opposite sides. Along a straight line mark off :math:`CB = b` and :math:`BO = ac : d` (Fig. 76 a). One locus for vertex :math:`A` is the circle :math:`(B, a)`. From equation (1) of § 255 we have :math:`AO = ax : d`, so:

.. math::

   AO : AC = (ax : d) : x = a : d,

which yields an Apollonian circle as a second locus for :math:`A`. Once :math:`A` is located, triangle :math:`ACD` can be completed by choosing :math:`D` on the side of :math:`AC` opposite :math:`B`, yielding the desired cyclic quadrilateral :math:`ABCD`.

The two locus circles locating vertex :math:`A` intersect in two points symmetric across line :math:`BC`. Choosing either point yields congruent figures symmetric across :math:`BC`, so the construction admits essentially one solution.

.. [FIG. 77 — Three cyclic quadrilaterals ABCD (solid), A'BCD (dashed BA'=d, A'D=a), and ABCD' (dotted AD'=c, D'C=d) inscribed in the same circumcircle]

**257. Remark.** (a) The construction above took side :math:`d` to be opposite side :math:`b`. Taking side :math:`a` or side :math:`c` opposite :math:`b` produces two other cyclic quadrilaterals. Once :math:`ABCD` has been constructed, the corresponding quadrilaterals :math:`A'BCD` and :math:`ABCD'` are readily inscribed in the same circumcircle (Fig. 77), and because each case has a unique solution (§ 256), these complete all three cases.

(b) Because arcs :math:`BAD'` and :math:`CDA'` are equal by construction (Fig. 77), their subtended chords are equal:

.. math::

   BD' = CA' = z.

Hence the three cyclic quadrilaterals :math:`ABCD`, :math:`ABCD'`, and :math:`A'BCD` share just three distinct diagonal lengths :math:`x, y, z`.

Applying Ptolemy's theorem to quadrilaterals :math:`ABCD'` and :math:`A'BCD` yields:

.. math::

   xz = ad + bc, \qquad yz = ab + cd,

from which follows:

.. math::

   x : y = (ad + bc) : (ab + cd).

The student may formulate this ratio verbally. Combining this relation with equation (3) of § 255 immediately yields explicit expressions for :math:`x` and :math:`y`.

(c) Quadrilaterals :math:`ABCD` and :math:`A'BCD` (Fig. 77) share :math:`\triangle BCD`, while triangles :math:`ABD` and :math:`A'BD` have equal corresponding sides; hence the two quadrilaterals have equal area (are equivalent). By the same reasoning, :math:`DABC` and :math:`D'ABC` are equivalent. Therefore all three cyclic quadrilaterals :math:`ABCD`, :math:`A'BCD`, and :math:`ABCD'` are equivalent.

(d) Let :math:`R` and :math:`S` denote the common circumradius and common area of :math:`ABCD`, :math:`A'BCD`, and :math:`ABCD'`. Starting from Ptolemy's relation (§ 255):

.. math::

   xy = ac + bd,

multiplying by :math:`z` and applying :math:`abc = 4RS` (§ 86) yields:

.. math::

   xyz = acz + bdz = 4R(\text{area } A'CD + \text{area } A'CB),

that is:

.. math::

   xyz = 4RS.

.. enunciation::

   **258. Theorem.** *In a cyclic quadrilateral, the four perpendiculars dropped from the midpoints of the sides onto the respectively opposite sides are concurrent.*

Let :math:`O` and :math:`J` be the circumcenter and centroid (§ 243) of cyclic quadrilateral :math:`ABCD`, and let :math:`P, Q, R, S` be the midpoints of sides :math:`AB, BC, CD, DA` (Fig. 78). Let the perpendicular :math:`SS'` from :math:`S` to :math:`BC` intersect line :math:`OJ` at :math:`M`. Since :math:`SS' \parallel OQ` (both are perpendicular to :math:`BC`) and :math:`J` is the midpoint of :math:`QS`, it follows that :math:`J` is also the midpoint of :math:`OM`.

.. [FIG. 78 — Cyclic quadrilateral ABCD in (O) with midpoints P, Q, R, S, centroid J, maltitude SS', anticenter M, and orthocenters H_a, H_d]

Consequently, :math:`SS'` passes through :math:`M`, the reflection of circumcenter :math:`O` across centroid :math:`J`. Because :math:`M` is independent of which side was chosen, all four such perpendiculars concur at :math:`M`.

**259. Remark.** The perpendicular dropped from the midpoint of either diagonal onto the other diagonal likewise passes through :math:`M`, because the segment joining the midpoints of the diagonals is also bisected by the centroid :math:`J` (§ 242).

**260. Definition.** The reflection of the circumcenter of a cyclic quadrilateral across its centroid is called the *anticenter* of the cyclic quadrilateral.

.. enunciation::

   **261. Theorem.** *The four segments connecting each vertex of a cyclic quadrilateral to the orthocenter of the triangle determined by the remaining three vertices bisect one another.*

Let :math:`H_d` and :math:`H_a` denote the orthocenters of triangles :math:`ABC` and :math:`DBC` (Fig. 78). By § 195:

.. math::

   AH_d = 2OQ = DH_a,

and both :math:`AH_d` and :math:`DH_a` are perpendicular to :math:`BC`. Consequently :math:`ADH_a H_d` is a parallelogram, so its diagonals :math:`AH_a` and :math:`DH_d` bisect each other. By the same argument, :math:`DH_d` and each of the corresponding segments :math:`BH_b, CH_c` mutually bisect each other. Hence all four segments share a common midpoint :math:`X`, which serves as the center of symmetry exchanging quadrilaterals :math:`ABCD` and :math:`H_a H_b H_c H_d`.

**262. Remark.** The common midpoint :math:`X` (§ 261) coincides with the anticenter :math:`M` of :math:`ABCD`.

In :math:`\triangle DAH_d`, midline :math:`SX` is parallel to :math:`AH_d` and hence perpendicular to :math:`BC`; therefore :math:`SX` passes through :math:`M` (§ 258). The same holds for :math:`PX, QX, RX`, establishing :math:`X = M`. Thus the anticenter :math:`M` is the center of symmetry of quadrilaterals :math:`ABCD` and :math:`H_a H_b H_c H_d`.

.. enunciation::

   **263. Theorem.** *The nine-point circles of the four triangles formed by the vertices of a cyclic quadrilateral concur at the quadrilateral's anticenter.*

Because vertex :math:`D` lies on the circumcircle of :math:`\triangle ABC` (Fig. 78), the midpoint :math:`M` of segment :math:`DH_d` connecting :math:`D` to the orthocenter :math:`H_d` of :math:`\triangle ABC` (§ 261) lies on the nine-point circle of :math:`\triangle ABC` (§ 210). The same argument applies to each of the other three triangles.

.. enunciation::

   **264. Theorem.** *The sum of the squares of the distances from the anticenter of a cyclic quadrilateral to its four vertices equals the square of the circumdiameter.*

Applying the median formula (§ 106) in :math:`\triangle MAD` (Fig. 78) yields:

.. math::

   (1) \qquad MA^2 + MD^2 = 2MS^2 + \tfrac{1}{2} AD^2.

Because :math:`MS = OQ` as opposite sides of a parallelogram, applying the Pythagorean theorem in right triangle :math:`OQB` with circumradius :math:`R` of :math:`ABCD` transforms equation (1) into:

.. math::

   MA^2 + MD^2 = 2R^2 + \tfrac{1}{2} AD^2 - \tfrac{1}{2} BC^2.

Forming the three analogous equations for sides :math:`AB, BC, CD` and adding all four identities cancels the squared side terms and establishes the theorem.

.. enunciation::

   **265. Theorem.** *The incenters of the four triangles determined by the vertices of a cyclic quadrilateral are the vertices of a rectangle.*

.. [FIG. 79 — Cyclic quadrilateral ABCD with arc midpoints E, F, G, H, circles (F, FB) and (H, HA), incenter rectangle A'B'C'D', and collinear excenters B_c, C_b, A_d, D_a]

Let :math:`E, F, G, H` denote the midpoints of the circumcircle arcs subtended by sides :math:`AB, BC, CD, DA` of cyclic quadrilateral :math:`ABCD` (Fig. 79).

Incenters :math:`D'` and :math:`A'` of triangles :math:`ABC` and :math:`DBC` lie on the angle bisectors :math:`AF, DF` of :math:`\angle BAC, \angle BDC` and on circle :math:`(F, FB)` (§§ 116, 122). Hence :math:`\triangle FA'D'` is isosceles, so its base :math:`A'D'` is perpendicular to the bisector :math:`FH` of :math:`\angle A'FD'`. By symmetry, line :math:`FH` is also perpendicular to segment :math:`B'C'` joining the incenters :math:`B', C'` of triangles :math:`CAD` and :math:`BAD`.

Analogously, line :math:`EG` is perpendicular to both :math:`A'B'` and :math:`C'D'`. Because :math:`FH \perp EG` (§ 254), the four incenters form a rectangle :math:`A'B'C'D'`.

.. enunciation::

   **266. Theorem.** *Among the four triangles formed by the vertices of a cyclic quadrilateral, select the three triangles sharing a given vertex. The three excenters corresponding to that vertex in these three triangles, together with the incenter of the fourth triangle, form the vertices of a rectangle.*

Denote the excenters of triangles :math:`ABC`, :math:`BCD`, :math:`CDA`, and :math:`DAB` by :math:`D_a, D_b, D_c`; :math:`A_b, A_c, A_d`; :math:`B_a, B_c, B_d`; and :math:`C_a, C_b, C_d`, respectively, so that :math:`A_b` is the excenter opposite :math:`B` in :math:`\triangle BCD`, and similarly for the rest (Fig. 79).

On circle :math:`(F, FB)`, the pairs :math:`(D', D_a)` and :math:`(A', A_d)` are diametrically opposite (§ 122); consequently :math:`D'A'D_a A_d` is a rectangle, placing :math:`A_d` on line :math:`C'D'` and :math:`D_a` on line :math:`B'A'` (§ 265). Applying the same argument to circle :math:`(H, HA)` places :math:`B_c` on :math:`D'C'` and :math:`C_b` on :math:`A'B'`, yielding two collinear quadruples: :math:`A', B', C_b, D_a` and :math:`C', D', A_d, B_c`.

Similarly, circles :math:`(E, EA)` and :math:`(G, GC)` place two additional excenters on each of lines :math:`A'D'` and :math:`B'C'`. Repeating these considerations establishes the theorem.

.. enunciation::

   **267. Theorem.** *The sixteen tritangent centers of the four triangles formed by the vertices of a cyclic quadrilateral lie four by four on eight lines, partitioned into two mutually perpendicular sets of four parallel lines.*

This result encapsulates the preceding two theorems (§§ 265, 266).

.. rubric:: EXERCISES

1. Prove that in a cyclic quadrilateral, the distances from the intersection of the diagonals to any pair of opposite sides are proportional to the lengths of those sides.
2. In cyclic quadrilateral :math:`ABCD`, let the perpendicular to :math:`AB` at :math:`A` intersect :math:`CD` at :math:`A'`, and let the perpendicular to :math:`CD` at :math:`C` intersect :math:`AB` at :math:`C'`. Prove that :math:`A'C' \parallel BD`.
3. Inscribe in a given circle a quadrilateral given the lengths of its diagonals and the angle between them.
4. Prove that the perpendicular dropped from the intersection of two opposite sidelines (produced) of a cyclic quadrilateral onto the segment joining the midpoints of those two sides passes through the anticenter of the quadrilateral.
5. Prove that the anticenter of a cyclic quadrilateral coincides with the orthocenter of the triangle formed by the midpoints of the two diagonals and the point of intersection of the diagonals.
6. Prove that the anticenter of a cyclic quadrilateral is collinear with the two reflections of the circumcenter across a pair of opposite sides.

7. Let :math:`H_a, H_b, H_c, H_d` be the orthocenters of the four triangles formed by the vertices of cyclic quadrilateral :math:`ABCD`. Prove that the vertices :math:`A, B, C, D` are, reciprocally, the orthocenters of the four triangles formed by :math:`H_a, H_b, H_c, H_d`.
8. Prove that for any point on the circumcircle of a cyclic quadrilateral, the product of its distances to one pair of opposite sides equals the product of its distances to the other pair of opposite sides.
9. Prove that the four segments connecting each vertex of a cyclic quadrilateral to the nine-point center of the triangle formed by the remaining three vertices are concurrent.
10. Show that the four nine-point centers of the four triangles determined by the vertices of a cyclic quadrilateral lie on a circle.
11. If three vertices of a variable cyclic quadrilateral remain fixed, find the locus of: (a) its centroid; (b) its anticenter.
12. Let :math:`a, b, c, d` denote the side lengths and :math:`S` the area of a cyclic quadrilateral, with semiperimeter :math:`p = \tfrac{1}{2}(a + b + c + d)`. Prove Brahmagupta's formula:

    .. math::

       S^2 = (p - a)(p - b)(p - c)(p - d).

.. rubric:: C. OTHER QUADRILATERALS

**268. Definition.** A quadrilateral is called *circumscriptible* when all four of its sides are tangent to a single circle.

.. enunciation::

   **269. Theorem.** *In any circumscriptible quadrilateral, the sums of the two pairs of opposite sides are equal.*

Letting :math:`p, q, r, s` denote the lengths of the tangent segments drawn from the four vertices to the inscribed circle, each sum of opposite sides directly equals :math:`p + q + r + s`.

.. enunciation::

   **270. Converse Theorem.** *If the sum of one pair of opposite sides of a quadrilateral equals the sum of the remaining two sides, then the quadrilateral is circumscriptible.*

Assume quadrilateral :math:`ABCD` (Fig. 80) satisfies:

.. math::

   (1) \qquad AB + CD = AD + BC.

If two adjacent sides of :math:`ABCD` are equal, equation (1) forces the other two adjacent sides to be equal as well, making the proof immediate. Assuming instead that :math:`AB > BC`, relation (1) gives:

.. math::

   (2) \qquad AB - BC = AD - CD.

Choose point :math:`P` between :math:`A` and :math:`B` and point :math:`Q` between :math:`A` and :math:`D` so that:

.. math::

   BP = BC, \qquad DQ = DC;

it then follows from (2) that:

.. math::

   AP = AQ.

----

See :ref:`Commentary on Chapter IV: The Quadrilateral <ch04-the-quadrilateral-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
