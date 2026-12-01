:layout: book
:type: section
:order: 2
:title: Section B — Stewart's Theorem
:folio: 0171
:page: 152
:folios: 0171, 0172
:pages: 152–153
:excerpt: Establishes Matthew Stewart's  1746 cevian theorem (§§ 308–309, Stewart 1746 ), expressing the length of any segment from vertex A to line BC in terms of the side lengths and base segments.
:card_image: hero.svg
:media_style: vector

.. _ch06-transversals-b-stewart-s-theorem:

Section B — Stewart's Theorem
=============================

.. rubric:: Chapter VI: Transversals • Articles §§ 308–309 (Folios 0171–0172, pp. 152–153)

.. picture:: hero.svg
   :alt: Triangle ABC with concurrent cevians AX, BY, CZ at Gergonne point Ge and Menelaus transversal UZY
   :caption: Ceva Concurrency at Gergonne Point X(7) and Harmonic Menelaus Transversal

Establishes :person:`Matthew Stewart's <stewart>` 1746 cevian theorem (**§§ 308–309**, :cite:`Stewart 1746 <stewart:1746>`), expressing the length of *any* segment from vertex :math:`A` to line :math:`BC` in terms of the side lengths and base segments.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§ 308 — Stewart's Theorem**: For any three collinear points :math:`B, C, D` on the base and arbitrary apex :math:`A`, signed segments obey :math:`AB^2 \cdot CD + AC^2 \cdot DB + AD^2 \cdot BC + BC \cdot CD \cdot DB = 0`.
* **§ 309 — Unified Cevian Corollaries**: Specializing :math:`D` to the midpoint or bisector trace recovering Apollonius' median formula and the angle-bisector length formula in a single stroke.

Constructive & Symbolic Connections
-----------------------------------

In ``geometor/wildberger``, Stewart's identity is a pure polynomial relation among quadrances requiring zero trigonometric functions or square roots.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. math::

   (2) \qquad AB = AC + CB, \qquad \text{or} \qquad AB + BC + CA = 0.

.. rubric:: EXERCISES

1. Show that :math:`AB + BC + CD = AD`.
2. Show that if :math:`M` is the midpoint of segment :math:`AB`, then in both magnitude and sign: :math:`AB = 2\,AM = 2\,MB`.
3. Show that for collinear points :math:`O, A, B`, both in magnitude and in sign:

   .. math::

      OA^2 + OB^2 = AB^2 + 2\,OA \cdot OB.

4. Show that for any three collinear points :math:`A, B, P` with :math:`M` the midpoint of :math:`AB`, both in magnitude and in sign, :math:`PM = \frac{1}{2}(PA + PB)`.
5. Show that if :math:`OA + OB + OC = 0` and :math:`P` is any point on the line :math:`AB`, then :math:`PA + PB + PC = 3\,PO`.
6. Show that if on the same line :math:`OA + OB + OC = 0` and :math:`O'A' + O'B' + O'C' = 0`, then :math:`AA' + BB' + CC' = 3\,OO'`.
7. Show that :math:`AB \cdot CD + AC \cdot DB + AD \cdot BC = 0`. *Hint.* Write :math:`CD = CA + AD`, :math:`DB = DA + AB`, :math:`BC = BA + AC`; substitute and simplify.

.. rubric:: B. STEWART'S THEOREM

**308. Theorem.** *If* :math:`A, B, C` *are three collinear points, and* :math:`P` *any other point, we have, both in magnitude and in sign:*

.. math::

   (1) \qquad PA^2 \cdot BC + PB^2 \cdot CA + PC^2 \cdot AB + BC \cdot CA \cdot AB = 0.

(a) If :math:`P` lies outside the line :math:`ABC`, let :math:`E` be the foot of the perpendicular from :math:`P` on :math:`ABC`. We have:

.. math::

   \begin{aligned}
   PA^2 &= PE^2 + EA^2 = PE^2 + (EC + CA)^2 \\
        &= PE^2 + EC^2 + 2\,EC \cdot CA + CA^2, \\
   PB^2 &= PE^2 + EB^2 = PE^2 + (EC + CB)^2 \\
        &= PE^2 + EC^2 + 2\,EC \cdot CB + CB^2.
   \end{aligned}

Now :math:`PE^2 + EC^2 = PC^2` and :math:`CB = -BC`; hence, substituting, we obtain:

.. math::

   \begin{aligned}
   PA^2 &= PC^2 + CA^2 + 2\,EC \cdot CA, \\
   PB^2 &= PC^2 + BC^2 - 2\,EC \cdot BC,
   \end{aligned}

or, multiplying these two relations by :math:`BC, CA`, respectively, and adding:

.. math::

   \begin{aligned}
   PA^2 \cdot BC + PB^2 \cdot CA &= PC^2(BC + CA) + CA^2 \cdot BC + BC^2 \cdot CA \\
                                 &= PC^2(BC + CA) + BC \cdot CA(CA + BC) \\
                                 &= (PC^2 + BC \cdot CA)(BC + CA) \\
                                 &= (PC^2 + BC \cdot CA)(-AB),
   \end{aligned}

which is the required formula (1).

(b) If :math:`P` lies on the line :math:`ABC`, we have, applying the formula (1) to any point :math:`Q` of the perpendicular to :math:`ABC` at the point :math:`P`:

.. math::

   (2) \qquad QA^2 \cdot BC + QB^2 \cdot CA + QC^2 \cdot AB + BC \cdot CA \cdot AB = 0.

Now :math:`QA^2 = QP^2 + PA^2`, :math:`QB^2 = QP^2 + PB^2`, :math:`QC^2 = QP^2 + PC^2`. Substituting into (2) and remembering that :math:`AB + BC + CA = 0` we obtain the formula (1).

.. rubric:: EXERCISES

1. Apply Stewart's formula to derive expressions for the lengths of the medians, the internal angle bisectors, etc., of a triangle.
2. Prove that in a right triangle, the sum of the squares of the distances from the right-angle vertex to the two trisection points of the hypotenuse equals :math:`\frac{5}{9}` of the square of the hypotenuse.
3. Let :math:`H, G, O, I` denote respectively the orthocenter, centroid, circumcenter, and incenter of a triangle with circumradius :math:`R` and inradius :math:`r`. Prove that:

   .. math::

      HI^2 + 2\,OI^2 = 3(IG^2 + 2\,OG^2), \qquad 3\!\left(IG^2 + \frac{1}{2}\,HG^2\right) - IH^2 = 2R(R - 2r).

4. Let a line through vertex :math:`A` of an equilateral triangle :math:`ABC` intersect side :math:`BC` at :math:`F` and the circumcircle at :math:`M`. Prove that:

   .. math::

      \frac{1}{MF} = \frac{1}{MB} + \frac{1}{MC}.

.. rubric:: C. MENELAUS' THEOREM

**309. Observation.** A transversal cuts either two interior sides of a triangle and the extension of the third side (Fig. 87 *a*), or the extensions of all three sides (Fig. 87 *b*).

The point of intersection (trace) of the transversal on a sideline, paired with the two vertices lying on that sideline, determines two segments. The resulting six segments on the three sidelines of the triangle partition into two sets of three nonconsecutive segments—meaning no two segments within the same set share a common endpoint.

----

See :ref:`Commentary on Chapter VI: Transversals <ch06-transversals-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
