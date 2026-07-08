# OP2 — The Retrieval Mechanism and the Black-Hole Interior

## 1. One-paragraph summary

We now have strong evidence that black holes do **not** destroy information: when you carefully track the entanglement entropy of Hawking radiation, it follows the "Page curve" — rising and then falling back to zero — exactly as unitary (information-preserving) quantum mechanics demands. The breakthrough tool is the **island formula**, which tells you *how much* information is in the radiation at any time. But knowing *how much* is not the same as knowing *what* or *how to get it out*. The island/quantum-extremal-surface program computes the **fine-grained entropy** but does **not** hand you the explicit unitary operation that decodes an infallen message out of the scrambled radiation, nor a clean, manifestly-smooth description of the interior state. This is OP2: **the retrieval mechanism is missing.** A leading idea — "Python's Lunch" — suggests the information is genuinely recoverable in principle but locked behind a decoding operation of *exponential computational complexity*, so the interior is "reconstructable but practically uncrackable." This document explains the problem, the physics you need to follow it, what is settled versus conjectured, and how people are trying to close the gap.

---

## 2. The Problem (plain, then precise)

**Plain version.** Burn a book. Naively the information looks gone, but physics says it is really just scrambled into the smoke, ash, and light — in principle you could reverse-engineer the original pages from a perfect record of every photon and molecule. A black hole is supposed to be the same: throw a message in, wait, and the message comes back out encoded in the Hawking radiation. Recent work proved that the *amount* of recoverable information behaves exactly as it should for a reversible process. But nobody can write down the actual "un-scrambling machine" — the explicit recipe that takes the radiation and outputs your message. And nobody can point to the inside of the black hole and say, in plain quantum-mechanical terms, "here is the smooth interior an astronaut would fall through." Those two missing pieces — **the decoder and the interior state** — are the open problem.

**Precise version.** Let a black hole form from a pure state and evaporate. Unitarity requires that the radiation's **fine-grained (von Neumann) entropy** $S(\rho_R)$ follow the Page curve and return to zero. The **quantum extremal surface (QES) / island formula** reproduces this curve:

$$
S(\rho_R) \;=\; \min_{\mathcal I}\; \mathrm{ext}_{\mathcal I}\left[\frac{\text{Area}(\partial \mathcal I)}{4G_N} + S_{\text{bulk}}\big(R \cup \mathcal I\big)\right].
$$

After the **Page time**, the entropy is dominated by a configuration in which an **island** $\mathcal I$ — a region *inside* the horizon — is counted as belonging to the radiation. This correctly gives the entropy. **But the formula is a min-extremization over geometry; it is not an operator equation that produces the decoding map** $U_{\text{decode}}: \mathcal H_R \to \mathcal H_{\text{message}}$. Entanglement-wedge reconstruction guarantees such a map *exists* (e.g. via the **Petz recovery channel**), yet it does not give it explicitly, and "Python's Lunch" arguments indicate that when the reconstruction wedge has a non-minimal QES, the decoding map has **complexity exponential in the black hole entropy** $S$. So: *entropy known; decoder and interior description unknown.*

---

### Visual — the Page curve (the shape information recovery must follow)

```mermaid
xychart-beta
    title "Entropy of Hawking radiation vs time"
    x-axis "time -->" [0, "t_Page", "t_evap"]
    y-axis "S_rad" 0 --> 10
    line "Hawking (info lost)" [0, 6, 10]
    line "Page curve (unitary)" [0, 9, 0]
```

*Hawking's 1976 calculation says the radiation's entropy climbs forever ("Hawking" line) — information destroyed. Unitarity demands the **Page curve**: entropy rises, turns over at the **Page time** $t_{\text{Page}}$ (when the black hole has emitted about half its entropy), and falls back to zero when evaporation completes. The island rule reproduces this **curve**. OP2 asks what it does **not** give: the explicit map that reads the infallen bits back out, and the state of the interior.*

## 3. Premise & why it matters

