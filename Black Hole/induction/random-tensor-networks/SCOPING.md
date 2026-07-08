# Lane: Random tensor networks — corrections to Ryu–Takayanagi / min-cut

> Scoping + prior-art for the **random-tensor-networks** trunk. See `../STRATEGY.md` for the
> shared barbell strategy. This is a **candidate additional trunk** — the barbell currently
> **locks holographic-complexity first**; this lane is held as a successor.
> Prior-art by researchAS (arXiv-verified, 2026-07-08).

## One-line idea
Use **symbolic regression (SR)** as a conjecture-engine on **entanglement-entropy data** from
**random tensor networks (RTNs)** — the Hayden–Nezami–Qi–Thomas–Walter–Yang toy model of holography
— all laptop-trivial to sample, to discover the **corrections to the Ryu–Takayanagi (RT) / min-cut
entanglement law**: the fluctuations, bond-dimension (1/D) corrections, and Rényi-index dependence
around the leading `S = (min-cut) · log D`. Then **derive one correction analytically** (Paper B).
ML is the engine; the derivation is the credential.

## Two premise checks (do before committing)
1. **The leading law is proven — do NOT "rediscover" min-cut = RT.** HNQTWY (`1601.01694`) prove
   that a large-bond-dimension RTN reproduces the RT formula: the entanglement entropy equals the
   minimal cut through the network times `log D`, the discrete analog of the minimal-surface area.
   SR fitting `S ∝ min-cut` = re-derivation of a proven theorem. The open target is the **subleading
   structure around the min-cut**, not the min-cut.
2. **RT itself (the continuum statement) is derived.** Ryu–Takayanagi (`hep-th/0603001`) derive
   `S = Area(γ)/4G_N` holographically. RTNs are the *toy* where corrections are calculable; the
   corrections — not the leading area law — are the white-space.

## Prior-art verdict: PARTIALLY-COVERED (novel pairing, PROVEN headline, narrow real white-space)
- **Method × domain pairing = genuine WHITE-SPACE.** No paper applies symbolic regression to
  *conjecture a closed form for RTN entanglement corrections* from data. Targeted AI + arXiv search
  for `"symbolic regression" + "tensor network" / "Ryu-Takayanagi"` returned **one confident hit
  that is FABRICATED** (see the hallucination note below) and otherwise only generic ML-for-physics
  commentary. **The SR × RTN-entropy pairing is empty.** `[believed; High on arXiv, Med globally]`
- **Headline targets = PROVEN.** The min-cut = RT correspondence (`1601.01694`), the continuum RT
  formula (`hep-th/0603001`), and the RTN entanglement-transition phenomenology
  (Vasseur–Potter–You–Ludwig `1807.07082`) are established. SR reproducing "entropy = min-cut" =
  re-derivation. `[known]`
- **Net:** publishable **only** if SR targets a quantity with **no established closed form** — the
  entropy fluctuation `Var(S)` vs. geometry, the 1/D correction to the coefficient, or the
  Rényi-index `n` dependence away from the min-cut regime — and the human-derived piece proves
  something **about that correction.**

## ⚠️ Hallucination incident caught in THIS sweep (do not repeat the `2106.12587` mistake)
The AI web search asserted a paper **"Machine-Learning the Ryu-Takayanagi Formula in Random Tensor
Networks", arXiv:2007.12446**, and even echoed a matching sentence. **Fetching `2007.12446` returns
a completely different paper — *"Transferred Discrepancy: Quantifying the Difference Between
Representations."*** The title→ID mapping was **fabricated by the search engine.** It is **NOT cited
here.** This mirrors the phantom `2106.12587` incident in `../holographic-complexity/SCOPING.md`:
**tag every un-fetched ID `[unverified]` and never cite a title you have not opened.**

## Closest prior art (arXiv-verified)
**Proven core (what NOT to "rediscover"):**
- Hayden–Nezami–Qi–Thomas–Walter–Yang 2016 `1601.01694` — *"Holographic duality from random tensor
  networks."* Proves large-D RTNs realize RT (entropy = min-cut · log D); also gives Rényi entropies
  and the leading fluctuation structure via a statistical (Ising-like) mapping. CROWDED — **the core
  to build ON, not to rediscover.** <https://arxiv.org/abs/1601.01694> `[verified]`
- Ryu–Takayanagi 2006 `hep-th/0603001` — *"Holographic Derivation of Entanglement Entropy from
  AdS/CFT."* The continuum area law. CROWDED (context). <https://arxiv.org/abs/hep-th/0603001>
  `[verified]`

