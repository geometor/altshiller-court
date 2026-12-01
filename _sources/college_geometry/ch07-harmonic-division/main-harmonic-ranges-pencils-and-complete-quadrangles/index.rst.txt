:layout: book
:type: section
:order: 1
:title: Harmonic Ranges, Pencils, and Complete Quadrangles
:folio: 0185
:page: 166
:folios: 0185, 0186, 0187, 0188, 0189, 0190
:pages: 166–171
:excerpt: Elevates harmonic division  (§§ 345–357, Folios 0185–0190, pp. 166–171) from a metric segment ratio to the fundamental projective invariant of harmonic pencils, complete quadrangles, and complete quadrilaterals (Pappus VII , Chasles ).
:card_image: hero.svg
:media_style: vector

.. _ch07-harmonic-division-main-harmonic-ranges-pencils-and-complete-quadrangles:

Harmonic Ranges, Pencils, and Complete Quadrangles
==================================================

.. rubric:: Chapter VII: Harmonic Division • Articles §§ 345–357 (Folios 0185–0190, pp. 166–171)

.. picture:: hero.svg
   :alt: Complete quadrangle KLMN whose sides meet line AB in harmonic conjugates A, C, B, D
   :caption: Complete Quadrangle KLMN Generating Harmonic Range (A, B; C, D) = −1 by Straightedge Alone

Elevates :term:`harmonic division <harmonic-division>` (**§§ 345–357**, Folios ``0185``–``0190``, pp. ``166``–``171``) from a metric segment ratio to the fundamental projective invariant of harmonic pencils, complete quadrangles, and complete quadrilaterals (:cite:`Pappus VII <pappus:collection:VII>`, :cite:`Chasles <chl>`).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 345–349 — Algebraic & Midpoint Characterizations**: Proves the equivalence of :math:`(A,B;C,D) = -1` with the harmonic mean :math:`\frac{2}{AB} = \frac{1}{AC} + \frac{1}{AD}` and :person:`Newton's <newton>` midpoint relation :math:`MA^2 = MB^2 = MC \cdot MD`.
* **§§ 350–353 — Harmonic Pencils & Gauss–Newton Line**: Any transversal cuts a harmonic pencil :math:`O(ABCD)` in four harmonic points; a transversal parallel to one ray is bisected by the other three; midpoints of the three diagonals of a :term:`complete quadrilateral <complete-quadrilateral>` are collinear (:person:`Gauss <gauss>`–:person:`Newton <newton>` line).
* **§§ 354–357 — Complete Quadrangle & Straightedge Harmonic Construction**: Opposite sides of a complete quadrangle meet a diagonal line in harmonic conjugates, constructing the fourth harmonic point with the straightedge alone!

Constructive & Symbolic Connections
-----------------------------------

Directly unites ``geometor/pappus`` (projective cross-ratio invariance) and ``geometor/divine`` (automated detection of harmonic and golden ranges), illustrated in the ``harmonic_quadrangle`` hero figure.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: VII · HARMONIC DIVISION

**345. Definition.** Suppose points :math:`C, D` divide segment :math:`AB` internally and externally in the same ratio (§ 54). Treating the segments along line :math:`ABCD` as directed segments (§ 306) and expressing the division ratios of :math:`AB` by :math:`C, D` as

.. math::

   AC : CB, \qquad AD : DB,

the first ratio is positive and the second is negative. Consequently, both in magnitude and in sign:

.. math::

   \begin{aligned}
   \text{(a)} \qquad &(AC : CB) + (AD : DB) = 0, \\
   \text{(b)} \qquad &\frac{AC}{CB} = -\frac{AD}{DB}, \qquad \text{or} \qquad \frac{AC}{CB} : \frac{AD}{DB} = -1.
   \end{aligned}

Relation (b) is commonly abbreviated by the symbol :math:`(ABCD) = -1`, and the four points are said to constitute a *harmonic range*.

**346. Theorem.** *When the segments of a harmonic range* :math:`(ABCD) = -1` *are measured from the midpoint* :math:`O` *of segment* :math:`AB`, *we have, both in magnitude and in sign:*

.. math::

   \text{(c)} \qquad OC \cdot OD = OA^2.

From formula (b) by componendo and dividendo we obtain:

.. math::

   \text{(d)} \qquad \frac{AC + CB}{AC - CB} = \frac{AD - DB}{AD + DB}.

Applying the directed-segment identities of §§ 306, 307, we have, both in magnitude and in sign:

