# Computational Astrophysics — Research Map (CARM)

**For:** an ML / large-scale-data / evaluation specialist who wants substantial, publishable work in computational astrophysics, with a realistic path into big collaborations (NASA-affiliated, CERN, Fermilab, ESA, and the survey/GW collaborations) and industry partners (NVIDIA / Google / Intel). Optimizing for **collaboration-track papers** (co-author is fine) **and a foot in the door** — plus a separate menu of **solo projects**.

**Date of research:** June 2026. **Citation rule used here:** `[verified]` = I opened the page and confirmed it; `[confirm]` = strongly expected but I did not open it this session, so check the link before relying on it.

---

## Executive Summary (read this first)

- **Your edge maps cleanly onto a real, hot frontier.** "Foundation models for astronomy" + "ML evaluation/benchmarking" is exactly what large astro groups are short-staffed on. Your day-job strengths (deep learning, 100TB-scale data, building eval harnesses) are *rare* in astro and *highly* valued. This is your wedge. `[verified]` (Multimodal Universe, Polymathic AI below)
- **The fastest door-openers are open data challenges and AI accelerators**, not cold emails. Win/place in a public challenge → you have a verifiable artifact → collaboration invites follow. Best matches: **NASA Frontier Development Lab** (industry-partnered AI sprints), **ESA Ariel Data Challenge** (Kaggle), **SKA Science Data Challenges**, **MLGWSC** (gravitational-wave ML benchmark), **Dark Machines / LHC anomaly** challenges. `[verified]` for FDL existence, Ariel, MLGWSC, Dark Machines.
- **Real-time AI + physics is a funded, industry-adjacent niche** via the **A3D3 Institute** (real-time AI for high-energy physics, multi-messenger astrophysics) and **CERN openlab** (industry co-development with NVIDIA/Google/Intel). Both are natural homes for someone who thinks about throughput, latency, and serving at scale. `[verified]`
- **Recommended first move:** pick ONE solo project from §5 that produces a public, citable artifact (a benchmark or a fine-tuned model), ship it to an **ML4PS / ML4Astro workshop**, and *simultaneously* apply to **FDL** and enter the **Ariel** challenge. That sequence yields a paper, a portfolio piece, and warm intros within ~6–9 months.

---

## 1. Domain Snapshot — where the field is

Computational astrophysics has split into a few high-activity lanes where ML/data skills dominate:

1. **Large optical surveys** (billions of objects, time-domain): **Vera C. Rubin Observatory / LSST** is starting its 10-year survey — "the first motion picture of the Universe," 800 images per sky location, the largest digital camera ever built. The bottleneck is *not* hardware; it's classifying and characterizing the flood of objects. `[verified]` https://www.lsst.org/about
2. **Radio astronomy at scale**: **SKAO** (Square Kilometre Array) and precursors (MeerKAT, ASKAP) generate data volumes that *force* ML (source finding, RFI flagging, deconvolution).
3. **Gravitational-wave & multi-messenger**: LIGO/Virgo/KAGRA — detection in noise, glitch classification, and **simulation-based inference** for parameter estimation. Open data exists for outsiders. `[verified]` https://gwosc.org/
4. **Cosmology from simulations**: inferring cosmological parameters straight from simulated/observed maps with neural networks (the **CAMELS** simulation suite is purpose-built for this). `[verified]` https://arxiv.org/abs/2010.00619
5. **Foundation models for astronomy**: the field is mid-land-grab on multimodal/self-supervised models trained across telescopes and data types. Whoever builds the *benchmarks* shapes the field. `[verified]` https://arxiv.org/abs/2412.02527 ; https://polymathic-ai.org/

**Maturity:** ML adoption is past "novelty" and into "production pipeline," but **evaluation, reproducibility, and standardized benchmarks are immature** — which is precisely where an eval-minded engineer adds outsized value.

---

## 2. Collaboration Ideas (pick-up / contribute) — ranked by fit

### A. Foundation models & benchmarks for astronomy  ★ best fit
- **What's open:** The community just released **The Multimodal Universe** — ~100TB of astronomical data unified for large-scale ML — explicitly to enable foundation models. `[verified]` https://arxiv.org/abs/2412.02527 . The group **Polymathic AI** (Flatiron Institute) builds cross-discipline scientific foundation models and releases them publicly. `[verified]` https://polymathic-ai.org/
- **Your contribution:** standardized **evaluation suites** (downstream tasks, leakage checks, calibration, robustness/OOD), data-quality tooling, and scaling-law studies. This is a co-authorship magnet because few astronomers specialize in rigorous ML eval.
- **Why it's a door:** these are open, GitHub-driven efforts — you contribute *before* asking to join.

