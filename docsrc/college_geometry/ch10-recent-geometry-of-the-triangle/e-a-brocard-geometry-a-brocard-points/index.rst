:layout: book
:type: section
:order: 7
:title: Section E.a — Brocard Geometry: Brocard Points
:folio: 0293
:page: 274
:folios: 0293, 0294, 0295, 0296, 0297, 0298
:pages: 274–279
:excerpt: Introduces the asymmetric rotational jewel of triangle geometry (§§ 649–665): the direct and retrograde Brocard points  Omega, Omega' and the Brocard angle omega (Crelle  1816, Jacobi  1828, Brocard 1881 ).
:card_image: hero.svg
:media_style: vector

.. _ch10-recent-geometry-of-the-triangle-e-a-brocard-geometry-a-brocard-points:

Section E.a — Brocard Geometry: Brocard Points
==============================================

.. rubric:: Chapter X: Recent Geometry of the Triangle • Articles §§ 649–665 (Folios 0293–0298, pp. 274–279)

.. picture:: hero.svg
   :alt: Triangle ABC with symmedians meeting at Lemoine point K, parallels through K cutting the sides in six concyclic points on the First Lemoine Circle, and Brocard circle on diameter OK
   :caption: Symmedians, Lemoine Point K = X(6), First Lemoine Six-Point Circle, and Brocard Circle

Introduces the asymmetric rotational jewel of triangle geometry (**§§ 649–665**): the direct and retrograde :term:`Brocard points <brocard-points>` :math:`\Omega, \Omega'` and the Brocard angle :math:`\omega` (:person:`Crelle <crelle>` 1816, :person:`Jacobi <jacobi>` 1828, :cite:`Brocard 1881 <brocard:1881>`).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 649–655 — Construction via Tangent Adjunct Circles**: Three circles tangent to :math:`BC, CA, AB` at :math:`B, C, A` and passing through :math:`C, A, B` concur at the first Brocard point :math:`\Omega` where :math:`\angle\Omega BC = \angle\Omega CA = \angle\Omega AB = \omega`; cyclic reversal yields :math:`\Omega'`, the :term:`isogonal conjugate <isogonal-conjugates>` of :math:`\Omega`!
* **§§ 656–665 — Brocard Angle Formula & Inequality**: Proves :math:`\cot\omega = \cot A + \cot B + \cot C = (a^2 + b^2 + c^2) / 4S`, :math:`\csc^2\omega = \csc^2 A + \csc^2 B + \csc^2 C`, and :math:`\omega \le 30^\circ` (equality iff :math:`\triangle ABC` is equilateral).

Constructive & Symbolic Connections
-----------------------------------

Notice :math:`\cot\omega = (Q_a + Q_b + Q_c) / 4S` is rational in the side quadrances and area, connecting Brocard geometry to ``geometor/etc`` (:math:`X(39)` Brocard midpoint) and ``geometor/wildberger``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

3. Prove that the vertices of the tangential triangle of :math:`\triangle ABC` are the isogonal conjugates of the vertices of the anticomplementary triangle of :math:`\triangle ABC`.

4. Prove that the lines connecting the vertices of a triangle to the orthogonal projections of its incenter onto the mediators of the respective opposite sides concur in a point, namely the isotomic conjugate of the Gergonne point of the triangle.

5. Prove that the radical center of the three reflections of a given circle across the sides of a triangle is the isogonal conjugate of the center of that circle with respect to the triangle.

.. rubric:: E. BROCARD GEOMETRY

.. rubric:: a. THE BROCARD POINTS

**649. Definition.** Consider the circle :math:`(AB)` passing through vertices :math:`A` and :math:`B` of :math:`\triangle ABC` (Fig. 147) and tangent at :math:`B` to side :math:`BC`. In the same way, construct the circle :math:`(BC)` on chord :math:`BC` tangent at :math:`C` to :math:`CA`, and the circle :math:`(CA)` on chord :math:`CA` tangent at :math:`A` to :math:`AB`. These three circles are referred to as the *direct group of adjoint circles*.

Taking the vertices :math:`A, B, C` in pairs in the cyclic order :math:`BAC` yields the *indirect group of adjoint circles* :math:`(BA), (AC), (CB)`, where :math:`(BA)` passes through :math:`B` and :math:`A` and is tangent at :math:`A` to :math:`AC`, and similarly for the other two circles.

**650. Theorem.** *The three adjoint circles of the direct group concur in a single point.*

The two circles :math:`(AB)` and :math:`(BC)` share vertex :math:`B` (Fig. 147) and therefore intersect at a second point :math:`M` inside :math:`\triangle ABC`. Since :math:`(AB)` is tangent to :math:`BC` at :math:`B`, we have :math:`\angle AMB = 180^\circ - B`, and analogously :math:`\angle BMC = 180^\circ - C`. Hence

