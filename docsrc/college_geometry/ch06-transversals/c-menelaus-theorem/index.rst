:layout: book
:type: section
:order: 3
:title: Section C — Menelaus' Theorem
:folio: 0172
:page: 153
:folios: 0172, 0173, 0174, 0175, 0176, 0177
:pages: 153–158
:excerpt: Proves Menelaus of Alexandria's  Sphaerica transversal theorem and its converse (§§ 310–325), turning collinearity proofs across synthetic geometry into concise products of three signed ratios.
:card_image: hero.svg
:media_style: vector

.. _ch06-transversals-c-menelaus-theorem:

Section C — Menelaus' Theorem
=============================

.. rubric:: Chapter VI: Transversals • Articles §§ 310–325 (Folios 0172–0177, pp. 153–158)

.. picture:: hero.svg
   :alt: Triangle ABC with concurrent cevians AX, BY, CZ at Gergonne point Ge and Menelaus transversal UZY
   :caption: Ceva Concurrency at Gergonne Point X(7) and Harmonic Menelaus Transversal

Proves :person:`Menelaus of Alexandria's <menelaus>` *Sphaerica* transversal theorem and its converse (**§§ 310–325**), turning collinearity proofs across synthetic geometry into concise products of three signed ratios.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 310–313 — Menelaus' Theorem & Converse**: Points :math:`L, M, N` on sidelines :math:`BC, CA, AB` are collinear if and only if :math:`\frac{BL}{LC} \cdot \frac{CM}{MA} \cdot \frac{AN}{NB} = -1`.
* **§§ 314–320 — Bisector Traces & Tangential Axis**: Immediate proofs that the three external angle-bisector feet (and two internal with one external) are collinear, and that tangents to the circumcircle at :math:`A, B, C` meet the opposite sides in three collinear points (the Lemoine axis).
* **§§ 321–325 — Similitude Axes & Pascal's Hexagon**: Proves :person:`Monge's <monge>` theorem on the collinearity of external centers of similitude of three circles and Pascal's theorem for a hexagon inscribed in a circle.

Constructive & Symbolic Connections
-----------------------------------

Directly powers projective collinearity verification in ``geometor/pappus`` (Pappus's and Pascal's hexagon theorems).

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

or, multiplying these two relations by :math:`BC, CA`, respectively, and adding:

.. math::

   \begin{aligned}
   PA^2 \cdot BC + PB^2 \cdot CA &= PC^2(BC + CA) + CA^2 \cdot BC + BC^2 \cdot CA \\
                                 &= PC^2(BC + CA) + BC \cdot CA(CA + BC) \\
                                 &= (PC^2 + BC \cdot CA)(BC + CA) \\
                                 &= (PC^2 + BC \cdot CA)(-AB),
   \end{aligned}

which is the required formula (1).

(b) If :math:`P` lies on the line :math:`ABC`, we have, applying the formula (1) to any point :math:`Q` of the perpendicular to :math:`ABC` at the point :math:`P`:

.. math::

   (2) \qquad QA^2 \cdot BC + QB^2 \cdot CA + QC^2 \cdot AB + BC \cdot CA \cdot AB = 0.

Now :math:`QA^2 = QP^2 + PA^2`, :math:`QB^2 = QP^2 + PB^2`, :math:`QC^2 = QP^2 + PC^2`. Substituting into (2) and remembering that :math:`AB + BC + CA = 0` we obtain the formula (1).

.. rubric:: EXERCISES

1. Apply Stewart's formula to derive expressions for the lengths of the medians, the internal angle bisectors, etc., of a triangle.
2. Prove that in a right triangle, the sum of the squares of the distances from the right-angle vertex to the two trisection points of the hypotenuse equals :math:`\frac{5}{9}` of the square of the hypotenuse.
3. Let :math:`H, G, O, I` denote respectively the orthocenter, centroid, circumcenter, and incenter of a triangle with circumradius :math:`R` and inradius :math:`r`. Prove that:

   .. math::

      HI^2 + 2\,OI^2 = 3(IG^2 + 2\,OG^2), \qquad 3\!\left(IG^2 + \frac{1}{2}\,HG^2\right) - IH^2 = 2R(R - 2r).

4. Let a line through vertex :math:`A` of an equilateral triangle :math:`ABC` intersect side :math:`BC` at :math:`F` and the circumcircle at :math:`M`. Prove that:

   .. math::

      \frac{1}{MF} = \frac{1}{MB} + \frac{1}{MC}.

.. rubric:: C. MENELAUS' THEOREM

**309. Observation.** A transversal cuts either two interior sides of a triangle and the extension of the third side (Fig. 87 *a*), or the extensions of all three sides (Fig. 87 *b*).

The point of intersection (trace) of the transversal on a sideline, paired with the two vertices lying on that sideline, determines two segments. The resulting six segments on the three sidelines of the triangle partition into two sets of three nonconsecutive segments—meaning no two segments within the same set share a common endpoint.

.. rubric:: Fig. 87a

.. rubric:: Fig. 87b

**310. Menelaus' Theorem.** *The six segments determined by a transversal on the sides of a triangle are such that the product of three nonconsecutive segments is equal to the product of the remaining three.*

Let :math:`L, M, N` be the traces of the transversal :math:`LMN` on the sides :math:`BC, CA, AB` of the triangle :math:`ABC` (Fig. 87 *a* and *b*), and let the parallel through :math:`C` to the opposite side :math:`AB` meet :math:`LMN` in :math:`D`. From the two pairs of similar triangles :math:`NBL` and :math:`DCL`, :math:`MAN` and :math:`MDC` we have:

.. math::

   BL \cdot DC = LC \cdot NB, \qquad CM \cdot AN = MA \cdot DC;

hence, multiplying and simplifying:

.. math::

   BL \cdot CM \cdot AN = LC \cdot NB \cdot MA,

which proves the proposition.

**311. Remark I.** It is often preferable to express Menelaus' relation in ratio form:

.. math::

   \text{(m)} \qquad \frac{AN}{NB} \cdot \frac{BL}{LC} \cdot \frac{CM}{MA} = 1.

One writes formula (m) effortlessly by traversing the perimeter of triangle :math:`ABC` in a consistent rotational sense: on each side, take first the segment from the vertex to the transversal's point of section, and second the segment from that point of section to the next vertex on that side, continuing cyclically until returning to the starting vertex.

**312. Remark II.** When the segments in (m) are treated as directed segments read in this cyclic order, by § 309 either one ratio is negative and two are positive (two internal cuts, one external cut), or all three ratios are negative (three external cuts). In either case, the product holds both in magnitude and in sign:

.. math::

   \text{(m')} \qquad \frac{AN}{NB} \cdot \frac{BL}{LC} \cdot \frac{CM}{MA} = -1.

**313. Converse Theorem.** *If three points* :math:`L, M, N` *chosen respectively on the sidelines* :math:`BC, CA, AB` *of a triangle* :math:`ABC` *divide those sides into six directed segments such that the products of the two sets of three nonconsecutive segments are equal in magnitude and opposite in sign, then* :math:`L, M, N` *are collinear.*

Assume :math:`L, M, N` on the sides :math:`BC, CA, AB` of triangle :math:`ABC` satisfy formula (m'). If :math:`L, M, N` were not collinear, let :math:`K` be the point where the line :math:`MN` meets side :math:`BC`. By the direct Menelaus theorem (§ 312),

.. math::

   \frac{AN}{NB} \cdot \frac{BK}{KC} \cdot \frac{CM}{MA} = -1.

Comparing this identity with (m') gives, both in magnitude and in sign:

.. math::

   BL : LC = BK : KC.

Thus :math:`K` and :math:`L` divide the directed segment :math:`BC` in the same signed ratio, so :math:`K` coincides with :math:`L`, proving collinearity.

**314. Theorem.** *(a) The external angle bisectors of a triangle intersect the opposite sidelines in three collinear points.*

*(b) Two internal angle bisectors and the external angle bisector of the third angle intersect the opposite sidelines in three collinear points.*

(a) Let :math:`U', V', W'` denote the traces of the external bisectors of angles :math:`A, B, C` on the opposite sidelines :math:`BC, CA, AB`. By the angle-bisector theorem,