### B. Real-time / accelerated AI for physics  ★ strong fit + industry-adjacent
- **A3D3 Institute** (NSF-funded): real-time AI at scale for **high-energy physics, multi-messenger astrophysics, and neuroscience**, including FPGA/ASIC deployment of ML. `[verified]` https://a3d3.ai/
- **CERN openlab**: 23-year framework where **industry (incl. NVIDIA/Google/Intel-class partners) co-develops** computing/ML with CERN researchers. `[verified]` https://openlab.cern/
- **Your contribution:** low-latency inference, model compression/quantization, serving pipelines — your software/eval instincts transfer directly. Tooling like `hls4ml` (ML→FPGA) lives in this world. `[confirm]` https://fastmachinelearning.org/hls4ml/

### C. Gravitational-wave ML  ★ good fit, clean open-data on-ramp
- **Open benchmark to enter cold:** **MLGWSC-1**, the first Machine-Learning Gravitational-Wave Search Mock Data Challenge — a public, citable benchmark you can attack without being a collaboration member. `[verified]` https://arxiv.org/abs/2209.11146
- **Hot method:** **DINGO** — real-time GW parameter estimation via **neural posterior estimation** (amortized simulation-based inference). State-of-the-art and ML-native. `[verified]` https://arxiv.org/abs/2106.12594
- **Open data:** **GWOSC** (Gravitational Wave Open Science Center) — full public strain data + tutorials. `[verified]` https://gwosc.org/
- **Your contribution:** detection pipelines, glitch/noise classification, SBI calibration & benchmarking.

### D. Survey collaborations (Rubin/LSST, DESI, Euclid, SKA)  ★ higher commitment, biggest names
- **On-ramps:** open data challenges and working groups rather than direct membership. **SKA Science Data Challenges** (source finding etc.) are public competitions. `[confirm]` https://www.skao.int/ (find current "Science Data Challenges" page — the deep link 404'd this session)
- **Photometric classification:** **PLAsTiCC** (and its successor ELAsTiCC) — the canonical open Rubin-style transient-classification dataset on Kaggle. `[verified]` https://www.kaggle.com/c/PLAsTiCC-2018
- **Your contribution:** photometric redshifts, deblending, transient classification, anomaly detection. Strong challenge results → invitations onto collaboration papers.

### E. NASA / ESA AI accelerators  ★ best *people*-network door
- **NASA Frontier Development Lab (FDL)** — an applied-AI research accelerator (intense ~8-week sprints) pairing researchers with **industry partners (Google Cloud, NVIDIA, Intel, etc.)** on NASA/ESA problems (heliophysics, exoplanets, lunar, astronaut health, etc.). `[verified for existence + partner model]` https://fdl.ai/ (confirm current year's themes & application window on-site).
- **ESA Ariel Data Challenge 2025** — decode exoplanet atmospheres; runs on **Kaggle**, perfect for a solo entry that signals credibility to ESA scientists. `[verified]` https://www.ariel-datachallenge.space/ → https://www.kaggle.com/competitions/ariel-data-challenge-2025

### F. CERN / Fermilab physics-adjacent ML
- **Dark Machines Anomaly Score Challenge** — model-independent (new-physics) anomaly detection benchmark; the methods transfer directly to *astronomical* anomaly/novelty detection. `[verified]` https://arxiv.org/abs/2105.14027
- **Fermilab** anchors cosmology surveys (DES, DESI) and CMB-S4; ML for cosmological parameter inference and detector data is active. `[confirm]` https://www.fnal.gov/

---

## 3. People & groups to reach out to

> Approach: contribute to their open repo / enter their challenge *first*, then email with the artifact in hand. Verify each person's **current** affiliation and contact on the linked page before reaching out.

