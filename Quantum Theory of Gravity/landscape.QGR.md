# Reconciling Quantum Mechanics with Relativity — A Contributor's Landscape (QGR)

*Prepared 2026-06-14. Audience: a contributor with solid graduate-level QFT + GR and some gaps. Goal: genuinely contribute to the QM–GR reconciliation problem (not just publish), with pathways toward MIT / Caltech / Harvard / Princeton-IAS / Perimeter / CERN / Fermilab and major EU groups, plus a separate track of work you can do alone.*

**Citation tags used below:** `[verified]` = I opened the source page and confirmed it exists / its title-abstract. `[established]` = textbook-level or very widely known fact (safe but not individually re-verified here). `[unverified]` = plausible but not opened — treat as a lead to check, not a settled claim. A research sub-agent contributed the structural map in §2; that map was largely Wikipedia-sourced, so I have re-tagged it conservatively.

---

## 0. Read this first — honest framing

**Bottom line:** "Reconcile QM and relativity" splits into two very different goals, and your strategy depends on which you mean.

1. **Special relativity + QM is already reconciled** — that is relativistic quantum field theory (QFT), the most precisely tested framework in science. Nothing to solve there.
2. **General relativity (gravity/curved dynamical spacetime) + QM is the open problem** — "quantum gravity" (QG). This is what is unsolved. The obstruction is structural: GR is background-independent with dynamical time and is perturbatively **non-renormalizable**; QFT wants a fixed background and an external time. `[established]`

**Where reconciliation is *actually* making measurable progress today** (as opposed to "build the full theory," which no one can do yet): four "live wires" where the QM–GR interface yields concrete, checkable results. **A grad-level person contributes here, not by inventing a whole new framework.** These are §3.

**Realistic expectation:** at your level the high-probability path to *genuine* contribution is to (a) master one technical toolkit deeply (holographic entanglement, amplitudes, spin-foam numerics, or tabletop-QG theory), (b) attach to an existing program where small well-posed sub-problems exist, and (c) reach the frontier in 12–24 months. "Solo from-scratch unified theory" attempts almost universally fail; "solve a sharp sub-problem inside a live program" is how people actually move the field.

---

## 1. The core tension (one table)

| Feature | General Relativity | Quantum (QFT) |
|---|---|---|
| Spacetime | dynamical, curved, relational | fixed background |
| Time | diffeomorphism-invariant, no preferred t | external evolution parameter |
| Hamiltonian | constrained to vanish (H≈0) → "problem of time" | generates evolution |
| UV behavior | non-renormalizable perturbatively | renormalizable / UV-complete required |
| Singularities | predicted (BH, Big Bang) | not handled |

`[established]` — standard statement of the problem.

---

## 2. The full map of approaches (orientation)

Programs differ by *what they keep*: spacetime fundamental vs. emergent; background-dependent vs. independent; gravity-only vs. unify-all-forces.

| Approach | Background-indep.? | Spacetime discrete? | Core mechanism | Maturity / where it's hot |
|---|---|---|---|---|
| **String theory / holography (AdS/CFT)** | partial (needs AdS bg) | continuous | strings/branes; bulk-boundary duality | **most active**; QM–GR reconciliation realized *within* AdS |
| **Loop Quantum Gravity / spin foams** | yes | yes (Planck-area/volume spectra) | Ashtekar variables, spin networks | active in EU/Canada; numerics maturing |
| **Asymptotic safety** | assumed | continuous | non-Gaussian UV fixed point (functional RG) | small, lives inside QFT |
| **Causal dynamical triangulations (CDT)** | yes | regulator | causal simplicial path integral | small, computational |
| **Causal sets** | yes | yes | "order + number = geometry" | small, foundational |
| **Twistors / amplitudes** | partial | continuous | twistor space, on-shell methods, double copy | **very active** (gravity-as-gauge²) |
| **Noncommutative geometry** | partial | [x,x]≠0 | spectral triples | niche |
| **Emergent / entropic gravity, "It from Qubit"** | emergent | — | spacetime from entanglement | **very active**, info-theoretic |