.. math::

   BU' : U'C = c : b, \qquad CV' : V'A = a : c, \qquad AW' : W'B = b : a.

The product of these three unsigned ratios is :math:`1` (and since all three divisions are external, the signed product is :math:`-1`), establishing collinearity by § 313.

The proof of (b) proceeds analogously.

**315. Remark.** The six angle bisectors (internal and external) of a triangle cut the opposite sidelines in six points lying by threes on four straight lines.

**316. Corollary.** *The sidelines of the orthic triangle intersect the corresponding sidelines of the reference triangle in three collinear points* (§ 193).

**317. Definition.** The line containing these three intersection points (§ 316) is called the *orthic axis* of the triangle.

**318. Theorem.** *The lines tangent to the circumcircle of a triangle at its three vertices intersect the opposite sidelines in three collinear points.*

.. rubric:: Fig. 88

Let :math:`L, M, N` (Fig. 88) denote the traces on sidelines :math:`BC, CA, AB` of the tangents to the circumcircle of :math:`ABC` drawn at vertices :math:`A, B, C`. Since both :math:`\angle LAB` and :math:`\angle C` are measured by half of arc :math:`AB`, triangles :math:`ALB` and :math:`ALC` are similar, yielding:

.. math::

   AL : LC = AB : AC, \qquad \text{or} \qquad AL^2 : LC^2 = AB^2 : AC^2.