The black-hole information paradox is the sharpest known collision between our two best theories. **General relativity** says a black hole is characterized by almost nothing (mass, charge, spin) and has a smooth, featureless horizon you can cross without noticing. **Quantum mechanics** says evolution is unitary — pure states stay pure, information is never destroyed. Hawking's 1975 calculation [Hawking 1975] seemed to show black holes radiate *thermally* and evaporate completely, turning a pure state into a mixed one — destroying information and breaking quantum mechanics.

Resolving this is not academic bookkeeping. The horizon is a place where we can pit GR and QM against each other with no laboratory needed, only thought experiments that must be internally consistent. The lessons already extracted — holography, entanglement as the "glue" of spacetime, error-correcting structure in gravity — are reshaping how we think quantum gravity works. OP2 is the part of the paradox that survives even after the Page-curve victory: *we proved information survives, but we cannot yet say by what mechanism it is extracted, nor describe the interior it apparently passed through.* Until we can, our claim of unitarity is an accountant's statement, not a physicist's mechanism.

---

## 4. Background knowledge required

### 4.1 Hawking radiation & entanglement
**Simple.** Empty space near a horizon is full of quantum "virtual" particle pairs. The horizon splits a pair: one falls in, one escapes as Hawking radiation. The escaping particle is **entangled** with its infallen partner — their fates are quantum-correlated even though separated.

**Technical.** Each emitted mode is in a two-mode squeezed (thermal) state with its interior partner at the Hawking temperature $T_H = \frac{\hbar c^3}{8\pi G M k_B}$. Tracing out the interior leaves the exterior radiation in a **mixed** thermal state, which is the origin of the apparent entropy growth.

**Analogy.** Two coins minted as a quantum pair: each looks random alone, but they're perfectly correlated. *Breaks down because* real Hawking partners are continuous field modes, not single bits, and the "randomness" is thermal, not a simple anticorrelation.

### 4.2 Entanglement entropy & monogamy
**Simple.** Entanglement entropy measures *how much* a subsystem is entangled with the rest — zero if it's on its own, large if deeply correlated. A crucial rule: entanglement is **monogamous** — if A is maximally entangled with B, it has *none left over* to share with C.

**Technical.** For subsystem $A$ with reduced density matrix $\rho_A = \mathrm{Tr}_{\bar A}\,|\psi\rangle\langle\psi|$, the **von Neumann entropy** is
$$
S(\rho_A) = -\,\mathrm{Tr}\,\rho_A \ln \rho_A .
$$
**Monogamy** is captured by strong subadditivity and, for maximal entanglement, the simple statement that a maximally entangled pair is in a pure joint state with zero residual correlation to anything else. This single inequality is the crux of the firewall argument (§5).

**Analogy.** A person can have exactly one "soulmate" bond; they can't simultaneously share that *same* maximal bond with a second partner. *Breaks down* because partial entanglement *can* be shared — monogamy is strict only for *maximal* entanglement.

### 4.3 Page time and the Page curve
**Simple.** Early on, radiation looks thermal and its entropy rises. But for the *total* system to stay pure, the entropy must eventually fall back to zero. The turning point — when the radiation carries more than half the entropy — is the **Page time**.

**Technical.** For a random pure state on $A\cup B$ with $\dim$'s $d_A \le d_B$, the average entropy is $\approx \ln d_A - \frac{d_A}{2 d_B}$ [Page 1993]. Applied to (radiation $R$) vs (remaining black hole), $S(\rho_R)$ tracks the **smaller** of the two — rising while the hole is large, then falling once $S_{\text{rad}}$ would exceed the shrinking $S_{\text{BH}} = A/4G_N$. The peak is the Page time; the resulting tent-shaped graph is the **Page curve** [settled as the *required* behavior].

**Analogy.** Filling a bath while the drain is open: the level rises, peaks, then falls. *Breaks down* because entropy "falling" is a purely quantum, information-theoretic effect with no classical fluid analog.

### 4.4 Scrambling
**Simple.** A black hole is the fastest known "shredder": drop in information and it spreads across all the degrees of freedom incredibly quickly, so no local measurement can find it.

