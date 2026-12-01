:layout: book
:type: section
:order: 1
:title: Theory and Applications of Circular Inversion
:folio: 0249
:page: 230
:folios: 0249, 0250, 0251, 0252, 0253, 0254, 0255, 0256, 0257, 0258, 0259, 0260, 0261, 0262
:pages: 230–243
:excerpt: Develops conformal transformation by reciprocal radii—circular inversion  mathcal{I}(O, k) (§§ 518–546, Folios 0249–0262, pp. 230–243)—converting intractable circle-tangency configurations into elementary rectilinear geometry.
:card_image: hero.svg
:media_style: vector

.. _ch09-inversion-main-theory-and-applications-of-circular-inversion:

Theory and Applications of Circular Inversion
=============================================

.. rubric:: Chapter IX: Inversion • Articles §§ 518–546 (Folios 0249–0262, pp. 230–243)

.. picture:: hero.svg
   :alt: Circle of inversion centered at O mapping inner circle AB onto outer circle BA' with collinear inverse pair P, P'
   :caption: Circular Inversion (O, k): Inverse Circles C₁ ↔ C₂ with Homologous Ray O–P–P'

Develops conformal transformation by reciprocal radii—:term:`circular inversion <inversion>` :math:`\mathcal{I}(O, k)` (**§§ 518–546**, Folios ``0249``–``0262``, pp. ``230``–``243``)—converting intractable circle-tangency configurations into elementary rectilinear geometry.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 518–531 — Images of Lines, Circles & Conformal Angle Preservation**: Lines and circles through :math:`O` invert into lines; lines and circles not through :math:`O` invert into circles; angles between intersecting curves are preserved in magnitude; metric law :math:`A'B' = |k| \cdot AB / (OA \cdot OB)`.
* **§§ 532–534 — Peaucellier's Inversor Linkage (§ 533)**: Proves that :person:`Peaucellier's <peaucellier>` 1864 seven-bar rhombic cell realizes exact mathematical inversion and converts circular arc motion into a rigorous straight line without any reference straightedge!
* **§§ 535–546 — Ptolemy, Steiner Porism & Feuerbach by Inversion (§ 540)**: Proves Ptolemy's theorem and inequality by inverting from a vertex, resolves Steiner's porismatic ring of tangent circles via concentric inversion, and proves :term:`Feuerbach's theorem <feuerbach-theorem>` in a single paragraph by inverting from the midpoint of the interior common tangent to :math:`(I)` and :math:`(I_a)`!

Constructive & Symbolic Connections
-----------------------------------

Modeled symbolically in the ``circular_inversion`` hero diagram (:math:`OP \cdot OP' = 36` over :math:`\mathbb{Q}`) and reproducible algebraically in ``geometor/model``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: CHAPTER IX — INVERSION

**518. Definitions.** Given a fixed point :math:`O`, called the *center* (or *pole*) *of inversion*, and a nonzero constant :math:`k`, called the *constant of inversion*, we associate with each point :math:`P` of the plane the point :math:`P'` on the line :math:`OP` determined by :math:`OP \cdot OP' = k`. The point :math:`P'` is called the *inverse* of :math:`P`, and clearly :math:`P` is likewise the inverse of :math:`P'`.

When :math:`k > 0`, :math:`P` and :math:`P'` lie on the same side of :math:`O`; when :math:`k < 0`, they lie on opposite sides of :math:`O`.

For :math:`k > 0`, the circle :math:`(O)` centered at :math:`O` with squared radius :math:`k` is called the *circle of inversion*, and its radius :math:`\sqrt{k}` is the *radius of inversion*. Every point on :math:`(O)` coincides with its own inverse, and any pair :math:`P, P'` are inverse with respect to :math:`(O)` in the earlier sense (§ 358).

The line :math:`OP` connecting :math:`P` to the center of inversion :math:`O` is called the *radius vector* of :math:`P`. The inversion with center :math:`O` and constant :math:`k` is often denoted by :math:`(O, k)`.

When :math:`P` and :math:`P'` correspond under :math:`(O, k)` and :math:`P` traces a curve :math:`(C)`, the locus :math:`(C')` traced by :math:`P'` is called the *inverse of the curve* :math:`(C)`.

