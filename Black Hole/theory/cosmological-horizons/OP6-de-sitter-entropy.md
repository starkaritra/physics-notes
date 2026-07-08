# OP6 — The Entropy of de Sitter Space and the Cosmological Horizon: Holography for an Expanding Universe

## 1. One-paragraph summary

Our universe is expanding, and the expansion is *speeding up*. In the far future it will look like an empty space with a built-in repulsion — a **de Sitter (dS) universe**. Such a universe wraps every observer in a **cosmological horizon**: a glowing boundary beyond which we can never see or send a signal. In 1977 Gibbons and Hawking showed this horizon behaves like a hot object with a temperature and an **entropy** equal to one quarter of its area, $S = A/4G$ — exactly the famous formula for a black hole. For black holes we now have a decent story about *what those bits of entropy are* (microscopic quantum states). For the **cosmological horizon of our own universe, we do not.** Worse, the most successful tool for counting gravitational entropy — **holography** — was built for a different kind of universe (anti-de Sitter, AdS) that has a convenient outer wall to "hang the hologram on." De Sitter has no such wall. This document explains why de Sitter entropy is solid as thermodynamics but mysterious as microscopic counting, surveys the active 2021–2026 attempts (static-patch holography, double-scaled SYK, cosmological-horizon thermodynamics), and is candid that this is the **most speculative and least computationally tractable** corner of quantum gravity. `[settled: the thermodynamics] / [open: the microscopics]`

---

## 2. The Problem

**Plainly.** Picture a totally empty universe that, despite being empty, *pushes itself apart* faster and faster. If you live in it, you can only ever see out to a certain distance. Past that distance, things are racing away so fast their light can never reach you. That edge is the **cosmological horizon** — like a horizon at sea, but one you can *never* sail to, because the sea itself keeps stretching. Strangely, that edge is warm, and it carries a gigantic amount of "hidden information" (entropy). The puzzle: **hidden information is supposed to be made of countable things — microscopic states. What are the things here, and where are they?**

**Precisely.** A spacetime with a positive cosmological constant $\Lambda > 0$ and nothing else is **de Sitter space**. A single observer sees only their **static patch** — the region they can causally interact with — bounded by a horizon at radius $\ell = 1/H$, where $H$ is the Hubble rate. Gibbons and Hawking (1977) showed this horizon radiates at temperature $T = H/2\pi$ and carries entropy $S = A/4G$. The open problem is to give a **microscopic, unitary quantum description** whose state-count reproduces $S$, the way string theory and holography reproduce certain black-hole entropies. The obstruction is structural: holography normally lives on a *spatial boundary at infinity*, and de Sitter **has no spatial boundary** — only past/future infinity, which are spacelike. So we don't even know *where the dual theory lives*, or whether it is an ordinary (unitary) quantum theory at all. `[open]`

---

### Visual — the static patch (an observer boxed in by a horizon)

```mermaid
flowchart TB
    OUT["Outside the horizon: forever unknowable — hidden entropy S = A/4G ~ 10^122"]
    subgraph HOR["cosmological horizon  (r = 1/H)"]
        OBS(["(o) you — the observer at the centre"])
    end
    OUT -. "accelerating expansion: no signal can cross r = 1/H" .-> HOR
```

*In de Sitter space every observer sits at the centre of a spherical horizon of radius $r = 1/H$. Because the expansion accelerates, anything past it recedes faster than light can cross — permanently out of reach. Its area gives the Gibbons–Hawking entropy $S = A/4G = 3\pi/(G\Lambda)$. Crucially — unlike Anti-de Sitter space — **there is no outer boundary** on which to anchor a hologram, which is exactly why de Sitter holography is so hard.*

## 3. Premise & why it matters

This is not an academic toy. **Observation strongly indicates we live in an accelerating universe** (the 1998 supernova results; later corroborated by the cosmic microwave background and large-scale structure), driven by something that behaves like a small positive $\Lambda$ — "dark energy." If $\Lambda$ truly is a constant, the cosmos asymptotes to de Sitter: galaxies leave our horizon one by one, and we are left with an empty, warm, finite-entropy box. `[believed — depends on dark energy being a true constant, which is itself observationally contested]`

