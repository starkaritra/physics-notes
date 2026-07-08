# OP11 — Soft Hair on Black Holes: Does Information Hide in Zero-Energy Excitations?

*An in-depth explainer. Audience: a smart non-specialist with undergrad physics/math. Simple language first, then the technical version. Confidence tags used throughout: [settled] = mathematically established or experimentally robust; [believed] = strong consensus, good evidence, not proven; [contested] = active disagreement; [speculative] = plausible conjecture, thin evidence. This is a live and genuinely contested proposal (Hawking–Perry–Strominger, 2016+); the criticisms are foregrounded, not smoothed over.*

---

## 1. One-paragraph summary

Classical general relativity says a black hole has **"no hair"** — it is fully described by mass, charge, and spin, with no other distinguishing features. That baldness is the root of the **information paradox**: if a black hole carries no record of what fell in, its radiation cannot carry that information out, and quantum mechanics is violated. In **January 2016, Stephen Hawking, Malcolm Perry, and Andrew Strominger (HPS)** proposed that black holes are *not* bald after all: they carry **"soft hair"** — an infinite number of **zero-energy (soft) photons and gravitons** implanted on the horizon. These soft excitations are the physical manifestation of newly-appreciated **asymptotic symmetries** of gravity (**BMS supertranslations**), and HPS argued that infalling matter necessarily leaves a soft-hair imprint, so information about it is stored on a "holographic plate" at the horizon rather than destroyed. The idea sits inside a beautiful, rigorously-established structure — the **"infrared triangle"** connecting **soft theorems** (old facts about low-energy radiation), **asymptotic symmetries** (BMS), and the **gravitational memory effect** (a permanent displacement left by passing gravitational waves). The triangle itself is `[settled]`. What is **contested** is the payoff claim: whether soft hair actually stores *enough* information, of the *right kind*, to resolve the information paradox — several sharp criticisms argue it does not. `[settled: the infrared triangle] / [contested: that soft hair solves the information problem]`

---

## 2. The Problem

**Plainly.** Two very different things could fall into a black hole — a chair or an equal-mass encyclopedia — and, according to the no-hair rule, the resulting black hole would look **identical**: same mass, charge, spin. When it later evaporates into featureless Hawking heat, there is seemingly no way to tell which object went in. Information appears erased, which quantum mechanics forbids. The soft-hair idea asks: is the black hole *really* identical in both cases, or does each infalling object secretly leave a faint, **zero-energy** fingerprint on the horizon — "hair" so soft it costs no energy, and so was overlooked? If such fingerprints exist and are rich enough, the black hole *does* remember, and the information can come back out.

**Precisely.** The no-hair theorems say a stationary black hole is Kerr–Newman, fixed by $(M,Q,J)$. But HPS pointed out that gravity in asymptotically-flat spacetime has an **infinite-dimensional asymptotic symmetry group** — the **BMS group** (Bondi–Metzner–Sachs), which extends the Poincaré group by **supertranslations** (angle-dependent time shifts of null infinity). These symmetries carry **conserved charges**, and acting with them changes the state without changing its energy — producing **soft (zero-energy) gravitons/photons**. HPS (arXiv:1601.00921) argued that: (i) black holes must carry **soft supertranslation hair**; (ii) this hair is **excited by infalling matter** via the associated conservation laws; and (iii) the quantum state of the soft modes is stored on a **holographic plate at the future boundary of the horizon**, giving an "effective number of soft degrees of freedom proportional to the horizon area in Planck units." The open problem: **does this soft hair actually store the full information of infalling matter and restore unitary evaporation, or is it necessary but radically insufficient?** `[contested]`

---

### Visual — soft hair and the infrared triangle

```mermaid
flowchart TB
    subgraph TRIANGLE["The infrared triangle (all three provably equivalent)"]
        ST["Soft theorems (Weinberg): amplitudes for emitting zero-energy photons/gravitons"]
        AS["Asymptotic symmetries: BMS supertranslations at null infinity"]
        MEM["Memory effect: permanent detector displacement after a wave passes"]
        ST --- AS
        AS --- MEM
        MEM --- ST
    end
    HAIR["Soft hair: supertranslation charges implanted on the black-hole horizon (a 'holographic plate')"]
    AS --> HAIR
    HAIR -. "HPS claim: stores information of infalling matter → unitary evaporation" .-> UNIT["information paradox resolved?  [contested]"]
```

