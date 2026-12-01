:layout: book
:type: section
:order: 4
:title: Section D — Ceva's Theorem (incl. Gergonne § 331, Nagel § 333, Desargues § 343)
:folio: 0177
:page: 158
:folios: 0177, 0178, 0179, 0180, 0181, 0182, 0183, 0184
:pages: 158–165
:excerpt: Presents Giovanni Ceva's  1678 concurrency theorem (§§ 326–344, Ceva 1678 ), pairing Menelaus collinearity with cevian concurrency and culminating in Desargues'  two-triangle theorem.
:card_image: hero.svg
:media_style: vector

.. _ch06-transversals-d-ceva-s-theorem:

Section D — Ceva's Theorem (incl. Gergonne § 331, Nagel § 333, Desargues § 343)
===============================================================================

.. rubric:: Chapter VI: Transversals • Articles §§ 326–344 (Folios 0177–0184, pp. 158–165)

.. picture:: hero.svg
   :alt: Triangle ABC with concurrent cevians AX, BY, CZ at Gergonne point Ge and Menelaus transversal UZY
   :caption: Ceva Concurrency at Gergonne Point X(7) and Harmonic Menelaus Transversal

Presents :person:`Giovanni Ceva's <ceva>` 1678 concurrency theorem (**§§ 326–344**, :cite:`Ceva 1678 <ceva:1678>`), pairing Menelaus collinearity with cevian concurrency and culminating in :person:`Desargues' <desargues>` two-triangle theorem.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 326–330 — Ceva's Theorem & Trigonometric Form**: Cevians :math:`AX, BY, CZ` concur if and only if :math:`\frac{BX}{XC} \cdot \frac{CY}{YA} \cdot \frac{AZ}{ZB} = +1` (and equivalent sine-ratio form), instantly proving concurrency of medians, altitudes, and angle bisectors.
* **§§ 331–336 — Gergonne Point, Nagel Point & Isotomic Conjugates**: Proves concurrency of incircle-contact cevians at the :term:`Gergonne point <gergonne-point>` :math:`Ge = X(7)` (**§ 331**, :person:`Gergonne <gergonne>`), excircle-contact cevians at the :term:`Nagel point <nagel-point>` :math:`Na = X(8)` (**§ 333**, :person:`Nagel <nagel>`), and general :term:`isotomic conjugation <isotomic-conjugates>`.
* **§§ 337–344 — Harmonic Cevian–Transversal Duality & Desargues' Theorem**: Shows that if :math:`AX, BY, CZ` concur, line :math:`YZ` meets :math:`BC` at the harmonic conjugate of :math:`X`, and proves :person:`Desargues' <desargues>` perspective-triangles theorem (**§ 343**).

Constructive & Symbolic Connections
-----------------------------------

Visualized in the ``menelaus_ceva`` hero construction showing exact concurrency at :math:`Ge = X(7)` paired with its harmonic trilinear polar transversal.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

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

.. rubric:: Fig. 91a

.. rubric:: Fig. 91b

sponding side internally, while the other two points divide their sides externally (Fig. 91 *b*).

The six segments determined on the three sidelines by :math:`L, M, N` partition into two sets, each consisting of three nonconsecutive segments (§ 309).

**326. Ceva's Theorem.** *The three lines connecting the vertices of a triangle to a given point determine six segments on the sides of the triangle such that the product of three nonconsecutive segments equals the product of the remaining three.*

Through vertices :math:`B, C` draw lines :math:`BD, CE` parallel to :math:`ASL` (Fig. 91 *a* and *b*) meeting :math:`CN, BM` at :math:`D, E`, respectively. From pairs of similar triangles we obtain:

.. math::

   \begin{aligned}
   AN : NB &= AS : BD, \\
   BL : BC &= LS : CE, \\
   BC : LC &= BD : LS, \\
   CM : MA &= CE : AS;
   \end{aligned}

multiplying these four proportions and canceling yields:

.. math::

   \text{(c)} \qquad \frac{AN}{NB} \cdot \frac{BL}{LC} \cdot \frac{CM}{MA} = 1,

establishing the theorem.

*Otherwise.* Cutting triangles :math:`ALC` and :math:`ALB` (Fig. 91) by the two transversals :math:`BSM` and :math:`CSN`, respectively, Menelaus' theorem yields, both in magnitude and in sign:

.. math::

   \begin{aligned}
   LB \cdot CM \cdot AS &= -BC \cdot MA \cdot SL, \\
   AN \cdot BC \cdot LS &= -NB \cdot CL \cdot SA.
   \end{aligned}

Multiplying these two equations and simplifying again produces formula (c).

**327. Remark.** Treating the segments in formula (c) as directed segments, by § 325 one ratio is always positive while the other two are either both positive or both negative; therefore formula (c) holds both in magnitude and in sign.

Formula (c) can be written down using the same cyclic perimeter traversal rule as formula (m) (§ 311).

**328. Converse Theorem.** *If three points selected on the sidelines of a triangle partition the sides into six directed segments whose two nonconsecutive triples have equal products both in magnitude and in sign, then the three lines connecting these points to the respective opposite vertices are concurrent.*

The proof parallels that of the converse of Menelaus' theorem (§ 313).

**329. Definitions.** When a line passes through a vertex of a triangle, the segment between that vertex and the opposite sideline is called a *cevian* (for instance, :math:`AL, BM, CN` in Fig. 91).

The triangle :math:`LMN` (Fig. 91) formed by the traces of three concurrent cevians through :math:`S` is called the *cevian triangle* of point :math:`S` with respect to triangle :math:`ABC`.

**330. Theorem.** *The cevians connecting the vertices of a triangle to the points of tangency of the opposite sides with the inscribed circle are concurrent.*

Let :math:`X, Y, Z` be the points of contact of the incircle with sides :math:`BC, CA, AB` of triangle :math:`ABC`. By § 157,

.. math::

   AZ = AY, \qquad BX = BZ, \qquad CY = CX,

whence

.. math::

   AZ \cdot BX \cdot CY = BZ \cdot CX \cdot AY,

establishing concurrency by § 328 (since all three divisions are internal).

**331. Definition.** The point of concurrence of :math:`AX, BY, CZ` (§ 330) is called the *Gergonne point* of the triangle.

**332. Theorem.** *The lines connecting the points of contact of any single excircle with the sidelines of a triangle to the respective opposite vertices are concurrent.*

**333. Theorem.** *The lines connecting the vertices of a triangle to the points of contact of the opposite sides with their respective excircles are concurrent.*

The proofs of §§ 332 and 333 follow the same method as § 330.

**334. Definition.** The point of concurrence of the three lines in § 333 is called the *Nagel point* of the triangle.

.. rubric:: EXERCISES

1. Apply Ceva's theorem to prove that in any triangle (a) the medians are concurrent; (b) the internal angle bisectors are concurrent; (c) the altitudes are concurrent. *Hint.* Use :math:`AF : AE = b : c`.
2. A line parallel to side :math:`BC` of triangle :math:`ABC` intersects sides :math:`AB, AC` at :math:`B', C'`. Prove that lines :math:`BC'` and :math:`B'C` intersect on the median drawn from vertex :math:`A`.
3. Given triangle :math:`ABC` and two points :math:`P, P'`, draw parallels through :math:`P'` to :math:`PA, PB, PC` meeting :math:`BC, CA, AB` at :math:`D', E', F'`, and parallels through :math:`P` to :math:`P'A, P'B, P'C` meeting :math:`BC, CA, AB` at :math:`D, E, F`. Prove that if :math:`AD', BE', CF'` are concurrent, then :math:`AD, BE, CF` are likewise concurrent.
4. Centered at a point :math:`M` on side :math:`BC` of triangle :math:`ABC`, two circles are drawn passing through :math:`B` and :math:`C`, respectively, intersecting :math:`AB` again at :math:`N` and :math:`AC` again at :math:`P`. Determine the position of :math:`M` for which :math:`AM, BP, CN` are concurrent. *Hint.* Examine the traces on :math:`BC` of the perpendicular bisectors (mediators) of :math:`AB` and :math:`AC`.