.. math::

   \angle AMC = 360^\circ - (180^\circ - B) - (180^\circ - C) = B + C = 180^\circ - A.

Thus :math:`M` lies on the interior arc of the circle :math:`(CA)` as well, proving the theorem.

**651. Theorem.** *The three adjoint circles of the indirect group concur in a single point :math:`N`.*

The proof is identical in form to that of § 650.

**652. Definition.** The two points :math:`M, N` (§§ 650, 651) are called the *Brocard points* of the triangle, and are frequently denoted by :math:`\Omega, \Omega'`.

**653. Theorem.** *(a) :math:`\angle MAB = \angle MBC = \angle MCA`, and :math:`M` is the unique point having this property.*

*(b) :math:`\angle NAC = \angle NCB = \angle NBA`, and :math:`N` is the unique point having this property (Fig. 147).*

In the circle :math:`(AB)`, both the inscribed angle :math:`\angle MAB` and the angle :math:`\angle MBC` formed by chord :math:`BM` with tangent :math:`BC` are measured by half of arc :math:`BM`; hence :math:`\angle MAB = \angle MBC`, and similarly :math:`\angle MBC = \angle MCA`.

Conversely, if any point :math:`M'` satisfies :math:`\angle M'AB = \angle M'BC`, the circle through :math:`M', A, B` must be tangent to :math:`BC` at :math:`B`, so :math:`M'` lies on :math:`(AB)`. Similarly, :math:`\angle M'BC = \angle M'CA` forces :math:`M'` to lie on :math:`(BC)`, whence :math:`M'` coincides with :math:`M`. Part *(b)* follows by the same argument.

**654. Theorem.** *The two Brocard points of a triangle are isogonal conjugate points.*

Let :math:`N'` be the isogonal conjugate of the Brocard point :math:`M` (Fig. 147). Then

.. math::

   \angle MAB = \angle N'AC, \qquad \angle MBC = \angle N'BA, \qquad \angle MCA = \angle N'CB,

while

.. math::

   \angle MAB = \angle MBC = \angle MCA;

consequently

.. math::

   \angle N'AC = \angle N'BA = \angle N'CB,

showing that :math:`N'` coincides with :math:`N` (§ 653).

**655. Definition.** The equal angle :math:`\angle MAB = \angle NAC` (§ 654) is called the *Brocard angle* of the triangle and is commonly denoted by :math:`\omega`.

**656. Construction.** Given :math:`\triangle ABC` (Fig. 148) together with one circle of the direct group of adjoint circles, say :math:`(CA)`, the Brocard point :math:`M` and Brocard angle :math:`\omega` can be constructed as follows.

Through the tangency point :math:`A` of :math:`(CA)`, draw a line parallel to the opposite side :math:`BC` meeting :math:`(CA)` a second time at :math:`I`. The line :math:`BI` joining :math:`I` to the third vertex :math:`B` cuts :math:`(CA)` again at the desired Brocard point :math:`M`, and :math:`\angle IBC` equals the Brocard angle of :math:`\triangle ABC`.

Indeed,

.. math::

   \angle MAB = \angle MCA = \angle MIA = \angle MBC.

The second Brocard point is constructed in the same manner.

**657. Remark I.** In triangles :math:`ACI` and :math:`ACB` (Fig. 148), we have :math:`\angle AIC = \angle BAC` and :math:`\angle IAC = \angle ACB`, so :math:`\angle ACI = \angle ABC`. Hence :math:`CI` is tangent at :math:`C` to the circumcircle :math:`(O)` of :math:`\triangle ABC`. Point :math:`I` can therefore be constructed as the intersection of the parallel :math:`AI` to :math:`BC` with the tangent :math:`CI` to :math:`(O)` at :math:`C`. Thus the Brocard angle can be constructed without drawing an adjoint circle, and repeating this construction twice determines the Brocard point.

**658. Remark II.** Let :math:`D` and :math:`J` be the feet of the perpendiculars from :math:`A` and :math:`I` onto :math:`BC` (Fig. 148). Since :math:`IJ = AD`, we obtain

.. math::

   \frac{BJ}{IJ} = \frac{BD}{IJ} + \frac{DC}{IJ} + \frac{CJ}{IJ} = \frac{CJ}{IJ} + \frac{BD}{AD} + \frac{DC}{AD},

or equivalently,

.. math::

   \cot \omega = \cot A + \cot B + \cot C.

**659. Theorem.** *One angle of a triangle together with its Brocard angle determines the triangle up to similarity.*

