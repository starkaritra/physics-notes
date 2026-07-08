# Prior-Art / Grounding Scan — Structural-Holography Lane: MERA ↔ emergent geometry (acronym: **MERA**)

> **Acronym:** MERA = *Multi-scale Entanglement Renormalization Ansatz* — a tensor network whose extra
> "depth" axis is scale. This file scans it as a candidate **rigorous grounding** for holoflow's core
> hypothesis (*"the coarse-graining depth of a generative model is quantitatively a physical scale"*).
> **Author context:** Applied Scientist, working alone, free single-GPU (Colab/Kaggle T4).
> **Sister to:** `landscape.EDCS.md` (the diffusion↔RG↔holography kill-sweep) and `landscape.CFES.md`
> (the cosmology-ML target scoping). Read `README.md` §2–3 and `decisions.md` HF-002/003/007 first.
> **Question this file answers:** *Is the MERA / tensor-network "depth = radial scale" correspondence a
> theorem-grade grounding for holoflow's "depth = scale" hypothesis — or is it contested and therefore
> only a scaffold?*
> **Date of scan:** 2026-07-08. **Recency window:** foundational 2005–2013; the geometry debate 2011–2019.

---

## 0. Reading guide (plain language first)

- **Tensor network** = a way of writing a big quantum state as a mesh of small linked tensors (number
  boxes). The *shape* of the mesh is a picture you can measure distances on — that is why people talk
  about "geometry" emerging from it. `[known]`
- **MERA** = a specific tensor network for the ground state of a *critical* 1D quantum chain (a system
  poised exactly at a phase transition, so it looks the same at every zoom level). MERA is built as a
  **ladder of coarse-graining layers**: each layer throws away short-range entanglement and hands a
  "zoomed-out" version up to the next layer. That vertical ladder is an **extra dimension = scale**. This
  is the single feature holoflow cares about. `[known]`
- **"MERA looks like AdS"** = the claim (Swingle 2009) that if you draw the MERA layers as a 2D picture,
  the resulting geometry is a *discrete slice of anti-de Sitter (AdS) space* — the same negatively-curved
  "hyperbolic" space that appears in the holographic AdS/CFT duality. This is the bridge from "depth = scale"
  to "depth = a holographic radial dimension." `[believed]`
- **Why holoflow cares.** holoflow's whole bet is that a generative model's denoising/coarse-graining
  **depth** behaves like a **physical scale** (an RG / holographic extra dimension). MERA is the *cleanest,
  most concrete* place in physics where "coarse-graining depth" and "an emergent geometric dimension" are
  claimed to be the *same thing*. So the honest question is: **does MERA prove holoflow's premise, or does
  it merely rhyme with it?**
- **The honest ceiling reminder.** Even in the best case, MERA grounds an **analogy**, not a mechanism for
  our universe (see the E11 firewall, §4). Nothing in this file may be read as "holography is proven" or as
  a route to dark energy / dark matter.
- **Citation integrity.** Every arXiv ID below was **opened this session** via the live arXiv API
  (`export.arxiv.org/api`) — IDs, titles and authors confirmed. Tag `[verified]` = confirmed this session.
  The project's standing warning (README §2; `decisions.md` HF-004) is that an earlier web-search layer
  **fabricated** citations; §8 restates the guard.

---

## Executive Summary

**Verdict: MERA is a genuine, load-bearing example that "coarse-graining depth is an extra geometric
dimension whose coordinate is SCALE" — but the sharper claim that that dimension is specifically *AdS
holography* is CONTESTED and, on the best current reading, wrong (it is neither AdS nor de Sitter, but a
light-sheet/causal structure). Confidence: HIGH on both halves.**

What this means for holoflow, bottom line first:

- **LOAD-BEARING (keep):** MERA is a *real, non-metaphorical, published* instance of the weak form of
  holoflow's hypothesis — **"a coarse-graining ladder defines an emergent extra dimension whose coordinate
  is scale."** Swingle (0905.1317 `[verified]`) constructs exactly this: organize a quantum state "in terms
  of scale" and "defin[e] a higher dimensional geometry from this structure." The extra axis **is** scale,
  by construction. This is a legitimate physics anchor for holoflow's *framing* — the depth↔scale reading
  is not something the owner invented. `[verified]`
