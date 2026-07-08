# Lane: ESA Ariel Data Challenge — decoding exoplanet-atmosphere spectra

> Per-project scoping for the **exoplanet-ariel** trunk of the Computational Astrophysics research map.
> Parent map: [`../landscape.CARM.md`](../landscape.CARM.md) — this is CARM's **§2.E** door-opener and
> **§5 item 4** solo project. A Kaggle competition, solo-friendly, that **signals credibility to ESA.**
> Prior-art tags: `[verified]` = source opened this session via web_fetch; `[unverified]` = not opened.
> Sweep by researchAS, 2026-07-08.

## One-line idea
Enter the **ESA Ariel Data Challenge** (a NeurIPS-affiliated Kaggle competition) to infer **exoplanet
atmospheric properties + calibrated uncertainties** from simulated Ariel spectra — placing well, then
writing up the method as a **workshop paper / competition-proceedings artifact** that puts the
specialist's name in front of the ESA Ariel science team.

---

## Bottom line (read this first)
- **This is CARM's best *people*-network door on the solo track.** The challenge is run *with* the ESA
  Ariel mission team; a strong, written-up entry is a warm, verifiable intro to exoplanet scientists —
  exactly the "produce a public artifact → get named intro" pattern (CARM §4).
- **It's a real, recurring competition with published proceedings**, not a toy: NeurIPS-track editions
  ran in **2022** (arXiv:2206.14642) and **2024** (write-up arXiv:2505.08940), and a **2025** edition
  is live on Kaggle titled "NeurIPS - Ariel Data Challenge 2025." `[verified]`
- **The task is uncertainty-first, which fits the audience.** Prior editions score on **conditional
  density estimation** / **Gaussian log-likelihood** — i.e. the win comes from *calibrated posteriors*,
  not point predictions. That is an ML-eval/uncertainty person's home turf. `[verified]` 2206.14642, 2505.08940.
- **Free-GPU feasible** — Kaggle *is* the platform and provides free T4/P100 GPU sessions; prior
  strong entries used **tabular/feature-engineering + heteroskedastic uncertainty** models, not
  giant networks. `[verified]` 2505.08940.
- **Honest caveat:** leaderboards are competitive and the *marginal* score gains are small (the 2024
  write-up improved GLL by 11% and still stressed "inherent limitations of tabular modeling"). The
  citable win is the **method write-up + credibility**, not necessarily a gold medal. `[verified]` 2505.08940.

---

## Prior-art / landscape
Exoplanet atmospheric characterization is shifting **from sampling-based retrieval to ML** because
next-gen telescopes (JWST, Ariel) produce data faster than Monte-Carlo retrieval can process. The Ariel
challenge exists to find "a reliable and scalable method to perform planetary characterisation."
`[verified]` 2206.14642.

| Edition | What it asked | Scoring focus | Source |
|---|---|---|---|
| **NeurIPS 2022** | Quartile estimates *or* approximate distribution of key planetary properties from synthetic Ariel spectra | Conditional density estimation | `[verified]` 2206.14642 |
| **NeurIPS 2024** | Atmospheric composition from simulated spectra | **Gaussian Log-Likelihood (GLL)** — uncertainty matters "several percentage points" | `[verified]` 2505.08940 |
| **2025 (live)** | Decode exoplanet atmospheres (current edition) | On Kaggle | `[verified]` (title confirmed) |

**Key landscape insight (verified):** across editions the *decisive* lever is **uncertainty modeling**,
not raw predictive accuracy. The 2024 data-centric write-up states uncertainty estimation "plays a
crucial role in the GLL score, impacting performance by several percentage points," and that improving
raw modeling hit "inherent limitations of tabular modeling and feature engineering." `[verified]` 2505.08940.

**Implication for the specialist:** the differentiated entry combines (a) proper **signal transformation
/ detrending** of the spectral time series with (b) **well-calibrated heteroskedastic uncertainty** —
and the *write-up* leans into calibration analysis, which is publishable even at mid-leaderboard rank.

---

## Closest prior work (verified this session)
- **Ariel challenge landing page** — https://www.ariel-datachallenge.space/ → links to the live Kaggle
  competition. `[verified]`
- **Kaggle: "NeurIPS - Ariel Data Challenge 2025"** —
  https://www.kaggle.com/competitions/ariel-data-challenge-2025 (title confirmed; full rules/data page
  not fully rendered this session — verify data format on-site). `[verified title]`
- **ESA-Ariel Data Challenge NeurIPS 2022** — Yip, Waldmann, Changeat, Morvan, Al-Refaie, Edwards,
  Nikolaou et al. (2022). Synthetic spectra from the official ESA Ariel simulators; tracks for quartile
  estimates or approximate distributions. `[verified]` https://arxiv.org/abs/2206.14642
- **NeurIPS 2024 Ariel Data Challenge write-up** — Blanchard, Casino, Gierschendorf (2025).
  *Characterisation of Exoplanetary Atmospheres Using a Data-Centric Approach.* Documents feature
  extraction, signal transformation, heteroskedastic uncertainty, and the GLL scoring dynamics; a
  realistic model for the kind of paper this project yields. `[verified]` https://arxiv.org/abs/2505.08940

