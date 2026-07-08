# The Standard Model — A Triumph With Cracks: A Contributor's Landscape (PPHY)

*Prepared 2026-07-08. Audience: a contributor with solid graduate-level quantum field theory (QFT) + some particle phenomenology and a few gaps. Goal: genuinely contribute to open problems in particle physics (not just publish), with pathways toward CERN / Fermilab / SLAC / DESY / KEK / major university groups, plus a separate track of work you can do alone on a laptop.*

**Citation tags used below:** `[verified]` = I opened the arXiv/journal page this session and confirmed it exists and its title/abstract. `[established]` = textbook-level or very widely known fact (safe but not individually re-verified here). `[unverified]` = plausible but not opened this session — treat as a lead to check, not a settled claim. Every arXiv ID below with a `[verified]` tag was fetched during preparation; no IDs are fabricated. Where a classic predates arXiv (e.g. Peccei–Quinn 1977) I say so and do **not** invent an identifier.

**How this file connects to the rest of this arm:** this landscape is the map; the five deep-dive explainers in `theory/open-problems/` are the territory:
- [`OP-hierarchy-problem.md`](theory/open-problems/OP-hierarchy-problem.md) — why is the Higgs so light? (naturalness)
- [`OP-strong-cp-and-axion.md`](theory/open-problems/OP-strong-cp-and-axion.md) — why doesn't the strong force break CP? (the axion)
- [`OP-neutrino-mass.md`](theory/open-problems/OP-neutrino-mass.md) — why do neutrinos weigh almost nothing?
- [`OP-muon-g-2.md`](theory/open-problems/OP-muon-g-2.md) — the muon's magnetism, and a theory number that moved.
- [`OP-flavor-and-ckm.md`](theory/open-problems/OP-flavor-and-ckm.md) — why three copies of matter, and the B-meson anomalies.

The laptop-scale research track is scoped in [`induction/SCOPING.md`](induction/SCOPING.md) (machine learning × collider anomaly detection).

---

## 0. Read this first — honest framing

**Bottom line:** particle physics is in an unusual and uncomfortable place. The **Standard Model (SM)** — the quantum field theory of quarks, leptons, and the electromagnetic, weak, and strong forces — is the most precisely tested theory in the history of science, and after the 2012 Higgs discovery it is, as a low-energy description, *complete*. `[established]` Yet we are certain it is not the final word, because it cannot accommodate a short list of facts we already know. The tension of the field is that **the theory works too well**: the "new physics" that must exist has, so far, refused to show up where the most natural arguments said it should.

Three things you must internalize before choosing what to work on:

1. **The SM is not "wrong" — it is incomplete.** Nothing in collider data at the energies we can reach contradicts it at high significance today. The open problems are (a) things the SM *cannot* explain even in principle (neutrino mass, dark matter, the matter–antimatter asymmetry, quantum gravity) and (b) *aesthetic/structural* puzzles where the SM works but only if certain numbers are wildly fine-tuned (the hierarchy problem, strong-CP, the flavor puzzle). `[established]`

2. **The "naturalness" bet largely failed at the LHC — and that is itself the biggest news.** For 30 years the dominant expectation was that new particles (supersymmetry, technicolor, extra dimensions) would appear at the TeV scale to stabilize the Higgs mass. The Large Hadron Collider (LHC) looked hard and found the Higgs but *not* the expected companions. This "naturalness crisis" has reshaped the whole field's strategy. See [`OP-hierarchy-problem.md`](theory/open-problems/OP-hierarchy-problem.md). `[established]`

3. **Two of the sharpest recent anomalies got weaker, not stronger — and you must know the current numbers.** The muon $g\!-\!2$ discrepancy and the B-meson lepton-flavor-universality anomalies were, ~2021, the two brightest "hints of new physics." **Both faded in 2022–2025** as theory and data improved. Anyone writing about them from 2021-era memory will be wrong. The current, dated status is in [`OP-muon-g-2.md`](theory/open-problems/OP-muon-g-2.md) and [`OP-flavor-and-ckm.md`](theory/open-problems/OP-flavor-and-ckm.md). `[verified]`