**Conceptual / active-frontier backdrop:**
- Vasseur–Potter–You–Ludwig 2018 `1807.07082` — *"Entanglement Transitions from Holographic Random
  Tensor Networks."* Maps RTN Rényi entropies to a classical spin model; entanglement phase
  transitions. **ADJACENT / active frontier ← where a correction law would live.**
  <https://arxiv.org/abs/1807.07082> `[verified]`
- Yoshida–Kitaev 2017 `1710.03363` — *"Efficient decoding for the Hayden–Preskill protocol."*
  Scrambling / decoding context for random unitaries feeding RTNs. ADJACENT (background, not target).
  <https://arxiv.org/abs/1710.03363> `[verified]`

**Method precedent (cite as engine, NOT as novelty):**
- Udrescu–Tegmark 2020 `1905.11481` — AI Feynman symbolic regression.
  <https://arxiv.org/abs/1905.11481> `[verified]`
- Cranmer 2023 `2305.01582` — PySR / SymbolicRegression.jl.
  <https://arxiv.org/abs/2305.01582> `[verified]`
- Cranmer et al. 2020 `2006.11287` — *"Discovering Symbolic Models from Deep Learning."*
  <https://arxiv.org/abs/2006.11287> `[verified]`

## What's proven vs. open (the map)
| RTN entanglement feature | Status | Cite / note |
|--------------------------|--------|-------------|
| Leading `S = min-cut · log D` (RT) | **PROVEN** | `1601.01694` — avoid as headline |
| Rényi entropies via Ising/spin mapping | **DERIVED** (leading) | `1601.01694`, `1807.07082` |
| Existence of entanglement transitions | **ESTABLISHED** | `1807.07082` — backdrop |
| **`Var(S)` vs. geometry (near-degenerate cuts)** | **OPEN** (no clean closed form) | ← core #1 |
| **1/D correction to the entropy coefficient** | **OPEN** | ← core #2 |
| **Rényi-index `n` law away from min-cut regime** | **OPEN / incomplete** | ← core #3 |

## Candidate analytic cores (survive the prior art)
1. **Closed-form entropy fluctuation `Var(S)` when two cuts are near-degenerate.** RT gives the
   *mean*; when the minimal and next-minimal cuts are close, `S` fluctuates and the **variance as a
   closed function of the cut-degeneracy gap and D** is not standard. SR conjectures the form from
   laptop RTN samples; you derive it from the spin-model free-energy near its transition
   (`1807.07082`). **← safest, highest-value anchor.** `[believed open]`
2. **1/D correction to the entropy coefficient.** Leading is `log D · (min-cut)`; the **finite-D
   subleading term** as a closed function of graph geometry is open. SR → conjecture `c₀ + c₁/D + …`
   → prove the leading correction from the RTN moment expansion. `[believed open]`
3. **Rényi-index `n` dependence in the crossover regime.** Away from the clean min-cut limit, the
   `n`-dependence of `S_n` interpolates between spin-model phases; a **closed interpolation law** is
   incomplete. Higher upside, but **verify harder** against `1807.07082`'s spin-model results.
   `[guess]`

## Tractability note (data is laptop-trivial)
- **RTN sampling:** place a random tensor (Haar-random state) on each vertex of a small graph, wire
  bonds of dimension `D`, contract, and compute `S_A` for a region — a handful of small-tensor
  contractions. For entropies you can bypass full contraction via the **Rényi replica / random-state
  Ising mapping** (`1601.01694`, `1807.07082`), so entropies for hundreds of samples cost **seconds**
  on a laptop. Sweep graph geometry, `D`, and cut-degeneracy to build the SR dataset.
- The human-derived correction (#1) is bounded: it follows from the **RTN → classical spin-model
  free energy** near a domain-wall (cut) degeneracy — established machinery, no new formalism.
  Clean "ML conjectures, human proves" story aimed where the proof adds knowledge.

## Open verification debts (before committing)
- **No second index cross-check.** Empty-pairing claim rests on arXiv-abstract search + one AI web
  search (which **fabricated** a hit — see the hallucination note). Retry Semantic Scholar /
  INSPIRE-HEP full-text for `symbolic regression tensor network entanglement` and
  `random tensor network entropy fluctuation correction`. Confidence: **High on arXiv, Med globally.**
- Full-read `1601.01694` §on Rényi entropies + fluctuations and `1807.07082` §on the spin-model free
  energy to confirm cores #1/#3 are **not** already written down as closed forms.
- ⚠️ Reconfirm: `2007.12446` is *not* an RT/ML paper (verified this session). Never cite it.
