:layout: book
:type: section
:order: 2
:title: Section B — Homothecy
:folio: 0057
:page: 38
:folios: 0057, 0058, 0059, 0060, 0061, 0062, 0063, 0064, 0065, 0066, 0067, 0068, 0069, 0070, 0071
:pages: 38–52
:excerpt: Develops central dilation or homothecy  mathcal{H}(S, k) (§§ 31–53) as a point-to-point geometric transformation preserving parallelism, angles, and ratio of lengths, culminating in the centers of similitude  and circle of similitude of two circles.
:card_image: hero.svg
:media_style: vector

.. _ch02-similitude-and-homothecy-b-homothecy:

Section B — Homothecy
=====================

.. rubric:: Chapter II: Similitude and Homothecy • Articles §§ 31–53 (Folios 0057–0071, pp. 38–52)

.. picture:: hero.svg
   :alt: Two unequal circles O, O' with parallel radii, external center of similitude S, internal center S', and dashed circle of similitude
   :caption: Direct and Inverse Centers of Similitude S, S' and Circle of Similitude

Develops central dilation or :term:`homothecy <homothecy>` :math:`\mathcal{H}(S, k)` (**§§ 31–53**) as a point-to-point geometric transformation preserving parallelism, angles, and ratio of lengths, culminating in the :term:`centers of similitude <centers-of-similitude>` and circle of similitude of two circles.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§§ 31–38 — Homothetic Figures & Homothetic Center**: Homologous segments are parallel and proportional (:math:`S P' / S P = k`); any two unequal parallel segments or circles are both directly (:math:`k > 0`) and inversely (:math:`k < 0`) homothetic.
* **§§ 39–45 — Direct & Inverse Centers of Similitude of Two Circles**: Two unequal circles :math:`(O, R)` and :math:`(O', R')` possess external and internal centers of similitude :math:`S, S'` dividing :math:`OO'` :term:`harmonically <harmonic-division>` in ratio :math:`R : R'`, through which common tangents and antihomologous secants pass.
* **§§ 46–53 — Circle of Similitude & The Pantograph**: Proves that the locus of points from which two unequal circles subtend equal angles is the :term:`Apollonian circle <apollonian-circle>` on diameter :math:`SS'`, and analyzes Scheiner's mechanical pantograph linkage.

Constructive & Symbolic Connections
-----------------------------------

Applied to a triangle's circumcircle and incircle in ``geometor/etc``, the internal and external similicenters yield Kimberling centers :math:`X(55)` and :math:`X(56)`.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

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

**§ 33. Definitions.** The point :math:`S` (§ 32) is called the *center of similitude*, or the *homothetic center*, of the two polygons.

The constant ratio

.. math::

   SA' : SA = \cdots = A'B' : AB = \cdots = k

is called the *ratio of similitude*, or the *homothetic ratio*, of the two figures. It may be specified either as a number or as the ratio of two given segments, say :math:`p` and :math:`q`.

The relationship between the two figures is termed a *homothecy*.

**§ 34. Problem.** *Given a polygon :math:`ABCD\ldots`, construct a second polygon :math:`A'B'C'D'\ldots` homothetic to the first with a prescribed homothetic ratio :math:`k` and a given homothetic center :math:`S`.*

Along the lines :math:`SA, SB, SC, \ldots` joining the vertices :math:`A, B, C, \ldots` of the given polygon to :math:`S` (Fig. 26), locate points :math:`A', B', C', \ldots` satisfying:

.. math::

   SA' : SA = SB' : SB = SC' : SC = \cdots = k.

The resulting polygon :math:`A'B'C'\ldots` meets all requirements of the problem.

Indeed, since :math:`\triangle SAB \sim \triangle SA'B'`, the side :math:`A'B'` is parallel to :math:`AB` and

.. math::

   A'B' : AB = SA' : SA = k.

The same holds for every remaining pair of corresponding sides. Because corresponding sides are parallel,

*(Fig. 26)*

the corresponding angles are equal. Therefore the two polygons are similar and similarly placed, their ratio of similitude equals :math:`k`, and the lines connecting corresponding vertices evidently concur at :math:`S`.

