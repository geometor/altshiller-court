:layout: book
:type: section
:order: 8
:title: Section E.b — Brocard Geometry: Brocard Circle (Brocard Triangles, Steiner & Tarry Points)
:folio: 0298
:page: 279
:folios: 0298, 0299, 0300, 0301, 0302, 0303
:pages: 279–284
:excerpt: Unites O, K, Omega, Omega' on the seven-point Brocard circle  (§§ 666–683), introducing Brocard's first and second triangles and the Steiner and Tarry points .
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-e-b-brocard-geometry-b-brocard-circle:

Section E.b — Brocard Geometry: Brocard Circle (Brocard Triangles, Steiner & Tarry Points)
==========================================================================================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 666–683 (Folios 0298–0303, pp. 279–284)

.. picture:: hero.svg
   :alt: Triangle ABC with symmedians meeting at Lemoine point K, parallels through K cutting the sides in six concyclic points on the First Lemoine Circle, and Brocard circle on diameter OK
   :caption: Symmedians, Lemoine Point K = X(6), First Lemoine Six-Point Circle, and Brocard Circle

Unites :math:`O, K, \Omega, \Omega'` on the seven-point :term:`Brocard circle <brocard-circle>` (**§§ 666–683**), introducing Brocard's first and second triangles and the :term:`Steiner and Tarry points <steiner-and-tarry-points>`.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 666–675 — The Brocard Circle & Brocard Triangles**: The circle on diameter :math:`OK` passes through :math:`O, K, \Omega, \Omega'` (with :math:`O\Omega = O\Omega'`, :math:`\angle\Omega O\Omega' = 2\omega`), as well as the three vertices of Brocard's first and second triangles!
* **§§ 676–683 — Steiner Point X(99) & Tarry Point X(98)**: Parallels through :math:`A, B, C` to the sides of Brocard's first triangle concur on the circumcircle at the :person:`Steiner <steiner>` point :math:`X(99)`, diametrically opposite the :person:`Tarry <tarry>` point :math:`X(98)` where the corresponding perpendiculars concur.

Constructive & Symbolic Connections
-----------------------------------

Maps directly to Kimberling centers :math:`X(39)`, :math:`X(98)`, :math:`X(99)`, and :math:`X(182)` in ``geometor/etc``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

4. Let :math:`A', A''`; :math:`B', B''`; and :math:`C', C''` denote the points where the lines connecting the vertices of :math:`\triangle ABC` to the two Brocard points intersect the circumcircle of :math:`\triangle ABC`, and let :math:`K, K', K''` be the Lemoine points of triangles :math:`ABC, A'B'C', A''B''C''`. Prove that each of the lines :math:`KK'` and :math:`KK''` passes through a Brocard point of :math:`\triangle ABC`.

.. rubric:: b. THE BROCARD CIRCLE

**666. Definition.** The circle :math:`(OK)` drawn on the segment joining the circumcenter :math:`O` and the symmedian point :math:`K` of :math:`\triangle ABC` as diameter is called the *Brocard circle* of :math:`\triangle ABC` (Fig. 150).

The mediators of the sides :math:`BC, CA, AB` intersect the Brocard circle :math:`(OK)` a second time in the vertices :math:`A_1, B_1, C_1` of *Brocard's first triangle* :math:`A_1B_1C_1` of :math:`\triangle ABC`.

The symmedians :math:`AK, BK, CK` of :math:`\triangle ABC` intersect :math:`(OK)` a second time in the vertices :math:`A_2, B_2, C_2` of *Brocard's second triangle* :math:`A_2B_2C_2` of :math:`\triangle ABC`.

**667. Theorem.** *The two Brocard points of a triangle lie on its Brocard circle.*

Since :math:`\angle KA_1O` is a right angle (Fig. 150), :math:`KA_1` is parallel to :math:`BC`, and therefore :math:`A_1A'` equals the perpendicular distance from :math:`K` to :math:`BC`. Consequently, by § 574,

.. math::

   \text{(1)} \qquad A_1A' : BC = B_1B' : CA = C_1C' : AB.

We now prove that the point of intersection :math:`P` of :math:`AC_1` and :math:`BA_1` lies on the circle :math:`(OK)`.

From (1) it follows that the two isosceles triangles :math:`ABC_1` and :math:`BCA_1` are similar, whence

