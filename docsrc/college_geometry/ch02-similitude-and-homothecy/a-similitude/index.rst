:layout: book
:type: section
:order: 1
:title: Section A — Similitude
:folio: 0053
:page: 34
:folios: 0053, 0054, 0055, 0056, 0057
:pages: 34–38
:excerpt: Introduces the constructive method of similitude  (§§ 23–30): when all conditions save one linear dimension determine the shape (species) of a figure, a convenient similar prototype is constructed first and then scaled to satisfy the remaining boundary or metric condition (Euclid, Book VI ).
:card_image: hero.svg
:media_style: vector

.. _ch02-similitude-and-homothecy-a-similitude:

Section A — Similitude
======================

.. rubric:: Chapter II: Similitude and Homothecy • Articles §§ 23–30 (Folios 0053–0057, pp. 34–38)

.. picture:: hero.svg
   :alt: Triangle ABC with prototype dashed square P0 Q0 R0 S0 scaled by ray BQ0 into inscribed square PQRS
   :caption: Method of Similitude: Prototype Square Scaled from Homothetic Center B into △ABC

Introduces the constructive :term:`method of similitude <similitude>` (**§§ 23–30**): when all conditions save one linear dimension determine the shape (*species*) of a figure, a convenient similar prototype is constructed first and then scaled to satisfy the remaining boundary or metric condition (:ref:`Euclid, Book VI <euclid:book-vi>`).

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 23–25 — Principle of Auxiliary Similar Prototypes**: Suppressing one linear datum converts a rigid placement problem into a one-parameter family of similar figures sharing fixed angular and ratio invariants.
* **§§ 26–28 — Inscribed Squares & Given-Shape Triangles**: Classic constructions inscribing a square in a given triangle :math:`ABC` and inscribing a triangle of given angles or side ratios inside another triangle or circle.
* **§§ 29–30 — Ratio-of-Distances Loci & Exercises**: Reduces linear combinations of distances from two intersecting lines to straight-line loci passing through their vertex.

Constructive & Symbolic Connections
-----------------------------------

Models scaling transformations in ``geometor/fundamentals`` and ``geometor/elements`` :ref:`Book VI <euclid:book-vi>`, where rational scale factors preserve exact algebraic field membership.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: Chapter II: Similitude and Homothecy

.. rubric:: A. Similitude

**§ 23. Method of Similitude.** By omitting one condition of a problem, one can sometimes construct a figure similar to the required figure. From that auxiliary similar figure together with the omitted condition, an element is derived that solves the proposed problem. The following examples illustrate this method.

**§ 24. Problem.** *Construct a square given the sum of its side and its diagonal.*

Since all squares are similar, construct an arbitrary auxiliary square with side :math:`a'` and diagonal :math:`d'`, and let :math:`a, d` denote the corresponding elements of the required square. By similitude:

.. math::

   a : a' = d : d', \qquad \text{or} \qquad (a + d) : (a' + d') = a : a'.

Because :math:`a + d` is given, three terms of the final proportion are known; hence :math:`a` is constructed as a fourth proportional, reducing the problem to constructing a square from its side.

**§ 25. Problem.** *Construct a triangle similar to a given triangle and equivalent to a given square.*

Disregarding the area condition, draw a triangle :math:`A'B'C'` similar to the required triangle :math:`ABC`. Letting :math:`a' = B'C'`, :math:`h'` be the altitude to :math:`B'C'`, and :math:`m'` be the side of a square equivalent in area to :math:`\triangle A'B'C'`, we have :math:`m'^2 = a' \cdot \tfrac{1}{2} h'`, so :math:`m'` can be constructed as a third proportional.

The side :math:`a = BC` is then found from the proportion

.. math::

   a : a' = m : m',

where :math:`m` denotes the side of the given square, allowing the required triangle to be constructed directly.

Along :math:`B'C'` lay off :math:`B'C = a`. The line through :math:`C` parallel to :math:`A'C'` intersects :math:`A'B'` at the third vertex of the required triangle :math:`AB'C`.

