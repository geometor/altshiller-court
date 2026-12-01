:layout: book
:type: section
:order: 10
:title: Section G — The Orthopole
:folio: 0306
:page: 287
:folios: 0306, 0307, 0308, 0309, 0310
:pages: 287–291
:excerpt: Culminates the entire 699-article treatise with Joseph Neuberg's  theory of the orthopole  M of a line m with respect to triangle ABC (§§ 690–699, Gallatly 1913 ).
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-g-the-orthopole:

Section G — The Orthopole
=========================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 690–699 (Folios 0306–0310, pp. 287–291)

.. picture:: hero.svg
   :alt: Triangle ABC with symmedians meeting at Lemoine point K, parallels through K cutting the sides in six concyclic points on the First Lemoine Circle, and Brocard circle on diameter OK
   :caption: Symmedians, Lemoine Point K = X(6), First Lemoine Six-Point Circle, and Brocard Circle

Culminates the entire 699-article treatise with :person:`Joseph Neuberg's <neuberg>` theory of the :term:`orthopole <orthopole>` :math:`M` of a line :math:`m` with respect to :math:`\triangle ABC` (**§§ 690–699**, :cite:`Gallatly 1913 <gy>`).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 690–694 — Existence & Concurrency**: Drop perpendiculars :math:`AA_1, BB_1, CC_1` from the vertices of :math:`\triangle ABC` onto any line :math:`m`; the perpendiculars from :math:`A_1, B_1, C_1` onto the opposite sides :math:`BC, CA, AB` concur at the :term:`orthopole <orthopole>` :math:`M` of :math:`m`!
* **§§ 695–699 — Circumdiameter, Simson & Pedal-Circle Laws**: If :math:`m` passes through the circumcenter :math:`O`, its orthopole lies on the :term:`nine-point circle <nine-point-circle>` (and equals the Simson-line intersection of the diameter endpoints!); if :math:`m` cuts :math:`(O)` in :math:`P, Q`, then :math:`M` is the intersection of the :term:`Simson lines <simson-line>` of :math:`P` and :math:`Q` (Soons, :person:`Neuberg <neuberg>`, Lemoyne)!

Constructive & Symbolic Connections
-----------------------------------

Synthesizes orthocenter, nine-point, Simson-line, and pedal-circle geometry into one unified incidence theorem verifiable in ``geometor/model``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

*(Continuation of § 689 from p. 286.)*

- :math:`FY`; consequently :math:`YZ'` is antiparallel to :math:`EF`, and because :math:`EF` is antiparallel to :math:`BC`, it follows that :math:`YZ' \parallel BC`. By symmetry, :math:`ZX' \parallel CA` and :math:`XY' \parallel AB`; hence the extensions of :math:`YZ', ZX', XY'` form a triangle :math:`A'B'C'` homothetic to :math:`\triangle ABC`.
- Line :math:`AA'` bisects :math:`Y'Z` since both are diagonals of parallelogram :math:`AZA'Y'`. From the similarity :math:`\triangle DY'Z \sim \triangle HEF`, :math:`Y'Z \parallel EF`, making :math:`Y'Z` antiparallel to :math:`BC`; therefore :math:`AA'` is a symmedian of :math:`\triangle ABC`, and similarly so are :math:`BB'` and :math:`CC'`.
- Hence the homothetic center of :math:`\triangle ABC` and :math:`\triangle A'B'C'` is the symmedian point :math:`K`, and by § 684 the six points :math:`X, X', Y, Y', Z, Z'` are concyclic.

**§ 690. Definition.** The circle of § 689 is called the *Taylor circle* of :math:`\triangle ABC`.

- The proof above shows that the Taylor circle is a member of the Tucker family of circles.

.. rubric:: G. THE ORTHOPOLE

**§ 691. Theorem.** *The perpendiculars dropped onto the sides of* :math:`\triangle ABC` *from the orthogonal projections of the opposite vertices onto a given line* :math:`m` *are concurrent.*

- *Proof*: Let :math:`A', B', C'` (Fig. 154) be the orthogonal projections of :math:`A, B, C` onto line :math:`m`, and let :math:`A'A'', B'B'', C'C''` be the perpendiculars from :math:`A', B', C'` to :math:`BC, CA, AB`, respectively.
- Let :math:`B'B''` and :math:`C'C''` meet :math:`A'A''` at :math:`M` and :math:`N`, and let :math:`AA'` intersect :math:`BC` at :math:`K`.
- Since the pairs :math:`(\triangle KAC, \triangle A'B'M)` and :math:`(\triangle KAB, \triangle A'C'N)` have mutually perpendicular sides, they are similar and satisfy

  .. math::

     A'M : A'B' = CK : AK, \qquad A'C' : A'N = AK : BK.