**§ 35. Definitions.** The paired points :math:`A` and :math:`A'`, :math:`B` and :math:`B'`, :math:`\ldots` (§ 34) are termed *corresponding points*, *homologous points*, or *homothetic points* of the homothecy.

The homothetic ratio :math:`k` may be positive or negative. When :math:`k > 0`, homologous points lie on the same side of the homothetic center and the two polygons are *directly homothetic*; when :math:`k < 0`, homologous points lie on opposite sides of the center and the polygons are *inversely homothetic*.

Of special importance is the case :math:`k = -1`. Here the homothetic center :math:`S` bisects the segment joining every pair of corresponding points; the polygons are called *symmetric* with respect to :math:`S`, and :math:`S` is their *center of symmetry*.

For brevity, the homothecy with center :math:`S` and ratio :math:`k` is denoted by :math:`(S, k)`.

**§ 36. Generalizations.** Given a homothetic center :math:`S` and ratio :math:`k`, the corresponding points :math:`A', B', C', \ldots` can clearly be constructed whether or not :math:`A, B, C, \ldots` form the vertices of a convex polygon. The notion of homothetic figures is therefore extended as follows: given any figure :math:`(F)` consisting of points :math:`A, B, C, \ldots` distributed arbitrarily in the plane, select a fixed center :math:`S` and ratio :math:`k`, and mark :math:`A', B', C', \ldots` on :math:`SA, SB, SC, \ldots` so that

.. math::

   SA' : SA = SB' : SB = \cdots = k.

By definition, the resulting figure :math:`(F')` composed of :math:`A', B', C', \ldots` is homothetic to :math:`(F)` with center :math:`S` and ratio :math:`k`.

This generalization extends still further: the figure :math:`(F)` need not be restricted to isolated points. Suppose a point :math:`M` of :math:`(F)` traces a continuous curve :math:`(C)`. Constructing the corresponding homothetic point :math:`M'` for every position of :math:`M` produces a curve :math:`(C')` belonging to :math:`(F')`, called the homothetic of :math:`(C)`.

In particular, :math:`M` may trace a straight line or a circle.

**§ 37. Theorem.** *In two homothetic figures, if a point of the first figure traces a straight line, the homologous point of the second figure also traces a straight line, and these two lines are parallel.*

Let the point :math:`M` move along a line :math:`u` in figure :math:`(F)`, let :math:`P, Q, R` be three positions of :math:`M`, and let :math:`P', Q', R'` be their corresponding points in the homothetic figure :math:`(F')`. From the similar triangle pairs :math:`\triangle SPQ \sim \triangle SP'Q'` and :math:`\triangle SQR \sim \triangle SQ'R'`, we obtain :math:`PQ \parallel P'Q'` and :math:`QR \parallel Q'R'`. Because :math:`P, Q, R` are collinear and the lines :math:`P'Q', Q'R'` share :math:`Q'`, the points :math:`P', Q', R'` must be collinear. Since the lines :math:`PQ` and :math:`P'Q'` are completely determined by :math:`P, Q` and :math:`P', Q'`, the homologous point :math:`R'` of any point :math:`R` on :math:`u` lies on :math:`P'Q'`, establishing the theorem.

**§ 38. Remark I.** This theorem is often stated more briefly: *The homothetic of a straight line is a straight line parallel to it.*

**§ 39. Remark II.** When :math:`(F)` and :math:`(F')` are directly homothetic, the orientations :math:`PQR` and :math:`P'Q'R'` along the two parallel lines agree; when :math:`(F)` and :math:`(F')` are inversely homothetic, those orientations are opposite.

**§ 40. Corollary.** *Corresponding angles of two homothetic figures are equal*, because the two pairs of corresponding rays are parallel and are directed either both in the same sense or both in the opposite sense.

**§ 41. Problem.** *Draw a line through a given point so that the segment intercepted on it between the sides of a given angle is divided by the given point in a given ratio.*

Along the line :math:`AC` (Fig. 27) connecting the given point :math:`A` to an arbitrary point :math:`C` on the side :math:`BC` of the given angle :math:`\angle CBE`, lay off :math:`AD`

*(Fig. 27)*

