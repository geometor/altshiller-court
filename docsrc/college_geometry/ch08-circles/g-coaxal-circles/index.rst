:layout: book
:type: section
:order: 7
:title: Section G — Coaxal Circles (incl. Poncelet's Theorems & Casey's Theorem § 471)
:folio: 0220
:page: 201
:folios: 0220, 0221, 0222, 0223, 0224, 0225, 0226, 0227, 0228, 0229, 0230, 0231, 0232, 0233, 0234, 0235, 0236
:pages: 201–217
:excerpt: Develops the theory of coaxal pencils of circles  (§§ 440–490), Poncelet's  limiting points, conjugate orthogonal pencils, and John Casey's  generalized Ptolemy theorem (§ 471).
:card_image: hero.svg
:media_style: vector

.. _ch08-circles-g-coaxal-circles:

Section G — Coaxal Circles (incl. Poncelet's Theorems & Casey's Theorem § 471)
==============================================================================

.. rubric:: Chapter VIII: Circles • Articles §§ 440–490 (Folios 0220–0236, pp. 201–217)

.. picture:: hero.svg
   :alt: Reference circle O and orthogonal circle P intersecting perpendicularly at T1, T2 with polar chord T1 T2 through inverse point P'
   :caption: Inverse Points P, P', Polar Line T₁T₂, and Orthogonal Circle (P, PT₁)

Develops the theory of :term:`coaxal pencils of circles <coaxal-circles>` (**§§ 440–490**), :person:`Poncelet's <poncelet>` limiting points, conjugate orthogonal pencils, and :person:`John Casey's <casey>` generalized Ptolemy theorem (**§ 471**).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 440–458 — Intersecting, Tangent & Non-Intersecting Pencils**: Classifies coaxal systems sharing a common :term:`radical axis <radical-axis>`, identifies :person:`Poncelet's <poncelet>` point-circles (*limiting points* :math:`L, L'`), and proves that two conjugate orthogonal coaxal pencils swap base points and limiting points!
* **§§ 459–470 — Poncelet's Triangle-Pencil Theorems**: Studies variable triangles inscribed in one circle whose sides touch circles of a coaxal pencil.
* **§§ 471–490 — Casey's Theorem (§ 471)**: Four circles tangent to a fifth circle (or line) satisfy :math:`t_{12} t_{34} \pm t_{13} t_{24} \pm t_{14} t_{23} = 0` among their common tangent lengths (:cite:`Casey, Sequel to Euclid <casey:sequel:1892>`), providing an algebraic proof of Feuerbach's theorem!

Constructive & Symbolic Connections
-----------------------------------

Connects projective pencils of conics in ``geometor/pappus`` with Feuerbach tangency verification in ``geometor/etc``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

8. If a circle :math:`(L)` is orthogonal to two given circles :math:`(A)` and :math:`(B)`, prove that the radical axes of the pairs :math:`(L), (A)` and :math:`(L), (B)` intersect at the pole of the line of centers :math:`AB` with respect to :math:`(L)` and meet :math:`AB` at the poles of the radical axis of :math:`(A), (B)` with respect to :math:`(A)` and :math:`(B)`, respectively.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Prove that the radical axis of two circles is equidistant from the two radical axes formed by each of those circles with the circle described on their line of centers as diameter.

2. Prove that if a straight line intersects two orthogonal circles in two harmonically separated pairs of points, it must pass through the center of at least one of the two circles (or both).

3. Two variable circles remain mutually tangent while touching a given straight line at two fixed points. Prove that the midpoint of their second external common tangent traces a circle.

4. Two variable circles whose radii maintain a constant ratio are tangent to a given straight line at two fixed points on the same side of the line. Find the locus of the intersection of their other external common tangent with their radical axis.

5. A line antiparallel to the base :math:`BC` of triangle :math:`ABC` meets :math:`AB, AC` at :math:`P, Q`, while a line parallel to :math:`BC` meets :math:`AB, AC` at :math:`E, F`. Prove that as :math:`EF` varies, the radical axis of the circles :math:`BFQ` and :math:`CEP` remains fixed.

6. Given points :math:`A` on circle :math:`(P)` and :math:`B` on circle :math:`(Q)`, construct a point :math:`C` on their radical axis :math:`r` such that if :math:`CA, CB` meet :math:`(P), (Q)` again at :math:`E, F`, respectively, then :math:`EF` is perpendicular to :math:`r`.

7. Let :math:`R, R'` be the midpoints of the tangents :math:`OP, OP'` drawn from :math:`O` to a given circle. If the chord of contact of the tangents from a point :math:`T` on :math:`RR'` to the circle intersects :math:`RR'` at :math:`U`, prove that :math:`\angle TOU` is a right angle.

.. rubric:: G. COAXAL CIRCLES

**440. Definition.** A family of circles is said to form a *coaxal pencil* when every pair of circles in the family shares the same fixed line as its radical axis.

That common fixed line is called the *radical axis*, or briefly the *axis*, of the coaxal pencil.

**441. Determination of a Coaxal Pencil.** To specify a coaxal pencil, one circle :math:`(A)` and the radical axis :math:`r` may be chosen arbitrarily. Another circle :math:`(B)` belongs to this pencil if and only if the radical axis of :math:`(A)` and :math:`(B)` coincides with :math:`r`; indeed, if a third circle :math:`(C)` likewise shares the radical axis :math:`r` with :math:`(A)`, then :math:`r` is automatically the radical axis of :math:`(B)` and :math:`(C)`.

Equivalently, a coaxal pencil is uniquely determined by choosing two arbitrary circles :math:`(A)` and :math:`(B)`, whose radical axis serves as the radical axis of the entire pencil.