The problem admits a unique solution.

**§ 26. Problem.** *Construct a triangle given its two lateral sides and the ratio of its base to the corresponding altitude* (:math:`b, c, a : h_a = p : q`).

*(Fig. 23)*

Let :math:`\triangle ABC` be the required triangle (Fig. 23). On the altitude :math:`AD`, mark :math:`AE = q`, and draw :math:`FEG \parallel BC` through :math:`E` (with :math:`F` on :math:`AB` and :math:`G` on :math:`AC`). From the similarity :math:`\triangle AFG \sim \triangle ABC`:

.. math::

   AF : AG = AB : AC = c : b, \qquad FG : AE = BC : AD = p : q;

consequently :math:`FG = p`.

Hence in :math:`\triangle AFG` (similar to the required triangle), the base :math:`FG = p`, the altitude :math:`AE = q`, and the side ratio :math:`AF : AG = c : b` are all known, so :math:`\triangle AFG` can be constructed. Once :math:`\triangle AFG` is drawn, lay off :math:`AB = c` on :math:`AF`; the line through :math:`B` parallel to :math:`FG` meets :math:`AG` produced at the third vertex :math:`C` of the required :math:`\triangle ABC`.

There may be two, one, or no solutions.

**§ 27. Problem.** *Construct a trapezoid given its nonparallel sides, the angle between them, and the ratio of its two parallel sides.*

Let :math:`ABCD` (Fig. 24) be the required trapezoid, and let :math:`E` be the intersection of the nonparallel sides :math:`AD` and :math:`BC`. Since :math:`\triangle ABE \sim \triangle DCE`:

.. math::

   EC : EB = ED : EA = CD : BA = p : q \quad \text{(the given ratio)},

or:

.. math::

   EC : (EB - EC) = ED : (EA - ED) = p : (q - p),

or:

.. math::

   EC : CB = ED : DA = p : (q - p).

Thus the segments :math:`EC` and :math:`ED` can be constructed, and therefore :math:`\triangle DCE` as well, since two sides and the included angle are known.

*(Fig. 24)*

With :math:`\triangle DCE` constructed, extend :math:`ED` and lay off the given length :math:`DA`. The line through :math:`A` parallel to :math:`CD` intersects :math:`EC` produced at the fourth vertex :math:`B` of the required trapezoid :math:`ABCD`.

**§ 28. Problem.** *Circumscribe about a given circle an isosceles triangle in which the ratio of the lateral side to the base has a given value.*

Any two isosceles triangles sharing the same ratio of lateral side to base are similar, because the altitude to the base splits each into similar right triangles.

On an arbitrary base :math:`B'C'`, construct an isosceles triangle :math:`A'B'C'` satisfying

.. math::

   A'B' : B'C' = p : q \quad \text{(the given ratio)}.

Let :math:`r'` and :math:`h'` be the inradius and the altitude to the base of :math:`\triangle A'B'C'`, and let :math:`r, h` denote the corresponding elements of the required :math:`\triangle ABC`. By similitude:

.. math::

   h : h' = r : r',

in which the last three terms are known, so :math:`h` can be constructed.

At any point :math:`D` of the given circle draw the tangent :math:`t`, and along the line joining :math:`D` to the center lay off :math:`DA = h`. The two tangents from :math:`A` to the circle together with :math:`t` form the required triangle :math:`ABC`.

**§ 29. Problem.** *Divide a given segment :math:`m` into three parts :math:`a, b, c` such that :math:`a : b = p : q` and :math:`b : c = r : s`, where :math:`p, q, r, s` are given segments.*

Determining :math:`t` from the proportion

.. math::

   q : t = r : s,

we obtain:

.. math::

   a : b : c = p : q : t.

