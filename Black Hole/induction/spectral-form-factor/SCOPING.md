# Lane: Spectral form factor — finite-N corrections to the ramp/plateau

> Scoping + prior-art for the **spectral-form-factor** trunk. See `../STRATEGY.md` for the
> shared barbell strategy. This is a **candidate additional trunk** — the barbell currently
> **locks holographic-complexity first**; this lane is held as a successor.
> Prior-art by researchAS (arXiv-verified, 2026-07-08).

## One-line idea
Use **symbolic regression (SR)** as a conjecture-engine on **spectral-form-factor (SFF) data** —
the `slope → dip → ramp → plateau` curve of `|Z(β+it)|² = Σ_{m,n} e^{-β(E_m+E_n)} e^{-i(E_m-E_n)t}`
— generated from **random-matrix ensembles** (GUE/GOE/GSE) and **SYK**, all laptop-trivial, to
discover the **finite-N corrections to the ramp slope, the dip time, and the plateau onset**. Then
**derive one timing correction analytically** (Paper B). ML is the engine; the derivation is the
credential.

## Two premise checks (do before committing)
1. **The universal ramp is proven — do NOT "rediscover" RMT universality.** For the classic
   ensembles the linear ramp `K(t) ∝ t` and the plateau `K → Z(2β)` at the Heisenberg time are
   textbook consequences of the sine-kernel two-level correlation. Cotler et al. (`1611.04650`)
   established the full slope-dip-ramp-plateau picture in SYK and its RMT origin. SR fitting "there
   is a linear ramp" = re-derivation. The open target is the **subleading, finite-N timing**.
2. **The leading ramp slope and plateau value are fixed.** The ramp slope is set by RMT symmetry
   class (β=1,2,4) and the plateau height by `Z(2β)`. What is **not** a clean closed form is the
   **finite-N rounding of the dip-to-ramp turnover and the ramp-to-plateau knee** for a given
   ensemble — the crossover shapes, not the asymptotes.

## Prior-art verdict: PARTIALLY-COVERED (novel pairing, PROVEN asymptotes, narrow real white-space)
- **Method × domain pairing = genuine WHITE-SPACE.** No paper applies symbolic regression to
  *conjecture a closed form for SFF crossover timings* from data. Targeted AI + arXiv search for
  `"symbolic regression" + "spectral form factor"` returns **no concrete SR paper**; the AI search
  offered a plausible-sounding but **unverifiable** ML-RMT reference (`arXiv:2009.06663`, not
  fetched → treated as `[unverified]`, NOT cited). `[believed; High on arXiv, Med globally]`
- **Asymptotic targets = PROVEN.** RMT ramp/plateau universality and the SYK slope-dip-ramp-plateau
  are established (`1611.04650`; semiclassical gravity ramp `1806.06840`; late-time analysis
  `1806.05316`). SR reproducing the ramp exponent or plateau value = re-derivation. `[known]`
- **Net:** publishable **only** if SR targets a quantity with **no established closed form** — the
  finite-N dip time `t_dip(N,β)`, the ramp-slope 1/N correction, or the rounding profile of the
  plateau knee — and the human-derived piece proves something **about that crossover.**

## Closest prior art (arXiv-verified)
**Proven / established core (what NOT to "rediscover"):**
- Cotler–Gur-Ari–Hanada–Polchinski–Saad–Shenker–Stanford–Streicher–Tezuka 2016 `1611.04650` —
  *"Black Holes and Random Matrices."* Establishes the full slope-dip-ramp-plateau SFF in SYK and
  its RMT origin. **The qualitative shape is fixed.** CROWDED.
  <https://arxiv.org/abs/1611.04650> `[verified]`
- Saad–Shenker–Stanford 2018 `1806.06840` — *"A semiclassical ramp in SYK and in gravity."*
  Derives the ramp from a `wormhole`/pair-of-trajectories saddle. ADJACENT (the gravity-side origin
  of the ramp; the analytic backdrop for a correction). <https://arxiv.org/abs/1806.06840>
  `[verified]`
- Liu 2018 `1806.05316` — *"Spectral form factors and late time quantum chaos."* Analytic treatment
  of the late-time SFF, ramp and plateau across ensembles. ADJACENT/supportive (there IS structured
  late-time behaviour to characterize). <https://arxiv.org/abs/1806.05316> `[verified]`