`[established / unverified mix]` — structure is standard; treat specific maturity calls as my judgment.

Shared cross-program open problems: **black hole information paradox**, **problem of time**, **singularity resolution**, **cosmological constant problem**, **measurement in a closed quantum universe**. `[established]`

---

## 3. The four "live wires" — where you can actually contribute now

These are the sub-fields where QM and gravity *interact in a controlled, checkable way today*. Each lists: the idea, open sub-problems at your level, and the on-ramp.

### 3.1 Black-hole information & islands (the biggest recent breakthrough)
- **What happened:** the "island formula" / quantum extremal surface program reproduced the **Page curve** (unitary black-hole evaporation) from a gravitational path-integral computation (replica wormholes), 2019–2020. This is the closest thing to a *concrete* QM–GR reconciliation result in decades. Review: Almheiri, Hartman, Maldacena, Shenker, Stanford, *The entropy of Hawking radiation*, arXiv:2006.06872. `[verified]`
- **Open sub-problems (tractable):** islands in cosmology / de Sitter; islands beyond AdS and in flat space; the *interior* reconstruction and the firewall question; replica wormholes in higher dimensions; what the formula means without an ensemble average.
- **On-ramp:** solvable toy models — **JT gravity** (2D dilaton gravity) and the **SYK model**. These are where almost every island result is first worked out, and they are doable with pen, paper, and modest numerics. Start here.

### 3.2 Holographic entanglement / "It from Qubit" (spacetime from quantum information)
- **What:** Ryu–Takayanagi (entanglement entropy = minimal bulk area / 4G), ER=EPR (entanglement ↔ wormholes), "entanglement builds geometry" (Van Raamsdonk, Swingle), holographic **quantum error correction** (bulk = code subspace). Reviews: Bousso et al., *Quantum Information in Holographic Duality*, arXiv:2108.09188 `[verified]`; Harlow, *Jerusalem Lectures on Black Holes and Quantum Information*, arXiv:1409.1231 `[verified]`.
- **Open sub-problems:** complexity = volume/action conjectures and their proofs/failures; reconstructing bulk operators behind horizons; tensor-network models (MERA, HaPPY code, random tensor networks) of holography; subregion duality edge cases; defining holography for *non*-AdS (cosmology).
- **On-ramp:** **tensor networks** — this is the lowest-barrier, highest-leverage entry. You can simulate toy holographic codes on a laptop. Open-source libs: TeNPy, quimb, ITensor. A grad student can produce real results here within months.

### 3.3 Scattering amplitudes & the double copy ("gravity = gauge theory²")
- **What:** Modern on-shell methods (BCFW recursion, generalized unitarity, the amplituhedron) compute graviton scattering far more efficiently than Feynman diagrams, and the **double copy** expresses gravity amplitudes as "squares" of Yang–Mills amplitudes. This is a *computational* bridge between quantum gauge theory and gravity, and it feeds directly into **gravitational-wave** binary-inspiral predictions (post-Minkowskian expansion).
- **Open sub-problems:** higher-loop graviton amplitudes; classical observables (waveforms, scattering angle) from amplitudes; double copy beyond flat space / for curved backgrounds; UV behavior of N=8 supergravity.
- **On-ramp:** symbolic computation. Tools/codebases: `caravel`, `FORM`, `S@M`, the **double-copy** literature, and the amplitudes community's public packages. Strong overlap with LIGO/LISA science → very fundable and collaboration-friendly.