In summary: *A coaxal pencil of circles is determined either by one circle and the radical axis, or by two circles.*

**442. Theorem.** *(a) Every point on the radical axis of a coaxal pencil of circles has the same power with respect to all circles in the pencil.*

*(b) Conversely, if a point has equal powers with respect to the circles of a coaxal pencil, it lies on the radical axis of the pencil.*

**443. Theorem.** *The centers of all circles belonging to a coaxal pencil are collinear.*

Let :math:`A` be the center of one circle in the pencil and :math:`M` the center of any other circle in the pencil. Because the line :math:`AM` is perpendicular to the radical axis :math:`r`, every center :math:`M` lies on the perpendicular dropped from :math:`A` to :math:`r`.

**444. Definition.** The straight line containing the centers of all circles of a coaxal pencil is called the *line of centers* of the pencil.

**445. Discussion.** (a) When the radical axis :math:`r` intersects one circle of the pencil in two points :math:`E, F`, every circle in the pencil passes through :math:`E` and :math:`F`: the power of :math:`E` (or :math:`F`) with respect to that circle is zero (§ 414 a), so it must vanish for every circle of the pencil (§ 442 b).

The common points :math:`E, F` are called the *basic points* of the pencil, and the pencil is called *intersecting* (or of the intersecting type).

(b) When :math:`r` does not intersect one circle of the pencil, it intersects none of them, and the pencil is called *nonintersecting* (or of the nonintersecting type).

(c) When :math:`r` is tangent to one circle of the pencil at a point :math:`T`, every circle of the pencil is tangent to :math:`r` at :math:`T`, yielding a coaxal pencil of tangent circles.

*Note.* Throughout the remainder of this discussion, statements about coaxal pencils apply to types (a) and (b) only.

**446. Problem.** *Construct a circle belonging to a given coaxal pencil with a given point as center.*

The given center :math:`M` is assumed to lie on the line of centers :math:`c` of the pencil; otherwise no solution exists.

(a) For an intersecting coaxal pencil, the required circle :math:`(M)` has radius equal to the distance from :math:`M` to either basic point :math:`E` or :math:`F`. This radius attains its minimum when :math:`M` coincides with the intersection :math:`O` of the radical axis :math:`r` with :math:`c`, in which case :math:`EF` is a diameter. The problem admits a unique solution for every position of :math:`M` on :math:`c`.

(b) For a nonintersecting coaxal pencil (Fig. 114), the radical axis :math:`r`—and consequently the point :math:`O`—lies outside all circles of the pencil; hence

a tangent may be drawn from :math:`O` to any circle, say :math:`(A)`, of the pencil. Because :math:`O` lies on the radical axis :math:`r`, the length :math:`t` of this tangent equals the length of the tangent from :math:`O` to every other circle of the pencil, and in particular to the required circle :math:`(M)`. Denoting the radius of :math:`(M)` by :math:`m`, we obtain:

.. math::

   (1) \qquad m^2 = OM^2 - t^2.

Consequently, the problem admits a unique solution whenever the distance :math:`OM` from :math:`O` to the given center :math:`M` satisfies :math:`OM > t`.

**447. Definition.** The two intersections :math:`L, L'` (Fig. 114) of the line of centers :math:`c` with the circle :math:`(O, t)` are called the *limiting points* of the nonintersecting coaxal pencil.

.. [Fig. 114]

No circle of the pencil has its center inside the open segment :math:`LL'`, whereas every point :math:`M` of :math:`c` outside the segment :math:`LL'` is the center of a unique circle :math:`(M)` of the pencil.

Formula (1) (§ 446) shows that as :math:`M` approaches :math:`L` (or :math:`L'`), the radius :math:`m` of :math:`(M)` tends to zero; accordingly, :math:`L` and :math:`L'` are sometimes termed the *point-circles* of the pencil.

**448. Theorem.** *(a) The limiting points of a coaxal pencil of circles are inverse points with respect to every circle of the pencil.*

*(b) Conversely, if two fixed points are inverse with respect to every circle of a family of circles, those circles belong to a coaxal pencil.*

Let :math:`X, Y` (Fig. 114) be the intersections of the line of centers with an arbitrary circle of the pencil; then (§ 446 b):

.. math::

   OL^2 = t^2 = OX \cdot OY;

consequently :math:`(LL'XY) = -1` (§ 347), which proves part (a).

Conversely, suppose two fixed points :math:`L, L'` are inverse with respect to every circle of a family. Then the centers of all circles in the family lie on the line :math:`LL'`. If :math:`X, Y` denote the intersections of :math:`LL'` with any circle of the family, then for the midpoint :math:`O` of :math:`LL'` we have:

.. math::

   OX \cdot OY = OL^2;

hence :math:`O` has equal powers with respect to all circles of the family. Consequently, the circles form a coaxal pencil whose radical axis is the perpendicular to :math:`LL'` at :math:`O`.

**449. Corollary.** *(a) Every circle passing through the limiting points of a nonintersecting coaxal pencil is orthogonal to every circle of the pencil.*

*(b) The polars of one limiting point with respect to all circles of the pencil coincide with the perpendicular to the line of centers erected at the other limiting point.*

**450. Theorem.** *A coaxal pencil of circles admits at most one pair of limiting points.*

Let two circles :math:`(A), (B)` determine a coaxal pencil, and let the line of centers :math:`AB` cut :math:`(A), (B)` in :math:`X, Y` and :math:`U, V`, respectively (Fig. 114). Any pair of limiting points :math:`L, L'` must satisfy:

.. math::

   (XYLL') = -1, \quad (UVLL') = -1;

therefore the pair :math:`L, L'` is uniquely determined (§ 350).

**451. Problem.** *Construct a circle of a given coaxal pencil passing through a given point.*

Choose an arbitrary point :math:`M` on the radical axis of the pencil, draw a secant through :math:`M` meeting one circle :math:`(A)` of the pencil at :math:`E` and :math:`F`, and on the line :math:`MP` joining :math:`M` to the given point :math:`P` locate the point :math:`Q` on the same side of :math:`M` as :math:`P` such that :math:`MP \cdot MQ = ME \cdot MF`. Let the perpendicular bisector (mediator) of :math:`PQ` intersect the line of centers of the pencil at :math:`U`; then the circle :math:`(U, UP)` satisfies the requirements. Indeed, :math:`M` has equal powers with respect to :math:`(A)` and :math:`(U, UP)`, so their radical axis coincides with the radical axis of the pencil, placing :math:`(U, UP)` in the pencil.

This construction yields a unique solution.

The same method works for coaxal pencils of either type; in the intersecting case, however, the required circle is determined directly by :math:`P` together with the two basic points of the pencil.

**452. Problem.** *Construct a circle belonging to a given coaxal pencil and tangent to a given straight line.*

Let :math:`M` be the intersection of the given line :math:`s` with the radical axis :math:`r` of the pencil. Draw a tangent :math:`MT` from :math:`M` to any circle :math:`(A)` of the pencil, and mark on :math:`s` the points :math:`P, P'` such that :math:`MP = MP' = MT`. Let the perpendiculars :math:`PU, P'U'` erected to :math:`s` at :math:`P, P'` meet the line of centers :math:`c` of the pencil at :math:`U, U'`; then the two circles :math:`(U, UP)` and :math:`(U', U'P')` solve the problem.

Examine the special cases in which :math:`s` is parallel to :math:`r`, or in which :math:`s` intersects :math:`r` between the two basic points of an intersecting pencil.

.. rubric:: EXERCISES

1. Prove that a family of circles forms a coaxal pencil if: (a) their centers are collinear and there exists a point having equal powers with respect to all of them; or (b) there exist two distinct points each of which has equal powers with respect to all circles of the family.

2. Prove that all circles orthogonal to a given circle whose centers lie on a fixed diameter of that circle form a coaxal pencil.

3. If two variable points :math:`P, P'` on a fixed straight line remain conjugate with respect to a fixed circle, prove that the circle having :math:`PP'` as diameter generates a coaxal pencil.

4. Prove that the circles whose centers lie on a fixed straight line and which bisect a given circle form a coaxal pencil.

5. A common tangent touches two circles :math:`(A), (B)` at :math:`T, T'`, and a third circle :math:`(C)` coaxal with :math:`(A), (B)` intersects :math:`TT'` at :math:`E, F`. Prove that :math:`(EFTT') = -1`.

6. Construct a circle of prescribed radius belonging to a given coaxal pencil.

7. Prove that: (a) the three circles each passing through a given point :math:`P` and the two endpoints of an altitude of a given triangle share a second common point :math:`P'`; (b) when :math:`P` is the centroid of the triangle, :math:`P'` lies on the orthic axis; (c) when :math:`P` lies on the circumcircle, :math:`P'` lies on the nine-point circle.

8. If a chord of a circle belonging to a coaxal pencil passes through a limiting point of the pencil, prove that the orthogonal projection of that chord onto the line of centers is a diameter of a circle of the pencil.

**453. Theorem.** *Any circle whose center lies on the radical axis of a coaxal pencil and which is orthogonal to one circle of the pencil is orthogonal to all circles of the pencil.*

Let :math:`(A)` be a circle of a given coaxal pencil :math:`(U)`, and let :math:`(P, p)` be a circle orthogonal to :math:`(A)` whose center :math:`P` lies on the radical axis :math:`r` of :math:`(U)`. Then the power of :math:`P` with respect to :math:`(A)` equals :math:`p^2` (§ 414 a); because :math:`P` lies on :math:`r`, the power of :math:`P` with respect to every circle of :math:`(U)` likewise equals :math:`p^2` (§ 440 a), whence :math:`(P, p)` is orthogonal to every other circle of :math:`(U)` (§ 414 b).

**454. Corollary.** *Any circle orthogonal to two circles of a coaxal pencil is orthogonal to every circle of the pencil.*

**455. Theorem.** *The family of all circles orthogonal to the circles of a given coaxal pencil itself forms a coaxal pencil.*

(a) Suppose the given pencil :math:`(U)` is of the intersecting type. The radical axis :math:`r` of :math:`(U)` (Fig. 115) contains the center of every circle :math:`(P)` orthogonal to the circles :math:`(A), (B), (C), \dots` of :math:`(U)` (§ 428); consequently, the two basic points of :math:`(U)` are inverse points with respect to :math:`(P)` (§ 368), whence the orthogonal circles form a coaxal pencil (§ 448 b).

.. [Fig. 115]

(b) Suppose the given pencil :math:`(U)` is of the nonintersecting type. For any circle :math:`(P)` orthogonal to all circles of :math:`(U)`, its center :math:`P` lies on the radical axis :math:`r` of :math:`(U)` (§ 428). On the other hand, :math:`r` is the perpendicular bisector (mediator) of the segment :math:`LL'` joining the limiting points :math:`L, L'` of :math:`(U)` (§ 447); hence a circle :math:`(P')` centered at :math:`P` and passing through :math:`L, L'` exists and is orthogonal to all circles of :math:`(U)` (§ 449).

