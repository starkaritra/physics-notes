# Landscape map — what "non-computable / non-algorithmic" actually means

> **Parked orientation doc.** The consciousness side-quest ([`idea-parking.md`](./idea-parking.md))
> and Idea 2 ([`calculus-of-reasoning.md`](./calculus-of-reasoning.md)) both hinge on one
> load-bearing phrase: *"non-algorithmic / non-computable."* This map pins down what that can
> and cannot mean, so we don't equivocate. Critical, honest about what's contested.
> **Status: PARKED.**

## Bottom line first
- **"Non-computable" has a precise technical meaning** — a function no Turing machine can
  compute. Such functions provably exist and vastly outnumber the computable ones.
- **Quantum computing is NOT non-computable.** A quantum computer computes only Turing-
  computable functions; it may be *faster*, not *more powerful* in computability terms. This
  is the single most common confusion in this whole area — see `idea-parking.md` Q2.
- **Genuine physical non-computability (Penrose-style objective collapse, or hypercomputation)
  is speculative and contested**, not established physics. Routes that are *real math* (oracle
  machines, Turing degrees) exist only as abstractions; routes that would be *real physics*
  are unproven.

## Terms, in plain language (defined on first use)
- **Algorithm / effective method** — a finite, exact recipe that needs *no insight or
  ingenuity* and finishes in finitely many steps. [verified: SEP Church-Turing]
- **Turing machine (TM)** — the standard formal model of "algorithm": a finite rule table
  reading/writing symbols on a tape. [verified: SEP Turing Machine]
- **Computable function** — one a TM can produce values for. **Non-computable** — one no TM
  can. Example: the *halting problem* (deciding whether an arbitrary program stops).
- **Church–Turing thesis (CTT)** — the claim that "effectively calculable" = "computable by a
  Turing machine." Widely accepted; it's a thesis about the informal↔formal match, not a
  provable theorem. [verified: SEP Church-Turing]

## Why non-computable functions certainly exist (this part is not controversial)
There are only **countably many** Turing machines (you can list all instruction sets), but
**uncountably many** functions on the natural numbers. So *most* functions are not TM-
computable — computers can compute only a tiny sliver of all functions. [verified: SEP
Computation in Physical Systems]. The halting problem is a concrete named example
(Turing 1936). None of this requires quantum mechanics or minds.

## The crucial fork: two very different "beyond Turing" claims
| | **Quantum computing (BQP)** | **Genuine non-computability** |
|---|---|---|
| What it is | Speedups via superposition/interference | Computing an actually non-TM-computable function |
| Power in *computability* terms | **Same as a TM** — decides exactly the same functions | Strictly beyond any TM |
| Status | Real, engineered, standard physics | Speculative / contested |
| Relevance to Gödel/Penrose | **Irrelevant** to the non-algorithmic step | The *only* thing that could supply it |

**Takeaway for the side-quest:** if "quantum mechanics" in the owner's idea means quantum
*computing*, it gives **zero** non-algorithmic power and the Gödel link breaks. It must mean
*non-computable physics* (objective collapse), which is exactly the unproven part.

## Route A — Lucas–Penrose ("minds are non-algorithmic")
- **Lucas 1961, "Minds, Machines and Gödel."** Argues: for any machine = consistent formal
  system doing arithmetic, there's a Gödel sentence the machine can't prove but *"we, standing
  outside the system, can see to be true"*; therefore mind ≠ machine. [verified — full text
  read this session]
- **Penrose (*Emperor's New Mind* 1989; *Shadows of the Mind* 1994).** Sharpens Lucas and
  adds physics: the non-algorithmic step must come from **objective reduction** — a proposed
  *quantum-gravitational collapse of the wavefunction* that is genuinely non-computable.
  [unverified — books not opened this session; summarized from the parent doc + SEP references.
  Verify before load-bearing use.]

## Route A's standard rebuttal (why logicians mostly reject it)
The Gödelian anti-mechanism argument is *widely disputed*; SEP explicitly lists "anti-
mechanism" among the **contested/overreaching** applications of the theorems. [verified: SEP
Gödel]. The core gaps:
1. **The consistency-knowledge gap.** "We can see the Gödel sentence is true" *assumes the
   system is consistent*. But by Gödel's **second** theorem a system can't prove its own
   consistency — and neither, arguably, can we prove ours. If the human "system" is
   inconsistent or can't verify its own consistency, the whole "we see what the machine
   can't" step collapses. [verified: SEP Gödel, 2nd theorem]