.. math::

   \angle BA_1A' = \angle AC_1C' = \angle PC_1O.

Consequently the four points :math:`A_1, C_1, O, P` are concyclic, so :math:`P` lies on the circle :math:`(OK)`. Applying the same reasoning to triangles :math:`BCA_1` and :math:`CAB_1` shows that :math:`A_1B` and :math:`B_1C` also intersect on :math:`(OK)`. Thus the three lines :math:`A_1B, B_1C, C_1A` concur at the same point :math:`P` on :math:`(OK)`. From the similarity of the three isosceles triangles :math:`A_1BC, B_1CA, C_1AB` we obtain

.. math::

   \angle PAB = \angle PBC = \angle PCA,

showing that :math:`P` coincides with the first Brocard point :math:`\Omega`.

By an analogous argument, the three lines :math:`B_1A, A_1C, C_1B` concur on :math:`(OK)` at the second Brocard point :math:`\Omega'`.

**668. Remark.** From the three similar isosceles triangles of § 667, we have

.. math::

   AC_1 : AB_1 = c : b, \qquad BA_1 : BC_1 = a : c, \qquad CA_1 : CB_1 = a : b.

**669. Theorem.** *The Brocard circle and the first Lemoine circle of a triangle are concentric.*

Indeed, both circles share as their center the midpoint of the segment connecting the circumcenter and the symmedian point of the triangle (§§ 590, 666).

**670. Theorem.** *(a) The Brocard circle of a triangle is orthogonal to all three Apollonian circles.*

*(b) The radical axis of the Brocard circle and the circumcircle is the Lemoine axis.*

*(a)* The Lemoine point :math:`K` is conjugate to the circumcenter :math:`O` with respect to each Apollonian circle of the triangle (§ 608), from which the orthogonality of :math:`(OK)` to those circles follows (§§ 387, 666).

*(b)* Both the Brocard circle :math:`(OK)` and the circumcircle :math:`(O)` are orthogonal to the Apollonian circles (§ 599), so :math:`(OK)` and :math:`(O)` determine the coaxial pencil :math:`(U)` conjugate to the coaxial pencil :math:`(W)` of Apollonian circles (§ 456). Consequently, the line of centers of :math:`(W)`—that is, the Lemoine axis (§ 600)—is the radical axis of :math:`(U)` (§ 455), proving the theorem.

**671. Theorem.** *The Brocard circle is tangent to the radical axis of the two Lemoine circles.*

The line of centers of the two Lemoine circles lies on the Brocard diameter of the triangle, and the radical axis of these two circles passes

through the symmedian point of the triangle (§ 596); hence the proposition.

**672. Theorem.** *The lines joining the vertices of a triangle to the corresponding vertices of the first Brocard triangle concur in the isotomic of the Lemoine point with respect to the triangle.*

The line :math:`A_1 O A'` (Fig. 150) passes through the pole :math:`U` of :math:`BC` with respect to the circumcircle :math:`(O)` of :math:`ABC`, and so does the symmedian :math:`AK` (§ 560). Now if :math:`K'` is the trace of :math:`AK` on :math:`BC`, the parallel :math:`KA_1` to the ray :math:`A'K'` of the harmonic pencil :math:`A'(AK'KU)` meets :math:`A'A` in the midpoint of the segment :math:`KA_1`, i.e., the lines :math:`AA_1, AK` are isotomic. Similarly for the pairs of lines :math:`BB_1` and :math:`BK`, :math:`CC_1` and :math:`CK`. Hence the proposition.

**§ 676. Problem.** *Construct a triangle* :math:`ABC` *from its first Brocard triangle* :math:`A_1 B_1 C_1` *given in position.*

- *Similarity and homothety*: :math:`\triangle ABC` is inversely similar to :math:`\triangle A_1 B_1 C_1` (§ 674), which is itself inversely similar to its own first Brocard triangle :math:`\triangle A'B'C'`. Hence :math:`\triangle ABC` and :math:`\triangle A'B'C'` are directly similar. Since the angles :math:`(B_1 C_1, B'C')` and :math:`(B_1 C_1, BC)` are equal, :math:`BC \parallel B'C'`; thus :math:`\triangle ABC` and :math:`\triangle A'B'C'` are homothetic.
- *Center and ratio*: By § 675, :math:`\triangle ABC`, :math:`\triangle A_1 B_1 C_1`, and :math:`\triangle A'B'C'` share the same centroid :math:`G`, which therefore serves as the homothetic center of :math:`ABC` and :math:`A'B'C'`. Moreover,

  .. math::

     GA' : GA_1 = GA_1 : GA.