### 3.4 Tabletop quantum gravity — gravitationally-induced entanglement (BMV)
- **What:** The **Bose–Marletto–Vedral** proposal: if two masses in spatial superposition become *entangled purely through their mutual gravity*, that is evidence the gravitational field has quantum (non-classical) degrees of freedom — a *direct experimental* probe of whether gravity must be quantized. Foundational paper: Bose et al., *A Spin Entanglement Witness for Quantum Gravity*, arXiv:1707.06050 `[verified]` (and Marletto–Vedral, same year).
- **Open sub-problems (theory, very contributor-friendly):** tighter "witness" theorems (what exactly does entanglement prove about the field?); decoherence budgets and noise modeling; alternative observables; relation to semiclassical-gravity and collapse models (Diósi–Penrose); what a *null* result would rule out.
- **On-ramp:** this is mostly **open quantum systems + GR-at-low-energy theory**, which fits a QFT+GR background perfectly and needs *no lab*. Broader phenomenology review: Addazi et al., *Quantum gravity phenomenology at the dawn of the multi-messenger era*, arXiv:2111.05659 `[verified]`.

---

## 4. Program-by-program contribution menu (beyond the four live wires)

| Program | Concrete sub-problem you could pick up | Entry difficulty | Public codebases / tools |
|---|---|---|---|
| **LQG / spin foams** | numerical evaluation of EPRL spin-foam amplitudes; semiclassical limit; coupling matter | medium–high | `sl2cfoam-next` (spin-foam amplitudes) `[unverified — check repo]` |
| **CDT** | Monte Carlo runs probing phase structure, spectral dimension flow | medium | community Monte Carlo codes (request from Loll group) `[unverified]` |
| **Asymptotic safety** | functional-RG truncations (Wetterich eq.); new fixed-point checks | medium | symbolic RG packages `[unverified]` |
| **Causal sets** | sprinkling simulations; causal-set action / d'Alembertian; dynamics | **low–medium** | sprinkling code is simple to write yourself |
| **SYK / JT gravity** | new correlators; chaos/OTOCs; ensemble interpretation | **low** | standard numerics, easily home-grown |
| **Swampland** | test conjectures against EFTs; new consistency constraints | medium | mostly analytic |
| **GW × amplitudes** | post-Minkowskian observables from double copy | medium | amplitudes packages above |

---

## 5. People to reach out to / follow (by institution)

**How to read this:** these are leading and active researchers in each lane at your target institutions. Naming someone is **not** a verified claim that they currently take outside collaborators — confirm from their group page and recent arXiv before contacting. I've marked the basis. The *realistic* way in is via a PhD/REU/visiting position or by emailing a sharp question about a specific recent paper of theirs (see §7).

**MIT**
- Daniel Harlow — black-hole info, holographic QEC, quantum gravity foundations. `[established]`
- Netta Engelhardt — quantum extremal surfaces, islands, BH information (a *central* figure in §3.1). `[established]`
- Hong Liu, Washington Taylor — holography / string theory. `[established]`

**Caltech**
- John Preskill — quantum information × gravity, "It from Qubit." `[established]`
- Kathryn Zurek — quantum-gravity phenomenology, tabletop spacetime-fluctuation probes (GQuEST). `[unverified — verify current focus]`
- Hirosi Ooguri (also IPMU) — string theory, holography, swampland. `[established]`

**Harvard**
- Andrew Strominger — BH entropy, celestial/flat-space holography, soft theorems. `[established]`
- Daniel Jafferis, Xi Yin — holography, wormholes, string theory. `[established]`

**Princeton / IAS**
- Juan Maldacena (IAS) — AdS/CFT originator, islands, ER=EPR. `[established]`
- Nathan Seiberg, Edward Witten (IAS) — QFT/string foundations. `[established]`
- Herman Verlinde (Princeton) — holography, emergent gravity. `[established]`

**Stanford / SITP**
- Leonard Susskind — ER=EPR, complexity=volume, horizons. `[established]`
- Douglas Stanford — JT gravity, SYK, replica wormholes (key §3.1 person). `[established]`
- Stephen Shenker — chaos, wormholes. `[established]`

