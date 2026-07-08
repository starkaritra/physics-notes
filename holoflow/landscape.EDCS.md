# Prior-Art / Feasibility Kill-Sweep — Emergent-Dimension Cosmology via Diffusion (acronym: **EDCS**)

**Date:** 2026-07-06 · **Owner:** Applied Scientist, $0 solo, free single-GPU (Colab/Kaggle T4)
**Mandate:** try to KILL the idea; if it survives, find the one falsifiable foothold that could be a *fundamental* discovery (not a methods paper, not a re-demo of a known analogy). No softening.

> **Plain-language note:** every technical term is glossed in parentheses on first use. Each subsection leads with the bottom line, then the evidence. Every citation was personally opened via the arXiv API and tagged `[verified]`. Fabricated citations fed in by an earlier web-search layer are quarantined in §7.

---

## Executive Summary

**Verdict: the grand idea is DEAD as a fundamental-discovery target for a $0 solo effort. Confidence: HIGH.**

- The **foundation is not load-bearing.** The chain the idea rests on — "denoising depth = renormalization-group (RG) scale = holographic radial dimension = a real emergent spacetime dimension" — is a sequence of links that are, at best, *demonstrated only in hand-constructed settings* and, at worst, *loose metaphor*. The links **do not compose** into a proven physical statement (§1).
- **Core Question 1 (depth ↔ scale) is essentially already answered** in the direction that is actually well-posed: diffusion-model "time" corresponds to a **spatial-scale / coarse-graining** direction (an RG flow), and this has already been formalized *and applied to cosmology fields* (§2). The version the owner hopes for — depth as a newly *discovered* physical dimension tracking cosmic time/redshift — **conflates two physically different "depths"** (scale-flow vs. time-evolution) and is not well-posed.
- **Core Question 2 (rediscover equations) works, but has never produced new fundamental physics.** Symbolic regression reliably *re-derives known* laws and occasionally finds *new empirical fitting formulas* (e.g., a dark-matter halo relation), but **no published equation-discovery result has ever yielded a new law of nature** (§3). A "residual" is overwhelmingly more likely to be systematics than new physics, and no method distinguishes the two.
- **The holography route is doubly blocked.** The usable, theorem-grade holography is **anti-de Sitter (AdS)**; our accelerating, dark-energy universe is **de Sitter (dS)-like**, and **dS holography remains fundamentally unsettled** (non-unitary duals, instabilities) (§4).
- **A $0 falsifiable experiment exists, but its ceiling is a methods / negative-result note**, not a discovery (§5).

**Single most decisive piece of evidence:** the diffusion ⇔ RG correspondence is *already* formally constructed (Cotler–Rezchikov, arXiv:2308.12355 `[verified]`; Masuki–Ashida, arXiv:2501.09064 `[verified]`) **and already applied to cosmological dark-matter/weak-lensing fields** (Wavelet Conditional RG, Marchand–Ozawa–Biroli–Mallat, arXiv:2207.04941, *Phys. Rev. X* 13, 041038 `[verified]`). So "emergent dimension via diffusion" is a **re-description of the RG scale direction that is already published** — and the upgrade to genuine holographic geometry needs dS holography, which does not exist in usable form.

---

## 1. IS THE FOUNDATION LOAD-BEARING OR METAPHOR?

**Bottom line: every link is either "demonstrated only when you hand-build the system to have that structure" or "contested analogy." None is a theorem that applies to a generic trained model, and the holographic links silently assume AdS.** This section alone kills the discovery hope.

Legend: **THEOREM** (proven, general) · **DEMONSTRATED-IN-CONSTRUCTION** (real numerical/formal correspondence, but only for a purpose-built model) · **METAPHOR/CONTESTED** (suggestive, disputed, or not general).

