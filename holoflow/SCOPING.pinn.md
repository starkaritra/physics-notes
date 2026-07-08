# Scoping — PINN + Symbolic-Regression Equation-Recovery Lane (Foothold #2 method spike)

> **What this is:** a **scoping doc** (tools, data, tractability, gates) for holoflow's second $0
> foothold — README §5 Foothold #2, *"Rediscover the equations."* It is **not** a pre-registration
> and **not** a build order. It decides whether the lane is worth a pre-registration at all.
> **Method spike:** encode known cosmology equations (Poisson, linear growth, continuity) as **soft
> constraints** in a physics-informed neural network (**PINN**), then run **symbolic regression**
> (PySR / AI-Feynman) on the *learned dynamics*, and ask the one falsifiable question that gates
> everything: **does symbolic regression recover the KNOWN growth equation before any residual is
> trusted?**
> **Read first:** `README.md` §3–5, `decisions.md` HF-003/005/007, and `landscape.EDCS.md` §3 (the
> HIGH-confidence finding that equation discovery reliably *re-derives known* laws but has **never**
> produced new fundamental physics). Sibling: `prereg.T2.md` (Foothold #1).
> **Date:** 2026-07-08. **Owner:** Applied Scientist, $0 solo, free single-GPU (Colab/Kaggle T4).

---

## 0. Bottom line first

**This lane is BUILDABLE and cheap, but its honest ceiling is a VALIDATION result: "our pipeline
recovers the known linear-growth equation from a learned field-dynamics." That is the *gate*, not
the prize. Any 'new residual term' is — per EDCS §3, HIGH confidence — overwhelmingly likely to be
systematics, and no $0 method can separate new physics from systematics. So the lane is worth a
pre-registration ONLY as a rediscover-known-first instrument; it is NOT a discovery engine.**

- **GO-for-prereg IF** the Phase-0 rediscover-known gate passes cleanly (SR recovers
  `δ̈ + 2Hδ̇ − 4πGρ̄δ = 0` with correct coefficients from a learned dynamics on data where that
  equation is the truth). `[believed → testable]`
- **DROP IF** the pipeline cannot even recover the known equation on synthetic linear-growth data
  (then it certainly cannot be trusted on anything harder), OR if the recovery is so trivial that it
  demonstrates nothing (the linear growth ODE is linear and known — SR may recover it near-trivially,
  which EDCS §3 flags). `[known risk]`
- **Firewall status:** this lane is the **literal embodiment of the E10 apophenia firewall's
  "rediscover-known-first" rule.** It exists to *prove the method can find real structure* before any
  "emergent" claim is entertained. It touches E11 not at all (no holography), and stays inside E12
  (it is one of the two sanctioned $0 footholds).

---

## 1. The lane, in plain language

1. **Learn a dynamics.** Fit a model of how the density field `δ(x, t)` evolves — either forward in
   cosmic time (a neural ODE / continuous normalizing flow) or as a coarse-graining flow — with the
   **known physics injected as soft constraints** (PINN-style): the network is penalized when its
   output violates Poisson's equation, the continuity equation, or the linear-growth relation.
2. **Read out the learned law.** Extract the model's effective *drift* / governing operator (what
   equation the trained network is *actually* obeying), sampled as clean numeric arrays.
3. **Symbolic regression.** Feed those arrays to PySR or AI-Feynman and ask: **what closed-form
   equation did the model learn?**
4. **The falsifiable gate.** If SR returns the **known** growth equation (right form, right
   coefficients within error) → the instrument works. **Only then** is a *leftover residual* term
   even looked at — and even then it is presumed systematics until proven otherwise (EDCS §3).

**Why PINN, not vanilla diffusion (HF-005):** the task is to *learn a dynamics and read its
equation*, not to sample pretty maps. PINNs are the literal "give the known physics as
grounding/bounding laws" tool the owner asked for; symbolic regression is the "did it recover known
physics?" test. `[known]`

---

## 2. The physics we inject and try to recover (concrete, frozen list)

All three are **known, textbook** cosmological relations — that is the point (rediscover-known-first):

| Equation | Form | Role in the spike |
|---|---|---|
| **Linear growth ODE** | `δ̈ + 2H(t) δ̇ − 4πG ρ̄(t) δ = 0` (sub-horizon, matter era) | **The primary recovery target.** SR must return this from the learned dynamics. Linear & known → recovery should be *achievable*; the risk is it is *too easy* (§4). |
| **Continuity equation** | `∂δ/∂t + (1/a)∇·[(1+δ) v] = 0` | Soft constraint (mass conservation) + secondary recovery check on the velocity–density coupling. |
| **Poisson equation** | `∇²Φ = 4πG a² ρ̄ δ` | Soft constraint linking the potential to density; SR check that the learned `Φ↔δ` relation is the known one. |