**Technical.** The **scrambling time** is
$$
t_{\text{scr}} \sim \frac{\beta}{2\pi}\,\ln S \;=\; \frac{1}{2\pi T_H}\ln S,
$$
logarithmic in the entropy $S$ — black holes are conjectured "fast scramblers" and saturate the **chaos bound** $\lambda_L \le 2\pi T/\hbar$. After $t_{\text{scr}}$, infallen information is encoded non-locally across the Hawking cloud.

**Analogy.** A drop of ink in stirred water — quickly uniform-looking, though information is technically still there. *Breaks down* because quantum scrambling is reversible in principle; classical mixing isn't (cleanly).

### 4.5 Unitarity
**Simple.** Quantum evolution is a perfectly reversible reshuffle: in principle you can always run the movie backward. Information can be hidden but never erased.

**Technical.** Time evolution is $|\psi(t)\rangle = U|\psi(0)\rangle$ with $U^\dagger U = \mathbb 1$; a pure state stays pure and total von Neumann entropy is conserved. Hawking's paradox is precisely the apparent failure of this for black holes.

### 4.6 Entanglement wedge / subregion duality
**Simple.** In holography, a boundary region doesn't just describe the stuff right at the edge — it secretly contains a whole *wedge* of the interior bulk. Knowing the boundary region lets you reconstruct everything in its wedge.

**Technical.** In AdS/CFT, a boundary region $A$ encodes the bulk **entanglement wedge** bounded by $A$ and the **RT/HRT/QES surface** [Ryu–Takayanagi 2006; Hubeny–Rangamani–Takayanagi 2007; Faulkner–Lewkowycz–Maldacena 2013; Engelhardt–Wall 2014]. Bulk operators in the wedge are reconstructable from boundary operators on $A$ — this is **entanglement-wedge reconstruction**, a form of quantum error correction. The Page-curve story is this idea applied to an *evaporating* hole: after the Page time, the interior **island** lies in the *radiation's* entanglement wedge.

**Analogy.** A hologram: a patch of the film encodes a 3-D region, not just its surface. *Breaks down* because the bulk-to-boundary map is a subtle error-correcting code, not a simple optical transform.

### 4.7 Quantum circuit complexity
**Simple.** "Complexity" measures how *hard* a quantum task is — how many elementary gate operations you'd need. A state can be perfectly well-defined yet require astronomically many steps to prepare or decode.

**Technical.** The **circuit complexity** of a unitary $U$ is the minimal number of two-qubit gates needed to approximate it. Decoding scrambled black-hole information can require complexity **exponential** in $S$, i.e. $\sim e^{S}$ gates — well-defined but physically unfeasible. This is the lever OP2 leans on.

**Analogy.** A combination lock with $10^{100}$ settings: the answer exists and the lock works, but brute force is hopeless. *Breaks down* because quantum complexity has subtle geometry (it can keep growing long after the state "looks" thermal).

---

## 5. The current state — what IS understood / settled

**The Page curve is reproduced from gravity. [settled, within the semiclassical/replica framework]** Using **quantum extremal surfaces** and **islands**, several groups in 2019–2020 showed that gravity *itself* yields the falling Page curve, via a new saddle ("**replica wormhole**") in the gravitational path integral [Penington 2019; Almheiri–Engelhardt–Marolf–Maxfield 2019; Penington–Shenker–Stanford–Yang 2019]. The island formula (§2) is the workhorse. Reviewed comprehensively in [Almheiri et al. 2020, "The entropy of Hawking radiation"].

**The firewall paradox sharpened the stakes. [contested resolution, settled as a real tension]** Almheiri–Marolf–Polchinski–Sully (**AMPS**, 2012) argued that three cherished assumptions cannot all hold: (i) unitarity, (ii) effective field theory outside the horizon, and (iii) a **smooth horizon** ("no drama" for an infalling observer). The argument is pure **monogamy of entanglement**: after the Page time, a late Hawking quantum $b$ must be (nearly maximally) entangled with the *early* radiation $R_{\text{early}}$ to keep the Page curve on track. But a *smooth* horizon requires that same quantum $b$ to be maximally entangled with its *interior partner* $\tilde b$. A single system $b$ cannot be maximally entangled with two partners — that's forbidden by monogamy. Something must give. AMPS proposed the horizon is *not* smooth: a high-energy **"firewall"** sits there, breaking assumption (iii). This directly poses OP2: *what is the actual state at the horizon, and is it smooth?*

