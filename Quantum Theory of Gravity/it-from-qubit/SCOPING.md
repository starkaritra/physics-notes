# Lane: "It from Qubit" — spacetime from entanglement (holographic entanglement, complexity, QES/islands, EW reconstruction)

> Scoped sub-problem inside the "It from Qubit" live wire of `../landscape.QGR.md` (§3.1, §3.2, §6 items 1–2).
> Structure mirrors `../../Black Hole/induction/holographic-complexity/SCOPING.md` (that file is a *deeper* scope of
> the complexity sub-lane — this file is the broader "spacetime-from-entanglement" entry point).
> Prior-art anchors arXiv-verified this session (2026-07-08). Honesty tags follow `../landscape.QGR.md`:
> `[verified]` = I opened the source; `[established]` = textbook/very-widely-known; `[unverified]` = plausible lead, not opened.

## One-line idea
Take **one concrete, laptop-tractable piece** of "geometry = entanglement" and reproduce-then-extend it: a **toy
tensor-network / holographic-code** computation of bulk reconstruction, a **small explicit check of the
Ryu–Takayanagi (RT) area law** in a solvable model, or a **sharp sub-case of the quantum-extremal-surface (QES) /
island prescription** in a 2D toy gravity. The engine is **quantum information on a laptop**; the deliverable is **one
checkable result** in a well-posed model. **Not** "prove AdS/CFT" or "derive spacetime."

## What "It from Qubit" is (plain language, then the guts)
- **Plain:** in holography (AdS/CFT), a **higher-dimensional curved spacetime (the "bulk")** is fully encoded by a
  **quantum field theory living on its lower-dimensional boundary**. The striking modern insight: the **geometry of
  the bulk is built out of the entanglement of the boundary quantum state.** More entanglement → more connected
  spacetime; remove entanglement → spacetime tears apart. `[established]`
- **The quantitative backbone (Ryu–Takayanagi):** the **entanglement entropy** of a boundary region equals the
  **area of a minimal surface in the bulk, divided by 4G** — a direct echo of the Bekenstein–Hawking black-hole
  entropy law. Anchor: **Ryu & Takayanagi, "Holographic Derivation of Entanglement Entropy from AdS/CFT,"
  arXiv:hep-th/0603001**, Phys. Rev. Lett. 96, 181602 (2006): proposes that entanglement entropy in a
  (d+1)-dim CFT = area of a d-dim minimal surface in AdS_{d+2}, and checks it exactly in AdS₃/2D-CFT and against
  N=4 super-Yang-Mills in AdS₅×S⁵. `[verified]`
- **The conceptual thesis (Van Raamsdonk):** **entanglement is the glue of spacetime.** Anchor: **Van Raamsdonk,
  "Building up spacetime with quantum entanglement," arXiv:1005.3035**, Gen. Rel. Grav. 42, 2323 (2010): argues that
  **classically connected spacetimes emerge from the quantum entanglement** of degrees of freedom in a non-perturbative
  description, and that **disentangling** two regions makes them **pull apart and pinch off**, quantifiable by standard
  entanglement measures. `[verified]`
- **The rest of the toolkit (context):** the **quantum-extremal-surface (QES)** prescription and the **island formula**
  reproduce the **Page curve** of black-hole evaporation (the biggest recent result — see `../landscape.QGR.md §3.1`,
  which verifies Almheiri et al. arXiv:2006.06872); **complexity = volume/action** conjectures (deeper-scoped in
  `../../Black Hole/induction/holographic-complexity/SCOPING.md`); **entanglement-wedge reconstruction** and
  **holographic quantum error correction** (bulk operators = logical qubits of a boundary code — see the verified
  Bousso et al. review arXiv:2108.09188 and Harlow lectures arXiv:1409.1231 in `../landscape.QGR.md §8`). `[established / verified via parent]`

## Prior-art verdict: **VERY CROWDED headline; solo value in small, explicit toy-model computations & cross-checks**
- **Be honest:** this is arguably the single hottest lane in formal QG, worked by the biggest names (Maldacena,
  Susskind, Harlow, Engelhardt, Penington, Stanford — `../landscape.QGR.md §5`). The **big theorems are taken.** RT,
  QES, islands, entanglement-wedge reconstruction, HaPPY code — **all published and famous.** You **cannot** claim the
  headline. `[verified / established]`
- **Where a solo person realistically contributes** (echoing `../landscape.QGR.md`'s framing, and its §6 ranking of
  tensor networks and JT/SYK as the highest-leverage solo entries):
  1. **Toy tensor-network / holographic-code experiments** — build a small HaPPY-style or random-tensor code on a
     laptop and probe a *specific* feature (reconstruction of a bulk operator, an edge case of subregion duality, a
     quantitative code-distance vs. bulk-radius relation). Highest learning-to-credibility ratio. `[believed]`
  2. **Explicit RT / QES checks in solvable models** — verify or extend an entropy computation in a controlled 2D
     setting (free CFT, JT gravity) where everything is analytic. `[believed]`
  3. **A sharp sub-case of the island/QES prescription** — a bounded question in a toy 2D dilaton-gravity model where
     the extremization can be done fully explicitly. Overlaps `../landscape.QGR.md §3.1`. `[guess]`
