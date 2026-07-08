# Cosmology + ML research targets for a $0 / single-GPU solo project — **CFES** landscape

> **Acronym:** CFES = *Cosmological Field-Evolution Scoping.*
> **Author context:** Applied Scientist, working alone, free single-GPU hardware (Colab/Kaggle T4).
> **Mechanic that MUST be preserved:** represent the universe as a *field on a grid* (a "picture,"
> low-res to start) → impose *known physics* as grounding constraints → define a *model of evolution*
> (diffusion / neural-ODE / continuous normalizing flow / physics-informed net) that evolves the field →
> study its behaviour *across increasing dimensions or resolution*, hunting for emergent structure → scale
> up only if a real signal appears.
> **Date of scan:** 2026-07-06. **Recency window:** prioritised last ~5 yr, foundational back to ~2018.

---

## 0. Reading guide (plain language first)

- **"Field on a grid"** = the universe drawn as a 2D image or 3D cube of numbers (density in each cell),
  like a low-res photo you can sharpen or play forward in time.
- **"Evolution model"** = a neural network that *changes* that picture — either forward in cosmic time,
  or from blurry→sharp (super-resolution), or from one physical quantity to another (dark matter→gas).
- **"Emergent structure"** = fine detail (filaments, halos, voids) that *appears* as you add resolution,
  dimensions, or time — the scientific question is always **"is that detail real physics or did the model
  make it up?"**
- **The honest ceiling for a solo/$0 effort is NOT a discovery.** It is a *validated, systematics-robust
  result* or a *reusable method* that could **earn** scale and collaborators. Every target below states its
  ceiling explicitly.
- **Every citation here was opened and checked against the live arXiv API** (`export.arxiv.org/api`).
  Tags: `[verified]` = I confirmed the ID → title → authors; `[absent]` = the API returned nothing for a
  claimed ID. A **quarantine table** of fabricated/misattributed IDs (produced by an upstream web-search
  layer) is in §7 — treat those as poison.

---

## 1. CANDIDATE TARGETS (7)

Each target: **(a)** the one-sentence question · **(b)** mechanic fit + what the "ladder" means ·
**(c)** verified, T4-tractable data · **(d)** honest ceiling · **(e)** 4-part skeptic defence ·
**(f)** prior-art saturation (verified cites) · **(g)** pre-registered success + kill lines for a $0 pilot.

---

### T1 — "Where does a field-evolver stop telling the truth?" (artifact-onset on a resolution ladder) ★ recommended #1

**(a) Question.** As a generative field-evolver climbs a resolution ladder (32²→64²→128²→256²), at what
spatial scale *k\** does the small-scale structure it adds start to diverge — beyond the power spectrum, in
higher-order and topological statistics — from N-body ground truth, and does that onset reproduce across
two independent simulation suites?

**(b) Mechanic fit.** Bullseye. Field-on-grid + evolve (blurry→sharp is a legitimate evolution operator) +
**the ladder IS resolution** + the target *is* emergent structure. "Increasing dimensions" here = the
resolution/scale ladder (the charitable reading the brief allows).

**(c) Data (verified, T4-tractable).**
- **CAMELS Multifield Dataset (CMD)** — 2D maps, 256×256, dark-matter & gas fields, thousands of universes.
  `[verified]` arXiv:2109.10915. A *single-field subset* is a few GB (the full 70 TB is the whole thing;
  you never need it). This is the sweet spot for a T4.
- **Quijote** density-field grids/2D projections `[verified]` arXiv:1909.05273 — subsets downloadable;
  gives the *independent second suite*.

**(d) Honest ceiling.** A **validation protocol + a systematics finding**: "above scale k\*, structure from
model class X is artifact, not physics; here is the test that catches it." A method/robustness result — NOT
a discovery. This is squarely inside the solo ceiling.