*Three classic facts about low-energy radiation turn out to be **the same statement** viewed three ways — the **infrared triangle**: (1) **soft theorems** governing zero-energy photon/graviton emission, (2) **asymptotic (BMS) symmetries** of null infinity, and (3) the **memory effect** (a permanent shift left in detectors after a gravitational wave passes). This structure is rigorously established. HPS proposed that the same supertranslation symmetries implant **soft hair** on a black-hole horizon that records infalling information — the part that is genuinely contested.*

---

## 3. Premise & why it matters

**Bottom line: soft hair is the most conservative-looking response to the information paradox — it tries to save unitarity using *known* symmetries of gravity, without exotic new interiors — and it welded together three previously-separate areas of physics into one rigorous structure.**

The information paradox forces a choice about where a black hole's information hides. The neighboring files give the other main answers: it is spread through subtle non-local entanglement (islands; [../cosmological-horizons/OP7-cosmological-islands.md](../cosmological-horizons/OP7-cosmological-islands.md)), or it lives in a horizon-sized quantum object with no interior (fuzzballs; [OP10 in thermodynamics-microstates](../thermodynamics-microstates/OP10-fuzzballs.md)), or it is counted but unlocated (Strominger–Vafa; [OP9](../thermodynamics-microstates/OP9-strominger-vafa-microstates.md)). Soft hair proposes something more modest-sounding: the information is stored in **zero-energy excitations on the horizon**, dictated by symmetries gravity *already* has. `[believed that this is a natural direction]`

Two things make it important regardless of whether it fully solves the paradox:

1. **The infrared triangle is real and deep.** Independently of black holes, HPS-era work (much of it collected in Strominger's lectures, 1703.05448) *proved* that soft theorems, asymptotic symmetries, and the memory effect are equivalent. This reorganized our understanding of gauge theories and gravity and connects to **observable** physics — the gravitational **memory effect** is a genuine prediction that future detectors may measure. `[settled]`
2. **It reframes "no hair."** Even critics agree black holes carry supertranslation hair; the fight is over whether it is *enough*. That has sharpened what a resolution must actually accomplish. `[settled that the hair exists; contested that it suffices]`

---

## 4. Background knowledge required

Each block: simple idea → precise statement → analogy (and where it breaks).

### 4.1 The no-hair theorem and the information paradox
**Simple.** A stationary black hole is fixed by mass, charge, spin — nothing else. So it seemingly can't remember what fell in, and its heat-like radiation can't carry that memory out. That is the paradox.

**Precise.** No-hair theorems: stationary, asymptotically-flat black holes are Kerr–Newman, labeled by $(M,Q,J)$. Hawking radiation is thermal, so unitary evaporation seems impossible without extra structure (see [OP10 §4.1 in thermodynamics-microstates](../thermodynamics-microstates/OP10-fuzzballs.md)). `[settled]`

**Analogy.** A safe that erases its contents' identity the moment they're locked in. *Breaks down because:* soft hair claims the safe *does* keep a faint, energy-free tag.

### 4.2 Soft photons and gravitons
**Simple.** "Soft" means **zero-energy** (infinitely long wavelength). You can add a soft photon or graviton to a state without changing its energy at all — so soft excitations are "free" labels.

**Precise.** A soft quantum has frequency $\omega \to 0$. Weinberg's **soft theorems** show scattering amplitudes with an extra soft photon/graviton are related to the amplitude without it by a universal factor that **diverges as $1/\omega$** — soft emission is ubiquitous and its structure is fixed. `[settled]`

**Analogy.** Writing on a page with invisible, weightless ink: the message is there, but it adds no mass. *Breaks down because:* whether the "ink" can hold a full message is exactly the dispute.

### 4.3 BMS symmetry and supertranslations
**Simple.** The symmetries of empty space are usually just translations, rotations, boosts (Poincaré). But at the "edge" of an asymptotically-flat spacetime (null infinity), there are **infinitely more** symmetries — you can shift time by a *different* amount in every direction on the sky. These are **supertranslations**.

**Precise.** The **BMS group** = Poincaré $\ltimes$ (infinite-dimensional **supertranslations**) $f(\theta,\phi)$, symmetries of null infinity $\mathcal{I}^{\pm}$ in asymptotically-flat gravity. Each supertranslation has an associated **conserved charge**; acting with it maps one vacuum to a physically distinct, degenerate vacuum differing by soft gravitons. `[settled]`

**Analogy.** Instead of one clock for the whole sky, an independent clock for each direction, each resettable for free. *Breaks down because:* these "resets" are physical (they shift detectors), not mere relabelings.

### 4.4 The memory effect
**Simple.** After a gravitational wave passes, two freely-floating test masses do **not** return to their original separation — they are **permanently displaced**. This "memory" is a real, in-principle-observable footprint of the wave.

**Precise.** The **gravitational memory effect**: a burst of radiation through null infinity induces a net change in the relative positions of test masses, equal to a supertranslation of the metric. Memory, supertranslations, and soft theorems are **the same physics** — the three corners of the infrared triangle (Strominger–Zhiboedov, 1411.5745; lectures 1703.05448). `[settled]`

**Analogy.** A wave washing over sand leaves ripples that persist after the water is gone. *Breaks down because:* gravitational memory is a permanent geometric shift, not erodible sand.

### 4.5 Soft hair as horizon data
**Simple.** HPS transplant the null-infinity story to the **horizon**: infalling matter excites soft gravitons/photons pinned to the horizon, and their pattern is a "holographic plate" recording what fell in.

**Precise.** HPS (1601.00921) give an explicit description of soft hair as soft gravitons/photons on the horizon; charge-conservation relates the soft-hair content to the infalling matter and to the evaporation products, and the number of physically distinguishable soft modes is effectively $\propto A$ in Planck units (a Planck-length cutoff removes over-localized modes). A follow-up (Hawking–Perry–Strominger, 1611.09175) adds **superrotation** hair and linear/orbital memory at the horizon. `[the construction: settled] / [that it stores full information: contested]`

---

## 5. The current state — what IS understood / settled

**Bottom line: the mathematical infrastructure (the infrared triangle, and the existence of soft/supertranslation hair) is established; the physical claim that this hair resolves the paradox is not.**

- **The infrared triangle is proven.** Soft theorems ⟺ asymptotic (BMS) symmetries ⟺ memory effect, in both gauge theory and gravity. This is a genuine, rigorous, and influential result (Strominger's lectures 1703.05448 are the standard reference). `[settled]`
- **Black holes do carry supertranslation (soft) hair.** That acting with supertranslations produces physically distinct, degenerate horizon states carrying nonzero charge is accepted; HPS made it explicit (1601.00921; 1611.09175). `[settled]`
- **Memory is (in principle) observable.** The gravitational memory effect is a real prediction; detecting it is a target for LIGO/LISA-class instruments. This anchors the whole structure to potentially measurable physics. `[settled as theory; observation pending]`
- **Soft hair connects to entropy — tentatively.** Haco–Hawking–Perry–Strominger (1810.01847) argued that a subset of horizon symmetries (a Virasoro structure) can, via a Cardy-type counting, reproduce the **Bekenstein–Hawking entropy** $A/4G$ for Kerr — hinting the soft/horizon-symmetry data may be numerous enough to matter. `[contested / suggestive]`

---

## 6. What is missing?

1. **Does soft hair store *enough* information?** The decisive criticism (Bousso–Porrati, "Soft Hair as a Soft Wig," 1706.00436; Mirbabayi–Porrati, "Shaving off Black Hole Soft Hair," 1607.03120) argues the linearized supertranslation hair is **decoupled from the hard (finite-energy) infalling data** — the soft modes are pure-gauge-like and do **not** carry the detailed information of what fell in. If so, soft hair is a "soft wig": present, but not the record we need. `[contested — leaning skeptical among many]`
2. **Soft vs. hard correlation.** For soft hair to work, the soft-mode state must be **correlated** with the hard infalling matter. Establishing (or refuting) that correlation at the nonlinear level is the crux and is not settled. `[open]`
3. **Counting vs. resolving.** Even if horizon symmetries reproduce $A/4G$ by a Cardy count (1810.01847), reproducing the *number* of states is not the same as showing the radiation *carries the information out* along the Page curve. `[open]`
4. **Full nonlinear / dynamical treatment.** Most concrete results are linearized or kinematical; a dynamical account of how soft hair is implanted and then radiated is incomplete. `[open]`
5. **Relation to islands and fuzzballs.** Soft hair (horizon-symmetry data), islands (non-local entanglement, smooth horizon), and fuzzballs ($O(1)$ horizon structure) are three different pictures of *where* information lives; their relationship is unresolved. `[contested]`

---

## 7. Open questions & possible directions

- **Is soft hair correlated with hard data or decoupled?** The single most important question; the "soft wig" critique says decoupled. `[contested]`
- **Do superrotations / horizon Virasoro symmetries carry the real information?** HPS's later work and the Haco et al. entropy count push here. `[contested]`
- **Can soft hair be shown to reproduce the Page curve**, not just the entropy count? `[open]`
- **What is the precise map between soft hair and the island/QES entropy** (see [../cosmological-horizons/OP7-cosmological-islands.md](../cosmological-horizons/OP7-cosmological-islands.md))? `[open]`
- **Are there observable consequences** (memory, ringdown) that could test horizon soft structure? `[speculative]`

---

## 8. Where do we go from here? (strategic outlook)

**Bottom line: the enduring legacy is the rigorous infrared triangle; the specific "soft hair solves the paradox" claim is under heavy, largely-skeptical scrutiny and has not been established.**

Since 2016, the field has split into a **settled, thriving branch** — the infrared structure of gauge theory and gravity (asymptotic symmetries, soft theorems, memory, and their many extensions), which is now standard textbook-grade material (1703.05448) and feeds into celestial holography — and a **contested branch**, the original claim that horizon soft hair resolves the information paradox. The critiques (1607.03120; 1706.00436) landed hard: many in the community regard **linearized** soft hair as insufficient, and attention has shifted to whether **superrotations** or **nonlinear** horizon symmetries carry genuine information, and to reconciling any soft-hair account with the **island** results that reproduce the Page curve without invoking horizon hair. The honest status: soft hair reshaped how we think about black-hole "baldness" and gave us a rigorous new symmetry structure, but as a **solution** to the information paradox it remains **unproven and doubted**. `[contested / partially settled]`

---

## 9. How do we go from here, possibly? (concrete approaches & tractability)

**Tractability note:** the *kinematics* (symmetries, charges, soft theorems, memory) are **highly tractable and rigorous**; the *dynamical information-storage* claim is where tractability drops sharply.

**(a) Test soft–hard correlations directly.** Compute whether the soft-hair state is correlated with, or decoupled from, the finite-energy infalling matter — the precise point of the "soft wig" critique (1706.00436). **Tractability: moderate** at linear order (largely done, skeptical); the **nonlinear** question is open.

**(b) Pursue superrotation / horizon-Virasoro hair.** Follow the Haco et al. route (1810.01847): identify horizon conformal symmetries and use Cardy counting, then ask whether the counted states carry infalling information. **Tractability: moderate** — the entropy count is suggestive but its physical meaning is contested.

**(c) Map soft hair to the island/QES entropy.** Try to express the island (quantum-extremal-surface) entropy in terms of horizon symmetry charges, unifying the two pictures. **Tractability: hard, but conceptually high-value** (see [../cosmological-horizons/OP7-cosmological-islands.md](../cosmological-horizons/OP7-cosmological-islands.md)).

**(d) Look to celestial holography.** Recast the infrared triangle as a 2-D **celestial CFT** on the sphere at null infinity, potentially giving a holographic home for the soft data. **Tractability: active and growing (2019+),** though still developing and not specific to horizons.

**(e) Chase observable memory.** Detect the gravitational memory effect (LIGO/LISA), confirming the *asymptotic* side of the story even if the horizon claim stays open. **Tractability: observational and concrete,** though memory is a small effect not yet measured.

**Honest assessment:** the **kinematic infrastructure is essentially finished and correct**; the **information-storage claim is the open problem**, and the current weight of argument is **skeptical** that *linearized* soft hair suffices. Progress hinges on nonlinear soft–hard correlations and on reconciliation with the island program. `[contested]`

---

## 10. Connections to the other open problems

- **[../thermodynamics-microstates/OP10-fuzzballs.md](../thermodynamics-microstates/OP10-fuzzballs.md):** Both reject the "bald, empty horizon," but differ on *what* replaces it — fuzzballs posit $O(1)$ horizon-sized structure with no interior; soft hair posits zero-energy excitations on an otherwise-smooth horizon. `[contested]`
- **[../thermodynamics-microstates/OP9-strominger-vafa-microstates.md](../thermodynamics-microstates/OP9-strominger-vafa-microstates.md):** Strominger–Vafa counts $e^{A/4G}$ microstates; soft hair offers a *candidate physical identity* for (some of) them as horizon soft modes — the Haco et al. Cardy count (1810.01847) tries to make this quantitative. `[contested]`
- **[../cosmological-horizons/OP7-cosmological-islands.md](../cosmological-horizons/OP7-cosmological-islands.md) & [../information-paradox/OP1-factorization-puzzle.md](../information-paradox/OP1-factorization-puzzle.md):** Islands reproduce the Page curve without horizon hair; whether soft hair is an equivalent bookkeeping of the same information, or a distinct (and possibly insufficient) mechanism, is unresolved. `[contested]`
- **[../cosmological-horizons/OP8-static-patch-holography.md](../cosmological-horizons/OP8-static-patch-holography.md):** Asymptotic-symmetry and celestial-holography methods are also being turned on cosmological/de Sitter horizons, linking the soft-hair toolkit to the de Sitter holography program. `[speculative]`

---

## 11. Common misconceptions

- **"Soft hair has been shown to solve the information paradox."** No — the *infrared triangle* is settled, but that soft hair stores the infalling information and restores unitarity is **contested and widely doubted** (the "soft wig" critique). `[contested]`
- **"Soft hair means the no-hair theorem was wrong."** The classical no-hair theorem stands for *finite-energy* features; soft hair is *zero-energy* structure it never addressed. They are compatible. `[settled]`
- **"Soft gravitons carry lots of energy at the horizon."** By definition soft modes carry **zero energy**; that is precisely why they were overlooked and why critics doubt they can encode much. `[settled]`
- **"The memory effect is speculative."** The memory effect is a rigorous prediction (part of the settled triangle); only its *detection* is pending. `[settled as theory]`
- **"Soft hair, fuzzballs, and islands are the same proposal."** They are three distinct answers to *where black-hole information lives*; reconciling them is an open problem. `[contested]`
- **"Reproducing $A/4G$ by a Cardy count proves soft hair works."** Counting the right *number* of states is not the same as showing information is *carried out* along the Page curve. `[open]`

---

## 12. Key references (all arXiv IDs fetched and verified this session)

- **Hawking, Perry & Strominger, 1601.00921**, "Soft Hair on Black Holes" (*Phys. Rev. Lett.* 116, 231301). *The founding proposal: BMS supertranslation symmetries require black holes to carry soft supertranslation hair; soft gravitons/photons on the horizon store information on a "holographic plate," with effective soft degrees of freedom $\propto$ horizon area.* `[verified]`
- **Hawking, Perry & Strominger, 1611.09175**, "Superrotation Charge and Supertranslation Hair on Black Holes." *Extends soft hair to superrotations and links to horizon memory.* `[verified]`
- **Strominger, 1703.05448**, "Lectures on the Infrared Structure of Gravity and Gauge Theory." *The standard reference establishing the infrared triangle: soft theorems ⟺ asymptotic (BMS) symmetries ⟺ memory effect.* `[verified]`
- **Strominger & Zhiboedov, 1411.5745**, "Gravitational Memory, BMS Supertranslations and Soft Theorems." *Proves the equivalence of the gravitational memory effect, BMS supertranslations, and Weinberg's soft graviton theorem.* `[verified]`
- **Mirbabayi & Porrati, 1607.03120**, "Shaving off Black Hole Soft Hair." *Argues the soft hair is pure-gauge-like and decoupled from hard infalling data — an early skeptical critique.* `[verified]`
- **Bousso & Porrati, 1706.00436**, "Soft Hair as a Soft Wig." *Sharpens the critique: linearized soft hair does not carry the information of infalling matter.* `[verified]`
- **Haco, Hawking, Perry & Strominger, 1810.01847**, "Black Hole Entropy and Soft Hair." *Uses horizon conformal (Virasoro) symmetry and a Cardy-type count to reproduce the Bekenstein–Hawking entropy of Kerr — suggestive that horizon-symmetry data are numerous enough to matter.* `[verified]`
- **Strominger & Vafa, hep-th/9601029**, "Microscopic Origin of the Bekenstein-Hawking Entropy." *The microstate count soft hair offers a candidate physical identity for (see [OP9](../thermodynamics-microstates/OP9-strominger-vafa-microstates.md)).* `[verified]`

---

## 13. Glossary

- **No-hair theorem:** a stationary black hole is fixed entirely by mass, charge, and spin.
- **Soft hair:** zero-energy (soft) photon/graviton excitations implanted on a black-hole horizon, proposed to record infalling information.
- **Soft photon / graviton:** a quantum of radiation with vanishing energy ($\omega\to 0$); adds a "free" label to a state.
- **Soft theorem (Weinberg):** universal relation fixing amplitudes for emitting a soft photon/graviton, diverging as $1/\omega$.
- **BMS group:** the asymptotic symmetry group of null infinity in asymptotically-flat gravity — Poincaré extended by supertranslations.
- **Supertranslation:** an angle-dependent time shift of null infinity; maps a vacuum to a physically distinct, degenerate vacuum differing by soft gravitons.
- **Superrotation:** an extension of BMS by angle-dependent "rotations"; source of additional (superrotation) hair.
- **Memory effect:** a permanent relative displacement of test masses after a gravitational wave passes; the observable corner of the triangle.
- **Infrared triangle:** the proven equivalence of soft theorems, asymptotic symmetries, and the memory effect.
- **Holographic plate:** HPS's name for the horizon surface on which the soft-hair quantum state is stored.
- **"Soft wig" critique:** the argument (Bousso–Porrati; Mirbabayi–Porrati) that soft hair is decoupled from hard data and cannot carry the needed information.
- **Celestial CFT:** a proposed 2-D conformal field theory on the sphere at null infinity encoding the infrared data holographically.
- **Page curve:** the entanglement-entropy curve required by unitary evaporation (see [../thermodynamics-microstates/OP10-fuzzballs.md](../thermodynamics-microstates/OP10-fuzzballs.md)).

---

**Confidence note (citation integrity):** Every arXiv ID cited above was fetched and verified against its arXiv abstract page during this research session (titles, authors, DOIs, and the specific claims used were confirmed). The founding claim is quoted from the verified HPS abstract (1601.00921): soft hair as "soft gravitons or photons on the black hole horizon," with information "stored on a holographic plate at the future boundary of the horizon" and "an effective number of soft degrees of freedom proportional to the horizon area in Planck units." No arXiv identifiers were invented. Claims are tagged `[settled]/[believed]/[contested]/[speculative]`. **Overall maturity verdict: the *infrared triangle* (soft theorems ⟺ asymptotic symmetries ⟺ memory) is *settled* and is soft hair's lasting contribution; the claim that horizon *soft hair resolves the information paradox* is genuinely *contested* and, at the linearized level, met with strong skepticism.**