**519. Theorem.** *Two points* :math:`P, Q` *and their corresponding points* :math:`P', Q'` *are collinear, or concyclic.*

In the noncollinear case, the lines :math:`PQ` and :math:`P'Q'` are antiparallel with respect to the radii vectors :math:`OPP'` and :math:`OQQ'`.

**520. Problem.** *Given the lengths of the radii vectors of two given points and the length of the segment joining those points, to find the length of the segment joining their inverse points.*

.. FIG. 125: Pole O with dashed rays OPP' and OQQ' through four concyclic points P, Q, Q', P' and solid antiparallel chords PQ and P'Q'.

Let :math:`P'` and :math:`Q'` be the inverses of :math:`P` and :math:`Q` under the inversion :math:`(O, k)` (Fig. 125). Since :math:`OP \cdot OP' = k` and triangles :math:`OPQ` and :math:`OP'Q'` are similar, we have:

.. math::

   P'Q' : PQ = OP' : OQ = OP \cdot OP' : OP \cdot OQ = k : OP \cdot OQ;

therefore:

.. math::

   \text{(f)} \qquad P'Q' = PQ\,(k : OP \cdot OQ).

**521. Theorem.** *If a point describes a straight line not passing through the center of inversion, the inverse point describes a circle passing through the center of inversion.*

Let :math:`A` be the foot of the perpendicular dropped from the pole of inversion :math:`O` onto the given line :math:`x`, let :math:`P` be any point on :math:`x`, and let :math:`A', P'` be the inverses of :math:`A, P` (Fig. 126). Because :math:`AP` and :math:`A'P'` are antiparallel with respect to lines :math:`OAA'` and :math:`OPP'` (§ 519), we have :math:`\angle A'P'P = \angle PAO = 90^\circ`; hence :math:`P'` traces the circle :math:`(OA')` having :math:`OA'` as diameter.

*Otherwise.* Let :math:`B` be the reflection of :math:`O` across :math:`x`, and let :math:`B'` be the inverse of :math:`B` (Fig. 126). Since :math:`B, B', P, P'` are concyclic, triangles :math:`OBP` and :math:`OB'P'` are similar; moreover, :math:`\triangle OPB` is isosceles, so :math:`B'P' = B'O`. Thus the variable point :math:`P'` remains at the constant distance :math:`B'O` from the fixed point :math:`B'`, establishing the theorem.

**522. Remark.** (a) Theorem § 521 is commonly stated more briefly: *The inverse of a straight line is a circle through the center of inversion.*

(b) The two proofs of § 521 supply two distinct constructions for the circle inverse to a given line.

.. FIG. 126: Circle on horizontal diameter OA' centered at B', vertical line x meeting OA' at A with reflection B of O across x, dashed ray OPP', and dashed segments PB, P'B', and P'A'.

(c) In Fig. 126, corresponding inverse points lie on the same side of :math:`O`, indicating :math:`k > 0` and a real circle of inversion :math:`(O)`. Both proofs remain valid whether :math:`k` is positive or negative; the reader may draw the negative case.

(d) When the circle of inversion is real, the given line :math:`x` is the radical axis of the circle of inversion :math:`(O)` and the circle :math:`(OA')` inverse to :math:`x`.

Indeed (Fig. 126):

.. math::

   AO \cdot AA' = AO(AO + OA') = AO^2 + AO \cdot OA' = AO^2 - OA \cdot OA'.

Here :math:`AO \cdot AA'` is the power of :math:`A` with respect to :math:`(OA')`, while :math:`AO^2 - OA \cdot OA'` is the power of :math:`A` with respect to :math:`(O)` (since :math:`OA \cdot OA'` is the square of its radius); hence the claim.

(e) From

.. math::

   k = OB \cdot OB' = 2OA \cdot OB',

it follows that the radius :math:`OB'` of the inverse circle :math:`(OA')` equals :math:`k : 2OA`.

**523. Converse Theorem.** *If a point describes a circle passing through the center of inversion, the inverse point describes a straight line perpendicular to the line joining the center of the given circle to the center of inversion.*

