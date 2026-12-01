:layout: book
:type: section
:order: 12
:title: Section G — The Orthocentric Quadrilateral
:folio: 0128
:page: 109
:folios: 0128, 0129, 0130, 0131, 0132, 0133, 0134
:pages: 109–115
:excerpt: Reveals the symmetric structure of the orthocentric quadrilateral  (or orthocentric group) {A, B, C, H} (§§ 220–239), in which each point is the orthocenter of the triangle formed by the other three.
:card_image: hero.svg
:media_style: vector

.. _ch03-properties-of-the-triangle-g-the-orthocentric-quadrilateral:

Section G — The Orthocentric Quadrilateral
==========================================

.. rubric:: Chapter III: Properties of the Triangle • Articles §§ 220–239 (Folios 0128–0134, pp. 109–115)

.. picture:: hero.svg
   :alt: Triangle ABC with altitudes AD, BE, CF meeting at orthocenter H, reflection H' on circumcircle, and Euler line OGH
   :caption: Altitudes, Orthocenter H = X(4), Circumcircle Reflection H', and Euler Line O–G–H

Reveals the symmetric structure of the :term:`orthocentric quadrilateral <orthocentric-quadrilateral>` (or *orthocentric group*) :math:`\{A, B, C, H\}` (**§§ 220–239**), in which each point is the orthocenter of the triangle formed by the other three.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 220–226 — Symmetric Four-Point Role**: The four triangles :math:`ABC, HBC, HCA, HAB` share the *same* orthic triangle :math:`\triangle DEF` and the *same* :term:`nine-point circle <nine-point-circle>`!
* **§§ 227–233 — Equal Circumradii & Circumcenter Group**: Their four circumcircles all have equal radius :math:`R`, and their four circumcenters form a second orthocentric group congruent and centrally symmetric to :math:`\{A, B, C, H\}` across :math:`N`.
* **§§ 234–239 — Centroids & Four Euler Lines**: Their four centroids also form an orthocentric quadruple homothetic to :math:`\{A, B, C, H\}`, while their four Euler lines concur at :math:`N`.

Constructive & Symbolic Connections
-----------------------------------

Provides a finite :math:`S_4` symmetry action on triangle configurations in ``geometor/model`` and connects directly to :person:`Johnson's <johnson>` three-equal-circles theorem.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

18. Prove that the tangent to the nine-point circle at the midpoint of a side of :math:`\triangle ABC` is antiparallel to that side with respect to the other two sides.

.. rubric:: G. THE ORTHOCENTRIC QUADRILATERAL

**220. Definitions.** If :math:`H` is the orthocenter of :math:`\triangle ABC` (Fig. 72), each of the four points :math:`A, B, C, H` is the orthocenter of the triangle determined by the remaining three. Four points with this property form an *orthocentric group of points*, or an *orthocentric quadrilateral*, and the four triangles formed by taking them three at a time form an *orthocentric group of triangles*.

**221. Theorem.** *All four triangles of an orthocentric group share the same orthic triangle.*

This follows immediately from Fig. 72.

**222. Corollary I.** *All four triangles of an orthocentric group have the same nine-point circle.*

Indeed, it is the circumcircle of their shared orthic triangle (§ 207).

**223. Corollary II.** *All four triangles of an orthocentric group have equal circumradii.*

Each circumradius equals the diameter of their common nine-point circle (§ 209 a).

**224. Theorem.** *The four circumcenters of an orthocentric group of triangles themselves form an orthocentric quadrilateral.*

The circumcenters :math:`O, O_a, O_b, O_c` of the four triangles :math:`ABC, BCH, CHA, HAB` (Fig. 72) are the central reflections of the corresponding orthocenters :math:`H, A, B, C` across their common nine-point center :math:`N` (§§ 222, 209 b), whence the result follows.

**225. Corollary I.** *An orthocentric group of triangles and the orthocentric group of its four circumcenters share the same nine-point circle.*

Because the orthocentric quadrilaterals :math:`HABC` and :math:`O O_a O_b O_c` are symmetric across the nine-point center :math:`N` of :math:`HABC`, the nine-point circle of :math:`O O_a O_b O_c` is the image of :math:`(N)` under central symmetry in :math:`N`, which leaves :math:`(N)` invariant.

**226. Corollary II.** *The four vertices of any orthocentric group of triangles may be regarded as the circumcenters of a second orthocentric group of triangles.*

Indeed, the two orthocentric groups :math:`HABC, O O_a O_b O_c` are symmetrical with respect to their common nine-point center :math:`N`; hence the first group may be derived from the second in precisely the same manner in which the second has been derived from the first.

.. FIG. 72 — Orthocentric group HABC in circumcircle (O) with altitudes AD, BE, CF, common nine-point circle (N) through A', B', C', D, E, F, P, Q, R, reflected orthocentric group O O_a O_b O_c of circumcenters with altitude feet D', E', F', and centroids G_a, G_b