**Ladder of difficulty (frozen order):** (a) pure **linear growth** on a Gaussian field (analytic
truth, the known-answer gate) → (b) **Zel'dovich / mildly non-linear** regime (recovery should
degrade gracefully, in a known way) → (c) **fully non-linear N-body** (recovery *expected to fail
cleanly*; any surviving "extra term" is the systematics-vs-physics wall EDCS §3 says no $0 method
crosses). **We do not climb a rung until the previous rung's known-answer gate passes.**

---

## 3. Tools (all $0 / T4-feasible, verified this session)

| Tool | What it does | Status |
|---|---|---|
| **PINN** (Raissi, Perdikaris, Karniadakis) | Soft-constraint physics penalties inside a NN — the "grounding laws" mechanism. | `[verified]` arXiv:1711.10561 (*Physics Informed Deep Learning, Part I*). CPU/T4-fine for these small 1D/2D problems. |
| **PySR / SymbolicRegression.jl** (Cranmer) | The practical symbolic-regression workhorse; recovers closed-form equations from numeric arrays. | `[verified]` arXiv:2305.01582. "Runs fine on a T4" (EDCS §3). **Primary SR tool.** |
| **AI-Feynman** (Udrescu & Tegmark) | Physics-inspired SR; recovers 100/100 Feynman equations in its benchmark. | `[verified]` arXiv:1905.11481. Secondary cross-check SR tool. |
| **SINDy** (Brunton, Proctor, Kutz) | Sparse regression for governing ODEs/PDEs directly from trajectories. | `[verified]` arXiv:1509.03580. Cheapest baseline — try FIRST on the learned drift before the full PINN loop. |
| **Data: CMD 2D fields** | Dark-matter density maps, thousands of universes. | `[verified]` arXiv:2109.10915 (single-field subset ~few GB). |
| **Data: Quijote** | Independent second suite (different N-body code). | `[verified]` arXiv:1909.05273. |

**Precedent that this recovers KNOWN laws (and the ceiling warning):** Lemos et al. rediscovered
Newtonian gravity from solar-system trajectories `[verified]` arXiv:2202.02306; Cranmer et al.
extracted a halo-concentration formula from a DM-simulation GNN `[verified]` arXiv:2006.11287 —
read honestly, **a new empirical fitting relation, not a new law of nature** (EDCS §3). These bound
the realistic ceiling: **rediscovery works; new fundamental physics has never come out of this.**

---

## 4. Tractability & the two ways this dies

**Tractability: GOOD.** The primary target is a **1D-in-time linear ODE** with 2D fields as data —
tiny by ML standards. PINNs for this class train in **minutes–hours on a T4**; SINDy/PySR on the
extracted drift run on **CPU in minutes**. No large model, no 3D N-body needed for the gate. The
CMD/Quijote subsets are a few GB. **This is among the cheapest experiments in the whole project.**

**Death #1 — the trivial-recovery trap (E10).** The linear growth ODE is *linear and known*; SINDy/
PySR may recover it **near-trivially** given `δ(t)` at large scales (EDCS §3 says exactly this).
Then the spike "succeeds" but proves nothing — a recovered known equation from data engineered to
contain it is not evidence the method can find *unknown* structure. **Guard:** the gate must be a
*genuine* recovery from the **learned model's drift** (not from the training data directly), and we
pre-register a **negative control** (train on data where a *modified* growth coefficient was
injected — SR must recover the *modified* coefficient, proving it reads the model, not a memorized
textbook value).

**Death #2 — the systematics-vs-physics wall (EDCS §3, the fatal one for any discovery hope).** On
the non-linear rung, *any* residual term SR reports is far more likely to be discretization error,
known mode-coupling / baryonic physics, or a simulation artifact than new physics — and **no $0
method separates these.** **Guard:** a residual is *never* a claim; it must survive cross-validation
across **independent** simulations *and* resolution/baryon ablations *and* a P(k)-matched null before
it is even called "unexplained," and even then it is a **pointer**, not physics (E10 + the EDCS §5
new-physics gate that "realistically never opens on sim data").

---

## 5. The rediscover-known-first GATE (the whole point of the lane)

This lane **is** the operationalization of the E10 firewall. Pre-committed gate, in order:

1. **Phase 0 — known-answer recovery (CPU, ~days).** Generate synthetic linear-growth data (analytic
   truth). Train the PINN; extract the drift; run SINDy → PySR → AI-Feynman.
   - **PASS gate:** all three (or ≥2 of three) recover `δ̈ + 2Hδ̇ − 4πGρ̄δ = 0` with coefficients
     within a pre-set error band, **and** the modified-coefficient negative control recovers the
     *modified* value (proves it reads the model, not the textbook). **If this fails, the lane is
     DROPPED — the instrument cannot be trusted.**