By the tangent-secant relation :math:`AL^2 = LB \cdot LC`, this reduces to:

.. math::

   BL : LC = c^2 : b^2.

Analogously,

.. math::

   CM : MA = a^2 : c^2, \qquad AN : NB = b^2 : a^2;

therefore :math:`L, M, N` are collinear (§ 313).

**319. Remark.** This proof incidentally establishes that the tangent to the circumcircle at any vertex of a triangle divides the opposite side externally in the ratio of the squares of the two adjacent sides.

**320. Definition.** The triangle bounded by the three tangents to the circumcircle of a given triangle at its vertices is called the *tangential triangle* of the given triangle.

**321. Theorem.** *The isotomic points of three collinear points on the sidelines of a triangle are themselves collinear.*

If :math:`L, M, N` are three collinear points on sides :math:`BC, CA, AB` of triangle :math:`ABC`, then by § 310:

.. math::

   \frac{BL}{LC} \cdot \frac{CM}{MA} \cdot \frac{AN}{NB} = -1.

Let :math:`L', M', N'` be the isotomic points of :math:`L, M, N`; then

.. math::

   CL' : L'B = BL : LC, \qquad BN' : N'A = AN : NB, \qquad AM' : M'C = CM : MA,

whence the collinearity of :math:`L', M', N'` follows immediately by § 313.

**322. Definition.** Two transversals related in this manner, such as :math:`LMN` and :math:`L'M'N'`, are called *reciprocal transversals*.

**323. Problem.** *Construct two lines of given directions that are reciprocal transversals with respect to a given triangle.*

Let :math:`ABC` (Fig. 89) be the given triangle, and let the line through :math:`A` with given direction :math:`d` intersect the lines through :math:`B` and :math:`C` having given direction :math:`d'` at the points :math:`P` and :math:`Q`.

.. rubric:: Fig. 89

If :math:`B', C'` denote the midpoints of :math:`AC, AB`, respectively, then the intersection :math:`L = (PC', QB')` lies on both required transversals. Indeed, because :math:`L` is collinear with :math:`Q` and :math:`B'`, the lines through :math:`L` parallel to :math:`QA` and :math:`QC` intercept two isotomic points on side :math:`AC`; an analogous argument applies to side :math:`AB`.