- *Construction*: Determine the segment :math:`GA` from this proportion and locate :math:`A` along line :math:`GA'`. Construct :math:`B` and :math:`C` as the images of :math:`B'` and :math:`C'` under the homothety :math:`(G, GA : GA')`.

**§ 677. Theorem.** *Perpendiculars dropped from the midpoints of the sides of the first Brocard triangle* :math:`A_1 B_1 C_1` *to the respective sides of* :math:`\triangle ABC` *concur at the nine-point center of* :math:`\triangle ABC`.

- *Proof*: In Fig. 150, the perpendiculars from the midpoints of the sides of :math:`\triangle A_1 B_1 C_1` to the corresponding sides of :math:`\triangle ABC` are parallel to :math:`OA_1, OB_1, OC_1`.
- Consequently, these three perpendiculars intersect in the complementary point :math:`O'` of :math:`O` relative to :math:`\triangle A_1 B_1 C_1`, defined by :math:`GO' : GO = -1 : 2`, where :math:`G` is the centroid of :math:`\triangle A_1 B_1 C_1`.
- Because :math:`G` is equally the centroid of :math:`\triangle ABC` (§ 675), :math:`O'` coincides with the nine-point center of :math:`\triangle ABC`.

**§ 678. Theorem.** *Lines drawn through the vertices of* :math:`\triangle ABC` *parallel to the corresponding sides of the first Brocard triangle* :math:`A_1 B_1 C_1` *are concurrent at a point* :math:`R` *on the circumcircle* :math:`(O)` *of* :math:`\triangle ABC`.

- *Proof*: Let the parallel through :math:`B` to :math:`A_1 C_1` meet the parallel through :math:`C` to :math:`A_1 B_1` at :math:`R` (Fig. 150). Then

  .. math::

     \angle BRC = \angle B_1 A_1 C_1 = \angle BAC,

  with :math:`R` and :math:`A` lying on the same side of :math:`BC`; hence :math:`R` lies on the circumcircle :math:`(O)`.
- By the same reasoning, the parallels through :math:`C` and through :math:`A` intersect line :math:`BR` at the identical circumcircle point :math:`R` of :math:`(O)`.

**§ 679. Definition.** The concurrency point :math:`R` established in § 678 is called the *Steiner point* of :math:`\triangle ABC`.

**§ 680. Corollary.** *Perpendiculars dropped from the vertices of* :math:`\triangle ABC` *onto the corresponding sides of its first Brocard triangle* :math:`A_1 B_1 C_1` *are concurrent.*

- *Proof*: Because each perpendicular is orthogonal to the corresponding parallel through the vertex to :math:`R`, all three perpendiculars pass through :math:`N`, the point diametrically opposite the Steiner point :math:`R` on the circumcircle :math:`(O)`.

**§ 681. Definition.** The point :math:`N` (§ 680) is called the *Tarry point* of :math:`\triangle ABC`.

**§ 682. Theorem.** *The vertices of the second Brocard triangle* :math:`A_2 B_2 C_2` *bisect the chords determined by the circumcircle* :math:`(O)` *on the extended symmedians of* :math:`\triangle ABC`.

- *Proof*: In Fig. 150, :math:`\angle OA_2 K` is inscribed in the semicircle on diameter :math:`OK` of the Brocard circle :math:`(OK)`, so :math:`OA_2 \perp AK`. Hence :math:`A_2` is the midpoint of the chord of :math:`(O)` lying along the symmedian :math:`AK`, and analogously for :math:`B_2` and :math:`C_2`.

**§ 683. Theorem.** *The direct and indirect adjoint circles tangent to the two sides of a given angle of* :math:`\triangle ABC` *intersect at the corresponding vertex of the second Brocard triangle.*