| Person / Group | Area | Why them | Source |
|---|---|---|---|
| **Polymathic AI** team (Flatiron Institute / Simons Foundation) | Scientific foundation models, Multimodal Universe | Open, collaborative, eval-hungry; your exact wedge | `[verified]` polymathic-ai.org |
| **Mike Walmsley** (Zoobot / Galaxy Zoo; Univ. of Toronto / Oxford lineage) | Galaxy-morphology deep learning, foundation models for galaxies | Maintains an open, welcoming codebase you can extend into a paper | `[verified]` github.com/mwalmsley/zoobot ; arxiv 2404.02973 |
| **Maximilian Dax & Stephen Green** (DINGO; Max Planck Institute lineage) | Simulation-based inference for GW | Leading ML-native PE; clear methods to extend/benchmark | `[verified]` arxiv 2106.12594 |
| **Francisco Villaescusa-Navarro** (Flatiron) | CAMELS simulations, ML cosmology | CAMELS is *built* for ML people; low barrier to first results | `[verified]` arxiv 2010.00619 |
| **A3D3 Institute** leadership (multi-institution: UW, MIT, Caltech, UIUC, etc.) | Real-time AI for HEP + multi-messenger astro | Funded, hardware/ML co-design, industry-adjacent | `[verified]` a3d3.ai |
| **CERN openlab** programme office | Industry–CERN ML co-development | Formal channel to NVIDIA/Google/Intel-style collaboration | `[verified]` openlab.cern |
| **NASA FDL / Trillium Technologies** organizers | AI accelerator sprints | The single best curated intro to NASA + industry mentors | `[verified existence]` fdl.ai |

