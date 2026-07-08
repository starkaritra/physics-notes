# Lane: Tabletop quantum gravity — gravitationally-induced entanglement (BMV)

> Scoped **theory** sub-problem inside the tabletop-QG live wire of `../landscape.QGR.md` (§3.4, §6 item 3).
> Structure mirrors `../../Black Hole/induction/holographic-complexity/SCOPING.md`.
> Prior-art anchors arXiv-verified this session (2026-07-08). Honesty tags follow `../landscape.QGR.md`:
> `[verified]` = I opened the source; `[established]` = textbook/very-widely-known; `[unverified]` = plausible lead, not opened.

## One-line idea
Do the **theory** half of the Bose–Marletto–Vedral (BMV) experiment — **not** the lab. Pick **one** sharp,
solo-tractable theory question: *what exactly does observed entanglement prove about the gravitational field?*
(witness design / interpretation), or *what noise & decoherence budget must a real run beat?* (open-quantum-systems
modeling). Deliverable is a **clean theorem-or-model note**, needs **no apparatus**, and fits a QFT+GR + open-systems
background perfectly (`../landscape.QGR.md §6`: "no lab required"). **Not** "build the interferometer."

## What BMV is (plain language, then the guts)
- **Plain:** put **two small masses each in a quantum superposition** of two nearby locations. Let them interact
  **only through gravity**. If they come out **entangled**, then — under a general information-theoretic principle —
  the thing that carried the entanglement (the gravitational field) **cannot be purely classical**. It is an
  *indirect* laboratory witness that gravity has quantum degrees of freedom. `[established]`
- **The governing principle (Marletto–Vedral):** **a system that only interacts locally cannot create entanglement
  between two other systems unless it is itself non-classical (quantum).** So *entanglement generation via gravity ⇒
  gravity is non-classical*, with **no need to quantum-control gravity directly.** Anchor:
  **Marletto & Vedral, "Gravitationally-induced entanglement between two massive particles is sufficient evidence
  of quantum effects in gravity," arXiv:1707.06036**, Phys. Rev. Lett. 119, 240402 (2017): they *prove* the general
  "any mediator of entanglement must be quantum" argument (dynamics-independent) and note it is closer to realization
  than detecting gravitons or vacuum fluctuations. `[verified]`
- **The concrete protocol (Bose et al.):** **spin-embedded test masses** in **adjacent matter-wave interferometers**;
  the **gravitational phase** accumulated between branches entangles them, at separations large enough to keep
  **Casimir–Polder** (short-range EM) forces negligible; the entanglement is **witnessed by simple spin–spin
  correlation measurements**. Anchor: **Bose, Mazumdar, Morley, Ulbricht, Toroš, Paternostro, Geraci, Barker, Kim,
  Milburn, "A Spin Entanglement Witness for Quantum Gravity," arXiv:1707.06050**, Phys. Rev. Lett. 119, 240401 (2017):
  shows the phase evolution can *detectably* entangle micron-size masses, gives a spin-correlation witness, and argues
  the entanglement certifies **non-zero off-diagonal terms in the coherent-state basis of the gravitational field
  modes.** `[verified]`

## Prior-art verdict: **ACTIVE & CROWDED on the headline; genuine white-space in careful interpretation & noise modeling**
- **Be honest:** the *core claim* (entanglement ⇒ non-classical mediator) is **published, peer-reviewed, and famous**
  (both PRLs, 2017). You **cannot** re-derive the headline. `[verified]`
- **But the field is unsettled precisely where a theorist adds value:**
  1. **What entanglement actually proves is contested.** Whether BMV rules out *all* classical-gravity models, or only
     a subclass (e.g., whether a local-hidden-variable or specific semiclassical/collapse model can mimic it), is an
     ongoing debate. A **tight, assumption-explicit witness theorem** — stating exactly which class of theories a
     positive/negative result excludes — is real, publishable white-space. `[believed]`
  2. **Decoherence & noise budgets are quantitative and unfinished.** A realistic run must beat vibration, gas
     collisions, blackbody/photon scattering, magnetic-field noise (for spins), and Casimir–Polder. A **clean
     open-quantum-systems model** giving the entanglement-vs-decoherence trade-off for a *specified* parameter set is
     contributor-friendly and directly useful to experimentalists. `[believed]`
  3. **Relation to collapse / semiclassical gravity.** How BMV interfaces with **Diósi–Penrose** gravitational
     decoherence and the Schrödinger–Newton (semiclassical) equation — what a **null** result would rule out — is a
     sharp conceptual target. `[believed]`