**335. Theorem.** *If the cevians joining three points on the sidelines of a triangle to the opposite vertices are concurrent, then the cevians joining their three isotomic points to the opposite vertices are also concurrent.*

The proof follows the exact pattern used for reciprocal transversals (§ 321).

**336. Definition.** The two points of concurrency paired in § 335 are called *isotomic conjugates* (or briefly *isotomic points*) with respect to the triangle.

**337. Theorem.** *The incenter of a triangle coincides with the Nagel point of its medial triangle.*

Let :math:`L` be the intersection of the extended inradius :math:`IX` with the cevian :math:`AX_a` (Fig. 92). From the two pairs of similar triangles :math:`IUX \sim UX_aI_a` and :math:`AIL \sim AI_aX_a`, we obtain:

.. math::

   XI : X_aI_a = IU : UI_a, \qquad IL : X_aI_a = IA : AI_a.

The right-hand ratios are equal because the pairs :math:`A, U` and :math:`I, I_a` form a harmonic range (§ 120); hence :math:`XI = IL`. Moreover, :math:`XA' = A'X_a` (§ 160), so :math:`A'I` is a midline of triangle :math:`LX X_a` and therefore :math:`A'I \parallel AX_a`.

Because :math:`A'I` and :math:`AX_a` are parallel lines passing through corresponding vertices :math:`A'` and :math:`A` of the homothetic triangles :math:`A'B'C'` (medial) and :math:`ABC` (§ 98), the line :math:`A'I` corresponds to the Nagel cevian :math:`AX_a`. The analogous correspondences for :math:`B'I` and :math:`C'I` show that :math:`A'I, B'I, C'I` concur at the Nagel point of :math:`A'B'C'`, which is therefore :math:`I`.