such that :math:`AC : AD` equals the given ratio :math:`p : q`. The points :math:`C` and :math:`D` then correspond under the homothecy :math:`(A, p : q)`. Hence, as :math:`C` moves along the given line :math:`BC`, :math:`D` traces a line parallel to :math:`BC`. Letting :math:`E` be the intersection of this parallel with the second side of the given angle, :math:`AE` is the required line.

**§ 42. Problem.** *From a variable point :math:`D` inside :math:`\triangle ABC`, drop perpendiculars :math:`DM` and :math:`DN` onto :math:`AB` and :math:`AC`. Given :math:`CN \cdot AC = BM \cdot AB`, determine the locus of :math:`D`.*

The four points :math:`A, M, D, N` (Fig. 28) are concyclic on the circle :math:`(O)` whose center :math:`O` is the midpoint of :math:`AD`. By the given product equality, the squares of the tangents from :math:`B` and :math:`C` to :math:`(O)` are equal;

*(Fig. 28)*

consequently :math:`CO = BO` (§ 11, locus 2). The locus of :math:`O` is therefore the perpendicular bisector (mediator) :math:`m` of :math:`BC`. Hence the locus of :math:`D` is the straight line corresponding to :math:`m` under the homothecy :math:`(A, 2)`.

**§ 43. Problem.** *Draw a secant intersecting the sides :math:`AB` and :math:`AC` of a given triangle :math:`\triangle ABC` at points :math:`D` and :math:`E` such that :math:`BD = DE = EC`.*

Let :math:`ABCDE` (Fig. 29) represent the required configuration. Let the line through :math:`A` parallel to :math:`DE` meet :math:`BE` at :math:`F`, and let the line through :math:`F` parallel to :math:`AC` meet

*(Fig. 29)*

:math:`BC` at :math:`G`. Then the quadrilaterals :math:`BDEC` and :math:`BAFG` are evidently homothetic with homothetic center :math:`B`, so :math:`BA = AF = FG`. We can construct :math:`BAFG` as follows: mark :math:`CL = AB` along :math:`CA`; let the line through :math:`L` parallel to :math:`BC` intersect the circle :math:`(A, AB)` at :math:`F`; then the line through :math:`F` parallel to :math:`AC` intersects :math:`BC` at :math:`G`, determining the fourth required vertex.

The line through :math:`E = (AC, BF)` parallel to :math:`AF` is the required secant.

**§ 44. Problem.** *Construct a triangle given its vertical angle and the sums of its base with each of the other two sides* (:math:`A, a + b, a + c`).

Let :math:`\triangle ABC` be the required triangle (Fig. 30). Extend :math:`AB` and :math:`AC` and mark :math:`BD = BC` and :math:`CE = BC`; then :math:`AD = a + c` and :math:`AE = a + b`,

*(Fig. 30)*

so :math:`\triangle DAE` can be constructed from two sides and the included angle. Recovering :math:`\triangle ABC` from :math:`\triangle DAE` reduces to drawing a secant :math:`BC` satisfying :math:`DB = BC = CE`, which is the preceding problem (§ 43).

**Exercises**

1. Prove that a homothecy is uniquely determined when given: (a) the homothetic center and one pair of corresponding points; (b) the homothetic ratio and one pair of corresponding points; (c) two pairs of corresponding points.
2. What figure is homothetic to a parallelogram? To a rectangle? To a square?
3. Let :math:`A, A'` and :math:`B, B'` be two pairs of homologous points of two homothetic figures :math:`(F)` and :math:`(F')`, and let :math:`M` belong to :math:`(F)`. The parallels through :math:`A'` and :math:`B'` to :math:`AM` and :math:`BM`, respectively, meet at :math:`M'`. Show that :math:`M` and :math:`M'` are homologous points in :math:`(F)` and :math:`(F')`.
4. For two homothetic triangles, prove that their circumcenters (and other notable centers) are homologous points, and that their altitudes, medians, etc. are homologous lines.
5. Draw a line through a given point that passes through the inaccessible intersection point of two given lines.
6. Construct a triangle given :math:`A, a - b, a - c`.
7. Construct a triangle given :math:`A, a + b, a - c`.
8. Draw a line parallel to the base of a given trapezoid such that the segment intercepted on it by the nonparallel sides is trisected by the diagonals.