Along one ray of an arbitrary angle :math:`A`, mark :math:`AM = m`, and along the other ray lay off :math:`AP = p`, :math:`PQ = q`, and :math:`QT = t`. Parallels drawn through :math:`P` and :math:`Q` to :math:`MT` intersect :math:`AM` at points :math:`X, Y` giving :math:`AX = a`, :math:`XY = b`, and :math:`YM = c`.

**§ 30. Definition.** Given two triangles :math:`\triangle ABC` and :math:`\triangle A'B'C'` with :math:`\angle A = \angle A'`, :math:`\angle B = \angle B'`, :math:`\angle C = \angle C'`, if the cyclic orientation of :math:`A, B, C` is counterclockwise while that of :math:`A', B', C'` is clockwise (or vice versa), the triangles are called *inversely similar*.

If :math:`A, B, C` and :math:`A', B', C'` share the same sense of rotation, the triangles are *directly similar*.

**Exercises**

1. If two triangles have two pairs of sides proportional, and the angle opposite the longer of the two considered sides in one triangle equals the corresponding angle in the other, prove that the triangles are similar. Analyze the case in which the equal angle is opposite the shorter side.
2. Prove that two triangles whose corresponding sides are mutually perpendicular are similar.

Construct a triangle, given:

3. :math:`A, B, 2p`.
4. :math:`A, B, b + c`.
5. :math:`A, B, h_a - h_b`.
6. :math:`a : b : c, R`.
7. :math:`A, a : c, h_c`.
8. :math:`A, a : b, 2p`.
9. :math:`B - C, a : (b + c), m_a + m_b`.
10. :math:`a : b, b : c, t_a + t_b - t_c`.

11. Construct a triangle given an angle, its bisector, and the ratio of the segments into which that bisector divides the opposite side.
12. Construct a right triangle given its perimeter and the ratio of the squares of its two legs.
13. Construct a triangle given its area and the angles formed by a median with the two adjacent sides.
14. Construct a parallelogram given its area and the ratios of one side to each of the two diagonals.
15. Given a circle and two extended radii, draw a tangent segment between the two lines that is divided by its point of tangency in a given ratio.
16. Inscribe an isosceles triangle in a given circle given the sum of its base and altitude.
17. Construct a triangle given :math:`a`, :math:`A`, and :math:`mb + nc = s`, where :math:`m` and :math:`n` are given constants.
18. If an angle of one triangle equals an angle of a second triangle while a second angle of the first is supplementary to a second angle of the other, prove that the sides opposite the equal angles are proportional to the sides opposite the supplementary angles.

.. rubric:: B. Homothecy

**§ 31. Definition.** Two similar polygons whose corresponding sides are parallel are said to be *similarly placed*, or *homothetic*.

**§ 32. Theorem.** *The lines joining corresponding vertices of two homothetic polygons are concurrent (that is, they meet at a single point).*

*(Fig. 25)*

Let :math:`ABCD\ldots` and :math:`A'B'C'D'\ldots` be two homothetic polygons, and put :math:`S \equiv (AA', BB')` (Fig. 25). To establish the theorem we must show that the line :math:`CC'` joining the next pair of corresponding vertices also passes through :math:`S`. Suppose instead that :math:`CC'` meets :math:`BB'` at a point :math:`S'`. From the two pairs of similar triangles :math:`\triangle SAB \sim \triangle SA'B'` and :math:`\triangle S'BC \sim \triangle S'B'C'` it follows that:

.. math::

   SB' : SB = A'B' : AB, \qquad S'B' : S'B = B'C' : BC.

By hypothesis, however,

.. math::

   B'C' : BC = A'B' : AB;

consequently:

.. math::

   SB' : SB = S'B' : S'B, \qquad \text{or} \qquad SB' : (SB - SB') = S'B' : (S'B - S'B'),

or:

.. math::

   SB' : BB' = S'B' : BB';

hence :math:`S'` coincides with :math:`S`.

----

See :ref:`Commentary on Chapter II: Similitude and Homothecy <ch02-similitude-and-homothecy-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