**Perimeter Institute (Canada)** — *unusually open to early-career and independent contact; many public lectures, PSI master's program is a great on-ramp.*
- Lee Smolin, Laurent Freidel — LQG, spin foams, emergent gravity. `[established]`
- Bianca Dittrich — spin foams, coarse-graining (very computational). `[established]`

**UCSB / KITP**
- Gary Horowitz, Don Marolf — BH information, holography. `[established]`
- KITP programs are a public window into the live frontier (talks online).

**Europe**
- **Vienna (IQOQI / Univ. Vienna)** — Markus Aspelmeyer (optomechanics, tabletop gravity), Časlav Brukner (foundations, indefinite causal order, gravity). `[established]` — the experimental BMV hub.
- **UCL (London)** — Sougato Bose (BMV proposal originator); Jonathan Oppenheim (postquantum/classical–quantum gravity). `[established]`
- **AEI Potsdam (Max Planck)** — spin foams, GW, amplitudes (e.g., Jan Plefka in Berlin on double copy). `[unverified — verify]`
- **Cambridge / Oxford** — Malcolm Perry, Harvey Reall (Cambridge); Roger Penrose, Lionel Mason (Oxford, twistors/amplitudes). `[established]`
- **Aix-Marseille (CPT)** — Carlo Rovelli, Alejandro Perez — LQG/spin foams. `[established]`
- **Radboud (Nijmegen)** — Renate Loll — CDT (write here for CDT). `[established]`

**CERN & Fermilab — calibrate expectations**
- **CERN Theory Department** does formal QG/holography/amplitudes/swampland (e.g., string theory & amplitudes theorists rotate through). This is the realistic QG connection at CERN — *not* the experimental program (the LHC does not reach Planck energies). `[established]`
- **Fermilab** — QG appears via **cosmology / early-universe** (CMB, inflation) and quantum-information-for-physics efforts; Fermilab also historically ran the **Holometer** (Craig Hogan) probing spacetime "holographic noise." Treat Fermilab as a *cosmology + quantum-tech* entry, not mainline formal QG. `[unverified — verify current programs]`

---

## 6. Individual / independent-work scope (no group, no lab needed)

These are genuinely doable solo with your background, give real output, and *build credibility* for later collaboration. Ranked by leverage.

