# Lane: Loop Quantum Gravity / spin-foam amplitude NUMERICS

> Scoped **computational** sub-problem inside the LQG/spin-foam program of `../landscape.QGR.md` (§2 LQG row, §4 first row).
> Structure mirrors `../../Black Hole/induction/holographic-complexity/SCOPING.md`.
> Prior-art anchors arXiv-verified this session (2026-07-08). Honesty tags follow `../landscape.QGR.md`:
> `[verified]` = I opened the source; `[established]` = textbook/very-widely-known; `[unverified]` = plausible lead, not opened.

## One-line idea
Use the **public `sl2cfoam-next` library** to compute **EPRL spin-foam amplitudes** for a **specific, well-posed
configuration** (a single vertex, a small 2-complex, or a boundary state deep in the semiclassical regime) and produce
**one checkable numerical result**: reproduce a known asymptotic, map a parameter dependence, or probe a controlled
edge of the **"flatness problem."** Deliverable is a **reproducible computation + note**, doable solo on a workstation.
**Not** "prove spin foams have the right continuum limit."

## What spin foams are (plain language, then the guts)
- **Plain:** Loop Quantum Gravity says space is **granular** — areas and volumes come in discrete lumps
  (spin-network states). A **spin foam** is the "history" of a spin network — a **sum-over-geometries path integral**
  for quantum spacetime. The **EPRL model** (Engle–Pereira–Rovelli–Livine) assigns a complex **amplitude** to each
  such discrete history; observables come from summing these amplitudes. `[established]`
- **The key credential test (semiclassical limit):** in the limit of **large spins** (large quantum areas), a single
  **4-simplex** EPRL amplitude must reproduce the **Regge action** — the discrete version of the Einstein–Hilbert
  action of General Relativity. If it didn't, the model wouldn't look like gravity when zoomed out. This was shown by
  **Barrett, Dowdall, Fairbairn, Gomes, Hellmann, "Asymptotic analysis of the EPRL four-simplex amplitude,"
  arXiv:0902.1170**, J. Math. Phys. 50, 112504 (2009): for a boundary state representing a **non-degenerate
  4-simplex geometry**, the large-spin asymptotics contain the **Regge action**, given a canonical phase choice for
  the boundary state. `[verified]`
- **The engine (why solo work is now possible):** computing Lorentzian EPRL amplitudes used to be brutally expensive.
  **Gozzini, "A high-performance code for EPRL spin foam amplitudes," arXiv:2107.13952**, Class. Quantum Grav. 38
  (2021), introduces **`sl2cfoam-next`**: it "improves on previous codes by many orders of magnitude in single-core
  performance," parallelizes across CPUs and GPU, and is interactive. As **first applications** it *completes the
  numerical test of the Lorentzian single-vertex asymptotics* and *confirms the "flatness problem"* of spin-foam
  models in the BF and EPRL cases. `[verified]` **This is what makes the lane laptop/workstation-tractable today.**

## Prior-art verdict: **SMALL FIELD, MATURING NUMERICS — real solo openings, but you must master the code**
- **Be honest about the landscape:** the LQG/spin-foam **numerics** community is *small* (Marseille–Rovelli/Perez,
  Perimeter–Dittrich/Freidel, Western/Vidotto, Nottingham–Barrett, AEI) — far fewer people than amplitudes or
  holography. That is **good news for a solo contributor**: fewer hands, many under-explored configurations. `[established]`
- **The barrier is the tooling, not the crowd.** The hard part is getting `sl2cfoam-next` built, validated against
  published benchmarks, and then applied to a *new* configuration. Reproduce-then-extend is the whole game here. `[believed]`
- **Live open problems where numerics decide things:**
  1. **The "flatness problem."** Whether/how EPRL amplitudes in the large-spin, many-simplex limit are dominated by
     *flat* (or otherwise degenerate) geometries, and how the Immirzi parameter, boundary data, or a cosmological
     constant change this, is **actively debated and numerically probed** — Gozzini's own paper *confirms its presence*
     in BF/EPRL. A careful numerical map of a controlled sub-case is real. `[believed]`
  2. **Beyond a single vertex.** Amplitudes for **multi-vertex 2-complexes** (two or a few 4-simplices) and their
     scaling/convergence in the spin cutoff are computationally open at the frontier. `[believed]`
  3. **Semiclassical / asymptotic cross-checks.** Independently verifying asymptotic formulas (Regge action,
     Hessian/phase factors) numerically for configurations *beyond* the original single 4-simplex. `[guess]`