.. math::

   \text{(e)} \qquad
   \begin{cases}
   AC + CB = AB = AD + DB = 2\,AO, \\
   AC - CB = (AO + OC) - (CO + OB) = 2\,OC, \\
   AD - DB = (AO + OD) - (DO + OB) = 2\,OD.
   \end{cases}

Substituting relations (e) into (d) yields formula (c).

**347. Converse Theorem.** *If* :math:`O` *is the midpoint of segment* :math:`AB`, *and* :math:`C, D` *are two points on line* :math:`AB` *satisfying* :math:`OC \cdot OD = OA^2` *both in magnitude and in sign, then* :math:`(ABCD)` *forms a harmonic range.*

Indeed, substituting relations (e) into the hypothesis recovers (d), from which (b) follows directly.

**348. Theorem.** *When all segments of a harmonic range* :math:`(ABCD)` *are measured from one of its points, say* :math:`B`, *we have, both in magnitude and in sign:*

.. math::

   \text{(f)} \qquad \frac{2}{BA} = \frac{1}{BC} + \frac{1}{BD}.

Rewriting formula (b) (§ 345) via :math:`AC = AB + BC` and :math:`AD = AB + BD` gives

.. math::

   \frac{AB + BC}{CB} = -\frac{AB + BD}{DB};

hence

.. math::

   -1 + (BA : BC) = 1 - (BA : BD),

from which (f) follows immediately.

**349. Converse Theorem.** If four collinear points :math:`A, B, C, D` satisfy relation (f) for their directed segments :math:`BA, BC, BD`, then the four points form a harmonic range.

This converse follows immediately by reversing the algebraic steps of § 348.

**350. Problem.** *Construct a pair of points that harmonically separates each of two given pairs of collinear points.*

Take the two given pairs :math:`A, B` and :math:`C, D` (Fig. 94) together with an arbitrary point :math:`X` off the line :math:`AB`, and draw the two circles :math:`XAB` and :math:`XCD`, which intersect again at a second point :math:`Y`. Let :math:`R` be the intersection of line :math:`XY` with line :math:`AB`, and let :math:`RZ` be a tangent from :math:`R` to circle :math:`XAB`. The circle centered at :math:`R` with radius :math:`RZ` intersects line :math:`AB` in the two required points :math:`P, Q`.

Indeed, by power of a point:

.. math::

   RP^2 = RZ^2 = RX \cdot RY = RA \cdot RB = RC \cdot RD;

since :math:`R` is the midpoint of :math:`PQ`, the pair :math:`P, Q` harmonically separates both :math:`A, B` and :math:`C, D` (§ 346).

.. rubric:: Fig. 94

*Discussion.* For the problem to admit a real solution, the point :math:`R` must lie outside the circles :math:`XAB` and :math:`XCD`. This condition holds whenever the segments :math:`AB` and :math:`CD` are completely disjoint, or one lies wholly inside the other, and fails when the two segments overlap (separate each other). The line :math:`XY` is parallel to :math:`AB` if and only if :math:`AB` and :math:`CD` share the same midpoint.

Whenever a solution exists, it is unique.

.. rubric:: EXERCISES

1. Let four collinear points :math:`O, A, C, D` satisfy :math:`OA^2 = OC \cdot OD` both in magnitude and in sign. Prove that the symmetric image of :math:`A` across :math:`O` is the harmonic conjugate of :math:`A` with respect to :math:`C, D`.
2. In parallelogram :math:`MDOM'`, vertex :math:`O` is connected to the midpoint :math:`C` of :math:`MM'`, and the internal and external bisectors of :math:`\angle COD` meet line :math:`MD` at :math:`A` and :math:`B`. Prove that :math:`MD^2 = MA \cdot MB`.
3. If :math:`C, D` divide segment :math:`AB` harmonically and :math:`O` is the midpoint of :math:`AB`, prove that:

   .. math::

      OC^2 + OD^2 = CD^2 + 2\,OA^2.

4. Given :math:`(ABCD) = -1`, let :math:`A'` and :math:`B'` be the harmonic conjugates of :math:`D` with respect to the pairs :math:`A, C` and :math:`B, C`, respectively. Prove that :math:`(A'B'CD) = -1`. *Hint.* Apply formula (f) (§ 348).
5. If :math:`(ABCD) = -1` and :math:`M` is the midpoint of :math:`AB`, prove that:

   .. math::

      \frac{1}{CA \cdot CB} + \frac{1}{DA \cdot DB} = \frac{1}{MA \cdot MB}.

6. If :math:`(ACBD) = -1`, prove that:

   .. math::

      \frac{1}{BC} = \frac{1}{AB} + \frac{1}{AD} + \frac{1}{CD}.