9. Draw a chord in a given circle that is trisected by two fixed radii.
10. Construct a triangle given one median and the two angles it forms with the two adjacent sides.
11. Draw a line through a given point such that the two segments cut off on it by three given concurrent lines are in a prescribed ratio.
12. Given three concurrent lines together with a fourth line, draw a secant so that the three segments cut off on it by the four lines have prescribed ratios.

**§ 45. Problem.** *Inscribe in a given triangle a triangle whose sides are parallel to those of a second given triangle.*

Let :math:`\triangle DEF` (Fig. 31) be the desired triangle inscribed in :math:`\triangle ABC`. Draw an arbitrary line :math:`E'F' \parallel EF` intersecting :math:`AC` at :math:`E'` and :math:`AB` at :math:`F'`, and let the parallels through :math:`E'` and :math:`F'` to :math:`ED` and :math:`FD`, respectively, meet at :math:`D'`. Then :math:`\triangle DEF` and :math:`\triangle D'E'F'` are homothetic

*(Fig. 31)*

with homothetic center :math:`A = (EE', FF')`; hence :math:`A, D, D'` are collinear. Since :math:`\triangle D'E'F'` can be constructed directly, the intersection of :math:`AD'` with side :math:`BC` yields vertex :math:`D` of the required triangle, and the rest of the construction follows immediately.

The problem admits a unique solution.

**§ 46. Problem.** *Inscribe in a given triangle a parallelogram having a prescribed angle and a prescribed ratio of adjacent sides.*

Let :math:`DEFG` (Fig. 32) be the required parallelogram inscribed in the given triangle :math:`\triangle ABC`. Draw an arbitrary segment :math:`D'E' \parallel DE`, and along the line :math:`D'G' \parallel DG` lay off :math:`D'G'` such that

.. math::

   D'E' : D'G' = DE : DG = k = \text{the given ratio}.

Through :math:`E'` and :math:`G'` draw parallels to :math:`EF` and :math:`GF`, respectively.

The parallelograms :math:`DEFG` and :math:`D'E'F'G'` are homothetic with homothetic center :math:`A = (DD', EE')`; consequently :math:`A, F, F'` are collinear and :math:`A, G, G'` are collinear. Once the auxiliary parallelogram

*(Fig. 32)*

:math:`D'E'F'G'` is constructed, the lines :math:`AF'` and :math:`AG'` intersect :math:`BC` at the vertices :math:`F` and :math:`G` of the required parallelogram :math:`DEFG`, from which the construction is easily finished.

For convenience, the base :math:`BC` of :math:`\triangle ABC` itself may be chosen as the side :math:`D'E'` of :math:`D'E'F'G'`.

**Exercises**

1. Inscribe in a given triangle a triangle whose sides are parallel to the internal angle bisectors of the given triangle. (Two solutions.)
2. Inscribe in a given triangle a triangle whose sides are perpendicular to the sides of the given triangle. (Two solutions.)
3. Inscribe a square in a given triangle.
4. Inscribe in a given triangle a rectangle similar to a given rectangle.
5. Inscribe in a given triangle a parallelogram given the ratio of its sides and the angle between its diagonals.
6. Given :math:`\triangle ABC`, construct a square having two vertices on :math:`BA` and :math:`CA` produced, and its other two vertices on side :math:`BC`.
7. Inscribe in a given semicircle a rectangle similar to a given rectangle.
8. Inscribe a square in a given circular sector. Consider two cases: (i) one vertex lies on the arc; (ii) two vertices lie on the arc.
9. Construct a square having two vertices on a given straight line and the remaining two vertices on a given circle.

10. Draw a line parallel to the base of a given triangle such that the segment intercepted on it by the remaining two sides subtends a given angle at a given point on the base.
11. If :math:`m` denotes the side of a square inscribed in :math:`\triangle ABC` with two vertices lying on side :math:`BC = a`, and :math:`h` is the altitude to :math:`BC`, prove that :math:`m(a + h) = ah`.

**§ 47. Theorem.** *In two homothetic figures, if a point of the first traces a circle, the corresponding point of the second also traces a circle.*

Consider a homothecy :math:`(S, k)`. Let :math:`O` be the center and :math:`A` any point of the circle in the first figure (Fig. 33), and let :math:`O', A'` be their homothetic images in the second figure.