**Method precedent (cite as engine, NOT as novelty):**
- Udrescu–Tegmark 2020 `1905.11481` — AI Feynman symbolic regression.
  <https://arxiv.org/abs/1905.11481> `[verified]`
- Cranmer 2023 `2305.01582` — PySR / SymbolicRegression.jl.
  <https://arxiv.org/abs/2305.01582> `[verified]`
- Cranmer et al. 2020 `2006.11287` — *"Discovering Symbolic Models from Deep Learning."*
  <https://arxiv.org/abs/2006.11287> `[verified]`

## What's proven vs. open (the map)
| SFF feature | Status | Cite / note |
|-------------|--------|-------------|
| Existence of slope-dip-ramp-plateau | **PROVEN** | `1611.04650` — avoid as headline |
| Ramp slope ∝ symmetry class (β=1,2,4) | **PROVEN** (sine-kernel) | RMT universality — avoid |
| Plateau height = `Z(2β)` | **PROVEN** | Heisenberg-time saturation — avoid |
| Gravity/wormhole origin of ramp | **DERIVED** | `1806.06840` — analytic backdrop |
| **Finite-N dip time `t_dip(N,β)`** | **OPEN** (no clean closed form) | ← candidate core #1 |
| **1/N correction to ramp slope / onset** | **OPEN** | ← candidate core #2 |
| **Rounding profile of the plateau knee** | **OPEN** | ← candidate core #3 |

## Candidate analytic cores (survive the prior art)
1. **Closed-form dip time `t_dip(N,β)`.** The dip (slope↔ramp crossover) sits where the
   disconnected `|⟨Z⟩|²` decay meets the connected ramp. Its **N- and β-scaling as a closed
   function** is not a standard result for a specified ensemble. SR conjectures the form from
   laptop SFF curves; you derive the leading scaling by balancing the two analytic pieces.
   **← safest, highest-value anchor.** `[believed open]`
2. **1/N correction to the ramp onset/slope.** The leading ramp is universal; the **finite-N
   prefactor / onset offset** as a closed form is open. SR → conjecture `a + b/N + …` → prove the
   leading term from the connected two-level correlator at finite N. `[believed open]`
3. **Rounding profile of the ramp→plateau knee.** The plateau turns on near the Heisenberg time
   `t_H ∝ N`; the **shape of the rounding** (a smoothed step) as a closed function is
   under-characterized. Lowest novelty, **lowest risk**, self-contained from the sine-kernel. `[guess]`

## Tractability note (data is laptop-trivial)
- **RMT SFF:** sample a GUE/GOE/GSE matrix (dim `L = 2^n` up to `L ∼ 4000` trivially), diagonalize,
  form `K(t) = |Σ_n e^{-i E_n t}|²`, ensemble-average over a few hundred draws. Seconds per curve on
  a laptop; the full `slope-dip-ramp-plateau` is visible without any disorder-cluster.
- **SYK SFF:** exact diagonalization to `N ≈ 26–30` Majoranas gives clean ramps; a few hundred
  disorder realizations average out the fluctuations. Still a laptop job.
- The human-derived correction (#1) is bounded: it follows from **balancing the disconnected decay
  against the connected sine-kernel ramp** — standard RMT machinery, no new formalism. Clean "ML
  conjectures, human proves" story.

## Open verification debts (before committing)
- **No second index cross-check.** Empty-pairing claim rests on arXiv-abstract search + one AI web
  search. The AI search surfaced an **unverified** ML-RMT ID (`2009.06663`) that was **not fetched
  and is NOT cited.** Retry Semantic Scholar / INSPIRE-HEP full-text for
  `symbolic regression spectral form factor` and `finite N correction ramp SYK`. Confidence:
  **High on arXiv, Med globally.**
- ⚠️ **Hallucination watch.** Consistent with the `../holographic-complexity/` phantom-ID incident
  and the fabricated RTN title in this same sweep (see `../random-tensor-networks/SCOPING.md`),
  treat every un-fetched ID as `[unverified]`.
- Full-read `1806.05316` and `1611.04650` §on late-time behaviour to confirm the finite-N dip-time
  closed form (#1) is **not** already written down.
