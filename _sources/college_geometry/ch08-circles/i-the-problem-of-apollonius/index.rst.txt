:layout: book
:type: section
:order: 9
:title: Section I — The Problem of Apollonius (Ten Problems I–X & Gergonne's Solution)
:folio: 0241
:page: 222
:folios: 0241, 0242, 0243, 0244, 0245, 0246, 0247, 0248
:pages: 222–229
:excerpt: Crowns Chapter VIII with the Problem of Apollonius  (§§ 506–517): to construct a circle tangent to three given circles (or any combination of points P, lines L, and circles C).
:card_image: hero.svg
:media_style: vector

.. _ch08-circles-i-the-problem-of-apollonius:

Section I — The Problem of Apollonius (Ten Problems I–X & Gergonne's Solution)
==============================================================================

.. rubric:: Chapter VIII: Circles • Articles §§ 506–517 (Folios 0241–0248, pp. 222–229)

.. picture:: hero.svg
   :alt: Reference circle O and orthogonal circle P intersecting perpendicularly at T1, T2 with polar chord T1 T2 through inverse point P'
   :caption: Inverse Points P, P', Polar Line T₁T₂, and Orthogonal Circle (P, PT₁)

Crowns Chapter VIII with the :term:`Problem of Apollonius <problem-of-apollonius>` (**§§ 506–517**): to construct a circle tangent to three given circles (or any combination of points ``P``, lines ``L``, and circles ``C``).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 506–515 — Viète's Systematic Reduction of the Ten Cases**: Resolves ``PPP``, ``PPL``, ``PLL``, ``LLL``, ``PPC``, ``PLC``, ``LLC``, ``PCC``, and ``LCC`` step-by-step via radical-axis intersections and radius-contraction to earlier cases (:person:`Viète <viete>`, *Apollonius Gallus* 1600).
* **§§ 516–517 — Gergonne's Master Solution to CCC (§ 517)**: Without shrinking radii, constructs all four pairs of complementary Apollonius circles directly using the radical center of the three circles, the four :person:`Monge <monge>` axes of similitude (§ 405), and their poles with respect to the three given circles (:person:`Gergonne <gergonne>` 1816)!

Constructive & Symbolic Connections
-----------------------------------

One of the supreme constructive milestones linking ``geometor/pappus`` (Apollonius *Tangencies* reported in Pappus Book VII) and ``geometor/model``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

3. Prove that the anticenter of a cyclic quadrilateral has equal powers with respect to the circles constructed on a pair of opposite sides as diameters.
4. Given three circles with noncollinear centers, prove that the three circles passing through a given point and coaxal with the three pairs of given circles intersect in a second common point.
5. Let :math:`A, B, C, D` be four points on a circle, and let :math:`E = AC \cap BD`, :math:`F = AB \cap CD`, and :math:`G = AD \cap BC`. Prove that the circumcircles of triangles :math:`EAB` and :math:`ECD` meet lines :math:`AD` and :math:`BC` in four points lying on a fourth circle, and that the radical centers of the four triples formed from these four circles are the vertices of a parallelogram.
6. Given three circles, construct a circle that is tangent to the first, orthogonal to the second, and bisects the third.
7. A transversal :math:`DEF` meets the sides :math:`BC, CA, AB` of triangle :math:`ABC` externally in :math:`D, E, F`. The three circles centered at :math:`D, E, F` and orthogonal to the circumcircle of :math:`ABC` intersect the corresponding sides externally in :math:`P, Q, R` and internally in :math:`P', Q', R'`. Prove that the four triples of points :math:`(P, Q, R)`, :math:`(P, Q', R')`, :math:`(P', Q, R')`, :math:`(P', Q', R)` are collinear, and that the four triples of lines :math:`(AP', BQ', CR')`, :math:`(AP', BQ, CR)`, :math:`(AP, BQ', CR)`, :math:`(AP, BQ, CR')` are concurrent.

.. rubric:: I. THE PROBLEM OF APOLLONIUS

**506. Ten Problems.** Determining a circle subject to three conditions selected from passing through a point (:math:`P`), being tangent to a line (:math:`L`), and being tangent to a circle (:math:`C`) leads to ten problems, denoted symbolically by: (1) :math:`PPP`, (2) :math:`PPL`, (3) :math:`PLL`, (4) :math:`LLL`, (5) :math:`PPC`, (6) :math:`PLC`, (7) :math:`PCC`, (8) :math:`LLC`, (9) :math:`LCC`, and (10) :math:`CCC`.

**507. Problem I.** *Construct a circle passing through three given points* (:math:`PPP`).

**508. Problem II.** *Construct a circle passing through two given points and tangent to a given line* (:math:`PPL`) (§ 452).

*Otherwise.* Let line :math:`AB` joining the given points :math:`A, B` intersect the given line :math:`t` in :math:`I`, and let :math:`t` be tangent to the required circle :math:`ABT` at :math:`T` (Fig. 119). If :math:`B'` is the reflection (symmetric) of :math:`B` across :math:`t`, then the angles satisfy:

.. math::

   \begin{aligned}
   \angle ATB' &= \angle ATB + \angle BTB' = \angle ATB + \angle BTI + \angle BTI \\
               &= \angle ATB + \angle BAT + \angle BTI = \angle IBT + \angle BTI \\
               &= 180^\circ - \angle BIT.
   \end{aligned}

Because the known segment :math:`AB'` subtends a known angle at :math:`T`, the point of contact :math:`T` is determined by the corresponding circular-arc locus (locus 7, § 11).

.. FIG. 119: Circle through A and B tangent to horizontal line t at T, with line AB meeting t at I and reflection B' of B across t joined to A and T by dashed segments.

The reflection (symmetric) of :math:`T` with respect to :math:`I` gives a second solution of the problem.

**509. Problem III.** *Construct a circle tangent to two given lines and passing through a given point* (:math:`PLL`).

Any required circle must also pass through the reflection :math:`P'` of the given point :math:`P` across the angle bisector of the two given lines, reducing the construction to Problem II (§ 508).

**510. Problem IV.** *Construct a circle tangent to three given lines* (:math:`LLL`) (§ 117).

Note also the degenerate cases in which two of the given lines, or all three, are parallel.

**511. Problem V.** *Draw a circle passing through two given points and tangent to a given circle* (:math:`PPC`) (§ 470).

**512. Problem VI.** *Draw a circle passing through a given point, tangent to a given line and to a given circle* (:math:`PLC`).

Suppose the required circle :math:`(I)` (Fig. 120) passes through the given point :math:`B`, touches the given circle :math:`(A)` at :math:`L`, and touches the given line :math:`s` at :math:`D`. Since :math:`L` is a center of similitude of :math:`(A)` and :math:`(I)`, the line :math:`LD` passes through one endpoint, say :math:`E`, of the diameter :math:`EF` of :math:`(A)` parallel to the radius :math:`ID` of :math:`(I)`. Because :math:`EF` is the diameter of :math:`(A)` perpendicular to :math:`s`, the point :math:`E` is known.

Let :math:`EF` intersect :math:`s` at :math:`G`. Because diameter :math:`EF` subtends a right angle at :math:`L`, segment :math:`DF` subtends right angles at both :math:`L` and :math:`G`, making :math:`LFGD` a cyclic quadrilateral. Consequently:

.. math::

   EF \cdot EG = EL \cdot ED = EB \cdot EC,

whence the segment :math:`EC` can be constructed as a fourth proportional, determining the second point :math:`C` on line :math:`EB` and reducing the construction to Problem II (:math:`PPL`), which yields two solutions.

.. FIG. 120: Circle (A) with vertical diameter EF meeting horizontal line s at G, tangent circle (I) touching (A) at L and s at D, line of centers ALI, collinear points E-L-D, secant ECB, and dashed segments FL and FD.

Using the opposite diameter endpoint :math:`F` in the same way as :math:`E` furnishes two additional solutions, giving four solutions in total.

**513. Problem VII.** *Draw a circle passing through a given point and tangent to two given circles* (:math:`PCC`).

The points of contact :math:`M` and :math:`N` of the required circle :math:`(O)` (Fig. 121) with the two given circles :math:`(C)` and :math:`(D)` are collinear with a center of similitude :math:`S` of :math:`(C)` and :math:`(D)` (§ 409).

.. FIG. 121: Two circles (C) and (D) with line of centers CDS through external center of similitude S, tangent circle (O) touching (C) at M and (D) at N, collinear points S-N-M, and secant SAB.

Hence, if the line :math:`SA` joining :math:`S` to the given point :math:`A` on :math:`(O)` intersects :math:`(O)` again at :math:`B`, then:

.. math::

   SA \cdot SB = SM \cdot SN.

Because the right-hand side has a known constant value (§ 400), the point :math:`B` can be located on the given line :math:`SA`, and the problem

is reduced to Problem V (:math:`PPC`), which yields two solutions. Employing the second center of similitude :math:`S'` of :math:`(C)` and :math:`(D)` provides two more solutions — four solutions in total.

**514. Problem VIII.** *Draw a circle tangent to two given lines and to a given circle* (:math:`LLC`).

Let :math:`a, b` be the given lines, :math:`(C, c)` the given circle, and :math:`(O, r)` the required circle. Because :math:`O` lies on an angle bisector :math:`t` of :math:`a` and :math:`b`, the concentric circle :math:`(O, r + c)` (Fig. 122) passes through :math:`C` and through its reflection :math:`C'` across :math:`t`, and is tangent to the line :math:`a'` drawn parallel to :math:`a` at distance :math:`c` from :math:`a`.

.. FIG. 122: Intersecting lines a and b with angle bisector t, tangent circle (O, r) touching a, b, and circle (C, c), and dashed concentric circle (O, r + c) passing through C and its reflection C' across t while touching parallel line a' at distance c from a.

Consequently, constructing :math:`(O, r + c)` reduces to Problem II (:math:`PPL`), which fixes the center :math:`O` of :math:`(O, r)`.

Each :math:`PPL` instance has two solutions; since :math:`C'` may be taken across either angle bisector :math:`t, t'` of :math:`a, b`, and the parallel :math:`a'` may lie on either side of :math:`a`, Problem VIII (:math:`LLC`) admits up to eight solutions.

**515. Problem IX.** *Draw a circle tangent to a given line and to two given circles* (:math:`LCC`).

Let :math:`p` be the given line, :math:`(A, a)` and :math:`(B, b)` the given circles, and :math:`(O, r)` the required circle (Fig. 123). Assuming :math:`a < b`, the concentric circle :math:`(O, r + a)` passes through :math:`A`, is tangent to the circle :math:`(B, b - a)`, and is tangent to the line :math:`p'` drawn parallel to :math:`p` at distance :math:`a`. Constructing :math:`(O, r + a)` thus reduces to Problem VI (:math:`PLC`), determining the center :math:`O` of :math:`(O, r)`.

Since Problem VI (:math:`PLC`) has four solutions and the parallel :math:`p'` may be taken on either side of :math:`p`, Problem IX (:math:`LCC`) admits up to eight solutions.

.. FIG. 123: Given circles (A, a) and (B, b) with horizontal line p, required circle (O, r) tangent to all three, and dashed concentric circle (O, r + a) passing through A while touching dashed circle (B, b - a) and parallel line p'.

**516. Problem X. The Problem of Apollonius.** *Draw a circle tangent to three given circles* (:math:`CCC`).

Let :math:`(A, a)`, :math:`(B, b)`, and :math:`(C, c)` be the three given circles, and let :math:`(O, r)` be the required circle. Assuming :math:`a` is the smallest of the three radii, the concentric circle :math:`(O, r + a)` passes through :math:`A` and is tangent to the circles :math:`(B, b - a)` and :math:`(C, c - a)`. Thus the construction of :math:`(O, r + a)` reduces to Problem VII (:math:`PCC`), fixing the center :math:`O`. In general, the problem admits up to eight solutions.

**517. Problem.** *On a given line to find a point the sum (or the difference) of whose distances from two given points shall have a given length.*

.. FIG. 124: Two side-by-side diagrams for sum (left) and difference (right) of distances MA and MB from points A, B to point M on line p, showing reflection B' of B across p and circle (M, MB) tangent to arc (A, m).

Let :math:`p` be the given line, :math:`A` and :math:`B` the given points, :math:`m` the given length, and :math:`M` the required point on :math:`p`. The circle :math:`(M, MB)` (Fig. 124) passes through the reflection :math:`B'` of :math:`B` across :math:`p` and is tangent to the

circle :math:`(A, m)`; hence :math:`(M, MB)` may be constructed (§ 511), which determines the required point :math:`M`.

.. rubric:: EXERCISES

1. Given a point :math:`A` outside a circle :math:`(O)`, construct a circle tangent to line :math:`OA` and to circle :math:`(O)` whose center lies on a tangent drawn from :math:`A` to :math:`(O)`.
2. Construct a circle that intercepts chords of prescribed lengths on three given circles.
3. Construct a triangle given its base, the altitude to that base, and the sum (or difference) of the other two sides.
4. Construct a triangle given its base, the sum (or difference) of the other two sides, and the angle between the median and the base.
5. Construct a triangle given its base, the corresponding altitude, and the sum of the medians to the other two sides (:math:`a, h_a, m_b + m_c`).
6. Given a point :math:`P` on side :math:`AB` of triangle :math:`ABC`, locate a point :math:`Q` on side :math:`AC` such that :math:`PQ` equals the sum of the distances from :math:`P` and :math:`Q` to line :math:`BC`.
7. On a given line, locate a point such that the sum of the tangent lengths from that point to two given circles equals a prescribed length.

.. rubric:: SUPPLEMENTARY EXERCISES

1. If :math:`G` is the centroid of triangle :math:`ABC`, prove that the powers of vertices :math:`A, B, C` with respect to circles :math:`GBC, GCA, GAB`, respectively, are equal.
2. On the circumcircle of triangle :math:`ABC`, locate a point :math:`M` such that :math:`MA^2 = MB \cdot MC`.
3. In triangle :math:`ABC`, let :math:`A'` be the midpoint of :math:`BC` and :math:`P` the pole of :math:`BC` with respect to the circumcircle. A line through the midpoint of :math:`A'P` parallel to :math:`BC` meets lines :math:`AB` and :math:`AC` produced in :math:`Q` and :math:`R`; prove that :math:`A, P, Q, R` are concyclic.
4. Through two given points :math:`P, Q` on the circumcircle :math:`(O)` of triangle :math:`ABC`, draw the two circles tangent to side :math:`BC` at :math:`A', A''`, and define :math:`B', B''` on :math:`CA` and :math:`C', C''` on :math:`AB` analogously. Assuming :math:`A', B', C'` lie outside :math:`(O)` and :math:`A'', B'', C''` lie inside :math:`(O)`, prove that the four triads of points :math:`(A', B', C')`, :math:`(A', B'', C'')`, :math:`(A'', B', C'')`, :math:`(A'', B'', C')` are collinear, and that the four triads of lines :math:`(AA'', BB'', CC'')`, :math:`(AA'', BB', CC')`, :math:`(AA', BB'', CC')`, :math:`(AA', BB', CC'')` are concurrent.
5. Prove that the ratio of the distances of the centers of two circles from their radical axis equals the ratio of the distances of the radical axis from its poles with respect to those two circles.
6. Three circles with centers :math:`A, B, C` pass through a common point :math:`D` and meet pairwise again in :math:`A', B', C'`. The common chord :math:`DC'` of circles :math:`(A), (B)` meets circle :math:`(C)` again in :math:`C''`, with :math:`A'', B''` defined analogously on :math:`(A)` and :math:`(B)`. Prove that :math:`A'A'', B'B'', C'C''` have lengths equal to twice the respective altitudes of triangle :math:`ABC`.

7. Suppose two circles :math:`(O, R)` and :math:`(O', R')` admit quadrilaterals inscribed in the first and circumscribed about the second, and let :math:`OO' = c`. Prove that: (a) :math:`(R^2 - c^2)^2 = 2R'^2(R^2 + c^2)`; (b) :math:`R^2 \ge 2R'^2`; and (c) when :math:`R^2 = 2R'^2`, the two circles are concentric and every such quadrilateral is a square.
8. Two variable points lie on a fixed tangent to a given circle at equal distances from a fixed point on that tangent. Prove that the intersection of the second tangents drawn from these two points to the circle traces a straight line.
9. In what direction should a billiard ball on a circular billiard table be struck so that it returns to its starting position after two successive reflections?
10. Three circles are drawn each tangent to one side of a triangle and all externally tangent to the circumcircle at the same point. Prove that: (a) their three points of contact with the sides are collinear; (b) if instead all three touch the circumcircle internally at that point, their points of contact with the sides are the feet of three concurrent cevians.
11. Construct a triangle given, in position, its incircle, the midpoint of one side, and a point on the external bisector of the angle opposite that side.
12. Two given circles :math:`(O)` and :math:`(O')` have a common tangent touching them at :math:`A` and :math:`A'`. A variable secant through a fixed point on :math:`AA'` cuts :math:`(O)` in :math:`B, C` and :math:`(O')` in :math:`B', C'`. Prove that the locus of the intersections of lines :math:`AB, AC` with :math:`A'B', A'C'` is a circle coaxal with :math:`(O)` and :math:`(O')`.
13. A variable circle :math:`(M)` is tangent to a fixed circle :math:`(O)` at :math:`I` and intersects a second fixed circle :math:`(O')` orthogonally at :math:`H, K`. Let lines :math:`HK` and :math:`IO'` meet at :math:`P`, and let :math:`IO'` meet :math:`(M)` again at :math:`N`. Prove that: (a) lines :math:`MN` and :math:`MP` cut the line of centers :math:`OO'` in two fixed points; (b) :math:`(M)` remains tangent to a second fixed circle.
14. Prove that the perpendiculars dropped from the orthocenter of a triangle onto three concurrent cevians meet the three circles constructed on those cevians as diameters in six points lying on one circle.
15. Given three concurrent cevians of a triangle, prove that the perpendiculars dropped onto them from the orthocenter meet the circles constructed on the corresponding sides as diameters in six points lying on one circle.
16. Prove that the circles constructed on three concurrent cevians of a triangle as diameters intersect the circles constructed on the corresponding sides as diameters in six points lying on one circle.
17. A line through the circumcenter :math:`O` of triangle :math:`ABC` meets lines :math:`BC, CA, AB` in :math:`P, Q, R`. Prove that the three circles on diameters :math:`AP, BQ, CR` share two common points — one on the circumcircle and one on the nine-point circle — and that their common chord passes through the orthocenter. Furthermore, if :math:`P', Q', R'` are the reflections of :math:`P, Q, R` in :math:`O`, prove that :math:`AP', BQ', CR'` concur at a point on the circumcircle.
18. Consider the three circles each passing through two vertices of a triangle and orthogonal to its incircle. Prove that: (a) the triangle formed by their centers is homothetic to the contact triangle of the incircle; (b) these two triangles share the same circumcenter and their circumradii differ by half the inradius of the given triangle. Examine the analogous statement for the excircles.

19. Given two fixed points :math:`A, B` and a variable line passing through a fixed point, construct the two circles passing through :math:`A, B` and tangent to the variable line at :math:`M` and :math:`N`. Prove that the circle through :math:`M, N`, and :math:`A` (or :math:`B`) passes through a second fixed point.
20. Let :math:`S` be a center of similitude of two orthogonal circles intersecting at :math:`A` and :math:`C`. If :math:`B` and :math:`D` are the intersections of the polars of :math:`S` with respect to the two circles with their line of centers, prove that :math:`ABCD` is a square.
21. Construct two circles given their two centers of similitude, the length of one common tangent, and the direction of another common tangent.
22. Determine the locus of a point :math:`P` such that the tangent lengths :math:`PA, PB, PC` from :math:`P` to three given coaxal circles satisfy :math:`PA \cdot PB : PC^2 = k`.
23. From two variable points :math:`C, D` lying on a fixed line :math:`s` at equal distances from the center :math:`O` of a given circle :math:`(O)`, tangents :math:`CE` and :math:`DF` are drawn to :math:`(O)`, intersecting at :math:`M`. Find the locus of: (a) :math:`M`; (b) the incenter and the orthocenter of triangle :math:`MEF`; (c) the circumcenter of triangle :math:`PEF`, where :math:`P` is a given point.
24. If two circles intersect at :math:`A` and :math:`B` and are both tangent to a third circle at :math:`C` and :math:`D`, prove that :math:`AC : AD = BC : BD`.
25. Prove that the polar of a common intersection point of two intersecting circles with respect to a variable circle tangent to both given circles in a fixed mode of contact (both internally, both externally, or one internally and the other externally) passes through a fixed point. Show that when the two given circles are tangent to one another, the property holds for their point of tangency.
26. Prove that the three common chords of the circumcircle of a triangle with its three excircles meet the corresponding opposite sides of the triangle in three collinear points.
27. Let :math:`p, q, r` be the lengths of the tangents drawn to a circle :math:`(S)` from the vertices of a triangle with side lengths :math:`a, b, c`. If one of the products :math:`ap, bq, cr` equals the sum of the other two, prove that :math:`(S)` is tangent to the circumcircle of the triangle.
28. Four circles can be constructed tangent to sides :math:`AB, AC` of triangle :math:`ABC` and to its circumcircle :math:`(O)`. Prove that the four polars of :math:`A` with respect to these four circles pass each through one of the four tritangent centers of :math:`ABC`.

----

See :ref:`Commentary on Chapter VIII: Circles <ch08-circles-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