- **DECORATIVE (drop, or demote to scaffold):** The strong form — **"that emergent dimension is AdS, so
  depth is a holographic radial coordinate"** — is exactly the point the literature *fights over*. Three
  incompatible answers are in print: **AdS** (Swingle 0905.1317), **de Sitter** (Bény 1110.4872
  `[verified]`), and **neither — a light-sheet/light-cone** (Milsted & Vidal 1812.00529 `[verified]`). A
  dedicated consistency analysis (Bao et al. 1504.06632 `[verified]`) shows **no conventional MERA
  reproduces AdS bulk physics** even above the AdS radius. So "MERA = AdS" cannot be used as a *proof* that
  holoflow's depth is holographic — only as a *suggestive scaffold*.
- **Firewall consequence.** This scan *strengthens* the E11 firewall (AdS ≠ our universe), not weakens it:
  even the crispest toy model of "depth = holographic dimension" cannot agree with itself on *which*
  spacetime the depth axis is, and the one causal-structure analysis that does commit says **de Sitter with
  a flat boundary** (Bény) — which is the sign of curvature our universe has, but with **no unitary,
  computable dS dual** (see EDCS §4). So MERA does not hand holoflow a shortcut around the dS problem; it
  reproduces it.

**Single most decisive piece of evidence:** Milsted & Vidal (1812.00529 `[verified]`), using their
path-integral-geometry framework (1807.02501 `[verified]`), show that MERA on the line/circle "can be given
a rigorous interpretation as a two-dimensional geometry, namely a **light sheet** (respectively, a light
cone). Accordingly, **MERA describes neither the hyperbolic plane nor de Sitter spacetime.**" That is a
direct, load-bearing refutation of the "MERA = AdS radial dimension" identification that would have been
holoflow's strongest possible grounding.

---

## 1. THE CLAIM CHAIN — IS THE MERA GROUNDING LOAD-BEARING OR DECORATIVE?

**Bottom line: the *first* link (depth = scale) is a theorem-grade construction; the link holoflow would
most want (depth = AdS radial dimension) is the contested one; and the final link (this describes *our*
universe) is blocked by dS, exactly as in EDCS.**

Legend (same scheme as EDCS §1): **THEOREM** (proven, general) · **CONSTRUCTED** (real, but true only
because the object was purpose-built that way) · **CONTESTED** (multiple incompatible published answers) ·
**METAPHOR** (suggestive only).

| # | Link in the chain | Status | Evidence (all `[verified]` this session) |
|---|---|---|---|
| **L1** | **MERA's vertical axis IS a scale/coarse-graining dimension.** | **CONSTRUCTED → effectively definitional.** MERA is *built* as a coarse-graining ladder; the extra dimension is scale by design. | Vidal, *Entanglement renormalization* (cond-mat/0512165): defines entanglement renormalization — the coarse-graining that removes short-range entanglement layer by layer. Swingle 0905.1317: "organizing information in a quantum state in terms of scale and defining a higher dimensional geometry from this structure." |
| **L2** | **That scale dimension forms a genuine emergent *geometry* (you can measure areas/geodesics on it).** | **CONSTRUCTED, robust.** The mesh has a well-defined discrete geometry; "geodesics" reproduce entanglement entropy. | Swingle 0905.1317: critical state "gives a discrete version of anti de Sitter space." Bao et al. 1504.06632: "geodesics in the MERA reproduce the Ryu-Takayanagi formula." (RT itself: Ryu–Takayanagi hep-th/0603001, entanglement entropy = minimal-surface area — theorem-grade *within* AdS/CFT.) |
| **L3** | **That emergent geometry is specifically *anti-de Sitter* (→ depth = holographic radial coordinate).** | **CONTESTED — three incompatible published answers.** This is the link holoflow would most want, and it is exactly the disputed one. | **AdS:** Swingle 0905.1317. **dS:** Bény 1110.4872 — MERA's causal structure "is that of **de Sitter space** with a flat spacelike boundary." **Neither (light-sheet):** Milsted & Vidal 1812.00529 — "MERA describes **neither** the hyperbolic plane **nor** de Sitter spacetime," it is a light sheet / light cone. |
| **L4** | **A consistency check confirms MERA can *be* an AdS bulk.** | **FAILS as stated.** The dedicated analysis finds MERA can only match AdS above the AdS radius, and *no conventional MERA* reproduces bulk physics even there. | Bao et al. 1504.06632: "the MERA lattice can only describe physics on length scales larger than the AdS radius … there are **no conventional MERA parameters** that completely reproduce bulk physics even on super-AdS scales." Suggests modifications/generalizations, i.e. plain MERA ≠ AdS bulk. |
| **L5** | **"Entanglement builds geometry" generalizes beyond MERA to real spacetime.** | **CONJECTURE (influential, essay-level), contingent on having an AdS dual.** | Van Raamsdonk 1005.3035: "emergence of classically connected spacetimes is intimately related to the quantum entanglement …" — an argument/conjecture, not a theorem; framed inside holographic (AdS) settings. |
| **L6** | **This describes OUR (accelerating, dark-energy) universe.** | **BLOCKED (dS problem).** Even Bény's committed answer is de Sitter — for which no usable, unitary holographic dual exists. | See EDCS §4 (Strominger hep-th/0106113; Anninos–Denef–Harlow 1207.5517): dS holography is unsettled, candidate duals non-unitary. **This is the E11 firewall.** |

