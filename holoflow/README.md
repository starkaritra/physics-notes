# holoflow — design doc *(provisional codename)*

> **What this is:** a **speculative theory-and-computation research arm**, spun off in parallel with the
> empirical project `cosmo-diffusion` (Track A). It explores one real, dangerous idea: **the "depth" axis of
> a generative model (the step-by-step coarse-graining from noise to structure) may behave like a physical
> *scale* — an extra dimension — echoing the renormalization group (RG) and holography (AdS/CFT).**
>
> **What this is NOT:** an attempt to "prove holography", "unify gravity", or "discover dark matter/energy
> from a neural net." Those are decades-long, many-physicist programs and mostly unsettled. Read §3 (the
> firewalls) before doing anything — they are the reason this arm is science and not numerology.
>
> **Status:** framing locked (discussAS review, 2026-07-06). Nothing built. **Dependency:** the only
> $0-honest experiments here run on a *trained model from Track A* — so Track A comes first.
> **Owner:** Aritra Das · **Root:** `C:\Code\Physics\holoflow\` · **Spine (Track A):**
> `C:\Code\Physics\cosmo-diffusion\`.

---

## 0. Plain-language motivation

When a generative model turns noise into a structured universe, it does so in *steps* — first the big,
smooth features, then finer and finer detail. Physicists have a name for "throw away fine detail, keep the
coarse picture": the **renormalization group (RG)**. And in a famous idea called **holography / AdS/CFT**,
a *gravity* theory living in one extra spatial dimension is exactly equivalent to a *non-gravity* theory on
its boundary — with the extra dimension playing the role of *scale* (zoomed-in near the boundary,
zoomed-out deep in the bulk).

Stack those three together and a tantalizing question appears:

> **Is the generative model's "denoising depth" secretly a physical scale — an emergent extra dimension —
> the way the holographic bulk coordinate is?** And if we *ground* the model in the physics we already know
> (as constraints), does its learned dynamics *re-derive* known laws — and, only speculatively, hint at
> relations we don't yet have?

The intuition is real and touches an active frontier (see §2). It is also a magnet for self-delusion. This
document exists to let us chase it *without lying to ourselves*.

---

## 1. North star (the only durable directive)

> Test, cheaply and falsifiably, whether (a) a physics-grounded generative/flow model's coarse-graining
> trajectory corresponds **quantitatively** to a physical scale (an RG/holographic "extra dimension"), and
> (b) whether its learned dynamics **re-derive known governing equations** of cosmic structure formation.
> Use RG/holography strictly as a **scaffold and source of testable analogies**, never as a claim to prove.
> Ground every step in known physics; pre-commit every target; beat a null before calling anything a
> pattern.

---

## 2. What's genuinely real here (so we know we're not crazy)

A real research frontier connects these ideas (citations to be **verified by a researchAS sweep** before we
rely on any of them — see decisions HF-004; earlier web sweeps in this project produced fabricated
citations, so nothing goes in a claim unverified):

- **Diffusion / coarse-graining ↔ RG flow.** Adding noise / blurring integrates out fine detail — exactly
  what RG does. `[known, conceptual]`
- **RG scale ↔ holographic radial dimension.** In AdS/CFT the extra bulk coordinate is read as the boundary
  theory's energy/resolution scale ("holographic RG"). `[believed]`
- **Tensor networks (MERA) ↔ emergent geometry.** MERA's coarse-graining depth has been argued to realize a
  discrete anti-de Sitter geometry; "entanglement builds geometry" (Swingle; Van Raamsdonk). `[believed]`
- **Deep learning ↔ holography / RG.** A line of work links neural-network depth to RG and to AdS/CFT
  (Mehta–Schwab; Bény; Hashimoto "deep learning and AdS/CFT"; recent "diffusion = RG"). `[believed]`

**Verdict:** the *analogy* is real and worth a bounded computational probe. The *grand unification* is not
our project.

---

## 3. The firewalls (read before doing anything)

These are non-negotiable. They are what separate this arm from crackpottery.

### 3.1 The apophenia firewall (E10)
"Add dimensions and look for emergent equations/patterns" is the classic route to fake discovery — in high
dimensions you can *always* fit *some* pattern. Therefore:
- **Pre-commit the target** before looking at outputs. No post-hoc "look what emerged!"
- **Rediscover-known-first.** The method must first recover a law we *already know* (e.g. the linear-growth
  equation, the Poisson equation) from the learned dynamics. If it can't recover known physics, any "new"
  pattern is noise.
- **Beat a null.** Any claimed emergent relation must outperform a random/overfit null model on held-out
  data, with the comparison pre-registered.
- A generative model **fits a distribution**; it does not, by itself, "discover GR."

### 3.2 The AdS ≠ our universe firewall (E11)
The developed holographic duality is for **anti-de Sitter (AdS)** space (negative curvature). Our
dark-energy universe is **de Sitter-like (dS)** (accelerating; positive Λ). **dS/CFT is unsettled and
controversial.** So "use AdS/CFT to explain dark energy" is a *famous open hard problem*, not a modeling
choice. Holography here is a **scaffold/analogy only** — never asserted as a mechanism for DE/DM.

### 3.3 The scope firewall (E12)
The grand vision has **no $0 falsifiable deliverable**. The *only* honest $0 footholds are the two scoped
probes in §5. Everything else is parking-lot reading, not a build.

---

## 4. Suggested methods (diffusion is not the best fit for *this*)

The owner asked for alternatives — "doesn't have to be diffusion." For *learning a dynamics and probing its
structure*, better tools than vanilla diffusion:

- **Neural ODE / continuous normalizing flow** — learns a continuous, invertible *evolution operator*
  (initial field → today), whose "time" is a natural candidate for the scale/extra-dimension axis.
- **Physics-Informed Neural Networks (PINNs)** — the literal implementation of "give the known physics as
  bounding/grounding laws": encode Poisson / linear-growth / continuity equations as soft constraints.
- **Symbolic regression (PySR, AI-Feynman)** — extract closed-form equations from the learned dynamics;
  the falsifiable test of "did it recover known physics?"
- **Stochastic interpolants / Schrödinger bridges** — principled transport between the near-Gaussian
  initial field and the z=0 field (the "CMB → now" map).
- **Tensor networks (MERA)** — the concrete discrete-holography connection, if we go structural.

---

## 5. The two $0 footholds (the only buildable experiments)

Both **depend on a trained Track-A model** (or a small purpose-built flow):

1. **"Is depth a scale?"** Take the model's coarse-graining trajectory and test whether its steps map
   **quantitatively** onto a physical scale — e.g. does denoising-step ↔ the scale/redshift at which that
   structure went nonlinear, reproducing known RG/scaling behavior? Falsifiable: the mapping either matches
   known scaling or it doesn't.
2. **"Rediscover the equations."** Run symbolic regression on the learned (PINN-grounded) dynamics and check
   whether it recovers the *known* governing equations of structure growth. Falsifiable: it recovers them or
   it doesn't. Only if it cleanly recovers known physics is a *residual* term worth a (heavily skeptical)
   second look.

**Discovery ladder (shared with Track A):** Tier-1 = rediscover known physics (proof the method finds real
structure). Tier-2 = a pre-registered, null-beating residual. Tier-3 (real new physics) is out of $0 reach
and would demand extraordinary evidence.

---

## 6. Relationship to Track A (`cosmo-diffusion`)

Track A is the **empirical spine**: a multi-tracer generative model + ΛCDM null/anomaly detector, buildable
now. **Track B (this repo) runs on A's trained model** — you cannot probe "is the depth a scale?" without a
model whose depth you can inspect. So: **A first; B is the research-arm A earns.** Kept in separate folders
so B's speculation can never contaminate A's honest, shippable result.

See `handoff.md` for pickup state and `decisions.md` for the decision log.