So the entropy of de Sitter is, quite literally, **a candidate for the entropy of the actual universe we inhabit**, in its final state. If $S = A/4G = \pi/(G H^2)$ counts *something*, then the universe has a **finite number of fundamental degrees of freedom** — roughly $e^{10^{122}}$ for the observed $\Lambda$. That number is enormous but *finite*, and a finite Hilbert space changes everything: no exact observables, no infinitely sharp measurements, possible "Poincaré recurrences," and a hard ceiling on how much can ever be known. Understanding dS entropy is therefore tangled up with **the deepest question of whether physics in our universe is fundamentally finite.** `[speculative]`

---

## 4. Background knowledge required

### 4.1 Cosmological constant and accelerating expansion
**Simple:** Einstein's equations relate matter/energy to the curving of spacetime. You can add one extra term, $\Lambda$, a constant energy of empty space itself. Positive $\Lambda$ acts like anti-gravity: it pushes space apart. **Analogy:** raisins in rising dough — every raisin sees all others receding, and with $\Lambda$ the dough's rising *accelerates*. *Breaks down because:* there is no edge to the dough and no "outside oven" — the stretching is of space itself.

**Precise:** $G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi G\, T_{\mu\nu}$. Empty space with $\Lambda>0$ and $T_{\mu\nu}=0$ solves to de Sitter space with **Hubble rate** $H = \sqrt{\Lambda/3}$ and scale factor $a(t)\propto e^{Ht}$ (exponential expansion).

### 4.2 The Hubble parameter
**Simple:** $H$ tells you how fast space stretches. Bigger $H$ = faster expansion = closer horizon. **Analogy:** $H$ is the "stretch rate" of a rubber sheet; $1/H$ is how far away a dot must be before it's receding faster than light can crawl back.

**Precise:** $H = \dot a/a$. In de Sitter $H$ is constant. The **Hubble radius** $\ell = c/H = 1/H$ (with $c=1$) sets the horizon size.

### 4.3 Horizons in general relativity
**Simple:** A horizon is a one-way causal boundary. A **black-hole horizon** traps things *inside*; a **cosmological horizon** traps you *outside* — it's the surface beyond which the universe's expansion outruns light. **Analogy:** a wall of fog that always sits the same distance from you no matter how you move toward it; you can never reach it, and you can never see past it. *Breaks down because:* the cosmological horizon is **observer-dependent** — your neighbor a billion light-years away has a *different* horizon. It is not a fixed object in space.

**Precise:** In static coordinates the dS metric is

$$ds^2 = -\left(1 - H^2 r^2\right)dt^2 + \frac{dr^2}{1 - H^2 r^2} + r^2 d\Omega^2.$$

The horizon is at $r = 1/H$, where the $g_{tt}$ factor vanishes — exactly like the Schwarzschild black-hole horizon, but here you are *inside* it.

### 4.4 Gibbons–Hawking temperature and entropy
**Simple:** Just as a black hole glows (Hawking radiation), the cosmological horizon glows too. The empty de Sitter vacuum feels *warm*. And the horizon carries entropy proportional to its area. **Analogy:** the horizon is a hot, faintly glowing ceiling enclosing your room; the bigger your room, the more "hidden stuff" its walls can hold.

**Precise (the core equations):**

$$\boxed{T_{\rm GH} = \frac{H}{2\pi}, \qquad S_{\rm dS} = \frac{A}{4G} = \frac{\pi}{G H^2} = \frac{3\pi}{G\Lambda}.}$$

Here $A = 4\pi \ell^2 = 4\pi/H^2$ is the horizon area (in 4D). Note the inverse relation: **smaller $\Lambda$ (slower expansion) means a *bigger* horizon and *more* entropy.** Our universe's tiny $\Lambda$ gives a colossal $S \sim 10^{122}$. This is **the largest entropy in the observable universe.** `[settled]`

