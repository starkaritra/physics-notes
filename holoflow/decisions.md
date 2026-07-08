# holoflow — Decisions (ADR log)

> `README.md` holds the design + firewalls; `handoff.md` holds the pickup state. Anchors (HF-NNN) immutable.
> holoflow is **Track B** (speculative theory arm), spun off in parallel with **Track A** =
> `C:\Code\Physics\cosmo-diffusion`. Founding decisions from the discussAS review, 2026-07-06.

---

## [HF-001] Spin Track B off as a SEPARATE parallel folder from Track A
- Date: 2026-07-06 · Status: accepted
- Context: A discussion that began as "diffusion on the universe" forked. Track A = an empirical, buildable,
  $0 multi-tracer null-model/anomaly detector. Track B = a speculative program: the generative "depth" axis
  as a physical scale / emergent extra dimension (RG ↔ holography ↔ AdS/CFT), grounded by known physics,
  hunting for emergent relations. Owner directive: "do both, spawn B as a parallel arm in a different folder."
- Options considered:
  - Keep B inside cosmo-diffusion — con: B's high crank-risk speculation could contaminate A's honest,
    shippable result; different audiences, different rigor bars.
  - **Separate folder (chosen)** — pro: A ships on its own clock; B's speculation is quarantined; each has
    its own honesty contract. con: two repos.
- Decision: **`C:\Code\Physics\holoflow`**, sibling to cosmo-diffusion.
- Consequences: B declares an explicit dependency on A (HF-003); B never publishes without A's spine.

## [HF-002] North star = test the depth↔scale analogy + rediscover-known-equations; holography is SCAFFOLD only
- Date: 2026-07-06 · Status: accepted
- Context: The owner's framing reached toward unifying GR / AdS-CFT / DE-DM via "adding dimensionality in
  steps." That grand claim is a decades-long, many-physicist, largely-unsettled program — not a solo $0
  project, and a generative model does not "discover GR."
- Decision: Scope the north star to two falsifiable questions (README §5): (1) does the model's
  coarse-graining depth map **quantitatively** to a physical scale (RG/holographic dimension)? (2) does its
  physics-grounded learned dynamics **re-derive known governing equations**? Holography/AdS-CFT is used
  **strictly as scaffold and a source of testable analogies**, never asserted as a proven mechanism.
- Rationale: Preserves the genuinely interesting, real frontier (diffusion↔RG↔holography) while refusing the
  crank-prone overclaim.
- Links: README §1, §2.

## [HF-003] Firewalls are law: apophenia, AdS≠dS, scope
- Date: 2026-07-06 · Status: accepted (one-way door on integrity)
- Context: "Add dimensions, find emergent equations" is the textbook path to self-delusion; and the
  developed holographic duality (AdS) does not describe our accelerating (dS) universe.
- Decision: Three non-negotiable firewalls (README §3):
  (1) **Apophenia (E10):** pre-commit targets; rediscover-known-physics FIRST; every claimed pattern must
  beat a pre-registered null; generation ≠ discovery.
  (2) **AdS≠dS (E11):** our universe is de Sitter-like; dS/CFT is unsettled; holography is analogy/scaffold
  only, never a DE/DM mechanism claim.
  (3) **Scope (E12):** the only $0 falsifiable deliverables are the two probes in README §5; everything else
  is reading, not a build.
- Rationale: These are what make this arm science. Violating them turns it into numerology.
- Consequences: No result leaves this repo without passing the rediscover-known + null-beating bar.

## [HF-004] Prior-art sweep is a GATE before any novelty/theory claim
- Date: 2026-07-06 · Status: **in progress (sweep launched 2026-07-06, framed to KILL the idea)**
- Context: The diffusion↔RG↔holography connections (Mehta–Schwab, Bény, Hashimoto, Swingle/MERA, Van
  Raamsdonk, "diffusion=RG") are believed-real but UNVERIFIED here. Earlier web searches in this project
  fabricated citations (see the deleted cosmo-diffusion `landscape.PMFD.md`), so nothing is trusted until
  re-fetched.