- *Diagram*: **Fig. 151** shows :math:`\triangle ABC` inscribed in :math:`(O)`, the two adjoint circles :math:`(CA)` and :math:`(BA)` meeting again at :math:`U`, lines :math:`AU` and :math:`CU` meeting :math:`(O)` at :math:`D` and :math:`E`, and auxiliary chords :math:`BD, CD, ED`.
- *Proof (start)*: Denote by :math:`U` the second intersection of adjoint circles :math:`(CA)` and :math:`(BA)` (Fig. 151), and let :math:`AU, CU` meet the circumcircle :math:`(O)` again in :math:`D, E`. By tangent-chord and inscribed-angle relations:

  .. math::
     :label: 683-1

     \begin{aligned}
     \angle UAB &= \angle ACU = \angle ACE = \angle ADE, \\
     \angle UBA &= \angle CAU = \angle CAD = \angle CED.
     \end{aligned}

  *(Labeled (1) in the source.)*
- Therefore, the triangles :math:`UAB`, :math:`UAC`, and :math:`UDE` are similar. Moreover, :math:`\angle BAD = \angle BCD`, which implies

  .. math::

     \angle BCA = \angle ECD,

  *(proof continues on p. 284).*

*(Continuation of § 683 from p. 283.)*

- From :math:`\angle BCA = \angle ECD`, the chords :math:`AB` and :math:`DE` are equal; consequently :math:`\triangle UAB \cong \triangle UDE`, giving :math:`AU = UD`.
- Since :math:`\triangle UAB \sim \triangle UAC`, the distances (altitudes) from :math:`U` to :math:`AB` and :math:`AC` stand in the ratio :math:`AB : AC`, so :math:`U` lies on the symmedian from :math:`A` (§ 567). Together with :math:`AU = UD` and § 682, this establishes the theorem.

.. rubric:: EXERCISES

1. Prove that the polar of the circumcenter of a triangle with respect to its second Lemoine circle coincides with the radical axis of the second Lemoine circle and the Brocard circle.
2. Prove that the lines connecting the vertices of a triangle to the corresponding vertices of its first Brocard triangle divide the respective sides of the triangle inversely as the squares of the other two sides.
3. Prove that the Lemoine axis and the Brocard circle are mutually inverse under inversion in the circumcircle of the triangle.
4. Prove that the segments connecting the symmedian point to the vertices of the first Brocard triangle are bisected by the corresponding medians of the given triangle.
5. Prove that the line joining the symmedian point :math:`K` of a triangle to its nine-point center :math:`O'` passes through the center :math:`Z'` of the Brocard circle of the anticomplementary triangle, and satisfies :math:`KO' = O'Z'`.
6. Prove that the circumcenter :math:`O` of :math:`\triangle ABC`, the Lemoine point :math:`K_1` of the medial triangle :math:`A_1 B_1 C_1`, and the circumcenter :math:`Z'` of the anticomplementary triangle :math:`A'B'C'` are collinear with :math:`OK_1 = K_1 Z'`.
7. Prove that the symmedian point and the circumcenter of a triangle serve respectively as the Steiner point and the Tarry point of its first Brocard triangle.
8. Prove that the Simson line of either intersection of the Brocard diameter with the circumcircle is either parallel or perpendicular to the bisector of the angle formed by a side of the triangle and the corresponding side of its first Brocard triangle.

.. rubric:: F. TUCKER CIRCLES

**§ 684. Concyclic Points.** Let :math:`\triangle A'B'C'` be directly homothetic to :math:`\triangle ABC` with the Lemoine point :math:`K` as center of homothety (Fig. 152), and define the six side-intersections:

- :math:`E = B'C' \cap AC`, :math:`F' = B'C' \cap AB`;
- :math:`F = C'A' \cap BA`, :math:`D' = C'A' \cap BC`;
- :math:`D = A'B' \cap CB`, :math:`E' = A'B' \cap CA`.

*Theorem.* The six points :math:`D, E, F, D', E', F'` are concyclic.

- *Proof (start)*: In parallelogram :math:`AE'A'F`, diagonal :math:`E'F` is bisected at :math:`U` by diagonal :math:`AA'`, which lies on the symmedian :math:`AA'K` of :math:`\triangle ABC`; therefore :math:`E'F` is antiparallel to :math:`BC`. Analogously, :math:`F'D` is antiparallel to :math:`AC`, and :math:`D'E` is antiparallel to :math:`AB` *(continues on p. 285)*.

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
