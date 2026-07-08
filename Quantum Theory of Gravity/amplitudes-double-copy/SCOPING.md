# Lane: Scattering amplitudes / on-shell methods / the double copy

> Scoped sub-problem inside the **"gravity = gauge²"** live wire of `../landscape.QGR.md` (§3.3, §4 row "GW × amplitudes").
> Structure mirrors `../../Black Hole/induction/holographic-complexity/SCOPING.md`.
> Prior-art anchors arXiv-verified this session (2026-07-08). Honesty tags follow `../landscape.QGR.md`:
> `[verified]` = I opened the source; `[established]` = textbook/very-widely-known; `[unverified]` = plausible lead, not opened.

## One-line idea
Take **one concrete gravitational observable** — the **classical double copy of a specific stationary metric**,
or a **low-order Post-Minkowskian (PM) scattering observable** (scattering angle / impulse) — and either (a) fill a
narrow gap in the *classical* double-copy dictionary, or (b) reproduce-then-extend a known PM result with a cleaner
derivation. The double copy is the **engine** (it makes gravity computations tractable); a single **well-posed, checkable
observable** is the deliverable. **Not** "solve the UV completion of gravity."

## What the double copy actually is (plain language, then the guts)
- **Plain:** graviton scattering amplitudes can be written as the **"square" of gauge-theory (gluon) amplitudes**.
  You compute the easy gauge-theory object twice and glue them, instead of wrestling with the vastly messier
  gravity Feynman rules. `[established]`
- **The mechanism (BCJ):** Bern–Carrasco–Johansson found that gauge-theory amplitudes can be arranged so their
  **kinematic numerators obey the same Jacobi identities as the color factors** ("color–kinematics duality").
  Swap color factors → kinematic numerators and you get gravity. This also re-derives/extends the **KLT relations**
  (Kawai–Lewellen–Tye, gravity-tree = sum of products of gauge trees). Anchor: **Bern, Carrasco, Johansson,
  "New Relations for Gauge-Theory Amplitudes," arXiv:0805.3993**, Phys. Rev. D 78, 085011 (2008) — the paper
  introduces the kinematic Jacobi identity, new color-ordered partial-amplitude relations, and reorganizes gravity
  trees "diagram by diagram," giving new insight into KLT and the UV behavior of gravity. `[verified]`
