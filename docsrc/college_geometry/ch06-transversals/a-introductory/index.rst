:layout: book
:type: section
:order: 1
:title: Section A — Introductory (Directed Segments & Euler's Identity)
:folio: 0170
:page: 151
:folios: 0170, 0171
:pages: 151–152
:excerpt: Introduces signed directed segments  on an oriented line (§§ 306–307, Möbius , Chasles ), eliminating case-splitting between internal and external points of division.
:card_image: hero.svg
:media_style: vector

.. _ch06-transversals-a-introductory:

Section A — Introductory (Directed Segments & Euler's Identity)
===============================================================

.. rubric:: Chapter VI: Transversals • Articles §§ 306–307 (Folios 0170–0171, pp. 151–152)

.. picture:: hero.svg
   :alt: Triangle ABC with concurrent cevians AX, BY, CZ at Gergonne point Ge and Menelaus transversal UZY
   :caption: Ceva Concurrency at Gergonne Point X(7) and Harmonic Menelaus Transversal

Introduces signed :term:`directed segments <directed-segments>` on an oriented line (**§§ 306–307**, :person:`Möbius <mobius>`, :person:`Chasles <chasles>`), eliminating case-splitting between internal and external points of division.

Principal Theorems, Constructions & Identities
----------------------------------------------

* **§ 306 — Chasles's Relation**: For any three collinear points :math:`A, B, C` in any order, :math:`AB + BC + CA = 0` and :math:`AB = -BA`, uniquely encoding a point on :math:`AB` by its signed ratio :math:`AC / CB`.
* **§ 307 — Euler's Four-Point Collinear Identity**: For any four collinear points :math:`A, B, C, D`, signed segments satisfy :math:`AB \cdot CD + AC \cdot DB + AD \cdot BC = 0` (:person:`Euler <euler>`).

Constructive & Symbolic Connections
-----------------------------------

Corresponds to affine 1D coordinate differences in ``geometor/model`` and underpins signed cross-ratios in ``geometor/pappus``.

Transcribed Source Folios (1952 Second Edition)
-----------------------------------------------

.. rubric:: VI · TRANSVERSALS

.. rubric:: A. INTRODUCTORY

**306. Directed Segments.** When studying two or more segments lying on the same straight line, their mutual relations are accounted for more cleanly by specifying not only each segment's length, but also its sense (orientation).

A point may move along a straight line in either of two opposite senses. Choosing one of these arbitrarily (for instance, from left to right) as the positive sense designates the opposite as the negative sense. If a segment :math:`AB` of length :math:`5` inches lies on this line, we assign :math:`AB = +5` inches when the direction from :math:`A` to :math:`B` agrees with the positive sense, and :math:`AB = -5` inches when it agrees with the negative sense.

Accordingly, in the first case the reversed segment satisfies :math:`BA = -5` inches, while in the second case :math:`BA = +5` inches. We thus distinguish between the ordered extremities :math:`A, B` of a segment: read as :math:`AB`, :math:`A` is its origin (beginning) and :math:`B` its terminus (end); read as :math:`BA`, :math:`B` is its beginning and :math:`A` its end.

A segment considered together with both its magnitude and its sense is called a *directed segment*.

For directed segments we immediately obtain the fundamental relation:

.. math::

   (1) \qquad AB + BA = 0.

**307. Three Collinear Points.** Given two points :math:`A, B` on a line, a third point :math:`C` may be placed on the line either between the points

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

----

See :ref:`Commentary on Chapter VI: Transversals <ch06-transversals-commentary>` and :ref:`334-Folio Archival Scan Inventory <scan-inventory>`.

.. toctree::
   :hidden:

   summary