The proof follows immediately by reversing the steps of either proof of § 521.

More briefly: *The inverse of a circle passing through the center of inversion is a straight line.*

**524. Theorem.** *A straight line and a circle may be considered inverse figures in two different ways.*

By §§ 521 and 523, any center of inversion exchanging a circle and a straight line :math:`x` must be an endpoint of the diameter :math:`d` of the circle perpendicular to :math:`x`. Conversely, choosing either endpoint :math:`O` of :math:`d` as pole and taking the inversion constant :math:`k` to be the product of the distances from :math:`O` to :math:`x` and from :math:`O` to its diametric opposite on the circle maps :math:`x` onto the given circle (§ 521).

In the special case where :math:`x` is tangent to the circle, only the point diametrically opposite the point of contact can serve as the center of inversion.

**525. Theorem.** *If a point describes a circle not passing through the center of inversion, the inverse point describes a circle not passing through the center of inversion.*

Let the ray :math:`OP` from the center of inversion :math:`O` to a variable point :math:`P` on the given circle :math:`(C)` intersect :math:`(C)` again at :math:`Q` (Fig. 127), and let :math:`P'` be the inverse of :math:`P` under :math:`(O, k)`.

.. FIG. 127: Pole O on the horizontal line of centers with circle (C) (diameter AB) and homothetic inverse circle (D) (diameter A'B', center D, point I on DB'), secant OPQP', and parallel radii CQ and DP'.

Denoting by :math:`p` the power of :math:`O` with respect to :math:`(C)`, we have:

.. math::

   OP \cdot OP' = k, \qquad OP \cdot OQ = p; \qquad \text{hence} \qquad OP' : OQ = k : p.

Thus, as :math:`Q` varies on :math:`(C)` along with :math:`P`, the point :math:`P'` traces a circle :math:`(D)` homothetic to :math:`(C)` with center of homothecy :math:`O` and ratio of homothecy :math:`k : p`.

**526. Remark.** (a) More concisely: *The inverse of a circle is a circle.*

(b) The center of inversion is a center of similitude of the given circle and its inverse circle.

(c) Inverse points :math:`P` and :math:`P'` are antihomologous points on the two inverse circles, and :math:`P'` traverses :math:`(D)` in the opposite orientation to :math:`P` traversing :math:`(C)`.

(d) If :math:`R` and :math:`R'` are the radii of :math:`(C)` and :math:`(D)` (Fig. 127), then:

.. math::

   R' : R = OP' : OQ = OP \cdot OP' : OP \cdot OQ = k : p,

so that:

.. math::

   R' = R\,(k : p).

(e) When the constant of inversion equals the power of :math:`O` with respect to :math:`(C)`, :math:`P'` coincides with :math:`Q` and the circle inverts into itself. For :math:`k > 0` (a real circle of inversion), this states: *A circle orthogonal to the circle of inversion inverts into itself.*

**527. Observation.** Crucially, the center :math:`D` of the inverse circle :math:`(D)` (§ 526) is *not* the inverse of the center :math:`C` of :math:`(C)`. To find the inverse :math:`I` of :math:`C`, let :math:`A, B` be the diametric endpoints of :math:`(C)` on line :math:`OCD`, with inverses :math:`A', B'` (Fig. 127). In both magnitude and sign:

.. math::

   OA + OB = 2OC, \qquad OA \cdot OA' = OB \cdot OB' = OC \cdot OI = k;

dividing the terms of the first relation by these equal products yields:

.. math::

   \frac{1}{OA'} + \frac{1}{OB'} = \frac{2}{OI}.

Hence :math:`I` is the harmonic conjugate of :math:`O` with respect to :math:`A', B'` (§ 348); in other words, *the center of a circle inverts into the inverse, with respect to the inverse circle, of the center of inversion.*

**528. Theorem.** *Any two circles may be considered as the inverse to one another, in two different ways.*

If two circles are mutually inverse, the pole of inversion must be one of their centers of similitude (§ 526 b), and the constant of inversion must equal the product of the distances from that center of similitude to two antihomologous points on the two circles (§ 526).

Conversely, for any two given circles, choosing the pole and constant of inversion in this manner transforms one circle into the other (§ 525), completing the proof.

**529. Definitions.** When two curves meet at a point :math:`P`, the angle formed by their tangents at :math:`P` is called their *angle of intersection*. The angle of intersection of a curve and a straight line is the angle between the line and the tangent to the curve at their common point. In particular, a straight line cuts a circle orthogonally if and only if it passes through the center of the circle.

**530. Theorem.** *The tangents to two inverse curves at two corresponding points are symmetrical with respect to the mediator of the segment determined by the points of contact.*

Let :math:`A, A'` and :math:`B, B'` be two pairs of corresponding points on inverse curves :math:`(C)` and :math:`(C')` (Fig. 128). In the cyclic quadrilateral :math:`ABB'A'` (§ 519), :math:`\angle A'AB = \angle A'B'D`.

.. FIG. 128: Pole O with rays OAA'U and OBB'D cutting inverse curves (C) at A, B and (C') at A', B' (toward P), dashed secants AB and A'B', and solid tangents AT and TA'E meeting at T on the vertical mediator of AA'.

Let :math:`B` approach :math:`A` along :math:`(C)`. In the limit, the secants :math:`AB` and :math:`A'B'` become the tangents :math:`AT` and :math:`A'T` to :math:`(C)` and :math:`(C')` at :math:`A` and :math:`A'`, while the ray :math:`OBB'` tends to :math:`OAA'`. Consequently, the angles :math:`\angle A'AB` and :math:`\angle A'B'D` approach :math:`\angle A'AT` and :math:`\angle EA'U = \angle AA'T`, proving that :math:`AT` and :math:`A'T` are symmetric with respect to the perpendicular bisector of :math:`AA'`.

Notice that although :math:`\angle TAA'` and :math:`\angle TA'A` have equal magnitudes, they carry opposite signs when measured from the radius vector :math:`OAA'` as initial line.

**531. Theorem.** *If two curves intersect, their angle of intersection is equal to the angle of intersection of the inverse curves at the corresponding point.*

Let :math:`AT` and :math:`AR` be the tangents to the two curves at their intersection :math:`A`, and let :math:`A'T` and :math:`A'R` be the tangents to the inverse curves at the corresponding point :math:`A'`. By § 530, both :math:`T` and :math:`R` lie on the perpendicular bisector of :math:`AA'`, making triangles :math:`TAR` and :math:`TA'R` congruent and giving :math:`\angle TAR = \angle TA'R`.

Succinctly: *Inversion preserves angles.*

**532. Corollary.** (a) *Inversion preserves orthogonality.* (b) *Inversion preserves contact.*

**533. Peaucellier's Cell.** Let :math:`ABCD` (Fig. 129) be a rhombus constructed from four equal rigid bars hinged at the vertices, with joints :math:`B` and :math:`D` linked to a fixed pivot :math:`O` by two equal rigid bars :math:`OB = OD` hinged at :math:`O` and at :math:`B, D`.

.. FIG. 129: Peaucellier's cell with fixed pivot O, rhombus ABCD, equal links OB = OD, dashed perpendicular diagonals OAEC and DEB, driving circle centered at M through O and A, and vertical straight line traced by C.

The points :math:`O, A, C` and the midpoint :math:`E` of :math:`BD` lie on the perpendicular bisector of :math:`BD`, yielding:

.. math::

   \begin{aligned}
   OA \cdot OC &= (OE - AE)(OE + AE) = OE^2 - AE^2 \\
               &= (OD^2 - DE^2) - (AD^2 - DE^2) = OD^2 - AD^2.
   \end{aligned}

Therefore :math:`A` and :math:`C` are inverse points under the inversion centered at :math:`O` whose circle of inversion has radius equal to the leg of a right triangle with hypotenuse :math:`OD` and other leg :math:`AD`. As :math:`A` traces any curve, :math:`C` traces its inverse curve.

In particular, if :math:`A` is connected by a rigid link to a fixed point :math:`M` with :math:`MA = MO`, then :math:`A` describes a circle passing through :math:`O`;

consequently, :math:`C` traces a straight line perpendicular to :math:`MO` (§ 523). This mechanism, known as *Peaucellier's Cell*, converts circular motion into exact rectilinear motion.

**534. Observation.** Under an inversion, geometric relations within a figure :math:`(F)` correspond to transformed relations in the inverse figure :math:`(F')`. The fundamental theorems just established let us translate any property :math:`(P)` of :math:`(F)` into its counterpart :math:`(P')` in :math:`(F')` and vice versa.

This correspondence provides a powerful method of proof: to prove a property of :math:`(F)`, choose a convenient inversion sending :math:`(F)` into a simpler figure :math:`(F')` where the corresponding property :math:`(P')` is readily established, thereby proving the desired property of :math:`(F)`. The same method applies to geometric constructions, as the following propositions illustrate.

**535. Theorem.** *If two of the four circles determined by four points taken three at a time are orthogonal, the remaining two circles are also orthogonal.*

.. FIG. 130: Two orthogonal circles (ABC) and (ABD) meeting at A and B, rays AC'C and AD'D, line C'D', and dashed perpendicular inverse lines BC' and BD' meeting at right angle at B.

Let :math:`A, B, C, D` (Fig. 130) be the four points, and assume circles :math:`ABC` and :math:`ABD` are orthogonal. Under the inversion with circle of inversion :math:`(A, AB)`, the point :math:`B` is fixed, and circles :math:`ABC` and :math:`ABD` invert into two straight lines (§ 523) meeting at a right angle at :math:`B` (§ 532 a) and passing respectively through the inverses :math:`C'` and :math:`D'` of :math:`C` and :math:`D`.

Circle :math:`CDA` inverts into the line :math:`C'D'` (§ 523), while circle :math:`CDB` inverts into the circle :math:`C'D'B` (§ 525). Because :math:`\angle C'BD'` is a right angle, :math:`C'D'` is a diameter of circle :math:`C'D'B` and therefore cuts it orthogonally; hence circles :math:`(CDA)` and :math:`(CDB)` are orthogonal (§ 532 a).

*Otherwise.* Let :math:`p` be the power of :math:`C` with respect to circle :math:`ABD`. The inversion :math:`(C, p)` maps circle :math:`ABD` into itself (§ 526 e), and lines :math:`CA, CB, CD` meet :math:`ABD` again in the inverses :math:`A', B', D'` of :math:`A, B, D`. Circle :math:`CAB` inverts into line :math:`A'B'`, which must be a diameter of :math:`ABD` because circles :math:`ABC` and :math:`ABD` are orthogonal. Meanwhile circles :math:`CDA` and :math:`CDB` invert into lines :math:`D'A'` and :math:`D'B'`; since these lines meet at a right angle on the diameter :math:`A'B'`, circles :math:`CDA` and :math:`CDB` are orthogonal.

**536. Ptolemy's Theorem and Its Extension.** *For any quadrilateral, the sum of the products of the two pairs of opposite sides equals the product of the diagonals if the quadrilateral is cyclic, and strictly exceeds it if the quadrilateral is not cyclic.*

.. FIG. 131: Apex O with rays OAA', OBB', OCC', quadrilateral OABC with diagonal AC, and inverse triangle A'B'C'.

Consider quadrilateral :math:`OABC` (Fig. 131), and let :math:`A', B', C'` be the inverses of :math:`A, B, C` under the inversion :math:`(O, k)`. By formula (f) of § 520:

.. math::

   \frac{AB}{OA \cdot OB} = \frac{A'B'}{k}, \qquad \frac{BC}{OB \cdot OC} = \frac{B'C'}{k}, \qquad \frac{AC}{OA \cdot OC} = \frac{A'C'}{k}.

Whenever :math:`OABC` is not cyclic, the inverse images :math:`A', B', C'` are noncollinear (§ 525), so by the triangle inequality:

.. math::

   \text{(1)} \qquad A'B' + B'C' > A'C';

whence:

.. math::

   \text{(2)} \qquad \frac{AB}{OA \cdot OB} + \frac{BC}{OB \cdot OC} > \frac{AC}{OA \cdot OC},

or equivalently:

.. math::

   \text{(3)} \qquad AB \cdot OC + BC \cdot OA > AC \cdot OB.

When :math:`OABC` is cyclic, the inverse points :math:`A', B', C'` are collinear (§ 523), so in (1), (2), and (3) the inequality sign is replaced by equality.

**537. Theorem.** *If a circle is tangent internally (or externally) to the circumcircle of a triangle and to two sides of the triangle, the line joining its points of contact with the sides passes through the incenter (or corresponding excenter) of the triangle.*

Let circle :math:`PQT` touch the circumcircle :math:`(O)` of triangle :math:`ABC` internally at :math:`T` (Fig. 132) and touch sides :math:`AB, AC` at :math:`P, Q`, and let :math:`I` be the midpoint of :math:`PQ`.

.. FIG. 132: Triangle ABC in circumcircle (O) with internal mixtilinear circle PQT touching AB at P, AC at Q, and (O) at T, midpoint I of PQ, inverse line B'C' cutting AT at T', dashed perpendiculars IP' and IQ', and auxiliary point M on AI.

Let :math:`B', C'` be the inverses of :math:`B, C` in the inversion :math:`(A, AI^2)`; then line :math:`B'C'` is the inverse of :math:`(O)`, and line :math:`AT` meets :math:`B'C'` in the inverse :math:`T'` of :math:`T`.

Let :math:`P', Q'` be the inverses of :math:`P, Q`. Since :math:`AP \cdot AP' = AI^2` and triangle :math:`AIP` has a right angle at :math:`I`, :math:`P'` is the foot of the perpendicular from :math:`I` onto hypotenuse :math:`AP`, and likewise :math:`Q'` is the foot from :math:`I` onto :math:`AQ`. Now circle :math:`P'Q'T'` is the inverse of :math:`PQT` and is therefore tangent to :math:`B'C'` at :math:`T'` (§ 532 b); consequently :math:`I` is the excenter of triangle :math:`AB'C'` opposite :math:`A`.

The circle :math:`IB'C'` intersects :math:`AI` in the incenter :math:`M` of triangle :math:`AB'C'` (§ 122 a), so in the cyclic quadrilateral :math:`IB'MC'`:

.. math::

   \angle B'IM = \angle B'C'M = \tfrac{1}{2}\angle B'C'A = \tfrac{1}{2}\angle ABC,

because :math:`BC` and :math:`B'C'` are antiparallel with respect to :math:`AB` and :math:`AC`. Likewise :math:`BI` and :math:`B'I` are antiparallel with respect to :math:`AB` and :math:`AI` (as :math:`B', I` are the inverses of :math:`B, I`), yielding:

.. math::

   \angle ABI = \angle B'IA = \angle B'IM = \tfrac{1}{2}\angle ABC.

Hence :math:`I` is the incenter of :math:`ABC`. The case of external tangency is proved analogously.

**538. Problem.** *Find an inversion which transforms three given circles into themselves.*

The power :math:`p` of the required pole :math:`S` with respect to each given circle must equal the inversion constant :math:`k` (§ 526 e); therefore :math:`S` must be the radical center of the three circles and :math:`k` must equal that common power, yielding a unique solution when the centers are noncollinear (§ 493). If the three centers are collinear, there are infinitely many solutions when the circles are coaxal and no solution otherwise.

**539. Problem.** *Find the inversion which transforms three given circles with noncollinear centers into three circles having their centers on a given straight line.*

Because the three inverse circles are orthogonal to the given line :math:`s`, line :math:`s` must be the inverse of a circle passing through the center of inversion :math:`O` and orthogonal to all three given circles — namely, :math:`O` must lie on their orthogonal circle :math:`(R)`. Hence, whenever :math:`(R)` is real, :math:`O` is either endpoint of the diameter of :math:`(R)` perpendicular to :math:`s`.

**540. Theorem.** *A coaxal pencil of circles inverts into a coaxal pencil of circles.*

Let :math:`(P)` and :math:`(Q)` be two circles of the coaxal pencil :math:`(E)` conjugate to the given coaxal pencil :math:`(F)`. Every circle :math:`(C)` of :math:`(F)` inverts into a circle :math:`(C')` orthogonal to the inverse circles :math:`(P')` and :math:`(Q')` (§ 532 a), so :math:`(C')` ranges over a coaxal pencil :math:`(F')` (§ 455).

**541. Discussion.** One of the two conjugate coaxal pencils :math:`(E)` and :math:`(F)`, say :math:`(F)`, possesses two basic points :math:`A, B`, which serve as the limiting points of :math:`(E)`. The inverse circles :math:`(F')` of :math:`(F)` pass through the inverse points :math:`A', B'` of :math:`A, B`.

The circles of :math:`(E)` invert into the coaxal pencil :math:`(E')` conjugate to :math:`(F')`; hence :math:`A'` and :math:`B'` are the limiting points of :math:`(E')`.

In particular, choosing one limiting point, say :math:`A`, as the pole of inversion maps the circles of :math:`(F)` into straight lines through :math:`B'`; every circle of :math:`(E')` cuts all those lines orthogonally, so :math:`(E')` becomes a family of concentric circles centered at :math:`B'`.

**542. Corollary.** *Under an inversion, two points that are inverse with respect to a circle invert into two points that are inverse with respect to the inverse circle.*

Indeed, the limiting points :math:`A, B` (§ 541) are inverse with respect to any chosen circle :math:`(M)` of :math:`(E)`, and their images :math:`A', B'` are inverse with respect to the inverse circle :math:`(M')`.

**543. Theorem.** *Two inverse circles and the circle of inversion are coaxal.*

Let :math:`(C)` and :math:`(C')` be mutually inverse with respect to the circle of inversion :math:`(S)`. If :math:`(S)` and :math:`(C)` intersect in two points, those points are fixed by inversion, so :math:`(C')` passes through them as well. If :math:`(S)` and :math:`(C)` do not intersect, their coaxal pencil has two limiting points :math:`L, L'`; being inverse in :math:`(S)` they swap under inversion, and being inverse in :math:`(C)` they remain inverse in :math:`(C')` (§ 542), whence :math:`(S), (C), (C')` belong to the same coaxal pencil (§ 448 b).

**544. Corollary.** *If two circles are mutually inverse with respect to a third circle as circle of inversion, that third circle is a circle of antisimilitude of the first two circles.*

Indeed, the center :math:`S` of the circle of inversion :math:`(S)` is a center of similitude of :math:`(C)` and :math:`(C')` (§ 526 b), and :math:`(S)` is coaxal with :math:`(C)` and :math:`(C')` (§ 543); hence the claim.

**545. Theorem.** *In any triangle, the circumcircle, the nine-point circle, the polar circle, and the circumcircle of the tangential triangle are coaxal.*

Vertex :math:`A` and the altitude foot :math:`D` on :math:`BC` are inverse points with respect to the polar circle :math:`(H)` of :math:`ABC`, as are the pairs :math:`(B, E)` and :math:`(C, F)`. Thus the circumcircle :math:`(O) = ABC` and the nine-point circle :math:`(N) = DEF` are inverse with respect to :math:`(H)`, so :math:`(O), (N), (H)` are coaxal (§ 543).

Next, the intersection :math:`L` of the tangents to :math:`(O)` at :math:`B` and :math:`C` is the pole of :math:`BC` with respect to :math:`(O)`; therefore :math:`L` and the midpoint :math:`A'` of :math:`BC` are inverse points with respect to :math:`(O)`. The same holds for :math:`M, B'` and

Hence all four circles :math:`(O), (N), (H), (T)` belong to the same coaxal pencil (§ 441).

**546. Corollary.** *The circumcenter of the tangential triangle lies on the Euler line of the given triangle* (§ 443).

.. rubric:: EXERCISES

1. Prove that tangents drawn from the center of inversion to a curve are also tangent to the inverse curve.
2. When two circles are inverted with respect to an arbitrary pole, into what figure does their line of centers invert?
3. Prove that formula (f) (§ 520) remains valid when :math:`P` and :math:`Q` are collinear with the center of inversion.
4. Prove that the inverse of a harmonic range with respect to a point on its carrier line is again a harmonic range.
5. Given three noncollinear points :math:`P, A, B` and a variable point :math:`M` on line :math:`AB`, prove that circles :math:`PAM` and :math:`PBM` intersect at a constant angle.
6. The tangent :math:`LM` to a fixed circle :math:`(O)` at a variable point :math:`M` intersects a fixed line :math:`s` at :math:`L`. Prove that the orthogonal projection :math:`P` of :math:`M` onto :math:`OL` traces a circle.
7. Given a circle :math:`(O)` and two fixed points :math:`A, B`, a variable line through :math:`B` intersects :math:`(O)` in :math:`C, D`, and lines :math:`AC, AD` meet :math:`(O)` again in :math:`E, F`. Prove that the center of circle :math:`AEF` traces a straight line.
8. If the lines joining the endpoints :math:`A, B` of a diameter :math:`AB` of a circle :math:`(O)` to a given point :math:`P` intersect :math:`(O)` again in :math:`A', B'`, prove that circle :math:`PA'B'` is orthogonal to :math:`(O)`.
9. Given two circles :math:`(A)` and :math:`(B)` intersecting at :math:`E, F`, let lines :math:`MEE'` and :math:`MFF'` from any point :math:`M` on :math:`(B)` meet :math:`(A)` again in :math:`E', F'`. Prove that chord :math:`E'F'` is perpendicular to :math:`MB`.
10. Two perpendicular chords :math:`BC` and :math:`DE` of a circle intersect inside the circle at :math:`A`. Prove that the altitude from :math:`A` of triangle :math:`ABD` is the median from :math:`A` of triangle :math:`ACE`.
11. Points :math:`A', B', C'` are chosen on the altitudes :math:`AH, BH, CH` of triangle :math:`ABC` so that, in both magnitude and sign:

.. math::

   HA \cdot HA' = HB \cdot HB' = HC \cdot HC'.

Prove that :math:`H` is a tritangent center of triangle :math:`A'B'C'`.
12. A variable tangent to a fixed circle centered at :math:`A` intersects a second fixed circle centered at :math:`B` in :math:`C, D`. Prove that circle :math:`BCD` remains tangent to a fixed circle. *Hint.* Apply the inversion :math:`(B, BC^2)`.
13. An angle :math:`BAC` of fixed measure rotates about its fixed vertex :math:`A` and cuts a fixed line :math:`s` in :math:`B, C`. Prove that circle :math:`ABC` remains tangent to a fixed circle.

14. Prove that the product of the powers of a center of similitude of two circles with respect to the two circles equals the fourth power of the radius of the corresponding circle of antisimilitude.
15. If circle :math:`(B)` passes through the center :math:`A` of circle :math:`(A)`, prove that the radical axis of :math:`(A)` and :math:`(B)` is the inverse of :math:`(B)` under inversion in circle :math:`(A)`.
16. Prove that the circle of similitude and the radical axis of two circles are mutually inverse with respect to either circle of antisimilitude of the two given circles.
17. Consider two orthogonal circles and a pair of perpendicular diameters (one in each circle). Of the four lines joining the endpoints of one diameter to the endpoints of the other, prove that two pass through one intersection point of the circles and the other two pass through their second intersection point.
18. (a) Prove that the inverse of the circumcircle :math:`(O)` of triangle :math:`ABC` with respect to the incircle :math:`(I)` as circle of inversion is the nine-point circle of the intouch triangle :math:`XYZ` formed by the points of tangency of :math:`(I)` with the sides of :math:`ABC`. (b) Deduce Euler's formula :math:`d^2 = R^2 - 2Rr` by inversion. (c) State and prove by inversion the analogous results for the excircles.
19. Given four points in the plane, invert each triple of points with respect to the fourth point; prove that the four resulting inverse triangles are mutually similar.
20. Construct a circle passing through two given points and intersecting a given circle at a prescribed angle.
21. Invert the theorem that the altitudes of a triangle are concurrent. *Hint.* Take the orthocenter as the pole of inversion.

----

See :ref:`Commentary on Chapter IX: Inversion <ch09-inversion-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