**Black holes are "mirrors." [settled, in the idealized model]** Hayden–Preskill (2007) analyzed dropping a message into an *already old* (past-Page-time) black hole modeled as a random unitary. Their result: once the black hole has scrambled the message (after $t_{\text{scr}}\sim \frac{\beta}{2\pi}\ln S$), it reappears in the *new* Hawking radiation almost immediately — you need only a few more qubits of radiation than the message length, *provided you already hold the earlier radiation* as a reference. The black hole acts as an **information mirror**. Caveat: this assumes you possess the early radiation and can apply an *arbitrary* decoding unitary.

**Reconstruction in principle exists. [settled (existence), open (explicitness)]** Entanglement-wedge reconstruction plus the **Petz recovery map** prove that an operator decoding the interior/message from the radiation *exists* once the island is in the radiation's wedge [Cotler–Hayden–Penington–Salton–Swingle–Walter 2017]. The Petz map is an explicit *formula*:
$$
\mathcal P(\cdot) = \sigma^{1/2}\, \mathcal N^\dagger\!\big(\mathcal N(\sigma)^{-1/2}(\cdot)\,\mathcal N(\sigma)^{-1/2}\big)\,\sigma^{1/2},
$$
recovering a state sent through channel $\mathcal N$. It guarantees recoverability but is not a *practical* circuit.

**Complexity is the catch. [believed]** Harlow–Hayden (2013) argued that the AMPS decoding task — distilling the entangled partner from the early radiation — is computationally as hard as inverting a scrambling unitary, plausibly **exponential** in $S$. So even if information is "out," extracting it may take longer than the black hole's lifetime. This reframes the firewall: maybe the horizon is smooth *and* information escapes, but the operation revealing the contradiction is too complex to ever perform.

---

## 6. What is missing? (the precise gap)

The victory of §5 is an **entropy** statement. OP2 is everything the entropy statement does *not* give you:

1. **No explicit decoding unitary.** The island formula computes $S(\rho_R)$ by extremizing geometry. It does **not** output the map $U_{\text{decode}}$ that takes the radiation Hilbert space and returns the thrown-in message qubits. The Petz map proves *existence*; we lack a constructive, physically-implementable decoder and a real understanding of its structure.

2. **No clean interior state.** We can say *that* the interior partner modes live in the radiation's entanglement wedge (the island), but we cannot write the global state in a form that *manifestly* shows a smooth horizon to an infalling observer **and** is consistent with the radiation encoding. The firewall-vs-smoothness question is reframed, not closed. [contested]

3. **The role of complexity is conjectural.** The claim "recoverable in principle, exponential to decode" — the heart of **Python's Lunch** — rests on plausibility arguments and toy models, not a theorem about real black holes. [believed/speculative]