*(Fig. 33)*

By construction, :math:`\triangle SOA \sim \triangle SO'A'`; therefore:

.. math::

   O'A' : OA = SA' : SA = k; \qquad \text{hence} \qquad O'A' = k \cdot OA.

Thus the distance :math:`O'A'` is constant: as :math:`A` moves around the circle of the first figure, :math:`A'` remains at the fixed distance :math:`k \cdot OA` from the fixed point :math:`O'`, tracing a circle with center :math:`O'` and radius :math:`k \cdot OA`.

More concisely: *The homothetic of a circle is a circle.*

*Note.* Observe carefully that (a) the centers :math:`O` and :math:`O'` of two homothetic circles are homologous points in the homothecy, and (b) the ratio of their radii equals the homothetic ratio.

If one circle passes through the homothetic center, the second circle also passes through that center, and the two circles are tangent there.

**§ 48. Problem.** *Let :math:`PQ` be a variable diameter of a given circle with center :math:`O`, and let :math:`A, B` be two fixed points collinear with :math:`O`. Find the locus of :math:`M = (AP, BQ)`.*

Let :math:`B'` (Fig. 34) be the reflection of :math:`B` across :math:`O`. Then :math:`\triangle OQB \cong \triangle OPB'`, so the equality of their corresponding angles implies :math:`BM \parallel PB'`; therefore:

.. math::

   AM : AP = AB : AB'.

Because the right-hand ratio is fixed, the variable points :math:`P` and :math:`M` remain collinear with the fixed point :math:`A` with a constant ratio of distances from :math:`A`—that is, :math:`P` and :math:`M` correspond under the homothecy :math:`(A, AB' : AB)`. Since :math:`P` moves along the given circle, the locus of :math:`M` is a circle of known center and known radius (§ 47).

*(Fig. 34)*   *(Fig. 35)*

**§ 49. Problem.** *Construct a triangle given its base, the opposite angle, and the ratio of the sum of the other two sides to their difference* :math:`[a, A, (b + c) : (b - c) = p : q]`.

Let :math:`\triangle ABC` (Fig. 35) be the required triangle, and lay off :math:`AE = AD = AC` along line :math:`AB`. Then (§§ 17, 18):

.. math::

   \angle BDC = \tfrac{1}{2} A, \qquad \angle BEC = 90^\circ - \tfrac{1}{2} A;

hence we know a circular-arc geometric locus (§ 11, locus 7) for both :math:`E` and :math:`D`. Moreover, the variable points :math:`E` and :math:`D` are collinear with the fixed vertex :math:`B`, and the ratio :math:`BD : DE` is given; thus :math:`E` and :math:`D` correspond under the homothecy :math:`(B, -p : q)`. Applying this homothecy to the known locus of :math:`E` yields a second locus for :math:`D`, whose intersection with the original locus of :math:`D` fixes :math:`D`. Finally, the perpendicular bisector (mediator) of :math:`DC` meets line :math:`DBE` at the third vertex :math:`A` of the required :math:`\triangle ABC`.

As an exercise, draw a complete construction diagram for this problem.

**§ 50. Problem.** *Through a point of intersection of two circles, draw a line such that the chords cut off on it by the two circles have a prescribed ratio.*

Let :math:`A` (Fig. 36) be a common point of the given circles :math:`(E)` and :math:`(F)`, and take an arbitrary point :math:`M` on :math:`(E)`. Along line :math:`AM`, construct :math:`M'` such that

*(Fig. 36)*

:math:`AM' : AM = -k`, where :math:`k` is the prescribed ratio. As :math:`M` moves around :math:`(E)`, the point :math:`M'` traces the circle :math:`(E')`, the image of :math:`(E)` under the homothecy :math:`(A, -k)`. Letting :math:`B` denote the second intersection of :math:`(E')` and :math:`(F)`, the line :math:`AB` is the desired secant.

The circles :math:`(E')` and :math:`(F)` share the point :math:`A` and cannot be mutually tangent (§ 47); therefore the second intersection :math:`B` always exists.

