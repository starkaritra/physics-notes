# Pre-Registration — Experiment T2

**"Is depth a scale? A pre-registered test that a flow model's coarse-graining step maps
QUANTITATIVELY onto a physical scale, reproducing known RG/scaling behavior."**

- **Experiment ID:** `holoflow-T2`
- **Status:** DRAFT — awaiting owner sign-off (this document doubles as the pre-registration; treat as append-only once approved)
- **Domain:** cosmology + machine learning (coarse-graining / renormalization-group structure of a generative flow over 2D dark-matter density fields)
- **Owner:** Aritra (holoflow project)
- **Storage / repro root:** `C:\Code\Physics\holoflow\` (this file); per-run artifacts under `C:\Code\Physics\holoflow\T2\`
- **Suggested git branch:** `exp/holoflow-T2` (local, branched from current working branch; do not push; ask before merge on CONCLUDE)
- **Feasibility anchors:** arXiv:2310.06929 (Schanz, List & Hahn 2023, 2D diffusion of cosmological fields, T4-feasible); arXiv:2207.04941 (Wavelet Conditional RG — the published "depth↔scale in cosmology" reference we must beat, not merely echo); arXiv:2308.12355 (Cotler–Rezchikov, diffusion⇔RG construction). All `[verified]` this session.
- **Prereg timestamp:** 2026-07-08T18:07:48+05:30
- **Implementer:** coderAS (this document is the build spec; **no model code is written here by design**)
- **Foothold:** README §5 Foothold #1 ("Is depth a scale?"). Sibling: `prereg.T1.md` (the k\* trust-boundary experiment); grounding scan: `landscape.MERA.md`; kill-sweep context: `landscape.EDCS.md`.

---

## 0. Read this first — the honest frame (non-negotiable)

This experiment is **not** a discovery engine and must never be written up as one. Two prior-art
sweeps (`landscape.EDCS.md`, HIGH-confidence KILL of the grand hope; `landscape.MERA.md`, the
structural-holography grounding scan) established the two facts this experiment is boxed by:

1. **The well-posed version of holoflow's premise — "denoising/coarse-graining depth = spatial
   SCALE (an RG flow)" — is REAL, and is ALREADY published for cosmology fields** (Wavelet
   Conditional RG, arXiv:2207.04941; the diffusion⇔RG construction, arXiv:2308.12355; and, in
   tensor networks, MERA — see `landscape.MERA.md`). So a *positive* T2 result **re-demonstrates a
   known correspondence** — its honest ceiling is a **validation / methods result**, not a
   discovery.
2. **The version the owner originally hoped for — "depth = an emergent extra dimension tracking
   cosmic TIME / redshift" — is ILL-POSED.** Coarse-graining depth is a **scale** axis at fixed
   time; cosmic evolution is a **time** axis at fixed comoving scale. **scale-depth ≠ time-depth.**
   T2 tests the *scale* claim ONLY and, as a deliberate control, **quantifies where the time
   reading breaks** (rival R-T, §2.2 / null N3).

> **Therefore the realistic ceiling of T2 is a VALIDATED, QUANTITATIVE statement** — "this flow
> model's coarse-graining step *k(t)* maps onto a comoving spatial scale to within tolerance X,
> reproducing known RG/scaling behavior; and it does *not* map onto cosmic time." It is an honest
> **on-ramp / firewall-demonstration**, not new physics.

We nonetheless pre-commit — deliberately and stringently — to a **SURPRISE** outcome (§8). If it
triggers it is a **pointer, never a claim**, and §8 states exactly what further evidence would be
required. Pre-committing it now is the point: we decide what would reopen the question *before* we
see any data, so a surprise can't be manufactured post-hoc and a null can't be explained away.

> **North-star test of done:** *Could a skeptic re-run this and reach the same conclusion — and
> have we reported the uncertainty and the evidence that disagrees?* If the control (the null the
> mapping must beat) is missing, the interval is absent, or the analysis wasn't fixed before the
> data, T2 is not finished.

**Dependency note (E13).** T2 needs a trained flow/score model whose *depth* we can inspect step by
step. Per **HF-006** the original Track-A dependency is void: T2 builds a **small, purpose-built
Track-A-class model** (a 2D conditional score/diffusion or continuous-normalizing-flow model on
CMD fields), following the T4-feasible recipe of arXiv:2310.06929. **T2 cannot start until that
model exists and reaches the Phase-1 fidelity gate (§11).** This is logged as risk **E13** in
`handoff.md` §7; T2 owns building the minimal model, not a full Track A.

---

## 1. The question, in plain language, then formalized

### 1.1 Plain language
A generative flow model turns noise into a structured dark-matter map in **steps**. Early steps fix
the big, smooth features; later steps paint in fine detail. Physicists have a name for "keep the
coarse picture, throw away fine detail as you change zoom": the **renormalization group (RG)** — and
the "zoom level" is a **spatial scale** (a wavenumber *k*; large *k* = small scales). The honest,
falsifiable question:

> **Does the model's step index *t* map QUANTITATIVELY onto a physical scale *k(t)* — i.e. does
> "how far into the denoising you are" translate into "which spatial scale is currently being
> resolved" — in a way that reproduces the KNOWN RG/scaling behavior of a Gaussian random field and
> of a mildly non-linear cosmic field?**

And the firewall control that keeps us honest: **does that same step index map onto cosmic
TIME/redshift? (Pre-registered prediction: NO — see R-T / N3.)**

### 1.2 Why a *scale* mapping is the right lens (and time is the trap)
When you add noise / blur a field, **small scales (high *k*) are destroyed first** and large scales
survive longest. So the partially-denoised field at step *t* should look like the true field
**smoothed to some scale *k(t)***: as denoising proceeds (*t* runs from noise → data), *k(t)*
should sweep **monotonically from large scales to small scales**. That is a concrete, measurable
RG flow. `[known, from arXiv:2308.12355; 2207.04941]`

The trap (rival **R-T**, §2.2): a reader may want *t* to be **cosmic time** (CMB → today). But cosmic
structure formation couples modes *at fixed comoving scale as the universe ages* — a different axis.
If the mapping *t↔k* is clean but the mapping *t↔redshift* is not, that is the pre-registered result
that **operationalizes the E11/scale≠time firewall**, not a failure.

### 1.3 The exact mapping tested (frozen)
For a diffusion/score model with a known forward noising schedule, the partially-noised field at
diffusion time *t* has, for a Gaussian input, a **known effective low-pass filter**: modes with
`k > k_cut(t)` are suppressed below the noise floor. We test whether the model's *learned reverse*
process resolves scales in the **same order and at the same rate** as this analytic schedule
predicts, and whether the crossover scale `k(t)` matches theory.

Concretely, define the **per-step resolved scale**:

```
k*(t) = the largest wavenumber k such that the partially-denoised field at step t
        still carries TRUE power/phase at k above the null floor (operationalized in §3)
