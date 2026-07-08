# Lane: Evaluation suites / benchmarks for astronomy foundation models

> Per-project scoping for the **foundation-model-eval** trunk of the Computational Astrophysics
> research map. Parent map: [`../landscape.CARM.md`](../landscape.CARM.md) — this is CARM's
> **§2.A "best fit"** collaboration idea and **§5 item 1** solo project, i.e. **the specialist's WEDGE.**
> Prior-art tags: `[verified]` = source opened this session via web_fetch; `[unverified]` = not opened.
> Sweep by researchAS, 2026-07-08.

## One-line idea
Build the **standardized evaluation suite** that astronomy foundation models currently lack — a clean,
leakage-controlled set of downstream tasks + **calibration + OOD-robustness + scaling-law** probes —
on top of **The Multimodal Universe** (~100 TB, released for exactly this) and the **Polymathic AI**
model ecosystem. Whoever builds the benchmarks shapes the field (CARM §1.5).

---

## Bottom line (read this first)
- **This is the single highest-leverage project in CARM for this person.** The audience's day-job
  strengths — deep learning, 100 TB-scale data, *building eval harnesses* — are **rare in astro and
  highly valued**. Foundation-model *evaluation* is immature; the data and models are already public.
- **The raw material exists and is citable:** The Multimodal Universe ships ~100 TB of unified
  multimodal astro data **plus benchmark tasks**, accepted at **NeurIPS Datasets & Benchmarks**.
  `[verified]` arXiv:2412.02527. Polymathic AI openly releases scientific foundation models.
  `[verified]` polymathic-ai.org.
- **The eval-suite deliverable is genuinely novel white-space**, not a re-run: the field has *data* and
  *models* but no agreed, leakage-audited, calibration-aware evaluation standard. That gap is the paper.
- **Compute-light where it matters:** you **evaluate / fine-tune probes**, you don't pretrain a
  foundation model. Most of the work (leakage checks, calibration, OOD slices, linear-probe transfer)
  runs on a single free GPU. The scaling-law study is the only compute-heavier piece (scope it).
- **Collaboration door (CARM §2.A / §E):** these are **open, GitHub-driven** efforts (Multimodal
  Universe, Polymathic, Zoobot). You contribute a benchmark/eval *before* asking to join — a
  co-authorship magnet because few astronomers specialize in rigorous ML eval.

---

## Prior-art / landscape
Astronomy foundation models are mid-land-grab; the pieces that exist vs. what's missing:

| Layer | Status (2026) | Source |
|---|---|---|
| **Unified large-scale data** | Exists — Multimodal Universe, 100 TB, images+spectra+time-series+metadata, with baseline benchmark tasks | `[verified]` 2412.02527 |
| **Foundation models** | Exist / emerging — Polymathic AI releases cross-discipline scientific FMs; astro-specific models (AstroCLIP, AstroPT, Zoobot) in the wild | `[verified]` polymathic-ai.org ; `[unverified]` AstroCLIP/AstroPT/Zoobot papers |
| **Standardized evaluation suite** | **MISSING / immature** — no agreed leakage-audited, calibration-aware, OOD benchmark across models | This project |

**Why "eval" is the wedge, concretely.** The Multimodal Universe paper says it "include[s] a range of
benchmark tasks representative of standard practices" — i.e. it seeds tasks but does **not** claim a
rigorous, cross-model, leakage-controlled *evaluation standard* with calibration + OOD + scaling
analysis. That is exactly the ML-eval competency the audience has and astronomers usually don't. `[verified]` 2412.02527.

**Why it's a co-authorship magnet, not a lonely benchmark.** Polymathic's stated mission is to
"develop, train, and release such foundation models for use by researchers worldwide" — an eval suite
that makes their models *comparable and trustworthy* is directly useful to them and to every downstream
user. `[verified]` polymathic-ai.org.

---

## Closest prior work (verified this session)
- **The Multimodal Universe** — Multimodal Universe Collaboration (Audenaert, Bowles, Cranmer, Ho,
  Huertas-Company, Lanusse, Melchior, Walmsley, J. Wu, ... 2024). ~100 TB unified astro ML dataset +
  benchmark tasks. **NeurIPS Datasets & Benchmarks.** Code:
  `github.com/MultimodalUniverse/MultimodalUniverse`. `[verified]` https://arxiv.org/abs/2412.02527
- **Polymathic AI** (Flatiron Institute / Simons Foundation) — builds & openly releases cross-discipline
  scientific foundation models. `[verified]` https://polymathic-ai.org/

> Note on CARM tags: CARM tagged both `[verified]` in June 2026; I re-opened both this session
> (2026-07-08). The Multimodal Universe author list and NeurIPS D&B acceptance are confirmed from the
> arXiv record; the Polymathic mission statement is confirmed from its homepage.
>
> **Not re-verified this session (do not carry forward as verified):** AstroCLIP, AstroPT, and Zoobot
> (arXiv:2404.02973) were named in CARM but **not opened here** — tag them `[unverified]` until read.

---

## Candidate contribution — the eval suite (modular; ship the core first)
Design it as a versioned benchmark with these axes. **Ship axes 1–3 first** (highest value, lowest
compute); axes 4–5 are the follow-on.

