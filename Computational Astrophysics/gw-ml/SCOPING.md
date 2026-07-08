# Lane: Machine-learning gravitational-wave (GW) analysis

> Per-project scoping for the **gw-ml** trunk of the Computational Astrophysics research map.
> Parent map: [`../landscape.CARM.md`](../landscape.CARM.md) — this turns CARM **§2.C** (GW ML)
> and **§5 item 5** into a concrete, solo, single-GPU project.
> Prior-art tags: `[verified]` = source opened this session via web_fetch; `[unverified]` = not opened.
> Sweep by researchAS, 2026-07-08.

## One-line idea
Enter gravitational-wave ML **cold, from open data**, by (a) submitting a detection pipeline to the
**MLGWSC-1** public benchmark and/or (b) reproducing + stress-testing **DINGO**-style neural posterior
estimation (NPE) on **GWOSC** events — and ship a **calibration / glitch-robustness study** as the
citable artifact. ML is the on-ramp; a rigorous *evaluation* angle is the wedge (see CARM §2.A).

---

## Bottom line (read this first)
- **This is the cleanest cold-start lane in CARM.** There is a *frozen public benchmark* (MLGWSC-1)
  with released data, code, and a scoring script — you can compete without joining LIGO/Virgo/KAGRA.
  `[verified]` arXiv:2209.11146.
- **Two realistic solo deliverables**, in rising order of effort:
  1. **A benchmark entry + eval study** on MLGWSC-1 (detection sensitivity vs false-alarm rate).
  2. **An NPE calibration/robustness study**: reproduce DINGO on a few GWOSC events and quantify
     posterior calibration + noise-nonstationarity robustness. `[verified]` arXiv:2106.12594.
- **Compute is feasible on one free GPU** *if you scope tightly* (short signals, one detector-noise
  regime, subset of the parameter space). Full O3-real-noise, 20 s precessing-waveform training is
  **not** free-GPU-friendly — that is the honest limit (see Tractability).
- **Collaboration door (CARM §2.C / §E):** the MLGWSC organizers (Schäfer, Nitz, Ohme, Messenger,
  Cuoco, Huerta et al.) and the DINGO group (Dax, Green, Buonanno) run open repos. A verifiable
  benchmark result + a PR is the warm intro.

---

## Prior-art / landscape
GW ML has three sub-areas; pick the one where an eval specialist adds the most:

| Sub-area | Maturity | Where a solo eval-minded person adds value | Source |
|---|---|---|---|
| **Detection** (signal-in-noise) | Benchmarked (MLGWSC-1) | New architecture *or* a careful FAR/sensitivity + glitch-robustness eval | `[verified]` 2209.11146 |
| **Parameter estimation** (NPE/SBI) | State-of-the-art = DINGO | Posterior **calibration** (coverage), OOD/noise-drift robustness | `[verified]` 2106.12594 |
| **Glitch / noise classification** | Active (Gravity Spy lineage) | Self-supervised front-end + labeled-noise robustness study | `[unverified]` — verify Gravity Spy dataset before citing |

**Why detection is benchmarked and hard to "win" outright:** MLGWSC-1 found the best ML search
reached **~95% of matched-filtering sensitive distance in simulated Gaussian noise** but only **~70%
in real O3a noise** at a false-alarm rate of one/month; ML only matched or beat classical searches at
*high* false-alarm rates (≥200/month). Translation: **real-noise, low-FAR detection is the open
problem**, and the paper explicitly lists research areas to close it. That list is your roadmap. `[verified]` 2209.11146.

**Why NPE (DINGO) is the hot method:** it replaces O(day) Bayesian sampling with a neural surrogate
posterior giving **~1 minute per event** inference, matching standard codes on 8 GWTC-1 events. It is
ML-native and its group ships an open codebase. The *evaluation* frontier (calibration under
noise-nonstationarity, importance-sampling correction, OOD events) is where a newcomer contributes
without out-training a Max-Planck group. `[verified]` 2106.12594.

---

## Closest prior work (arXiv-verified this session)
- **MLGWSC-1** — Schäfer, Zelenka, Nitz, He Wang, ... Messenger, Ohme (2022). *The first Machine
  Learning Gravitational-Wave Search Mock Data Challenge.* Phys. Rev. D **107**, 023021.
  Data + code: `github.com/gwastro/ml-mock-data-challenge-1`. `[verified]` https://arxiv.org/abs/2209.11146
- **DINGO** — Dax, Green, Gair, Macke, Buonanno, Schölkopf (2021). *Real-time gravitational-wave
  science with neural posterior estimation.* Phys. Rev. Lett. **127**, 241103. Code:
  `github.com/dingo-gw/dingo`. `[verified]` https://arxiv.org/abs/2106.12594
- **GWOSC** — Gravitational Wave Open Science Center: public strain data, event catalogs, tutorials,
  and the `gwpy` / `PyCBC` tooling ecosystem. `[verified]` https://gwosc.org/

> Note on CARM tags: CARM listed these as `[verified]` in June 2026; I re-opened all three this
> session (2026-07-08) and confirm the abstracts, journal refs, and code links above.

---