**Realistic expectation for a solo/early-career contributor:** you will not personally discover the theory beyond the SM. What you *can* do is (a) master one toolkit deeply — effective field theory (EFT) fits, lattice QCD, flavor phenomenology, neutrino global fits, or ML-based collider analysis — and (b) attach to a live program where sharp, well-posed sub-problems exist, and (c) reach the frontier in 12–24 months. The laptop-scale door that is genuinely open to an individual today is **phenomenology and data analysis**, especially **model-independent anomaly detection on public collider data** (§6, and [`induction/SCOPING.md`](induction/SCOPING.md)).

---

## 1. The core tension (one table)

| Feature | What the Standard Model does | Where it breaks / strains |
|---|---|---|
| **Forces** | Unifies electromagnetic + weak (electroweak) and describes the strong force (QCD) as gauge theories $SU(3)_C\times SU(2)_L\times U(1)_Y$ | Does **not** include gravity; forces not unified into one group |
| **Masses** | Higgs mechanism gives masses to $W$, $Z$, quarks, charged leptons | Neutrino masses need extra fields; Higgs mass itself is unnaturally light |
| **Matter** | Three generations of quarks & leptons, all discovered | *Why three?* Mass ratios span $10^{6}$ with no explanation (flavor puzzle) |
| **CP violation** | Present in the quark (CKM) sector, and it fits | Too small to explain the matter–antimatter asymmetry; strong force shows **no** CP violation though it could ($\bar\theta<10^{-10}$) |
| **Dark sector** | — | No dark matter candidate; no dark energy; no inflaton |
| **Precision** | Agrees with thousands of measurements to many decimals | A handful of few-$\sigma$ tensions, most now shrinking |

`[established]` — standard statement of what the SM explains and what it cannot.

---

## 2. The full map of open problems (orientation)

Particle physics has *two very different kinds* of open problem, and confusing them wastes years.

**Type A — Empirical gaps (the SM provably cannot explain these).** These require new particles/fields; discovering or characterizing them is unambiguous progress.

| Problem | One-line statement | Where it's hot |
|---|---|---|
| **Neutrino mass** | Neutrinos have tiny nonzero mass; SM predicts exactly zero | Oscillation experiments, $0\nu\beta\beta$, cosmology — see [`OP-neutrino-mass.md`](theory/open-problems/OP-neutrino-mass.md) |
| **Dark matter** | 5× more gravitating matter than atoms; no SM particle fits | Direct detection (LZ, XENONnT), colliders, axion searches (ADMX) |
| **Baryon asymmetry** | The universe is matter, not 50/50 matter–antimatter | Requires extra CP violation + out-of-equilibrium physics (leptogenesis, EW baryogenesis) |
| **Dark energy / $\Lambda$** | Accelerating expansion; vacuum energy is $10^{120}$ off naive estimate | Cosmology; overlaps quantum gravity |
| **Quantum gravity** | Gravity is not quantized in the SM framework | See the sibling arm `Quantum Theory of Gravity/` |

**Type B — Structural / naturalness puzzles (the SM "works" but only with suspicious numbers).** Here the data fits; the discomfort is theoretical. Progress can be a *discovery* (a new symmetry/particle) or a *reframing* (learning the naturalness intuition was misleading).

| Problem | The suspicious number | Deep-dive |
|---|---|---|
| **Gauge hierarchy / naturalness** | Higgs mass $125$ GeV vs. Planck scale $10^{19}$ GeV — a $10^{34}$ fine-tuning | [`OP-hierarchy-problem.md`](theory/open-problems/OP-hierarchy-problem.md) |
| **Strong-CP** | The QCD angle $\bar\theta \lesssim 10^{-10}$ instead of $O(1)$ | [`OP-strong-cp-and-axion.md`](theory/open-problems/OP-strong-cp-and-axion.md) |
| **Flavor puzzle** | Fermion masses span $\sim 10^{6}$; mixing angles look "random" | [`OP-flavor-and-ckm.md`](theory/open-problems/OP-flavor-and-ckm.md) |
| **Cosmological constant** | The most fine-tuned number in physics ($10^{-120}$) | (cosmology arm) |