- **Two flavors:**
  - **Quantum / amplitude double copy** — loop-level graviton amplitudes, UV divergences of (super)gravity.
  - **Classical double copy** — exact classical solutions (metrics) built from gauge solutions:
    **Kerr–Schild** double copy (a gauge field ↔ a metric written in Kerr–Schild form) and the
    **Weyl / self-dual** double copy. Feeds directly into gravitational-wave binary dynamics via the **PM expansion**
    (perturbation in Newton's G, not in velocity). `[established]`
- **Scope of the field today:** the umbrella review **Adamo, Carrasco, Carrillo-González, Chiodaroli, Elvang,
  Johansson, O'Connell, Roiban, Schlotterer, "Snowmass White Paper: the Double Copy and its Applications,"
  arXiv:2204.06547** (2022) explicitly frames the double copy as "a map between scattering amplitudes in a broad
  variety of field and string theories," with active fronts in string theory, particle physics, **astrophysics** and
  cosmology. `[verified]`

## Prior-art verdict: **CROWDED & FAST-MOVING — solo value is in a NARROW, well-posed gap, not the headline**
- **Be honest:** this is one of the hottest corners of formal + phenomenological high-energy theory. Large,
  well-funded groups (see `../landscape.QGR.md §5`: Plefka/Berlin, Edinburgh, UCLA-Bern, Uppsala-Johansson, IAS,
  QMUL) push **state-of-the-art PM loop orders** (4PM and beyond) with heavy symbolic-computation machinery
  (`FORM`, IBP reduction, differential equations for master integrals). A solo contributor **will not** beat them at
  raw loop order. `[established]`
- **Where a solo person realistically adds value** (echoing `../landscape.QGR.md`'s realistic-expectations framing):
  1. **Pedagogical / dictionary-completing notes** — a clean, fully-worked classical double copy of a *specific*
     solution not yet in the literature, or a transparent re-derivation that exposes an assumption. Low glamour,
     real citations. `[believed]`
  2. **Cross-checks & consistency** — independently reproduce a published low-PM observable by a *different* route
     (e.g., worldline vs. amplitude vs. classical-double-copy) and flag any discrepancy. High trust value. `[believed]`
  3. **Edge cases of the classical map** — where Kerr–Schild double copy *fails* or needs modification
     (non-vacuum sources, certain radiative or non-Kerr–Schild metrics). Sharp, bounded, publishable. `[guess]`
- **Net:** publishable **only** if the target is a specific observable/solution with **no existing clean treatment**,
  and the deliverable is a *verified* computation (reproduces a known limit) plus **one** new increment.

## Closest prior art (arXiv-verified this session)
| Ref | What it is | Status for this lane |
|---|---|---|
| **Bern–Carrasco–Johansson, arXiv:0805.3993** (PRD 78, 085011, 2008) `[verified]` | Founding color–kinematics (BCJ) duality; kinematic Jacobi identity; new KLT-type relations; gravity = gauge² at tree level, aimed at higher-loop gravity UV | **The mechanism.** Do not "rediscover" — build on it |
| **Adamo et al., "Snowmass White Paper: the Double Copy," arXiv:2204.06547** (2022) `[verified]` | 53-page community review mapping quantum, classical, and effective-field-theory applications incl. astrophysics/GW | **The map of what's already done** — read first to find the gap |

**Context anchors I did NOT re-open this session (treat as leads to verify before citing):**
- Monteiro–O'Connell–White, "Black holes and the double copy" (Kerr–Schild classical double copy) — `[unverified]`.
- Bern–Cheung–Roiban–Shen–Solon–Zeng, 3PM two-body Hamiltonian from amplitudes — `[unverified]`.
- Kosower–Maybee–O'Connell (KMOC) formalism for classical observables from amplitudes — `[unverified]`.
- N=8 supergravity multi-loop UV (Bern et al.) — `[unverified]`.
> These are well-known but must be opened and read before being cited for any specific claim (citation-integrity rule).

## Candidate contribution / analytic cores (survive the prior art)
1. **Classical double copy of a specified metric with a full consistency check.** Pick a stationary solution and
   work its Kerr–Schild (or Weyl) double copy end-to-end: identify the single/zeroth copy gauge field, verify the
   gauge field solves flat-space Maxwell, verify the metric solves Einstein, and document exactly where the map
   holds. **Deliverable:** a clean note filling a dictionary entry. **← safest, lowest-risk anchor.** `[believed open]`
2. **Independent reproduction of a low-PM observable (1PM/2PM scattering angle or impulse) by two routes.**
   Reproduce a published result via (i) the classical double copy / worldline and (ii) a textbook GR calculation,
   confirming agreement and packaging the comparison transparently. **Deliverable:** a verified cross-check + tutorial.
   High credibility-to-effort ratio. `[believed]`
3. **Failure-mode map of the Kerr–Schild double copy.** Characterize a family of sources/metrics where the naive
   single-copy is *not* a flat-space gauge solution, and state the minimal modification. Most novel of the three;
   **verify hardest** that the self-dual / Weyl double-copy literature hasn't already closed it. `[guess]`

## Tractability note
- **Symbolic-computation, no lab, no cluster** for cores #1–#2: `Mathematica`/`SymPy`/`FORM` on a laptop; Kerr–Schild
  algebra and 1–2PM observables are pen-and-paper-plus-CAS scale. This fits a QFT+GR background directly. `[believed]`
- Core #3 needs more literature mastery (self-dual formalism) before it is safe. `[guess]`
- Reproduce-first discipline (per `../landscape.QGR.md §6`): reproduce a *known* double-copy example before
  attempting any new increment — that reproduction is the credential.

## Open verification debts (before committing)
- **Read the Snowmass review (2204.06547) in full** to locate the *actual* current gap; the field moves fast and a
  "gap" may have closed in 2023–2026. `[debt]`
- **Open and read** Monteiro–O'Connell–White + at least one recent (2024–2026) classical-double-copy paper before
  claiming any metric's double copy is "new." `[debt]`
- For core #2, pin the exact PM order and reference whose number you reproduce — open that paper, don't cite from memory. `[debt]`
- Confirm no `[unverified]` context anchor above already contains your intended increment before writing it up. `[debt]`

## Cross-references
- Parent map & realistic-expectations framing: `../landscape.QGR.md` §2 (twistors/amplitudes row), §3.3, §4 (GW × amplitudes), §5 (Berlin/Edinburgh/UCLA/IAS/QMUL amplitude groups).
- Sibling lanes: `../it-from-qubit/SCOPING.md`, `../tabletop-qg/SCOPING.md`, `../spin-foam-numerics/SCOPING.md`.