## Candidate contribution (choose ONE to ship)
1. **MLGWSC-1 detection entry + evaluation report** *(safest citable artifact).*
   - Train a compact CNN/ResNet or a self-supervised front-end on the challenge's Dataset 1–2
     (Gaussian / colored noise), evaluate with the official sensitivity-vs-FAR script.
   - **The paper is the *eval*, not just the score:** report sensitive distance vs FAR, ablate the
     front-end, and add a **glitch-robustness** slice (inject known glitch morphologies, measure FAR
     inflation). This directly answers the challenge's stated "reduce false-alarm rates" gap.
   - **Venue:** NeurIPS ML4PS workshop / PRD short. **Artifact:** public repo + reproducible eval.

2. **DINGO calibration & noise-drift study** *(higher method-credibility).*
   - Reproduce NPE on 2–4 GWTC-1 events using the open `dingo` code (or a lightweight normalizing-flow
     reimplementation on a **restricted** parameter set, e.g. aligned-spin, dominant mode only).
   - **Contribution = calibration:** measure posterior **coverage** (do 90% credible intervals contain
     truth 90% of the time?) on simulated injections, then test **robustness to noise nonstationarity**
     (train on one PSD, test on a drifted PSD). Report where amortized posteriors degrade and whether
     importance-sampling reweighting fixes it.
   - **Venue:** ML4PS / PRD. **Artifact:** calibration benchmark others can reuse.

**Recommended:** start with **#1** (frozen benchmark, unambiguous scoring, fastest to a citable
result), keep **#2** as the follow-on that opens the DINGO-group door.

---

## Tractability on one free GPU (Colab/Kaggle T4, 12–16 GB)
| Task | Free-GPU verdict | How to fit |
|---|---|---|
| MLGWSC-1 Dataset 1 (Gaussian noise), short signals | **Feasible** | 1 s–4 s segments, single detector, small CNN; generate training injections on the fly |
| MLGWSC-1 Dataset 4 (real O3a noise, 20 s, precession + higher modes) | **Not free-GPU-friendly** | Scope out; cite as the "future work" frontier |
| DINGO full reproduction (all params, 15D) | **Not free-GPU-friendly** | Restrict to aligned-spin / dominant-mode subset |
| NPE on restricted parameter set + calibration | **Feasible** | Normalizing flow on 4–6 parameters, simulated data, batch inference |
| Coverage / glitch-robustness eval | **Feasible (cheap)** | Inference-time only; the science is in the analysis, not the FLOPs |

**Honest constraints:** waveform generation (`PyCBC`/`LALSuite`) and PSD estimation are CPU-bound;
budget Colab CPU time and cache injections to disk. Session time limits mean **checkpoint often**.
Keep the *scientific* claim scoped to the regime you can actually train — an honest narrow result
beats an over-claimed broad one.

---

## What public/citable artifact this yields
- A **GitHub repo** with reproducible training + the official/your eval harness.
- A **short paper** (ML4PS / PRD): either a benchmark entry with a glitch-robustness eval, or a
  DINGO-style **posterior-calibration study**. Both are genuinely citable and portfolio-grade.
- A **defensible claim** ("ML detection sensitivity degrades X% under injected glitches of type Y at
  FAR Z" or "amortized NPE coverage drops under PSD drift of ΔdB"), not a leaderboard vanity number.

## How it opens collaboration doors (CARM §E/F)
- **MLGWSC organizers** run an open challenge repo — a well-documented entry + issue/PR is a direct,
  low-friction contact with a group spanning multiple GW collaborations.
- **DINGO group** (Dax/Green/Buonanno) maintains `dingo-gw` — a calibration finding or bug report is a
  co-authorship-track contribution.
- Feeds CARM's recommended sequence: artifact → PR → ML4PS submission → warm email → possible route
  into the broader GW-ML / A3D3 (real-time AI) community (CARM §2.B).

---

## Open verification debts (before committing)
- **Glitch/noise labels:** the Gravity Spy dataset (Zenodo) is the standard source for the
  glitch-robustness slice — **not opened this session; verify the current DOI + license** before
  citing or using. `[unverified]`
- **MLGWSC-1 data availability:** confirm the challenge datasets + scoring script are still downloadable
  from `github.com/gwastro/ml-mock-data-challenge-1` (abstract references it; repo not opened here). `[unverified]`
- **DINGO free-GPU footprint:** confirm the minimal training config (restricted parameters) actually
  fits a T4 — the paper's full networks have "millions of parameters" trained on cluster hardware. `[unverified]`
- **Newer MLGWSC iterations:** check whether an MLGWSC-2 / updated challenge exists as of 2026 before
  framing MLGWSC-1 as the current frontier. `[unverified]`
- **Confidence:** *High* that this is a real, open, cold-start-able lane; *Medium* on exact free-GPU
  training budgets until the configs are run.

---

### Bibliography (opened this session)
- MLGWSC-1 — https://arxiv.org/abs/2209.11146 · PRD 107, 023021 · code github.com/gwastro/ml-mock-data-challenge-1 `[verified]`
- DINGO (NPE for GW) — https://arxiv.org/abs/2106.12594 · PRL 127, 241103 · code github.com/dingo-gw/dingo `[verified]`
- GWOSC open data — https://gwosc.org/ `[verified]`
- Gravity Spy glitch dataset (Zenodo) — `[unverified]` (verify DOI before use)