- Because :math:`AA' \parallel BB' \parallel CC'`,

  .. math::

     A'B' : A'C' = BK : CK.

- Multiplying these three ratios yields :math:`A'M = A'N`, so :math:`N` coincides with :math:`M`, establishing concurrency.

**§ 692. Definition.** The concurrency point :math:`M` (§ 691) is the *orthopole* of line :math:`m` with respect to (or for) :math:`\triangle ABC`.

**§ 693. Remark.** The orthopoles of two parallel lines lie on a common perpendicular to those two lines, and the distance between the two orthopoles equals the perpendicular distance between the two parallel lines.

*(Continuation of § 693 from p. 287.)*

- *Diagram*: **Fig. 154** shows :math:`\triangle ABC`, line :math:`m` with projections :math:`A', B', C'`, intersection :math:`K = AA' \cap BC`, and perpendiculars :math:`A'A'', B'B'', C'C''` meeting at orthopole :math:`M`, alongside a parallel line :math:`m'` with projections :math:`V, W` and translated perpendiculars :math:`VV', WW'` concurring at orthopole :math:`M'`.
- *Justification*: :math:`\triangle M'VW` (Fig. 154) is obtained from :math:`\triangle MB'C'` by translating :math:`B'` and :math:`C'` along direction :math:`B'V` through distance :math:`B'V = C'W`.
- *Note*: The perpendicular distance from :math:`m` to its orthopole :math:`M` equals the perpendicular distance from :math:`m'` to its orthopole :math:`M'`.

**§ 694. Theorem.** *The orthopole of any circumdiameter of* :math:`\triangle ABC` *lies on the nine-point circle of* :math:`\triangle ABC`.

- *Proof*: Let the perpendiculars :math:`AA', BB', CC'` from :math:`A, B, C` onto a circumdiameter :math:`d` meet the circumcircle :math:`(O)` again at :math:`A_1, B_1, C_1` (Fig. 155).
- The perpendiculars from :math:`A_1, B_1, C_1` to sides :math:`BC, CA, AB` respectively meet :math:`(O)` in a common point :math:`P`, the pole of the Simson line perpendicular to :math:`d` (§ 288).
- Because :math:`A'` bisects chord :math:`AA_1`, :math:`A'` is equidistant from the altitude :math:`AA_h` and the perpendicular :math:`A_1 P` to :math:`BC`. Consequently, the perpendicular :math:`p` from :math:`A'` to :math:`BC` bisects segment :math:`PH` (joining :math:`P` to orthocenter :math:`H`) at point :math:`D`.
- By the same argument, the perpendiculars :math:`q` (from :math:`B'` to :math:`CA`) and :math:`r` (from :math:`C'` to :math:`AB`) also pass through :math:`D`; therefore :math:`D = pqr` is the orthopole of :math:`d`.
- Because the midpoint :math:`D` of :math:`PH` lies on the nine-point circle of :math:`\triangle ABC` (§ 291), the proposition is proved.
- *Side consequence*: This reasoning independently establishes the existence of the orthopole of any circumdiameter :math:`d`, and thereby (via § 693) of any line in the plane.

**§ 695. Corollary.** The line :math:`s` through :math:`D` parallel to :math:`A_1 A`—equivalently, perpendicular to :math:`d` (Fig. 155)—is the Simson line of the *(continues on p. 289)*.

*(Continuation of § 695 from p. 288.)*

- point :math:`P` (§ 289). Because every line parallel to :math:`d` has its orthopole lying on :math:`s` (§ 693), we conclude: *the orthopole of any line for a given triangle lies on the Simson line perpendicular to that line.*

**§ 696. Remark.**