1. **JT gravity / SYK toy computations** — the cleanest sandbox for islands, replica wormholes, and the QM–GR interface. Pen-and-paper plus light numerics. A solo, well-explained note resolving a small open question here is taken seriously. **(Best single starting point.)**
2. **Tensor-network holography** — reproduce and extend HaPPY / random-tensor / MERA models of bulk reconstruction and QEC on a laptop (quimb, ITensor, TeNPy). High learning-to-credibility ratio.
3. **BMV / tabletop-QG theory** — decoherence budgets, witness theorems, what a result proves about field quantization. Pure open-quantum-systems + low-energy gravity; no apparatus required.
4. **Causal-set sprinkling simulations** — easy to code from scratch (Poisson sprinkling into Minkowski, build the causal d'Alembertian, study the action). Self-contained, publishable at workshop level.
5. **Open-data GW / amplitudes** — use public LIGO/Virgo data and the post-Minkowskian/double-copy literature to check or compute a binary-dynamics observable.
6. **Phenomenology bounds** — re-derive / tighten Lorentz-invariance-violation limits from public gamma-ray-burst timing (Fermi-LAT) data. Self-contained data analysis.
7. **Foundational/conceptual** — the "problem of time," relational observables, measurement in a closed universe. Lower barrier to *write*, much higher barrier to say something *new and correct* — do this alongside a technical track, not instead of it.

**Solo-work discipline (so it counts):** pick ONE of the above; reproduce a known result first (proof you've reached the frontier); then attack one adjacent open question; write it up clearly and post to arXiv; email the relevant person in §5 with the specific result. That sequence is how independent work converts into collaboration.

---

## 7. How to actually make contact & collaborate

- **Best structural entry:** a PhD or master's in one of these groups. **Perimeter Scholars International (PSI)** (1-year master's) and US PhD programs (MIT, Caltech, Princeton, Stanford, Harvard) are the canonical routes; **DESY/CERN/AEI** summer & PhD programs for Europe.
- **Open collaborations to join now:** the **"It from Qubit" (Simons Collaboration on Quantum Fields, Gravity and Information)** community runs summer schools and posts talks; **Simons/It-from-Qubit schools**, **TASI** (string theory summer school), **PiTP** (IAS Prospects in Theoretical Physics), **Loops** conference (LQG), **Strings 20XX** (annual flagship), **GR/Amaldi** meetings. `[established / unverified for exact 2026 dates — verify]`
- **Cold-email that works:** *not* "can I work with you." Instead: read a specific 2024–2026 paper of theirs, find a concrete gap or a question their method raises, and email 4–5 sentences with that question + your short writeup/repo. Sharp, specific, evidence-of-work emails get replies.
- **Visibility:** post on arXiv (gr-qc / hep-th), give a talk in an online seminar series (many QG seminars are open and record speakers), engage on the physics overflow / community forums.

---

## 8. Recommended on-ramp reading (verified anchors)

| Topic | Reference | Tag |
|---|---|---|
| BH information / islands | Almheiri, Hartman, Maldacena, Shenker, Stanford — *The entropy of Hawking radiation*, arXiv:2006.06872 | `[verified]` |
| Holographic quantum information | Bousso, Chandrasekaran, Penington et al. — *Quantum Information in Holographic Duality*, arXiv:2108.09188 | `[verified]` |
| BH + quantum info lectures | Harlow — *Jerusalem Lectures on Black Holes and Quantum Information*, arXiv:1409.1231 | `[verified]` |
| Tabletop QG (BMV) | Bose et al. — *A Spin Entanglement Witness for Quantum Gravity*, arXiv:1707.06050 | `[verified]` |
| QG phenomenology | Addazi et al. — *Quantum gravity phenomenology at the dawn of the multi-messenger era*, arXiv:2111.05659 | `[verified]` |

*Foundational anchors (well known, not re-verified here):* Maldacena 1997 (AdS/CFT); Ryu–Takayanagi 2006; Ashtekar 1986 + Rovelli–Smolin 1994 (LQG); Weinberg 1979 (asymptotic safety); Sorkin et al. (causal sets); Donoghue 1994 (GR as EFT). `[established]`

---

## 9. Quality checks, assumptions, and what to verify next

- **Search coverage:** strong on the active formal/holographic frontier and tabletop QG; thinner on LQG/CDT *numerical* state-of-the-art and on exact current experimental BMV status (still pre-detection as of early 2026). `[unverified]`
- **People list caveat:** affiliations and "takes collaborators" are **not** individually verified — confirm via each group's page and recent arXiv before reaching out. Names are well-established figures in their lanes.
- **CERN/Fermilab caveat:** neither runs mainline *experimental* QG; the realistic links are CERN-Theory (formal QG/strings/amplitudes) and Fermilab-cosmology/quantum-tech. Verify current group rosters.
- **Confidence:** *High* that §3's four live wires are the right places for a grad-level contributor to enter; *Medium* on specific institutional rosters and 2026 conference dates (verify); *Medium* on which solo project fits you best — that depends on your taste (analytic vs. numerical vs. data).
- **Recommended next step from me, if you want:** pick ONE live wire (§3) and I'll produce a focused 8–12 week study + first-project plan (papers in order, prerequisite gaps to close, a concrete reproduce-then-extend target, and the exact people/venues for that lane).

---

*Not legal/career advice. Note: if any independent result looks patent-relevant (rare in fundamental physics, more likely in quantum-sensing/tabletop hardware), public arXiv posting can affect patent rights — consult a patent attorney before disclosure in that narrow case.*