Thus any circle :math:`(A)` of :math:`(U)` is orthogonal to both :math:`(P)` and :math:`(P')`. Because :math:`P` can be the center of only one circle orthogonal to :math:`(A)`, :math:`(P)` must coincide with :math:`(P')` and hence pass through :math:`L` and :math:`L'`, establishing the theorem.

**456. Definition.** The coaxal pencil :math:`(W)` consisting of all circles orthogonal to the circles of a given coaxal pencil :math:`(U)` is called *conjugate* to :math:`(U)`. Clearly, :math:`(U)` is likewise conjugate to :math:`(W)`.

In a pair of conjugate coaxal pencils, every circle of either pencil is orthogonal to every circle of the other.

**457. Remark.** Between two conjugate coaxal pencils, one is of the intersecting type and the other is of the nonintersecting type, and the basic points of the first coincide with the limiting points of the second. Moreover, the radical axis and line of centers of one pencil serve respectively as the line of centers and radical axis of the other.

Any pair of distinct points uniquely determines a pair of conjugate coaxal pencils.

**458. Theorem.** *Three or more circles that are orthogonal to a single fixed circle and whose centers lie on a fixed straight line form a coaxal pencil.*

Indeed, such circles constitute the conjugate pencil :math:`(W)` of the coaxal pencil :math:`(U)` determined by the given circle :math:`(A)` and the fixed line taken as radical axis.

**459. Problem.** *Construct a circle passing through a given point and orthogonal to every circle of a given coaxal pencil.*

The desired circle must belong to the conjugate pencil :math:`(W)` of the given pencil :math:`(U)` (§ 456), reducing the task to the problem already solved in § 451.

**460. Theorem.** *The polars of a given point with respect to all circles of a coaxal pencil are concurrent.*

Let the polars of a point :math:`P` with respect to two circles :math:`(A)` and :math:`(B)` of the coaxal pencil :math:`(U)` intersect at :math:`Q`. Then the circle :math:`(PQ)` on diameter :math:`PQ` is orthogonal to both :math:`(A)` and :math:`(B)` (§ 387), and therefore orthogonal to every other circle :math:`(C)` of :math:`(U)` (§ 454). Consequently :math:`P` and :math:`Q` are conjugate with respect to :math:`(C)`, so the polar of :math:`P` with respect to :math:`(C)` passes through :math:`Q`, establishing the concurrency.

**461. Remark.** Because the circle :math:`(PQ)` belongs to the conjugate pencil :math:`(W)` of :math:`(U)`, the point :math:`Q` is diametrically opposite to :math:`P` on the circle of :math:`(W)` passing through :math:`P`, which yields a construction of :math:`Q`.

Furthermore, since the circle :math:`(P)` of :math:`(U)` through :math:`P` is orthogonal to :math:`(PQ)`, the line :math:`PQ` is tangent to :math:`(P)` at :math:`P`, and :math:`Q` is the reflection of :math:`P` across the intersection of that tangent with the radical axis of :math:`(U)`—yielding an alternative construction of :math:`Q`.

**462. Converse Theorem.** *If the polars of a fixed point with respect to three or more circles having collinear centers are concurrent, then the circles belong to a coaxal pencil.*

Let :math:`Q` be the common point of the polars of the fixed point :math:`P` with respect to the circles :math:`(A), (B), (C), \dots`. Then all these circles are orthogonal to the circle having :math:`PQ` as diameter (§ 387), and since their centers are collinear they form a coaxal pencil (§ 458).

**463. Theorem.** *When two points are conjugate with respect to a circle, the square of the distance between them equals the sum of their powers with respect to that circle.*

Let :math:`A, B` be conjugate points with respect to a given circle :math:`(M)`.

(a) Suppose the line :math:`AB` intersects :math:`(M)` in two points :math:`C, D`, and let :math:`O` be the midpoint of :math:`AB`. Using directed segments (both magnitude and sign):

.. math::

   \begin{aligned}
   AC \cdot AD &= (AO + OC)(AO + OD) \\
               &= AO^2 + AO(OC + OD) + OC \cdot OD, \\
   BC \cdot BD &= (BO + OC)(BO + OD) \\
               &= BO^2 + BO(OC + OD) + OC \cdot OD;
   \end{aligned}

adding these two identities and noting that:

.. math::

   AO^2 = BO^2 \quad \text{and} \quad AO + BO = 0,

we obtain:

.. math::

   (1) \qquad AC \cdot AD + BC \cdot BD = 2\,AO^2 + 2\,OC \cdot OD.

Because :math:`A, B` are conjugate for :math:`(M)`, they are harmonically separated by :math:`C, D`; hence equation (1) yields (§ 346):

.. math::

   (2) \qquad AC \cdot AD + BC \cdot BD = 2\,AO^2 + 2\,AO^2 = 4\,AO^2 = AB^2,

establishing the theorem in case (a).

(b) Suppose the line :math:`AB` does not meet :math:`(M)`. Then both :math:`A` and :math:`B` lie exterior to :math:`(M)` and therefore serve as centers of two circles :math:`(A), (B)` orthogonal to :math:`(M)`. Since :math:`A, B` are conjugate with respect to :math:`(M)`, the circle :math:`(AB)` having :math:`AB` as diameter is likewise orthogonal to :math:`(M)` (§ 387). Hence the three circles :math:`(A), (B), (AB)` form a coaxal pencil (§ 458) of the intersecting type, because its conjugate pencil—determined by :math:`(M)` and the radical axis :math:`AB`—is nonintersecting.

