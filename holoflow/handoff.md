# holoflow — Handoff

> **Status:** framing locked by a discussAS review (2026-07-06). **Nothing built.** This is **Track B**, the
> speculative theory arm, parallel to **Track A** (`C:\Code\Physics\cosmo-diffusion`, the empirical spine).
> Read `README.md` (design + firewalls) and `decisions.md` (HF-001..005) top to bottom.
> **Owner:** Aritra Das · **Created:** 2026-07-06 · **Root:** `C:\Code\Physics\holoflow\`

---

## 1. One-liner

Test — cheaply, falsifiably, and without fooling ourselves — whether a generative/flow model's
coarse-graining **depth is quantitatively a physical scale** (an RG / holographic "extra dimension"), and
whether its **physics-grounded learned dynamics re-derive known governing equations** of cosmic structure
formation. Holography/AdS-CFT is a **scaffold**, not a claim.

## 2. How we got here (the fork)

A discussion that started as "diffusion on the universe" split into two projects:
- **Track A (`cosmo-diffusion`)** — empirical, buildable now: a multi-tracer generative model + ΛCDM
  null-model/anomaly detector with a calibrated abstain gate. Ships a real, honest result.
- **Track B (this repo)** — theoretical/speculative: the depth↔scale / RG↔holography idea. High-risk,
  crank-prone, mostly a reading+theory program with exactly two $0 footholds.

Owner directive: **"do both, spawn B as a parallel arm in a different folder."**

## 3. The firewalls (why this is science, not numerology) — HF-003

1. **Apophenia (E10):** pre-commit targets; **rediscover known physics first**; beat a pre-registered null;
   generation ≠ discovery.
2. **AdS ≠ our universe (E11):** we live in a de Sitter-like (accelerating) universe; the developed duality
   is anti-de Sitter; dS/CFT is unsettled. Holography = analogy only, never a DE/DM mechanism claim.
3. **Scope (E12):** the only $0 falsifiable deliverables are the two probes in §5.

## 4. What's real vs. what's overclaim

- **Real frontier `[believed, unverified]`:** diffusion/coarse-graining ↔ RG flow; RG scale ↔ holographic
  radial dimension; MERA ↔ emergent AdS geometry; deep-learning ↔ holography (Mehta–Schwab, Bény, Hashimoto,
  Swingle, Van Raamsdonk). **Must be verified by a researchAS sweep (HF-004) before any claim.**
- **Overclaim (rejected):** "prove holography", "unify GR/AdS-CFT/DE-DM", "a neural net discovers dark
  matter/energy." Not our project.

## 5. The two $0 footholds (the only buildable experiments) — depend on a Track-A model

1. **"Is depth a scale?"** — does the coarse-graining step map quantitatively to a physical scale/redshift
   (known RG/scaling behavior)? Falsifiable.
2. **"Rediscover the equations."** — symbolic regression on the PINN-grounded learned dynamics: does it
   recover the *known* growth/Poisson equations? Falsifiable. Only then is a residual worth (skeptical)
   attention.

## 6. Suggested method stack (HF-005) — NOT vanilla diffusion

Neural ODE / continuous normalizing flow (the evolution operator) · PINN soft-constraints (the "grounding
laws": Poisson, linear growth, continuity) · symbolic regression (PySR/AI-Feynman, equation recovery) ·
stochastic interpolants / Schrödinger bridges (IC→z=0 transport) · MERA (if structural). Revisit after the
sweep.

## 7. Risk & assumption ledger

| ID | Risk / assumption | Basis | L | I | 1-way? | Cheapest test | Status |
|----|-------------------|-------|---|---|--------|---------------|--------|
| E10 | Apophenia — "emergent pattern" is overfit/noise | [known] | H | H | no | Pre-commit target; rediscover-known-first; null-beat | policy set (HF-003) |
| E11 | AdS/CFT ↔ dark energy (dS) is an open hard problem | [known] | H | H | yes | Holography = scaffold only | policy set (HF-003) |
| E12 | No $0 falsifiable deliverable in the grand vision | [known] | M | H | no | Scope to the two §5 probes | policy set (HF-003) |
| E13 | Depends on a Track-A model that doesn't exist yet | [known] | H | M | no | Build Track A first | open |
| E14 | Prior-art unverified; the depth↔RG↔holography links may be misremembered/taken | [believed] | M | M | no | researchAS sweep (HF-004) | open |
| E15 | Method mismatch (vanilla diffusion wrong tool) | [believed] | M | M | no | Neural-ODE/PINN stack (HF-005) | policy set |

## 8. Pickup checklist (for future-me / researchAS / experimentAS / coderAS)

1. Re-read `README.md` + `decisions.md` + this handoff. Internalize the firewalls (§3) — they are the point.
2. **Do NOT start here until Track A has a trained model** (E13). B probes A's internals.
3. **researchAS:** run the HF-004 prior-art sweep; verify every citation; report which of the two footholds
   is genuinely open vs. already done.
4. **experimentAS:** turn foothold #2 ("rediscover the equations") into a pre-registered plan — the falsifiable
   test is "does symbolic regression recover the KNOWN growth equation from the learned dynamics?" with the
   null-beating bar pre-committed.
5. Keep speculation quarantined here; keep Track A's repo honest and shippable.

## 9. Verbatim owner intent (so nuance isn't lost)

- "we know the estimated evolution from cmbr to current state. let's explore a way to add dimensionality in
  steps (+1 increments) to see if there's any emergent relation/pattern/equation with the diffusion model
  idea (doesn't exactly have to be diffusion could be something similar/modified, suggest). this could help
  draw relations or uncover deep seated similarities b/w gr, ads-cft, de/dm. these evolutions can be given
  the physics we know as the bounding/grounding laws. then if in higher dimension they are acting on the
  adherence of some other emergent eqns that could be observed/discovered."
- "do both, spawn B as a parallel arm in a different folder."