- **Net:** publishable if you deliver **(a)** a witness/interpretation theorem with **explicit assumptions**, or
  **(b)** a **quantitative** decoherence budget for a concrete configuration — *not* a restatement of the 2017 claim.

## Closest prior art (arXiv-verified this session)
| Ref | What it is | Status for this lane |
|---|---|---|
| **Bose et al., arXiv:1707.06050** (PRL 119, 240401, 2017) `[verified]` | The spin-entanglement-witness protocol; interferometer scheme; spin-correlation witness; off-diagonal field-mode claim | **The protocol.** Do not restate — extend witness/noise |
| **Marletto–Vedral, arXiv:1707.06036** (PRL 119, 240402, 2017) `[verified]` | Dynamics-independent proof: any mediator of entanglement must be quantum | **The principle.** Sharpen its assumptions, don't re-prove |

**Context anchors I did NOT re-open this session (leads to verify before citing):**
- Addazi et al., "Quantum gravity phenomenology at the dawn of the multi-messenger era," arXiv:2111.05659 — broad
  phenomenology review; **verified in `../landscape.QGR.md §8`**, not re-opened here → treat as `[established via parent]`.
- Danielson–Satishchandran–Wald, black-hole-induced decoherence of superpositions — `[unverified]`.
- Christodoulou–Rovelli and follow-ups on the operational meaning / LOCC framing of BMV — `[unverified]`.
- Diósi–Penrose gravitational decoherence; Schrödinger–Newton semiclassical dynamics — `[established]` concept, specific papers `[unverified]`.
> Open and read each before using it to support a verdict (citation-integrity rule).

## Candidate contribution / analytic cores (survive the prior art)
1. **Assumption-explicit witness theorem.** State a minimal set of premises (locality, no-signalling, form of the
   gravitational interaction) and derive **exactly which class of "classical gravity" models** a positive BMV result
   excludes — and which it does **not**. Package as a clean lemma + worked example. **← highest conceptual value.** `[believed open]`
2. **Quantitative decoherence budget for one concrete geometry.** Fix masses, separation, superposition size, and
   coherence time; build a **Lindblad / master-equation** model including the dominant noise channels; output the
   **entanglement (e.g., concurrence/negativity) vs. decoherence** curve and the parameter window where the witness
   survives. **← most directly useful, cleanly bounded.** `[believed]`
3. **BMV vs. collapse/semiclassical models.** Compute the BMV signal *and* the Schrödinger–Newton / Diósi–Penrose
   prediction for the same configuration, and state what a **null** result rules out. Sharp, conceptual, higher
   literature-mastery bar. `[guess]`

## Tractability note
- **Pure theory, laptop-only.** Cores #1–#3 are open-quantum-systems + low-energy-gravity: two-qubit density matrices,
  Lindblad evolution, concurrence/negativity — all trivially numerically simulable (`QuTiP`) and largely analytic. `[believed]`
- No lab, no cluster, no proprietary data → matches `../landscape.QGR.md §6` item 3 exactly. `[established]`
- Reproduce-first discipline: reproduce the Bose et al. entangling-phase estimate before adding any noise channel or
  tightening any assumption — that reproduction is the credential.

## Open verification debts (before committing)
- **Full-read both 2017 PRLs' derivations** (not just abstracts) to pin the *exact* assumptions each makes — your
  theorem's novelty lives in the gap between their stated and unstated premises. `[debt]`
- **Survey 2020–2026 BMV-theory literature** (witness variants, LOCC/operational critiques, decoherence budgets) to
  confirm your specific increment is not already published — this is an active area and may have moved. `[debt]`
- For core #3, **open** the Diósi–Penrose and Schrödinger–Newton primary sources before comparing numbers. `[debt]`
- Note the patent caveat in `../landscape.QGR.md §9`: pure BMV *theory* is not patent-relevant, but any novel
  **quantum-sensing hardware** idea would be — consult an attorney before disclosure in that narrow case. `[established]`

## Cross-references
- Parent map & framing: `../landscape.QGR.md` §3.4 (BMV live wire), §6 item 3 (solo, no-lab), §5 (UCL–Bose, Vienna–Aspelmeyer/Brukner, Oppenheim postquantum), §8 (verified anchors).
- Sibling lanes: `../amplitudes-double-copy/SCOPING.md`, `../it-from-qubit/SCOPING.md`, `../spin-foam-numerics/SCOPING.md`.