| Claimed connection | Status | Evidence (all `[verified]`) |
|---|---|---|
| **(a) Diffusion models ⇔ RG flow / coarse-graining** | **DEMONSTRATED-IN-CONSTRUCTION.** True *by construction* when you define the noising process to *be* a chosen RG scheme; **not** automatic for an off-the-shelf trained diffusion model. | Sohl-Dickstein et al. 2015 (arXiv:1503.03585) drew the original non-equilibrium-thermodynamics analogy. Cotler–Rezchikov "Renormalizing Diffusion Models" (arXiv:2308.12355) and "RG Flow as Optimal Transport" (arXiv:2202.11737, *PRD* 108, 025003) give the **formal** construction: an RG scheme *is* a diffusion in field space, and a diffusion model can learn the *inverse* RG. Masuki–Ashida (arXiv:2501.09064) build an explicit RG-based diffusion model. Biroli et al. "Dynamical Regimes of Diffusion Models" (arXiv:2402.18491, *Nat. Commun.* 15, 9957) show diffusion *time* has genuine phase-transition structure — but about the **data distribution's spectrum**, not spacetime. |
| **(b) Deep learning ⇔ AdS/CFT (radial dim = network depth)** | **DEMONSTRATED-IN-CONSTRUCTION.** Works because the network is *purpose-built* so that "depth = emergent radial coordinate." Not a proof that generic deep nets are holographic. | Hashimoto, Sugishita, Tanaka, Tomiya "Deep Learning and AdS/CFT" (arXiv:1802.08313, *PRD* 98, 046019): "the emergent radial direction of the bulk is identified with the depth of the layers." It is a **data-driven modeling framework**, explicitly engineered, not an emergent surprise. |
| **(c) MERA tensor networks ⇔ emergent AdS geometry** | **METAPHOR/CONTESTED (partial).** MERA yields a *discrete* geometry that, at a critical point, *resembles a slice of* AdS — but whether that geometry is really AdS (vs. de Sitter / a light-cone) is disputed. | Swingle "Entanglement Renormalization and Holography" (arXiv:0905.1317, *PRD* 86, 065007): critical state gives "a discrete version of anti-de Sitter space." Underlying method: Vidal "Entanglement renormalization" (arXiv:cond-mat/0512165, *PRL* 99, 220405). The "MERA = AdS" identification is suggestive, not proven, and has been challenged in the literature. |
| **(d) "Entanglement builds geometry" (Ryu–Takayanagi; Van Raamsdonk)** | **RT = THEOREM-GRADE *within* AdS/CFT; the broad principle = well-supported CONJECTURE.** Crucially **contingent on having a holographic (AdS) dual.** | Ryu–Takayanagi (arXiv:hep-th/0603001, *PRL* 96, 181602): entanglement entropy = area of a minimal surface — derived within AdS/CFT (later proven by Lewkowycz–Maldacena). Van Raamsdonk (arXiv:1005.3035): "emergence of classically connected spacetimes is intimately related to quantum entanglement" — an **influential essay-level argument/conjecture**, not a theorem. |
| **(e) NN depth ⇔ RG** | **DEMONSTRATED-IN-CONSTRUCTION / CONTESTED.** The "exact mapping" claim is not general; real RG-by-ML exists but is a *constructed procedure*, not proof that trained nets do RG. | Mehta–Schwab "exact mapping … RBM ↔ variational RG" (arXiv:1410.3831) — widely **critiqued** as non-generic (holds for special constructions, not arbitrary deep nets). Koch-Janusz–Ringel (arXiv:1704.06279, *Nat. Phys.* 14, 578) — a genuine ML procedure that *performs* a real-space RG step and extracts the Ising critical exponent (solid, but "ML implements RG," not "depth *is* a physical dimension"). Bény (arXiv:1301.3124) — conceptual comparison. |

**Why the foundation collapses:** even granting each link its most favorable reading, they **do not chain into physics**. (a) and (e) say you *can build* a model whose depth mimics RG scale. (b) says you *can build* a net whose depth mimics the AdS radial coordinate. (c)/(d) say entanglement structure *can encode* an AdS-like geometry. To get from "a diffusion model trained on the cosmic web" to "an emergent physical extra dimension," you would need each of these constructed correspondences to hold *simultaneously and automatically* in your model, **and** you would need the holographic dual to exist for our universe. It does not (§4). What survives is the modest, already-published statement: *diffusion depth is a re-parameterization of RG (spatial) scale.*