.. rubric:: Fig. 92

**338. Corollary I.** *The Nagel point* :math:`M` *of triangle* :math:`ABC` *and its incenter* :math:`I` *are collinear with the centroid* :math:`G` *of* :math:`ABC`, *and satisfy* :math:`2\,IG = GM`.

**339. Corollary II.** *The Nagel point of a triangle is the incenter of its anticomplementary triangle.*

**340. Theorem.** *If* :math:`LMN` *is the cevian triangle of a point* :math:`S` *with respect to triangle* :math:`ABC`, *then:*

.. math::

   \frac{SL}{AL} + \frac{SM}{BM} + \frac{SN}{CN} = 1.

Because segments :math:`SL` and :math:`AL` are proportional to the perpendicular distances from :math:`S` and :math:`A` to side :math:`BC`, we have:

.. math::

   SL : AL = \text{area } SBC : \text{area } ABC,

and similarly:

.. math::

   SM : BM = \text{area } SCA : \text{area } ABC, \qquad SN : CN = \text{area } SAB : \text{area } ABC.

Summing these three equalities and noting that

.. math::

   \text{area } SBC + SCA + SAB = \text{area } ABC

yields the identity. The relation holds both in magnitude and in sign for every position of :math:`S` relative to triangle :math:`ABC`.

**341. Corollary.** *We have:*

.. math::

   \frac{AS}{AL} + \frac{BS}{BM} + \frac{CS}{CN} = 2.

Indeed, writing

.. math::

   \frac{AS}{AL} = \frac{AL - SL}{AL} = 1 - \frac{SL}{AL},

and forming the analogous expressions for the remaining two ratios, addition yields the stated identity.

**342. Theorem.** *If* :math:`LMN` *is the cevian triangle of a point* :math:`S` *with respect to triangle* :math:`ABC`, *then:*

.. math::

   \frac{AS}{SL} = \frac{AM}{MC} + \frac{AN}{NB}.

Draw lines through :math:`C` and :math:`B` parallel to :math:`ASL` intersecting :math:`BM` and :math:`CN` at :math:`E` and :math:`D`, respectively. By similar triangles:

.. math::

   \begin{aligned}
   AS : EC &= AM : MC, \\
   AS : DB &= AN : NB, \\
   SL : EC &= BL : BC, \\
   SL : DB &= LC : BC.
   \end{aligned}

Dividing the sum of the first two equalities by the sum of the last two immediately produces the stated formula.

**343. Desargues' Theorem.** *Given two triangles* :math:`ABC` *and* :math:`A'B'C'`, *if the three lines* :math:`AA', BB', CC'` *are concurrent at a point* :math:`S`, *then the three intersections* :math:`P \equiv (BC, B'C')`, :math:`Q \equiv (CA, C'A')`, *and* :math:`R \equiv (AB, A'B')` *lie on a straight line* :math:`s`. *Conversely.*

Cutting the three triangles :math:`SBC, SCA, SAB` (Fig. 93) by the transversals :math:`PB'C', QC'A', RA'B'`, respectively, Menelaus' theorem gives, both in magnitude and in sign:

.. math::

   \frac{SB'}{B'B} \cdot \frac{BP}{PC} \cdot \frac{CC'}{C'S} = -1, \qquad
   \frac{SC'}{C'C} \cdot \frac{CQ}{QA} \cdot \frac{AA'}{A'S} = -1, \qquad
   \frac{SA'}{A'A} \cdot \frac{AR}{RB} \cdot \frac{BB'}{B'S} = -1.

Multiplying these three identities and canceling common factors yields:

.. math::

   \frac{BP}{PC} \cdot \frac{CQ}{QA} \cdot \frac{AR}{RB} = -1,

which establishes the collinearity of :math:`P, Q, R` (§ 313).

Conversely, assume that :math:`P, Q, R` are collinear. Let :math:`S` be the point of intersection of lines :math:`BB'` and :math:`CC'`; it remains to show that line :math:`AA'` also passes through :math:`S`.

.. rubric:: Fig. 93

By hypothesis, the lines :math:`QR, CB, C'B'` connecting corresponding vertices of the two triangles :math:`QCC'` and :math:`RBB'` concur (at :math:`P`); applying the direct theorem therefore shows that the three intersections :math:`S \equiv (CC', BB')`, :math:`A \equiv (QC, RB)`, and :math:`A' \equiv (C'Q, B'R)` are collinear.

**344. Definitions.** Two triangles :math:`ABC` and :math:`A'B'C'` in this relation are called *homological*, or *perspective*.

The point :math:`S` is the *center*, and the line :math:`PQR` is the *axis, of homology, or of perspectivity* of the two triangles.

.. rubric:: EXERCISES

