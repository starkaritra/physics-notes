# OP3 — Bulk Reconstruction and Holography as Quantum Error Correction: Spacetime from Entanglement

## 1. One-Paragraph Summary

In the AdS/CFT correspondence, a universe with gravity living in a (d+1)-dimensional "bulk" is exactly equivalent to a quantum theory *without* gravity living on its d-dimensional "boundary" — a genuine hologram. The deep puzzle is: **how is the interior of that universe stored on its edge?** The modern answer, due to Almheiri, Dong, and Harlow, is startling: the bulk is encoded on the boundary the way a fault-tolerant quantum computer protects its data — as a **quantum error-correcting code**. Each chunk of interior spacetime is written *redundantly and non-locally* across the boundary, so that erasing part of the boundary doesn't destroy the interior information. Tying this together is the **Ryu–Takayanagi formula**, S = Area/4G, which says the *entanglement* of the boundary quantum state literally measures the *geometric area* of surfaces in the bulk — leading to the slogan "**spacetime is built from entanglement**." This document explains what is rigorously established [settled], what is strongly believed [believed], and the sharp open problem: we do *not* know the exact code, how it fails at the level of tiny non-perturbative effects, or precisely *why* entanglement weaves itself into smooth geometry.

## 2. The Problem (Plain, Then Precise)

**Plain version.** Imagine the entire 3D contents of a room — every object, every position — were perfectly recorded on the 2D walls. That's a hologram. AdS/CFT says our gravitational "room" (the bulk) is exactly such a recording on its walls (the boundary). The problem: *what is the dictionary?* If I point at a specific atom floating in the middle of the room, **which marks on the walls encode it?** And why does that encoding look so robust — why can I smudge out a big patch of wall and still recover the atom?