**227. Theorem.** *The four centroids of an orthocentric group of triangles form an orthocentric group.*

The centroids :math:`G, G_a, G_b, G_c` of the four triangles :math:`ABC, BCH, CHA_c` :math:`HAB` of an orthocentric group (Fig. 72) correspond to the orthocenters :math:`H, A, B, C` of these triangles in the homothecy :math:`(N, -\tfrac{1}{3})` (§ 209); hence the proposition.

**228. Theorem.** *The nine-point circle of an orthocentric group of triangles is concentric with the nine-point circle of the orthocentric group formed by the centroids of the given group of triangles.*

Indeed, the nine-point circle :math:`(N_g)` of the orthocentric group :math:`G G_a G_b G,` (§ 227) corresponds to the nine-point circle :math:`(N)` of the group :math:`HABC` in the homothecy :math:`(N, -\tfrac{1}{3})`; hence :math:`N` is the common center of the two circles :math:`(N)` and :math:`(N_g)`.

.. rubric:: EXERCISES

1. Prove that the four Euler lines of the four triangles of an orthocentric group are concurrent.
2. Prove that the reflection of the circumcenter of :math:`\triangle ABC` across a side coincides with the central reflection of the opposite vertex across the nine-point center.
3. Prove that the four points of an orthocentric group may be regarded as the centroids of another orthocentric group sharing the same nine-point center, with that center serving as center of similitude of ratio :math:`-3`.
4. Prove that the circumcenters and the centroids of an orthocentric group of triangles form two orthocentric groups sharing the same nine-point center, which is their homothetic center of ratio :math:`3`.
5. Prove that the circumcenters of :math:`\triangle HBC, \triangle HCA, \triangle HAB` in an orthocentric group :math:`HABC` form a triangle congruent to :math:`\triangle ABC` with corresponding sides parallel, having :math:`H` as circumcenter and the circumcenter of :math:`\triangle ABC` as orthocenter.
6. Prove that the centroids of :math:`\triangle HBC, \triangle HCA, \triangle HAB` in an orthocentric group :math:`HABC` form a triangle similar to :math:`\triangle ABC` with corresponding sides parallel, whose orthocenter coincides with the centroid of :math:`\triangle ABC`.
7. Construct a triangle given the positions of the feet of its altitudes.
8. Construct :math:`\triangle ABC` given the positions of its nine-point center and the circumcenters of :math:`\triangle CAH` and :math:`\triangle ABH`, where :math:`H` denotes the orthocenter of :math:`\triangle ABC`.
9. Prove that the algebraic sum of the distances from the four points of an orthocentric group to any line passing through the nine-point center of the group equals zero.
10. Let :math:`\triangle ABC` be right-angled at :math:`A` with altitude :math:`AD`. Let the bisectors of :math:`\angle BAD, \angle CAD` meet :math:`BC` at :math:`S, S'`, and let the bisectors of :math:`\angle ABD, \angle ACD` meet :math:`AD` at :math:`T, T'`. Denote the incenters of :math:`\triangle ABC, \triangle ABD, \triangle ACD` by :math:`U, V, W`. Prove that: (a) :math:`A, U, V, W` form an orthocentric group; (b) the circumcenter of :math:`\triangle AVW` lies on :math:`AD`; (c) :math:`B, C, V, W` are concyclic; (d) :math:`S, S', T, T'` form an orthocentric group. State and prove additional properties of the figure.

**229. Theorem.** *The four tritangent centers of a triangle form an orthocentric group.*

Indeed, the triangle :math:`I_a I_b I_c` formed by the external bisectors of the given triangle :math:`ABC` has for its altitudes the internal bisectors of :math:`ABC`; hence the incenter :math:`I` of :math:`ABC` is the orthocenter of the triangle :math:`I_a I_b I_c`, which proves the proposition (§ 220).

**230. Corollary.** *A triangle* :math:`ABC` *and its circumcircle* :math:`(O)` *are, respectively, the orthic triangle and the nine-point circle of the orthocentric group formed by its four tritangent centers* :math:`I, I_a, I_b, I_c`.

**231. Remark I.** By §§ 229 and 230, every property of an orthocentric group of points applies directly to the four tritangent centers of :math:`\triangle ABC`, yielding consequences such as the following:

*(a) The circumradius of the triangle formed by any three tritangent centers of* :math:`\triangle ABC` *equals the circumdiameter* :math:`2R` *of* :math:`\triangle ABC` *(§ 223).*

*(b) The reflection of any tritangent center of* :math:`\triangle ABC` *across its circumcenter* :math:`O` *is the circumcenter of the triangle determined by the other three tritangent centers (§ 224).*