Consequently :math:`(AB)` passes through the points of intersection of :math:`(A)` and :math:`(B)`; since :math:`AB` is a diameter of :math:`(AB)`, the angle subtended by :math:`AB` at an intersection is a right angle, so :math:`AB^2` equals the sum of the squares of the radii of :math:`(A)` and :math:`(B)`, i.e., the sum of the powers of :math:`A` and :math:`B` with respect to :math:`(M)`.

**464. Converse Theorem.** *If the square of the distance between two points equals the sum of their powers with respect to a given circle, then the two points are conjugate with respect to that circle.*

(a) Suppose the line joining the given points :math:`A, B` cuts the circle :math:`(M)` in :math:`C, D`. By hypothesis, formula (2) of § 463 holds for :math:`A, B`, while formula (1) holds identically for any four collinear points; combining (1) and (2) gives:

.. math::

   2\,AO^2 + 2\,OC \cdot OD = AB^2 = 4\,AO^2, \quad \text{or} \quad OC \cdot OD = AO^2,

showing that :math:`A, B` are harmonically separated by :math:`C, D` (§ 347) and are therefore conjugate with respect to :math:`(M)`.

(b) Suppose the line :math:`AB` does not meet :math:`(M)`. By hypothesis, :math:`AB^2` equals the sum of the squares of the radii of the circles :math:`(A), (B)` centered at :math:`A, B` and orthogonal to :math:`(M)`; consequently :math:`(A)` and :math:`(B)` are mutually orthogonal. Therefore the circle :math:`(AB)` described on diameter :math:`AB` passes through the intersection points of :math:`(A)` and :math:`(B)`, making it coaxal with them. Hence :math:`(AB)` is orthogonal to :math:`(M)` (§ 454), so its diametric endpoints :math:`A, B` are conjugate with respect to :math:`(M)` (§ 386).

**465. Remark.** Incidentally, this establishes that two circles orthogonal to a third circle whose centers are conjugate with respect to that third circle are orthogonal to each other.

**466. Corollary.** *When three circles are mutually orthogonal, the centers of any two of them are conjugate points with respect to the third circle.*

.. rubric:: EXERCISES

1. Construct a circle belonging to a given coaxal pencil that bisects a given circle not in that pencil.

2. Determine the locus of the inverse of a fixed point with respect to all circles of a given coaxal pencil.

3. Prove that any common tangent segment between two circles of a nonintersecting coaxal pencil subtends a right angle at either limiting point of the pencil.

4. Let :math:`P` be a point on the radical axis of a coaxal pencil of circles, and let :math:`PH` be a tangent from :math:`P` to one circle of the pencil. Prove that :math:`PH = PL`, where :math:`L` is a limiting point of the pencil.

5. Prove that the tangent drawn from a limiting point of a coaxal pencil to any circle of the pencil is bisected by the radical axis.

6. Prove that the tangent drawn from a limiting point to one circle of a coaxal pencil is divided harmonically by every circle of the pencil that meets it.

7. Let :math:`A, B` and :math:`C, D` be the intersections of two nonintersecting circles with their line of centers, and let :math:`L` be one of their limiting points. Prove that if :math:`AL : LB = CL : LD`, the two circles are equal.

8. Through each vertex of a triangle, construct the circle orthogonal to the circumcircle whose center lies on the opposite side. Prove that these three circles are coaxal.

9. Let the tangents to the circumcircle of an acute-angled triangle :math:`ABC` at the vertices :math:`A, B, C` meet the opposite sides :math:`BC, CA, AB` at :math:`U, V, W`, respectively. Prove that the three circles having :math:`AU, BV, CW` as diameters form a coaxal pencil whose radical axis is the Euler line of triangle :math:`ABC`.

10. Suppose a variable circle moves so that the polar of a fixed point with respect to it remains a fixed line. Prove that the polar of any other fixed point with respect to this variable circle passes through a fixed point.

11. For a given coaxal pencil of circles, take a fixed point on the radical axis and join it to the pole of the radical axis with respect to a variable circle of the pencil. Prove that this joining line meets the variable circle in two points lying on a fixed circle.

**467. Theorem.** *The radical axes of a fixed circle (not belonging to a given coaxal pencil) with all the circles of that coaxal pencil are concurrent at a point lying on the radical axis of the pencil.*

Let :math:`(A), (B)` be two circles of a coaxal pencil :math:`(U)`, and let :math:`(S)` be a circle not in :math:`(U)`. The radical axes of the three pairs of circles:

.. math::

   (1) \qquad (S),\ (A); \quad (A),\ (B); \quad (S),\ (B)

are concurrent at a point :math:`I` (§ 425). For any other circle :math:`(C)` of :math:`(U)`, the radical axes of the three pairs:

.. math::

   (2) \qquad (S),\ (A); \quad (A),\ (C); \quad (S),\ (C)

are likewise concurrent at some point :math:`I'`. Because the first two radical axes in (2) coincide with the first two in (1), :math:`I'` coincides with :math:`I`, proving the theorem.

**468. Remark.** (a) Whenever :math:`I` lies exterior to :math:`(S)`, :math:`I` is the center of a circle orthogonal to :math:`(S)` that belongs to the coaxal pencil :math:`(W)` conjugate to :math:`(U)`.

(b) The circle :math:`(S)` determines an analogous point :math:`J` with respect to the conjugate pencil :math:`(W)`, lying on the radical axis of :math:`(W)`—which coincides with the line of centers of :math:`(U)` (§ 457). The points :math:`I` and :math:`J` are conjugate with respect to :math:`(S)` (§ 465).

**469. Problem.** *Construct a circle belonging to a given coaxal pencil and orthogonal to a given circle not in the pencil.*