### 4.5 AdS vs dS, and why holography loves AdS but resists dS
**Simple:** **Anti-de Sitter (AdS)** is the opposite of dS: $\Lambda<0$, space curls *inward* like the inside of a bowl, and it has a well-defined "edge at infinity." Holography (the **AdS/CFT correspondence**) says the gravity inside the bowl is exactly equal to an ordinary quantum theory living *on the rim*. The rim is the screen; the inside is the hologram. **De Sitter has no rim** — only a beginning of time and an end of time. So there's nowhere obvious to put the screen.

**Analogy:** AdS is a snow-globe — there's a glass surface to paint the picture on, and the 3D scene inside is encoded in the 2D paint. De Sitter is more like a *room with no walls, only a floor (the past) and a ceiling (the future)*, both of which are moments in time rather than places in space. Painting a hologram "on a moment" is conceptually strange. *Where the analogy breaks:* in dS/CFT the "screen" is literally the infinite future, reached only after infinite time, and the would-be dual theory turns out **non-unitary** (see §6).

**Precise:** AdS has a **timelike conformal boundary** $\mathbb{R}\times S^{d-1}$ — a place, persisting through time, where boundary operators and a Hamiltonian make sense; this is why AdS/CFT works so cleanly. dS has **spacelike boundaries** $\mathcal{I}^\pm$ (past/future infinity). A static-patch observer instead has only a **horizon**, not an asymptotic region. There is no boundary time translation to serve as a clean Hamiltonian; energy in the static patch is subtle and bounded. This is the structural root of the whole problem. `[settled that the structure differs; open how to exploit it]`

---

## 5. The current state — what IS understood / settled

- **The thermodynamics is rock-solid.** $T_{\rm GH}=H/2\pi$ and $S_{\rm dS}=A/4G$ are derived multiple independent ways (Euclidean path integral / the sphere partition function, periodicity of imaginary time, particle detector response). They are as trustworthy as Hawking's black-hole results. `[settled]`
- **dS is the most entropic state.** Among spacetimes with given $\Lambda>0$, **empty de Sitter has the *maximum* entropy** — adding a black hole (Schwarzschild–de Sitter) *lowers* total horizon entropy. Pure dS is the "ground state" of maximal ignorance. `[settled]` (Seen vividly in the Nariai limit, e.g. Anninos, 1205.3855.)
- **A "first law" and generalized entropy work.** Horizon thermodynamics $dE = T\,dS$ and the generalized second law extend to cosmological horizons. Recent **von Neumann algebra** analyses (Chandrasekaran–Longo–Penington–Witten, 2206.10780; Witten, 2303.02837) put the **observer's** algebra on rigorous footing and recover $S_{\rm gen}$ for the static patch as a genuine entropy — *provided you include an observer*. `[settled within semiclassical gravity]`
- **There is a finiteness conjecture.** Bousso's **N-bound** (hep-th/0010252): total observable entropy in any universe with $\Lambda>0$ is bounded by $S_{\rm dS}=3\pi/G\Lambda$. This is widely accepted as a *bound*. `[believed]`

**Bottom line:** We know dS *behaves* thermodynamically like a system with $e^{A/4G}$ states. We do **not** know what those states are.

---

## 6. What is missing?

1. **No agreed microstate counting.** For certain black holes, string theory counts the microstates and reproduces $A/4G$. **For de Sitter, no analogous controlled counting exists.** We have a number ($e^{S_{\rm dS}}$) with no agreed list of things it counts. `[open]`

2. **No spatial boundary, so no obvious hologram.** AdS/CFT's entire machinery rests on a timelike boundary. dS lacks one. Every proposal must invent an unconventional home for the dual. `[open]`