---

## 2. HAS CORE QUESTION 1 (depth ↔ physical scale) ALREADY BEEN ANSWERED?

**Bottom line: the well-posed version is DONE/PARTIALLY DONE (as a sampling method, in cosmology). The owner's version is ill-posed because it conflates two different "depths."**

- **The scale-direction version is established and already in cosmology.** The **Wavelet Conditional Renormalization Group** (Marchand, Ozawa, Biroli, Mallat; arXiv:2207.04941, *PRX* 13, 041038) `[verified]` learns a generative model **scale by scale, coarse-to-fine**, and demonstrates it on **weak-gravitational-lensing / dark-matter fields** — explicitly connecting multiscale generative modeling to RG *and* to deep-network architectures. Mudur–Finkbeiner (arXiv:2211.12444) `[verified]` apply denoising diffusion to **dark-matter density fields**. So "a generative model's coarse-graining depth ↔ spatial scale in cosmology" is **already published**, framed as a *sampling/estimation method*.
- **The conceptual firewall the idea trips over.** Diffusion "time"/coarse-graining maps naturally onto **spatial scale** (small scales get noised/smoothed first — this is an RG direction). It does **not** map onto **cosmic time / redshift**. Cosmological structure formation is a **time evolution under gravity at fixed comoving scales** (modes couple as the universe ages); the RG/diffusion depth is a **scale flow at fixed time**. These are physically distinct axes. The idea's phrase "adding dimensionality in +1 steps ... denoising depth as an emergent extra dimension" silently equates the (holographic/RG) *scale* axis with the *time* (CMB→today) axis. **They are not the same dimension.**
- **Direct prior art on the exact framing: `[absent]`.** A full-text arXiv search `abs:diffusion AND abs:holographic AND abs:cosmology` returned **3 unrelated papers** (massive-gravity black strings, GW phase diffusion, Ricci-polynomial gravity) — none about generative-diffusion emergent dimensions. Absence here is *informative*: nobody has published this exact combination, but that is largely because the well-posed pieces are already covered and the remaining framing is not well-posed.

**Answer to CQ1:** *Is denoising depth quantitatively a physical scale?* **Yes, in the RG/spatial-scale sense — and that is already known and applied to cosmology.** *Is it an emergent extra dimension in the holographic sense, tracking cosmic evolution?* **No usable evidence; the claim conflates scale with time and requires holography our universe lacks.**

---

## 3. CORE QUESTION 2 — SYMBOLIC DISCOVERY OF PHYSICAL LAW

**Bottom line: equation discovery is mature and reliably RE-derives known laws; it has produced new *empirical fitting formulas* but NEVER a new fundamental law. The "residual → new physics" hope is undemonstrated anywhere.**

State of the art (all `[verified]`):
- **SINDy** — Brunton, Proctor, Kutz (arXiv:1509.03580, *PNAS* 2016): sparse regression recovers governing ODEs/PDEs from data.
- **AI-Feynman** — Udrescu & Tegmark (arXiv:1905.11481, *Sci. Adv.* 6:eaay2631): recovers 100/100 Feynman equations.
- **PySR / SymbolicRegression.jl** — Cranmer (arXiv:2305.01582): the practical workhorse; runs fine on a T4.
- **Exhaustive Symbolic Regression** — Bartlett, Desmond, Ferreira (arXiv:2211.11461, *IEEE TEC*): applied to cosmic-chronometer + Pantheon+ supernovae to learn H(z); found ~40 functions fitting the data *more economically than the Friedmann equation* — interpreted honestly as "low-z data don't uniquely prefer ΛCDM," **not** as new physics.