*(c) The circumcenters of the four triangles formed by the tritangent centers of* :math:`\triangle ABC` *are the tritangent centers of the triangle symmetric to* :math:`\triangle ABC` *with respect to its circumcenter* :math:`O`.

Indeed, the circumcenters of the orthocentric group :math:`I I_a I_b I_c` (§ 229) are the central reflections of these four points across their common nine-point center (§ 224), which coincides with the circumcenter :math:`O` of :math:`\triangle ABC` (§ 230).

**232. Remark II.** The results of § 231 arise by viewing :math:`\triangle ABC` as the orthic triangle of its tritangent centers, whereas in §§ 175 ff. :math:`\triangle ABC` served as the basic triangle possessing its own orthic triangle and nine-point circle. This dual role allows properties proved for the orthocenter to be translated directly into properties of the tritangent centers, and conversely, without repeating their proofs.

For example, taking :math:`\triangle ABC` as the basic triangle, the circle on diameter :math:`AH` passes through :math:`E, F` (§ 175) and has its center :math:`P` on the nine-point circle of :math:`\triangle ABC` (§ 207). Since :math:`A` and :math:`H` are tritangent centers of the orthic triangle :math:`DEF` (§§ 192, 193), regarding :math:`\triangle ABC` instead as the orthic triangle of its tritangent centers :math:`I, I_a, I_b, I_c` immediately shows that the circle on diameter :math:`I I_a` passes through the

vertices :math:`B, C` of :math:`ABC` and have its center on the circumcircle of :math:`ABC`. This proposition, however, was proved independently (§ 122).

The circle having :math:`I_b I_c` for diameter corresponds to the circle having :math:`BC` for diameter. Both these circles were considered before, independently (§§ 122, 175).

The student may find other examples of this kind.

.. enunciation::

   **233. Theorem.** *The area of the triangle formed by the excenters of a given acute-angled triangle is equal to the product of the perimeter and the circumradius of the given triangle.*

.. enunciation::

   **234. Theorem.** *For an acute-angled triangle, the sum of the distances from its vertices to the respective sides of the orthic triangle equals the circumdiameter of the given triangle plus the distance from the orthocenter to one side of the orthic triangle.*

These propositions arise as translations of results established earlier (§§ 199, 146).

.. enunciation::

   **235. Theorem.** *The line segment connecting the orthocenter of a triangle to the circumcenter of its excentral triangle is bisected by the incenter of the medial triangle.*

.. [FIG. 73 — Triangle H O_i I with midpoints O of O_i I and I' of H O_i, medians HO and I I' meeting at G]

In triangle :math:`ABC`, let :math:`O_i` (Fig. 73) denote the circumcenter of the excentral triangle :math:`I_a I_b I_c`; by § 231 b, :math:`O_i` is the reflection of the incenter :math:`I` across the circumcenter :math:`O` of :math:`ABC`. Letting :math:`H` and :math:`G` be the orthocenter and centroid of :math:`ABC`, the relation :math:`HG = 2 GO` (§ 201) implies that :math:`G` is likewise the centroid of :math:`\triangle HIO_i`. Therefore the median :math:`IG` passes through the midpoint :math:`I'` of :math:`HO_i`, with :math:`IG = 2 GI'`, meaning :math:`I'` is the image of :math:`I` under the homothecy :math:`(G, -\tfrac{1}{2})`. Thus :math:`I'` corresponds in the medial triangle :math:`A'B'C'` to the incenter :math:`I` of :math:`ABC` (§ 98), establishing the theorem.

.. enunciation::

   **236. Theorem.** *For an acute-angled triangle, the reflections of the sides of the orthic triangle across the corresponding sides of the given triangle determine a new triangle whose incenter coincides with the circumcenter of the given triangle.*

Let :math:`O_a` denote the reflection of the circumcenter :math:`O` of :math:`\triangle ABC` across side :math:`BC`. Since the segments :math:`OO_a` and :math:`AH` (Fig. 72) are equal and parallel, the segments :math:`OA` and :math:`HO_a` are likewise equal and parallel.

Because the circumradius :math:`OA = R` is perpendicular to the side :math:`d = EF` of the orthic triangle :math:`DEF` (§ 188), the segment :math:`HO_a` is also perpendicular to :math:`d`. If :math:`HO_a` meets :math:`d` at :math:`L`, then :math:`HL = m` equals the inradius of :math:`\triangle DEF` (§ 192).

Let :math:`d'` be the reflection of :math:`d` across :math:`BC`. Since :math:`O` and :math:`O_a` are symmetric with respect to :math:`BC`, the distance from :math:`O` to :math:`d'` equals the distance :math:`O_a L` from :math:`O_a` to :math:`d`. Because :math:`O_a L = R + m` is independent of the choice of side :math:`d` of :math:`\triangle DEF`, the point :math:`O` is equidistant from all three sides :math:`d', e', f'` of the triangle :math:`d'e'f'` formed by :math:`d'` and its analogues :math:`e'` and :math:`f'`.

