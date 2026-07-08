# Lane: SYK chaos / scrambling — fine structure of the chaos bound

> Scoping + prior-art for the **syk-chaos-scrambling** trunk. See `../STRATEGY.md` for the
> shared barbell strategy. This is a **candidate additional trunk** — the barbell currently
> **locks holographic-complexity first**; this lane is held as a higher-ceiling successor.
> Prior-art by researchAS (arXiv-verified, 2026-07-08).

## One-line idea
Use **symbolic regression (SR)** as a conjecture-engine on **OTOC / Lyapunov-exponent data**
(out-of-time-order correlator = the standard diagnostic of quantum chaos) from the **SYK model**
or **random-circuit scramblers** — all laptop-trivial — to discover the **fine structure of the
chaos bound**: the finite-N / finite-q corrections to the Maldacena–Shenker–Stanford (MSS) result
`λ_L ≤ 2πk_BT/ℏ`. Then **derive one correction analytically** (Paper B). ML is the engine; the
derivation is the credential.

## Two premise checks (do before committing)
1. **The bound itself is proven — do NOT try to "rediscover" it.** MSS (`1503.01409`) give a
   precise argument that the OTOC growth rate obeys `λ_L ≤ 2πT`. SR fitting "there is a linear-in-T
   ceiling" would re-derive a proven theorem → **not publishable as discovery.** The open target is
   the **approach to the bound at finite N and finite q**, not the bound.
2. **Large-q SYK is solved in closed form.** Maldacena–Stanford (`1604.07818`) solve the large-q
   SYK Schwinger–Dyson equations and give closed forms for the two-point function and the Lyapunov
   exponent, including the explicit crossover `λ_L → 2πT` as coupling→∞. So "λ_L(T) for large-q SYK"
   is **known**. The white-space is the **1/q and 1/N structure of the deviation `2πT − λ_L`.**

## Prior-art verdict: PARTIALLY-COVERED (novel pairing, PROVEN headline, narrow real white-space)
- **Method × domain pairing = genuine WHITE-SPACE.** No paper applies symbolic regression to
  *conjecture a law for the chaos-bound deviation* from OTOC/Lyapunov data. Targeted AI + arXiv
  search for `"symbolic regression" + OTOC / "chaos bound" / Lyapunov` returns method-adjacent ML
  work (ML *estimates* Lyapunov exponents from time series, e.g. `1609.01707` studies the OTOC
  growth rate vs. classical λ) but **no SR-conjectures-a-closed-form paper.** `[believed; High on
  arXiv, Med globally — no second index cross-check]`
- **Headline targets = PROVEN.** The bound (`1503.01409`) and the large-q λ_L(T) crossover
  (`1604.07818`) are closed form. The Schwarzian/soft-mode effective action that fixes the maximal
  chaos of near-extremal SYK is also derived (Kitaev–Suh `1711.08467`). SR reproducing any of these
  = re-derivation, not discovery. `[known]`
- **Net:** publishable **only** if SR targets a quantity with **no established closed form** — the
  subleading finite-N / finite-q correction to λ_L, or the finite-N shape of the OTOC's early-growth
  onset — and the human-derived piece proves something **about that correction.**

## Closest prior art (arXiv-verified)
**Proven core (what NOT to "rediscover"):**
- Maldacena–Shenker–Stanford 2015 `1503.01409` — *"A bound on chaos."* Conjectures + argues
  `λ_L ≤ 2πk_BT/ℏ` via OTOC analyticity. **The ceiling is proven.** CROWDED.
  <https://arxiv.org/abs/1503.01409> `[verified]`
- Maldacena–Stanford 2016 `1604.07818` — *"Comments on the Sachdev-Ye-Kitaev model."* Solves
  large-q SYK; closed-form λ_L(T) and the maximal-chaos limit. **Large-q is solved.** CROWDED.
  <https://arxiv.org/abs/1604.07818> `[verified]`
- Kitaev–Suh 2017 `1711.08467` — *"The soft mode in the SYK model and its gravity dual."*
  Schwarzian effective action; why near-extremal SYK saturates the bound. ADJACENT (the analytic
  toolkit for a finite-coupling correction). <https://arxiv.org/abs/1711.08467> `[verified]`