Rediscovery vs. genuine novelty:
- **Rediscovery (the norm):** Lemos et al. "Rediscovering orbital mechanics with ML" (arXiv:2202.02306) — a graph net + symbolic regression **recovers Newton's law of gravitation** from 30 years of solar-system trajectories. Bartlett et al. "symbolic emulator of the linear matter power spectrum" (arXiv:2311.15865, *A&A* 686, A209) — a fast, interpretable **re-derivation/approximation** of known P(k). These are *validations*, not discoveries.
- **The single best "arguably new" result:** Cranmer et al. "Discovering Symbolic Models from Deep Learning with Inductive Biases" (arXiv:2006.11287, NeurIPS 2020) — from a GNN trained on a **dark-matter simulation**, symbolic regression yielded **a new analytic formula for halo concentration from the surrounding mass distribution.** Read honestly, this is a **new empirical summary-statistic / fitting relation**, not a new law of nature.
- **Rediscovering structure-formation equations (growth ODE, Zel'dovich/LPT, Poisson) from a learned generative model: `[absent]`.** No paper found that claims this. And it would be **low-novelty by construction**: the linear growth equation δ¨ + 2Hδ˙ − 4πGρ̄δ = 0 is linear and known; SINDy would recover it near-trivially given δ(t) at large scales.

**The honest limitation that guts the "residual → new physics" hope:** symbolic regression finds the simplest expression consistent with data *within a chosen operator basis*. A leftover residual is far more likely to be (i) discretization / fitting error, (ii) *known* baryonic or non-linear/mode-coupling physics, or (iii) simulation artifacts, than new physics. **Separating new physics from systematics is the entire hard problem, and equation discovery does not solve it.** No published result has crossed this line.

---

## 4. THE dS PROBLEM (de Sitter holography)

**Bottom line: the holography that works (AdS) is the wrong sign of curvature for our universe. de Sitter holography — the relevant case for a dark-energy universe — is fundamentally unsettled: candidate duals are non-unitary and signal instabilities. There is no usable, computable dS/CFT dictionary for a $0 solo effort.**

- **The proposal:** Strominger "The dS/CFT Correspondence" (arXiv:hep-th/0106113, *JHEP* 0110:034) `[verified]` — proposes a duality between gravity on de Sitter space and a CFT on the boundary sphere, but already notes the dual CFT "may be **non-unitary** and … contain **complex conformal weights**." Non-unitarity is a serious structural problem (probabilities need not be positive/conserved).
- **The concrete realization and its trouble:** Anninos, Denef, Harlow "The Wave Function of Vasiliev's Universe" (arXiv:1207.5517, *PRD* 88, 084049) `[verified]` — the explicit higher-spin dS/CFT (free Sp(N) CFT) gives a **non-unitary** partition function and a divergence they interpret as **an instability of de Sitter space in quantum gravity**, "consistent with general arguments that de Sitter space cannot be stable."
- **The one usable handle (early universe only):** Maldacena "Non-Gaussian features of primordial fluctuations…" (arXiv:astro-ph/0210603, *JHEP* 0305:013) `[verified]` — "(A)dS/CFT can be viewed as a statement about the **wave function of the universe**," linking inflationary 3-point functions to boundary correlators. This seeds the modern **cosmological bootstrap** program — but it applies to **early quasi-dS inflation**, not the **late-time dark-energy dS** the idea targets, and it is a heavy hep-th research frontier.

**Consequence for the idea:** the hoped GR ↔ AdS/CFT ↔ DE/DM unification via "adding dimensions" is **doubly blocked** — (1) usable holography is AdS, our universe is dS; (2) dS holography itself is unsettled and possibly obstructed. This is fatal to the grand hope, independent of §1.

---

## 5. IS THERE A $0 FALSIFIABLE FOOTHOLD?

**Bottom line: YES, a genuinely $0/T4-scale falsifiable experiment exists — but NO, none of the honest options rises above "demonstrating (or carefully falsifying) a known correspondence." The realistic ceiling is a methods / negative-result note.**

| Candidate experiment (all T4-feasible, $0) | Pre-registered kill/success criterion | Honest ceiling |
|---|---|---|
| **(A) Depth ↔ scale test.** Train a diffusion model on N-body / log-normal cosmic-web fields; at each denoising time *t*, measure the power spectrum P(k) of the partially-denoised field and check whether it matches the *coarse-grained* theory field at a comoving scale k(t). | **Holds** iff k(t) is monotonic and matches theory within a pre-set tolerance (e.g. 10%) across the inertial range; **killed** if the mapping is non-monotonic or scale-dependent beyond tolerance. | **Re-demonstration of WC-RG / diffusion-as-RG in cosmology.** Likely succeeds *trivially* (noise erases small scales first). Novel-ish application; **not fundamental.** |
| **(B) Equation rediscovery.** Fit a neural-ODE / continuous normalizing flow (with a Poisson/continuity prior) to linear→mildly-nonlinear growth; run PySR/SINDy on the learned drift to recover the growth ODE / Zel'dovich map. | **Success** = recovers δ¨ + 2Hδ˙ − 4πGρ̄δ within coefficient error; **new-physics claim allowed** only if a residual term survives cross-validation across *independent* simulations *and* survives resolution/baryon ablations. | Will **recover known equations**; any residual almost certainly systematics. **Not fundamental** (and the new-physics gate will realistically never open on sim data). |
| **(C) Boundary/falsification note.** Pre-register and *quantify where the analogy breaks*: show diffusion time tracks **spatial scale, not cosmic time**, and measure the mismatch between "denoising depth" and "redshift evolution." | A clean, reproducible negative result with error bars. | An **honest methods/negative-results paper** (e.g., NeurIPS ML-for-Physical-Sciences workshop). **Explicitly not** a fundamental discovery. |

**So:** the idea is *not* un-doable on $0 — (A) and (B) are a weekend on a T4. But every honest outcome is a **known-analogy demonstration** or a **negative result**. There is **no rung** here that is simultaneously (a) real/unclaimed and (b) fundamental-discovery-grade.

---

## 6. HONEST NOVELTY & SIGNIFICANCE VERDICT

**NOVELTY (did anyone do this exact thing?): MODERATE but hollow.** The precise combination "diffusion + CMB→LSS + emergent-dimension framing" appears **unclaimed** (`[absent]` search). But it is unclaimed largely because it is **ill-posed** (conflates RG/scale depth with cosmic-time depth) — and every *well-posed* sub-piece is already published: diffusion-as-RG (2308.12355, 2202.11737, 2501.09064), coarse-to-fine generative RG on cosmology fields (2207.04941, 2211.12444), and symbolic rediscovery of physical laws (2006.11287, 2202.02306, 2311.15865). **Confidence: HIGH.**

**SIGNIFICANCE (would it matter to physics?): LOW.** The foundation is metaphor/constructed-only (§1); equation discovery has never produced new fundamental law and cannot separate residual from systematics (§3); the holographic route needs dS holography, which is unsettled and possibly obstructed (§4).

**Calibrated bottom line:** **There is no fundamental-discovery-grade question here that a $0 solo effort can honestly attack.** The realistic ceiling is *"a competent demonstration — or a careful falsification — of a correspondence that is already known."* That is a methods / negative-results workshop paper, **not** the fundamental discovery the owner explicitly wants. **Confidence: HIGH** that the grand hope is dead; **HIGH** that a $0 methods/negative result is feasible.

**Decisive evidence:** diffusion ⇔ RG is *already* formally established **and already applied to cosmological dark-matter/lensing fields** (Cotler–Rezchikov 2308.12355; WC-RG 2207.04941) — so "emergent dimension via diffusion" is a re-description of the RG scale axis that is **already in print** — while the upgrade to genuine emergent *geometry* requires **dS holography**, which does not exist in usable form (Strominger hep-th/0106113; Anninos–Denef–Harlow 1207.5517).

**Clean kill + honest pivots (if the owner wants to keep spending time):**
- **Kill:** abandon the GR↔AdS/CFT↔DE/DM unification and the "emergent physical dimension from denoising depth" claim. Both are blocked at the foundation and at dS.
- **Pivot A (real but incremental):** contribute to **symbolic-regression cosmology** (Bartlett-style emulators / growth-equation recovery). Publishable, $0-feasible, but *methods*, not discovery.
- **Pivot B (honest but minor):** the **falsification note** in §5(C) — quantify where "diffusion depth = physical scale" holds and where it breaks. Cheap, reproducible, honest; low impact.
- Neither pivot is fundamental discovery. If fundamental discovery is non-negotiable, **this project does not provide a path to it on $0.**

---

## 7. FABRICATED / MISATTRIBUTED CITATIONS ENCOUNTERED (do NOT reuse)

The upstream AI web-search layer returned these arXiv IDs with confident but **false** titles/authors. Each was checked against the arXiv API and is quarantined here so it is never propagated.

| Claimed (by web-search AI) | Actual paper at that arXiv ID `[verified]` | Status |
|---|---|---|
| `2206.14172` — "Renormalization Group Flow as a Generative Process," You et al. | "Active buckling of pressurized spherical shells: Monte Carlo Simulation" (Agrawal et al., soft matter) | **FABRICATED** |
| `1701.08734` — "Deep generative models as RG flows," Bény | "PathNet: Evolution Channels Gradient Descent in Super Neural Networks" (Fernando et al.) | **FABRICATED** |
| `2104.03920` — "Generative Models and the Renormalization Group," Decelle et al. | "Finding Experts in Social Media Data using a Hybrid Approach" (James & Brady) | **FABRICATED** |
| `2003.02848` — "From Wavelet Scattering to Generative Networks," Mallat 2020 | "Coupling local to global star formation in spiral galaxies…" (Aouad et al.) | **FABRICATED** |
| `2101.06804` — "Score-based generative modeling through SDEs," Song et al. | "What Makes Good In-Context Examples for GPT-3?" (Liu et al.) | **MISATTRIBUTED** (real Song et al. SDE = `2011.13456` `[verified]`) |

**Integrity note:** *all five* citations offered by the web-search layer for the diffusion↔RG↔generative theme were wrong. The verified replacements used in this report were found and confirmed independently via the arXiv API.

---

## Appendix A — Verified Bibliography (all opened via arXiv API on 2026-07-06)

Foundations / correspondences:
- Hashimoto, Sugishita, Tanaka, Tomiya, *Deep Learning and AdS/CFT*, arXiv:1802.08313, *PRD* 98, 046019 (2018). `[verified]`
- Swingle, *Entanglement Renormalization and Holography*, arXiv:0905.1317, *PRD* 86, 065007 (2012). `[verified]`
- Vidal, *Entanglement renormalization*, arXiv:cond-mat/0512165, *PRL* 99, 220405 (2007). `[verified]`
- Ryu, Takayanagi, *Holographic Derivation of Entanglement Entropy from AdS/CFT*, arXiv:hep-th/0603001, *PRL* 96, 181602 (2006). `[verified]`
- Van Raamsdonk, *Building up spacetime with quantum entanglement*, arXiv:1005.3035, *GRG* 42, 2323 (2010). `[verified]`
- Mehta, Schwab, *An exact mapping between the Variational RG and Deep Learning*, arXiv:1410.3831 (2014). `[verified]`
- Koch-Janusz, Ringel, *Mutual Information, Neural Networks and the RG*, arXiv:1704.06279, *Nat. Phys.* 14, 578 (2018). `[verified]`
- Bény, *Deep learning and the renormalization group*, arXiv:1301.3124 (2013). `[verified]`

Diffusion ⇔ RG (and cosmology applications):
- Sohl-Dickstein, Weiss, Maheswaranathan, Ganguli, *Deep Unsupervised Learning using Nonequilibrium Thermodynamics*, arXiv:1503.03585 (2015). `[verified]`
- Song, Sohl-Dickstein, Kingma, Kumar, Ermon, Poole, *Score-Based Generative Modeling through SDEs*, arXiv:2011.13456, ICLR 2021. `[verified]`
- Cotler, Rezchikov, *Renormalizing Diffusion Models*, arXiv:2308.12355 (2023). `[verified]`
- Cotler, Rezchikov, *Renormalization Group Flow as Optimal Transport*, arXiv:2202.11737, *PRD* 108, 025003 (2023). `[verified]`
- Masuki, Ashida, *Generative diffusion model with inverse renormalization group flows*, arXiv:2501.09064 (2025). `[verified]`
- Biroli, Bonnaire, de Bortoli, Mézard, *Dynamical Regimes of Diffusion Models*, arXiv:2402.18491, *Nat. Commun.* 15, 9957 (2024). `[verified]`
- Marchand, Ozawa, Biroli, Mallat, *Wavelet Conditional Renormalization Group*, arXiv:2207.04941, *PRX* 13, 041038 (2023). `[verified]`
- Mudur, Finkbeiner, *Can denoising diffusion probabilistic models generate realistic astrophysical fields?*, arXiv:2211.12444 (2022). `[verified]`

Symbolic / equation discovery:
- Brunton, Proctor, Kutz, *SINDy: Discovering governing equations from data*, arXiv:1509.03580, *PNAS* (2016). `[verified]`
- Udrescu, Tegmark, *AI Feynman*, arXiv:1905.11481, *Sci. Adv.* 6:eaay2631 (2020). `[verified]`
- Cranmer, *PySR / SymbolicRegression.jl*, arXiv:2305.01582 (2023). `[verified]`
- Cranmer, Sanchez-Gonzalez, Battaglia, Xu, K. Cranmer, Spergel, Ho, *Discovering Symbolic Models from Deep Learning with Inductive Biases*, arXiv:2006.11287, NeurIPS 2020. `[verified]`
- Lemos, Jeffrey, Cranmer, Ho, Battaglia, *Rediscovering orbital mechanics with machine learning*, arXiv:2202.02306 (2022). `[verified]`
- Bartlett, Desmond, Ferreira, *Exhaustive Symbolic Regression*, arXiv:2211.11461, *IEEE TEC* (2023). `[verified]`
- Bartlett et al., *A precise symbolic emulator of the linear matter power spectrum*, arXiv:2311.15865, *A&A* 686, A209 (2024). `[verified]`

de Sitter holography:
- Strominger, *The dS/CFT Correspondence*, arXiv:hep-th/0106113, *JHEP* 0110:034 (2001). `[verified]`
- Anninos, Denef, Harlow, *The Wave Function of Vasiliev's Universe*, arXiv:1207.5517, *PRD* 88, 084049 (2013). `[verified]`
- Maldacena, *Non-Gaussian features of primordial fluctuations in single field inflationary models*, arXiv:astro-ph/0210603, *JHEP* 0305:013 (2003). `[verified]`

## Appendix B — Search coverage & residual uncertainties
- **Verified:** 26 primary sources opened via the arXiv API; every ID confirmed to match its claimed title/authors/abstract.
- **`[absent]` searches (informative):** `abs:diffusion AND abs:holographic AND abs:cosmology` → 3 unrelated hits; no paper mapping generative-diffusion time to redshift/emergent-dimension in cosmology; no paper rediscovering the linear growth equation from a learned generative model via symbolic regression.
- **Not exhaustively searched:** the very latest (2025–2026) hep-th cosmological-bootstrap / dS literature; possible unpublished/GitHub-only experiments. This does not change the verdict, which turns on structural facts (dS ≠ AdS; residual ≠ new physics; scale-depth ≠ time-depth), not on citation counts.
- **Where a domain expert is needed:** confirming the current (2026) status of dS holography obstruction arguments — but even the optimistic reading leaves it unusable for a $0 solo effort.