1. **Downstream-task transfer battery.** Standardize a set of tasks from the Multimodal Universe
   (e.g. galaxy morphology, redshift regression, variable-star / transient classification) with fixed
   splits, **linear-probe + fine-tune** protocols, and one scoreboard across models.
2. **Leakage / contamination audit.** The most credible eval contribution: check train/test overlap
   across surveys, cross-matched object leakage, and metadata shortcut features. Publish a
   **leakage-controlled** split others must adopt to compare fairly. *(This is the ML-eval superpower
   astronomers rarely apply.)*
3. **Calibration suite.** For every task, report not just accuracy/RMSE but **calibration** (reliability
   diagrams, ECE, coverage of predicted intervals). Foundation-model outputs are widely reported but
   rarely calibration-audited in astro.
4. **OOD / distribution-shift robustness.** Evaluate under survey shift (train on survey A, test on B),
   instrument shift, and rare-class / long-tail slices. Report degradation curves.
5. **Scaling-law study** *(compute-heavier, scope carefully).* Measure downstream performance vs model
   size / pretraining data fraction for the models you *can* run — even a small, honest scaling curve is
   a citable contribution.

**Framing:** name it, version it, and release it as a `pip`-installable eval harness + leaderboard.
A named benchmark is what "shapes the field" (CARM §1.5) and what gets cited.

---

## Tractability on one free GPU (Colab/Kaggle T4)
| Component | Free-GPU verdict | How to fit |
|---|---|---|
| Download full 100 TB | **No** | Stream **subsets** via the HF/HuggingFace datasets loaders; pick 2–4 tasks, cache locally |
| Pretrain a foundation model | **No** | **Don't** — evaluate *released* models |
| Linear-probe transfer eval | **Yes (cheap)** | Freeze backbone, extract embeddings once, train linear heads on CPU/GPU |
| Fine-tune small heads / LoRA | **Yes** | Parameter-efficient fine-tuning on task subsets |
| Leakage audit + calibration + OOD | **Yes (cheap)** | Mostly data-bookkeeping + inference; the science is in the analysis |
| Scaling-law study | **Partial** | Limit to model sizes that fit a T4; report the honest range |

**Honest constraint:** the bottleneck is **data I/O and storage, not FLOPs**. Scope to a handful of
tasks and stream subsets. This project is *made* for a compute-poor eval specialist precisely because
the expensive part (pretraining) is already done by others.

---

## What public/citable artifact this yields
- A **named, versioned evaluation suite** (repo + `pip` package + leaderboard) for astronomy foundation
  models — leakage-audited splits, calibration + OOD protocols.
- A **NeurIPS ML4PS / RASTI (or NeurIPS D&B) paper** — the Multimodal Universe itself landed in NeurIPS
  D&B, establishing the venue fit for a companion *evaluation* benchmark. `[verified]` 2412.02527.
- **High citation potential:** benchmarks that define fair comparison get cited by every model paper
  that follows.

## How it opens collaboration doors (CARM §A/E)
- **Polymathic AI** and **Multimodal Universe** are open GitHub efforts with named maintainers (Cranmer,
  Ho, Lanusse, Walmsley, J. Wu ...). A well-built eval PR / benchmark is a direct, credible contribution
  that maintainers co-author with (CARM §4 step 2).
- **Mike Walmsley (Zoobot)** appears on the Multimodal Universe author list — a galaxy-morphology eval
  slice is a natural warm intro (CARM §3).
- This is CARM's recommended **first move**: ship the eval artifact, PR it, submit to ML4PS, and use it
  to email Polymathic/Walmsley (CARM §7).

---

## Open verification debts (before committing)
- **Re-verify the model zoo:** open the **AstroCLIP, AstroPT, and Zoobot 2.0 (arXiv:2404.02973)** papers
  and confirm public checkpoints + licenses before including them as eval targets. `[unverified]`
- **Data access mechanics:** confirm the Multimodal Universe HuggingFace loaders + task splits are live
  and that subset streaming works within Colab/Kaggle quotas. `[unverified]` (only the arXiv record was opened)
- **Existing eval efforts:** search for any 2025–2026 astro-FM benchmark paper that may already stake
  part of this claim (e.g. a "benchmarking astronomy foundation models" preprint) to avoid overlap. `[unverified]`
- **Leakage feasibility:** confirm cross-survey object IDs / cross-match tables needed for the leakage
  audit are available in the Multimodal Universe metadata. `[unverified]`
- **Confidence:** *High* that the wedge (eval immaturity + public data/models) is real; *Medium* on
  whether a competing eval benchmark has appeared very recently — resolve with a fresh literature sweep.

---

### Bibliography (opened this session)
- The Multimodal Universe (100 TB astro ML) — https://arxiv.org/abs/2412.02527 · NeurIPS D&B · code github.com/MultimodalUniverse/MultimodalUniverse `[verified]`
- Polymathic AI — https://polymathic-ai.org/ `[verified]`
- AstroCLIP / AstroPT / Zoobot 2.0 (arXiv:2404.02973) — `[unverified]` (named in CARM, not opened this session)