**Python's Lunch, precisely. [believed]** Brown–Gharibyan–Penington–Susskind (2019) identified a *geometric* signature of decoding hardness. When the entanglement wedge has **two** extremal surfaces — a minimal one (which sets the entropy) and a non-minimal "**bulge**" between them — the region behind the bulge (the "lunch") is reconstructable but only via an operation whose complexity is **exponential** in the area difference:
$$
\mathcal C \;\sim\; \exp\!\Big[\tfrac{1}{2}\big(A_{\text{bulge}} - A_{\min}\big)/4G_N\Big].
$$
(The name: a python that has swallowed prey shows a bulge — easy to see it's there, hard to "undo.") The infalling-observer's interior generically sits in such a "lunch," so the interior is **encoded but exponentially hard to decode**. This is the current best guess for OP2's resolution: *the missing decoder is missing because it is exponentially complex.* Whether that fully dissolves the firewall paradox, and whether it survives a fully non-perturbative treatment, is open.

---

## 7. Open questions & possible directions

- **What is the explicit decoder?** Can we write $U_{\text{decode}}$ for a controlled model and read off its structure and complexity, rather than invoking an existence theorem?
- **Is the horizon smooth or not?** Does the island/complexity picture *guarantee* a smooth interior for a typical infalling observer, or only for observers who don't perform exponentially-complex measurements? [contested]
- **Is "exponential complexity" the true resolution?** Does Harlow–Hayden/Python's-Lunch hardness hold non-perturbatively, or could a clever decoder be efficient? A rigorous complexity *lower bound* for realistic black holes is missing.
- **What does the interior observer's algebra look like?** Recent **von Neumann algebra** approaches (Type III → Type II crossover) reorganize the entropy story; can they pin down the interior operationally? [active, promising]
- **Does ER=EPR give the mechanism?** Maldacena–Susskind (2013) proposed entanglement = geometric wormhole (**ER=EPR**). If the early radiation is connected to the interior by an Einstein–Rosen bridge, is "decoding" literally "sending a signal through the wormhole"? Can that be made quantitative? [speculative]
- **What happens at and after the Page time microscopically?** Replica wormholes are saddles of an *ensemble-averaged* path integral; for a single black hole, what computes the decoder?

---

## 8. Where do we go from here? (strategic outlook)

The field's center of gravity has shifted from "*does* information escape" (largely answered: yes) to "*by what computational mechanism*, and *what is the interior*." Three strategic bets are visible:

1. **Complexity is fundamental.** Take seriously that *computational complexity* is a physical quantity sourcing geometry (the interior's growth, the difficulty of decoding). If true, OP2's resolution is a *complexity-theoretic* statement: the interior is real and smooth precisely because decoding it is exponentially hard, so no low-complexity observer ever sees a contradiction. [believed by a major camp]

2. **Algebras over states.** Reformulate the interior using operator algebras and generalized entropy, sidestepping the need for an explicit microscopic decoder by characterizing what *can* be measured. [rising]

3. **Build toy universes you can actually solve.** Use the **SYK model** and **JT gravity** — low-dimensional systems that are both holographic and numerically/analytically tractable — plus small quantum-computer experiments, to *construct* decoders and *measure* complexity directly.

The honest summary: there is broad confidence in unitarity and the Page curve, genuine excitement about the complexity angle, and **no consensus** on the explicit retrieval mechanism or a fully satisfactory smooth-interior description.

---

## 9. How do we go from here, possibly? (concrete approaches)

**(a) Hayden–Preskill decoding in qubit toy models. [computationally tractable on small systems]** Yoshida–Kitaev (2017) gave an *explicit* decoding protocol for the Hayden–Preskill setup, including a probabilistic "Grover-like" decoder and a deterministic variant, that you can simulate on a handful of qubits. These let you *watch* information re-emerge and *measure* the gate cost — making "recoverable but complex" concrete in a system you can hold in a simulator. **This is the most directly checkable handle on OP2 today.**

**(b) SYK / traversable-wormhole experiments. [partly tractable; experiments are proof-of-principle]** Coupling two SYK systems can create an *eternal traversable wormhole* [Maldacena–Qi 2018], and a double-trace deformation can briefly open a wormhole to let a signal through [Gao–Jafferis–Wall 2016]. Small-scale quantum-processor demonstrations of wormhole-like teleportation dynamics have been attempted [Jafferis et al., *Nature* 2022 (no confirmed arXiv ID — flagged) [unverified]; see companion "Towards Quantum Gravity in the Lab on Quantum Processors," 2022]. These probe whether "decoding ≈ sending a signal through ER=EPR geometry." Caveat: current experiments are tiny and their interpretation as *gravity* is debated. [contested]

**(c) Complexity bounds. [theory-tractable, hard]** Sharpen Harlow–Hayden and Python's Lunch into genuine complexity statements: prove (or refute) that interior decoding is exponential. Susskind's "**Computational Complexity and Black Hole Horizons**" (2014) and the "switchbacks"/complexity-growth program [Stanford–Susskind 2014] connect interior volume growth to circuit complexity, giving concrete quantities to bound. [active]

**(d) Replica wormholes in solvable gravity. [tractable in JT]** Push the JT-gravity replica-wormhole computations to extract not just the entropy but the *structure* of the encoding map — the cleanest arena to attempt an explicit decoder.

---

## 10. Connections to the other open problems

- **Factorization puzzle.** Replica wormholes make gravity look like an *ensemble average* over theories — the bulk path integral doesn't cleanly "factorize" into a single boundary theory. If the radiation's decoder is only defined after ensemble-averaging, then OP2's "missing mechanism" and the factorization puzzle are two views of the same gap. [believed]
- **Holographic quantum error correction.** Entanglement-wedge reconstruction *is* error correction; OP2 is essentially "give me the explicit decoder of the holographic code, and bound its complexity." Progress on QEC codes for gravity feeds directly into the retrieval mechanism.
- **de Sitter space.** Our universe accelerates (positive cosmological constant), but the entire islands/QES toolkit is built for AdS. Whether a Page-curve-and-decoder story even *exists* for cosmological (de Sitter) horizons is wide open, and arguably harder than OP2 itself. [speculative]

---

## 11. Common misconceptions

- **"Information leaks out continuously, a bit at a time, from the start."** *No.* Before the Page time the radiation is essentially thermal and carries almost no recoverable message; net information only becomes accessible *after* the Page time. [settled]
- **"The firewall is now proven to exist."** *No.* AMPS posed a paradox, not a proof of firewalls. The complexity resolution suggests horizons can stay smooth for any feasible observer. The question is **contested**, not closed.
- **"The island formula tells you what the infallen astronaut sees."** *No.* It computes an **entropy**, not the explicit interior state or the decoding map. Conflating "we know the entropy" with "we know the mechanism" is exactly the error OP2 warns against.
- **"Hayden–Preskill means you can easily get your message back."** *No.* It assumes you already hold all the early radiation *and* can apply an arbitrary (possibly exponentially complex) unitary. Practically, decoding is believed to be infeasible. [believed]
- **"ER=EPR is established physics."** *No.* It is a deep, influential **conjecture**, not a theorem. [speculative/believed]
- **"Replica wormholes are literal physical wormholes you could travel through."** *No.* They are saddle points of the gravitational path integral that contribute to entropy computations, not traversable tunnels.

---

## 12. Key references (verified on arXiv)

- **Hawking, "Particle Creation by Black Holes" (1975)** — original thermal-radiation result; *Commun. Math. Phys.* 43, 199. (Pre-arXiv; no arXiv ID.)
- **Page, hep-th/9306083**, "Information in Black Hole Radiation" — the Page-curve argument for unitary evaporation. [verified]
- **Susskind–Thorlacius–Uglum, hep-th/9306069**, "The Stretched Horizon and Black Hole Complementarity" — complementarity proposal. [verified]
- **Hayden–Preskill, 0708.4025**, "Black holes as mirrors: quantum information in random subsystems" — info returns after scrambling. [verified]
- **Ryu–Takayanagi, hep-th/0603001**, "Holographic Derivation of Entanglement Entropy from AdS/CFT" — geometric entropy formula. [verified]
- **Faulkner–Lewkowycz–Maldacena, 1307.2892**, "Quantum corrections to holographic entanglement entropy" — adds bulk entropy term. [verified]
- **Engelhardt–Wall, 1408.3203**, "Quantum Extremal Surfaces…" — the QES prescription. [verified]
- **Almheiri–Marolf–Polchinski–Sully (AMPS), 1207.3123**, "Black Holes: Complementarity or Firewalls?" — the firewall paradox. [verified]
- **Harlow–Hayden, 1301.4504**, "Quantum Computation vs. Firewalls" — decoding is exponentially complex. [verified]
- **Maldacena–Susskind, 1306.0533**, "Cool horizons for entangled black holes" — ER=EPR. [verified]
- **Susskind, 1402.5674**, "Computational Complexity and Black Hole Horizons." [verified]
- **Stanford–Susskind, 1408.2823**, "Switchbacks and the Bridge to Nowhere" — complexity growth / interior volume. [verified]
- **Gao–Jafferis–Wall, 1608.05687**, "Traversable Wormholes via a Double Trace Deformation." [verified]
- **Cotler–Hayden–Penington–Salton–Swingle–Walter, 1704.05839**, "Entanglement Wedge Reconstruction via Universal Recovery Channels" — Petz map reconstruction. [verified]
- **Yoshida–Kitaev, 1710.03363**, "Efficient decoding for the Hayden–Preskill protocol" — explicit decoders. [verified]
- **Maldacena–Qi, 1804.00491**, "Eternal traversable wormhole." [verified]
- **Penington, 1905.08255**, "Entanglement Wedge Reconstruction and the Information Paradox" — islands. [verified]
- **Almheiri–Engelhardt–Marolf–Maxfield, 1905.08762**, "The entropy of bulk quantum fields and the entanglement wedge of an evaporating black hole." [verified]
- **Penington–Shenker–Stanford–Yang, 1911.11977**, "Replica wormholes and the black hole interior." [verified]
- **Brown–Gharibyan–Penington–Susskind, 1912.00228**, "The Python's Lunch: geometric obstructions to decoding Hawking radiation." [verified]
- **Almheiri–Hartman–Maldacena–Shaghoulian–Tajdini, 2006.06872**, "The entropy of Hawking radiation" — review. [verified]
- **"Towards Quantum Gravity in the Lab on Quantum Processors," 2205.14081** — quantum-processor companion to wormhole-teleportation experiments. [verified] *(The* Nature *2022 "Traversable wormhole dynamics on a quantum processor" article itself: no confirmed arXiv ID — [unverified].)*

---

## 13. Glossary

- **Fine-grained (von Neumann) entropy** — $S=-\mathrm{Tr}\,\rho\ln\rho$; the true information-theoretic entropy, distinct from coarse-grained thermodynamic entropy.
- **Page curve / Page time** — the rise-then-fall entropy graph required by unitarity; Page time is its peak.
- **Monogamy of entanglement** — a system maximally entangled with one partner has none left for a third; the engine of the firewall argument.
- **Scrambling time** — $t_{\text{scr}}\sim\frac{\beta}{2\pi}\ln S$; how fast a black hole hides infallen information.
- **Firewall** — a hypothesized high-energy surface at the horizon (broken smoothness), one possible AMPS resolution.
- **Entanglement wedge** — the bulk region encoded by a given boundary/radiation system; bounded by the QES.
- **Quantum extremal surface (QES)** — the surface extremizing area + bulk entropy; generalizes Ryu–Takayanagi.
- **Island** — a region inside the horizon that, after the Page time, belongs to the *radiation's* entanglement wedge.
- **Replica wormhole** — a saddle of the gravitational path integral connecting replicas; source of the falling Page curve.
- **Petz (recovery) map** — an explicit channel that recovers a state sent through a noisy channel; proves reconstruction exists.
- **Entanglement-wedge reconstruction** — recovering bulk operators from boundary data; a quantum error-correcting code.
- **Circuit complexity** — minimal number of elementary gates to implement a unitary/prepare a state.
- **Python's Lunch** — a non-minimal-QES configuration ("bulge") whose interior is reconstructable but with complexity $\sim e^{(A_{\text{bulge}}-A_{\min})/8G_N}$.
- **ER=EPR** — conjecture that entanglement (EPR) is geometrically an Einstein–Rosen (ER) bridge.
- **SYK / JT gravity** — solvable low-dimensional models (Sachdev–Ye–Kitaev; Jackiw–Teitelboim) used as holographic laboratories.
- **Unitarity** — reversible, information-preserving quantum evolution ($U^\dagger U=\mathbb 1$).

---

### A note on rigor and uncertainty
Every arXiv ID above was checked against its live arXiv abstract page during preparation. The **Page curve from islands** is settled *within* the semiclassical replica framework; the **explicit decoder**, the **smooth-interior description**, and the **exponential-complexity resolution** are, respectively, *missing*, *contested*, and *believed-but-unproven*. The single 2022 *Nature* wormhole-experiment article could not be matched to a confirmed arXiv preprint and is flagged **[unverified]**; the cited companion (2205.14081) is verified.

*(Word count ≈ 3,300.)*

