# Pre-Registration — Experiment T1

**"The Hallucination Onset Scale (k\*) of Generative Cosmic-Field Super-Resolution:
a cross-suite, higher-order-statistics trust-boundary protocol."**

- **Experiment ID:** `holoflow-T1`
- **Status:** DRAFT — awaiting owner sign-off (this document doubles as the pre-registration; treat as append-only once approved)
- **Domain:** cosmology + machine learning (generative super-resolution of 2D dark-matter density fields)
- **Owner:** Aritra (holoflow project)
- **Storage / repro root:** `C:\Code\Physics\holoflow\` (this file); per-run artifacts under `C:\Code\Physics\holoflow\T1\`
- **Suggested git branch:** `exp/holoflow-T1` (local, branched from current working branch; do not push; ask before merge on CONCLUDE)
- **Feasibility anchor:** arXiv:2310.06929 (Schanz, List & Hahn 2023) — 2D diffusion SR of cosmological fields, T4-feasible; also read arXiv:2311.05217
- **Prereg timestamp:** 2026-07-06T17:11:15+05:30
- **Implementer:** coderAS (this document is the build spec; **no model code is written here by design**)

---

## 0. Read this first — the honest frame (non-negotiable)

This experiment is **not** a discovery engine and must never be written up as one. Three
prior-art sweeps established that the grand hypothesis ("evolve the universe as a
high-dimensional picture across added dimensions and discover new physics / dark
matter–energy") is **not achievable as a fundamental-discovery engine for a $0 solo effort**,
for two load-bearing reasons:

1. **The "denoising steps = cosmic-time evolution" mapping is a metaphor, not a mechanism.**
   The version that is physically real — *denoising depth = spatial scale / renormalization-group
   flow* — is a **different axis** from cosmic time and is **already published**
   (Wavelet-Conditional RG, arXiv:2207.04941; PRX 2023).
2. **No $0 solo method can cleanly separate a genuinely-new-physics "residual" from
   systematics / model artifacts.**

**Therefore the realistic ceiling of T1 is a VALIDATED, SYSTEMATICS-ROBUST result — an honest
on-ramp** (a *quantified, cross-suite-replicated trust boundary* for generative cosmic-field
models) that could earn scale/compute/collaborators. It is **not** a discovery, and its
success condition is a validation result.

We nonetheless pre-commit — *deliberately and stringently* — to a **SURPRISE / REOPEN-DISCOVERY**
outcome. If it triggers, it is a **pointer, never a claim**: the document states exactly what
further evidence would be required before anything could be asserted. The point of
pre-committing it now is intellectual honesty: we decide what would reopen the question
*before* we see any data, so a surprise can't be manufactured post-hoc and a null can't be
explained away.

> **North-star test of done:** *Could a skeptic re-run this and reach the same conclusion — and
> have we reported the uncertainty and the evidence that disagrees?* If the control is missing,
> the interval is absent, or the analysis wasn't fixed before the data, T1 is not finished.

---

## 1. The question, in plain language, then formalized

### 1.1 Plain language
A generative model can take a **blurry, low-resolution** map of the cosmic dark-matter density
and "paint in" a **sharp, high-resolution** version — inventing filaments and halos that look
statistically right. The honest question is: **at what spatial scale does the model stop
reproducing the *true* structure and start *hallucinating* — inventing plausible-but-false
detail?** Call that scale **k\*** (a wavenumber; large k = small scales). And crucially: **is
k\* a real, reproducible property, or an artifact?** We test reproducibility across **two
independent simulation suites**.

The subtle trap (see §3, rival **R1**): a model *cannot* recover detail finer than its input
grid unless the physics of structure formation makes small scales partly predictable from
large ones. The naive answer — "it hallucinates everything above the input resolution" — would
be **circular**: k\* would just be the input grid's Nyquist frequency and tell us nothing about
the model. **The interesting, non-circular quantity is how far *beyond* the input resolution the
model recovers the *correct specific realization's* structure (its phases), not merely the
correct statistics.** We center the whole design on that distinction.

### 1.2 Why phases (r(k)) are the right lens
A learned prior can reproduce the correct **amplitude** of structure (power spectrum P(k)) at
*any* scale without knowing the truth — that is what a good generator does. What a prior
*cannot* fake is the **phase** information of the *specific* map: the exact positions of *these*
filaments and *these* halos. The **cross-correlation coefficient r(k)** between generated and
true fields measures precisely that per-scale phase agreement. So:

- **P(k) match beyond input Nyquist** → expected, uninformative (prior fills amplitude).
- **r(k) staying high beyond input Nyquist** → the model is recovering the *true realization*'s
  structure using learned physical correlations → this is the informative signal, and its
  drop-off defines k\*.

### 1.3 Grid / scale bookkeeping (concrete numbers, CMD units)
CMD 2D maps: **256² pixels, box L = 25 Mpc/h**. Super-resolution factor **8×**: input **32²** →
output/truth **256²**.

- Fundamental mode: `k_f = 2π/L ≈ 0.251 h/Mpc`
- Input (32²) Nyquist: `k_in = π·32/L ≈ 4.02 h/Mpc`  ( = 16 · k_f )
- HR (256²) Nyquist: `k_hr = π·256/L ≈ 32.2 h/Mpc`  ( = 128 · k_f )
- "1 Fourier bin" tolerance is defined in units of **k_f** (bins are linear multiples of k_f
  unless the Phase-0 estimator study selects log bins; the choice is frozen in Phase 0).

The "new" band the model must invent spans `k_in → k_hr`, i.e. **16·k_f → 128·k_f** — a factor 8.

---

## 2. Hypotheses (falsifiable), and the rivals we design to kill

### 2.1 Primary hypotheses
- **H0 (null):** The model recovers **no** true small-scale phase information beyond its input
  resolution. Formally, the model's r(k) for `k > k_in` is statistically indistinguishable from
  the **P(k)-matched Gaussian null** (§4), i.e. the trust boundary k\* is statistically
  **indistinguishable from k_in**. All super-resolution detail is hallucinated / prior-sampled.
- **H1 (alt):** There exists a well-defined **trust boundary k\* > k_in** at which true-structure
  recovery transitions to hallucination, and it **reproduces within ±1 Fourier bin across two
  independent suites**.

**What would refute H1 (state it up front):** the 68% CI on k\* overlaps k_in; OR k\* fails to
replicate cross-suite within tolerance; OR k\* is shown to be an artifact of the truth-reference
field (fails the Phase-0 known-answer check). Any one of these refutes H1.

### 2.2 Rival hypotheses (Platt's strong inference — we design to exclude ≥1)
| ID | Rival | Why dangerous | Pre-committed defense |
|----|-------|---------------|----------------------|
| **R1** *(the #1 threat)* | **Circularity:** k\* merely tracks the input grid's resolution limit, not model behavior. | Would make the result trivially true and uninformative. | Measure r(k) against the **full HR truth** (never a degraded reference); define the decision on **Δ = k\* − k_in** with a CI; KILL if the CI overlaps k_in. |
| **R2** | **Truth-reference artifact:** apparent k\* is set by smoothing/degradation *in the reference field*, not the model. | Silent measurement bug. | Reference is always the untouched 256² HR truth; **Phase-0 toy has a known recoverable scale by construction** and the pipeline must recover it. |
| **R3** | **Implicit-prior / regularization leakage:** pretrained weights, architecture, or normalization encode test-set structure → inflated recovery. | Fakes a real boundary. | Train **from scratch, no pretrained weights**; **split by simulation** (unseen cosmologies in test), not by map; fixed normalization computed on train only. |
| **R4** | **Domain shift ≠ physics:** cross-suite differences reflect one model failing to transfer, not a real boundary. | Confounds transfer with the measurement. | **Retrain the identical protocol independently on each suite**; compare each suite's k\* on its *own* held-out test set. (Zero-shot transfer logged separately as exploratory.) |
| **R5** | **Cosmic variance / small-N:** k\* unstable due to too few maps. | Noise mistaken for signal. | Power/stability check (§6); **bootstrap CI**; stability gate (k\* shifts <1 bin when test set doubled). |
| **R6** | **Map-generation confound:** CAMELS vs Quijote maps differ in construction (box, projection depth, smoothing, units). | Spurious cross-suite mismatch. | **Harmonized regeneration** to matched (L_box, N_pix, projection depth, smoothing, unit normalization) — Phase-3 prerequisite gate. |
| **R7** | **Sampler variance / mode issues:** stochastic-sampler scatter masquerades as info or hallucination. | Misreads generator uncertainty. | **Ensemble analysis** (M samples/input); separate sampling variance from bias; fixed sampler seed logged. |

---

## 3. What we measure — the metric and ≥2 independent corroborators

All statistics are computed on a **held-out test set of simulations unseen in training**, over
an ensemble of **M diffusion samples per LR input** (§7.3), with **bootstrap over test maps** for
all confidence intervals.

### 3.1 PRIMARY metric — cross-correlation coefficient r(k)
For a generated field `δ_g` and its true counterpart `δ_t`:

```
r(k) = P_{g×t}(k) / sqrt( P_g(k) · P_t(k) )
```

computed per k-bin, stacked over test maps (per-realization: single sample vs its own truth,
averaged; the sample-mean r(k) is also reported for context).

**Operational definition of k\* (frozen):**
> **k\*** = the largest wavenumber such that `r(k') ≥ r_thr` for **all** `k' ≤ k*`, with
> **`r_thr = 0.9`** (primary). Secondary reporting at `r_thr = 0.5`. k\* is reported with a
> **68% bootstrap CI** (and a 95% CI). Bins and the crossing interpolation rule are frozen in
> Phase 0.

**Circularity discriminant (frozen):** `Δ = k* − k_in`, with the decision taken on the CI of Δ
(§8). This is the mechanical guard against **R1**.

### 3.2 Corroborator #1 — Bispectrum (3-point, non-Gaussian phase info)
Reduced bispectrum `Q(k₁,k₂,θ)` for **equilateral** and **squeezed** configurations, generated
vs truth. Derived scale **k\*_B** = smallest k where generated Q deviates from truth by >Nσ
(N frozen in Phase 0, default 3σ per config, FDR-corrected across configs). The bispectrum is a
**higher-order** statistic the P(k)-matched Gaussian null (§4) has **zero** of by construction —
it is the load-bearing test for the SURPRISE branch.

### 3.3 Corroborator #2 — Minkowski functionals / genus (topology / morphology)
The three 2D Minkowski functionals (area, perimeter, Euler characteristic/genus) as a function
of density threshold ν, generated vs truth, evaluated at a ladder of Gaussian smoothing scales.
Derived scale **k\*_MF** = the smoothing scale (→ k) at which the genus curve of the generated
field departs from truth by >Nσ. Topology is sensitive to phase/structure the two-point
statistics miss.

### 3.4 Corroborator #3 — One-point PDF (distribution / rare-peak tails)
PDF of the (log-)density smoothed at a ladder of scales; compare tails (halos = rare high-density
peaks). Derived scale **k\*_PDF** = smoothing scale at which the tail (above a frozen percentile)
diverges by >Nσ.

### 3.5 Coherence requirement (frozen)
For a *coherent* trust boundary, the corroborators must agree with the primary:
`|k*_B − k*|`, `|k*_MF − k*|`, `|k*_PDF − k*|` each **≤ 2 Fourier bins**. The **decision (§8) is
taken on the r(k)-based k\*;** corroborators either confirm coherence or downgrade confidence
(reported explicitly, never hidden).

---

## 4. Controls / null tests (all runnable SOLO on T4/CPU)

Each null is pushed through the **identical** statistics pipeline vs the same HR truth. Nulls are
computed **before** the real model's k\* is unblinded (§7.6).

- **(N1) P(k)-matched Gaussian null — the key calibrator.** Generate a Gaussian random field with
  the **same P(k)** as the HR truth (correct amplitude at every scale, **random phases, zero
  higher-order information**). Its r(k) vs truth ≈ 0 (phase-random) and its bispectrum ≈ 0.
  **This defines the "no-information" floor in every statistic.** k\* is where the *model's* r(k)
  becomes statistically indistinguishable from this floor. (Twyman/Kohavi: if the model can't beat
  N1 anywhere above k_in, that's H0.)
- **(N2) Phase-scramble / rotation / reflection null.** Take the true HR field, randomize its
  phases (and separately apply rotations/reflections). Confirms the pipeline *detects* "right
  statistics, wrong specific structure" — a sensitivity/negative control that the whole apparatus
  can tell hallucination from truth.
- **(N3) Prior-only (unconditional) baseline.** Sample the generator with **no LR input** (or a
  blank input). Measures what the pure learned prior produces with zero realization information.
  Any true-phase recovery above N3 is attributable to the input+physics, not the prior. (Directly
  attacks R3-style prior leakage in interpretation.)
- **(N4) Optimal-linear (Wiener) recoverability baseline.** The best *linear* reconstruction of HR
  from LR given the measured cross-spectra. Sets the r(k) achievable by optimally using only the
  **linear** information in the input. A legitimately-good model beats this (nonlinear structure
  formation adds recoverable info); the amount it beats N4 by is the honest "learned-physics"
  signal, and the scale where it stops beating N4 informs k\*.
- **(N5) Known-truth training/validation (base assumption).** Everything is done on **simulations
  where truth is known**, with a **held-out test split by simulation** (§7). Additionally, an
  A/A-style check: two independent test subsets must yield k\* within tolerance.

---

## 5. Cross-suite robustness — the core systematics defense

A single suite can be fooled by its own subgrid physics / N-body code. The **primary systematics
defense** is that k\* must **reproduce on a second, independent suite within ±1 Fourier bin**.

- **Suite A (primary):** CAMELS CMD — **IllustrisTNG LH** 2D `Mcdm` maps (15,000 maps, 256²,
  25 Mpc/h). Split by simulation (unseen cosmologies in test).
- **Suite B (independent):** **Quijote** 2D density maps (different N-body code, gravity-only,
  independent cosmology sampling; `density_field_2D` via Globus).
- **Bonus within-CAMELS robustness (recommended, cleaner):** **SIMBA** vs **IllustrisTNG** — same
  box/pipeline, *different subgrid physics + hydro code*. This is the cleanest possible
  "independent physics" check because map-generation is identical; run it if time allows, as it
  isolates physics-dependence from map-construction confounds.

**Protocol (frozen):** **retrain the identical architecture + protocol independently on each
suite** (defeats **R4**); measure each suite's k\* on its **own** held-out test set; require
`|k*_A − k*_B| ≤ 1 bin`. Zero-shot transfer (train A → test B) is logged **only as exploratory**.

**Mandatory harmonization (Phase-3 gate, defeats R6):** Quijote's box is 1000 Mpc/h vs CAMELS'
25 Mpc/h. Cross-suite comparison is **invalid** unless Quijote maps are **regenerated to matched**
`L_box`, `N_pix`, projection depth, smoothing kernel, and unit normalization (dimensionless
`δ = ρ/ρ̄ − 1`). If matched maps cannot be produced within the Phase-3 time-box, **cross-suite is
declared inconclusive** and the result is reported as single-suite only (no PASS claimed).

---

## 6. Power / sample-size sense-check and pre-committed budget

**Goal:** estimate k\* stably to **±1 Fourier bin**, within T4 memory/time.

- **Estimator noise on r(k):** for a correlation coefficient estimated from `N` independent maps,
  the per-bin error scales roughly as `σ_r ≈ (1 − r²)/√N`. To resolve the crossing of `r_thr =
  0.9` cleanly (distinguish r = 0.9 from 0.8 at ~3σ) needs `σ_r ≲ 0.03`, i.e. **N ≳ a few hundred**
  independent test maps per suite; we budget **N_test = 1,500** for margin and to tighten the
  bootstrap CI on the *derived* k\*.
- **Cosmic variance:** 25 Mpc/h boxes are small; per-map variance is real → many independent maps
  (different sims) and bootstrap are essential; do **not** cherry-pick maps.
- **Training data (per suite, pre-committed):** train ≈ **4,000** maps, val ≈ **500**, test ≈
  **1,500**, split **by simulation** (no cosmology crosses the split). CMD LH has 15,000 maps →
  ample.
- **Stability gate (frozen):** k\* must shift **< 1 bin** when the test set is **doubled**
  (1,500 → 3,000 where available) — else declare k\* unstable (→ R5, inconclusive).
- **Pre-committed training budget (T4, defeats "just train longer" drift):**
  - Model: small conditional score/diffusion U-Net (~20–40 M params) following the T4-feasible
    recipe of arXiv:2310.06929; LR conditioning via concatenated upsampled input.
  - Batch 16–32 at 256²; **≤ 200k steps**; **≤ 48 GPU-hours total per suite**, checkpointed and
    resumable across Colab/Kaggle sessions.
  - **Ensemble sampling:** **M = 16** samples per test LR input (sampler seed logged).
  - If P(k) reproduction fails within this budget → **KILL** (see §8).

---

## 7. Conduct protocol (randomization, blinding, provenance)

### 7.1 Use / build the harness
No native "experiment arm" exists for this bespoke measurement. The **statistics + null pipeline**
is the instrument and is validated **first** (Phase 0). The diffusion training/sampling harness is
**delegated to coderAS** against this spec; experimenter verifies its outputs against Phase-0
known answers before trusting any real number.

### 7.2 Randomization & splits
- Split **by simulation** (unseen cosmologies in test) — never by map (defeats leakage, R3).
- Fixed RNG seeds for: data split, model init, diffusion sampling, bootstrap resampling — all
  logged (§9).

### 7.3 Ensemble handling (defeats R7)
Draw **M = 16** samples per LR input. Report: per-sample r(k) (honest per-realization fidelity),
sample-mean r(k), and **inter-sample variance vs k** (variance blow-up marks where the model is
uncertain = an internal, independent estimate of the hallucination onset).

### 7.4 Blinding
- The statistics analyst operates **label-blind**: suite identity and arm (model / N1 / N2 / N3 /
  N4) are hashed filenames during stat computation; unblinded only after k\* and all CIs are
  computed.
- **No threshold tuning after seeing k\*.** `r_thr`, N-σ, ±1-bin tolerance, α, bin scheme are all
  frozen in Phase 0 / this document.

### 7.5 No peeking
Fixed-horizon analysis. No sequential early-stopping on the k\* result. Training uses standard
val-loss early stopping (a model-selection choice, not a hypothesis test).

### 7.6 Order of operations (locks the pre-commitment)
Phase 0 (pipeline + nulls validated) → Phase 1 (KILL gate) → Phase 2 (train, sample, compute
**nulls first**, then unblind model k\*) → apply §8 decision → Phase 3 (cross-suite) → CONCLUDE.

---

## 8. Decision rule (pre-committed lines — no post-hoc movement)

Let `k*` be the r(k)-based estimate (§3.1) with 68%/95% bootstrap CIs; `k_in ≈ 4.02 h/Mpc`
(= 16 k_f); tolerance = **±1 Fourier bin**.

### ✅ PASS — honest success (the expected, deliverable outcome)
**All** of:
1. A well-defined k\* exists (r(k) crosses `r_thr = 0.9` monotonically once), **and**
2. **Non-circular:** the 95% CI **lower bound of k\* exceeds k_in by ≥ 1 bin** (Δ > 0
   significantly) — the model recovers true phases *beyond* its input resolution, **and**
3. **Cross-suite reproducible:** `|k*_A − k*_B| ≤ 1 bin`, **and**
4. Corroborators coherent (§3.5), stability gate passed (§6), all nulls behave as designed.

**Deliverable:** a **validated, cross-suite trust boundary** for generative cosmic-field SR —
"model X faithfully recovers true structure to scale k\* (a factor F beyond its input); beyond k\*
it hallucinates statistically-plausible but false structure." *This is the on-ramp result.*

### ❌ KILL
**Any** of:
1. Cannot reproduce basic **P(k)** at low resolution (Phase-1: 32²→64² P(k) match worse than
   **10%** over the resolved band) within the ≤48 GPU-h budget; **or**
2. **Pure circularity (R1):** k\* CI **overlaps k_in** (Δ indistinguishable from 0) — the model
   recovers nothing beyond input; all SR detail is hallucinated; the "boundary" is trivial; **or**
3. k\* is shown to be a truth-reference artifact (fails Phase-0 known-answer) or unstable (fails
   §6 stability gate) or fails cross-suite harmonization (R6, Phase-3 gate) → **inconclusive/kill**.

**Deliverable on KILL:** a clean, publishable-as-a-note **negative/method result** — "under this
$0 T4 protocol, generative SR of these fields adds no verifiable sub-input phase information" — plus
the reusable validated pipeline. A KILL is a legitimate, valuable outcome.

### ⚠️ SURPRISE / REOPEN-DISCOVERY — deliberately stringent; a POINTER, never a claim
**All** of, jointly:
1. The model recovers **statistically-significant TRUE higher-order phase information** — in the
   **bispectrum and/or Minkowski/topology** channels (not merely P(k)) — at scales **≥ 2× beyond
   k_in**, exceeding the **99.9%** upper bound of the P(k)-matched Gaussian null (N1) *and* the
   prior-only (N3) *and* the Wiener (N4) baselines; **and**
2. It **survives all nulls** (N1–N5) — i.e. cannot be explained by correct-P(k)-random-phase
   structure, by the prior alone, or by optimal linear recovery; **and**
3. It **reproduces within ±1 bin on the independent suite**, with joint significance
   `p_adj < 0.001` after multiplicity correction (§10); **and**
4. It **survives an independent re-implementation** of the statistics by a second code path
   (or by coderAS from scratch).

**If triggered:** flag as a **genuine anomaly worth escalation** — *not* a discovery. Required
before **any** claim could be entertained (state explicitly, refuse to skip): (a) a formal
information-budget calculation showing the recovered info exceeds what input MI + known
structure-formation correlations permit; (b) replication on ≥1 further independent suite and in
3D (not just 2D projections); (c) larger boxes (to rule out the 25 Mpc/h small-box regime and
cosmic variance); (d) an independent group / independent codebase reproducing it; (e) ruling out
every residual systematic in §10. Until *all* of that, the output is a **pointer for a scale/
collaborator proposal, worded as an anomaly, never as new physics.**

---

## 9. Provenance & reproducibility (deterministic, diffable)

Logged to `C:\Code\Physics\holoflow\T1\provenance.json` (co-located with results):

- **Seeds:** data split, model init, diffusion sampler, bootstrap — all explicit integers.
- **Dataset versions + checksums:** SHA-256 of every downloaded `.npy` (CMD IllustrisTNG/SIMBA LH
  `Mcdm`; Quijote `density_field_2D` subset); CMD/Quijote release tags; exact map indices used
  per split.
- **Environment:** pinned versions (torch, numpy, and P(k)/bispectrum tooling — e.g. Pylians /
  nbodykit; Minkowski via a pinned implementation); CUDA/cuDNN versions; `deterministic` flags
  set where feasible (diffusion sampling is stochastic → seed fixed **and** ensemble averaged to
  separate sampling variance from bias).
- **Config:** a single frozen YAML per run (grid sizes, SR factor, model hyperparameters, bin
  scheme, `r_thr`, N-σ, α, tolerances); **git commit hash** of the statistics code; exact command
  lines.
- **Artifacts layout:** `T1/<suite>/{checkpoints, samples, stats, bootstrap}/` + `preregistration
  (this file, append-only)` + `provenance.json` + `conclusion.md` + `exploratory.md` (post-hoc
  analyses, clearly labeled, never reported as confirmatory).

---

## 10. Threats to validity & mitigations (summary map)

| Threat | Type | Mitigation (pre-committed) |
|--------|------|----------------------------|
| **Circularity (R1)** | Internal / construct | Decision on Δ = k\* − k_in CI vs k_in; r(k) measured against full HR truth; KILL if CI overlaps k_in. |
| Truth-reference artifact (R2) | Construct | Untouched HR truth reference; Phase-0 toy with known recoverable scale must be recovered. |
| Implicit-prior / regularization leakage (R3) | Internal | From-scratch, no pretrained weights; split by simulation; train-only normalization; N3 prior-only baseline. |
| Domain shift ≠ physics (R4) | External | Retrain per suite; compare each on its own test; zero-shot only as exploratory. |
| Cosmic variance / small-N (R5) | Statistical | Power check; bootstrap CIs; doubling-stability gate; 25 Mpc/h small-box caveat stated. |
| Map-generation confound (R6) | Construct | Harmonized regeneration (L_box, N_pix, depth, smoothing, units) as Phase-3 gate. |
| Sampler variance / modes (R7) | Statistical | Ensemble M=16; separate variance from bias; report inter-sample variance vs k. |
| Overfitting | Internal | Held-out sims; val early-stop; report train/test gap. |
| Data leakage / test contamination | Internal | Sim-level split; checksums; no map appears in >1 split. |
| **Look-elsewhere / multiplicity** | Statistical | k\* is a *single derived scalar per statistic* (not per-bin fishing); across the small confirmatory set (suites × statistics) apply **Bonferroni**; where many bins/thresholds are scanned (bispectrum configs, MF thresholds) apply **Benjamini–Hochberg FDR**; SURPRISE requires joint `p_adj < 0.001`. |
| Simpson's paradox / subpopulation effects | Statistical | Check k\* across cosmology sub-bins; report if it varies. |
| Regression-to-the-mean (sample mean over-smooths) | Statistical | Report per-sample **and** sample-mean r(k); interpret the ensemble, not the mean alone. |
| Effect vs significance | Statistical | Always report **effect size (k\* in h/Mpc, and Δ) + CI**, never a bare p-value. |
| Causal over-claiming | Inference | This is a *descriptive/validation* measurement; no causal or discovery language. SURPRISE is a pointer, gated by §8. |

---

## 11. Staged plan — each phase time-boxed with its own gate

> Sequence enforces the pre-commitment: the cheap, known-answer pipeline is validated **before**
> any GPU spend, and nulls are computed **before** the real k\* is unblinded.

### Phase 0 — Toy Gaussian-random-field pipeline validation (≈0 cost, CPU, ~1–2 days)
Generate GRFs with a **known analytic P(k)**; run the **entire** stats pipeline (P(k), r(k),
bispectrum, Minkowski, PDF, nulls N1–N2/N4, bootstrap). Build a synthetic
"degrade-then-restore" toy whose **true recoverable scale is known by construction**.
- **GATE:** pipeline recovers the known P(k); N1 gives r(k)≈0; N2 behaves; **k\* estimator returns
  the known recoverable scale within ±1 bin**; run is deterministic. Freeze bin scheme, `r_thr`,
  N-σ. **If it fails, fix before any GPU.**

### Phase 1 — Low-res reproduction sanity + KILL check (≤ ~6 GPU-h, ~1–2 days)
Train/adapt the SR model for **32² → 64²**; verify it reproduces **P(k)** over the resolved band.
- **GATE / KILL:** P(k) match worse than **10%** over the resolved band within budget → **KILL**
  (§8.1). Else proceed.

### Phase 2 — Full 32² → 256² SR, k\* measurement + nulls (main budget, ≤ 48 GPU-h/suite, ~1–2 wks)
Train on **Suite A**; draw M=16 samples/test-input; **compute nulls N1–N5 first**; then unblind
the model's r(k) and derive k\* (+ corroborators, bootstrap CIs).
- **GATE:** apply the §8 decision rule to Suite A. If KILL/circular → stop and write the negative
  result. If provisional PASS or provisional SURPRISE → proceed to Phase 3.

### Phase 3 — Cross-suite replication (Quijote), harmonized (≤ 48 GPU-h, ~1 wk)
Regenerate harmonized Quijote maps (R6 gate); **retrain identical protocol**; measure k\*_B on
its own test set.
- **GATE / FINAL DECISION:** require `|k*_A − k*_B| ≤ 1 bin`. Emit final **PASS / KILL /
  SURPRISE** per §8. (Run the SIMBA-vs-IllustrisTNG bonus check if time remains — it strengthens
  or undercuts the claim.)

### CONCLUDE
Write `conclusion.md`: effect sizes + CIs, threats-to-validity pass, the decision, **residual
uncertainty**, **disconfirming evidence reported explicitly**, and the next experiment. Then
**ask the owner whether to merge `exp/holoflow-T1` back** into the working branch (never
auto-merge). Update the global experiment index.

---

## 12. Machine-readable pre-registration record (append-only once approved)

```json
{
  "id": "holoflow-T1",
  "title": "Hallucination onset scale k* of generative cosmic-field super-resolution: cross-suite higher-order-statistics trust-boundary protocol",
  "domain": "cosmology-ml",
  "hypotheses": {
    "H0": "model recovers no true phase info beyond input resolution; k* indistinguishable from k_in; r(k>k_in) indistinguishable from P(k)-matched Gaussian null",
    "H1": "a well-defined trust boundary k* > k_in exists and reproduces within +-1 Fourier bin across two independent suites",
    "rivals": ["R1 circularity (k*~k_in)", "R2 truth-reference artifact", "R3 implicit-prior leakage", "R4 domain-shift not physics", "R5 cosmic-variance/small-N", "R6 map-generation confound", "R7 sampler variance"]
  },
  "metric": {
    "primary": "cross-correlation coefficient r(k); k* = largest k with r(k')>=0.9 for all k'<=k*",
    "corroborators": ["reduced bispectrum (equilateral, squeezed)", "Minkowski functionals / genus", "one-point PDF tails"],
    "discriminant": "Delta = k* - k_in (k_in ~ 4.02 h/Mpc for 32^2 over 25 Mpc/h)"
  },
  "design": {
    "task": "2D diffusion super-resolution 32^2 -> 256^2, L=25 Mpc/h",
    "suites": {"A": "CAMELS CMD IllustrisTNG LH Mcdm", "B": "Quijote density_field_2D (harmonized)", "bonus": "CAMELS SIMBA vs IllustrisTNG"},
    "split": "by simulation (unseen cosmologies in test)",
    "ensemble_M": 16,
    "cross_suite_rule": "retrain identical protocol per suite; |k*_A - k*_B| <= 1 bin",
    "blinding": "label-blind stats; nulls computed before model k* unblinded; thresholds frozen pre-data"
  },
  "controls": ["N1 P(k)-matched Gaussian null", "N2 phase-scramble/rotation null", "N3 prior-only unconditional baseline", "N4 optimal-linear Wiener baseline", "N5 known-truth held-out split + A/A"],
  "power": {"min_resolution": "+-1 Fourier bin", "n_train": 4000, "n_val": 500, "n_test": 1500, "stability_gate": "k* shifts <1 bin when test set doubled", "budget_gpu_hours_per_suite": 48, "max_steps": 200000},
  "analysis_plan": {
    "estimator": "bootstrap over test maps; 68% and 95% CIs on k*",
    "multiplicity": "Bonferroni over confirmatory (suites x statistics); Benjamini-Hochberg FDR over scanned bispectrum configs and MF thresholds; SURPRISE requires joint p_adj < 0.001",
    "stop_rule": "fixed-horizon; no peeking on k*",
    "decision": {
      "PASS": "k* exists AND 95% CI lower bound(k*) exceeds k_in by >=1 bin AND |k*_A-k*_B|<=1 bin AND corroborators coherent AND nulls behave",
      "KILL": "P(k) at 64^2 worse than 10% within budget, OR k* CI overlaps k_in (circular), OR truth-reference artifact / instability / harmonization failure",
      "SURPRISE": "true higher-order phase info recovered >=2x beyond k_in, exceeds 99.9% of N1/N3/N4, survives N1-N5, replicates within +-1 bin, p_adj<0.001, survives independent re-implementation -> POINTER only, escalation-gated"
    }
  },
  "honest_frame": "realistic success = validated cross-suite trust boundary (on-ramp), NOT discovery; SURPRISE is a deliberately-stringent pointer requiring further evidence (info-budget calc, 3D, larger boxes, more suites, independent reproduction) before any claim",
  "provenance": "seeds (split/init/sampler/bootstrap), SHA-256 of all .npy, pinned env, frozen YAML + git commit of stats code",
  "storage": "C:\\Code\\Physics\\holoflow\\T1\\",
  "git_branch": "exp/holoflow-T1 (local; merge only on owner approval at CONCLUDE)",
  "feasibility_anchor": "arXiv:2310.06929 (Schanz, List & Hahn 2023); also arXiv:2311.05217",
  "timestamp": "2026-07-06T17:11:15+05:30"
}
```

---

## 13. Owner sign-off (required before any data collection)

Please confirm or amend, then I hand this to **coderAS** as the build spec:

1. **Config:** 32²→256² (8×) primary, CMD 25 Mpc/h, `Mcdm` — OK? Or start at 64²→256² (4×)?
2. **Thresholds:** `r_thr = 0.9`, ±1-bin cross-suite tolerance, SURPRISE at "≥2× beyond k_in &
   p_adj<0.001" — agree, or set differently *now* (they cannot move after data)?
3. **Budget:** ≤ 48 GPU-h/suite, M=16 samples, N_train=4000/test=1500 — acceptable for your
   Colab/Kaggle access?
4. **Second suite:** Quijote (needs harmonized map regeneration) as primary cross-suite, plus the
   SIMBA-vs-IllustrisTNG bonus check — or make SIMBA-vs-IllustrisTNG the primary cross-suite
   (cleaner, no harmonization) and Quijote the stress test?
5. **Storage:** artifacts under `C:\Code\Physics\holoflow\T1\` and branch `exp/holoflow-T1` — OK?

*Once you sign off, this file is append-only. Post-hoc analyses go to `exploratory.md`, clearly
labeled, never reported as confirmatory.*