**Precise version.** AdS/CFT [believed, with overwhelming evidence] states that a quantum gravity theory in asymptotically Anti-de Sitter space (AdS$_{d+1}$) is dual to a conformal field theory (CFT$_d$) on its conformal boundary. *Bulk reconstruction* is the problem of expressing a local bulk operator $\phi(x)$ — an observable at an interior point $x$ — in terms of boundary operators $\mathcal{O}(y)$. The puzzle, sharpened by Almheiri–Dong–Harlow (ADH), is that this map is **not one-to-one in the naive way**: a single bulk operator can be represented on *many different* boundary subregions, and is protected against erasure of any one of them. That is the defining signature of a **quantum error-correcting code (QEC)**. The open problem is to characterize this code *exactly and non-perturbatively* in $G_N$ (Newton's constant), and to understand precisely where and how the smooth geometric ("the room exists") description breaks down.

### Visual — holography as redundant, error-correcting storage

```mermaid
flowchart LR
    subgraph BDY["2D Boundary (the hologram / hard drive)"]
        A["region A"]
        B["region B"]
        C["region C"]
    end
    PHI(["Bulk operator φ deep in the interior — recoverable from ANY two regions"])
    A --- PHI
    B --- PHI
    C --- PHI
```

*A single point deep in the 3D bulk is encoded **redundantly and non-locally** across the 2D boundary — like a file stored with parity across several disks (RAID). Erase any one boundary region and the bulk operator $\phi$ still survives in the other two. This is the precise sense in which holography is a **quantum error-correcting code**, and the strongest hint that spacetime is woven from boundary entanglement.*

## 3. Premise & Why It Matters: Spacetime From Entanglement

The revolutionary premise is that **geometry is not fundamental — it is an emergent, coarse-grained description of quantum entanglement** in the boundary theory.

Mark Van Raamsdonk's thought experiment makes this vivid [believed]. Take the boundary state and imagine *dialing down* the entanglement between its left and right halves. As the mutual entanglement shrinks toward zero, the bulk geometry connecting the two corresponding regions *pinches off and tears apart*. Disentangle completely, and spacetime splits into two disconnected pieces. **Entanglement is the thread that sews regions of spacetime together.** Conversely, the famous **ER = EPR** slogan of Maldacena and Susskind proposes that an Einstein–Rosen bridge (ER, a wormhole) is the *same thing* as an EPR pair (two maximally entangled particles): entanglement *is* a microscopic wormhole.

Why it matters: this reframes the deepest question in physics. Instead of "quantize gravity by quantizing the metric," the program says "**find the quantum information structure whose coarse-grained shadow is geometry.**" If correct, spacetime, locality, and even the smooth notion of "distance" are emergent — like temperature emerging from molecular motion. This is the "**It from Qubit**" thesis: *it* (geometry, the bulk) comes from *qubits* (boundary entanglement).

## 4. Background Knowledge Required

### 4.1 AdS/CFT Holography

**Simple.** AdS space is a "box with a wall at infinity" — gravity in a universe with negative cosmological constant, shaped like an infinite cylinder. Its boundary is the surface of that cylinder. Holography says: physics *inside* (with gravity) = physics *on the surface* (no gravity), exactly.

**Precise.** Maldacena's original example: Type IIB string theory on AdS$_5\times S^5$ is dual to $\mathcal{N}=4$ super-Yang–Mills theory in 4D. The bulk gravitational coupling $G_N$ maps to $1/N^2$ in the boundary gauge theory, so **classical gravity ($G_N\to 0$) = large-$N$ limit**. The radial direction of the bulk emerges as an *energy scale* on the boundary (UV near the boundary, IR deep inside).

**Analogy.** A 2D security-camera feed perfectly capturing a 3D room. *Breaks down because:* the boundary theory is not a literal "image" — it's a fully interacting quantum system, and the map is wildly non-local.

### 4.2 Entanglement Entropy

**Simple.** A measure of *how much* two parts of a quantum system "know about" each other. Split a system into region $A$ and its complement; the entanglement entropy quantifies their quantum correlation.

**Precise.** For a state $\rho$, the reduced density matrix of region $A$ is $\rho_A = \mathrm{Tr}_{\bar A}\,\rho$. The **von Neumann entropy** is

$$S_A = -\mathrm{Tr}\,(\rho_A \ln \rho_A).$$

A useful derived quantity is the **mutual information** $I(A{:}B) = S_A + S_B - S_{AB}\ge 0$, which bounds *all* correlations between $A$ and $B$.

**Analogy.** Two pages of a shredded letter: if reading both together reveals far more than reading each alone, they're "entangled." *Breaks down because:* quantum entanglement has no classical counterpart for things like negative conditional entropy.

### 4.3 RT / HRT Surfaces — The Bridge

**Simple.** This is the punchline formula connecting *information* to *geometry*. To compute how much a boundary region is entangled with the rest, find the smallest "soap-film" surface hanging into the bulk that ends on that region's edge. **The area of that film, in the right units, IS the entanglement.**

**Precise.** The **Ryu–Takayanagi (RT) formula** [settled for static cases, *proven* by Lewkowycz–Maldacena]:

$$S_A = \frac{\text{Area}(\gamma_A)}{4 G_N},$$

where $\gamma_A$ is the *minimal-area* bulk surface homologous to boundary region $A$. The covariant generalization for time-dependent spacetimes is the **HRT** (Hubeny–Rangamani–Takayanagi) prescription, replacing "minimal" with "extremal" surfaces. Quantum corrections (Faulkner–Lewkowycz–Maldacena, and Engelhardt–Wall's **quantum extremal surfaces**) add the bulk entanglement entropy:

$$S_A = \frac{\text{Area}(\gamma_A)}{4 G_N} + S_{\text{bulk}}(\text{entanglement wedge}) + \dots$$

This is the same structure as the Bekenstein–Hawking black-hole entropy $S = A/4G$ — RT is its generalization to *any* boundary region. **Note the factor of $1/G_N$: tiny $G_N$ means huge entropy, i.e., classical geometry corresponds to enormous entanglement.**

**Analogy.** The cheapest fence (minimal surface) enclosing a region tells you its "information cost." *Breaks down because:* the "fence" lives in a higher-dimensional curved space and the area is the *entropy*, not a perimeter you'd measure with a ruler on the boundary.

### 4.4 Quantum Error Correction (QEC) Basics

**Simple.** To protect quantum information from noise, you don't store one qubit in one place — you smear it across many physical qubits so that damaging a few doesn't destroy the message. **Redundancy through non-locality.**

**Precise.** A QEC code embeds a small *logical* (or *code*) Hilbert space inside a large *physical* Hilbert space: $\mathcal{H}_{\text{code}} \subset \mathcal{H}_{\text{phys}}$. Logical operators acting on encoded information can be represented in many physically distinct ways. **Operator-algebra QEC** (the relevant flavor here) says a logical operator $\mathcal{O}$ can be *reconstructed* on a subregion $A$ if and only if its information lies within $A$'s recoverable algebra. The **Knill–Laflamme conditions** specify when erasures are correctable.

**Analogy.** *Secret sharing*: split a password so any 3 of 5 trustees can reconstruct it, but no single one can. Also like **RAID** disk arrays — data spread across drives survives a drive failure. *Breaks down because:* in holography the "code" is fixed by gravity itself, not designed by an engineer, and it is only *approximate*.

### 4.5 Tensor Networks / MERA

**Simple.** A way to build a complicated entangled quantum state out of simple "tiles" (tensors) wired together. The *wiring diagram* of tiles looks like a discrete chunk of curved space.

**Precise.** A **tensor network** represents a many-body wavefunction as contracted multi-index tensors. **MERA** (Multi-scale Entanglement Renormalization Ansatz) has a layered structure that adds an extra "renormalization" dimension; Swingle observed this emergent dimension behaves like the **radial direction of AdS**, with the network geometry reproducing RT-like entropy bounds. The key knob is the **bond dimension** $\chi$ — the size of the indices connecting tensors — which controls how much entanglement (≤ $\log\chi$ per bond) the network can carry.

**Analogy.** Building a curved Lego sculpture from identical bricks; the *shape* of the assembled bricks is the emergent geometry. *Breaks down because:* MERA's geometry is arguably more like a "kinematic" lightcone than true AdS, and finite $\chi$ caps the entanglement unrealistically.

### 4.6 Entanglement Wedge

**Simple.** Given a patch of boundary, the entanglement wedge is the *region of the bulk interior that patch is responsible for* — everything you can reconstruct from it.

**Precise.** For boundary region $A$ with RT surface $\gamma_A$, the **entanglement wedge** $\mathcal{W}(A)$ is the bulk domain of dependence of the region bounded by $A$ and $\gamma_A$. **Entanglement-wedge reconstruction (EWR)** [believed, strongly supported]: *every* bulk operator in $\mathcal{W}(A)$ can be represented on $A$ alone. This is strictly larger than the older "causal wedge," and was established via the **JLMS relation** (Jafferis–Lewkowycz–Maldacena–Suh: boundary relative entropy = bulk relative entropy) and **universal recovery channels** (Cotler et al.).

**Analogy.** Each security guard (boundary region) is assigned a *zone* (wedge) of the building they can fully monitor. *Breaks down because:* zones depend on the *state* (entanglement structure), and overlapping guards create the redundancy that makes it a code.

## 5. The Current State — What IS Understood

- **[settled]** *RT is derivable, not just conjectured.* Lewkowycz–Maldacena (2013) gave a gravitational *proof* (the "generalized gravitational entropy" replica-trick argument) of the RT formula from the bulk gravitational path integral. Faulkner–Lewkowycz–Maldacena added the first quantum correction.

- **[believed, very strong]** *Holography is a quantum error-correcting code.* ADH (2014) demonstrated that bulk locality and the redundancy of bulk reconstruction are precisely the hallmarks of operator-algebra QEC. This resolved the long-standing "**radial-locality paradox**" — how the same bulk operator could be built from different boundary regions without contradiction. (Answer: it's a code; they're equal *only within the code subspace*.)

- **[settled, as toy models]** *Explicit holographic codes exist.* The **HaPPY code** (Pastawski–Yoshida–Harlow–Preskill, 2015) tiles hyperbolic space with "perfect tensors," producing an exact QEC code that reproduces RT-like relations and entanglement-wedge reconstruction in a discrete toy model. Random tensor networks (Hayden et al.) generalize this and reproduce RT with corrections.

- **[believed]** *Entanglement wedge = the reconstructable region.* Dong–Harlow–Wall (2016) argued EWR follows from the quantum-corrected RT formula; JLMS and universal recovery channels (2015–2017) put it on firm information-theoretic footing.

- **[settled, conceptually]** *RT itself follows from QEC.* Harlow (2016) proved that *any* operator-algebra QEC code with a suitable structure automatically satisfies an RT-type formula — entropy = (a fixed "area" operator term) + (bulk entropy). This unified entanglement, geometry, and error correction into a single theorem.

- **[settled]** *Geometry responds to entanglement.* The "**entanglement = geometry**" link is confirmed at the linearized level: perturbing boundary entanglement makes the bulk geometry obey the *linearized Einstein equations* (Faulkner, Van Raamsdonk, and collaborators). Spacetime dynamics emerge from the first law of entanglement.

## 6. What Is Missing?

1. **The exact code is unknown [contested/open].** HaPPY and random tensor networks are *toy models*. We do **not** have the precise QEC code for an actual CFT like $\mathcal{N}=4$ SYM. The map is *approximate*, state-dependent, and its exact structure — especially the operator content of the "area operator" — is not derived from first principles.

2. **Non-perturbative errors [open, central].** The code is only *approximate*: reconstruction fails by amounts exponentially small in $1/G_N \sim N^2$, i.e., effects like $e^{-N^2}$. These tiny errors are exactly where the smooth-geometry picture should break — and they are tied to the **black-hole information paradox** and the **factorization puzzle**. We lack analytic control over them.

3. **The emergence mechanism [speculative].** *Why* does entanglement organize itself into *smooth, locally Einstein* geometry rather than some other structure? We have necessary conditions (RT, subadditivity constraints carving out which states are "geometric") but not a derivation of geometry from scratch.

4. **How geometry breaks down [open].** In time-dependent or high-energy settings, when does the bulk dual *cease to be geometric*? Quantum extremal surfaces, "islands," and replica wormholes hint at the answer, but a general criterion for the validity of the geometric description is missing.

5. **State dependence [contested].** Interior reconstruction (e.g., behind a black-hole horizon) appears to require *state-dependent* operators, which sit uneasily with standard quantum mechanics. Whether this is a feature or a bug is debated.

## 7. Open Questions & Possible Directions

- **What is the "area operator," exactly?** In Harlow's framework the area term is a center-of-the-algebra operator. Can we compute it microscopically for a real CFT?
- **How do approximate codes encode the bulk?** Develop the theory of *approximate* operator-algebra QEC with control over $e^{-1/G_N}$ errors (continuous symmetries forbid *exact* codes — the Eastin–Knill obstruction is relevant).
- **Does entanglement *alone* fix geometry?** Or are higher correlations (multipartite entanglement, "magic"/non-stabilizerness) needed? Bipartite entanglement is provably insufficient to capture the full bulk.
- **Reconstructing behind horizons.** Can entanglement-wedge methods, sharpened by the **island formula**, give a *non-state-dependent* construction of the black-hole interior?
- **Beyond AdS.** Does any of this survive in **de Sitter** space or flat space, where there is no nice boundary CFT?

## 8. Where Do We Go From Here? (Strategic Outlook)

The field's strategy has three prongs. **First**, *make the toy models more realistic* — push from perfect-tensor codes (HaPPY) toward codes that capture gravitational dynamics, gauge symmetry, and approximate (not exact) recovery. **Second**, *extract universal theorems* — like Harlow's RT-from-QEC result — that hold for *any* code with the right structure, so conclusions don't depend on toy-model details. **Third**, *connect to the information paradox* — the post-2019 "island" and "replica wormhole" breakthroughs showed that the *same* QEC/entanglement-wedge machinery reproduces the **Page curve** of an evaporating black hole, validating the framework on a problem with a known right answer. The strategic bet: the precise theory of *approximate holographic codes* is also the theory of *non-perturbative quantum gravity* in AdS.

## 9. How Do We Go From Here, Possibly? (Concrete Approaches)

- **Tensor-network simulation [tractable].** Build and numerically probe HaPPY-type and random-tensor codes; measure entanglement, test reconstruction, vary bond dimension $\chi$. Genuinely computable on classical hardware for modest sizes; bond dimension blow-up is the limiting cost.

- **Explicit approximate-code constructions [partly tractable].** Construct codes that *interpolate* between exact QEC and the continuum, with analytic handles on the error scaling. Pastawski–Preskill ("Code properties from holographic geometries") show code distance and recovery can be read off from bulk geometry — a two-way street.

- **Bit threads [tractable, illuminating].** Freedman–Headrick reformulate RT via **max-flow/min-cut**: instead of a minimal *surface*, picture a maximal *flow* of divergence-free "threads" from the boundary region into the bulk; the maximum number of threads = $S_A$. This recasts entanglement as *bandwidth/capacity*, meshing naturally with the QEC ("channel capacity") picture and making some proofs (e.g., strong subadditivity) more intuitive. Computationally it's a convex optimization — efficient.

- **ML / optimization of holographic codes [emerging, tractable].** Use variational optimization and machine learning to *search* for tensor networks or codes that best reproduce target bulk geometries / RT data. Promising but immature; risk of overfitting toy targets.

- **Replica & path-integral methods [analytically demanding].** Generalize Lewkowycz–Maldacena replica techniques to compute non-perturbative ($e^{-N^2}$, wormhole) contributions directly. This is where "islands" came from — high payoff, high difficulty.

## 10. Connections to the Other Open Problems

- **Factorization puzzle.** A boundary theory that is a *product* of two decoupled CFTs should have a factorized Hilbert space — yet the dual can contain a connecting wormhole (ER=EPR), which naively *doesn't* factorize. Resolving how the QEC structure reconciles "two boundaries, one connected bulk" is intimately tied to whether the code's "area operator" is a genuine boundary observable.

- **Black-hole interior / retrieval.** Reconstructing operators *behind the horizon* is the entanglement-wedge problem in its hardest form. Penington's "Entanglement Wedge Reconstruction and the Information Paradox" and the **island formula** (Almheiri et al.) show the interior is encoded in the early Hawking radiation — a dramatic QEC statement, and the most concrete recent success of the whole program.

- **de Sitter holography.** Our universe is closer to de Sitter (positive cosmological constant) than AdS, but de Sitter has no convenient spatial boundary CFT. Whether "spacetime from entanglement" and holographic QEC survive without an AdS boundary is a major open frontier [speculative].

## 11. Common Misconceptions

- **"A hologram is just a picture / projection."** No — the boundary theory is a *fully interacting quantum system*; the encoding is non-local and looks nothing like a literal image.
- **"RT means entanglement is *correlated with* area."** Stronger: under suitable conditions RT is *proven* (Lewkowycz–Maldacena) and entropy *equals* area/4G, not merely tracks it.
- **"The bulk operator equals a specific boundary operator."** Only *within the code subspace*. The equality is an operator-algebra statement that fails on states outside the code — that's the whole point of error correction.
- **"Bipartite entanglement is enough to build spacetime."** It isn't; multipartite entanglement (and possibly non-stabilizer "magic") is essential. Disentangling pairwise is necessary but not sufficient to describe the geometry.
- **"ER=EPR means you can send signals through the wormhole."** No — the wormhole is non-traversable without additional negative-energy ingredients; entanglement alone cannot transmit information (no-signaling).
- **"We have *the* holographic code."** We have toy models and theorems, not the exact code for any real CFT.

## 12. Key References (all arXiv IDs verified against live arXiv pages)

- **Maldacena 1997**, `hep-th/9711200` — "The Large N Limit of Superconformal Field Theories and Supergravity": original AdS/CFT correspondence. [verified]
- **Ryu–Takayanagi 2006**, `hep-th/0603001` — "Holographic Derivation of Entanglement Entropy from AdS/CFT": the S = Area/4G formula. [verified]
- **Hubeny–Rangamani–Takayanagi 2007**, `0705.0016` — "A Covariant Holographic Entanglement Entropy Proposal": the time-dependent (HRT) generalization. [verified]
- **Nishioka–Ryu–Takayanagi 2009**, `0905.0932` — "Holographic Entanglement Entropy: An Overview": pedagogical review. [verified]
- **Van Raamsdonk 2009**, `0907.2939` — "Comments on Quantum Gravity and Entanglement": early "entanglement builds geometry." [verified]
- **Swingle 2009**, `0905.1317` — "Entanglement Renormalization and Holography": MERA as emergent AdS. [verified]
- **Van Raamsdonk 2010**, `1005.3035` — "Building up Spacetime with Quantum Entanglement": the disentangling thought experiment. [verified]
- **Maldacena 2001**, `hep-th/0106112` — "Eternal Black Holes in AdS": thermofield-double / two-sided wormhole, basis for ER=EPR. [verified]
- **Lewkowycz–Maldacena 2013**, `1304.4926` — "Generalized Gravitational Entropy": *proof* of RT via replica trick. [verified]
- **Faulkner–Lewkowycz–Maldacena 2013**, `1307.2892` — "Quantum Corrections to Holographic Entanglement Entropy": the bulk-entropy correction. [verified]
- **Maldacena–Susskind 2013**, `1306.0533` — "Cool Horizons for Entangled Black Holes": the ER=EPR proposal. [verified]
- **Engelhardt–Wall 2014**, `1408.3203` — "Quantum Extremal Surfaces": entropy beyond the classical regime. [verified]
- **Almheiri–Dong–Harlow 2014**, `1411.7041` — "Bulk Locality and Quantum Error Correction in AdS/CFT": the foundational QEC paper. [verified]
- **Pastawski–Yoshida–Harlow–Preskill 2015**, `1503.06237` — "Holographic Quantum Error-Correcting Codes" (the **HaPPY code**). [verified]
- **Jafferis–Lewkowycz–Maldacena–Suh 2015**, `1512.06431` — "Relative Entropy Equals Bulk Relative Entropy" (JLMS): basis of entanglement-wedge reconstruction. [verified]
- **Dong–Harlow–Wall 2016**, `1601.05416` — "Reconstruction of Bulk Operators within the Entanglement Wedge": EWR from quantum RT. [verified]
- **Freedman–Headrick 2016**, `1604.00354` — "Bit Threads and Holographic Entanglement": max-flow reformulation of RT. [verified]
- **Harlow 2016**, `1607.03901` — "The Ryu–Takayanagi Formula from Quantum Error Correction": RT as a theorem about codes. [verified]
- **Pastawski–Preskill 2016**, `1612.00017` — "Code Properties from Holographic Geometries": code distance ↔ bulk geometry. [verified]
- **Cotler et al. 2017**, `1704.05839` — "Entanglement Wedge Reconstruction via Universal Recovery Channels." [verified]
- **Penington 2019**, `1905.08255` — "Entanglement Wedge Reconstruction and the Information Paradox": islands from EWR. [verified]
- **Almheiri–Mahajan–Maldacena–Zhao 2019**, `1905.08762` — "The Entropy of Bulk Quantum Fields and the Entanglement Wedge of an Evaporating Black Hole": the island formula. [verified]

*(Every arXiv ID above was confirmed by fetching its arXiv abstract page; titles match as listed. No reference here is unverified.)*

## 13. Glossary

- **AdS/CFT** — Duality between gravity in (d+1)-dim Anti-de Sitter bulk and a d-dim conformal field theory on its boundary.
- **Bulk / Boundary** — The interior gravitational spacetime / its lower-dimensional edge where the dual CFT lives.
- **Bulk reconstruction** — Expressing an interior bulk operator in terms of boundary operators.
- **Bond dimension ($\chi$)** — Size of the connecting indices in a tensor network; caps entanglement per bond at $\log\chi$.
- **Code subspace ($\mathcal{H}_{\text{code}}$)** — The small protected Hilbert space of low-energy bulk states embedded in the huge boundary Hilbert space.
- **Entanglement entropy ($S_A$)** — $-\mathrm{Tr}(\rho_A\ln\rho_A)$; quantum correlation between a region and its complement.
- **Entanglement wedge** — The bulk region reconstructable from a given boundary subregion; bounded by the region and its RT surface.
- **ER=EPR** — Conjecture that wormholes (Einstein–Rosen bridges) are equivalent to entanglement (EPR pairs).
- **HaPPY code** — Explicit holographic QEC toy model built from perfect tensors tiling hyperbolic space.
- **HRT surface** — Covariant (time-dependent) extremal surface generalizing RT.
- **Logical vs. physical operators** — Operators acting on the encoded (bulk) information vs. on the raw (boundary) degrees of freedom.
- **MERA** — Multi-scale Entanglement Renormalization Ansatz; layered tensor network with an emergent radial dimension.
- **Mutual information** — $I(A{:}B)=S_A+S_B-S_{AB}$; bounds total correlation between regions.
- **Operator-algebra QEC** — Error correction framed at the level of operator algebras, the natural language for bulk reconstruction.
- **Quantum extremal surface (QES)** — Surface extremizing area + bulk entropy; basis of the island formula.
- **RT formula** — $S_A=\text{Area}(\gamma_A)/4G_N$; entanglement entropy = minimal bulk surface area.
- **Tensor network** — A wavefunction built by contracting many small tensors; its wiring approximates emergent geometry.

---