**237. Remark I.** The proof simultaneously shows that the inradius of :math:`\triangle d'e'f'` equals :math:`R + m`, the sum of the circumradius of the original triangle and the inradius of its orthic triangle.

**238. Remark II.** Triangle :math:`ABC` is the acute-angled member of the orthocentric group :math:`ABCH` sharing the common orthic triangle :math:`DEF`. Adapting the preceding results (§§ 236, 237) to the remaining triangles of the orthocentric group is left to the reader.

**239. Remark III.** Taking :math:`\triangle DEF` as the reference triangle in §§ 236 and 237, points :math:`B` and :math:`C` become two of its excenters, and side :math:`d` is tangent to the corresponding excircles :math:`(B)` and :math:`(C)`. Consequently, the reflection :math:`d'` of :math:`d` across the line of centers :math:`BC` is likewise tangent to :math:`(B)` and :math:`(C)`—that is, :math:`d'` is the fourth common tangent (distinct from the sidelines of :math:`\triangle DEF`) of those two excircles. Moreover, :math:`O` is the circumcenter of the triangle determined by the excenters of :math:`\triangle DEF`. Applying the translation principle (§ 232) to §§ 236 and 237 gives:

*The fourth common tangents to the pairs of excircles of an acute-angled triangle enclose a second triangle whose incenter coincides with the circumcenter of the excentral triangle of the given triangle, and whose inradius equals the inradius of the given triangle increased by its circumdiameter.*

.. rubric:: EXERCISES

1. A variable triangle :math:`ABC` has a fixed circumcircle and a fixed incircle. Show that the triangle :math:`A'B'C'`, whose vertices are the intersections :math:`A', B', C'` of the external angle bisectors of :math:`ABC` with its circumcircle, has a fixed orthocenter, a fixed centroid, and a fixed nine-point circle.
2. Construct :math:`\triangle ABC` given the positions of its circumcenter :math:`O` together with the circumcenters of triangles :math:`II_bI_c` and :math:`II_cI_a`.
3. Let the incircle of :math:`\triangle ABC` touch sides :math:`BC, CA, AB` at :math:`D, E, F`, let :math:`I` be the incenter, and let :math:`L, M, N` be the orthocenters of triangles :math:`IBC, ICA, IAB`. Prove that: (a) :math:`DL, EM, FN` are equal to the exradii of :math:`\triangle ABC`; (b) lines :math:`MN, NL, LM` pass through :math:`D, E, F`, respectively; (c) triangles :math:`LMN` and :math:`ABC` are equal in area (equivalent); (d) if the excircles opposite :math:`A, B, C` touch :math:`BC, CA, AB` at :math:`D_1, E_1, F_1`, then :math:`MN, NL, LM` are perpendicular to :math:`AD_1, BE_1, CF_1`, respectively, and meet :math:`AD_1, BE_1, CF_1`, respectively, on the incircle.

.. rubric:: REVIEW EXERCISES

.. rubric:: THE CIRCUMCIRCLE

1. Construct a triangle given :math:`m_a, t_a, B - C`.
2. Construct a triangle given the traces on its circumcircle of the altitude, median, and angle bisector issued from the same vertex.
3. Construct a triangle given the difference of the base angles together with the traces on the base of the altitude, median, and angle bisector drawn from the opposite vertex.
4. Prove that the perpendicular bisector (mediator) of the angle bisector :math:`AU` of :math:`\triangle ABC`, the perpendicular to :math:`BC` at :math:`U`, and the circumdiameter of :math:`\triangle ABC` through :math:`A` are concurrent.
5. From the foot :math:`U` of the angle bisector :math:`AU` of :math:`\triangle ABC`, drop a perpendicular :math:`UQ` to the circumradius :math:`AO`, meeting side :math:`AC` at :math:`P`. Prove that :math:`AP = AB`.
6. Find a point on a given circle such that the lines joining it to two given points cut off a chord of given length on the circle.
7. Find a point on a given circle such that this point, together with the two points determined on the circle by the lines joining it to two given points, forms a triangle having a given angle. (Consider two cases: whether or not the given angle equals the angle between the two sides passing through the two given points.)
8. Inscribe in a given circle a triangle with a given vertical angle such that its base is tangent to a second given circle and one lateral side is tangent to a third given circle.
9. A segment :math:`BC` of fixed length moves with its endpoints gliding along two fixed lines :math:`AB` and :math:`AC`. Show that the circumcircle of :math:`\triangle ABC` remains tangent to a fixed circle.
10. Construct a triangle given one angle, the altitude from the vertex of that angle, and the sum of the distances from the foot of that altitude to the other two sides of the triangle.

----

See :ref:`Commentary on Chapter III: Properties of the Triangle <ch03-properties-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
