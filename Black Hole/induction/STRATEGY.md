# Induction — Strategy & Positioning

> Captured by discussAS. Paste-ready for a future `decisions.md`. This file holds the
> **strategy** the two lanes share; each lane folder holds its own **scoping + prior-art**.

## North star
Genuine **discovery / advancement of understanding** in black-hole information & entropy —
not an applied-ML demo. ML is the engine; the physics is the destination.

## The decision (locked)
- **Identity:** undecided between "theoretical physicist who uses ML" vs "ML-for-fundamental-physics
  specialist." Under that uncertainty the chosen move is **maximize optionality** → a **barbell**.
- **Multiple papers are acceptable**, so we buy both doors instead of betting one.

## The barbell (one trunk, two faces)
Build **one** toy-model + numerics engine, publish two papers off it leaning opposite directions.
~1.4× the work, not 2×, because the substrate is shared.

| Paper | Lean | Signals | Venue | Confidence it ships |
|-------|------|---------|-------|---------------------|
| **A** | ML-forward: "ML discovers structure in [trunk] data" (symbolic regression / conjecture-gen) | ML acumen | ML or ML×physics | **High** (it's a measurement) |
| **B** | Theory-forward: take ONE relation A surfaced and **derive it analytically**, ML demoted to a footnote | theory acumen | physics (PRD/JHEP/SciPost) | **Med** (derivations aren't schedulable) |

Discipline: **ship Paper A fully before touching B.** "Multiple papers" becomes "zero papers"
if the shared trunk gets over-engineered.

## Trunk selection criterion
Pick the trunk by ONE test: **where can a solo author plausibly carry out a real analytic
calculation** — because that calculation *is* Paper B and *is* the theory credential.
Grand-but-thin-core lanes (islands, bulk reconstruction) are rejected on this test.

Two candidate trunks under evaluation (see lane folders):
- `holographic-complexity/` — random quantum circuits; complexity growth / saturation / switchback.
  Laptop-trivial data, rich *calculable* analytic structure.
- `page-curve-corrections/` — random pure states / SYK; subleading & finite-size entropy corrections.
  Cleanest conjecture→derive pivot; ED gets heavy past N≈30.

## Binding risk (what the spike must retire)
**R1 — Does the ML find anything NOT already in closed form, and can a human derive a piece of it?**
If the only honest output is "ML fit a curve to known physics," there is no theory pivot.
→ De-risked by (a) the researchAS prior-art sweeps (in progress, one per lane) and
(b) a 1-week symbolic-regression spike on whichever trunk survives the sweep.

## Risk & assumption ledger
| ID | Risk / assumption | Basis | L | I | One-way? | Cheapest test | Status |
|----|-------------------|-------|---|---|----------|---------------|--------|
| R1 | ML only re-discovers known closed forms → no theory pivot | [believed] | Med | High | no | 1-wk symbolic-regression spike | open |
| R2 | Chosen frontier's open sub-question is already solved analytically | [believed] | Med | High | no | researchAS prior-art sweep | **retired (both swept 2026-06-21)** |
| R3 | First papers typecast author as "ML-for-science," not theorist | [believed] | Med | High | ~yes (sticky) | show theory-forward abstract to 1 theorist | open |
| R4 | No analytic core achievable solo → theory acumen stays invisible | [believed] | Med | High | no | 1-wk spike: derive a toy result WITHOUT the ML | open |
| R5 | Solo path never reaches the theory community (no co-author) | [believed] | Med | High | no | pitch 3 holography/QG groups, measure replies | open |

## Prior-art verdict (both lanes swept, arXiv-verified)
Both lanes are **PARTIALLY-COVERED**: the *method* ("ML conjectures → human proves") is established
(cite, don't claim), and the *easy/headline* targets are already proven in closed form. Each lane has
**narrow but real white-space in the fine structure** — that's where the analytic core must live.

| | holographic-complexity | page-curve-corrections |
|--|------------------------|------------------------|
| Headline target status | Linear-growth→saturation is a **theorem** (HFKEH 2022) | Page average+variance **exact** (Page/Sen/Wei) |
| Method-pairing in lit | **empty** (SR×complexity-growth = 0 hits) | **empty** (SR×entanglement-entropy = 0 hits) |
| Best open core | finite-size correction to growth **slope** c(n) | **1/N** correction to SYK eigenstate-entropy coeff |
| Data gen cost | **laptop-trivial** (Clifford/stabilizer proxies) | ED to N≈32 (laptop→small cluster) |
| Solo-provable safe result | slope correction via design/Nielsen geometry | charge-constrained random-state theorem |
| Analytic toolkit | Nielsen geometry, k-designs, Lieb–Robinson | RMT exact sums, G–Σ Schwinger–Dyson fluctuations |
| Net risk/reward | lower-risk data, bounded proof | higher ceiling (SYK), heavier machinery |

**Discussion lean:** **holographic-complexity** as the first trunk — cheapest data, a *bounded
provable* anchor (slope correction), cleanest "ML conjectures, human proves" narrative. Hold
**page-curve/SYK** as the higher-ceiling second trunk once the loop is proven. `[believed — Med]`

## Open follow-ups
- Trunk lock: lean holographic-complexity; user to confirm.
- Verification debts before committing (per lane SCOPING.md): retry Semantic Scholar/INSPIRE
  (both sweeps hit rate-limits → only arXiv-abstract coverage, no second index), full-read the
  flagship theorem papers' discussion sections.
- Decide whether to pursue a theory co-author (S3) in parallel — biggest real-world leverage
  for "venturing into pure theory," but not unilaterally executable.