- *Diagram*: **Fig. 155** depicts :math:`\triangle ABC` in circumcircle :math:`(O)`, altitude :math:`AA_h` with orthocenter :math:`H`, circumdiameter :math:`d` with projections :math:`A', B', C'` and reflected circumcircle points :math:`A_1, B_1, C_1`, Simson pole :math:`P`, projection :math:`U` of :math:`A_1` onto :math:`BC`, Simson line :math:`s \parallel AA_1` through :math:`U`, perpendicular :math:`p` through :math:`A'` to :math:`BC` intersecting :math:`s` at :math:`D`, parallel secant :math:`m \parallel d` cutting :math:`(O)` at :math:`Q, Q'` and :math:`AA_1` at :math:`X`, orthopole :math:`M` on :math:`s`, perpendicular :math:`QL` from :math:`Q` to :math:`BC` cutting :math:`(O)` at :math:`K`, and point :math:`I` on the parallel :math:`IA_1` through :math:`A_1` to :math:`BC`.
- **(a) Construction of orthopole :math:`D` of a circumdiameter :math:`d`**: Drop the perpendicular from :math:`A` to :math:`d`, meeting :math:`d` at :math:`A'` and circumcircle :math:`(O)` again at :math:`A_1`. Let :math:`U` be the projection of :math:`A_1` onto :math:`BC`. Then the line :math:`s` through :math:`U` parallel to :math:`AA_1` intersects the perpendicular to :math:`BC` through :math:`A'` at the orthopole :math:`D`.
- **(b) Construction of orthopole :math:`M` of any line :math:`m \parallel d`**: Let :math:`X` be the intersection of :math:`m` with :math:`AA_1`. Then :math:`M` is the intersection on :math:`s` (§ 693) of the perpendicular to :math:`BC` drawn through :math:`X`.

**§ 697. Theorem.** *When a line* :math:`m` *cuts the circumcircle of* :math:`\triangle ABC` *in two points, the Simson lines of those two intersection points concur at the orthopole of* :math:`m` *for* :math:`\triangle ABC`.

- *Proof (start)*: Let line :math:`m` meet circumcircle :math:`(O)` at :math:`Q` and :math:`Q'` (Fig. 155). Let the perpendicular :math:`QL` from :math:`Q` to :math:`BC` meet :math:`(O)` again at :math:`K`, and meet the line :math:`IA_1` drawn through :math:`A_1` parallel to :math:`BC` at point :math:`I` *(continues on p. 290)*.

*(Continuation of § 697 from p. 289.)*

- From the cyclic quadrilaterals :math:`A_1 XQI` and :math:`AA_1 KQ`, we obtain successively:

  .. math::

     \angle IXA_1 = \angle IQA_1 = \angle KQA_1 = \angle KAA_1,

  so :math:`XI \parallel AK`.
- Because segments :math:`XM` and :math:`LI` are both equal and parallel to :math:`A_1 U`, line :math:`LM` is parallel to :math:`XI` (hence parallel to :math:`AK`). Therefore :math:`LM` is the Simson line of :math:`Q` (§ 289). By the same reasoning, the Simson line of :math:`Q'` passes through :math:`M`, proving the theorem.

**§ 698. Corollary.** *The Feuerbach points of a triangle are the orthopoles, with respect to the triangle, of the circumdiameters passing through its tritangent centers (§ 648).*

**§ 699. Theorem.** *If a line passes through the orthocenter of a triangle, the reflection of its orthopole across that line lies on the nine-point circle of the triangle.*

- *Diagram*: **Fig. 156** displays :math:`\triangle ABC`, altitudes :math:`AD, BE, CF` concurring at orthocenter :math:`H`, line :math:`m = B'HC'` through :math:`H`, projections :math:`B', C'` of :math:`B, C` onto :math:`m`, circles :math:`(Q)` and :math:`(R)` with diameters :math:`BH` and :math:`CH` (centers :math:`Q, R`, intersecting at :math:`H` and :math:`D`), antipodes :math:`B'', C''` of :math:`B', C'` on :math:`(Q), (R)` along the perpendicular to :math:`m` at :math:`H`, and point :math:`U = B'Q \cap C'R`.
- *Proof (start)*: The projections :math:`B', C'` of vertices :math:`B, C` onto line :math:`m = B'HC'` through :math:`H` (Fig. 156) lie respectively on circles :math:`(Q)` and :math:`(R)` drawn on diameters :math:`BH` and :math:`CH`.
- If :math:`M` is the orthopole of :math:`m`, then :math:`B'M \perp AC` and :math:`C'M \perp AB` (cited as § 689 in the source), so :math:`B'M \parallel BH` and :math:`C'M \parallel CH`. Consequently, :math:`B'M` and :math:`C'M` are the reflections across :math:`m` of lines :math:`B'Q` and :math:`C'R`, which join :math:`B', C'` to the centers :math:`Q, R` of :math:`(Q), (R)`.
- Hence the reflection of :math:`M` across :math:`m` is :math:`U = B'Q \cap C'R`. To prove that :math:`U` lies on the nine-point circle :math:`(N)` of :math:`\triangle ABC`, observe that the diametrical opposites :math:`B'', C''` of :math:`B', C'` on :math:`(Q), (R)` lie on the perpendicular to :math:`m` through :math:`H`, giving *(continues on p. 291)*.