Let :math:`(S)` be the given circle, :math:`(U)` the given coaxal pencil, :math:`c` its line of centers, and :math:`(W)` its conjugate pencil. Intersect the radical axis of :math:`(S)` and any circle :math:`(K)` of :math:`(W)` with the radical axis :math:`c` of :math:`(W)` to obtain :math:`J`. The circle of :math:`(U)` centered at :math:`J` solves the problem (§ 468 b).

The problem admits a unique solution whenever :math:`J` lies exterior to :math:`(S)`.

When :math:`(S)` belongs to the conjugate pencil :math:`(W)`, every circle of :math:`(U)` satisfies the problem.

**470. Problem.** *Construct a circle belonging to a given coaxal pencil and tangent to a given circle not belonging to the pencil.*

Let the radical axis of the given circle :math:`(S)` and any circle of the pencil :math:`(U)` intersect the radical axis of :math:`(U)` at :math:`I`, and let :math:`T, T'` be the points of tangency of the tangents drawn from :math:`I` to :math:`(S)`. Let the lines :math:`ST, ST'` meet the line of centers of :math:`(U)` at :math:`C, C'`; then the two circles :math:`(C, CT)` and :math:`(C', C'T')` are solutions of the problem.

No solution exists when :math:`I` lies interior to :math:`(S)`.

As an exercise, examine the special cases when the center of :math:`(S)` lies on the line of centers of :math:`(U)`, and when :math:`(S)` itself belongs to :math:`(U)`.

**471. Casey's Theorem.** *The power of a point with respect to a first circle minus its power with respect to a second circle equals—both in magnitude and in sign—twice the directed distance from the radical axis of the two circles to the point (oriented from the radical axis toward the point) multiplied by the directed segment joining their centers (oriented from the center of the first circle to the center of the second).*

.. [Fig. 116]

Let :math:`(A, a)` and :math:`(B, b)` (Fig. 116) be the two given circles, :math:`O` the intersection of their radical axis :math:`r` with :math:`AB`, and :math:`M, N` the feet of the perpendiculars :math:`PM, PN` dropped from the given point :math:`P` onto :math:`AB` and :math:`r`, respectively. Denoting the difference of powers by :math:`d^2`, we have:

.. math::

   d^2 = (PA^2 - a^2) - (PB^2 - b^2) = (PA^2 - PB^2) - (a^2 - b^2).

From the right triangles :math:`PMA` and :math:`PMB`:

.. math::

   PA^2 = PM^2 + AM^2, \quad PB^2 = PM^2 + BM^2;

hence:

.. math::

   PA^2 - PB^2 = AM^2 - BM^2.

Since :math:`O` has equal powers with respect to both circles:

.. math::

   OA^2 - a^2 = OB^2 - b^2, \quad \text{or} \quad OA^2 - OB^2 = a^2 - b^2.

Substituting yields:

.. math::

   d^2 = (AM^2 - BM^2) - (OA^2 - OB^2).

Evaluating successively in both magnitude and sign:

.. math::

   \begin{aligned}
   d^2 &= (AM + MB)(AM - MB) - (AO + OB)(AO - OB) \\
       &= AB(AM - MB - AO + OB) \\
       &= AB[(AO + OM) - (MO + OB) - AO + OB] \\
       &= 2\,AB \cdot OM = 2\,AB \cdot NP.
   \end{aligned}

**472. Corollary.** *The power, with respect to a first circle, of a point lying on a second circle equals—both in magnitude and in sign—twice the directed distance from the radical axis of the two circles to the point (oriented from the radical axis to the point) multiplied by the directed line of centers (oriented from the center of the first circle to the center of the second).*

This follows immediately because the power of a point with respect to a circle on which it lies is zero.

**473. Theorem.** *When a circle is coaxal with two given circles, the powers of any point on that circle with respect to the two given circles bear a constant ratio.*

In both magnitude and sign, this constant ratio equals the ratio of the directed distances from the centers of the first and second given circles to the center of the coaxal circle.

Let :math:`P` be any point on a circle :math:`(S)` coaxal with two given circles :math:`(A), (B)`, let :math:`u, v` be the powers of :math:`P` with respect to :math:`(A), (B)`, and let :math:`N` be the foot of the perpendicular from :math:`P` to the radical axis of the pencil :math:`(A), (B), (S)`. Then, in both magnitude and sign (§ 472):

.. math::

   u = 2\,NP \cdot AS, \quad v = 2\,NP \cdot BS;

consequently:

.. math::

   u : v = AS : BS,

which does not depend on the choice of :math:`P` on :math:`(S)`.

**474. Remark.** The signed ratio :math:`u : v` (§ 473) is negative when the center :math:`S` lies on the segment :math:`AB`, and positive when :math:`S` lies outside the segment :math:`AB`.

**475. Converse Theorem.** *The locus of a point whose powers with respect to two given circles maintain a constant ratio—both in magnitude and in sign—is a circle coaxal with the two given circles.*

If :math:`P` is a point of the locus, the circle :math:`(S)` passing through :math:`P` and coaxal with the given circles :math:`(A)`, :math:`(B)` (§ 451) will have for its center the point :math:`S` which divides the line of centers :math:`AB` of the given circles in the given ratio, internally, if the ratio is negative, and externally, if that ratio is positive (§ 474). Thus the position of the center :math:`S`, and therefore of the circle :math:`(S)`, is uniquely determined by the given ratio, independently of the position of :math:`P`; hence the proposition.

**476. Remark.** If the ratio is given only in magnitude (§ 475), the locus of :math:`P` consists of two circles coaxal with the given circles and having for centers the two points which divide the line of centers of the two given circles internally and externally in the given ratio.