When the sign of :math:`k` is left unspecified, :math:`M` and :math:`M'` may lie either on the same side or on opposite sides of :math:`A`, yielding two solutions. If, moreover, it is not specified which of the two given circles comes first in forming the ratio :math:`k`, the problem admits four solutions.

As an exercise, construct a complete diagram showing all circles involved in this problem.

**Exercises**

1. Through a given point on a circle, draw a chord that is bisected by a given chord.
2. Through a given point, draw a secant such that the segment cut off on it between a given line and a given circle is divided by the given point in a prescribed ratio.
3. Through a given point, draw a secant so that the distances from the given point to its two intersections with a given circle stand in a prescribed ratio.
4. Locate two points, one on each of two given circles, that are collinear with and equidistant from a given point.
5. Construct a triangle given two sides and the internal bisector of the included angle (:math:`b, c, t_a`).
6. Draw a straight line on which two concentric circles cut off chords in a prescribed ratio.

7. Given three concentric circles, draw a secant so that the segment intercepted between the first and second circles equals that intercepted between the second and third circles.
8. A point :math:`P` varies on a fixed circle with center :math:`C`, and :math:`A` is a fixed point. Determine the locus of the intersection of line :math:`AP` with the internal bisector of :math:`\angle ACP`.
9. A variable triangle has a fixed base and a fixed circumcircle (circumscribed circle). Determine the locus of the midpoints of its two lateral sides, and the locus of the midpoint of the segment connecting those two midpoints.
10. From fixed points :math:`B` and :math:`C`, drop perpendiculars :math:`BB'` and :math:`CC'` onto a variable line :math:`AB'C'` passing through a fixed point :math:`A` collinear with :math:`B` and :math:`C`. Find the locus of :math:`M = (BC', B'C)`.
11. On the base :math:`BC` of a given triangle :math:`\triangle ABC`, find a point :math:`P` such that :math:`AP^2 : BP \cdot PC` takes a given value.

**§ 51. Theorem.** *If a variable triangle remains similar to a given triangle while one vertex stays fixed and a second vertex moves along a fixed straight line, then the third vertex also moves along a straight line.*

Let :math:`A` (Fig. 37) be the fixed vertex, let :math:`\triangle ABC` be the position in which the base :math:`BC` lies along the given line :math:`p`, and let :math:`\triangle AB'C'` be any other position of the variable triangle. Since :math:`AB'` subtends equal angles at :math:`C` and :math:`C'`, the quadrilateral :math:`AB'CC'` is cyclic (§ 252), giving :math:`\angle ACC' = \angle AB'C'`. Hence:

.. math::

   \angle BCC' = \angle BCA + \angle ACC' = \angle BCA + \angle AB'C'.

Because both terms on the right are constant, line :math:`CC'` meets the fixed line :math:`p` at a constant angle. Since :math:`C` is fixed, :math:`CC'` is a fixed straight line, proving the theorem.

**§ 52. Remarks.** Note that the point :math:`C` on line :math:`p` is fixed as the intersection with the line through :math:`A` meeting :math:`p` at the given angle :math:`C`, while line :math:`CC'` meets :math:`p` at the given angle :math:`A`.

*(Fig. 37)*

In deriving this locus for the third vertex :math:`C`, the angles of the given triangle were assigned in a particular order—one at the fixed vertex :math:`A`, and a second at the vertex :math:`B` moving along :math:`p`. When the problem does not prescribe which angles belong to which vertices, the angles can be distributed in six distinct ways.

Moreover, once the angles at :math:`A` and :math:`B` are chosen, :math:`C` on :math:`p` may lie on either side of line :math:`AB`. Accordingly, the complete locus of :math:`C` comprises twelve straight lines, occurring in parallel pairs.

**§ 53. Theorem.** *If a variable triangle remains similar to a given triangle while one vertex stays fixed and a second vertex moves along a given circle, then the third vertex also moves along a circle.*

Let :math:`\triangle ABC` (Fig. 38) be one position of the variable triangle, with :math:`A` fixed and :math:`B` on the given circle centered at :math:`O`. Along :math:`AC`, lay off :math:`AB' = AB`, and construct :math:`\triangle AO'B' \cong \triangle AOB` on :math:`AB'` with the same orientation—so that a rotation around :math:`A` carries :math:`\triangle AOB` onto :math:`\triangle AO'B'`.