*(Continuation of § 699 from p. 290.)*

.. math::

   \begin{aligned}
   \angle QUR &= \angle B''UR = \angle UC''B'' + \angle UB''C'' = \angle UC''B'' + \angle QB''H \\
   &= \angle RC''H + \angle QB''H = \angle RHC'' + \angle QHB'' = \angle QHR = \angle QDR.
   \end{aligned}

- Therefore :math:`U, D, Q, R` are concyclic. Since the altitude foot :math:`D` (of :math:`AD`) and the Euler points :math:`Q, R` lie on the nine-point circle :math:`(N)` of :math:`\triangle ABC`, point :math:`U` lies on :math:`(N)`, proving the theorem.

.. rubric:: EXERCISES

1. Prove that the orthocenter of a triangle is the orthopole of each of its sides with respect to the triangle.
2. Through the orthogonal projections of the vertices of :math:`\triangle ABC` onto a given line :math:`m`, draw lines parallel to the respective sides of :math:`\triangle ABC` to form :math:`\triangle A'B'C'`. Prove that the orthopole of :math:`m` for :math:`\triangle ABC` lies on the circumcircle of :math:`\triangle A'B'C'`.
3. Let :math:`M` and :math:`M_1` be the orthopoles of line :math:`m` with respect to :math:`\triangle ABC` and its medial triangle :math:`A_1 B_1 C_1`. Line :math:`MM_1` cuts :math:`m` at :math:`G'` with :math:`MG' = 2 G'M_1`. Prove that :math:`G'` is the projection onto :math:`m` of the centroid :math:`G` of :math:`\triangle ABC`.
4. Let :math:`A', B', C'` be the projections of the vertices of :math:`\triangle ABC` onto a line :math:`m`. Prove that the perpendiculars dropped from the midpoints of segments :math:`B'C', C'A', A'B'` onto the corresponding sides of :math:`\triangle ABC` are concurrent.
5. Prove that:
   (a) the distance between the orthopoles of the two angle bisectors at the same vertex of a triangle equals the circumdiameter;
   (b) if a chord :math:`PQ` of circumcircle :math:`(O)` of :math:`\triangle ABC` is perpendicular to :math:`BC`, the distance between the orthopoles of lines :math:`AP` and :math:`AQ` equals :math:`PQ`.
6. Prove that the orthopole of a line for a triangle is the radical center of the three circles tangent to that line whose centers are the vertices of the anticomplementary triangle.

.. rubric:: SUPPLEMENTARY EXERCISES

1. Let :math:`P` and :math:`Q` be isogonal conjugates with respect to :math:`\triangle ABC`. If :math:`AQ` meets the circumcircle at :math:`O` and :math:`OP` meets :math:`BC` at :math:`R`, prove that :math:`QR \parallel AP`.
2. Let :math:`O` and :math:`G` be the circumcenter and centroid of :math:`\triangle ABC`, and let :math:`O_a, O_b, O_c` be the circumcenters of :math:`\triangle GBC, \triangle GCA, \triangle GAB`. Prove that :math:`O` and :math:`G` are respectively the centroid and the Lemoine point of :math:`\triangle O_a O_b O_c`.
3. Let :math:`B'C'` be the antiparallel to :math:`BC` in :math:`\triangle ABC` through the foot of the symmedian from :math:`A`. Prove that the polar of :math:`A` with respect to the circle on diameter :math:`BC` passes through the orthocenters of :math:`\triangle ABC` and :math:`\triangle AB'C'`.
4. Let :math:`DEF` be the orthic triangle of :math:`\triangle ABC`, let :math:`X, Y, Z` be the projections of the symmedian point :math:`K` onto :math:`BC, CA, AB`, and let :math:`X', Y', Z'` be their reflections through :math:`K`. Prove that :math:`X', Y', Z'` are the Lemoine points of :math:`\triangle AEF, \triangle BFD, \triangle CDE`.

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