**Cross-cutting "live anomalies" (few-$\sigma$, status changes fast):** muon $g\!-\!2$ (see [`OP-muon-g-2.md`](theory/open-problems/OP-muon-g-2.md)), B-meson flavor anomalies (see [`OP-flavor-and-ckm.md`](theory/open-problems/OP-flavor-and-ckm.md)), the $W$-boson mass (CDF-II 2022 outlier, in tension with LHC and the SM), and various small collider excesses. Treat all of these as *provisional*; §0 point 3 is the warning. `[established / verified for g-2 and B]`

---

## 3. The Standard Model as a triumph (why the bar is so high)

Before the open problems, respect the achievement — it is what makes "new physics" so hard to find.

- **Electroweak unification + the Higgs.** The $W$ and $Z$ bosons (1983) and finally the **Higgs boson** at $125$ GeV (2012, ATLAS & CMS) completed the electroweak sector. ATLAS: *Observation of a new particle…*, arXiv:1207.7214 `[verified]`; CMS: *Observation of a new boson at 125 GeV…*, arXiv:1207.7235 `[verified]`. Every Higgs coupling measured since is SM-like within errors. `[established]`
- **Precision electroweak.** Quantities like the $Z$ lineshape, the weak mixing angle, and the electron $g\!-\!2$ agree with the SM to $\sim 10$–$12$ significant figures (electron $g\!-\!2$ is the most precise agreement between theory and experiment in science). `[established]`
- **QCD asymptotic freedom.** The strong coupling weakens at high energy (Gross–Wilczek–Politzer, 1973), letting perturbative QCD predict jet and collider rates that match data across orders of magnitude. `[established]`
- **CKM consistency.** The single Kobayashi–Maskawa phase describes *all* quark-sector CP violation and flavor-changing rates measured so far — a highly overconstrained success (see [`OP-flavor-and-ckm.md`](theory/open-problems/OP-flavor-and-ckm.md)). `[established]`

The lesson for a contributor: **the SM's precision is the adversary.** New physics must hide in the few places the SM is least predictive (hadronic uncertainties, flavor, neutrinos) or at energies/couplings we have not yet probed.

---

## 4. The leading experiments & approaches (where the action is)

Organized by *how* they hunt: energy frontier, intensity/precision frontier, and cosmic/underground frontier.

### 4.1 Energy frontier — make new particles directly
- **LHC / HL-LHC (CERN).** Proton–proton collisions at $13.6$ TeV. Run 3 ongoing; the **High-Luminosity LHC (HL-LHC)** upgrade (~2030) will collect ~20× more data, sharpening Higgs self-coupling, rare decays, and direct searches. This is the flagship. `[established]`
- **Future colliders (proposals).** FCC-ee/FCC-hh (CERN), CEPC (China), ILC/linear colliders, a muon collider. All are proposals; the muon collider is the most exciting *physics-per-dollar* idea for the energy frontier but faces hard accelerator R&D. `[established / unverified for timelines]`