7. If :math:`(ABCD) = -1` and :math:`O` is the midpoint of segment :math:`AB`, prove that :math:`DA \cdot DB = DC \cdot DO`.

8. Let four points :math:`A, B, C, D` lie in order along a straight line. Prove that the locus of a point at which segments :math:`AB` and :math:`CD` subtend equal angles is the circle whose diameter has as its endpoints the common harmonic conjugate pair separating both :math:`A, D` and :math:`B, C`.

**351. Theorem.** *Given a harmonic range* :math:`(ABCD) = -1` *and a point* :math:`O` *off the line* :math:`AB`, *if the line through* :math:`B` *parallel to* :math:`OA` *meets rays* :math:`OC, OD` *at* :math:`P, Q`, *then* :math:`PB = BQ`.

From the two pairs of similar triangles :math:`OAC \sim PCB` and :math:`OAD \sim BQD` (Fig. 95) we obtain:

.. math::

   \text{(p)} \qquad AO : PB = AC : CB, \qquad AO : BQ = AD : BD.

Because :math:`(ABCD) = -1`, the two right-hand ratios are equal in magnitude, whence :math:`PB = BQ`.

**352. Converse Theorem.** *Given four collinear points* :math:`A, B, C, D` *and a point* :math:`O` *outside their line, if the parallel through* :math:`B` *to* :math:`OA` *meets* :math:`OC, OD` *at* :math:`P, Q` *with* :math:`PB = BQ`, *then* :math:`(ABCD) = -1`.

From the same similar triangles we again have relations (p). Because :math:`PB = BQ`, the left-hand sides of (p) are equal, so their right-hand sides are equal as well (with opposite signs of division), establishing :math:`(ABCD) = -1`.

.. rubric:: Fig. 95

**353. Theorem.** *Given* :math:`(ABCD) = -1` *and a point* :math:`O` *off the line* :math:`AB`, *any transversal intersects the four rays* :math:`OA, OB, OC, OD` *in four harmonic points.*

Let :math:`A'B'C'D'` be any transversal (Fig. 95), and draw parallels to :math:`OA` through :math:`B` and :math:`B'` intersecting :math:`OC, OD` at :math:`P, Q` and :math:`P', Q'`, respectively. By similar triangles:

.. math::

   PB : P'B' = OB : OB' = BQ : B'Q'.

Since :math:`(ABCD) = -1`, § 351 yields :math:`PB = BQ`, whence :math:`P'B' = B'Q'`, and therefore :math:`(A'B'C'D') = -1` by § 352.

**354. Definitions.** Four concurrent lines :math:`OA, OB, OC, OD` intersected by one transversal—and hence by every transversal (§ 353)—in four harmonic points are said to constitute a *harmonic pencil*. Each line is a *ray* of the pencil, and :math:`O` is its *center* (or *vertex*). The pairs :math:`OA, OB` and :math:`OC, OD` are *pairs of conjugate rays*, and :math:`OC, OD` are *harmonically conjugate* with respect to (or *harmonically separated* by) :math:`OA, OB`. Such a pencil is denoted by :math:`O(ABCD) = -1` or :math:`O(AB, CD)`.

**355. Theorem.** *If two conjugate rays of a harmonic pencil are perpendicular (rectangular), then they bisect the interior and exterior angles formed by the remaining two rays of the pencil.*

Given :math:`O(ABCD) = -1` (Fig. 96), draw a line parallel to :math:`OA` intersecting rays :math:`OB, OC, OD` at :math:`F, G, H`, respectively. By § 351 we have :math:`GF = FH`. When :math:`OA \perp OB`, it follows that :math:`OF \perp GH`, so triangle :math:`OGH` is isosceles with altitude-median :math:`OF`, proving that :math:`OB` and :math:`OA` bisect the angles between :math:`OC` and :math:`OD`.

.. rubric:: Fig. 96

**356. Theorem.** *If* :math:`(ABCD) = -1`, :math:`(A'B'C'D') = -1`, *and the three lines* :math:`AA', BB', CC'` *concur at a point* :math:`O`, *then line* :math:`DD'` *also passes through* :math:`O`.

Because :math:`(ABCD) = -1`, the intersection of line :math:`OD` with line :math:`A'B'` must be the harmonic conjugate of :math:`C'` with respect to :math:`A', B'` (§ 353), and therefore coincides with :math:`D'`; hence :math:`DD'` passes through :math:`O`.

**357. Corollary.** *If* :math:`(ABCD) = -1` *and* :math:`(AB'C'D') = -1` *lie on two distinct lines* :math:`AB` *and* :math:`AB'` *sharing vertex* :math:`A`, *then the three lines* :math:`BB', CC', DD'` *are concurrent.*

