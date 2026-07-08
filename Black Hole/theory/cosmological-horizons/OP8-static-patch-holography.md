# OP8 — Static-Patch Holography: Where Does the Hologram of de Sitter Space Live?

*An in-depth explainer. Audience: a smart non-specialist with undergrad physics/math. Simple language first, then the technical version. Confidence tags used throughout: [settled] = mathematically established or experimentally robust; [believed] = strong consensus, good evidence, not proven; [contested] = active disagreement; [speculative] = plausible conjecture, thin evidence. This is a young, fast-moving, unsettled program (roughly 2001, then reignited 2021–2026).*

---

## 1. One-paragraph summary

Holography is our best tool for understanding what gravitational entropy *is*: the gravity inside a region equals an ordinary quantum theory living on that region's boundary. It works beautifully for **anti-de Sitter (AdS)** space because AdS has a convenient "wall at infinity" to hang the hologram on. But we live in an accelerating universe that in the far future looks like **de Sitter (dS)** space — and dS has **no such wall**. So *where does the hologram of de Sitter live?* This document surveys the leading answers. The oldest, **dS/CFT** (Strominger, 2001), puts the dual theory on the infinite future — but that dual comes out **non-unitary**, which is a serious sickness. The modern favorite, **static-patch holography** (Susskind and collaborators, 2021+; Shaghoulian–Susskind), puts the hologram on the **stretched horizon** — a surface just inside an observer's cosmological horizon — and proposes concrete recipes (the "monolayer" and "bilayer" prescriptions) to generalize the AdS entropy formulas. A third route deforms a cutoff AdS system by a **$T\bar T$ ("T-T-bar")** operator to build dS gravity from the inside out. All three are alive; none is finished. The thermodynamics they try to explain — the horizon entropy $S = A/4G$ — is rock solid (see [OP6](./OP6-de-sitter-entropy.md)); the *holographic microscopics* are an open frontier. `[settled: the entropy exists] / [contested: where and what its hologram is]`

---

## 2. The Problem

**Plainly.** A hologram is a flat sheet that secretly stores a whole 3-D scene. Physicists discovered that gravity works the same way: everything happening in a chunk of space can be re-encoded as an ordinary quantum system living on the *surface* of that chunk — no gravity, one dimension fewer. The catch is that you need a surface to put it on. AdS space obligingly comes with one: a boundary "at infinity" that sits still through time, like the glass of a snow-globe. De Sitter space — the shape of our own accelerating universe — has no glass. It only has a **horizon** wrapped around each observer, and two "moments" (the far past and the far future) instead of any fixed place. So the problem is embarrassingly basic: **we do not know where to stick the hologram, or whether the thing we stick there is even an honest quantum system.**

**Precisely.** The **AdS/CFT correspondence** identifies quantum gravity in an asymptotically-AdS bulk with a **conformal field theory (CFT)** — an ordinary, unitary quantum theory — on its *timelike* conformal boundary $\mathbb{R}\times S^{d-1}$. That boundary persists through time, giving a clean Hamiltonian and honest boundary operators. **De Sitter space has no timelike boundary.** Its conformal boundaries $\mathcal{I}^{\pm}$ (past/future infinity) are **spacelike** — they are instants, not places. A single observer instead sees only a **static patch**: the causal diamond bounded by a cosmological horizon at $r=1/H$ (Hubble radius), whose Gibbons–Hawking entropy is $S_{\rm dS}=A/4G$. The open problem is to specify, for de Sitter:

1. **the location** of the holographic screen (future infinity? the horizon? the observer's worldline?),
2. **the identity** of the dual (a unitary quantum mechanics? a non-unitary Euclidean CFT? a $T\bar T$-deformed theory?), and
3. **a working entropy prescription** that reproduces $S_{\rm dS}=A/4G$ and the entanglement structure of bulk regions.

Different programs give incompatible answers to (1)–(3). `[contested]`

---

### Visual — three candidate homes for the de Sitter hologram

```mermaid
flowchart TB
    subgraph DS["a single observer's static patch of de Sitter"]
        OBS(["(o) observer on their worldline"])
        SH["stretched horizon (just inside r = 1/H)  ← static-patch holography"]
        OBS --- SH
    end
    IPLUS["future infinity  I⁺  (spacelike)  ← dS/CFT (non-unitary)"]
    CUT["cutoff AdS + TᵀT̄ deformation  ← build dS from the inside"]
    SH -. "unitary quantum system on the horizon?" .-> DS
    IPLUS -. "Euclidean CFT on a moment of time?" .-> DS
    CUT -. "deform a boundary theory until gravity becomes dS?" .-> DS
```

*Unlike AdS, de Sitter offers no timelike boundary. The three live proposals put the hologram in three different places: on **future infinity** $\mathcal{I}^+$ (dS/CFT), on the **stretched horizon** of a static patch (static-patch holography), or implicitly, by **$T\bar T$-deforming** a cutoff AdS theory until it flows to de Sitter. This document explains each and why none is yet decisive.*

---

## 3. Premise & why it matters

**Bottom line: this is holography for the universe we actually live in — and it is the stress-test that decides whether the holographic principle is universal or an AdS-only accident.**

Observation strongly indicates our universe is accelerating, driven by something that behaves like a small positive cosmological constant $\Lambda>0$ ("dark energy"). If $\Lambda$ is a true constant, the cosmos asymptotes to de Sitter (see [OP6 §3](./OP6-de-sitter-entropy.md)). Every success of quantum gravity in the last 25 years — black-hole microstate counting, the Page curve, entanglement wedges, quantum error correction — was won in the **AdS** arena, precisely because its boundary makes the dual theory manageable. If holography **only** works with a boundary, then it is a special trick, not a principle, and it tells us little about our own universe. If instead a **boundary-free** holography exists, it would be a far deeper statement: that *any* horizon — black-hole or cosmological — encodes its interior on a lower-dimensional system. Static-patch holography is the sharpest attempt to find out. `[believed that the question is fundamental] / [speculative that a clean dS dual exists]`

There is also a hard structural stake: the **finiteness** of de Sitter. If the static-patch hologram is an ordinary quantum system with $\sim e^{S_{\rm dS}}$ states, then the observable universe has a **finite-dimensional Hilbert space** — with radical consequences (no exact observables, Poincaré recurrences). Static-patch holography is where that finiteness would be made concrete. `[speculative]`

---

## 4. Background knowledge required

Each block: simple idea → precise statement → analogy (and where it breaks).

### 4.1 The holographic principle and AdS/CFT
**Simple.** Gravity in a region can be fully rewritten as an ordinary quantum theory living on the region's boundary, using one fewer dimension. The boundary theory has **no gravity**; the bulk gravity is *emergent*.

**Precise.** For asymptotically-AdS$_{d+1}$ gravity, the partition function equals that of a CFT$_d$ on the conformal boundary: $Z_{\rm grav}[\phi_0] = Z_{\rm CFT}[\phi_0]$, with bulk fields $\phi$ sourced by boundary operators. The boundary is **timelike** ($\mathbb{R}\times S^{d-1}$): a place that lasts, with a Hamiltonian $H$ generating boundary time. This is why AdS/CFT is calculable.

**Analogy.** A snow-globe: the 3-D winter scene inside is fully painted on the 2-D glass. *Breaks down because:* de Sitter has no glass — only a floor (the past) and a ceiling (the future), which are times, not surfaces.

### 4.2 The static patch and the stretched horizon
**Simple.** In de Sitter, each observer can only see out to a horizon at distance $1/H$. The region they can touch is their **static patch**. Just *inside* the horizon is an imaginary membrane — the **stretched horizon** — where holographic "bits" are pictured to live, exactly as for a black hole.

**Precise.** In static coordinates,
$$ds^2 = -(1-H^2r^2)\,dt^2 + \frac{dr^2}{1-H^2r^2} + r^2 d\Omega^2,$$
the horizon sits at $r=1/H$ where $g_{tt}\to 0$. The **stretched horizon** is a timelike surface at $r=1/H-\epsilon$ (roughly one Planck length in), on which membrane/holographic degrees of freedom are postulated. Its area gives $S_{\rm dS}=A/4G$. Unlike a black-hole stretched horizon (which encloses the observer's *exterior*), the dS stretched horizon **encloses the observer**.

**Analogy.** A warm, faintly glowing dome around your room whose inner skin stores all the information about what you can never reach. *Breaks down because:* the dome is **observer-dependent** — your neighbor a billion light-years away has a different dome (see [OP6 §11](./OP6-de-sitter-entropy.md)).

### 4.3 The Ryu–Takayanagi (RT) / HRT entropy formula
**Simple.** In AdS holography, the entanglement entropy of a piece of the boundary equals the area of a special surface that dips into the bulk. Static-patch holography wants to copy this recipe with the boundary replaced by a horizon.

**Precise.** RT (2006): $S(A) = \mathrm{Area}(\gamma_A)/4G$ for the minimal bulk surface $\gamma_A$ homologous to boundary region $A$; HRT is its covariant (time-dependent) version; the quantum-corrected form extremizes generalized entropy $S_{\rm gen}=\mathrm{Area}/4G+S_{\rm matter}$ (the quantum extremal surface — see [OP7 §4c](./OP7-cosmological-islands.md)). Static-patch proposals reinterpret "boundary region" as living on static-patch **horizons**.

**Analogy.** A soap film stretched to the smallest area across a wire loop; here the "loop" is a horizon slice. *Breaks down because:* with two static patches there are two horizons, and it is unclear which surfaces are allowed — the root of the monolayer-vs-bilayer dispute (§5).

### 4.4 Unitarity, and why non-unitarity is fatal
**Simple.** A sensible quantum theory conserves total probability — it is **unitary**. A "dual theory" that doesn't is not really quantum mechanics, and can't honestly *count* states.

**Precise.** Unitary evolution $U=e^{-iHt}$ satisfies $U^\dagger U=1$, guaranteeing real energies and conserved probability. dS/CFT's proposed Euclidean CFT is generically **non-unitary** and can carry **complex conformal weights** (Strominger 2001, stated in the abstract). A Hilbert-space count of $e^{S_{\rm dS}}$ needs a genuine (unitary) quantum system, which is exactly what static-patch holography insists on. `[settled that dS/CFT's dual is non-unitary]`

### 4.5 The $T\bar T$ deformation
**Simple.** There is a special way to "deform" a 2-D quantum field theory by an operator built from its own energy-momentum, called **$T\bar T$**. Remarkably, doing so is equivalent to pushing the holographic boundary *inward* from infinity to a finite location — and with the right sign it can manufacture a de Sitter-like interior.

**Precise.** $T\bar T$ (Zamolodchikov; Smirnov–Zamolodchikov) is an irrelevant-but-solvable deformation $\partial_\lambda S = \int d^2x\,(T\bar T)_\lambda$. McGough–Mezei–Verlinde showed a $T\bar T$-deformed CFT is dual to AdS with a **finite radial cutoff**. Adding a cosmological-constant term ("$T\bar T + \Lambda_2$") gives a boundary theory whose bulk is **de Sitter**; Gorbenko–Silverstein–Torroba (2018) developed this **dS/dS and $T\bar T$** route, where dS$_d$ is sliced by dS$_{d-1}$ and holographically described by two cutoff CFTs coupled to gravity. `[contested / promising toy handle]`

---

## 5. The current state — what IS understood / settled

**Bottom line: the entropy and thermodynamics are settled; a specific, agreed, unitary dual is not. But there are now concrete, testable prescriptions instead of just slogans.**

- **The target is rock-solid.** $T_{\rm GH}=H/2\pi$ and $S_{\rm dS}=A/4G=3\pi/(G\Lambda)$ are derived multiple independent ways and are as trustworthy as Hawking's black-hole results (see [OP6 §5](./OP6-de-sitter-entropy.md)). Static-patch holography must reproduce these. `[settled]`
- **A "central dogma" for cosmological horizons exists.** Shaghoulian (2110.13210) argues the black-hole "central dogma" — that a horizon behaves, from outside, like a unitary quantum system with $e^{A/4G}$ states living on the (stretched) horizon — extends to **cosmological** horizons. This is the conceptual charter of static-patch holography. `[believed within the program]`
- **Concrete entropy prescriptions have been written down.** Shaghoulian–Susskind (2201.03603) give explicit **monolayer** and **bilayer** rules that generalize RT/HRT to de Sitter by replacing the AdS boundary with static-patch horizons, and check them against expected answers. The two rules usually agree but **disagree in one setup** — deciding between them requires understanding the thermodynamic limit better. `[contested — the prescriptions exist but are not uniquely fixed]`
- **The observer has been put on rigorous footing.** Independently of "where the boundary is," the **von Neumann algebra / observer** program (Chandrasekaran–Longo–Penington–Witten; Witten) shows the static-patch-plus-observer algebra is **Type II**, which *has* a well-defined entropy that reproduces $S_{\rm gen}$ (see [OP6 §5, §9d](./OP6-de-sitter-entropy.md)). This is the most rigorous fixed point in the whole subject. `[settled within semiclassical gravity]`
- **$T\bar T$ gives a controlled deformation toward dS.** The dS/dS + $T\bar T$ construction (Gorbenko–Silverstein–Torroba 1811.07965) is a genuine, calculable handle that flows a cutoff AdS system toward de Sitter. `[believed as a toy model]`
- **Hyperfast scrambling is a sharp prediction.** Susskind (2109.14104) argues any dS dual must scramble information *faster* than any ordinary system ("hyperfast" complexity growth), distinguishing it from AdS black holes and giving the program a falsifiable target. `[contested]`

---

## 6. What is missing?

1. **No agreed location for the hologram.** Future infinity (dS/CFT), the stretched horizon (static-patch), and the observer's worldline (algebra) are all still on the table, and they are not obviously the same thing. `[contested]`
2. **dS/CFT's dual is non-unitary.** Its most direct incarnation cannot be an ordinary state-counting quantum mechanics (§4.4). `[settled that this is a problem]`
3. **Monolayer vs. bilayer is unresolved.** The two RT-generalizations disagree in at least one case, and no first-principles derivation (à la replica wormholes) yet selects one. `[contested]`
4. **No microstate count of 4-D de Sitter.** Even granting a stretched-horizon dual, nobody has counted $e^{S_{\rm dS}}$ states of *our* 4-D horizon from first principles — the parallel gap to the black-hole story before Strominger–Vafa (see [../thermodynamics-microstates/OP9-strominger-vafa-microstates.md](../thermodynamics-microstates/OP9-strominger-vafa-microstates.md)). `[open]`
5. **What is the Hamiltonian?** The static patch has bounded energy and no boundary time-translation to serve as a clean Hamiltonian; defining the dual dynamics is itself unsolved. `[open]`
6. **How do multiple patches fit together?** de Sitter has infinitely many overlapping static patches. Whether each is an independent "monolith," or they are redundant descriptions of one system, is disputed (Susskind's "GKS anomaly," 2106.03964). `[contested]`

---

## 7. Open questions & possible directions

- **Is the dual unitary or not?** dS/CFT says maybe not; static-patch holography insists it must be. Both cannot be the final word. `[contested]`
- **Monolayer or bilayer?** Which RT-generalization is correct, and can replica-wormhole methods (see [../information-paradox/OP1-factorization-puzzle.md](../information-paradox/OP1-factorization-puzzle.md)) derive it? `[contested]`
- **Does $T\bar T$ genuinely build de Sitter, or only a dS-like patch?** Is the deformed theory unitary, and does it reproduce $S_{\rm dS}$? `[speculative]`
- **Is the de Sitter Hilbert space finite-dimensional?** If the stretched-horizon dual is honest, dimension $\approx e^{S_{\rm dS}}$ (see [OP6 §7](./OP6-de-sitter-entropy.md)). `[speculative]`
- **What role does the observer play?** Is the observer a fundamental ingredient (as the Type II algebra suggests) or a crutch? `[open]`
- **Why hyperfast scrambling, and is any consistent quantum system that fast?** `[speculative]`

---

## 8. Where do we go from here? (strategic outlook)

**Bottom line: three complementary attacks coexist; expect clarification of the entropy prescriptions and the observer's role over the next few years, not a finished dual.**

After two decades of relative quiet following dS/CFT (2001), the field reignited around **2021** with Susskind's static-patch and "hyperfast" proposals (2106.03964, 2109.14104), Shaghoulian's cosmological-horizon central dogma (2110.13210), and the Shaghoulian–Susskind monolayer/bilayer prescriptions (2201.03603). Three loose camps now coexist:

1. **Static-patch holography** — the hologram lives on the **stretched horizon**; the dual is a unitary, hyperfast-scrambling quantum system.
2. **$T\bar T$ / dS-from-cutoff-AdS** — deform a controlled boundary theory until its bulk becomes de Sitter (dS/dS, 1811.07965).
3. **Algebra-of-observers** — don't ask for a boundary dual; rigorously define the observer's algebra and recover $S_{\rm gen}$ (see [OP6 §9d](./OP6-de-sitter-entropy.md)).

These are **complementary, not a consensus**. The tightest connection to something *calculable* runs through the double-scaled SYK (DSSYK) program (see [OP6 §9](./OP6-de-sitter-entropy.md)), which many hope will supply the explicit stretched-horizon quantum mechanics. `[contested / actively evolving]`

---

## 9. How do we go from here, possibly? (concrete approaches & tractability)

**Be warned up front:** as stressed in [OP6 §9](./OP6-de-sitter-entropy.md), **de Sitter is the least computationally tractable corner of holography** — there is no large-$N$ gauge dual to simulate and no manifestly-unitary Euclidean path integral. The handles below are partial.

**(a) Test and sharpen the monolayer/bilayer prescriptions.** Apply Shaghoulian–Susskind's rules (2201.03603) to more configurations (Schwarzschild–dS, multiple patches, dS with matter), find where they diverge, and try to derive the correct one from a replica computation. **Tractability: moderate** — the rules are explicit and checkable, but no derivation yet selects one.

**(b) Push the $T\bar T$ / dS-from-cutoff-AdS route.** Use the solvability of $T\bar T$ (1811.07965) to compute deformed spectra and entropies and test whether they reproduce $S_{\rm dS}$ and dS correlators. **Tractability: relatively good in 2-D/3-D** — $T\bar T$ is exactly solvable; the worry is unitarity/complex energies at the dS point. `[contested]`

**(c) Build the stretched-horizon quantum mechanics from DSSYK.** If double-scaled SYK really is a de Sitter dual (see [OP6 §9a](./OP6-de-sitter-entropy.md)), it *is* the static-patch hologram, and it is exactly solvable via chord diagrams. **Tractability: good, but currently lower-dimensional (2-D/3-D) de Sitter**, not our 4-D horizon.

**(d) Use the observer algebra as a consistency anchor.** The Type II algebra result fixes what a correct entropy *must* reduce to, disciplining every proposal even though it does not itself count microstates. **Tractability: high rigor, but organizes rather than counts.**

**Honest assessment:** the **DSSYK + $T\bar T$ combination is the current best bet for actual calculations**, but both live in **low-dimensional de Sitter**; lifting any of this to a microscopic hologram of our 4-D horizon's $e^{10^{122}}$ states remains **out of reach**. `[speculative]`

---

## 10. Connections to the other open problems

- **[OP6 — de Sitter entropy](./OP6-de-sitter-entropy.md):** OP6 asks *what the entropy $S_{\rm dS}=A/4G$ counts*; OP8 asks *where its hologram lives and what the dual theory is*. They are two halves of one question — a boundary/dual is precisely what would let you count the states. `[believed]`
- **[OP7 — cosmological islands](./OP7-cosmological-islands.md):** The island/QES machinery OP7 tries to import into cosmology is the *same* entropy prescription static-patch holography generalizes (monolayer/bilayer are RT-with-horizons). A correct dS hologram would tell island calculations *which* surfaces and baths are legitimate. `[believed]`
- **[OP1 — factorization puzzle](../information-paradox/OP1-factorization-puzzle.md):** Whether the dS dual is a *single* unitary theory or an *ensemble* echoes the AdS factorization puzzle; replica wormholes may be what ultimately selects monolayer vs. bilayer. `[contested]`
- **[../thermodynamics-microstates/OP9-strominger-vafa-microstates.md](../thermodynamics-microstates/OP9-strominger-vafa-microstates.md):** Static-patch holography wants, for de Sitter, exactly what Strominger–Vafa achieved for BPS black holes — a first-principles state count reproducing $A/4G$. dS is far harder because it is non-supersymmetric and boundary-free. `[speculative]`

---

## 11. Common misconceptions

- **"dS/CFT is just AdS/CFT with a sign flip."** No — the boundary becomes *spacelike* (an instant, not a place) and the dual becomes *non-unitary* with possibly complex weights. The differences are fatal to a naive transcription. `[settled]`
- **"The stretched horizon is a real physical membrane."** It is a **bookkeeping surface** for holographic degrees of freedom, not a material object; its precise location is a modeling choice. `[believed]`
- **"There is one hologram for the whole de Sitter universe."** Static-patch holography is **observer-dependent**: each static patch has its own horizon and its own would-be dual. Reconciling many patches is an open problem (the "GKS anomaly"). `[contested]`
- **"Monolayer and bilayer are the same thing."** They usually agree but **provably disagree** in at least one configuration; picking the right one is unsolved. `[contested]`
- **"$T\bar T$ has already built our universe holographically."** $T\bar T$ builds **low-dimensional, toy** de Sitter with unresolved unitarity issues — a promising handle, not a finished dual. `[speculative]`
- **"Holography obviously works without a boundary."** That is the *hypothesis under test*, not an established fact; it might fail, which would itself be a major result. `[contested]`

---

## 12. Key references (all arXiv IDs fetched and verified this session)

- **Strominger, hep-th/0106113**, "The dS/CFT Correspondence." *Proposes a Euclidean CFT on the dS boundary; abstract explicitly notes the dual is generically non-unitary with complex conformal weights.* `[verified]`
- **Gorbenko, Silverstein & Torroba, 1811.07965**, "dS/dS and $T\bar T$." *Builds de Sitter holographically by $T\bar T$-deforming (plus a cosmological term) cutoff-AdS boundary theories.* `[verified]`
- **Susskind, 2106.03964**, "De Sitter Holography: Fluctuations, Anomalous Symmetry, and Wormholes." *Static-patch program; the "GKS anomaly" and non-perturbative breaking of the dS symmetry among patches.* `[verified]`
- **Susskind, 2109.14104**, "Entanglement and Chaos in De Sitter Holography: An SYK Example." *Reformulates RT/complexity for dS; argues for hyperfast scrambling; proposes an SYK limit as a dS dual.* `[verified]`
- **Shaghoulian, 2110.13210**, "The central dogma and cosmological horizons." *Extends the black-hole central dogma (unitary $e^{A/4G}$-state horizon description) to cosmological horizons.* `[verified]`
- **Shaghoulian & Susskind, 2201.03603**, "Entanglement in De Sitter Space." *The monolayer and bilayer prescriptions generalizing RT/HRT to dS by replacing the AdS boundary with static-patch horizons; notes they disagree in one case.* `[verified]`
- **Strominger & Vafa, hep-th/9601029**, "Microscopic Origin of the Bekenstein-Hawking Entropy." *The black-hole benchmark static-patch holography aspires to match for dS.* `[verified]`

*(Foundational and adjacent results — Gibbons–Hawking 1977; Ryu–Takayanagi hep-th/0603001; the DSSYK↔dS proposals; the CLPW/Witten observer algebra — are cited and verified in [OP6 §12](./OP6-de-sitter-entropy.md) and [OP7](./OP7-cosmological-islands.md); consult those files rather than duplicating IDs here.)*

---

## 13. Glossary

- **Holographic principle:** gravity in a region equals a non-gravitational quantum theory on its boundary, one dimension lower.
- **AdS/CFT:** the concrete, well-tested holographic duality between anti-de Sitter gravity and a boundary conformal field theory.
- **de Sitter (dS) space:** maximally symmetric empty universe with $\Lambda>0$; the likely far future of our cosmos. Has spacelike boundaries only.
- **Static patch:** the causal diamond a single dS observer can access, bounded by their horizon at $r=1/H$.
- **Cosmological horizon:** observer-dependent one-way causal boundary at the Hubble radius $1/H$.
- **Stretched horizon:** a fictitious timelike surface just inside a horizon where holographic degrees of freedom are imagined to live; area gives $A/4G$.
- **dS/CFT:** Strominger's 2001 proposal placing a (non-unitary) Euclidean CFT on future infinity $\mathcal{I}^+$.
- **Static-patch holography:** the proposal that the dS hologram lives on the stretched horizon and is a unitary, fast-scrambling quantum system.
- **Monolayer / bilayer prescriptions:** two candidate generalizations of the RT/HRT entropy formula to de Sitter (Shaghoulian–Susskind).
- **Ryu–Takayanagi (RT) / HRT:** the holographic entanglement-entropy formula (minimal / extremal bulk surface area over $4G$).
- **$T\bar T$ deformation:** a solvable irrelevant deformation of a 2-D QFT equivalent to a finite radial cutoff in the bulk; with a cosmological term it can produce de Sitter.
- **Unitary:** probability-preserving quantum evolution; the property dS/CFT lacks and static-patch holography demands.
- **Hyperfast scrambling:** conjectured faster-than-any-ordinary-system spreading of information required of a dS dual.
- **Gibbons–Hawking entropy:** $S_{\rm dS}=A/4G=3\pi/(G\Lambda)$; the target all dS holography must reproduce.
- **GKS anomaly (Goheer–Kleban–Susskind):** tension between finite dS entropy and the full classical dS symmetry, forcing non-perturbative symmetry breaking among patches.

---

**Confidence note (citation integrity):** Every arXiv ID cited above was fetched and verified against its arXiv abstract page during this research session (titles, authors, and the specific claims used were confirmed). No arXiv identifiers were invented; adjacent foundational IDs are deferred to the already-verified reference lists in [OP6](./OP6-de-sitter-entropy.md) and [OP7](./OP7-cosmological-islands.md). Claims are tagged `[settled]/[believed]/[contested]/[speculative]`. **Overall maturity verdict: the *thermodynamics* ($S=A/4G$) is settled; the *location and identity of the de Sitter hologram* is an open, actively-contested frontier (reignited 2021–2026), and among the least computationally tractable problems in the holography landscape.**