### 4.2 Intensity & precision frontier — measure known things extremely well
- **Muon $g\!-\!2$ (Fermilab).** Measured the muon's magnetism to 127 ppb; **final result June 2025** (arXiv:2506.03069 `[verified]`). The story is now dominated by *theory* uncertainty — see [`OP-muon-g-2.md`](theory/open-problems/OP-muon-g-2.md). `[verified]`
- **Belle II (KEK, Japan).** $e^+e^-$ "B-factory" at the $\Upsilon(4S)$; clean environment for B-, D-, and $\tau$-physics, lepton-flavor-universality tests, and dark-sector searches. Provides the R(D), R(D*) numbers in [`OP-flavor-and-ckm.md`](theory/open-problems/OP-flavor-and-ckm.md) (Belle II R(D+)/R(D*+), arXiv:2504.11220 `[verified]`). `[established]`
- **LHCb (CERN).** Dedicated heavy-flavor experiment; source of the B-anomaly measurements (R_K, R(D*)) and their revisions (arXiv:2212.09152, 2212.09153, 2302.02886 `[verified]`). `[established]`
- **Neutrino experiments.** Oscillation: T2K, NOvA (running), **DUNE** (Fermilab→SURF, long-baseline, ~2030) and **Hyper-Kamiokande** (Japan) for mass ordering + CP phase. Mass scale: **KATRIN** (tritium endpoint, $m_\nu<0.8$ eV, arXiv:2105.08533 `[verified]`). Majorana nature: **KamLAND-Zen** and next-gen $0\nu\beta\beta$ (arXiv:2406.11438 `[verified]`). Global fit: **NuFIT 6.0** (arXiv:2410.05380 `[verified]`). See [`OP-neutrino-mass.md`](theory/open-problems/OP-neutrino-mass.md). `[verified]`
- **EDM searches.** Electric dipole moments of the neutron, electron (ACME/JILA), and atoms/molecules probe new CP violation with breathtaking sensitivity; a nonzero EDM would be revolutionary and complements strong-CP + baryogenesis. `[established]`
- **Axion / dark-matter direct detection.** **ADMX** (haloscope, arXiv:2110.06096 `[verified]`) for QCD axions; LZ, XENONnT for WIMPs. See [`OP-strong-cp-and-axion.md`](theory/open-problems/OP-strong-cp-and-axion.md). `[verified]`

### 4.3 The theory toolkits that feed all of this
- **Lattice QCD** — first-principles numerical QCD; now *decisive* for the muon $g\!-\!2$ hadronic term (see [`OP-muon-g-2.md`](theory/open-problems/OP-muon-g-2.md), BMW lattice arXiv:2002.12347 `[verified]`).
- **Effective field theory (SMEFT/WET)** — parametrize unknown heavy new physics as higher-dimension operators; the lingua franca of model-independent searches.
- **Global fits** — combine many measurements to constrain new physics (flavor fits, electroweak fits, neutrino fits).
- **Machine learning** — classification, simulation (generative), and **anomaly detection** for model-independent new-physics searches. This is the laptop-scale entry point; see §6 and [`induction/SCOPING.md`](induction/SCOPING.md).

---

## 5. Problem-by-problem contribution menu

| Problem | A concrete sub-question you could pick up | Entry difficulty | Tools / data |
|---|---|---|---|
| **Hierarchy / naturalness** | Reinterpret an LHC search as a bound on a specific "natural" model; relaxion/neutral-naturalness phenomenology | medium | public LHC limits, `CheckMATE`/`MadAnalysis` `[unverified — check]` |
| **Strong-CP / axion** | Recompute an axion coupling or a haloscope reach; astrophysical bounds | medium | analytic + published limits |
| **Neutrino mass** | Reproduce/extend a 3-flavor oscillation global fit; seesaw parameter scans; $0\nu\beta\beta$ nuclear-matrix-element sensitivity | **low–medium** | NuFIT data (public), simple fitters |
| **Muon $g\!-\!2$** | Data-driven vs. lattice HVP comparison; EFT interpretation of the (now small) residual | medium–high | published cross-section & lattice data |
| **Flavor / B-anomalies** | SMEFT/WET global fit of $b\to s\ell\ell$ and $b\to c\tau\nu$ post-2023; angular-observable phenomenology | medium | public LHCb/Belle II results, `flavio`/`smelli` `[unverified — check]` |
| **Collider anomaly detection** | Model-independent new-physics search on public data (LHC Olympics / Dark Machines) | **low (laptop)** | public datasets — see [`induction/SCOPING.md`](induction/SCOPING.md) |