**Why the chain does not give holoflow a proof.** L1–L2 are solid and *do* legitimately ground the weak,
useful statement: *a coarse-graining ladder is an emergent extra dimension coordinatized by scale.* holoflow
may cite this. But the moment you try to upgrade "scale dimension" to "**AdS** radial dimension" (L3–L4) —
the thing that would make holoflow's depth a *holographic* dimension rather than merely an RG one — the
literature splits three ways and the one dedicated consistency test fails. And L6 (our universe) is blocked
by the same dS wall that killed the grand hope in EDCS. **So MERA is a scaffold, not a theorem-bridge.**

---

## 2. THE "MERA = AdS OR dS OR NEITHER?" DEBATE (the contested core, in detail)

**Bottom line: the field has openly disagreed for over a decade about what geometry MERA's depth axis is.
That unresolved disagreement is precisely why the strong holographic reading of "depth = scale" is a
scaffold, not a foundation. holoflow must not cite one side as settled.**

The three positions, each opened and read this session:

1. **AdS (the original).** *Swingle 2009, `[verified]` arXiv:0905.1317* — "Entanglement Renormalization and
   Holography." The founding claim: the MERA network for a critical state is "a discrete version of anti de
   Sitter space," with scale as the emergent radial direction. This is the paper holoflow's premise
   ultimately traces to, and the one most cited for "depth = holographic scale." **But it is a proposal, not
   a proof** — Swingle himself frames it as a "generalized notion of holography inspired by" the dualities.
   `[verified]`

2. **de Sitter (the first serious challenge).** *Bény 2013, `[verified]` arXiv:1110.4872* — "Causal
   structure of the entanglement renormalization ansatz." Reformulates MERA as a causality constraint on
   discrete dynamics and finds the causal structure "is that of **de Sitter space** with a flat spacelike
   boundary." This directly contradicts the AdS reading. Note the irony for holoflow: dS is the *right sign
   of curvature* for our accelerating universe — but see §4/E11: a dS reading buys you the *unsettled* side
   of holography, not a usable dual. `[verified]`

3. **Neither — a light-sheet (the current best-grounded answer).** *Milsted & Vidal 2019, `[verified]`
   arXiv:1812.00529* — "Geometric interpretation of the multi-scale entanglement renormalization ansatz."
   Using their rigorous path-integral-geometry framework (*Milsted & Vidal, `[verified]` arXiv:1807.02501*),
   they prove MERA on the real line/circle is a **light sheet / light cone**, and state plainly: "MERA
   describes **neither** the hyperbolic plane **nor** de Sitter spacetime." They can *build* euclidean/
   lorentzian variants that live on hyperbolic/dS geometries — but *plain MERA* is neither. This is the most
   mathematically careful entry and it dissolves the "depth = AdS radial coordinate" identification. `[verified]`