.. rubric:: Fig. 90

**324. Theorem.** *If the pairs of points* :math:`D, D'`; :math:`E, E'`; :math:`F, F'` *are isotomic on the sides* :math:`BC, CA, AB` *of triangle* :math:`ABC`, *then the two triangles* :math:`DEF` *and* :math:`D'E'F'` *are equivalent (equal in area).*

Let the lines :math:`EF` and :math:`E'F'` (Fig. 90) intersect sideline :math:`BC` at :math:`G` and :math:`G'`. The perpendicular distances from :math:`C` and :math:`D` to the base line :math:`EF` are proportional to :math:`GC` and :math:`GD`; consequently,

.. math::

   \text{area } CEF : \text{area } DEF = GC : GD,

and, similarly:

.. math::

   \text{area } BE'F' : \text{area } D'E'F' = G'B : G'D'.

From the reciprocal transversals :math:`EF, E'F'` we have:

.. math::

   GC = G'B, \qquad GD = G'D';

hence:

.. math::

   \text{area } CEF : \text{area } DEF = \text{area } BE'F' : \text{area } D'E'F'.

Now:

.. math::

   \text{area } CEF = FEC = FAE' = E'AF = E'F'B;

hence the areas :math:`DEF, D'E'F'` are equal.

.. rubric:: EXERCISES

1. The median :math:`AA'` of triangle :math:`ABC` intersects side :math:`B'C'` of the medial triangle :math:`A'B'C'` at :math:`P`, and line :math:`CP` intersects :math:`AB` at :math:`Q`. Prove that :math:`AB = 3\,AQ`.
2. Prove that if a line through the centroid :math:`G` of triangle :math:`ABC` intersects :math:`AB` at :math:`M` and :math:`AC` at :math:`N`, then both in magnitude and in sign: :math:`AN \cdot MB + AM \cdot NC = AM \cdot AN`.
3. Prove that two perpendicular (orthogonal) Simson lines of a triangle are reciprocal transversals.
4. Prove that the triangle whose vertices are the points of contact of the sides of a given triangle with the three corresponding excircles has the same area as (is equivalent to) the triangle formed by the points of contact of the sides with the inscribed circle.

5. The sidelines :math:`BC, CA, AB` of triangle :math:`ABC` are cut by two transversals :math:`PQR` and :math:`P'Q'R'` in the respective pairs of points :math:`P, P'`; :math:`Q, Q'`; :math:`R, R'`. Prove that the three points :math:`X = (BC, QR')`, :math:`Y = (CA, RP')`, and :math:`Z = (AB, PQ')` are collinear.
6. Prove that the orthogonal projections of a point on the circumcircle of a cyclic quadrilateral onto its four sidelines divide those sides into eight segments such that the product of four nonconsecutive segments equals the product of the remaining four. *Hint.* Treat the Simson lines as transversals.
7. A circle whose center is equidistant from vertices :math:`A` and :math:`B` of triangle :math:`ABC` intersects sides :math:`BC` and :math:`AC` in pairs of points :math:`P, P'` and :math:`Q, Q'`, respectively. Prove that the lines :math:`PQ` and :math:`P'Q'` meet side :math:`AB` in two isotomic points.
8. Equal segments :math:`AE` and :math:`AF` are laid off along sides :math:`AB` and :math:`AC` of triangle :math:`ABC`. Prove that the median issued from :math:`A` divides segment :math:`EF` in the ratio of the sides :math:`AC` and :math:`AB`.

.. rubric:: D. CEVA'S THEOREM

**325. Observation.** If a point :math:`S` lies inside triangle :math:`ABC`, the traces :math:`L, M, N` of lines :math:`AS, BS, CS` on sides :math:`BC, CA, AB` divide all three sides internally (Fig. 91 *a*); if :math:`S` lies outside :math:`ABC`, one of the points :math:`L, M, N` divides its corre-

----

See :ref:`Commentary on Chapter VI: Transversals <ch06-transversals-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