```

**Hypothesis under test:** `k*(t)` is a **monotonic, theory-predicted function of t** matching the
analytic RG/smoothing schedule of the forward process within a pre-set tolerance — and it matches
for BOTH a Gaussian random field (analytic ground truth) and a mildly non-linear N-body field.

### 1.4 Grid / scale bookkeeping (concrete numbers, CMD units)
CMD 2D maps: **256² pixels, box L = 25 Mpc/h** (same convention as `prereg.T1.md`).
- Fundamental mode: `k_f = 2π/L ≈ 0.251 h/Mpc`
- Nyquist (256²): `k_hr = π·256/L ≈ 32.2 h/Mpc` ( = 128 · k_f )
- The denoising trajectory has `S` steps; `k*(t)` is expected to sweep from `~k_f` (few large-scale
  modes survive at high noise) toward `~k_hr` (all scales resolved at t→data).
- "1 Fourier bin" tolerance is defined in units of **k_f** (linear bins unless the Phase-0
  estimator study selects log bins; the choice is frozen in Phase 0).

---

## 2. Hypotheses (falsifiable), and the rivals we design to kill

### 2.1 Primary hypotheses
- **H0 (null):** The denoising step index carries **no quantitative scale information** beyond the
  trivial. Formally, `k*(t)` is statistically **indistinguishable from the analytic forward-schedule
  low-pass** applied to *any* P(k)-matched Gaussian field — i.e. the "mapping" is just the noise
  schedule mechanically erasing high-k, and the *learned* model adds nothing. Equivalently: the
  step↔scale relation is not tighter than, and not different from, the null forward smoothing.
- **H1 (alt):** There exists a **well-defined, monotonic** mapping `t → k*(t)` that (i) matches the
  analytic RG/scaling prediction within **±1 Fourier bin per step-decade**, (ii) holds for **both**
  a Gaussian field (analytic truth) **and** a mildly non-linear N-body field, and (iii)
  **reproduces across two independent simulation suites** within tolerance.

**What would refute H1 (state it up front):** `k*(t)` is non-monotonic beyond tolerance; OR it fails
to match the analytic schedule for the Gaussian case (where truth is known exactly); OR it fails to
replicate cross-suite; OR it is indistinguishable from N0 (the pure forward-schedule null). Any one
refutes H1.

### 2.2 Rival hypotheses (Platt's strong inference — we design to exclude ≥1)
| ID | Rival | Why dangerous | Pre-committed defense |
|----|-------|---------------|----------------------|
| **R-T** *(the firewall rival)* | **Time reading:** the reader interprets `t` as cosmic time/redshift, not scale. | Would smuggle back the ill-posed grand hope (scale-depth ≠ time-depth). | **Explicitly test t↔redshift** (N3): map denoising steps to the field's linear-growth time and show the fit is *worse* than t↔scale by a pre-set margin. Report the mismatch as the headline firewall result. |
| **R1** | **Trivial schedule (circularity):** `k*(t)` just re-reads the forward noising low-pass; the *learned* model contributes nothing. | Makes H1 vacuously "true." | Decision is on **Δ_learn** = how much the learned reverse process's scale-resolution *differs from / improves on* the analytic forward null N0 in the **non-linear** regime (where the reverse must use learned physics, not just undo Gaussian noise). KILL if the model never differs from N0 beyond noise. |
| **R2** | **Estimator artifact:** `k*(t)` set by the P(k) estimator's binning/window, not the model. | Silent measurement bug. | Phase-0 GRF with **known analytic P(k) and known schedule** must be recovered to ±1 bin; frozen bin scheme + window. |
| **R3** | **Prior leakage:** pretrained weights / normalization encode test structure → inflated scale recovery. | Fakes a clean mapping. | Train **from scratch, no pretrained weights**; **split by simulation**; train-only normalization; N-prior baseline (§4). |
| **R4** | **Suite-specific:** the mapping reflects one N-body code's subgrid choices. | Confounds code with physics. | **Retrain identical protocol per suite**; require `k*(t)` agreement cross-suite within tolerance. |
| **R5** | **Cosmic variance / small-N:** noisy `k*(t)` from too few maps. | Noise mistaken for signal. | Power check (§6); **bootstrap CI** on `k*(t)`; doubling-stability gate. |
| **R6** | **Sampler stochasticity:** the reverse process is stochastic; scatter masquerades as structure. | Misreads generator variance. | **Ensemble M samples/input**; separate sampling variance from the mean trajectory; fixed sampler seed logged. |
| **R7** | **Schedule-choice sensitivity:** result depends on the (arbitrary) noise schedule. | Overfits one schedule. | Repeat for **two schedules** (e.g. linear-β and cosine); the *scale* mapping must be schedule-covariant (predictable from the analytic low-pass of each schedule), not schedule-arbitrary. |

---

## 3. What we measure — the metric and ≥2 independent corroborators

All statistics are computed on a **held-out test set of simulations unseen in training**, over an
ensemble of **M samples per input** (§7.3), with **bootstrap over test maps** for all confidence
intervals. The instrument is validated on a **known-answer GRF toy first** (Phase 0).

### 3.1 PRIMARY metric — the step→scale trajectory `k*(t)` and its match to theory
For each denoising step *t*, form the partially-denoised field and compute the **cross-correlation
coefficient with the true field per k-bin**:

```
r(k, t) = P_{g×true}(k, t) / sqrt( P_g(k, t) · P_true(k, t) )
```

**Operational definition of `k*(t)` (frozen):**
> `k*(t)` = the largest wavenumber such that `r(k', t) ≥ r_thr` for all `k' ≤ k*(t)`, with
> **`r_thr = 0.9`** (primary; secondary reporting at 0.5). Reported with a **68% and 95% bootstrap
> CI** per step.

**Primary test statistic (frozen) — the scale-mapping fit:**
> Fit `k*(t)` against the **analytic forward-schedule prediction** `k_cut(t)` (the low-pass implied
> by the noise schedule). Report **(i) monotonicity** (must be monotonic within CI),
> **(ii) the residual** `|k*(t) − k_cut(t)|` per step (must be ≤ **±1 Fourier bin per step-decade**
> for PASS), and **(iii) the learned-vs-null gap** `Δ_learn(t)` = `k*(t) − k*_N0(t)` where `k*_N0`
> is the same quantity for the analytic-forward null (N0). Decisions (§8) are taken on these three.

### 3.2 Corroborator #1 — Power-spectrum ratio trajectory `T(k, t)`
The transfer/ratio `T(k,t) = sqrt(P_g(k,t)/P_true(k,t))` per step. Independent of phases, it should
show the **same** low-pass edge sweeping with *t*. Derived scale `k*_P(t)` must track `k*(t)` within
2 bins (coherence, §3.5). This is the amplitude analogue of the phase-based primary.

### 3.3 Corroborator #2 — Wavelet / bandpass energy trajectory
Decompose each partially-denoised field into **log-spaced wavelet bands** (dyadic bandpass) and
track, per step, which band's energy first matches truth. This is the most direct contact with the
**Wavelet Conditional RG** framing (arXiv:2207.04941 `[verified]`): the band-resolution order is the
RG flow. Derived scale `k*_W(t)`; must track `k*(t)` within 2 bins.

### 3.4 Corroborator #3 — One-point PDF / variance trajectory
Track the smoothed-field variance `σ²(R, t)` as a function of smoothing scale `R` and step *t*.
Known scaling: for a Gaussian field, `σ²(R,t)` at each step must match the analytic
`∫ P_true(k) W²(kR) [filter(k,t)]² dk`. The step at which `σ²(R,t)` reaches truth defines `k*_σ(t)`;
must track the primary within 2 bins. Sensitive to the non-Gaussian tail in the N-body case.

### 3.5 Coherence requirement (frozen)
For a *coherent* scale-mapping, the corroborators must agree with the primary:
`|k*_P − k*|`, `|k*_W − k*|`, `|k*_σ − k*|` each **≤ 2 Fourier bins at every step**. The **decision
(§8) is taken on the r(k,t)-based `k*(t)`;** corroborators either confirm coherence or downgrade
confidence (reported explicitly, never hidden).

---

## 4. Controls / null tests (all runnable SOLO on T4/CPU)

Each null is pushed through the **identical** statistics pipeline. Nulls are computed **before** the
real model's trajectory is unblinded (§7.6).

- **(N0) Analytic-forward-schedule null — the key calibrator.** Take the true field and apply the
  **forward** noising schedule directly (no learned model), then measure `k*_N0(t)`. This is the
  "the noise schedule mechanically erases high-k" floor. **H0 says the learned model's `k*(t)` is
  indistinguishable from N0.** The whole informative signal is `Δ_learn(t)` = how far the *learned
  reverse* process departs from N0, especially in the **non-linear** regime where undoing Gaussian
  noise is *not* enough. `[the R1 guard]`
- **(N1) P(k)-matched Gaussian null.** A Gaussian random field with the true field's P(k) but random
  phases. Its `r(k,t)` measures phase content; confirms the pipeline separates "right amplitude,
  wrong phases" from a real scale mapping. For a purely Gaussian field, the learned mapping *should*
  reduce to N0 (no non-linear info) — a built-in known-answer check.
- **(N3) Time-reading null — the firewall control (attacks R-T).** Map denoising steps *t* to
  **cosmic time / linear-growth factor** `D(z)` and fit `k*(t)` against a *time*-evolution template
  (modes crossing non-linearity at `k_nl(z)`) instead of the scale schedule. **Pre-registered
  prediction:** this fit is **worse** than the scale fit (§3.1) by ≥ a pre-set margin (frozen in
  Phase 0). Reporting this mismatch is the E11/scale≠time deliverable.
- **(N-prior) Prior-only baseline.** Sample the model unconditionally; measures what the pure prior
  resolves per step with no true-field information. Any true-scale tracking above this is
  attributable to input+physics, not the prior (attacks R3).
- **(N-scramble) Phase-scramble sensitivity control.** Randomize phases of the true field; the
  pipeline must report *no* per-step true-phase tracking. Negative control that the apparatus can
  tell a real mapping from noise.
- **(N-known) Known-truth training/validation (base assumption).** Everything on **simulations where
  truth is known**, **held-out split by simulation** (§7). A/A check: two independent test subsets
  yield `k*(t)` within tolerance.

---

## 5. Cross-suite robustness — the core systematics defense

A single suite can be fooled by its own N-body code / subgrid physics. The **primary systematics
defense** is that the `k*(t)` trajectory must **reproduce on a second, independent suite within ±1
Fourier bin per step-decade**.

- **Suite A (primary):** CAMELS CMD — **IllustrisTNG LH** 2D `Mcdm` maps (256², 25 Mpc/h)
  `[verified]` arXiv:2109.10915. Split by simulation (unseen cosmologies in test).
- **Suite B (independent):** **Quijote** 2D density maps (different N-body code, gravity-only)
  `[verified]` arXiv:1909.05273.
- **Bonus within-CAMELS check (cleaner, recommended):** **SIMBA** vs **IllustrisTNG** — same box/
  pipeline, different subgrid physics → isolates physics-dependence from map-construction confounds.

**Protocol (frozen):** **retrain the identical architecture + protocol independently on each suite**
(defeats R4); measure each suite's `k*(t)` on its **own** held-out test set; require the trajectories
agree within tolerance. **Mandatory harmonization** (same as `prereg.T1.md` §5, defeats a
map-generation confound): Quijote's 1000 Mpc/h box must be **regenerated to matched** `L_box`,
`N_pix`, projection depth, smoothing kernel, unit normalization (`δ = ρ/ρ̄ − 1`). If matched maps
cannot be produced in the Phase-3 time-box, **cross-suite is declared inconclusive** and the result
is reported single-suite only (no PASS claimed).

---

## 6. Power / sample-size sense-check and pre-committed budget

**Goal:** estimate `k*(t)` stably to **±1 Fourier bin per step**, within T4 memory/time.

- **Estimator noise on r(k,t):** per-bin error scales roughly as `σ_r ≈ (1 − r²)/√N`. To resolve the
  `r_thr = 0.9` crossing at ~3σ needs `σ_r ≲ 0.03`, i.e. **N ≳ a few hundred** independent test maps
  per suite; we budget **N_test = 1,500** for margin and to tighten the bootstrap CI on the *derived*
  `k*(t)` at each step.
- **Steps analyzed:** the full denoising trajectory is sub-sampled to **S_eval = 12–20 steps**
  (log-spaced in noise level), frozen in Phase 0. `k*(t)` is estimated at each.
- **Cosmic variance:** 25 Mpc/h boxes are small; many independent maps + bootstrap are essential; do
  **not** cherry-pick maps.
- **Training data (per suite, pre-committed):** train ≈ **4,000**, val ≈ **500**, test ≈ **1,500**,
  split **by simulation**. CMD LH has 15,000 maps → ample.
- **Stability gate (frozen):** the `k*(t)` trajectory must shift **< 1 bin** at every step when the
  test set is **doubled** (1,500 → 3,000 where available) — else declare unstable (→ R5,
  inconclusive).
- **Pre-committed training budget (T4, defeats "just train longer" drift):**
  - Model: small conditional score/diffusion U-Net (~20–40 M params) following the T4-feasible recipe
    of arXiv:2310.06929; alternatively a small CNF. **Purpose-built (E13, HF-006).**
  - Batch 16–32 at 256²; **≤ 200k steps**; **≤ 48 GPU-hours total per suite**, checkpointed and
    resumable across Colab/Kaggle sessions.
  - **Ensemble sampling:** **M = 16** samples per test input (sampler seed logged).
  - If basic field fidelity fails within this budget → **KILL** (§8).

---

## 7. Conduct protocol (randomization, blinding, provenance)

### 7.1 Use / build the harness
No native "experiment arm" exists for this bespoke measurement. The **per-step statistics + null
pipeline** is the instrument and is validated **first** (Phase 0) on a GRF toy with a **known
analytic schedule**. The flow-model training/sampling harness is **delegated to coderAS** against
this spec; experimenter verifies its outputs against Phase-0 known answers before trusting any real
number.

### 7.2 Randomization & splits
- Split **by simulation** (unseen cosmologies in test) — never by map (defeats leakage, R3).
- Fixed RNG seeds for: data split, model init, sampler, bootstrap — all logged (§9).

### 7.3 Ensemble handling (defeats R6)
Draw **M = 16** samples per input at each analyzed step. Report: per-sample `k*(t)`, sample-mean
`k*(t)`, and **inter-sample variance vs step** (where the trajectory scatters = where the model is
uncertain about scale).

### 7.4 Blinding
- The statistics analyst operates **label-blind**: suite identity, schedule, and arm (model / N0 /
  N1 / N3 / N-prior) are hashed filenames during stat computation; unblinded only after `k*(t)` and
  all CIs are computed.
- **No threshold tuning after seeing the trajectory.** `r_thr`, tolerances, the time-fit margin,
  step subsampling, bin scheme are all frozen in Phase 0 / this document.

### 7.5 No peeking
Fixed-horizon analysis. No sequential early-stopping on the `k*(t)` result. Training uses standard
val-loss early stopping (a model-selection choice, not a hypothesis test).

### 7.6 Order of operations (locks the pre-commitment)
Phase 0 (pipeline + nulls validated on GRF known-answer) → Phase 1 (fidelity KILL gate) → Phase 2
(train, sample, compute **nulls N0/N1/N3/N-prior first**, then unblind model `k*(t)`) → apply §8
decision → Phase 3 (cross-suite) → CONCLUDE.

---

## 8. Decision rule (pre-committed lines — no post-hoc movement)

Let `k*(t)` be the per-step estimate (§3.1) with 68%/95% bootstrap CIs; `k_cut(t)` the analytic
forward schedule; tolerance = **±1 Fourier bin per step-decade**.

### ✅ PASS — honest success (the expected, deliverable outcome)
**All** of:
1. `k*(t)` is **monotonic** in *t* (within CI), **and**
2. **Matches theory:** residual `|k*(t) − k_cut(t)|` ≤ tolerance across the resolved trajectory, for
   **both** the GRF case (analytic truth) **and** the N-body case, **and**
3. **Non-trivial (beats R1):** in the **non-linear** regime, the learned model departs from the
   analytic-forward null N0 by a statistically significant `Δ_learn(t)` (the reverse process uses
   learned physics, not just Gaussian de-noising) — *unless* the field is purely Gaussian, where
   `Δ_learn≈0` is the correct known answer, **and**
4. **Firewall confirmed (R-T / N3):** the **time**-reading fit is **worse** than the scale fit by ≥
   the pre-set margin — i.e. depth maps onto **scale, not cosmic time**, **and**
5. **Cross-suite reproducible:** trajectories agree within tolerance across suites, corroborators
   coherent (§3.5), stability gate passed (§6), all nulls behave as designed.

**Deliverable:** a **validated, quantitative statement** — "the coarse-graining depth of this flow
model maps onto comoving spatial scale via `k*(t) ≈ k_cut(t)` to within X, reproducing known
RG/scaling behavior, and demonstrably does **not** map onto cosmic time." *This is the on-ramp /
firewall-demonstration result — a clean confirmation that 'depth is a (scale) dimension' with the
scale≠time boundary quantified. It re-demonstrates a known correspondence (EDCS/MERA), by design.*

### ❌ KILL
**Any** of:
1. The model cannot reproduce basic field fidelity (Phase-1: P(k) match worse than **10%** over the
   resolved band) within the ≤48 GPU-h budget; **or**
2. **Trivial/circular (R1):** `k*(t)` is statistically indistinguishable from the analytic-forward
   null N0 everywhere (the learned model adds nothing) — the "mapping" is just the noise schedule;
   **or**
3. `k*(t)` is **non-monotonic** beyond tolerance, or fails the **GRF known-answer** check (R2), or is
   **unstable** (fails §6), or fails **cross-suite** harmonization (Phase-3 gate) → inconclusive/kill.

**Deliverable on KILL:** a clean, publishable-as-a-note **negative/method result** — "under this $0
T4 protocol, this flow model's denoising depth does not carry a verifiable, non-trivial quantitative
scale mapping beyond the mechanical noise schedule" — plus the reusable validated pipeline. A KILL is
a legitimate, valuable outcome and **directly informs the firewalls**.

### ⚠️ SURPRISE / REOPEN — deliberately stringent; a POINTER, never a claim
**All** of, jointly:
1. The step→scale mapping is not only clean but the **time**-reading (N3) *also* fits within
   tolerance **and is independent of the scale reading** — i.e. depth simultaneously and
   quantitatively tracks **both** a spatial scale **and** cosmic time in a way that is **not** a
   re-parameterization of one another (a genuine two-axis structure), **and**
2. This **exceeds the 99.9%** upper bound of all nulls (N0, N1, N-prior), **and**
3. It **reproduces within tolerance on the independent suite**, joint `p_adj < 0.001` after
   multiplicity correction (§10), **and**
4. It **survives an independent re-implementation** of the statistics (second code path / coderAS
   from scratch).

**If triggered:** flag as a **genuine anomaly worth escalation** — *not* a discovery, and *not* a
holography claim (E11 stands). Required before **any** claim could be entertained (state explicitly,
refuse to skip): (a) a formal argument that the two-axis structure is not an artifact of the chosen
schedule or of the growth-time↔scale degeneracy at these scales; (b) replication in **3D** (not 2D
projections) and on ≥1 further independent suite; (c) larger boxes (rule out the 25 Mpc/h small-box
regime); (d) an independent group / codebase reproducing it; (e) ruling out every residual
systematic in §10. Until *all* of that, the output is a **pointer for a scale/collaborator proposal,
worded as an anomaly, never as new physics or holography.**

---

## 9. Provenance & reproducibility (deterministic, diffable)

Logged to `C:\Code\Physics\holoflow\T2\provenance.json` (co-located with results):

- **Seeds:** data split, model init, sampler, bootstrap — all explicit integers.
- **Dataset versions + checksums:** SHA-256 of every downloaded `.npy` (CMD IllustrisTNG/SIMBA LH
  `Mcdm`; Quijote `density_field_2D` subset); release tags; exact map indices per split.
- **Schedule record:** the exact forward noise schedule(s) and their analytic `k_cut(t)`; the
  step-subsampling `S_eval`.
- **Environment:** pinned versions (torch, numpy, P(k)/wavelet tooling — e.g. Pylians / a pinned
  wavelet lib); CUDA/cuDNN; `deterministic` flags where feasible (sampling is stochastic → seed
  fixed **and** ensemble averaged to separate variance from bias).
- **Config:** a single frozen YAML per run (grid sizes, schedule, hyperparameters, bin scheme,
  `r_thr`, tolerances, time-fit margin); **git commit hash** of the statistics code; exact command
  lines.
- **Artifacts layout:** `T2/<suite>/{checkpoints, samples, stats, bootstrap}/` + `preregistration
  (this file, append-only)` + `provenance.json` + `conclusion.md` + `exploratory.md` (post-hoc
  analyses, clearly labeled, never reported as confirmatory).

---

## 10. Threats to validity & mitigations (summary map)

| Threat | Type | Mitigation (pre-committed) |
|--------|------|----------------------------|
| **Trivial schedule / circularity (R1)** | Internal / construct | Decision on `Δ_learn(t)` vs analytic-forward null N0 in the non-linear regime; KILL if indistinguishable from N0. |
| **Time-reading conflation (R-T)** | Construct / inference | N3 time-fit control; PASS requires the time fit be *worse* than the scale fit by a pre-set margin; this **is** the E11/scale≠time firewall. |
| Estimator artifact (R2) | Construct | GRF Phase-0 with known analytic schedule must be recovered to ±1 bin; frozen bins/windows. |
| Prior leakage (R3) | Internal | From-scratch, no pretrained weights; split by simulation; train-only normalization; N-prior baseline. |
| Suite-specific (R4) | External | Retrain per suite; compare on own test; harmonized maps. |
| Cosmic variance / small-N (R5) | Statistical | Power check; bootstrap CIs; doubling-stability gate; small-box caveat stated. |
| Sampler variance (R6) | Statistical | Ensemble M=16; separate variance from mean trajectory; report inter-sample variance vs step. |
| Schedule sensitivity (R7) | Construct | Two schedules; mapping must be schedule-covariant (predictable from each schedule's low-pass). |
| Overfitting | Internal | Held-out sims; val early-stop; report train/test gap. |
| Data leakage / contamination | Internal | Sim-level split; checksums; no map in >1 split. |
| **Look-elsewhere / multiplicity** | Statistical | `k*(t)` is a *single derived scalar per step* (not per-bin fishing); across the confirmatory set (suites × schedules × steps) apply **Bonferroni** on the trajectory-level summary; where many bins/scales are scanned apply **Benjamini–Hochberg FDR**; SURPRISE requires joint `p_adj < 0.001`. |
| Simpson's paradox / sub-population | Statistical | Check `k*(t)` across cosmology sub-bins; report if it varies. |
| Effect vs significance | Statistical | Always report **effect size (k in h/Mpc, residual, Δ_learn) + CI**, never a bare p-value. |
| Causal / holography over-claiming | Inference | This is a *descriptive/validation* measurement of a **scale** mapping; **no holography, no dS/AdS, no discovery language** (E10/E11). SURPRISE is a pointer, gated by §8. |

---

## 11. Staged plan — each phase time-boxed with its own gate

> Sequence enforces the pre-commitment: the cheap, known-answer pipeline is validated **before** any
> GPU spend, and nulls are computed **before** the real `k*(t)` is unblinded.

### Phase 0 — Toy GRF pipeline validation (≈0 cost, CPU, ~1–2 days)
Generate Gaussian random fields with a **known analytic P(k)** and push them through the **known
forward schedule**; run the **entire** per-step stats pipeline (r(k,t), T(k,t), wavelet, σ²(R,t),
nulls N0/N1/N-scramble, bootstrap). The GRF case has an **exact analytic `k_cut(t)`**.
- **GATE:** pipeline recovers the analytic `k*(t)` to **±1 bin at every step**; N0 matches the GRF
  trajectory (as it must for a Gaussian field); N-scramble shows no tracking; run is deterministic.
  Freeze bin scheme, `r_thr`, step subsampling `S_eval`, the time-fit margin. **If it fails, fix
  before any GPU.**

### Phase 1 — Field-fidelity sanity + KILL check (≤ ~6 GPU-h, ~1–2 days)
Train the small purpose-built flow (E13) and verify it reproduces **P(k)** over the resolved band.
- **GATE / KILL:** P(k) match worse than **10%** over the resolved band within budget → **KILL**
  (§8.1). Else proceed.

### Phase 2 — Full trajectory `k*(t)` measurement + nulls (main budget, ≤ 48 GPU-h/suite, ~1–2 wks)
Train on **Suite A**; draw M=16 samples/test-input at each analyzed step; **compute nulls
N0/N1/N3/N-prior first**; then unblind the model's `r(k,t)` and derive `k*(t)` (+ corroborators,
bootstrap CIs, `Δ_learn`, time-fit margin).
- **GATE:** apply the §8 decision to Suite A. If KILL/trivial → stop, write the negative result. If
  provisional PASS or provisional SURPRISE → proceed to Phase 3.

### Phase 3 — Cross-suite replication (Quijote), harmonized (≤ 48 GPU-h, ~1 wk)
Regenerate harmonized Quijote maps (map-construction gate); **retrain identical protocol**; measure
`k*(t)` on its own test set.
- **GATE / FINAL DECISION:** require cross-suite agreement within tolerance. Emit final **PASS /
  KILL / SURPRISE** per §8. (Run the SIMBA-vs-IllustrisTNG bonus check if time remains.)

### CONCLUDE
Write `conclusion.md`: effect sizes + CIs, threats-to-validity pass, the decision, **residual
uncertainty**, **disconfirming evidence reported explicitly**, and the next experiment (naturally:
Foothold #2 / `SCOPING.pinn.md`). Then **ask the owner whether to merge `exp/holoflow-T2`** back
(never auto-merge). Update the global experiment index.

---

## 12. Machine-readable pre-registration record (append-only once approved)

```json
{
  "id": "holoflow-T2",
  "title": "Is depth a scale? Pre-registered test that a flow model's coarse-graining step maps quantitatively onto a physical scale, reproducing known RG/scaling behavior",
  "foothold": "README section 5 Foothold #1 (is depth a scale?)",
  "domain": "cosmology-ml / renormalization-group structure of generative flows",
  "honest_frame": "positive result RE-DEMONSTRATES a known correspondence (diffusion=RG / WC-RG / MERA); ceiling = validated methods / firewall-demonstration result, NOT discovery; scale-depth != time-depth is the point",
  "dependency": "E13: needs a trained depth-inspectable flow; per HF-006 build a small purpose-built Track-A-class model (arXiv:2310.06929 recipe)",
  "hypotheses": {
    "H0": "k*(t) indistinguishable from the analytic forward-schedule low-pass null N0; learned model adds nothing",
    "H1": "monotonic t->k*(t) matching analytic RG/scaling within +-1 bin/step-decade, for BOTH GRF and N-body, reproducing cross-suite",
    "rivals": ["R-T time-reading (firewall)", "R1 trivial-schedule/circularity", "R2 estimator artifact", "R3 prior leakage", "R4 suite-specific", "R5 cosmic-variance/small-N", "R6 sampler variance", "R7 schedule sensitivity"]
  },
  "mapping_tested": "denoising step t -> resolved comoving scale k*(t); compare to analytic forward low-pass k_cut(t); learned gap Delta_learn(t)=k*(t)-k*_N0(t) in the non-linear regime",
  "metric": {
    "primary": "per-step cross-correlation r(k,t); k*(t)=largest k with r>=0.9; fit residual |k*(t)-k_cut(t)| and Delta_learn(t)",
    "corroborators": ["P(k) ratio trajectory T(k,t)", "wavelet/bandpass energy trajectory", "smoothed-variance sigma^2(R,t) trajectory"]
  },
  "null_to_beat": "N0 analytic-forward-schedule low-pass (the mechanical noise erasure); PASS requires learned departure Delta_learn>0 in the non-linear regime; plus N3 time-reading must fit WORSE than scale by a pre-set margin",
  "design": {
    "task": "inspect the denoising trajectory of a small 2D flow on CMD fields, L=25 Mpc/h, 256^2",
    "suites": {"A": "CAMELS CMD IllustrisTNG LH Mcdm", "B": "Quijote density_field_2D (harmonized)", "bonus": "CAMELS SIMBA vs IllustrisTNG"},
    "split": "by simulation", "ensemble_M": 16, "S_eval": "12-20 log-spaced steps",
    "cross_suite_rule": "retrain identical protocol per suite; k*(t) agree within +-1 bin/step-decade",
    "schedules": "two (e.g. linear-beta and cosine); mapping must be schedule-covariant",
    "blinding": "label-blind stats; nulls computed before model k*(t) unblinded; thresholds frozen pre-data"
  },
  "controls": ["N0 analytic-forward-schedule null (key)", "N1 P(k)-matched Gaussian", "N3 time-reading firewall control", "N-prior prior-only", "N-scramble phase-scramble", "N-known held-out split + A/A"],
  "power": {"resolution": "+-1 Fourier bin per step", "n_train": 4000, "n_val": 500, "n_test": 1500, "stability_gate": "k*(t) shifts <1 bin when test set doubled", "budget_gpu_hours_per_suite": 48, "max_steps": 200000},
  "analysis_plan": {
    "estimator": "bootstrap over test maps; 68% and 95% CIs on k*(t) per step",
    "multiplicity": "Bonferroni over confirmatory (suites x schedules x trajectory summary); Benjamini-Hochberg FDR over scanned bins/scales; SURPRISE requires joint p_adj<0.001",
    "stop_rule": "fixed-horizon; no peeking on k*(t)",
    "decision": {
      "PASS": "k*(t) monotonic AND matches k_cut(t) within tol for GRF and N-body AND Delta_learn>0 in non-linear regime AND time-fit worse than scale-fit by margin AND cross-suite reproducible AND corroborators coherent",
      "KILL": "field fidelity fails within budget, OR k*(t) indistinguishable from N0 (trivial), OR non-monotonic / GRF-known-answer fail / unstable / harmonization fail",
      "SURPRISE": "depth quantitatively tracks BOTH scale AND cosmic time independently (genuine two-axis), exceeds 99.9% of N0/N1/N-prior, replicates cross-suite, p_adj<0.001, survives independent re-implementation -> POINTER only, escalation-gated, NOT a holography/discovery claim"
    }
  },
  "firewalls": {"E10_apophenia": "quantitative k*(t) vs null; rediscover-known-first; no 'looks holographic'", "E11_AdS_not_our_universe": "no holography/dS/AdS claim; scale mapping only", "E12_scope": "one of the two README section-5 footholds", "E13_dependency": "purpose-built small model per HF-006"},
  "provenance": "seeds (split/init/sampler/bootstrap), SHA-256 of all .npy, schedule + k_cut(t) record, pinned env, frozen YAML + git commit of stats code",
  "storage": "C:\\Code\\Physics\\holoflow\\T2\\",
  "git_branch": "exp/holoflow-T2 (local; merge only on owner approval at CONCLUDE)",
  "feasibility_anchors": ["arXiv:2310.06929 (Schanz, List & Hahn 2023)", "arXiv:2207.04941 (WC-RG)", "arXiv:2308.12355 (Cotler-Rezchikov diffusion=RG)"],
  "timestamp": "2026-07-08T18:07:48+05:30"
}
```

---

## 13. Owner sign-off (required before any data collection)

Please confirm or amend, then I hand this to **coderAS** as the build spec:

1. **Foothold framing:** T2 tests **depth↔scale ONLY** and uses the **time-reading (N3)** as the
   firewall control (predicting it fits *worse*). Agree this is the honest, in-scope question — and
   that a PASS is explicitly a *re-demonstration of a known correspondence*, not a discovery?
2. **Dependency (E13):** T2 **builds a small purpose-built flow** (per HF-006), not a full Track A.
   OK to spend ≤48 GPU-h on that model as part of T2, or do you want the model spec split into its
   own mini-prereg first?
3. **Thresholds (frozen after data):** `r_thr = 0.9`; residual tolerance ±1 bin/step-decade; the
   time-fit "worse-by" margin (set its value now); SURPRISE at "independent two-axis tracking &
   p_adj<0.001". Agree, or set differently *now*?
4. **Nulls:** N0 (analytic-forward-schedule) is the load-bearing calibrator and `Δ_learn` in the
   **non-linear** regime is the anti-circularity guard. Agree N0 is the right null to beat?
5. **Suites & budget:** CMD-TNG primary, Quijote (harmonized) cross-suite, SIMBA-vs-TNG bonus;
   ≤48 GPU-h/suite, M=16, N_train=4000/test=1500 — acceptable for your Colab/Kaggle access?
6. **Storage:** artifacts under `C:\Code\Physics\holoflow\T2\`, branch `exp/holoflow-T2` — OK?

*Once you sign off, this file is append-only. Post-hoc analyses go to `exploratory.md`, clearly
labeled, never reported as confirmatory.*