4. **The consistency-conditions verdict (why plain AdS/MERA fails).** *Bao, Cao, Carroll, Chatwin-Davies,
   Hunter-Jones, Pollack, Remmen 2015, `[verified]` arXiv:1504.06632* — "Consistency Conditions for an
   AdS/MERA Correspondence." Grants the AdS/MERA hope its best shot, then derives necessary conditions from
   the covariant entropy bound and finds: MERA can only match AdS on scales **larger** than the AdS radius,
   and "there are **no conventional MERA parameters** that completely reproduce bulk physics even on
   super-AdS scales." Conclusion: you need to *modify/generalize* MERA to rescue any correspondence — i.e.
   the naïve "MERA = AdS bulk lattice" is not consistent. `[verified]`

**What the debate implies for holoflow.** The strongest possible grounding — "depth is literally an AdS
radial coordinate, so a coarse-graining model is doing holography" — is **not available** as a settled
result. The *weak* grounding — "depth is an emergent geometric dimension coordinatized by scale" — survives
all four papers (they disagree about *which* geometry, not about *whether the axis is scale*). holoflow
should stand on the weak grounding only, and treat the geometry-identity as an open, contested scaffold.

---

## 3. DOES MERA RIGOROUSLY GROUND holoflow's "DEPTH = SCALE"?

**Bottom line: YES for the RG/scale reading (which is what holoflow's footholds actually test), NO for the
holographic-geometry reading — and there is a second, subtler catch that ties back to the EDCS "scale ≠
time" firewall.**

- **What MERA rigorously grounds `[verified]`:** that a **coarse-graining ladder = an extra dimension whose
  coordinate is spatial SCALE**. This is exactly the *well-posed* version of holoflow's hypothesis, and it
  is the same axis that EDCS §2 already found is real and published for cosmology fields (Wavelet
  Conditional RG, Marchand–Ozawa–Biroli–Mallat, arXiv:2207.04941 `[verified]`; and the diffusion↔RG
  construction, Cotler–Rezchikov, arXiv:2308.12355 `[verified]`). MERA is the *tensor-network* member of the
  same family: another concrete system where depth ≡ scale. So holoflow's Foothold #1 ("is depth a scale?",
  see `prereg.T2.md`) is testing a hypothesis that has **strong, independent structural precedent** — good
  for feasibility, but it also means a *positive* result re-demonstrates a known correspondence (the honest
  ceiling from HF-007 stands). `[verified]`

- **What MERA does NOT ground `[verified]`:** that this scale-dimension is *AdS holography* (§2), or that it
  describes cosmic **time**. MERA's depth is scale-of-a-fixed-critical-state; it says nothing about redshift
  evolution. This is the *same conflation firewall* EDCS §2 raised: **scale-depth ≠ time-depth.** MERA, if
  anything, sharpens the warning — its extra dimension is unambiguously a *scale/coarse-graining* axis, not
  a time axis. Any holoflow write-up that lets "depth = scale (MERA-grounded)" slide into "depth = cosmic
  evolution" would be repeating the exact error the firewalls exist to catch. `[verified]`

- **Load-bearing vs decorative, restated for the owner:**
  - *Load-bearing claim holoflow MAY make:* "The idea that a coarse-graining depth is an emergent extra
    dimension coordinatized by scale is not numerology — it is realized concretely in tensor networks (MERA;
    Swingle 0905.1317, Vidal cond-mat/0512165) and in RG-formalized diffusion (Cotler–Rezchikov 2308.12355),
    including on cosmology fields (WC-RG 2207.04941)." `[verified]`
  - *Decorative claim holoflow must NOT make:* "MERA proves the depth axis is AdS / holographic, so a
    generative model is doing quantum gravity." **Contested and, on the best reading, false** (Milsted–Vidal
    1812.00529; Bao et al. 1504.06632). `[verified]`

---

## 4. THE THREE FIREWALLS, IN THE MERA CONTEXT

The firewalls (README §3; HF-003) are why this arm is science. MERA touches all three:

- **E10 — Apophenia.** MERA is seductive because it *looks* like a picture of curved spacetime, and the
  human eye will happily read AdS into any hyperbolic-looking mesh. The debate in §2 is a live demonstration
  that even *experts* disagree about what the picture "is." **Guard:** holoflow pre-commits to measuring
  depth↔scale *quantitatively* (a number with error bars vs. a null; see `prereg.T2.md`), never "the network
  looks holographic." Rediscover-known-first applies: MERA's own success is *re-deriving RT entropy /
  known critical exponents*, not discovering new physics. `[known]`
- **E11 — AdS ≠ our universe.** This scan *reinforces* E11. The crispest toy of "depth = holographic
  dimension" cannot even agree whether that dimension is AdS or dS, and the committed causal-structure
  answer is **de Sitter** (Bény 1110.4872) — for which no usable dual exists (EDCS §4). So MERA offers **no
  shortcut** to a dark-energy (dS) universe; it inherits the same block. Holography stays a **scaffold**,
  never a DE/DM mechanism claim. `[verified]`/`[known]`
- **E12 — Scope.** MERA does *not* add a new $0 falsifiable deliverable. Building and analyzing a real MERA
  is a specialized quantum-many-body effort, adjacent to but not the same as holoflow's generative-field
  program. MERA's role here is **grounding/scaffold literature**, not a build target. The two $0 footholds
  remain the ones in README §5 / `prereg.T2.md` / `SCOPING.pinn.md`. `[known]`

---

## 5. SATURATION & NOVELTY VERDICT

**NOVELTY of "use MERA depth↔scale to ground holoflow": LOW — the correspondence is 15+ years old and
heavily studied. Confidence: HIGH.**

- The MERA↔geometry question is a **mature, actively-contested sub-field** (Swingle 2009 → Bény 2011 → Bao
  et al. 2015 → Milsted–Vidal 2018–2019). holoflow adds nothing to *that* debate and should not try to.
- What holoflow can *honestly* take from it is **framing legitimacy**: the depth↔scale premise has
  theorem-grade structural precedent, so the project is not crackpottery. That is a *scaffold* contribution
  to holoflow's write-up, **not** a novel result.
- **SIGNIFICANCE for holoflow's discovery hope: LOW (and slightly negative for the grand hope).** MERA
  does not rescue "depth = holographic dimension of our universe" — it shows even the toy model can't settle
  its own geometry, and the one committed answer (dS) is the unusable side. This is fully consistent with the
  EDCS HIGH-confidence KILL of the grand hope (HF-007).

---

## 6. HONEST BOTTOM LINE & PATHWAY

**MERA is the best "existence proof" in physics that coarse-graining DEPTH can be an emergent geometric
dimension coordinatized by SCALE — and simultaneously the clearest warning that upgrading that to a
*specific holographic (AdS) geometry* is unsettled, contested, and probably wrong for plain MERA.** For
holoflow:

- **Keep (load-bearing, `[verified]`):** cite MERA (Swingle 0905.1317; Vidal cond-mat/0512165) as concrete
  precedent that *depth ≡ scale is a real, constructed correspondence*, alongside the diffusion↔RG family
  (Cotler–Rezchikov 2308.12355; WC-RG 2207.04941). Use it to justify that Foothold #1 is testing a
  well-posed, precedented quantity.
- **Drop / demote to scaffold (decorative, contested):** any claim that MERA makes holoflow's depth *AdS-
  holographic* or a route to spacetime/DE/DM. The AdS reading is contested (Bény dS; Milsted–Vidal
  light-sheet) and fails a dedicated consistency test (Bao et al.). This is E11, reinforced.
- **Firewall net-effect:** MERA *tightens* the honesty contract. It grounds the weak premise and blocks the
  strong one. That is exactly the shape HF-007 predicted: a validated on-ramp reading survives; the
  fundamental-discovery reading does not.