**477. Theorem.** *The circle of similitude of two given circles is coaxal with these circles.*

If :math:`P` is a point of the circle of similitude of the two given circles :math:`(A, a)`, :math:`(B, b)`, we have:

.. math::

   PA : PB = a : b, \quad \text{or} \quad (PA^2 - a^2) : (PB^2 - b^2) = a^2 : b^2.

Thus the ratio of the powers of any point of the circle of similitude of the two given circles with respect to these circles is constant; hence the proposition (§ 475).

**478. Corollary.** *One of the two centers of similitude of two nonintersecting circles lies between the limiting points of the two circles.*

Indeed, the limiting points :math:`L, L'` of two circles :math:`(A), (B)` are inverse points with respect to any circle coaxal with :math:`(A), (B)` (§ 448 a), and in particular with respect to the circle of similitude of :math:`(A), (B)` (§ 477); hence the centers of similitude :math:`S, S'` of :math:`(A), (B)` are separated harmonically by the points :math:`L, L'`.

**479. Remark I.** *If from a point on the circle of similitude of two circles tangents can be drawn to these circles, the ratio of these tangents is equal to the ratio of the radii of the circles.*

**480. Remark II.** *Two circles subtend equal angles at any point of their circle of similitude.*

For if :math:`MP, MQ` (Fig. 117) are the tangents to the circles :math:`(A, a)`, :math:`(B, b)` from a point :math:`M` of their circle of similitude, we have (§ 479):

.. math::

   MP : MQ = a : b;

hence the two right triangles :math:`MPA, MQB` are similar.

.. FIG. 117: Two circles (A) and (B) on line of centers ABC with a point M on their circle of similitude, tangents MP and MQ, radii AP and BQ, and equal angles AMP and BMQ marked at M.

**481. Theorem.** *The circle of similitude of two circles is the only circle which is coaxal with these circles and divides their line of centers harmonically.*

The circles having for diameters the segments harmonic to the segment :math:`AB` determined by the centers :math:`A, B` of two given circles :math:`(A), (B)` form a coaxal pencil :math:`(X)` having the points :math:`A, B` for limiting points (§ 448 b), and the circle of similitude :math:`(S)` of :math:`(A), (B)` belongs to :math:`(X)`.

On the other hand :math:`(S)` belongs to the coaxal pencil :math:`(Z)` determined by :math:`(A)` and :math:`(B)` (§ 477). Now the two pencils :math:`(X)` and :math:`(Z)` cannot have more than one circle in common (§ 441); hence the proposition.

**482. Definition.** The two circles :math:`(S)` and :math:`(S')` belonging to the coaxal system of two given circles :math:`(A)` and :math:`(B)` whose centers coincide with the centers of similitude of :math:`(A)` and :math:`(B)` are called the *circles of antisimilitude* of :math:`(A)` and :math:`(B)`.

The circle centered at the external (direct) center of similitude is the external (direct) circle of antisimilitude, while that centered at the internal (indirect) center of similitude is the internal (indirect) circle of antisimilitude.

When :math:`(A)` and :math:`(B)` intersect, both circles of antisimilitude are real; when :math:`(A)` and :math:`(B)` do not intersect, only one of them is real (§ 478).

**483. Theorem.** *The two circles of antisimilitude of two intersecting circles are orthogonal.*

Since the circles of antisimilitude :math:`(S)` and :math:`(S')` together with the circle of similitude :math:`(SS')` all lie in the coaxal pencil determined by the two intersecting circles :math:`(A)` and :math:`(B)` (§§ 482, 477), the three circles are coaxal, whence :math:`(S)` and :math:`(S')` are orthogonal (§ 365 b).

**484. Theorem.** *The locus of a point* :math:`M` *whose powers with respect to two given circles are equal in magnitude and opposite in sign is a circle coaxal with the given circles.*

The ratio of the powers of the variable point :math:`M` for the two given circles is constant, namely equal to :math:`-1`; hence the proposition (§ 475).

**485. Definition.** The locus of :math:`M` (§ 484) is called the *radical circle* of the two given circles.

**486. Remark.** If :math:`(A, a)`, :math:`(B, b)` are the given circles, we have, for any point :math:`M` of the radical circle :math:`(L)`:

.. math::

   MA^2 - a^2 = -(MB^2 - b^2), \qquad \text{or} \qquad MA^2 + MB^2 = a^2 + b^2;

hence (locus 10, § 11) the center :math:`L` of :math:`(L)` is the midpoint of :math:`AB`, and the square of the radius of :math:`(L)` is given by the formula:

.. math::

   \text{(1)} \qquad \tfrac{1}{2}(a^2 + b^2) - \tfrac{1}{4}AB^2, \qquad \text{or} \qquad \tfrac{1}{2}\!\left(a^2 + b^2 - \tfrac{1}{2}AB^2\right).

**487. Discussion.** (a) If the given circles intersect, their radical circle is always real, because a circle coaxal with them can always be drawn with center at the midpoint of their line of centers.

(b) If :math:`(A, a)` and :math:`(B, b)` do not intersect, the radical circle :math:`(L)` is real whenever the midpoint :math:`L` of :math:`AB` lies outside the segment bounded by the limiting points of the coaxal pencil determined by :math:`(A)` and :math:`(B)`. This always holds when :math:`A` and :math:`B` lie on the same side of the radical axis, and may or may not hold when :math:`A` and :math:`B` lie on opposite sides of the radical axis.

Formula (1) (§ 486) provides a direct algebraic criterion: :math:`(L)` is a real circle, a point-circle, or imaginary according as :math:`a^2 + b^2 - \tfrac{1}{2}AB^2` is positive, zero, or negative.