2. **"We can see it too"** — a machine *told* the system's specification can equally output
   the Gödel sentence for *that* system. What no system does is prove its *own* Gödel sentence;
   humans have the same blind spot about themselves. The asymmetry Lucas needs isn't there.
3. **Idealization.** The argument compares an *idealized* infallible human to a *fixed* machine;
   real humans make errors, i.e., are not sound consistent formal systems.

## Route B — Oracle machines & Turing degrees (real math, not physics)
- **Oracle machine** — a TM given a magic "oracle" that instantly answers membership in some
  fixed (possibly non-computable) set, e.g. the halting set. Turing introduced these in 1939.
- **Turing degrees** — a hierarchy measuring *how* non-computable a problem is (the halting
  problem sits at degree **0′**, and there's an endless tower above). [background — grounded in
  SEP Computability, which I opened]
- **Reality check:** these are *mathematical abstractions*. An oracle is *assumed*, not built.
  They tell us the *structure* of the non-computable, not that any physical device realizes it.

## Route C — Hypercomputation (contested)
Proposals for physical devices that would compute the non-computable: accelerating/"Zeno"
machines (infinitely many steps in finite time), certain relativistic spacetime constructions,
real-valued analog machines, etc.
- **Why contested:** each smuggles in a physically dubious idealization (unbounded precision,
  infinite energy/time, exotic spacetimes). No hypercomputer has been built or shown physically
  realizable, and CTT for *physical* systems remains the mainstream default. [grounded in SEP
  Computation in Physical Systems, which discusses the physical-CTT and mapping problems]
- **Verdict:** interesting mathematics; **not** established physics. Treat any "quantum gives
  hypercomputation" claim as an open research conjecture, not a premise.

## Honest verdict: which routes are real vs. speculative
- **Real (as mathematics):** non-computable functions exist; oracle machines and Turing degrees
  are rigorous. But nothing here says a *physical device* can access them.
- **Real (as physics):** quantum computing — but it is Turing-computable, so it does *not* help.
- **Speculative / contested:** Penrose objective collapse, physical hypercomputation, and the
  Lucas–Penrose "minds are non-algorithmic" inference. These are exactly the load-bearing
  pieces the side-quest depends on — so the side-quest's boldest claim rests on the least
  settled ground. Proceed as a research question, not a result.

## Lineage to read when resumed
Turing 1936 (computability, halting) & 1939 (oracles/ordinal logics); Lucas 1961; Penrose,
*Shadows of the Mind* (1994); the logicians' rebuttals (Putnam, Feferman, Chalmers's
commentary; Franzén's *Use and Abuse*); SEP entries below; on physical CTT, Copeland &
Piccinini on hypercomputation.

## Status: PARKED. This map exists to keep `idea-parking.md` and `calculus-of-reasoning.md` honest.

---
### Sources actually opened this session (citation integrity)
- [verified] SEP, *Gödel's Incompleteness Theorems* (incl. anti-mechanism as contested) — https://plato.stanford.edu/entries/goedel-incompleteness/
- [verified] SEP, *The Church–Turing Thesis* — https://plato.stanford.edu/entries/church-turing/
- [verified] SEP, *Computation in Physical Systems* (countable TMs vs uncountable functions; physical CTT) — https://plato.stanford.edu/entries/computation-physicalsystems/
- [verified] SEP, *Turing Machines* — https://plato.stanford.edu/entries/turing-machine/
- [verified] SEP, *Computability and Complexity* — https://plato.stanford.edu/entries/computability/
- [verified] J.R. Lucas, *Minds, Machines and Gödel* (1961), full text — http://users.ox.ac.uk/~jrlucas/Godel/mmg.html (read via web.archive.org snapshot 2019-12-20)
- [unverified] Penrose, *The Emperor's New Mind* (1989) & *Shadows of the Mind* (1994) — **not opened this session**; summarized via parent doc/SEP. Verify before load-bearing use.
