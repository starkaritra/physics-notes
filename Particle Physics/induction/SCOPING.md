# Lane: ML × Particle Physics — Model-Independent Collider Anomaly Detection

> Scoping + prior-art for the **particle-physics induction** trunk. Mirrors the black-hole
> `induction/` barbell ("ML conjectures, human proves / interprets"). See the arm map in
> [`../landscape.PPHY.md`](../landscape.PPHY.md) and the open-problem explainers in
> [`../theory/open-problems/`](../theory/open-problems/). Prior-art anchors arXiv-verified this session (2026-07-08).

## One-line idea
Use **unsupervised anomaly detection** (and, on the theory-forward face, **symbolic regression**) on
**public collider datasets** to build a **model-independent new-physics search** — a search that does
*not* assume a specific new particle — then either (Paper A) benchmark it on a community challenge, or
(Paper B) turn a discovered structure into an interpretable, defensible statement about the physics.
The compute is **laptop/single-GPU tractable**; the artifact is **citable** (a public challenge entry +
code). ML is the engine; the physics reach (or the interpretable law) is the credential.

## The barbell (one trunk, two faces)
Build **one** data + model pipeline on a public challenge dataset; publish two papers off it.

| Paper | Lean | Signal it sends | Venue | Ships? |
|-------|------|-----------------|-------|--------|
| **A** | ML-forward: "an unsupervised method achieves competitive model-independent sensitivity on [challenge]" | ML acumen | ML×science (ML4PS/NeurIPS workshop), or *SciPost Physics* | **High** (it's a benchmark measurement) |
| **B** | Physics-forward: take ONE anomaly/feature the method flags and give an **interpretable EFT / kinematic** explanation, ML demoted to a tool | phenomenology acumen | *Phys. Rev. D* / *JHEP* / *SciPost* | **Med** (interpretation isn't schedulable) |

Discipline (inherited from the sibling arm): **ship Paper A fully before touching B.** The shared trunk
is the pipeline; do not over-engineer it.

## Trunk-selection criterion (same test as the BH arm)
Pick the target by ONE test: **where can a solo author produce a defensible, citable artifact** —
a leaderboard-comparable result on a *public* challenge — **without** privileged detector data or a
collaboration's simulation stack. That is exactly what the two community challenges below provide.

## ✅ Two anchor datasets (both arXiv-verified this session)
1. **LHC Olympics 2020** — *A Community Challenge for Anomaly Detection in High Energy Physics.*
   **arXiv:2101.08320** `[verified]` (fetched this session; title confirmed). Provides "black-box"
   dijet datasets with hidden (or absent) signals; the canonical benchmark for **resonant** anomaly
   detection. `[verified]`
2. **Dark Machines Anomaly Score Challenge** — *Benchmark Data and Model Independent Event
   Classification for the LHC.* **arXiv:2105.14027** `[verified]` (fetched this session; title
   confirmed). Provides a large simulated multi-channel dataset and an "anomaly score" protocol for
   **model-independent** event classification (unsupervised/semi-supervised). `[verified]`

Both are **public, documented, and designed for exactly this kind of solo entry** — no beam-time, no
collaboration membership required.

## Prior-art verdict: PARTIALLY-COVERED (mature method, crowded benchmark, narrow real white-space)
- **Method × domain is NOT white-space — it is an established, active subfield.** Anomaly detection at
  the LHC (autoencoders, normalizing flows, CWoLa/"classification-without-labels", weak supervision,
  density estimation) is a *crowded, well-organized* research area with community challenges and
  reviews. A solo entry is a **contribution to a benchmark**, not the invention of a field. `[believed;
  strong — the two anchor papers are themselves community-challenge papers]`
- **The headline goal ("do model-independent anomaly detection") is solved-in-principle and crowded.**
  Re-implementing a standard autoencoder to "find anomalies" re-treads known ground → not publishable
  as novelty. `[believed]`
- **Real white-space is in the *fine structure*:** (a) *calibrated* significance / look-elsewhere and
  false-positive control for unsupervised searches; (b) *interpretability* — turning a flagged anomaly
  into an EFT operator or a kinematic feature a physicist can defend; (c) robustness to
  simulation/background mismodeling. These are where Paper B's "human interprets" step actually adds
  knowledge. `[believed open — verify against 2024–2026 literature, see debts]`
- **Net:** publishable **only** if the artifact either (i) beats/robustly matches the challenge
  baselines with a *quantified, honest* significance treatment, or (ii) provides an *interpretation*
  of a flagged structure that a targeted (model-dependent) analysis would have missed.

## Symbolic-regression face (the Paper-B engine)
For the physics-forward paper, the tool is **symbolic regression (SR)** — fitting a compact analytic
formula to data rather than a black-box function. A maintained, citable SR tool is **PySR**
(*Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl*, **arXiv:2305.01582**
`[verified]` this session). Target: rediscover/sharpen a **kinematic or EFT relation** the anomaly
detector's flagged events obey (e.g. an invariant-mass edge, an angular-distribution law, or an
effective-operator scaling), then *derive/justify* it. This is the direct analogue of the BH arm's
"SR conjectures → human proves" move. `[believed tractable]`

## Candidate artifacts (survive the prior art)
Ranked by solo feasibility × defensibility.

1. **Calibrated model-independent search on LHC Olympics** *(safest anchor)* — run a density-based or
   CWoLa-style resonant anomaly search on the public R&D/black-box sets; the *novel, valuable* piece is
   a **rigorous false-positive / look-elsewhere-effect (LEE) treatment** and a benchmarked
   significance, which many quick entries skip. Artifact = code + a short SciPost/workshop paper.
   `[believed open on the calibration angle]`
2. **Interpretable anomaly → EFT/kinematic law (Paper B)** — take one anomalous cluster flagged in (1)
   or in the Dark Machines data, use PySR + physics reasoning to extract the analytic feature driving
   it, and connect it to a SMEFT operator or a resonance hypothesis. Artifact = a phenomenology note.
   Higher-risk, higher-credential. `[believed open, verify]`
3. **Robustness / mismodeling stress-test** — quantify how background mismodeling degrades unsupervised
   sensitivity on the Dark Machines benchmark; propose a mitigation. Most "engineering," but honest and
   useful. `[guess — check for recent duplicates]`

## Tractability note
- **Data**: both challenge datasets are **public downloads**; sizes are laptop/single-GPU manageable
  (the Dark Machines set is larger but still workstation-scale). No detector access needed.
- **Compute**: autoencoders / normalizing flows / CWoLa classifiers train on a single consumer GPU;
  SR (PySR) runs on CPU. **Fully solo-tractable.** `[verified — by dataset/tool design]`
- **Toolkits**: `scikit-learn`, `PyTorch`/`TensorFlow`, normalizing-flow libraries, and `PySR`
  (arXiv:2305.01582 `[verified]`) — all open-source. Reference reweighting/analysis via public HEP-ML
  tutorials.

## How this trunk feeds the arm (cross-references)
- The **model-independent** philosophy is the ML counterpart to the phenomenology on-ramps in
  [`../landscape.PPHY.md`](../landscape.PPHY.md) §6.
- A flagged anomaly interpreted as new physics would touch the same operators discussed for the
  **B-anomalies** in [`../theory/open-problems/OP-flavor-and-ckm.md`](../theory/open-problems/OP-flavor-and-ckm.md)
  (SMEFT/WET), and the same "few-σ discipline" lesson emphasized for
  [`../theory/open-problems/OP-muon-g-2.md`](../theory/open-problems/OP-muon-g-2.md) — **calibrated
  significance is the whole game.**
- Symbolic regression as a conjecture engine mirrors the black-hole `induction/` trunk exactly (shared
  tool: PySR).

## Binding risk (what a 1-week spike must retire)
**R1 — Does the pipeline produce anything past a known baseline, with an honest significance?**
If the only output is "an autoencoder flags high-loss events" (known, uncalibrated), there is neither an
ML-forward benchmark win nor a physics-forward interpretation → no paper.
→ De-risk with a **1-week spike**: download the LHC Olympics R&D set, reproduce a *published baseline's*
sensitivity, and implement one LEE/false-positive calibration. If that reproduces + adds calibration,
the trunk is real.

## Risk & assumption ledger
| ID | Risk / assumption | Basis | L | I | One-way? | Cheapest test | Status |
|----|-------------------|-------|---|---|----------|---------------|--------|
| R1 | Pipeline only re-does a known baseline → no novelty | `[believed]` | Med | High | no | 1-wk reproduce-a-baseline + add calibration spike | open |
| R2 | The "calibration/LEE" white-space is already filled (2024–26) | `[believed]` | Med | High | no | targeted arXiv/INSPIRE sweep (debt below) | **open — not yet swept** |
| R3 | Paper B interpretation never materializes (anomalies are simulation artifacts) | `[believed]` | Med | High | no | check whether flagged features are physical vs. mismodeling | open |
| R4 | First paper typecasts author as "ML-for-HEP," not phenomenologist | `[believed]` | Med | Med | ~yes (sticky) | show Paper-B abstract to 1 pheno reader | open |

## Open verification debts (before committing)
- **Prior-art sweep NOT yet done** for the *specific* white-space (calibrated-significance /
  interpretable unsupervised searches, 2024–2026). The two anchor datasets are verified; the *novelty*
  of candidate artifacts #1–#3 is **asserted from the field's known shape, not from an exhaustive
  sweep** → treat as `[believed]`, not `[verified]`. Run a researchAS-style sweep on INSPIRE-HEP +
  arXiv `hep-ph`/`hep-ex`/`stat.ML` before locking a target.
- **Confirm challenge dataset access + licensing** (download links live, citation requirements).
- **Full-read** the two anchor papers' *evaluation protocols* so any benchmark claim is apples-to-apples
  (the LHC Olympics and Dark Machines use different metrics — resonant vs. anomaly-score).
- **For the SR/Paper-B face**, verify no existing paper already extracts the same interpretable law from
  these public datasets.

## Bottom line
A **laptop-tractable, citable** on-ramp exists via two **verified** public challenges (LHC Olympics
`arXiv:2101.08320`; Dark Machines `arXiv:2105.14027`). The field is **mature, not empty**, so the win is
**not** "do anomaly detection" but **"add calibrated significance and/or an interpretable physics
explanation"** — the "human interprets" half of the barbell. Retire R1 with a one-week
reproduce-a-baseline spike and R2 with a focused prior-art sweep before committing. `[believed — Med
confidence; datasets verified, white-space not yet swept]`