3. **dS/CFT is sick where it matters.** Strominger's **dS/CFT** (hep-th/0106113) proposes a Euclidean CFT living on the *future boundary* $\mathcal{I}^+$. It elegantly reproduces some correlators — but the dual CFT is generically **non-unitary** and can have **complex conformal weights** (Strominger says this explicitly in the abstract). A non-unitary "quantum theory" is not a normal quantum mechanics, so it's unclear it can *count* a sensible Hilbert space. `[contested]`

4. **What does the observer even measure?** With a finite Hilbert space, there are **no exact observables** and possible **Poincaré recurrences** — the universe would, after fantastically long times, nearly repeat. Banks–Fischler–Paban ("Recurrent Nightmares," hep-th/0210160) argue finiteness makes the mathematical recurrences unmeasurable, and that the quantum theory of dS is **not unique**. This is conceptually unsettling, not a calculation we can yet do. `[speculative]`

5. **Energy and the Hamiltonian are slippery.** In the static patch, energy is bounded and the natural "time" is the observer's proper time, not a boundary time. Defining the dual Hamiltonian is itself a research problem. `[open]`

---

## 7. Open questions & possible directions

- **Is the de Sitter Hilbert space finite-dimensional?** (Banks; Fischler; Bousso.) If yes, dimension $\approx e^{S_{\rm dS}}$. This is the **single biggest conceptual fork.** `[speculative]`
- **What plays the role of the boundary?** Candidates: the future boundary $\mathcal{I}^+$ (dS/CFT), the **stretched horizon** just inside the cosmological horizon (static-patch holography), or **the observer's worldline** itself (algebra-of-observers approach). `[contested]`
- **Is the dual unitary?** dS/CFT says maybe not; static-patch approaches insist it must be. These cannot both be the final word. `[contested]`
- **Why "hyperfast" scrambling?** Susskind (2109.14104) argues a dS dual must scramble information *faster* than any ordinary system (complexity grows "hyperfast"), unlike AdS black holes. Is there a consistent quantum system that does this? `[speculative]`
- **Does DSSYK genuinely *equal* de Sitter, or only mimic it?** (See §9.) `[contested]`
- **How does the observer's presence change the entropy?** The algebra approach suggests an observer is *necessary* to even define $S_{\rm gen}$. Is the observer fundamental or a crutch? `[open]`

---

## 8. Where do we go from here? (strategic outlook)

The honest strategic picture: **this is a young, fast-moving, and unsettled program.** After two decades of relative stagnation following dS/CFT (2001), the field reignited around **2021** with Susskind's static-patch / "hyperfast" proposals and accelerated through **2023–2026** with the **double-scaled SYK (DSSYK) ↔ de Sitter** correspondence and the **von Neumann algebra / observer** framework. Three loose camps now coexist:

1. **Static-patch holography (Susskind and collaborators, 2021+):** put the hologram on a **stretched horizon** *inside* the cosmological horizon; the dual is an ordinary unitary quantum system that scrambles hyperfast (2109.14104, 2109.01322).
2. **Microscopic models (Banks–Fischler "holographic spacetime"; DSSYK):** propose explicit finite quantum systems whose coarse behavior reproduces semiclassical dS (2306.05264; 2310.16994).
3. **Algebra-of-observers (CLPW / Witten, 2022+):** don't ask for a boundary dual at all; rigorously define the *observer's* operator algebra and recover $S_{\rm gen}$ (2206.10780, 2303.02837).

These are **complementary attacks, not a consensus.** No one of them yet counts $e^{S_{\rm dS}}$ microstates of *4D* de Sitter from first principles. Expect the next few years to clarify the DSSYK dictionary and the role of the observer; do **not** expect a finished theory soon. `[contested / actively evolving]`

---

## 9. How do we go from here, possibly? (concrete approaches & tractability)

**Be warned up front:** of the open problems in holography, **de Sitter is the *least* computationally tractable.** There is no large-$N$ gauge-theory dual to simulate, no clean Euclidean path integral that's manifestly unitary, and the would-be duals are exotic. Concrete tractable handles are scarce — which is exactly why the toy models below matter so much.