.. rubric:: EXERCISES

1. Construct the harmonic conjugate of ray :math:`OC` with respect to rays :math:`OA, OB`.
2. In triangle :math:`ABC`, prove that :math:`A(OHII_b) = -1`.
3. Prove that on a given straight line there exists, in general, a unique point such that the angle formed by the lines joining it to two given points is bisected by the given line.

4. Given a harmonic range :math:`(ABCD) = -1`, perpendiculars erected to line :math:`CD` at :math:`C` and :math:`D` intersect a transversal through :math:`A` at :math:`P` and :math:`Q`, respectively. Prove that :math:`AB` bisects :math:`\angle PBQ`.
5. Prove that: (a) lines through a given point parallel to the four rays of a harmonic pencil form a harmonic pencil; (b) lines through a given point perpendicular to the four rays of a harmonic pencil form a harmonic pencil; (c) the reflections of the four rays of a harmonic pencil across a given axis form a harmonic pencil. *Hint.* Establish by superposition.
6. Prove that the lines connecting any point on a circle to the endpoints of a chord divide harmonically the diameter perpendicular to that chord.
7. In parallelogram :math:`ABCD`, line :math:`AE` is drawn parallel to diagonal :math:`BD`. Prove that :math:`A(ECBD) = -1`.
8. Let :math:`A', B', C'` be the midpoints of sides :math:`BC, CA, AB` of triangle :math:`ABC`. Prove that ray :math:`A'A` is the harmonic conjugate of ray :math:`A'C` with respect to rays :math:`A'B'` and :math:`A'C'`.
9. Let :math:`AD` and :math:`AA'` be the altitude and median from vertex :math:`A` of triangle :math:`ABC`. Parallels through :math:`A'` to sides :math:`AB` and :math:`AC` meet line :math:`AD` at :math:`P` and :math:`Q`, respectively. Prove that :math:`(ADPQ) = -1`.
10. Using standard triangle notation for :math:`ABC`, let line :math:`DF` intersect altitude :math:`BE` at :math:`K`, and let line :math:`EF` intersect side :math:`BC` at :math:`M`. Prove that :math:`(BHKE) = -1` and :math:`(BCDM) = -1`.
11. Through a given point, construct a transversal whose intersections with three given straight lines (whether concurrent or not) form a harmonic range together with the given point.
12. The tangent to a circle at a point :math:`C` intersects an extended diameter :math:`AB` at :math:`T`. Prove that the second tangent from :math:`T` to the circle is divided harmonically by lines :math:`CA, CB, CT` and its own point of tangency.
13. The circle on median :math:`AA'` of triangle :math:`ABC` as diameter meets the circumcircle again at :math:`L`. Prove that :math:`A(LDBC) = -1`, where :math:`AD` is the altitude from :math:`A`.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Given three collinear points :math:`A, B, C`, points :math:`A', B', C'` are determined by the harmonic conditions :math:`(AA'BC) = -1`, :math:`(BB'CA) = -1`, and :math:`(CC'AB) = -1`. Prove that :math:`(A'AB'C') = -1`, :math:`(B'BC'A') = -1`, and :math:`(C'CA'B') = -1`.
2. Given two fixed lines :math:`OX, OY` and a fixed point :math:`A` on :math:`OX`, a variable secant through :math:`A` meets :math:`OY` at :math:`B`, and the circle :math:`(B, BO)` intersects line :math:`AB` at :math:`C, D`. Prove that the locus of the point :math:`M` defined by :math:`(AMCD) = -1` is a circle.
3. Let two variable points :math:`P, Q` move along sideline :math:`BC` of triangle :math:`ABC` subject to :math:`(BCPQ) = -1`. Prove that the locus of the circumcenter of triangle :math:`APQ` is a straight line.
4. Sides :math:`AB, AC` of triangle :math:`ABC` intercept segments :math:`DE` and :math:`FG` on the lines drawn parallel to :math:`BC` through the incenter :math:`I` and excenter :math:`I_a`, respectively. Prove that:

   .. math::

      \frac{2}{BC} = \frac{1}{DE} + \frac{1}{FG}.

5. A secant drawn through vertex :math:`A` of parallelogram :math:`ABCD` intersects diagonal :math:`BD` at :math:`E` and sidelines :math:`BC, CD` at :math:`F, G`, respectively. Prove that:

   .. math::

      \frac{1}{AE} = \frac{1}{AF} + \frac{1}{AG}.

----

See :ref:`Commentary on Chapter VII: Harmonic Division <ch07-harmonic-division-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