- **Net:** publishable only if the target is a **specific quantity in a specific toy model with no clean existing
  treatment**, delivered as a **reproducible** computation (reproduces a known limit) plus **one** increment — the
  same discipline the sibling complexity SCOPING.md enforces.

## Closest prior art (arXiv-verified this session)
| Ref | What it is | Status for this lane |
|---|---|---|
| **Ryu–Takayanagi, hep-th/0603001** (PRL 96, 181602, 2006) `[verified]` | Entanglement entropy = minimal-surface area / 4G; the quantitative geometry↔entanglement law; checked in AdS₃ and AdS₅×S⁵ | **The backbone law.** Do not "rediscover" — apply/extend in toy models |
| **Van Raamsdonk, arXiv:1005.3035** (GRG 42, 2323, 2010) `[verified]` | Conceptual thesis: connected spacetime emerges from entanglement; disentangling ⇒ regions pinch off | **The thesis** you make concrete in a computable model |

**Context anchors I did NOT re-open this session (verified in parent doc or leads to verify before citing):**
- Almheiri–Hartman–Maldacena–Shenker–Stanford, "The entropy of Hawking radiation," arXiv:2006.06872 — island/Page-curve
  review; **verified in `../landscape.QGR.md §3.1/§8`** → `[established via parent]`.
- Bousso et al., "Quantum Information in Holographic Duality," arXiv:2108.09188 — **verified in `../landscape.QGR.md §8`** → `[established via parent]`.
- Harlow, "Jerusalem Lectures on Black Holes and Quantum Information," arXiv:1409.1231 — **verified in parent §8** → `[established via parent]`.
- Pastawski–Yoshida–Harlow–Preskill (HaPPY code); Almheiri–Dong–Harlow (bulk = QEC); Ryu–Takayanagi covariant HRT;
  Engelhardt–Wall (QES) — all `[unverified]` here; **open before citing specific claims** (citation-integrity rule).

## Candidate contribution / analytic-computational cores (survive the prior art)
1. **Toy holographic-code reconstruction experiment.** Build a small HaPPY / random-tensor-network code (`quimb`,
   `ITensor`, `TeNPy`), reproduce a *published* bulk-operator reconstruction, then probe a **specific untabulated
   feature** (e.g., reconstruction fidelity vs. erasure fraction for a chosen geometry, or a subregion-duality edge
   case). **← safest, highest learning-to-credibility anchor** (matches `../landscape.QGR.md §6` item 2). `[believed open]`
2. **Explicit RT/entropy check-and-extend in a solvable model.** Compute entanglement entropy in a controlled 2D
   setting and verify the RT/HRT area law, then extend to a configuration (multiple intervals, a defect) not already
   worked out in that toy. `[believed]`
3. **A fully-explicit QES/island sub-case in 2D dilaton gravity.** Pick a toy model where the island extremization is
   analytic; reproduce the known Page-curve behavior, then vary one parameter to answer a bounded open question.
   Overlaps §3.1; **verify hardest** it isn't already in the (huge) island literature. `[guess]`

## Tractability note
- **Laptop-only for cores #1–#2** (tensor networks + 2D CFT entropy are standard numerics/analytics), matching
  `../landscape.QGR.md §6` items 1–2 ("tensor-network holography … high learning-to-credibility ratio";
  "JT gravity / SYK … pen-and-paper plus light numerics"). `[established]`
- Core #3 needs JT-gravity + island-formula fluency before it is safe. `[guess]`
- **Coordination note:** the **complexity** sub-lane is *already deeply scoped* in
  `../../Black Hole/induction/holographic-complexity/SCOPING.md` (symbolic-regression-conjectures-a-law + human-derives
  a finite-size correction). To avoid overlap, this lane should target **RT/QES/reconstruction**, **not** complexity growth. `[note]`
- Reproduce-first discipline (`../landscape.QGR.md §6`): reproduce a known toy-model result before any increment — that reproduction is the credential.

## Open verification debts (before committing)
- **Open the HaPPY-code and entanglement-wedge-reconstruction primary papers** (PYHP; Almheiri–Dong–Harlow;
  Dong–Harlow–Wall) before claiming any reconstruction result is new — this literature is enormous. `[debt]`
- **Read the covariant HRT and QES primary papers** (Hubeny–Rangamani–Takayanagi; Engelhardt–Wall) before extending
  any entropy formula. `[debt]`
- **Survey 2020–2026 tensor-network-holography literature** to confirm your specific increment isn't published;
  this is a fast, crowded corner. `[debt]`
- For core #3, cross-check against the island-formula literature summarized in the (already-verified) Almheiri et al.
  review before claiming novelty. `[debt]`

## Cross-references
- Parent map & framing: `../landscape.QGR.md` §3.1 (islands/Page curve), §3.2 (holographic entanglement), §6 items 1–2 (solo tensor-network / JT-SYK entries), §8 (verified anchors).
- Deeper sub-scope (complexity): `../../Black Hole/induction/holographic-complexity/SCOPING.md`.
- Sibling lanes: `../amplitudes-double-copy/SCOPING.md`, `../tabletop-qg/SCOPING.md`, `../spin-foam-numerics/SCOPING.md`.