**(e) 4-part skeptic defence.** (1) *Sim truth:* N-body/CMD gives known ground truth to measure divergence
against. (2) *Two datasets:* require the same k\* behaviour in Quijote **and** CMD. (3) *Null test:*
feed the evolver pure Gaussian/noise fields with the same P(k) — any "structure" it invents there is pure
artifact and calibrates the false-positive rate. (4) *Blind/pre-registered:* fix k\* thresholds and the
statistic list before touching the second suite.

**(f) Saturation — OPEN-ish / medium.** Diffusion super-resolution of cosmological fields is *done*
(Schanz, List & Hahn 2023 `[verified]` arXiv:2310.06929, 2D + uncertainty quantification; Rouhiainen et al.
2023 `[verified]` arXiv:2311.05217, 3D conditional diffusion; earlier GAN/CNN super-res: Li et al. 2020
`[verified]` arXiv:2010.06608; Ni et al. 2021 `[verified]` arXiv:2105.01016). **BUT:** those papers *build
the method and check power spectra*; I could **not verify a single dedicated paper** on *artifact-onset as a
cross-suite, higher-order-statistics validation protocol* — every citation the web-search layer offered for
"ML super-resolution hallucinates spurious structure" was **fabricated** (see §7: 2205.12945, 2101.02738,
2109.09760). **Absence of a verifiable paper is itself the finding** — the diagnostic-protocol framing is an
open wedge, adjacent to a crowded method.

**(g) Pilot success / kill.**
- **SUCCESS (pre-registered):** a reproducible k\* exists where cross-correlation with truth drops below
  0.9 **and** the bispectrum/void-size or Minkowski-functional deviation exceeds a pre-set band, **and** k\*
  reproduces (within ±1 bin) on the second suite, **and** the null test shows the evolver invents no
  structure on P(k)-matched noise.
- **KILL:** if you cannot even match the *power spectrum* at 64² within 2 weekends (method intractable on
  T4), OR if k\* is set by the *training truth's own resolution limit* rather than the model (circular →
  uninterpretable), OR if the effect is already fully reported in 2310.06929/2311.05217 once you read them
  end-to-end.

---

### T2 — Baryon painting as field evolution, tested for cross-code robustness ★ recommended #3

**(a) Question.** Can a field-evolution model map the dark-matter density field → baryonic fields (gas
density, temperature, neutral hydrogen) under a physics constraint, and does the mapping survive
**train-on-IllustrisTNG / test-on-SIMBA** (two genuinely independent astrophysics models)?

**(b) Mechanic fit.** Strong. "Increasing dimensions" = *added physical channels/fields* on the same grid
(density → +gas → +temperature → +HI). Field-on-grid + evolve-across-channels. Ladder = number of coupled
fields.

**(c) Data.** CMD multifield 2D maps, TNG **and** SIMBA variants `[verified]` arXiv:2109.10915. Few GB per
field. Perfect T4 fit and the two-dataset defence is *built into the dataset design*.

**(d) Honest ceiling.** A **cross-code-robust, systematics-aware mapping method** (with an abstain flag
where codes disagree). Method + robustness — not discovery.

**(e) 4-part defence.** (1) Sim truth = CMD paired fields. (2) Two datasets = TNG vs SIMBA is the literal
design. (3) Null = shuffle field labels; mapping should collapse. (4) Pre-register the cross-code error
band before running the transfer.