*(Affiliations above reflect the groups' public pages/papers; people move — confirm before contacting.)*

---

## 4. How an outside ML person actually gets onto collaboration papers

1. **Produce a public artifact** (challenge result, benchmark, or fine-tuned model on open data). Verifiable > credentialed.
2. **Open a PR / issue on the group's repo** (Polymathic, Zoobot, DINGO, hls4ml) with a real improvement. Maintainers co-author with contributors who deliver.
3. **Enter the open challenges** (Ariel, MLGWSC, SKA SDC, PLAsTiCC/ELAsTiCC, Dark Machines). Placing → workshop paper → named intro.
4. **Apply to FDL** for the curated, industry-mentored route (this is where NVIDIA/Google/Intel collaboration is literally the format).
5. **Submit to an ML4Astro / ML4PS workshop** (NeurIPS *Machine Learning and the Physical Sciences*, ICML/ECML astro tracks) — friendly to newcomers and full of collaboration leads. `[confirm]` ml4physicalsciences.github.io

---

## 5. Individual (solo) project scope — ship one of these

Each is doable by one person, on public data, ~1 GPU, with a real venue. Pick based on appetite.

1. **Astronomy foundation-model *evaluation* benchmark.** Build a clean, leakage-controlled downstream-task + calibration + OOD suite for existing astro foundation models (Multimodal Universe / AstroCLIP / AstroPT). *Your eval superpower; high citation potential.* Data: `[verified]` arxiv 2412.02527. Venue: NeurIPS ML4PS / RASTI. Compute: low–moderate.
2. **Galaxy morphology with Zoobot fine-tuning** on a new task (e.g., rare morphologies / mergers) + an uncertainty-quality study. Data/code: `[verified]` github.com/mwalmsley/zoobot. Venue: MNRAS/RASTI workshop. Compute: low (Colab-friendly).
3. **Photometric transient classification** on PLAsTiCC/ELAsTiCC with a modern time-series transformer + calibration analysis. Data: `[verified]` kaggle.com/c/PLAsTiCC-2018. Venue: ML4PS. Compute: moderate.
4. **Exoplanet atmosphere retrieval — ESA Ariel Data Challenge 2025.** Enter to place; write up the method. Data: `[verified]` kaggle.com/competitions/ariel-data-challenge-2025. Venue: challenge proceedings + ECML. Compute: moderate.
5. **GW search / glitch classification on MLGWSC-1 + GWOSC** with a self-supervised front-end. Data: `[verified]` arxiv 2209.11146 ; gwosc.org. Venue: ML4PS / PRD. Compute: moderate.
6. **Simulation-based inference for cosmology on CAMELS** — map fields → cosmological parameters; study robustness to "nuisance" astrophysics. Data: `[verified]` arxiv 2010.00619. Venue: ML4PS / ApJ. Compute: moderate.
7. **Anomaly / novelty detection in surveys** — self-supervised embeddings + outlier scoring to surface rare objects; port Dark Machines-style model-independent methods to astro. Data: `[verified]` arxiv 2105.14027 (method) + a survey set. Venue: ML4PS. Compute: low–moderate.
8. **Exoplanet vetting from TESS/Kepler light curves** — robust false-positive rejection + uncertainty. Data: `[confirm]` MAST / exoplanetarchive.ipac.caltech.edu. Venue: AJ/RASTI. Compute: low.
9. **Radio source finding on SKA Science Data Challenge data.** Data: `[confirm]` skao.int SDC pages. Venue: challenge + MNRAS. Compute: moderate.
10. **Real-time / edge inference for triggers** (latency-optimized model, quantization, FPGA via hls4ml). *Most patent-leaning* (see §6). `[confirm]` hls4ml. Venue: A3D3-adjacent / ML systems venue. Compute: moderate.

---

## 6. Patent / IP scope (and a warning)

- **Where patentable angles actually live:** *systems/methods*, not scientific discoveries — e.g., a novel **real-time inference pipeline** for detector triggers, an **on-board/edge data-compression** scheme for telescope/satellite downlink, or a hardware-aware **FPGA/ASIC ML** method (the A3D3 / hls4ml world). Items 7 and 10 in §5 are the best candidates.
- **Hard warning (not legal advice):** **public disclosure can bar patent rights.** Some jurisdictions have *no* grace period; the US grants only a limited one. If you think something is patentable, **file (or keep it confidential) BEFORE** posting a preprint, pushing a public repo, or entering a challenge with open submissions. **Consult a patent attorney** early — and note that most challenge/collaboration data licenses assume open publication, which conflicts with IP-first goals. Decide the track per-project up front.

---

## 7. Recommended sequence (next ~6–9 months)

1. **Weeks 0–2:** choose ONE solo project (recommend **#1 eval benchmark** or **#3 PLAsTiCC** — both lean on your strengths and need little astro background). Verify the dataset links.
2. **Weeks 2–8:** ship the artifact (public repo + short paper). Open a PR to the relevant group's repo.
3. **In parallel:** enter the **Ariel** challenge; watch for the **FDL** application window and apply.
4. **Month 3:** submit to **NeurIPS ML4PS** (or the next ML4Astro workshop).
5. **Months 3–6:** use the artifact to email 2–3 people from §3 (Polymathic, Walmsley, A3D3) with a concrete "here's what I built, can I help on X."

---

## 8. Quality Checks & Caveats

- **Verified vs. confirm:** All `[verified]` links were opened this session. Items tagged `[confirm]` (SKA SDC deep link, FDL current-year themes, MAST/exoplanet archive, hls4ml, ML4PS site, Fermilab) are standard and almost certainly live, but open them before citing.
- **Affiliations drift:** people in §3 are named from their public pages/papers; verify current institution/contact before outreach.
- **Two background research agents (cosmology surveys, GW ML) could not be retrieved** in this environment, so this report is built only from sources I personally opened — it is solid but not exhaustive. Good next-pass additions to verify: AstroCLIP & AstroPT papers, Euclid/DESI ML working-group pages, Gravity Spy Zenodo dataset, and the current SKA SDC3 results.
- **Confidence: Medium-High** on the *landscape and entry points* (multiple verified primary sources across all lanes); **Medium** on *specific people's current roles* and on FDL's exact 2026 themes/timeline (verify on-site).

---

### Bibliography (opened this session = [verified])
- Rubin/LSST overview — https://www.lsst.org/about `[verified]`
- The Multimodal Universe (100TB astro ML) — https://arxiv.org/abs/2412.02527 `[verified, title/abstract page]`
- Polymathic AI — https://polymathic-ai.org/ `[verified]`
- A3D3 Institute — https://a3d3.ai/ `[verified]`
- GWOSC open data — https://gwosc.org/ `[verified]`
- DINGO (neural posterior estimation for GW) — https://arxiv.org/abs/2106.12594 `[verified]`
- MLGWSC-1 challenge — https://arxiv.org/abs/2209.11146 `[verified]`
- Dark Machines anomaly challenge — https://arxiv.org/abs/2105.14027 `[verified]`
- CAMELS project — https://arxiv.org/abs/2010.00619 `[verified]`
- CERN openlab — https://openlab.cern/ `[verified]`
- ESA Ariel Data Challenge — https://www.ariel-datachallenge.space/ + https://www.kaggle.com/competitions/ariel-data-challenge-2025 `[verified]`
- Zoobot (galaxy morphology) — https://github.com/mwalmsley/zoobot ; Zoobot 2.0 https://arxiv.org/abs/2404.02973 `[verified]`
- PLAsTiCC classification — https://www.kaggle.com/c/PLAsTiCC-2018 `[verified]`
- NASA Frontier Development Lab — https://fdl.ai/ `[verified existence/partner model]`
- hls4ml — https://fastmachinelearning.org/hls4ml/ `[confirm]`
- ML4PS workshop — https://ml4physicalsciences.github.io/ `[confirm]`