(c) If :math:`a^2 + b^2 = AB^2`, the square of the radius of :math:`(L)` equals :math:`\tfrac{1}{4}AB^2`; that is, if the two given circles are orthogonal, their radical circle coincides with the circle having their line of centers :math:`AB` as diameter.

**488. Theorem.** *If the two chords determined on a transversal by two given circles are harmonic, the midpoints of these chords lie on the radical circle of the given circles. Conversely.*

If :math:`CD, EF` are the two chords determined by the circles :math:`(A), (B)` on the same transversal, and :math:`P` is the midpoint of :math:`CD`, the powers of :math:`P` for the circles :math:`(A), (B)` are, respectively:

.. math::

   PC \cdot PD = -PC^2, \qquad PE \cdot PF.

Now if :math:`(CDEF) = -1`, we have (§ 346):

.. math::

   \text{(1)} \qquad PC^2 = PE \cdot PF.

Similarly for the midpoint of :math:`EF`. Hence the proposition (§ 484).

Conversely, if :math:`P` lies on the radical circle of :math:`(A), (B)`, we have, by definition:

.. math::

   -PC^2 = -PE \cdot PF, \qquad \text{or} \qquad PC^2 = PE \cdot PF,

and the two chords :math:`CD, EF` are harmonic (§ 347).

**489. Corollary.** *Through a given point* :math:`M` *of the radical circle of two given circles pass, in general, two transversals on which the given circles determine two harmonic chords, namely, the two transversals which are perpendicular at* :math:`M` *to the lines joining* :math:`M` *to the centers of the given circles.*

Even when the radical circle :math:`(L)` is real, these perpendiculars at :math:`M` can always be drawn, though they need not intersect the given circles in real points.

**490. Remark.** A transversal on which two orthogonal circles determine two harmonic chords passes through the center of at least one of the two circles.

Indeed, when the two given circles are orthogonal, their centers :math:`A` and :math:`B` lie on the radical circle :math:`(L)` (§ 487 c), so for any point :math:`M` on :math:`(L)` the perpendicular to :math:`AM` at :math:`M` passes through the diametrically opposite point :math:`B` of :math:`A` on :math:`(L)`.

.. rubric:: EXERCISES

1. A variable circle :math:`APQ` passes through a given point :math:`A` and intersects a given line in :math:`P, Q`. If the power of :math:`A` with respect to a second variable circle :math:`(M)` passing through :math:`P, Q` is constant, prove that the distance between the centers of the two variable circles is constant.
2. A variable circle passes through a fixed point and has its center on a fixed circle. Prove that the radical axis of the variable circle and the fixed circle is tangent to a fixed circle.
3. Find the locus of a point whose tangent length to a given circle is the mean proportional between a given segment and the distance of the point from a given line.
4. Prove that the circle having an internal angle bisector of a triangle as diameter is coaxal with the incircle and the excircle centered on that bisector. State and prove an analogous proposition for an external angle bisector.
5. Prove that the circle on the segment joining the centroid and the orthocenter of a triangle as diameter is coaxal with the circumcircle and the nine-point circle of the triangle.

6. If a line drawn through a point of intersection of two circles intersects those circles again in :math:`P` and :math:`Q`, prove that the midpoint of :math:`PQ` lies on the radical circle of the two given circles.
7. Through a given point in the plane, construct a transversal on which two given circles determine harmonic chords.
8. Construct a line parallel to a given line that intersects two given circles in two harmonic pairs of points.
9. Through the common point :math:`O` of three circles :math:`(P)`, :math:`(Q)`, :math:`(R)`, construct a secant meeting the circles again in :math:`A, B, C` such that the ratio :math:`AB : AC` equals a given value.
10. Given four points in the plane, prove that the sum of the inverses (reciprocals) of the powers of each point with respect to the circle through the other three points is zero.
11. Prove that: (a) the power of any point with respect to the radical circle of two given circles equals half the sum of its powers with respect to the two given circles; (b) the sum of the powers of a point with respect to three given circles equals the sum of its powers with respect to the three pairwise radical circles of the given circles.

.. rubric:: H. THREE CIRCLES

**491. Problem.** *Construct a circle orthogonal to three given circles with noncollinear centers.*

The center :math:`R` of the required circle must lie on each of the three pairwise radical axes of the given circles :math:`(A), (B), (C)` (§ 428); hence :math:`R` is the common point of those three radical axes (§ 425). The circle :math:`(R)` centered at :math:`R` and orthogonal to one of :math:`(A), (B), (C)` is then orthogonal to all three and solves the problem.

**492. Definition.** The point :math:`R` (§ 491) is called the *radical center* or the *orthogonal center* of the three circles. The circle :math:`(R)` is called the *orthogonal circle* of the three given circles.

**493. Remark.** The radical center :math:`R` has equal powers with respect to the three given circles and is always a real point. The orthogonal circle :math:`(R)` exists as a real circle if and only if the common power of :math:`R` is positive — that is, if :math:`R` lies outside each of the given circles.

**494. Theorem.** *The orthogonal circle of three given circles is the locus of a point whose polars with respect to the three given circles are concurrent.*

If the polars of a point :math:`P` with respect to the three given circles meet in a point :math:`Q`, then the circle :math:`(PQ)` on diameter :math:`PQ` is orthogonal to each of the three given circles (§ 387); consequently :math:`(PQ)` coincides with the orthogonal circle :math:`(R)` of the given circles.

----

See :ref:`Commentary on Chapter VIII: Circles <ch08-circles-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