Through the vertex :math:`A` of the given angle :math:`\angle BAC` (Fig. 148) and through an arbitrary point :math:`C` on side :math:`AC`, draw two lines :math:`AM` and :math:`CM` inside :math:`\angle A` making angles equal to the given Brocard angle :math:`\omega` with sides :math:`AB` and :math:`AC`, respectively, and intersecting at :math:`M`. If :math:`B` is a point on side :math:`AB` at which segment :math:`CM` subtends angle :math:`\omega`, then :math:`\triangle ABC` has the given angle :math:`A` and the given Brocard angle :math:`\omega`.

In general, there exist two points :math:`B` and :math:`B'` on side :math:`AB` at which :math:`CM` subtends angle :math:`\omega`; the two resulting triangles :math:`ABC` and :math:`AB'C` are inversely similar.

**660. Problem.** *Construct a triangle given one side, one angle, and the Brocard angle.*

The two given angles determine a triangle similar to the required triangle (§ 659), from which the desired triangle is readily constructed.

**661. Theorem.** *The traces on the circumcircle of a triangle of the lines connecting the vertices to a Brocard point form a triangle congruent to the given triangle.*

Let the lines :math:`A\Omega, B\Omega, C\Omega` intersect the circumcircle :math:`(O)` of :math:`\triangle ABC` at :math:`B', C', A'`, respectively. In :math:`\triangle A'B'C'` (Fig. 149),

.. math::

   \angle A' = \angle B'A'C + \angle C'A'C = \angle B'AC + \angle C'BC = \angle B'AC + \angle BAB' = A.

The same holds for :math:`\angle B'` and :math:`\angle C'`. Since :math:`\triangle ABC` and :math:`\triangle A'B'C'` are similar and inscribed in the same circle, they are congruent.

The same result holds for the second Brocard point.

Observe that :math:`\triangle A'B'C'` is obtained from :math:`\triangle ABC` by a counterclockwise rotation through angle :math:`2\omega` about the circumcenter :math:`O` of :math:`\triangle ABC`, since

.. math::

   \angle AOA' = 2\,\angle ACA' = 2\omega.

**662. Remark.** Point :math:`\Omega` is the second Brocard point of :math:`\triangle A'B'C'`, because

.. math::

   \angle \Omega A'C' = \angle CA'C' = \angle CBC' = \omega,

and similarly

.. math::

   \angle \Omega C'B' = \angle BC'B' = \angle BAB' = \omega.

**663. Corollary.** *The two Brocard points of a triangle lie at equal distances from its circumcenter.*

Between the two congruent triangles :math:`ABC` and :math:`A'B'C'`, point :math:`\Omega'` of :math:`\triangle ABC` corresponds to point :math:`\Omega` of :math:`\triangle A'B'C'`; therefore :math:`\Omega` and :math:`\Omega'` are equidistant from their common circumcenter.

**664. Theorem.** *The pedal triangle of either Brocard point is similar to the given triangle.*

Let :math:`L, M, N` be the orthogonal projections of the Brocard point :math:`\Omega` onto sides :math:`BC, CA, AB` of :math:`\triangle ABC` (Fig. 149). Using the definition of the Brocard point together with the two cyclic quadrilaterals :math:`\Omega MAN` and :math:`\Omega NBL`, we obtain successively

.. math::

   \begin{aligned}
   \angle A &= \angle \Omega AN + \angle \Omega AM = \angle \Omega BL + \angle \Omega AM = \angle \Omega NL + \angle \Omega AM \\
            &= \angle \Omega NL + \angle \Omega NM = \angle MNL.
   \end{aligned}

The same holds for the remaining pairs of angles of :math:`\triangle ABC` and :math:`\triangle MNL`, and analogously for :math:`\Omega'`.

**665. Corollary.** *The pedal triangles of the two Brocard points are congruent.*

Indeed, they are similar (§ 664) and share the same circumcircle (§ 654).

.. rubric:: EXERCISES

1. Prove that the antipedal triangles of the Brocard points are similar to the given triangle.

2. Construct a triangle given, in position, two extended side lines and one Brocard point.

3. Prove that: (a) :math:`\triangle \Omega CA` and :math:`\triangle \Omega' BA` are similar (and identify further pairs of similar triangles); (b) :math:`A\Omega : A\Omega' = b : c` (and state two analogous relations); (c) :math:`B\Omega \cdot C\Omega' = C\Omega \cdot A\Omega' = A\Omega \cdot B\Omega'`; (d) :math:`c \cdot C\Omega = b \cdot B\Omega'` (and state two analogous relations); (e) :math:`A\Omega : B\Omega : C\Omega = (b : a) : (c : b) : (a : c)`, and analogously for :math:`\Omega'`.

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

----

See :ref:`Commentary on Chapter X: Recent Geometry of the Triangle <ch10-recent-geometry-of-the-triangle-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
