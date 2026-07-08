# Lane: Page-curve / entanglement-entropy corrections

> Scoping + prior-art for the **page-curve-corrections** trunk. See `../STRATEGY.md` for the
> shared barbell strategy. Prior-art by researchAS (arXiv-verified, 2026-06-21).

## One-line idea
Use **symbolic regression** as a conjecture-engine on cheap numerical data to find the
**functional form of subleading / finite-size corrections** to entanglement entropy — then
**derive a piece analytically** (Paper B). ML is the engine; the derivation is the credential.

## Prior-art verdict: PARTIALLY-COVERED (CROWDED on the easy target, WHITE-SPACE on the pairing)
Three things are simultaneously true:
1. **Unconstrained random-pure-state Page corrections are SOLVED in closed form.** Page's
   average formula is *exact* (not leading-order); Sen proved it; the *variance* is also known
   (Vivo–Pato–Oshanin; Wei, Tsallis variance). → A referee will reject "ML rediscovers Page
   corrections." **This sub-lane is dead as a discovery.** `[known]`
2. **The method "ML/SR conjectures → human proves" is already an established, branded paradigm**
   in hep-th/math (string landscape, knot/braid invariants, "Rigor with ML"). → Cannot claim the
   *loop* as novel. `[known]`
3. **The specific pairing (SR ⨯ entanglement-entropy/Page/SYK corrections) is literally empty**
   in the literature. `"symbolic regression"+"entanglement entropy"` = **0** abstracts;
   `"machine learning"+"Page curve"` = **0**. → White-space exists, but is fragile: empty partly
   *because* the easy version is solved and the hard version resists closed forms. `[verified zero-hits]`

**Defensible position:** anchor the analytic core in **constrained ensembles** or **finite-N SYK**,
position SR honestly as a conjecture-generator (cite Carifio–Halverson 1707.00655, the
factorization-surface paper 2404.10910, Davies-Nature 2021), NOT as the novelty itself.

## Closest prior art (arXiv-verified unless flagged)
**Page corrections (the solved territory — avoid as headline):**
- Page 1993 `gr-qc/9305007` — exact average subsystem entropy (leading + all subleading). CROWDED.
- Sen 1996 `hep-th/9601132` — *proved* Page's conjecture. CROWDED.
- Wei 2018 `1807.02212` — exact variance (Tsallis); independent proof of vN-entropy variance. CROWDED.
- Bianchi–Donà–Kumar 2024 `2405.00597` — exact avg+var for random states with **fixed non-abelian
  charge** (SU(2)); new subsystem-exchange asymmetry. **ADJACENT / active frontier ← the live opening.**

**SYK finite-N entanglement (the high-upside opening):**
- Huang–Gu 2017 `1709.09160` — leading volume-law coefficient from density of states. ADJACENT.
- Huang–Tan–Yao 2024 `2409.07043` — *proves* finite deviation from maximal entanglement exists.
  ADJACENT/supportive (there IS a non-trivial correction to characterize).
- P. Zhang review 2022 `2203.01513` — map of SYK entanglement methods.
- ⚠️ You–Ludwig–Xu `1602.06964` (cited in my brief) is about **level statistics, NOT entanglement
  corrections** — do not mis-cite. Use Huang–Gu / Liu–Chen–Balents / Huang–Tan–Yao instead.

**Islands / replica wormholes (context — already predict some subleading corrections):**
- Penington 2019 `1905.08255`; AHMST 2019 `1911.12333`; PSSY `1911.11977` `[not directly fetched]`.
  ⚠️ Don't frame an ML-found correction as new if it coincides with a known wormhole prediction.

**Method precedent (cite, don't claim as novelty):**
- Carifio–Halverson 2017 `1707.00655` ("conjecture generation"); Lisitsa 2023 `2307.12185`
  (braid invariants); Halverson 2024 `2402.13321` ("Rigor with ML"); Aggarwal 2024 `2404.10910`
  (**closest analog** — SR finds closed-form factorization surface, incl. unknown regimes).

## Candidate analytic cores (survive the prior art)
1. **Finite-N (1/N) correction to the SYK eigenstate-entanglement coefficient** — leading term known
   (Huang–Gu), finite deviation proven (Huang–Tan–Yao), but closed-form 1/N correction vs (energy
   density, subsystem fraction) is **open**. Anchor: G–Σ action Gaussian fluctuations. **High upside.**
2. **Rényi-index `q` dependence of the subleading term in charge-constrained random states** (the
   Bianchi–Donà–Kumar direction); full q-analytic structure for non-abelian constraints incomplete.
3. **Closed-form for the finite-`d` smoothed Page transition shape** (rounding of the f=1/2 kink) —
   lowest novelty, **lowest risk**, fully self-contained from Page's exact sum.

## Model selection (tractability ÷ openness)
| Model | Solo tractability | Openness | Role |
|-------|------------------|----------|------|
| Random pure states + conserved charge | **Very high** | Moderate (constrained) | **Provable core / safe Paper B** (#2,#3) |
| SYK finite-N | Moderate (needs G–Σ; ED to N≈32) | **High** | **High-upside discovery** (#1) |
| Haar / general RMT | High | Low (solved) | Validation ground only |

**researchAS recommendation:** pair a **charge-constrained random-state theorem** (provable solo,
rigor) with a **SYK finite-N 1/N conjecture** (ambition) — gives a referee both rigor and reach.

## Open verification debts (before committing)
- Run an **INSPIRE-HEP** full-text search `entanglement entropy SYK finite N correction` + a Google
  Scholar pass `symbolic regression entanglement entropy` (arXiv-abstract search only so far).
- Fetch the 5 unverified IDs: PSSY `1911.11977`, Liu–Chen–Balents (correct ID needed — NOT
  `1709.07803`), Davies-Nature 2021, AI-Feynman `1905.11481`, PySR `2305.01582`.
- Core verdict confidence: **Med-High**; openness of sub-question #1: **Med** (pending INSPIRE pass).
