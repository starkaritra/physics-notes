# OP7 — Do Islands / the Quantum-Extremal-Surface Prescription Apply to Cosmological Horizons?

*An in-depth explainer. Audience: a smart non-specialist with undergrad physics/math. Simple language first, then the technical version. This is a young, contested research area (≈2019–2026); disagreements are foregrounded, not smoothed over.*

---

## 1. One-paragraph summary

Around 2019, theorists found a strikingly successful recipe — the **"island formula"**, built on the **quantum extremal surface (QES)** prescription — that, for the first time, reproduced the expected behavior of information leaking out of an **evaporating black hole** (the famous "Page curve"). The trick was to allow the entropy of the escaped radiation to secretly "count" a faraway region deep inside the black hole, called an **island**. The open problem **OP7** asks the natural next question: *does the very same machinery work for **cosmological** horizons* — the horizon of **de Sitter space** (an exponentially expanding universe), an FRW/observable universe, or the boundary of what we can see in the sky? The answer is genuinely unsettled. Some calculations *do* find islands in cosmological settings; others argue that the recipe quietly relies on ingredients a real cosmology does not have — chiefly a **non-gravitating place to collect the radiation** — and therefore either fails or is not yet justified. The disagreement is not a footnote; it touches what "an observer," "the radiation," and even "entropy" *mean* when gravity fills all of spacetime.

---

## 2. The Problem (plain, then precise)