1. Let the inscribed circle of triangle :math:`ABC` be tangent to sides :math:`BC, CA, AB` at :math:`X, Y, Z`, and let :math:`M` denote the Gergonne point of :math:`ABC`. Prove that :math:`AM : MX = a(p - a) : (p - b)(p - c)`, and deduce that :math:`(AM : MX) \cdot (BM : MY) \cdot (CM : MZ) = 4R : r`. Formulate and prove analogous relations for the excircles.
2. Prove that the sum of the reciprocals of the three cevians passing through the circumcenter of a triangle equals twice the reciprocal of the circumradius.
3. Through vertices :math:`A, B, C` of triangle :math:`ABC`, lines :math:`AP, BQ, CR` are drawn parallel respectively to segments :math:`OA', OB', OC'` joining an arbitrary point :math:`O` to three arbitrarily chosen points :math:`A', B', C'` on sidelines :math:`BC, CA, AB`, meeting those sidelines at :math:`P, Q, R`. Prove that:

   .. math::

      \frac{OA'}{AP} + \frac{OB'}{BQ} + \frac{OC'}{CR} = 1.

4. Let the altitudes :math:`AD, BE, CF` of triangle :math:`ABC` intersect the circumcircle of :math:`ABC` again at :math:`P, Q, R`. Prove that :math:`(AP : AD) + (BQ : BE) + (CR : CF) = 4`.
5. Lines through a point :math:`M` parallel to the three sides of triangle :math:`ABC` intersect the respective medians at :math:`P, Q, R`. Prove that, both in magnitude and in sign, :math:`(GP : GA) + (GQ : GB) + (GR : GC) = 0`.

6. Let the circumdiameters :math:`AP, BQ, CR` of triangle :math:`ABC` intersect sides :math:`BC, CA, AB` at :math:`K, L, M`, respectively. Prove that :math:`(KP : AK) + (LQ : AQ) + (MR : AM) = 1` *(printed text; mathematically :math:`(KP : AK) + (LQ : BL) + (MR : CM) = 1`)*.
7. Prove that the line joining the incenter of triangle :math:`ABC` to the midpoint of the segment connecting :math:`A` to the Nagel point of :math:`ABC` is bisected by the median drawn from :math:`A`.
8. Apply Desargues' theorem to prove that: (a) the sidelines of the orthic triangle intersect the corresponding sidelines of the given triangle in three collinear points; (b) the lines connecting the points of contact of the sides of a triangle with its inscribed circle intersect the corresponding sidelines of the triangle in three collinear points; (c) the lines joining the vertices of a triangle to the corresponding vertices of its tangential triangle are concurrent. Formulate and prove further analogous propositions.
9. Using Desargues' theorem, construct with straightedge (ruler) alone the line connecting a given point to the inaccessible point of intersection of two given lines.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Derive the Simson line theorem (§ 282) as a consequence of Menelaus' theorem.
2. Prove that: (a) the twelve lines drawn from the vertices of a triangle to the points of contact of the opposite sides with the tritangent circles concur by threes in eight points forming four pairs of isotomic conjugates for the triangle; (b) four of these eight points are the tritangent centers of the anticomplementary triangle of the given triangle.
3. Given two triangles symmetric to each other with respect to a point, prove that the reciprocal transversals of the sidelines of one triangle taken with respect to the other triangle are concurrent.
4. If the sides of the cevian triangle of a point with respect to a given triangle are antiparallel to the corresponding sides of the given triangle, prove that the point must be the orthocenter of the given triangle.
5. Three parallel lines are intersected by three parallel transversals in the points :math:`A, B, C`; :math:`A', B', C'`; :math:`A'', B'', C''`. Prove that the three lines :math:`B''C, C'A'', AB'` are concurrent.

6. Prove that the lines connecting the vertices of a given equilateral triangle to the reflections (images) of an arbitrary point across the respective opposite sidelines are concurrent.
7. Triangle :math:`(Q) = DEF` is inscribed in triangle :math:`(P) = ABC`, and triangle :math:`(R) = KLM` is inscribed in :math:`(Q)`. Prove that if any two of these three triangles are perspective to the third, then they are perspective to each other.
8. Concurrent cevians through a point :math:`O` from the vertices of triangle :math:`ABC` meet the opposite sidelines at :math:`D, E, F`. Prove that the lines joining :math:`A, B, C` to the midpoints of segments :math:`EF, FD, DE`, respectively, are concurrent.
9. Let :math:`(Q)` be the cevian triangle of a point :math:`M` with respect to triangle :math:`(P)`. Prove that the triangle formed by the lines through the vertices of :math:`(P)` parallel to the corresponding sides of :math:`(Q)` is perspective to :math:`(P)`.
10. Prove that the three lines joining the midpoints of three concurrent cevians of a triangle to the midpoints of the corresponding sides of the triangle are concurrent.
11. The lines through the vertices of a given triangle :math:`(Q)` parallel to the respective sides of a second given triangle :math:`(P')` form a triangle :math:`(P)`, while the lines through the vertices of :math:`(P')` parallel to the respective sides of :math:`(Q)` form a triangle :math:`(Q')`. Prove that if the triangles in one of the pairs :math:`(P), (Q)` or :math:`(P'), (Q')` are perspective, then the triangles in the other pair are likewise perspective.

----

See :ref:`Commentary on Chapter VI: Transversals <ch06-transversals-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