2. **Phase 1 — mildly non-linear (Zel'dovich) rung.** Recovery must degrade in a *known, predicted*
   way (Zel'dovich corrections appear where theory says). No surprises expected; surprises here are
   bugs until proven otherwise.
3. **Phase 2 — non-linear N-body rung (the wall).** Recovery expected to fail cleanly. **Any residual
   is presumed systematics** and must clear the Death-#2 guard (cross-sim + ablation + null) before
   the word "unexplained" is used — and even then it is a **pointer for escalation, never a claim**
   (E10; EDCS §5).

**Cross-suite requirement (systematics defense, shared with T2/T1):** any recovered relation claimed
beyond the known must reproduce on **both** CMD and Quijote (independent N-body codes). A term that
appears in one suite only is a code artifact, full stop.

---

## 6. Firewalls in this lane

- **E10 — Apophenia.** This lane is the firewall *made concrete*: it forbids trusting any "emergent"
  term until the pipeline has *first* re-derived a law we already know, and it pre-registers the
  negative control (modified-coefficient) and the residual guard. Rediscover-known-first is not a
  step here — it **is** the deliverable. `[known]`
- **E11 — AdS ≠ our universe.** Not touched. This lane makes **no holography claim** and no
  dS/AdS/DE/DM claim. It is pure equation recovery. `[known]`
- **E12 — Scope.** In-scope: this is README §5 Foothold #2, one of the only two sanctioned $0
  deliverables. `[known]`
- **E13 — Dependency.** Lighter than T2: the PINN *is* the small purpose-built model (per HF-006),
  built inside this lane; no external Track-A model required. `[known]`

---

## 7. Verdict & recommendation

**Recommendation: WORTH a pre-registration — but ONLY as a rediscover-known-first *validation
instrument*, with the Phase-0 known-answer gate as the go/no-go.** Its honest ceiling (per EDCS §3,
HIGH confidence) is a **methods/validation result** — "we can recover the known growth equation from
a learned, physics-grounded dynamics, and here is the negative control proving the recovery is real"
— which is a legitimate on-ramp and a genuinely useful firewall demonstration. It is **not** a
discovery engine, and the scoping is explicit that the non-linear "residual → new physics" rung will,
realistically, never open on $0 sim data.

**Sequencing:** this lane pairs naturally *after* `prereg.T2.md` (Foothold #1: is depth a scale?) —
T2 establishes the depth/dynamics is well-behaved; this lane then asks whether that dynamics'
*equation* is the known one. If the owner wants the cheapest possible first result, **Phase 0 of this
lane (CPU-only known-answer recovery) is arguably the single cheapest experiment in holoflow** and
could run as a smoke test before committing GPU to T2.

**Next action:** if GO, promote this scoping to a full `prereg.PINN.md` mirroring `prereg.T1/T2.md`
(explicit H0/H1, the negative control, the residual guard, PASS/KILL/SURPRISE, staged gates). Build
nothing until that pre-registration is signed off.

**Confidence:** HIGH that the lane is $0/T4-tractable; HIGH that its ceiling is validation not
discovery (EDCS §3); MEDIUM on whether the linear-growth recovery is informative-vs-trivial — which
is exactly what the Phase-0 gate + negative control are designed to resolve *before* any further
spend.

---

## 8. Verified bibliography (every ID opened via export.arxiv.org/api this session, 2026-07-08)

- `[verified]` arXiv:1711.10561 — Raissi, Perdikaris, Karniadakis, *Physics Informed Deep Learning (Part I)* (2017) — PINN soft-constraint method.
- `[verified]` arXiv:2305.01582 — Cranmer, *Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl* (2023) — primary SR tool.
- `[verified]` arXiv:1905.11481 — Udrescu & Tegmark, *AI Feynman* (2019/2020) — physics-inspired SR (100/100 Feynman eqns).
- `[verified]` arXiv:1509.03580 — Brunton, Proctor, Kutz, *SINDy: sparse identification of nonlinear dynamics* (2015/2016) — cheapest baseline.
- `[verified]` arXiv:2202.02306 — Lemos, Jeffrey, Cranmer, Ho, Battaglia, *Rediscovering orbital mechanics with ML* (2022) — recovers Newtonian gravity (rediscovery precedent).
- `[verified]` arXiv:2006.11287 — Cranmer et al., *Discovering Symbolic Models from Deep Learning with Inductive Biases* (2020) — halo-concentration formula (new *empirical* relation, not a new law — the ceiling warning).
- `[verified]` arXiv:2109.10915 — Villaescusa-Navarro et al., *The CAMELS Multifield Dataset* (2021) — primary data (few-GB subset).
- `[verified]` arXiv:1909.05273 — Villaescusa-Navarro et al., *The Quijote simulations* (2019) — independent second suite.

> **Citation integrity (hard rule, README §2 / HF-004):** every ID above was opened this session;
> ID → title → authors confirmed. None came from an unverified web suggestion. The EDCS §3 findings
> on equation-discovery ceilings are relied on as an already-verified sibling result (`[verified, EDCS]`)
> and should be re-confirmed before any external publication claim.