---

## 6. Individual / independent-work scope (no group, no beam-time needed)

These are genuinely doable solo with a QFT background and a laptop (or one GPU), give real output, and build credibility for later collaboration. Ranked by leverage.

1. **Model-independent collider anomaly detection** — this is the single best solo on-ramp. Public challenge datasets (**LHC Olympics 2020**, arXiv:2101.08320 `[verified]`; **Dark Machines Anomaly Score Challenge**, arXiv:2105.14027 `[verified]`) let you build and benchmark an unsupervised new-physics search entirely on a laptop/GPU, with a citable artifact. Fully scoped in [`induction/SCOPING.md`](induction/SCOPING.md). **(Best single starting point.)**
2. **Flavor global fits (post-2023)** — with public LHCb/Belle II numbers and open tools, redo a SMEFT/WET fit that reflects the *faded* B-anomalies; a clean, honest re-fit is genuinely useful because much of the literature predates the 2022–2023 revisions. Pairs with [`OP-flavor-and-ckm.md`](theory/open-problems/OP-flavor-and-ckm.md).
3. **Neutrino oscillation fitting** — reproduce a 3-flavor fit against public data; explore mass-ordering / CP-phase sensitivity. Self-contained, pedagogically deep. Pairs with [`OP-neutrino-mass.md`](theory/open-problems/OP-neutrino-mass.md).
4. **Muon $g\!-\!2$ data-driven vs. lattice** — reconstruct the HVP dispersion integral from public $e^+e^-$ cross sections and compare to the lattice value; a transparent write-up of *why the tension moved* is valuable. Pairs with [`OP-muon-g-2.md`](theory/open-problems/OP-muon-g-2.md).
5. **Symbolic regression on EFT / spectrum data** — use ML to *rediscover* or *conjecture* relations (mass patterns, RG behavior), then check analytically. Higher-risk, higher-novelty; overlaps [`induction/SCOPING.md`](induction/SCOPING.md).
6. **Axion/EDM phenomenology** — recompute a coupling or a projected experimental reach; mostly analytic, no lab. Pairs with [`OP-strong-cp-and-axion.md`](theory/open-problems/OP-strong-cp-and-axion.md).