> Note on CARM tags: CARM tagged the Ariel challenge `[verified]` in June 2026. I re-opened the landing
> page and Kaggle page this session and additionally found + opened two arXiv write-ups (2206.14642,
> 2505.08940) that CARM did not cite — these strengthen the case with concrete scoring evidence.

---

## Candidate contribution (entry approach → artifact)
**Entry strategy (uncertainty-first, calibration-led):**
1. **Signal pipeline.** Detrend / transform the raw Ariel spectral time series (systematics removal,
   normalization) before modeling — the 2024 write-up flags signal transformation as a key axis. `[verified]` 2505.08940.
2. **Predict distributions, not points.** Output a full predictive distribution per target (mean +
   heteroskedastic variance, or a mixture / normalizing flow) to maximize the **Gaussian
   log-likelihood** score. This is the audience's strength.
3. **Calibrate explicitly.** Post-hoc calibration (temperature/variance scaling) tuned on a held-out
   split; verify coverage of predicted intervals. The challenge *rewards* this directly.
4. **Ensemble + robustness.** Blend a tabular/gradient-boosted model with a 1D-CNN/transformer over the
   spectral axis; report which regime each wins.

**The artifact = the write-up, framed around calibration.** Even a mid-leaderboard finish supports a
paper titled around *"calibrated uncertainty for exoplanet-spectrum retrieval"* — the 2024 team
published exactly such a write-up. Submit to **NeurIPS competition proceedings / ML4PS**, or an
**ECML/astro** venue (CARM §5 item 4).

---

## Tractability on one free GPU (Kaggle T4/P100 — the native platform)
| Task | Free-GPU verdict | How to fit |
|---|---|---|
| Full competition workflow | **Yes** | Kaggle provides free GPU sessions; the competition runs *on* Kaggle |
| Tabular / gradient-boosted baseline + uncertainty | **Yes (cheap)** | CPU/GPU both fine; strong prior baselines were tabular `[verified]` 2505.08940 |
| 1D-CNN / small transformer over spectra | **Yes** | Fits a T4; spectra are modest-dimensional vs images |
| Large ensembles / heavy hyperparameter sweeps | **Partial** | Kaggle weekly GPU-hour quota is the limit — checkpoint, prune sweeps |

**Honest constraints:** Kaggle imposes weekly GPU-hour quotas and session time limits; scope the sweep
budget accordingly. The prior evidence that **tabular + good uncertainty modeling is competitive** means
this does **not** require a big-compute model — a genuine advantage for a solo entrant. `[verified]` 2505.08940.

---

## What public/citable artifact this yields
- A **public Kaggle notebook + leaderboard entry** (verifiable, timestamped).
- A **method write-up** (NeurIPS competition track / ML4PS / ECML) — the 2022 and 2024 editions both
  produced arXiv papers, so the venue path is proven. `[verified]` 2206.14642, 2505.08940.
- A **credibility signal to ESA** exoplanet scientists (the challenge is run with the Ariel mission),
  which is the actual strategic payoff (CARM §2.E).

## How it opens collaboration doors (CARM §E)
- The challenge is **co-run with the ESA Ariel mission team** (Yip, Waldmann, Changeat et al. from the
  2022 organizing paper) — a strong, written-up entry is a direct, warm intro to that group. `[verified]` 2206.14642.
- Fits CARM's parallel track: enter Ariel *while* shipping a solo eval/GW artifact, and *while* watching
  the **NASA FDL** application window — together these form the "paper + portfolio + warm intros in
  ~6–9 months" sequence (CARM §7).

---

## Open verification debts (before committing)
- **2025 edition specifics:** the Kaggle overview/data/rules page did **not** fully render this session
  — verify the exact **task, target variables, scoring metric, data format, timeline, and prize/medal
  status** on-site before committing. `[unverified]` (only the page title was confirmed)
- **Deadline vs today (2026-07-08):** confirm whether the 2025 edition is still open or a 2026 edition
  has opened; enter the *current* live competition. `[unverified]`
- **IP/disclosure (CARM §6):** Kaggle submissions and public notebooks are **public disclosure** — if
  any method looks patentable, decide the track *before* posting (not legal advice; see CARM §6). Most
  challenge licenses assume open publication, which is fine for the citable-artifact goal here.
- **Data license:** confirm the competition data license permits the write-up/repo you intend to publish. `[unverified]`
- **Confidence:** *High* that Ariel is a real, recurring, solo-friendly, ESA-credibility door with a
  proven paper path; *Medium* on the 2025/2026 edition's exact rules until the live page is read in full.

---

### Bibliography (opened this session)
- Ariel Data Challenge landing — https://www.ariel-datachallenge.space/ `[verified]`
- Kaggle "NeurIPS - Ariel Data Challenge 2025" — https://www.kaggle.com/competitions/ariel-data-challenge-2025 `[verified title]`
- ESA-Ariel Data Challenge NeurIPS 2022 — https://arxiv.org/abs/2206.14642 `[verified]`
- NeurIPS 2024 Ariel write-up (data-centric) — https://arxiv.org/abs/2505.08940 `[verified]`