**(f) Saturation — MODERATELY CROWDED.** Multifield emulation exists (Andrianomena et al. 2024 `[verified]`
arXiv:2402.10997, GAN multifield emulator); baryonic-effect marginalisation at the field level is a
CAMELS-native task (Villaescusa-Navarro et al. 2021 `[verified]` arXiv:2109.10360). The *cross-code
robustness + explicit abstain* framing (which maps directly onto the owner's US-004 honesty invariant) is
the less-trodden part, but the core mapping is well-populated.

**(g) Success / kill.** SUCCESS: per-field power-spectrum + PDF agreement within a pre-set band *and*
graceful, flagged degradation (not silent failure) under TNG→SIMBA transfer. KILL: if in-distribution
mapping already fails at 128², or if cross-code failure is simply the known astrophysics difference with no
new handle on it.

---

### T3 — Does structure formation "need" the third dimension? (2D→3D transfer of a learned evolver)

**(a) Question.** Does a field-evolution operator trained on 2D slices reproduce the same nonlinear
statistics when lifted to 3D, i.e. is 2D a faithful cheap sandbox for the mechanic, or does emergent
structure fundamentally require 3D?

**(b) Mechanic fit.** The *most literal* reading of "increasing dimensions": spatial 2D→3D. Ladder = spatial
dimensionality. Field-on-grid + evolve + climb 2D→3D.

**(c) Data.** CMD 2D maps `[verified]` 2109.10915 + small 3D grids (64³) from Quijote `[verified]`
1909.05273. Low-res 3D is T4-tractable; full 3D at high res is not.

**(d) Honest ceiling.** A **methodological finding about dimensional transfer** ("2D is/ isn't a valid proxy
for property Y"). Useful to the ML-for-cosmology community; modest scientific weight, and honestly closer to
ML methodology than to a cosmology result.

**(e) 4-part defence.** (1) Sim truth in both 2D and 3D. (2) Two suites (Quijote + CMD). (3) Null: isotropic
random field where 2D and 3D *should* agree. (4) Pre-register the transfer metric.

**(f) Saturation — OPEN.** Explicit 2D→3D transfer studies of a *field-evolution operator* are rare; most
work fixes one dimensionality. Openness is real, but so is the risk that reviewers see it as an ML curiosity
rather than a cosmology contribution.

**(g) Success / kill.** SUCCESS: a quantified, reproducible statement of which statistics transfer 2D→3D and
which break. KILL: 3D at even 64³ won't fit/train on a T4 in the time box, or the answer is trivially "3D is
different" with no informative structure.

---

### T4 — Hybrid physics + neural-ODE field evolution: physics vs learned-flexibility across resolution

**(a) Question.** In a hybrid *physical + neural ODE* that evolves the density field forward in cosmic time,
how much emergent nonlinear structure comes from the physics (particle-mesh gravity) vs the neural
correction, as a function of grid resolution?

**(b) Mechanic fit.** Directly exercises the **neural-ODE branch** of the mechanic — a continuous-time
evolution of the field. Ladder = resolution and/or number of ODE steps. This is the "model of evolution =
neural-ODE" reading, verbatim.

**(c) Data / tooling.** Quijote / FastPM-style low-res sims `[verified]` 1909.05273; needs a differentiable
PM code (JAXPM / pmwd class). Runnable on a T4 only at low resolution / small box.

**(d) Honest ceiling.** An **ablation-style method result** — reproduce and extend an existing hybrid ODE,
quantify the physics/neural split. Reproduction + incremental extension.

**(e) 4-part defence.** (1) Sim truth = the N-body it emulates. (2) Two suites. (3) Null: zero-out the neural
term → must reduce to plain PM. (4) Pre-register the split metric.

**(f) Saturation — DERIVATIVE (foundations already laid).** The exact tools exist and are strong: Lanzieri,
Lanusse & Starck 2022 `[verified]` arXiv:2207.05509 ("Hybrid Physical-Neural ODEs for Fast N-body
Simulations"); Dai & Seljak 2020 `[verified]` arXiv:2010.02926 ("Lagrangian Deep Learning" — learns
*effective physical laws* to generate hydro from the field); He et al. 2018 `[verified]` arXiv:1811.06533
(deep-learning structure formation, D³M). **This is the most mechanic-faithful target but the least open** —
extending it is incremental.

**(g) Success / kill.** SUCCESS: a resolution-resolved decomposition of physics-vs-neural contribution that
extends 2207.05509 with a new, validated diagnostic. KILL: the PM+ODE stack won't fit/train on a T4, or the
result is a re-statement of Lanzieri et al.

---

### T5 — Physics-constrained diffusion: does a hard P(k)/mass constraint suppress hallucination on a ladder? ★ recommended #2

**(a) Question.** If you inject known physics (the ΛCDM power spectrum, mass conservation, and/or the
Poisson relation) as a *hard constraint inside the diffusion sampler*, does it measurably reduce non-physical
structure versus unconstrained diffusion, and how does the benefit scale up the resolution ladder?

**(b) Mechanic fit.** Bullseye on the exact brief wording — *"impose KNOWN physics as grounding
constraints"* + evolve the field (diffusion) + study across resolution. Ladder = resolution; the constraint
is the "grounding physics."

**(c) Data.** CMD/Quijote 2D density fields `[verified]` 2109.10915 / 1909.05273. T4-fine.

**(d) Honest ceiling.** A **method contribution** (constraint-guided generative evolution) + a *validated*
reduction in artifacts. A reusable technique that could earn scale — the good kind of solo ceiling.

**(e) 4-part defence.** (1) Sim truth. (2) Two suites. (3) Null: constrain to a *wrong* P(k) → artifacts
must get worse (constraint is doing real work, not cosmetic). (4) Pre-register the artifact metric and the
expected direction of effect.

**(f) Saturation — FAIRLY OPEN.** Physics-informed generative cosmology exists in pieces (equivariant flows:
Dai & Seljak 2022 `[verified]` arXiv:2202.05282 TRENF; Dai & Seljak 2023 `[verified]` arXiv:2306.04689
Multiscale Flow; Rouhiainen et al. 2021 `[verified]` arXiv:2105.12024 flows for random fields; diffusion-
flow hybrids for f(R): Riveros et al. 2025 `[verified]` arXiv:2502.17087). But an **explicit
constraint-guided-diffusion vs artifact-rate study across a resolution ladder** is not something I could
verify as done — a genuine opening, and it pairs naturally as the *intervention* to T1's *diagnosis*.

**(g) Success / kill.** SUCCESS: constrained diffusion shows a statistically significant, reproducible drop
in the T1 artifact metric at fixed compute, *and* the wrong-P(k) null behaves as predicted. KILL: the
constraint is trivially satisfied (matching P(k) is easy; if higher-order stats don't move, the "physics" is
cosmetic), or unconstrained diffusion is already good enough that there is no gap to close.

---

### T6 — Where does cosmological information "emerge" on a resolution ladder?

**(a) Question.** For a field-evolver conditioned on (Ω_m, σ_8), at what grid scale does the generated field
*first* carry enough structure to recover those parameters — i.e., at what resolution does cosmological
information emerge?

**(b) Mechanic fit.** Good. Conditioning variables = added "dimensions"; ladder = resolution; "emergent
structure" reframed as *emergent information*.

**(c) Data.** CMD (varies Ω_m, σ_8) + Quijote Latin-hypercube `[verified]` 2109.10915 / 1909.05273. T4-fine.

**(d) Honest ceiling.** A **validated information-vs-resolution curve** — methodological.

**(e) 4-part defence.** (1) Sim truth (known parameters). (2) Two suites. (3) Null: scramble parameter
labels → recovery must vanish. (4) Pre-register the resolution bins and recovery metric.

**(f) Saturation — CROWDED.** Field-level parameter inference is exactly what CMD was built for and is a
dense area: Villaescusa-Navarro et al. 2021 `[verified]` 2109.10915; Mudur et al. 2023 `[verified]`
arXiv:2312.07534 (diffusion field emulation *and* parameter inference); point-cloud field-level inference,
Cuesta-Lazaro & Mishra-Sharma 2023 `[verified]` arXiv:2311.17141. The resolution-emergence twist is a thin
differentiator on a saturated base → high risk of being seen as derivative.

**(g) Success / kill.** SUCCESS: a reproducible resolution threshold for parameter recovery, consistent
across suites. KILL: the curve is already implicit in CMD benchmarks, or recovery is flat/uninformative.

---

### T7 — Cross-suite reality check: is the emergent structure reproducible or suite-specific?

**(a) Question.** Is the emergent small-scale structure a field-evolver produces reproducible when the model
is trained/validated on **two independent public simulation suites** (Quijote vs CAMELS, with a tiny Uchuu
subset as a third spot-check), or is it an artifact of one code?

**(b) Mechanic fit.** Good — makes the "two independent datasets" skeptic-defence the *scientific question
itself*, on top of field evolution + resolution.

**(c) Data.** Quijote `[verified]` 1909.05273 + CMD `[verified]` 2109.10915 (+ small Uchuu subset:
Ishiyama et al. 2020 `[verified]` arXiv:2007.14720 — **note: Uchuu DR is ~PB-scale; only tiny value-added
subsets are laptop-tractable**, so it is a spot-check, not a training set).

**(d) Honest ceiling.** A **robustness/systematics finding** — precisely the honest solo ceiling.

**(e) 4-part defence.** This target *is* defence-part-2 promoted to the headline; add (1) sim truth,
(3) null-suite (same code, different seed — should agree), (4) pre-registration.

**(f) Saturation — OPEN-ish.** OOD robustness in cosmology ML is studied (CAMELS was partly built for it),
but the *generative-emergent-structure reproducibility* angle is less populated. Overlaps T1's second-suite
requirement — arguably T7 is the "make cross-suite the whole paper" version of T1.

**(g) Success / kill.** SUCCESS: a quantified reproducibility fraction of emergent structure across suites,
with a clear physical vs artifact split. KILL: suites disagree so much that nothing is comparable, or the
finding collapses into "different codes differ" (already known).

---

## 2. RANKING

Score = **feasibility($0/T4) × honest scientific value × openness(not-saturated) × fidelity-to-mechanic.**

| Rank | Target | Feasible | Honest value | Open | Mechanic | Verdict |
|---|---|---|---|---|---|---|
| **1** | **T1 — artifact-onset validation protocol on a resolution ladder** | High | High (validation/systematics = the ceiling) | Med-High (no verifiable dedicated paper) | Bullseye | **Best all-round** |
| **2** | **T5 — physics-constrained diffusion vs hallucination** | High | High (reusable method) | Med-High | Bullseye | **Best method bet; natural pair to T1** |
| **3** | **T2 — baryon painting, cross-code robust + abstain** | High | Med-High | Med | Strong | Built-in 2-dataset defence; matches US-004 |
| 4 | T7 — cross-suite reproducibility of emergent structure | High | Med-High | Med-High | Strong | Overlaps T1; could merge |
| 5 | T3 — 2D→3D transfer | Med | Med | High | Literal | Open but reads as ML methodology |
| 6 | T4 — hybrid physics+neural-ODE split | Med (needs PM code) | Med | Low (foundations laid) | Highest | Most faithful, least open |
| 7 | T6 — information emergence vs resolution | High | Med | Low (crowded) | Good | Derivative on a saturated base |

**Why the top 3:**

- **T1 (#1).** It is the rare target that is simultaneously *mechanic-faithful, T4-feasible on CMD 2D maps,
  honestly valuable* (a validation protocol is exactly what a solo effort can own and defend), *and* sits in
  a gap I could not fill with any verified paper. It also directly operationalises the owner's own **US-005
  hold-out-CV validation gate** — the project already believes validation is the IP. Crucially its honest
  ceiling ("this is a systematics/validation result, not a discovery") is stated up front, so it cannot
  over-claim.
- **T5 (#2).** The *intervention* to T1's *diagnosis*: if T1 measures where models lie, T5 asks whether
  imposed physics makes them lie less. It is the strongest *method* contribution (a reusable
  constraint-guided sampler) and it is the most literal reading of "impose known physics as grounding
  constraints." Best done *after* T1 so you have the metric to prove the constraint works.
- **T2 (#3).** The most *dataset-native* two-independent-datasets defence (TNG vs SIMBA is designed in), and
  its abstain-where-codes-disagree framing maps 1:1 onto the project's honesty invariant (US-004). Loses to
  T1/T5 only on openness (multifield emulation is already populated).

---

## 3. FRONTAL RISKS (top targets — the biggest way each dies)

- **T1 dies if** the "emergent structure = artifact" conclusion is already *implicit* in the super-res
  papers once read end-to-end (Schanz 2310.06929 and Rouhiainen 2311.05217 both check statistics), leaving
  you with a repackaging rather than a result. **Second killer:** *circularity* — your low-res "N-body truth"
  is itself resolution-limited, so a measured k\* may reflect the truth's grid, not the model. Mitigation:
  go beyond P(k) to bispectrum + topology (Minkowski/voids), add the P(k)-matched-noise null, and require
  cross-suite reproduction before any claim.
- **T5 dies if** the physics constraint is *cosmetically* satisfiable — matching the power spectrum is easy,
  and if higher-order/topological artifacts don't move, the "physics" did nothing. **Second killer:**
  differentiable-constraint plumbing inside a diffusion sampler eats the whole time box. Mitigation:
  pre-commit to a *higher-order* artifact metric as the primary endpoint, and start with a soft
  guidance-style constraint before attempting hard projection.
- **T2 dies if** the TNG→SIMBA gap is simply the *known astrophysics difference* with no new handle — i.e.
  you rediscover that different feedback models differ. Mitigation: the contribution must be the *abstain/
  flagging* mechanism and a calibrated degradation curve, not the mapping itself.
- **Cross-cutting killer for all:** **"emergent structure = artifact of the model."** Any generative model
  can produce plausible-looking filaments that match P(k) yet are physically wrong. This is not a bug to
  avoid — for T1/T5 it is *the object of study*, which is precisely why these targets are honest: they turn
  the field's central failure mode into the measurement.

---

## 4. A 2–4 WEEKEND $0 PILOT FOR TARGET #1 (T1)

**Goal:** produce one reproducible number — the artifact-onset scale **k\*** — and show it behaves.

1. **Data subset.** Download one CMD field (dark-matter density, 2D, 256×256) for a single cosmology,
   ~10–15k maps (a few GB) `[verified]` arXiv:2109.10915. Pull the matching Quijote 2D density projection
   subset as the independent second suite `[verified]` arXiv:1909.05273.
2. **Model.** A small 2D denoising-diffusion or conditional-flow super-resolver, trained in rungs
   32²→64²→128²→256². Keep it tiny — this must train in hours on a T4, not days. (Feasibility precedent:
   Schanz et al. did diffusion super-res of cosmological fields in 2D on modest hardware `[verified]`
   arXiv:2310.06929.)
3. **The measurement.** At each rung, compare generated vs true field with **three** statistics, not one:
   (i) cross-correlation coefficient r(k) vs true N-body; (ii) reduced bispectrum or the 1-point PDF;
   (iii) a topological stat (void-size function or a Minkowski functional). Define **k\*** = smallest scale
   where r(k) < 0.9 **and** a higher-order stat leaves its pre-set band.
4. **Two mandatory controls.** (a) *Null:* feed the trained model P(k)-matched Gaussian noise → any
   "structure" it adds calibrates the false-positive floor. (b) *Cross-suite:* recompute k\* on Quijote.
5. **Pre-registered pass/kill line** (write this down before step 3 results):
   - **PASS:** k\* exists, is > the truth's own resolution scale (not circular), and reproduces within ±1
     Fourier bin on the second suite; null test shows no invented structure on noise.
   - **KILL:** power spectrum unmatched at 64² after 2 weekends (intractable), OR k\* tracks the truth's
     grid resolution (uninterpretable), OR k\* is not reproducible across suites (suite-specific, not a
     general result).

If it PASSES, the earned next step is T5 (does a physics constraint push k\* higher?) — and *that* is the
kind of validated method that can justify asking for more compute/collaborators.

---

## 5. HONEST BOTTOM LINE

**Yes — one target is simultaneously mechanic-faithful, $0/T4-feasible, not-saturated, and honestly valuable
as an on-ramp: T1, the artifact-onset validation protocol** ("where does a generative field-evolver stop
telling the truth on a resolution ladder, and does it reproduce across two independent simulation suites?").
It keeps the owner's exact mechanic (field-on-grid → evolve → climb the resolution ladder → study emergent
structure), it runs on free CMD 2D maps, its ceiling is honestly a *systematics/validation* result rather
than a discovery, and — importantly — **no verifiable paper occupies the diagnostic-protocol niche** (every
citation the upstream search offered for "ML super-resolution hallucinates structure" was fabricated; see
§7). Its natural sequel, T5, converts it from a diagnosis into a *method*.

**Single most decisive supporting citation:** Schanz, List & Hahn (2023), *"Stochastic Super-resolution of
Cosmological Simulations with Denoising Diffusion Models"* — `[verified]` arXiv:2310.06929. It is decisive in
two ways at once: it **proves the pipeline is T4-feasible** (2D diffusion super-res of cosmological fields on
modest hardware) **and it marks the open edge** — it delivers the *method* and checks summary statistics, but
does not deliver a cross-suite, higher-order, artifact-onset *validation protocol*, which is exactly T1.

**Caveat the owner should hear plainly:** T1/T5 are *validation and method* wins, not fundamental physics.
The mechanic does **not** force you into purely saturated or artifact-only territory — but it does force
honesty about the ceiling: the reachable prize is "a systematics-robust method that could earn scale,"
never "a new law of dark matter/energy/gravity" solo and free. If the north star is a *discovery*, no target
here (or plausibly anywhere at $0/solo) clears it; if the north star is a *credible, defensible, publishable
on-ramp*, T1 clears it.

---

## 6. VERIFIED BIBLIOGRAPHY (every ID opened against export.arxiv.org/api)

**Methods — field evolution / super-resolution / emulation**
- `[verified]` arXiv:2010.06608 — Li et al., *AI-assisted super-resolution cosmological simulations* (2020).
- `[verified]` arXiv:2105.01016 — Ni et al., *AI-assisted super-resolution cosmological simulations II* (2021).
- `[verified]` arXiv:1811.06533 — He et al., *Learning to Predict the Cosmological Structure Formation* (D³M, 2018).
- `[verified]` arXiv:2010.02926 — Dai & Seljak, *Lagrangian Deep Learning …* (learns effective physical laws) (2020).
- `[verified]` arXiv:2207.05509 — Lanzieri, Lanusse & Starck, *Hybrid Physical-Neural ODEs for Fast N-body Simulations* (2022).
- `[verified]` arXiv:1904.12846 — Zamudio-Fernandez et al., *HIGAN: Cosmic Neutral Hydrogen with GANs* (2019).

**Methods — diffusion / flows for cosmological fields**
- `[verified]` arXiv:2310.06929 — Schanz, List & Hahn, *Stochastic Super-resolution … Denoising Diffusion Models* (2023).
- `[verified]` arXiv:2311.05217 — Rouhiainen et al., *Super-Resolution Emulation … 3D Conditional Diffusion Model* (2023).
- `[verified]` arXiv:2211.12444 — Mudur & Finkbeiner, *Can DDPMs generate realistic astrophysical fields?* (2022).
- `[verified]` arXiv:2312.07534 — Mudur et al., *Cosmological Field Emulation and Parameter Inference with Diffusion Models* (2023).
- `[verified]` arXiv:2403.10648 — Ono et al., *Debiasing with Diffusion: reconstruction of DM fields from galaxies with CAMELS* (2024).
- `[verified]` arXiv:2311.17141 — Cuesta-Lazaro & Mishra-Sharma, *A point cloud approach to generative modeling for galaxy surveys at the field level* (2023).
- `[verified]` arXiv:2502.17087 — Riveros et al., *Conditional Diffusion-Flow models for 3D cosmic density fields (f(R))* (2025).
- `[verified]` arXiv:2202.05282 — Dai & Seljak, *TRENF: Translation and Rotation Equivariant Normalizing Flow* (2022).
- `[verified]` arXiv:2306.04689 — Dai & Seljak, *Multiscale Flow for Robust and Optimal Cosmological Analysis* (2023).
- `[verified]` arXiv:2105.12024 — Rouhiainen et al., *Normalizing flows for random fields in cosmology* (2021).
- `[verified]` arXiv:2402.10997 — Andrianomena et al., *Cosmological multifield emulator* (2024).

**Weak lensing / field-level inference (adjacent)**
- `[verified]` arXiv:2606.31988 — Remy et al., *Joint inference of weak lensing convergence map and cosmology with diffusion models* (2026).
- `[verified]` arXiv:2511.16415 — Aoyama et al., *Denoising weak lensing mass maps with diffusion model and GAN* (2025).
- `[verified]` arXiv:2201.05561 — Remy et al., *Probabilistic Mass Mapping with Neural Score Estimation* (2022).
- `[verified]` arXiv:2109.10360 — Villaescusa-Navarro et al., *Robust marginalization of baryonic effects … field level* (2021).
- `[verified]` arXiv:2405.07903 — Jense et al., *A complete framework for cosmological emulation and inference with CosmoPower* (2024).

**Datasets**
- `[verified]` arXiv:1909.05273 — Villaescusa-Navarro et al., *The Quijote simulations* (2019). *(subsets downloadable; full suite is huge)*
- `[verified]` arXiv:2010.00619 — Villaescusa-Navarro et al., *The CAMELS project* (2020).
- `[verified]` arXiv:2109.10915 — Villaescusa-Navarro et al., *The CAMELS Multifield Dataset (CMD)* (2021). *(single-field subset ~few GB; full = 70 TB; T4-tractable in subset — recommended primary data)*
- `[verified]` arXiv:2007.14720 — Ishiyama et al., *The Uchuu Simulations: DR1* (2020). *(≈PB-scale; only tiny value-added subsets are laptop-tractable — spot-check only)*

---

## 7. QUARANTINE TABLE — fabricated / misattributed IDs from the upstream web-search layer

> Every ID below was **claimed** by the web-search layer to be a specific cosmology-ML paper. I opened each
> against the live arXiv API; the **real** paper at that ID is unrelated. **Do not cite these.** Their
> existence confirms the project's warning that the search layer fabricates citations, and it is why every
> ID in §6 was independently verified.

| Claimed (fabricated) title | ID | **Actual paper at that ID (verified)** | Verdict |
|---|---|---|---|
| "Deep Learning for Cosmology: Learning the Universe at High Resolution" | 1806.01282 | *Introducing RomulusC: A Cosmological Simulation of a Galaxy Cluster* (Tremmel et al.) | **misattributed** |
| "Super-Resolution 3D Dark Matter Simulations with Deep Learning" | 1904.09961 | *Nonsingular bouncing cosmology from general relativity* (Klinkhamer et al.) | **misattributed** |
| "Super-resolution cosmological simulations with GANs" | 2006.06620 | *From proprioception to long-horizon planning …* (an RL paper) | **misattributed** |
| "Assessing the reliability of super-resolution methods…" (+ a fabricated verbatim quote) | 2205.12945 | *Conformal optical black hole for cavity* (optics) | **fabricated, incl. fake quote** |
| "When neural networks frame cosmology: Super-resolution and halo finder biases" | 2101.02738 | *Synthesis of radioactive elements in novae and supernovae …* | **misattributed** |
| "Deep learning for super-resolution of cosmological simulations: Performance and challenges" | 2109.09760 | *Simulating the complexity of the dark matter sheet II* (Stücker et al.) | **misattributed** |
| "TRENF" (contradicting the real 2202.05282) | 2302.06630 | *Spin-3/2 and spin-2 charged massive states in a constant EM background* (particle physics) | **misattributed** |

**Meta-finding:** the *entire* set of citations the search layer offered for the theme **"ML
super-resolution hallucinates spurious/non-physical structure"** was fabricated (2205.12945, 2101.02738,
2109.09760). I could not verify a single dedicated paper on that exact framing. This **absence** is a
positive signal for Target T1 (an open, defensible wedge) — reported as a finding, not treated as proof of
non-existence (a dedicated venue paper may exist under different keywords; T1's pilot should re-check via
NASA ADS before any publication claim).