**Solo-work discipline (so it counts):** pick ONE. Reproduce a known result first (proof you've reached the frontier), then attack one adjacent open question, write it up clearly, post to arXiv (hep-ph/hep-ex), and email the relevant experts a specific result. That sequence converts independent work into collaboration.

---

## 7. People & institutions (calibrate expectations)

**How to read this:** these are leading hubs and lanes, not a claim any individual takes outside collaborators. The realistic way in is a PhD/postdoc/summer program or a sharp, specific email about a recent paper.

- **CERN** — the center of gravity for the energy frontier (LHC/HL-LHC: ATLAS, CMS, LHCb) and a strong theory division (EFT, flavor, BSM, cosmology). `[established]`
- **Fermilab (US)** — muon $g\!-\!2$, the neutrino program (DUNE, short-baseline), theory, and accelerator R&D (muon collider). `[established]`
- **KEK / Belle II (Japan)** and **Kamioka** (Super-K/Hyper-K, KamLAND) — flavor + neutrinos. `[established]`
- **DESY (Germany)** — collider physics, theory, and detector/accelerator R&D. `[established]`
- **University theory groups** (US: MIT, Harvard, Princeton/IAS, Chicago, Berkeley, Stony Brook; EU: Oxford/Cambridge, CERN-TH, Munich, DESY; plus strong lattice groups) — for phenomenology, EFT, flavor, lattice. `[established]`

**Entry programs:** CERN Summer Student & Doctoral programs; Fermilab internships/URA; DESY summer program; national PhD programs. Conferences to follow (online talks): **Moriond**, **ICHEP**, **Lattice**, **Neutrino**, **Lepton–Photon**. `[established / unverified exact dates]`

---

## 8. Recommended on-ramp reading (verified anchors)

| Topic | Reference | Tag |
|---|---|---|
| Higgs discovery (ATLAS) | *Observation of a new particle…*, arXiv:1207.7214 | `[verified]` |
| Higgs discovery (CMS) | *Observation of a new boson at 125 GeV…*, arXiv:1207.7235 | `[verified]` |
| Muon $g\!-\!2$ SM theory (2025 update) | *The anomalous magnetic moment of the muon in the SM: an update*, arXiv:2505.21476 | `[verified]` |
| Muon $g\!-\!2$ SM theory (2020 white paper) | Aoyama et al., arXiv:2006.04822 | `[verified]` |
| Muon $g\!-\!2$ Fermilab final measurement | *Measurement… to 127 ppb*, arXiv:2506.03069 | `[verified]` |
| Neutrino global fit | *NuFit-6.0*, arXiv:2410.05380 | `[verified]` |
| Neutrino mass (direct) | KATRIN, *sub-eV sensitivity*, arXiv:2105.08533 | `[verified]` |
| $0\nu\beta\beta$ | KamLAND-Zen complete dataset, arXiv:2406.11438 | `[verified]` |
| Axion dark matter | ADMX $3.3$–$4.2\,\mu$eV, arXiv:2110.06096 | `[verified]` |
| B-anomalies (R_K, revised) | LHCb, arXiv:2212.09152 & 2212.09153 | `[verified]` |
| B-anomalies (R(D*)) | LHCb, arXiv:2302.02886; Belle II, arXiv:2504.11220 | `[verified]` |
| ML anomaly detection | LHC Olympics, arXiv:2101.08320; Dark Machines, arXiv:2105.14027 | `[verified]` |

*Foundational anchors (well known, pre-arXiv or textbook — not re-verified here):* Glashow–Weinberg–Salam electroweak theory (1961–68); Gross–Wilczek–Politzer asymptotic freedom (1973); Kobayashi–Maskawa CP violation (1973); Peccei–Quinn (1977) & Weinberg/Wilczek axion (1978); the seesaw mechanism (Minkowski 1977; Gell-Mann–Ramond–Slansky; Yanagida; Mohapatra–Senjanović); 't Hooft's naturalness criterion (1980). `[established]`

---

## 9. Quality checks, assumptions, and what to verify next

- **Search coverage:** strong on the two fast-moving anomalies (muon $g\!-\!2$, B-physics), which I re-verified against 2025 sources; solid on neutrinos and axions; thinner on the *latest* direct-dark-matter and $W$-mass status (verify before relying). `[unverified]`
- **The two big status changes** (§0.3) are the highest-value correction this file makes over pre-2022 material: muon $g\!-\!2$ SM–experiment tension is now ~$0.9\sigma$ under the 2025 theory consensus (down from ~$4.2\sigma$), and the flavor-universality "smoking guns" (R_K) are now SM-consistent. Details + dated sources in the OP files. `[verified]`
- **People/institution caveat:** hubs are well-established; "takes collaborators / current focus" is **not** individually verified — confirm from group pages and recent arXiv.
- **Confidence:** *High* that §4's experiment map and §6's solo on-ramps are the right entry points for a contributor; *High* on the muon $g\!-\!2$ and B-anomaly status (verified, dated); *Medium* on future-collider timelines and exact 2026 program rosters.
- **Recommended next step from me, if you want:** pick ONE lane (an OP file) and I'll produce a focused 8–12 week study + first-project plan (papers in order, prerequisite gaps, a reproduce-then-extend target, and the exact people/venues).

---

*Not legal/career advice. In fundamental particle physics, patentability is rarely relevant except for detector/accelerator hardware and quantum-sensing techniques; there, public arXiv posting can affect patent rights — consult a patent attorney before disclosure in that narrow case.*
