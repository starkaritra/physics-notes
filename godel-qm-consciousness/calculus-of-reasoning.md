# Idea 2 — The "calculus of reasoning" (and where Gödel bites it)

> **Parked idea, captured for later.** This is the parent idea that the consciousness
> side-quest ([`idea-parking.md`](./idea-parking.md)) branched off from. A holding doc —
> faithful capture + a critical orientation so we resume from the real frontier, not from
> zero. Not yet developed. No production code. **Status: PARKED.**

## The idea, as stated by the owner
> "A formal *calculus of reasoning* — a mechanical system of rules that could carry out
> (or check) reasoning itself — the way arithmetic is a calculus for numbers."

Plainly: the dream of reducing *thinking/inference* to *symbol-pushing by fixed rules*, so a
machine could in principle derive any truth. The catch we surfaced mid-session is that
**Gödel's incompleteness theorem sets a hard ceiling on exactly this dream** — which is why
this idea and the consciousness side-quest are entangled.

## Terms, in plain language (defined on first use)
- **Formal system** — a fixed set of starting statements (*axioms*) plus mechanical
  *rules of inference*; a proof is any finite chain the rules allow. Whether something is an
  axiom or a valid step must be *decidable by algorithm*. [verified: SEP Gödel]
- **Complete** — for every statement, the system proves it *or* proves its negation.
- **Consistent** — the system never proves both a statement and its negation. (An
  inconsistent system proves *everything*, so it is useless.) [verified: SEP Gödel]
- **Decidable / decision procedure** — an algorithm that answers yes/no for every input in
  finitely many steps.

## Prior art you MUST know before developing this (this is *the* central story of 20th-c. logic)
- **Leibniz — `calculus ratiocinator` + `characteristica universalis` (c. 1680s).** The
  original vision: a universal symbolic language plus a "calculus of reasoning" so disputes
  could be settled by saying *"let us calculate."* This is literally Idea 2, 300+ years early.
  [unverified — not opened this session; well-known, treat as background]
- **Hilbert's program (1920s).** David Hilbert wanted to put *all* mathematics on a complete,
  consistent, mechanically-checkable axiomatic footing, and to *prove* it consistent by
  finitary means. The **Entscheidungsproblem** ("decision problem") asked for an algorithm
  deciding validity of any first-order-logic formula — the calculus-of-reasoning dream made
  precise. [verified: SEP Computability; SEP Turing Machine]
- **Gödel 1931 — the defeat.** Any consistent formal system strong enough to do basic
  arithmetic is **incomplete**: there is a true arithmetic statement it cannot prove (the
  *Gödel sentence*). And (2nd theorem) such a system **cannot prove its own consistency**.
  So no single fixed calculus can derive all mathematical truths. [verified: SEP Gödel]
- **Church & Turing 1936 — undecidability.** Independently proved there is **no** algorithm
  that decides validity in first-order logic — the Entscheidungsproblem has no solution.
  Turing did it by inventing the Turing machine; Church via the λ-calculus; the two notions
  turned out equivalent (the **Church–Turing thesis**). [verified: SEP Church-Turing; SEP
  Computability]
- **Automated theorem proving / modern "reasoning systems."** SAT/SMT solvers, resolution
  provers, proof assistants (Coq, Lean, Isabelle) are working *partial* calculi of reasoning —
  they succeed precisely because they stay inside decidable or semi-decidable fragments, and
  they inherit Gödel/undecidability limits at the general level. [unverified — background]
- **Neuro-symbolic AI & LLM "reasoning."** Current systems (chain-of-thought LLMs,
  neuro-symbolic hybrids) *approximate* reasoning statistically rather than via a sound fixed
  calculus. They dodge Gödel by not claiming soundness/completeness — but that means they
  give up the guarantees Idea 2 was originally about. [unverified — background]

## ⭐ The sharpest, possibly-novel seam
Gödel/Turing kill the *strong* form of Idea 2 (**one** fixed, complete, consistent, decidable
calculus of all reasoning). They do **not** kill weaker, more interesting forms:
1. **Open-ended / self-extending calculi.** A system that can *notice* its own Gödel sentence
   and add it as a new axiom, repeatedly (à la Turing's *ordinal logics* / iterated
   reflection). Reasoning as an unbounded *ladder* of systems, not one system. **The live
   question: is human mathematical practice exactly this kind of ladder — and is climbing it
   itself algorithmic or not?** That question is the hinge to the consciousness side-quest.
2. **A calculus that reasons *about* provability** (provability logic, e.g. the modal system
   GL) — capturing the *shape* of Gödelian limits inside a formal calculus. Mature but
   underexploited as an engineering primitive.

**Why it matters here:** `idea-parking.md`'s inversion — "use a non-algorithmic (quantum?)
step to supply what a fixed calculus provably lacks" — is *precisely* an attempt to jump the
ladder in (1) by physical rather than logical means. Idea 2 defines the gap; the side-quest
proposes a (contested) way to fill it. Keep the two docs synchronized.

## Hard questions to resolve before this is a real project
1. **Which form of Idea 2 are we pursuing?** The strong form is *proven impossible*
   (Gödel/Turing). Pretending otherwise is a dead end. Pick an escape route (self-extending
   ladder? bounded fragment? provability logic?) and own its limits.
2. **Soundness vs. usefulness trade-off.** LLM-style reasoners are useful but unsound;
   proof assistants are sound but narrow. Is the goal *guarantees* or *coverage*? You cannot
   have unlimited both — that's the content of the theorems, not an engineering gap.
3. **Is "reasoning" even one thing?** Deduction is what Gödel constrains. Induction,
   abduction, analogy, probabilistic inference are *not* fully captured by "provability in a
   formal system," so incompleteness may not bind them the same way. Be precise about scope.
4. **Does incompleteness *contribute a mechanism* or just a *boundary*?** For the
   consciousness link to be real, Gödel must do more than mark a limit — sharpen from
   metaphor to mechanism (same warning as the side-quest doc).

## Lineage to read when resumed
Leibniz (*characteristica universalis*); Hilbert & Ackermann, *Grundzüge der theoretischen
Logik* (1928, Entscheidungsproblem); Gödel 1931; Church 1936 & Turing 1936; Turing's 1939
*Systems of Logic Based on Ordinals* (ordinal logics / iterated reflection); Boolos,
*The Logic of Provability* (GL); Franzén, *Gödel's Theorem: An Incomplete Guide to its Use and
Abuse* (antidote to overreach). Cross-read `non-computability-map.md` for what "non-algorithmic"
can and cannot mean.

## Status: PARKED. Resume alongside `idea-parking.md` when the side-quest reaches a pause point.

---
### Sources actually opened this session (citation integrity)
- [verified] SEP, *Gödel's Incompleteness Theorems* — https://plato.stanford.edu/entries/goedel-incompleteness/
- [verified] SEP, *The Church–Turing Thesis* — https://plato.stanford.edu/entries/church-turing/
- [verified] SEP, *Computability and Complexity / Turing's analysis* — https://plato.stanford.edu/entries/computability/
- [verified] SEP, *Turing Machines* (Entscheidungsproblem framing) — https://plato.stanford.edu/entries/turing-machine/
- [unverified] Leibniz *calculus ratiocinator*; ATP tools; neuro-symbolic/LLM reasoning — cited as background, **not opened this session**; verify before any load-bearing claim.