- Decision: Before any build or written claim, run a **researchAS sweep** of: diffusion-models-as-RG,
  deep-learning/AdS-CFT, holographic RG, MERA-AdS, neural-ODE/PINN emulators of structure formation,
  symbolic-regression discovery of physical laws (AI-Feynman/PySR/SINDy), and dS/CFT status. Verify every
  citation against arXiv/ADS. The sweep is explicitly framed to determine whether the foundation is
  load-bearing (theorem) or mere metaphor, and whether any $0 falsifiable foothold can rise above
  "re-demonstrating a known analogy" to fundamental-discovery grade.
- Links: README §2.

## [HF-006] Track A deleted; holoflow is now the sole active project, framed for FUNDAMENTAL DISCOVERY
- Date: 2026-07-06 · Status: accepted
- Context: Track A (`cosmo-diffusion`, the empirical multi-tracer null-model/anomaly detector) was scrapped and
  **deleted** by the owner. Reason: on the merits its honest ceiling was "a proven detector" — novelty-by-
  integration, not significance — and the owner is after significance/understanding, not a methods paper.
  (Note: a prior discussAS framing over-anchored on the owner's résumé — abstain/pruning — which the owner
  correctly called out as bias; that anchoring is retired.)
- Consequences for holoflow:
  1. **holoflow no longer depends on a Track-A model** (HF-003's dependency is void). It must stand alone —
     if it needs a trained generative/flow model, it builds a small purpose-built one.
  2. The bar is **FUNDAMENTAL DISCOVERY, not novelty.** A "nice demonstration of a known correspondence"
     (e.g. re-showing depth≈scale, or re-deriving a known equation) is explicitly NOT the goal — it is at
     best a stepping stone, and if it is the *only* reachable rung, that is a reason to reconsider the
     project (same significance test that killed Track A).
  3. The firewalls (HF-003) matter MORE, not less: chasing "fundamental discovery" is exactly where the
     apophenia and AdS≠dS risks bite hardest.
- Decision: Enter holoflow via the **HF-004 sweep framed to KILL it**. Build nothing until that verdict is in.
- Links: HF-003, HF-004; (deleted) cosmo-diffusion CD-009/010.

## [HF-005] Method = neural-ODE/CNF + PINN grounding + symbolic regression (not vanilla diffusion)
- Date: 2026-07-06 · Status: accepted (provisional)
- Context: The task is to learn a *dynamics/evolution operator* (CMB-like ICs → today) and probe its
  structure — not to sample images. Vanilla image diffusion is a poor fit.
- Decision: Provisional stack: **neural ODE / continuous normalizing flow** for the evolution operator;
  **PINN** soft-constraints to encode known laws (Poisson, linear growth, continuity — the "grounding
  laws"); **symbolic regression** (PySR/AI-Feynman) to test equation recovery; **stochastic
  interpolants/Schrödinger bridges** for principled IC→z=0 transport; **MERA** if we go structural.
- Consequences: Revisit after the HF-004 sweep; the exact tool is a two-way door.
- Links: README §4.

## [HF-007] Grand "fundamental discovery" hope killed by the EDCS sweep; pivot to a validated on-ramp
- Date: 2026-07-06 · Status: accepted
- Context: The HF-004 sweep (report `landscape.EDCS.md`, 26 verified sources) returned a HIGH-confidence
  KILL of the grand hope (depth↔scale↔holography → GR/AdS-CFT/DE-DM discovery), on three load-bearing
  findings: (1) the diffusion↔RG↔holography chain is metaphor / hand-built, not a composing theorem
  (Hashimoto 1802.08313; Cotler–Rezchikov 2308.12355; Swingle 0905.1317); (2) diffusion "depth" = spatial
  SCALE (RG), already done on cosmological fields (Wavelet-Conditional-RG, 2207.04941, PRX 2023) — a
  DIFFERENT axis from cosmic TIME, so the owner's mechanic conflated scale-depth with time-depth;
  (3) equation-discovery (SINDy/AI-Feynman/PySR) reliably re-derives KNOWN laws but has never found new
  fundamental physics, and no method separates a "new-physics residual" from systematics. dS≠AdS compounds
  it. (All five web-suggested diffusion↔RG citations were fabricated — quarantined in EDCS §7.)
- Deeper lesson: Track A and the holoflow grand-hope died of the SAME cause — the owner optimizes for
  fundamental SIGNIFICANCE, which a $0 solo effort cannot deliver in cosmology/quantum-gravity (needs
  survey-scale systematics control + collaboration, not compute).
- Owner's correction that reopened a path: free public REAL sky data exists and CAN contain unknown physics
  (SDSS/DESI/Planck/Gaia). The binding wall is then distinguishing real signal from instrument/systematics
  — which a solo effort can only PARTLY clear. Solo-doable skeptic-defense: (1) train/validate on sims with
  known truth; (2) require signal in TWO independent datasets; (3) null/scramble tests; (4) blind /
  pre-registered analysis.
- Decision: **Abandon the fundamental-discovery framing (HF-006) as a solo deliverable.** Re-aim holoflow at
  a **validated, systematics-robust result or method on free public data that PRESERVES the owner's
  evolve-the-field-across-dimensions/resolution mechanic** — honestly framed as an **on-ramp** that could
  earn scale/collaborators/PhD, NOT the discovery itself. Owner directive: "keep it closest to my original
  'evolve the picture across dimensions' idea."
- Next: a researchAS **target-scoping** sweep (launched 2026-07-06) to find 5–8 mechanic-faithful, $0-T4,
  non-saturated candidate targets on public data, each with honest ceiling + skeptic-defense + pre-registered
  pass/kill lines. Build nothing until a target is locked and pre-registered.
- Links: `landscape.EDCS.md`; HF-003, HF-004, HF-006; (deleted) cosmo-diffusion.

## [HF-008] GO: run the T1 pilot as "the discovery experiment"; pre-registration launched
- Date: 2026-07-06 · Status: in progress
- Context: After the CFES target-scoping (report `landscape.CFES.md`), the owner directed "do the discovery
  experiment." Honest reconciliation recorded: there is no $0-solo experiment that outputs new physics; the
  experiment we run is the T1 pilot (artifact-onset / hallucination-wall on a resolution ladder), which
  directly tests the question that killed the grand hope — "can 'emergent' structure from this class of
  model ever be trusted?" It carries a deliberately-stringent, pre-committed SURPRISE outcome that would
  reopen the discovery question.
- Decision: Proceed. experimentAS launched to produce a rigorous pre-registration (`prereg.T1.md`) with:
  falsifiable H0/H1 + circularity rival; primary metric r(k) + ≥2 corroborating stats (bispectrum/PDF,
  topological); solo null tests (P(k)-matched-noise, scramble, train-on-known-truth); CAMELS-vs-Quijote
  cross-suite robustness as the core systematics defense; blinding; PASS/KILL/SURPRISE decision lines;
  threats-to-validity; and a staged plan (Phase 0 toy-GRF smoke test → 64² reproduction/KILL → 32²→256²
  k*+nulls → Quijote replication), each time-boxed with its own gate. coderAS builds after pre-registration.
- Honesty ceiling (unchanged): realistic success = a validated "trust boundary" for generative cosmic-field
  models (an on-ramp), NOT a discovery; the SURPRISE outcome is a POINTER requiring escalation, never a claim.
- Feasibility anchor: arXiv:2310.06929 (2D diffusion super-res of cosmo fields, T4-feasible). Data: CMD 2D
  DM maps (primary, ~few GB) + Quijote subset (second suite); Uchuu PB-scale = spot-check only.
- Links: `landscape.CFES.md` (target T1); HF-003 firewalls (apophenia/scope); HF-007.