**Plain version.** When a black hole evaporates, Hawking's original calculation says the radiation comes out totally scrambled — carrying no usable record of what fell in. But quantum mechanics insists information is never truly lost. So the radiation's "disorder" (entropy) should rise, peak, and then *fall back to zero* as the last bits leak out — the **Page curve**. For decades nobody could derive that falling part from gravity. The island formula finally did. The problem: black holes sit inside a calm, non-gravitating "outside" where you can stash the radiation and watch. **Our universe has no such outside.** Cosmological horizons (like de Sitter's) surround the observer; gravity is everywhere; there is no asymptotic shore to stand on. So: *can the island recipe even be set up here, and if so, does it give a sensible answer?*

**Precise version.** The island/QES prescription computes a fine-grained (von Neumann) entropy for a region **R** (e.g. collected radiation) as

$$
S(R) \;=\; \min\,\mathrm{ext}_{\,I}\left[\,\frac{\mathrm{Area}(\partial I)}{4 G_N}\;+\;S_{\mathrm{matter}}\!\big(R \cup I\big)\right],
$$

where **I** is the *island* (a region possibly disconnected from R), **∂I** its boundary (the quantum extremal surface), and we **extremize then minimize** over candidate islands. OP7 asks whether this formula — derived for black holes with a non-gravitating bath via the gravitational path integral and **replica wormholes** — remains valid, well-defined, and physically correct when **∂I** is a *cosmological* horizon and the entire spacetime is dynamically gravitating, with no asymptotic (AdS-like) boundary. **[contested]**

---

### Visual — what an "island" is

```mermaid
flowchart LR
    subgraph GRAV["Gravitating region"]
        BH(["black hole + horizon"])
        ISL[["Island I : hidden interior piece"]]
        BH --- ISL
    end
    subgraph BATH["Non-gravitating bath (where islands were derived)"]
        R["Radiation R collected far away"]
    end
    ISL -. "secretly counts as part of R" .-> R
```

*The island rule says the entropy of the faraway radiation $R$ must **include** a disconnected region $I$ — the "island" — sitting deep inside the black hole: $S(R) = \min\,\text{ext}\big[\text{Area}(\partial I)/4G_N + S_{\text{matter}}(R\cup I)\big]$. This was derived assuming $R$ lives in a **non-gravitating bath**. OP7 asks whether the same trick works for **cosmological** horizons, where gravity is everywhere and there is no such bath — a genuinely contested question.*

## 3. Premise & why it matters

Information is supposed to be conserved by quantum mechanics. The black-hole information paradox was the sharpest known threat to that principle, and the island formula is the most concrete evidence in decades that gravity respects unitarity (information conservation) after all. **[believed]**

But black holes are a special, almost laboratory-friendly case. The deep question is whether *spacetime itself* — including the expanding cosmos we actually live in — obeys the same information-theoretic rules. Concretely:

- **de Sitter space** (the geometry of an empty universe with positive vacuum energy) has an observer-dependent horizon with a temperature and an entropy $S_{dS} = \mathrm{Area}/4G_N$, just like a black hole. Does information behind a cosmological horizon get encoded the same way? **[speculative]**
- Our real universe is accelerating (dark energy ≈ a small positive cosmological constant), so it approaches de Sitter in the far future. The **CMB** and the cosmic horizon are the closest things we have to "Hawking radiation we can actually observe."
- If islands generalize, we'd have a unified statement: *horizons encode their interiors holographically, whether the horizon is a black hole's or a cosmos's.* If they **don't**, it would reveal that the black-hole resolution leaned on a crutch (the non-gravitating bath) that the universe doesn't provide — and that the real cosmological information problem is still open. Both outcomes are profound. **[contested]**

---

## 4. Background knowledge required

Each block: simple idea → equation → analogy (and where the analogy breaks).

### 4a. Entropy and the Page curve
**Simple.** "Fine-grained" (von Neumann) entropy measures how entangled a subsystem is with everything else — how much information you'd be missing if you only had that subsystem. For a *pure* total state, an isolated subsystem and its complement have **equal** entropy.

**Equation.** $S(\rho) = -\mathrm{Tr}\,\rho \ln \rho$, where $\rho$ is the subsystem's density matrix.

**Page curve.** As a black hole evaporates and emits radiation, naive Hawking physics predicts $S_{\mathrm{rad}}$ rises forever. Unitarity demands it instead turn over at the **Page time** and return to zero (Page, hep-th/9306083). **[settled that this is the requirement]**

**Analogy.** Tearing a novel into "pages emitted" vs "pages still inside." If the book is finite, once you've seen *more than half* the pages, each new page tells you something you could already infer — your remaining uncertainty starts falling. *Breaks down:* real radiation entanglement isn't literally page-counting; the "turnover" comes from spacetime geometry, not bookkeeping.

### 4b. Generalized entropy
**Simple.** A horizon's entropy isn't just its area; you must add the entropy of quantum fields on each side. **Generalized entropy** combines both.

**Equation.**
$$
S_{\mathrm{gen}} = \frac{\mathrm{Area}(\Sigma)}{4 G_N} + S_{\mathrm{matter}}(\Sigma) + (\text{counterterms}).
$$

**Analogy.** A bank's total wealth = building's worth (the Area term) + cash in the vault (matter entropy). Counting only the building misses the cash. *Breaks down:* "Area/4G" isn't really money — it's a deep, still-not-fully-explained statement that geometry *is* information.

### 4c. Ryu–Takayanagi → quantum extremal surfaces (QES)
**Simple.** In holography (AdS/CFT — a gravity theory in a box equals a quantum theory on the box's wall), the entropy of a region of the wall equals the area of a special surface hanging into the interior. First version (Ryu–Takayanagi, hep-th/0603001): minimal-area surface. With quantum corrections (Faulkner–Lewkowycz–Maldacena, 1307.2892) and then fully (Engelhardt–Wall, 1408.3203): you **extremize** $S_{\mathrm{gen}}$, not just the area — the **quantum extremal surface**.

**Equation.**
$$
S(\text{boundary region}) = \min\,\mathrm{ext}_{\,\Sigma}\, S_{\mathrm{gen}}(\Sigma).
$$

**Analogy.** Soap film stretched across a wire loop settles into a shape that extremizes area; the QES is the soap film, but the "tension" also feels the quantum fields. *Breaks down:* soap films only minimize; QES can sit at a saddle (extremum), and there can be competing surfaces — you take the smallest.

### 4d. Islands
**Simple.** Sometimes the QES leaves a *disconnected* piece of the interior that belongs to the *outside* region's information. That extra piece is the **island**. The radiation far away secretly "owns" a region deep inside the black hole.

**Equation (the island formula).**
$$
S(R) = \min\,\mathrm{ext}_{\,I}\left[\frac{\mathrm{Area}(\partial I)}{4 G_N} + S_{\mathrm{matter}}(R\cup I)\right].
$$
Before the Page time, the winning configuration has **no island** (entropy rises). After, an **island** appears just inside the horizon and wins (entropy falls) — producing the Page curve (Penington 1905.08255; Almheiri–Engelhardt–Marolf–Maxfield 1905.08762). **[settled in the model setting]**

**Analogy.** *Information hidden on a faraway shore that secretly counts as part of "here."* You inventory your house and find that a locked room on a distant island legally belongs to your estate — so your "total" includes it. *Breaks down:* the island isn't reachable or signal-connected in any ordinary way; it's an entanglement-wedge statement, not a "you can walk there" statement.

### 4e. Replica wormholes (why the formula is *derived*, not guessed)
**Simple.** To compute entropy via the path integral you use the **replica trick**: make *n* copies of the system and compute $\mathrm{Tr}\,\rho^n$. In gravity, the copies can be connected by new geometries — **replica wormholes** — that bridge the copies through the bulk. When these wormhole geometries dominate, they reproduce exactly the island formula (Penington–Shenker–Stanford–Yang 1911.11977; Almheiri–Hartman–Maldacena–Shaghoulian–Tajdini 1911.12333; review 2006.06872). This is the technical backbone: islands aren't an ansatz, they fall out of summing geometries. **[believed/settled for the 2D models]**

**Equation (schematic).** $\;\overline{\mathrm{Tr}\,\rho^n} = \sum_{\text{topologies}} Z_n$; the connected (wormhole) topology gives the island saddle.

**Analogy.** Counting handshakes at a party by also allowing *secret tunnels* between rooms that let guests in different rooms shake hands. *Breaks down:* the "tunnels" are Euclidean (imaginary-time) geometries, not real passages.

### 4f. The non-gravitating "bath"/reservoir
**Simple.** In the cleanest derivations you **glue** the gravitating region to a *non-gravitating* quantum system — a "bath" — and let the radiation flow into it. The bath is where "the radiation" lives and where you can compute without gravity getting in the way. This is the crutch that may not exist cosmologically (Almheiri et al; critiqued by Geng–Karch 2006.02438; Geng et al 2012.04671). **[settled that BH derivations use it; contested whether it's essential]**

**Analogy.** To weigh smoke leaving a fire, you pipe it into a sealed, non-burning collection tank. *Breaks down:* in cosmology there is no non-burning tank — *everything* gravitates.

### 4g. Cosmological vs black-hole horizons
**Simple.** A black-hole horizon is "out there" surrounding a hot object; you can retreat to infinity and watch. A **cosmological horizon** (de Sitter) surrounds *you* — it's observer-dependent, and you can't step outside it. There is **no asymptotic boundary** to anchor a holographic dual. **[settled]**

**Equation.** de Sitter horizon entropy: $S_{dS} = \dfrac{\mathrm{Area}}{4G_N} = \dfrac{\pi}{G_N H^2}$ in 4D (H = Hubble rate). Gibbons–Hawking, 1977.

**Analogy.** A black-hole horizon is a walled city you can circle from outside; a cosmological horizon is the edge of the fog around *you* — it moves with you and has no "outside." *Breaks down:* unlike fog, the dS horizon has a genuine temperature and entropy.

---

## 5. The current state — what IS understood / settled

- **For evaporating black holes coupled to a non-gravitating bath, the island formula works.** It reproduces the Page curve, and the replica-wormhole path integral *derives* it rather than assuming it. This is the consensus success story (1905.08255, 1905.08762, 1911.11977, 1911.12333, 2006.06872). **[settled within those models]**
- **The QES prescription is well-founded in AdS/CFT** with quantum corrections (1307.2892, 1408.3203), resting on a genuine boundary theory.
- **Cosmological horizons carry a Gibbons–Hawking entropy** $\mathrm{Area}/4G$, structurally identical to a black hole's — which is *why* generalizing islands is so tempting. **[settled]**
- **It is settled that cosmology is open:** every careful author agrees the cosmological case lacks the asymptotic boundary and the natural bath that made the BH derivation clean. The disagreement is over whether that's a fatal obstacle or a surmountable technicality. **[settled that it's unsettled]**

---

## 6. What is missing?

Three intertwined gaps:

1. **No asymptotic boundary.** AdS gives you a wall where a unitary dual theory lives, anchoring "what the entropy means." de Sitter and FRW have no such timelike boundary (de Sitter's natural boundaries are spacelike, at past/future infinity). Without it, the meaning and derivation of the island formula are on much shakier ground. **[contested]**

2. **Where does "the radiation" live?** For a black hole, radiation escapes to a clean region far away. In a cosmology with gravity everywhere, *where* is the analog of "collected radiation R"? Proposals: a second, non-gravitating universe glued on; a late-time region; another observer's patch; the conformal boundary. Each choice changes the answer, and none is obviously "the" physical one (Hartman–Kruthoff–Shaghoulian–Tajdini 2008.01022; Balasubramanian–Kar–Ugajin 2008.05275, 2008.05274; Chen–Gorbenko–Maldacena 2007.16091; Sybesma 2008.07994). **[contested]**

3. **Gravitating-bath subtleties.** If you insist the bath *also* gravitates (as honesty about cosmology demands), new problems appear:
   - Coupling two gravitating regions can give the **graviton a mass** ("massive islands," Geng–Karch 2006.02438), changing long-distance physics.
   - With **long-range gravity** and a proper notion of where information sits, several authors argue islands become **inconsistent** or that the entropy of a subregion is fixed at infinity by the gravitational **Gauss law/constraints**, leaving no room for an independent island answer (Geng et al 2012.04671, 2107.03390; Raju 2012.05770; Laddha–Prabhu–Raju–Shrivastava 2002.02448). **[contested]**

The crux: **the island formula may be a feature of "gravity in a box glued to a non-gravitating world," not of gravity per se.** Whether that's true is exactly OP7. **[contested]**

---

## 7. Open questions & possible directions

- **Is a non-gravitating reservoir essential, or a convenience?** If essential, islands don't straightforwardly apply to real cosmology. If convenient, one needs a fully-gravitating derivation. **[contested]**
- **What plays the role of "R" (the radiation) in a closed, gravitating universe?** Another universe? A future spacelike slice? A worldline observer's records? **[open]**
- **Can de Sitter even have a sensible fine-grained entropy / unitary dual?** This overlaps with OP6 (de Sitter entropy) and the unsolved problem of dS holography. **[speculative]**
- **Does the gravitational Gauss law forbid genuinely independent subsystem entropies?** Raju and collaborators argue information is delocalized to the boundary/infinity, undermining the "split" islands assume. Island proponents reply that within their setups the formula is self-consistent and replica-derived. **[contested]**
- **Do islands require the observer?** Recent threads emphasize that a cosmological horizon's entropy is meaningful only relative to an **observer**; some constructions put the "bath" or the QES relative to a worldline. **[speculative]**

---

## 8. Where do we go from here? (the competing camps)

Two broad camps, fairly stated:

**Camp A — "Islands generalize (with care)."** Holds that replica wormholes are a property of the gravitational path integral itself, so islands should appear wherever horizons do, including de Sitter/FRW — once you correctly identify R and the relevant QES. Supporting constructions find islands in cosmological and de Sitter models (2008.01022, 2008.05275, 2008.05274, 2008.07994, 2007.16091). Their challenge: justify the setup *without* secretly importing a non-gravitating boundary, and explain what the entropy is "of." **[contested]**

**Camp B — "The recipe leans on a crutch cosmology lacks."** Holds that the clean BH derivation requires a non-gravitating bath; once everything gravitates, long-range gravity, the Gauss-law constraints, and graviton-mass issues either break islands or show the information was never localized the way islands assume (2006.02438, 2012.04671, 2107.03390, 2012.05770, 2002.02448). Their challenge: account for the *successes* of island calculations and say what the correct cosmological story is instead. **[contested]**

A reasonable middle reading (held by many): **islands are correct and powerful in their domain of derivation (gravity + non-gravitating bath); their extension to fully gravitating cosmology is unproven, and the honest status is "promising but open."** **[believed by many, but not unanimous]**

---

## 9. How do we go from here, possibly? (concrete, tractable approaches)

The field advances mostly in **2D toy models**, where the gravitational path integral is actually computable:

- **2D dilaton gravity (JT gravity) cosmology.** Jackiw–Teitelboim gravity is the workhorse behind the BH island derivations because it's solvable. Building **de Sitter JT** and **FRW-in-2D** models lets you test islands with full path-integral control (the 2D constructions in 2008.01022, 2008.05275, 2008.07994 are in this spirit). *Tractable, but 2D gravity has no propagating graviton — so it cannot see the graviton-mass / long-range-gravity objections of Camp B.* That limitation is central to the debate. **[believed]**
- **Two-universe / "disjoint universes" setups.** Replace the non-gravitating bath with a *second* gravitating universe and study entanglement between them (2008.05274). Cleaner conceptually; raises the question of whether such states are physical.
- **Bra-ket wormholes.** Compute cosmological states by gluing the "ket" and "bra" path integrals, possibly through a wormhole, to define entropies in gravitationally-prepared (no-boundary-like) states (2007.16091).
- **Observer-centric formulations.** Anchor R, the bath, or the QES to a physical worldline/observer rather than a fictitious boundary — aiming to respect Camp B's constraint concerns while keeping island calculations.
- **Higher-dimensional stress tests.** Redo island computations in $D\ge 4$ with dynamical gravity to confront the graviton-mass and Gauss-law issues head-on (the targets of 2006.02438, 2107.03390).

**Honest tractability note:** the cleanest computations live exactly where the hardest objections *can't* be tested (2D, non-gravitating bath). Progress means climbing toward setups that are both computable *and* free of the crutches — currently the bottleneck. **[settled methodological observation]**

---

## 10. Connections to other open problems

- **OP6 — de Sitter entropy.** What does $S_{dS}=\mathrm{Area}/4G$ count microscopically? If islands work in de Sitter, they'd constrain (or follow from) the answer; if dS has no unitary fine-grained entropy, islands may be ill-posed there. The two problems are deeply entangled. **[contested]**
- **Factorization problem.** Can the Hilbert space split into independent "here" and "there" factors? Replica wormholes signal that gravity *doesn't* factorize cleanly (the ensemble/averaging story). Camp B's Gauss-law objections are a sharp version of "gravity refuses to factorize," directly relevant to whether an island is a well-defined independent region. **[contested]**
- **Interior reconstruction / retrieval.** Islands say the radiation *encodes* the interior (entanglement-wedge reconstruction). In cosmology this becomes: can an observer, in principle, reconstruct regions behind their cosmological horizon? **[speculative]**
- **dS holography / static-patch holography.** Any cosmological island story must mesh with proposed de Sitter dualities (e.g. dS/CFT, static-patch/worldline holography), all themselves unsettled. **[speculative]**

---

## 11. Common misconceptions

- **"Islands prove information escapes a cosmological horizon."** No — islands were *derived* for black holes with a bath; the cosmological case is unsettled. **[contested]**
- **"The island is a place you can travel to."** No. It's an entanglement-wedge statement about what a distant region's information *includes*, not a traversable passage.
- **"A replica wormhole is a real tunnel in spacetime."** No — it's a Euclidean (imaginary-time) saddle in the path integral.
- **"Generalized entropy is just horizon area."** No — it's area/4G **plus** the matter entropy on one side; islands flip the answer precisely by changing the matter term and adding a boundary.
- **"Because de Sitter has Area/4G like a black hole, the BH derivation must carry over."** The entropies look alike, but the *derivation* used an asymptotic boundary and non-gravitating bath that de Sitter lacks. Same-looking entropy ≠ same-applicable recipe. **[contested]**
- **"2D toy models settle it."** They're essential but blind to propagating-graviton effects (graviton mass, long-range constraints) that are central to the objections. **[settled caveat]**
- **"One camp has clearly won."** As of 2026 the literature is genuinely split; treat confident claims either way with caution.

---

## 12. Key references (all arXiv IDs verified on the arXiv abstract page)

**Foundations of QES/holographic entropy**
- **hep-th/9306083** — Page, *Information in Black Hole Radiation*. The Page-curve requirement from unitarity. [verified]
- **hep-th/0603001** — Ryu, Takayanagi, *Holographic Derivation of Entanglement Entropy from AdS/CFT*. Minimal-surface entropy. [verified]
- **1304.4926** — Lewkowycz, Maldacena, *Generalized Gravitational Entropy*. Replica-trick derivation in gravity. [verified]
- **1307.2892** — Faulkner, Lewkowycz, Maldacena, *Quantum Corrections to Holographic Entanglement Entropy*. Adds bulk matter entropy. [verified]
- **1408.3203** — Engelhardt, Wall, *Quantum Extremal Surfaces*. Defines the QES (extremize generalized entropy). [verified]

**The black-hole island success**
- **1905.08255** — Penington, *Entanglement Wedge Reconstruction and the Information Paradox*. Islands/QES for the Page curve. [verified]
- **1905.08762** — Almheiri, Engelhardt, Marolf, Maxfield, *The entropy of bulk quantum fields and the entanglement wedge of an evaporating black hole*. [verified]
- **1911.11977** — Penington, Shenker, Stanford, Yang, *Replica Wormholes and the Black Hole Interior*. Path-integral derivation. [verified]
- **1911.12333** — Almheiri, Hartman, Maldacena, Shaghoulian, Tajdini, *Replica Wormholes and the Entropy of Hawking Radiation*. [verified]
- **2006.06872** — Almheiri, Hartman, Maldacena, Shaghoulian, Tajdini, *The entropy of Hawking radiation* (review). [verified]

**Islands in cosmology / de Sitter (Camp A constructions)**
- **2008.01022** — Hartman, Kruthoff, Shaghoulian, Tajdini, *Islands in Cosmology*. [verified]
- **2008.05275** — Balasubramanian, Kar, Ugajin, *Islands in de Sitter Space*. [verified]
- **2008.05274** — Balasubramanian, Kar, Ugajin, *Entanglement between two disjoint universes*. [verified]
- **2007.16091** — Chen, Gorbenko, Maldacena, *Bra-ket wormholes in gravitationally prepared states*. [verified]
- **2008.07994** — Sybesma, *Pure de Sitter space and the island moving back in time*. [verified]

**The crutch / objections (Camp B)**
- **2006.02438** — Geng, Karch, *Massive Islands*. Gravitating bath → graviton mass. [verified]
- **2012.04671** — Geng, Karch, Perez-Pardavila, Raju, Randall, Riojas, Shashi, *Information Transfer with a Gravitating Bath*. [verified]
- **2107.03390** — Geng et al., *Inconsistency of Islands in Theories with Long-Range Gravity*. [verified]
- **2012.05770** — Raju, *Lessons from the Information Paradox* (review of constraints/Gauss-law viewpoint). [verified]
- **2002.02448** — Laddha, Prabhu, Raju, Shrivastava, *The Holographic Nature of Null Infinity*. [verified]

**Classic (non-arXiv, pre-2007 journal)**
- Gibbons, Hawking, *Cosmological Event Horizons, Thermodynamics, and Particle Creation*, Phys. Rev. D 15, 2738 (1977). de Sitter horizon entropy $S=\mathrm{Area}/4G$. [verified as the standard classic reference; predates arXiv]

---

## 13. Glossary

- **AdS/CFT (holography):** Equivalence between a gravity theory in anti-de Sitter space and a quantum field theory on its boundary. The "box with a wall" where holographic entropy is best understood.
- **Asymptotic boundary:** A timelike "edge" of spacetime (present in AdS) where a dual theory can live. de Sitter/FRW lack this.
- **Bath / reservoir:** An auxiliary, usually *non-gravitating* system glued on to collect radiation and define its entropy.
- **de Sitter space (dS):** Geometry of an empty universe with positive cosmological constant; expands exponentially; has an observer-dependent horizon with temperature and entropy.
- **Entanglement wedge:** The bulk region whose information is captured by a given boundary region; islands are disconnected pieces of it.
- **FRW universe:** Friedmann–Robertson–Walker cosmology — the standard expanding-universe model.
- **Generalized entropy $S_{\mathrm{gen}}$:** $\mathrm{Area}/4G_N + S_{\mathrm{matter}}$; the quantity QES extremizes.
- **Gauss law / constraints (gravity):** Gravitational analog of "total charge is measurable at infinity" — energy/information leaks to the boundary, arguably preventing clean subsystem factorization.
- **Island ($I$):** A (possibly disconnected) region whose information "belongs to" a distant region R in the island formula.
- **JT gravity:** Jackiw–Teitelboim 2D dilaton gravity; solvable testbed for these ideas.
- **Page curve / Page time:** The rise-then-fall of radiation entropy required by unitarity; the turnover is the Page time.
- **Quantum extremal surface (QES):** Surface that extremizes $S_{\mathrm{gen}}$; its area enters the entropy formula; an island's boundary is a QES.
- **Replica trick / replica wormhole:** Computing $\mathrm{Tr}\,\rho^n$ over n copies; in gravity the copies can connect via "wormhole" geometries that yield islands.
- **Unitarity:** Quantum-mechanical conservation of information (probabilities sum to 1; pure states stay pure).
- **von Neumann (fine-grained) entropy:** $-\mathrm{Tr}\,\rho\ln\rho$; the entanglement/information measure used throughout.

---

### Uncertainty scorecard (at a glance)
- Island formula works for **evaporating BHs + non-gravitating bath**: **[settled within models]**
- Cosmological horizons carry $\mathrm{Area}/4G$ entropy: **[settled]**
- Islands **do** apply to de Sitter/FRW: **[contested]**
- A **non-gravitating bath is essential** to the derivation: **[contested]**
- Long-range gravity / Gauss law **forbids** independent islands: **[contested]**
- Honest overall status of OP7: **open, actively debated (2019–2026)**.

*Every arXiv identifier above was checked against its arXiv abstract page during preparation. No citation is marked [unverified]; the single non-arXiv entry (Gibbons–Hawking 1977) is a pre-arXiv journal classic.*