**Conceptual / method-adjacent (respectable, not pointed here):**
- Rozenbaum–Ganeshan–Galitski 2016 `1609.01707` — *"Lyapunov Exponent and OTOC's Growth Rate in a
  Chaotic System."* Relates the OTOC growth rate to the classical Lyapunov exponent; a diagnostic
  study, **not** SR / conjecture-generation. <https://arxiv.org/abs/1609.01707> `[verified]`

**Method precedent (cite as engine, NOT as novelty):**
- Udrescu–Tegmark 2020 `1905.11481` — AI Feynman symbolic regression.
  <https://arxiv.org/abs/1905.11481> `[verified]`
- Cranmer 2023 `2305.01582` — PySR / SymbolicRegression.jl.
  <https://arxiv.org/abs/2305.01582> `[verified]`
- Cranmer et al. 2020 `2006.11287` — *"Discovering Symbolic Models from Deep Learning."*
  <https://arxiv.org/abs/2006.11287> `[verified]`

## Candidate analytic cores (survive the prior art)
1. **Finite-coupling / finite-q correction to the bound-deviation `Δ(T) = 2πT − λ_L`.** Large-q
   gives the leading behaviour (`1604.07818`); the **next-order 1/q term as a closed function of
   (βJ, q)** for a specified SYK ensemble is not an established closed form. SR conjectures the
   functional form from laptop OTOC data; you derive the leading correction from the large-q
   Schwinger–Dyson expansion. **← safest, highest-value anchor.** `[believed open]`
2. **Finite-N onset law of the OTOC.** The early-time OTOC has an `N`-suppressed seed
   (`∼ 1/N` before exponential growth) and a scrambling time `t_* ∼ (β/2π) log N`. The **closed-form
   N-dependence of the onset amplitude / effective start-time offset** for an explicit ensemble is
   open. SR → conjecture a `log N + const` law → prove the constant. `[believed open]`
3. **Random-circuit "butterfly velocity vs. bound" timing law.** For a concrete random-circuit
   scrambler (Clifford-augmented / brickwork), a closed-form relation between the OTOC front
   steepness and an effective temperature. Most novel, but **verify harder** that operator-growth /
   Lieb–Robinson literature doesn't already fix it. `[guess]`

## Tractability note (data is laptop-trivial)
- **SYK OTOCs:** exact diagonalization of a single Majorana-SYK Hamiltonian is trivial to `N ≈ 26–30`
  Majoranas (Hilbert dim `2^{N/2}`); large-q SYK reduces to a **single 1-D integro-differential
  Schwinger–Dyson equation** solved in milliseconds — no ED at all. Sweeping `(βJ, q, N)` to build
  an SR dataset of `λ_L` values is a laptop afternoon.
- **Random-circuit scramblers:** Clifford/stabilizer OTOCs are polynomial-time (Gottesman–Knill),
  so butterfly fronts for hundreds of qubits cost seconds. Non-Clifford small-n cases fill in the
  amplitude data.
- The human-derived correction (#1) is bounded and provable with the **large-q Schwinger–Dyson
  expansion + Schwarzian perturbation theory** (`1711.08467`) — a clean "ML conjectures, human
  proves" story aimed where the proof adds knowledge.

## Open verification debts (before committing)
- **No second index cross-check.** Empty-pairing claim rests on arXiv-abstract search + one AI web
  search; the AI search *asserted* SR×OTOC "is rare" but cited no concrete SR paper. Retry
  Semantic Scholar / INSPIRE-HEP full-text for `symbolic regression Lyapunov exponent SYK` and
  `chaos bound finite N correction`. Confidence: **High on arXiv, Med globally.**
- ⚠️ **Hallucination watch.** As in the holographic-complexity lane (phantom `2106.12587`), the
  AI web search in this sweep produced at least one **fabricated title→ID mapping** for a *different*
  lane (see `../random-tensor-networks/SCOPING.md`). Treat any un-fetched ID as `[unverified]`.
- Full-read `1604.07818` §on the 1/q expansion to confirm the next-order deviation is *not* already
  written down, and `1711.08467` to confirm the Schwarzian correction to λ_L is left implicit.
- For core #3, search operator-growth / Lieb–Robinson literature for an existing butterfly-timing
  closed form before claiming novelty.