**(a) Double-scaled SYK (DSSYK) numerics and chord combinatorics.** The **SYK model** is a solvable quantum system of $N$ randomly-coupled fermions. In a special **double-scaling limit**, its correlators are computable exactly via "chord diagrams." Narovlansky–Verlinde (2310.16994) proposed that **two DSSYK models glued at infinite temperature** reproduce a massive scalar's Green's function in **3D de Sitter**, with $R_{\rm dS}/G_N = 4\pi N/p^2$. Follow-ups (Verlinde 2402.00635; Verlinde–Zhang 2402.02584; Tietto–Verlinde 2502.03869; Narovlansky et al. 2506.02109) match more structure, including **two notions of temperature** and the dS entropy. **Tractability: relatively good** — DSSYK is exactly solvable, so this is the one place you can actually *compute*. **Caveat:** mostly **low-dimensional (3D, even effectively 2D/JT) de Sitter**, not our 4D universe, and whether the match is a true *duality* or a clever *mimicry* is `[contested]`.

**(b) Static-patch toy models / stretched-horizon dynamics.** Model the stretched horizon as a fast-scrambling quantum system; test "hyperfast" complexity growth and the matching of rare-fluctuation rates between gravity and matrix-theory calculations (Susskind 2109.01322 reports such matches for Schwarzschild–dS black holes and the Nariai transition). **Tractability: moderate** — qualitative matches exist; a full Hamiltonian does not.

**(c) Finite-$N$ matrix / "holographic spacetime" models.** Banks–Fischler-style constructions (e.g. A–Banks–Fischler 2306.05264) build *explicitly finite, unitary, causal* quantum models of **3D** dS from the covariant entropy bound, qualitatively reproducing semiclassical features. **Tractability: model-building stage** — promising in principle, hard to push to 4D.

**(d) Algebraic / observer methods.** Not numerics but rigorous mathematics: classify the observer's von Neumann algebra (it turns out to be **Type II**, which *has* a well-defined entropy), and derive $S_{\rm gen}$ (CLPW 2206.10780; CPW 2209.10454 for the AdS analog; Witten 2303.02837). **Tractability: high rigor, but it *defines* and *organizes* the entropy rather than *counting microstates*.**

**Honest assessment:** the **DSSYK route is the current best bet for actual calculations**, precisely because it's solvable — but it currently targets **lower-dimensional de Sitter**, and lifting any of this to a microscopic count of our 4D horizon's $e^{10^{122}}$ states remains **out of reach.** `[speculative]`

---

## 10. Connections to the other open problems