Since :math:`\angle O'AB' = \angle OAB` by construction, we have :math:`\angle O'AO = \angle B'AB`. Because this angle is constant, :math:`AO'` forms a fixed angle with the fixed segment :math:`AO`, so the direction of :math:`AO'` is fixed. Moreover, :math:`AO' = AO` is fixed; therefore :math:`O'` is a fixed point,

and since :math:`O'B' = OB`, the point :math:`B'` traces a circle :math:`(B')`. Because :math:`\triangle ABC` stays similar to a fixed triangle, the ratio

.. math::

   AC : AB' = AC : AB

remains constant; hence the locus of :math:`C` is a circle :math:`(O'')` homothetic to the locus of :math:`B'`, establishing the theorem.

As an exercise, prove that :math:`\triangle AOO''`, where :math:`O''` denotes the center of :math:`(O'')`, is directly similar to the given triangle.

*(Fig. 38)*

*Note.* If the given circle :math:`(O)`—the locus of vertex :math:`B`—is rigidly rotated about the fixed point :math:`A` through the given angle :math:`\angle BAC`, its image is the circle :math:`(B')` traced by :math:`B'`. The locus of :math:`C` is then the circle corresponding to :math:`(B')` under the homothecy :math:`(A, AC : AB)`.

The same observation applies to the preceding theorem (§ 51). Likewise, the remarks of § 52 regarding the assignments of the angles of :math:`\triangle ABC` carry over here.

**Exercises**

1. Construct a triangle similar to a given triangle such that one vertex coincides with a given point while the other two vertices lie on two given straight lines.
2. Inscribe in a given triangle a triangle similar to a second given triangle when one of its vertices is given.
3. Construct a triangle similar to a given triangle with its three vertices lying on three given straight lines.
4. In a variable triangle :math:`\triangle APQ`, vertex :math:`A` is fixed and :math:`P` moves along a fixed line :math:`CD`; line :math:`AP` intersects a fixed line parallel to :math:`CD` at :math:`R`, with :math:`PQ = AR`, and :math:`\angle APQ` stays constant. Prove that the locus of :math:`Q` is a straight line.

5. A variable regular hexagon keeps one vertex fixed while its center traces a straight line. Prove that each remaining vertex traces a straight line and that all these locus lines are concurrent.
6. Construct a triangle similar to a given triangle so that one vertex coincides with a given point and the remaining two vertices lie on two given circles.
7. Construct a triangle similar to a given triangle whose three vertices lie on three given circles.
8. Construct a triangle similar to a given triangle so that one vertex coincides with a given point, a second lies on a given circle, and the third lies on a given straight line.

**Supplementary Exercises**

1. The cevians :math:`AL, BL, CL` joining the vertices of :math:`\triangle ABC` to a point :math:`L` intersect the opposite sides at :math:`A', B', C'`, respectively. Parallels through :math:`A'` to :math:`BB'` and :math:`CC'` meet :math:`AC` and :math:`AB` at :math:`P` and :math:`Q`, while parallels through :math:`A'` to :math:`AC` and :math:`AB` meet :math:`BB'` and :math:`CC'` at :math:`R` and :math:`S`. Prove that :math:`P, Q, R, S` are collinear.
2. In a rhombus :math:`ABCD`, let :math:`P, Q, R, S` be the circumcenters of :math:`\triangle BCD`, :math:`\triangle CDA`, :math:`\triangle DAB`, and :math:`\triangle ABC`, respectively. Show that the midpoints of :math:`AP, BQ, CR, DS` are the vertices of a rhombus similar to :math:`ABCD`.
3. Given its circumcircle with center :math:`O`, construct :math:`\triangle ABC` so that the areas satisfy :math:`\triangle OBC : \triangle OCA : \triangle OAB = p : q : r`, where :math:`p, q, r` are given segments.
4. Locate points :math:`D` on side :math:`AB` and :math:`E` on side :math:`AC` of :math:`\triangle ABC` such that :math:`AD : DE : EC = p : q : r`, where :math:`p, q, r` are given segments.

----

See :ref:`Commentary on Chapter II: Similitude and Homothecy <ch02-similitude-and-homothecy-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