- **Next action:** none new. This file is a *grounding scan*, not a build. The buildable work stays in
  `prereg.T2.md` (depth-vs-scale, Foothold #1) and `SCOPING.pinn.md` (equation recovery, Foothold #2).
  Before any *publication* claim that touches MERA, re-check the 2020–2026 tensor-network-geometry
  literature via NASA ADS (the geometry debate may have moved; this scan is anchored 2005–2019).

**Confidence:** HIGH that depth↔scale is genuinely grounded by MERA (weak form); HIGH that depth↔*AdS*
is contested and cannot be used as proof (strong form); HIGH that MERA offers no escape from the dS block.

---

## 7. VERIFIED BIBLIOGRAPHY (every ID opened via export.arxiv.org/api this session, 2026-07-08)

**MERA / entanglement renormalization / emergent geometry**
- `[verified]` arXiv:cond-mat/0512165 — Vidal, *Entanglement renormalization* (2005/2007, *PRL* 99, 220405).
- `[verified]` arXiv:0905.1317 — Swingle, *Entanglement Renormalization and Holography* (2009).
- `[verified]` arXiv:1110.4872 — Bény, *Causal structure of the entanglement renormalization ansatz* (2011/2013) — argues **de Sitter** causal structure.
- `[verified]` arXiv:1504.06632 — Bao, Cao, Carroll, Chatwin-Davies, Hunter-Jones, Pollack, Remmen, *Consistency Conditions for an AdS/MERA Correspondence* (2015) — no conventional MERA reproduces AdS bulk physics.
- `[verified]` arXiv:1807.02501 — Milsted & Vidal, *Tensor networks as path integral geometry* (2018) — the framework used by the next paper.
- `[verified]` arXiv:1812.00529 — Milsted & Vidal, *Geometric interpretation of the MERA* (2018/2019) — MERA is a **light sheet**, neither AdS nor dS.

**Holography / entanglement-geometry context**
- `[verified]` arXiv:hep-th/0603001 — Ryu & Takayanagi, *Holographic Derivation of Entanglement Entropy from AdS/CFT* (2006) — RT formula (theorem-grade within AdS/CFT).
- `[verified]` arXiv:1005.3035 — Van Raamsdonk, *Building up spacetime with quantum entanglement* (2010) — "entanglement builds geometry" (essay/conjecture).
- `[verified]` arXiv:1802.08313 — Hashimoto, Sugishita, Tanaka, Tomiya, *Deep Learning and AdS/CFT* (2018) — depth = emergent radial dimension, but purpose-built (cross-ref EDCS §1b).

**The depth↔scale family holoflow actually tests (cross-referenced from EDCS)**
- `[verified]` arXiv:2308.12355 — Cotler & Rezchikov, *Renormalizing Diffusion Models* (2023) — diffusion ⇔ RG, constructed.
- `[verified]` arXiv:2207.04941 — Marchand, Ozawa, Biroli, Mallat, *Wavelet Conditional Renormalization Group* (2022, *PRX* 13, 041038) — coarse-to-fine generative RG on cosmology/DM fields.

> **de Sitter status (why the dS reading does not help holoflow):** see `landscape.EDCS.md` §4 and its
> verified bibliography (Strominger hep-th/0106113; Anninos–Denef–Harlow 1207.5517; Maldacena
> astro-ph/0210603). Not re-fetched here; relied upon as an already-verified sibling finding, flagged
> `[verified, EDCS]`.

---

## 8. CITATION-INTEGRITY NOTE

- Every arXiv ID in §1–§7 was **opened this session** (2026-07-08) against `export.arxiv.org/api`; ID →
  title → authors confirmed. No ID here came from an unverified web-search suggestion.
- The project's standing warning (README §2; HF-004; EDCS §7) is that an earlier web-search layer produced
  **fabricated / misattributed** arXiv IDs. This scan therefore trusts *only* the API-confirmed set above.
- Two claims lean on the sibling EDCS report rather than a fresh fetch (the dS-holography status, and the
  cosmology application of diffusion↔RG). They are tagged `[verified, EDCS]` and should be re-confirmed
  independently before any external publication claim.
- **Residual uncertainty / where an expert is needed:** the MERA-geometry debate is anchored here at
  2005–2019; a quantum-information / holography specialist should confirm whether 2020–2026 work has
  resolved the AdS-vs-dS-vs-light-sheet question. Even the most AdS-favorable resolution would not change
  the E11 conclusion (our universe is dS-like; usable dS holography does not exist).