- **Net:** publishable if you deliver a **reproducible** computation that either **cross-checks** a published
  asymptotic in a new regime or **maps** a parameter dependence (spin cutoff, Immirzi, boundary data) that isn't
  already tabulated — *not* a re-run of Gozzini's published examples.

## Closest prior art (arXiv-verified this session)
| Ref | What it is | Status for this lane |
|---|---|---|
| **Gozzini, `sl2cfoam-next`, arXiv:2107.13952** (CQG 2021) `[verified]` | The high-performance public EPRL amplitude code; validates single-vertex asymptotics; confirms flatness problem in BF/EPRL | **The engine.** Build it, reproduce its benchmarks, then extend |
| **Barrett–Dowdall–Fairbairn–Gomes–Hellmann, arXiv:0902.1170** (JMP 2009) `[verified]` | Large-spin asymptotics of the EPRL 4-simplex → Regge action for non-degenerate geometry (with canonical boundary phase) | **The target formula** to reproduce/extend numerically |

**Context anchors I did NOT re-open this session (leads to verify before citing):**
- Engle–Pereira–Rovelli–Livine, the original EPRL vertex-amplitude paper(s) — `[unverified]` (must open before citing the model's definition).
- Dona–Fanizza–Sarno–Speziale and related `sl2cfoam` numerical-asymptotics papers — `[unverified]`.
- Han et al. and Dittrich-group work on spin-foam flatness / continuum limit / coarse-graining — `[unverified]`.
- Rovelli–Vidotto, *Covariant Loop Quantum Gravity* (textbook) — `[established]` as background, specific claims `[unverified]`.
> Open and read each before using it to support a specific verdict (citation-integrity rule).

## Candidate contribution / analytic-computational cores (survive the prior art)
1. **Reproduce-then-extend a single-vertex asymptotic in a new regime.** Rebuild `sl2cfoam-next`, reproduce the
   published single-4-simplex → Regge-action benchmark, then push to a **boundary configuration or Immirzi range not
   already tabulated** and report the numerical asymptotic (amplitude modulus, phase, convergence in cutoff).
   **← safest, highest-credibility anchor** (reproduction *is* the credential). `[believed open]`
2. **Controlled numerical probe of the flatness problem.** For a specific small 2-complex, map how the amplitude's
   dominant geometries depend on the **spin-cutoff** and **Immirzi parameter**, quantifying the onset/strength of
   flatness in that controlled case. `[believed]`
3. **Two-vertex amplitude scaling study.** Compute a **two-4-simplex** amplitude and study its convergence vs. the
   internal-spin cutoff — a bounded step past single-vertex results. Highest compute cost of the three. `[guess]`

## Tractability note
- **Workstation-scale, no wet lab.** `sl2cfoam-next` is open-source (Julia/C), runs on a multi-core CPU and benefits
  from a GPU; single-vertex work is laptop-feasible, multi-vertex wants a good workstation. `[verified from abstract]`
- **The real cost is ramp-up:** building the library, validating against published numbers, and learning the boundary-
  state conventions (coherent intertwiners, the canonical phase of Barrett et al.). Budget weeks for reproduction
  before any new result. `[believed]`
- Matches `../landscape.QGR.md §4` ("numerical evaluation of EPRL spin-foam amplitudes; semiclassical limit;
  `sl2cfoam-next`") — this lane makes that row concrete. `[verified via parent]`

## Open verification debts (before committing)
- **Confirm `sl2cfoam-next` builds and reproduces a published benchmark** on your hardware *before* scoping any new
  computation — non-reproduction kills the plan early. `[debt]`
- **Open the original EPRL vertex paper** and at least one 2020–2026 `sl2cfoam` numerics paper to confirm your target
  regime isn't already published; the numerics frontier moves. `[debt]`
- For core #2, **read the current flatness-problem literature** (Han, Dittrich, Engle) to state precisely what is
  settled vs. open before claiming a result is new. `[debt]`
- Verify the exact boundary-state / phase conventions match Barrett et al. `0902.1170` so your asymptotic comparison is apples-to-apples. `[debt]`

## Cross-references
- Parent map & framing: `../landscape.QGR.md` §2 (LQG/spin-foams row), §4 (first row, `sl2cfoam-next`), §5 (Marseille–Rovelli/Perez, Perimeter–Dittrich/Freidel).
- Sibling lanes: `../amplitudes-double-copy/SCOPING.md`, `../tabletop-qg/SCOPING.md`, `../it-from-qubit/SCOPING.md`.