- **AdS holography & quantum error correction (QEC):** Everything we trust about gravitational entropy comes from AdS/CFT, where the bulk is encoded in the boundary like a **quantum error-correcting code**. dS forces us to ask whether holography survives *without* a boundary — it's the stress test of the whole holographic paradigm. The **Type II algebra** results (CPW 2209.10454; CLPW 2206.10780) build a bridge from the AdS black-hole story to the dS observer story.
- **Islands and the black-hole information problem:** The "island" formula resolved the Page curve for black holes by including disconnected entropy regions. The **same generalized-entropy / quantum-extremal-surface machinery** is what the dS algebra approach leans on, suggesting the cosmological-horizon problem and the black-hole information problem are **two faces of one issue: what does horizon entropy count?** (Shaghoulian's "central dogma for cosmological horizons," 2110.13210, makes this parallel explicit.)
- **OP7 — cosmological islands:** A direct sibling problem — applying island/replica techniques to *cosmological* horizons and de Sitter braneworlds. OP6 (what the entropy *is*) and OP7 (how to *compute* it via islands) are tightly coupled. `[believed]`

---

## 11. Common misconceptions

- **"dS entropy is just black-hole entropy."** Both give $A/4G$, but the **causal structure is inverted**: a black-hole observer is *outside* a horizon enclosing a singularity; a dS observer is *inside* a horizon enclosing *themselves*. dS entropy is **observer-dependent** and has no localized "object" behind it. `[settled]`
- **"The entropy counts the stuff *outside* the horizon."** Tempting, but there is no invariant "outside" — every observer has a different horizon, and the global past/future boundaries are not "places." The entropy is better thought of as the **information inaccessible to a given observer**, not a tally of hidden galaxies. `[believed]`
- **"Bigger $\Lambda$ means more entropy."** Backwards. $S = \pi/(GH^2) = 3\pi/(G\Lambda)$: **smaller $\Lambda$ → bigger horizon → more entropy.** Our small $\Lambda$ is why our horizon entropy is astronomically large. `[settled]`
- **"dS/CFT is just AdS/CFT with a sign flip."** No — the boundary becomes *spacelike* and the dual becomes *non-unitary/complex*. The differences are fatal to a naive transcription. `[settled]`
- **"We can see the cosmological horizon like the CMB."** The CMB is a surface in our *past*; the cosmological *event* horizon is a future causal boundary. Different surfaces, often conflated. `[settled]`
- **"A finite Hilbert space is established."** It's a **conjecture** (Banks, Fischler, Bousso), not a theorem. `[speculative]`

---

## 12. Key references (all arXiv IDs verified on arxiv.org, June 2026)

- **Gibbons & Hawking (1977), Phys. Rev. D 15, 2738**, "Cosmological event horizons, thermodynamics, and particle creation." *The foundational paper: $T=H/2\pi$, $S=A/4G$ for the cosmological horizon.* `[verified — journal; predates arXiv, no arXiv ID]`
- **Strominger, hep-th/0106113**, "The dS/CFT Correspondence." *Proposes a CFT on the dS boundary; abstract explicitly notes the dual is generically non-unitary with complex conformal weights.* `[verified]`
- **Bousso, hep-th/0010252**, "Positive vacuum energy and the N-bound." *Total observable entropy bounded by $1/\Lambda$; supports finite degrees of freedom.* `[verified]`
- **Banks, hep-th/0007146**, "Cosmological Breaking of Supersymmetry?" *Early argument tying $\Lambda$ to a finite-dimensional, SUSY-breaking dS Hilbert space.* `[verified]`
- **Banks, Fischler & Paban, hep-th/0210160**, "Recurrent Nightmares?: Measurement Theory in de Sitter Space." *Finite Hilbert space ⇒ irreducible measurement inaccuracy; dS quantum theory not unique.* `[verified]`
- **A, Banks & Fischler, 2306.05264**, "Quantum theory of three-dimensional de Sitter space." *An explicit finite, unitary, holographic 3D dS model.* `[verified]`
- **Susskind, 2109.14104**, "Entanglement and Chaos in De Sitter Holography: An SYK Example." *Reformulates RT/complexity for dS; argues for hyperfast scrambling; proposes a limit of SYK as a dS dual.* `[verified]`
- **Susskind, 2109.01322**, "Black Holes Hint Towards De Sitter-Matrix Theory." *Matches gravitational and matrix-theory rare-fluctuation rates in Schwarzschild–dS.* `[verified]`
- **Shaghoulian, 2110.13210**, "The central dogma and cosmological horizons." *Extends the black-hole "central dogma" (unitary $e^{A/4G}$-state description) to cosmological horizons.* `[verified]`
- **Chandrasekaran, Longo, Penington & Witten, 2206.10780**, "An Algebra of Observables for de Sitter Space." *Type II algebra for the static patch + observer; rigorous generalized entropy.* `[verified]`
- **Chandrasekaran, Penington & Witten, 2209.10454**, "Large N algebras and generalized entropy." *AdS-side Type II algebra deriving $S_{\rm gen}$; the bridge to the dS construction.* `[verified]`
- **Witten, 2303.02837**, "Algebras, Regions, and Observers." *Observer-worldline algebras; the dS static patch as the key example.* `[verified]`
- **Narovlansky & Verlinde, 2310.16994**, "Double-scaled SYK and de Sitter Holography." *Seminal DSSYK↔3D-dS proposal; matches a massive-scalar Green's function.* `[verified]`
- **Verlinde, 2402.00635**, "Double-scaled SYK, Chords and de Sitter Gravity." *Derives DSSYK chord rules from quantizing Schwarzschild–dS.* `[verified]`
- **Verlinde & Zhang, 2402.02584**, "SYK Correlators from 2D Liouville–de Sitter Gravity." *Candidate exactly-soluble 2D gravity dual of DSSYK.* `[verified]`
- **Tietto & Verlinde, 2502.03869**, "A microscopic model of de Sitter spacetime with an observer." *Derives a 3D Schwarzschild–dS entropy formula and matches DSSYK spectral density.* `[verified]`
- **Narovlansky et al., 2506.02109**, "Towards a microscopic description of de Sitter dynamics." *SYK-based dynamical observables anchored to a worldline; OTOCs in dS.* `[verified]`
- **Goel, Narovlansky & Verlinde, 2301.05732**, "Semiclassical geometry in double-scaled SYK." *Shows DSSYK builds an emergent (A)dS bulk geometry.* `[verified]`
- **Anninos, 1205.3855**, "De Sitter Musings." *Pedagogical review: Schwarzschild–dS, Nariai limit, dS holography proposals, static-patch vs metaobserver.* `[verified]`

---

## 13. Glossary

- **de Sitter (dS) space:** maximally symmetric empty universe with $\Lambda>0$; expands exponentially. Our universe's likely far future.
- **Anti-de Sitter (AdS) space:** empty universe with $\Lambda<0$; has a timelike boundary at infinity. The home of standard holography.
- **Cosmological constant $\Lambda$:** constant energy density of empty space; $\Lambda>0$ drives accelerating expansion.
- **Hubble parameter $H$:** rate of cosmic stretching; $H=\sqrt{\Lambda/3}$ in dS. Horizon sits at $r=1/H$.
- **Cosmological (event) horizon:** observer-dependent one-way causal boundary at $r=1/H$; light from beyond never reaches you.
- **Static patch:** the region a single dS observer can causally access, bounded by their horizon.
- **Gibbons–Hawking temperature:** $T=H/2\pi$; the warmth of the dS vacuum.
- **Gibbons–Hawking entropy:** $S=A/4G=\pi/(GH^2)=3\pi/(G\Lambda)$; the entropy of the cosmological horizon.
- **Holography / AdS/CFT:** equivalence between gravity in a bulk and a quantum field theory on its boundary.
- **dS/CFT:** Strominger's proposed dS analog, with a (non-unitary) Euclidean CFT on future infinity.
- **Stretched horizon:** a fictitious surface just inside a horizon where holographic degrees of freedom are imagined to live.
- **SYK / Double-Scaled SYK (DSSYK):** a solvable model of randomly-coupled fermions; in the double-scaling limit it is exactly computable and is the leading candidate dS toy dual.
- **von Neumann algebra (Type II):** an operator algebra with a well-defined trace and entropy; used to define static-patch + observer entropy rigorously.
- **Generalized entropy $S_{\rm gen}$:** area/4G plus matter entropy; the quantity that obeys the generalized second law.
- **Poincaré recurrence:** in a finite system, the near-return of any state after an enormous time.
- **N-bound:** Bousso's conjecture that observable entropy $\le 3\pi/(G\Lambda)$.
- **Unitary:** probability-preserving quantum evolution; the property dS/CFT seems to lack and static-patch holography insists upon.

---

**Confidence note (citation integrity):** Every arXiv ID above was fetched and verified against the arXiv abstract page/API during this research (titles, authors, and relevant claims confirmed). The Gibbons–Hawking 1977 paper predates arXiv and is cited by its journal reference only — no arXiv ID was invented for it. Claims are tagged `[settled]/[believed]/[contested]/[speculative]`; this subfield is **young and unsettled (active 2021–2026)**, so several "directions" may look different within a year. **Overall novelty/maturity verdict: the *thermodynamics* is settled; the *microscopic holography* is an open, actively-contested research frontier — and the least computationally tractable cluster in the holography landscape.**

