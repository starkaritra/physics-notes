# OP — The Muon g−2: A Hint of New Physics That (Mostly) Faded in 2025

*An in-depth explainer. Confidence tags used throughout: [settled] = mathematically established or experimentally robust; [believed] = strong consensus, good evidence, not proven; [contested] = active disagreement; [speculative] = plausible conjecture, thin evidence. **Status is time-sensitive: this file reflects the situation as of 2025–2026, which is very different from the widely-reported 2021 story.** Part of the Particle Physics arm — see [`../../landscape.PPHY.md`](../../landscape.PPHY.md) for the map.*

---

## 1. One-paragraph summary

A **muon** is a heavy cousin of the electron. Like a tiny spinning magnet, it has a magnetic strength, and quantum theory predicts that strength with breathtaking precision. The prediction is written as $g\approx2$, and the interesting part is the small excess, the **"anomaly"** $a_\mu=(g-2)/2\approx0.00116\ldots$, which comes entirely from the muon briefly interacting with a cloud of virtual particles. Because *every* particle in nature — known or unknown — can join that cloud, measuring $a_\mu$ ultra-precisely is a sensitive search for **new physics**. In 2021, Fermilab's Muon $g\!-\!2$ experiment reported a value that sat about **4.2 standard deviations** above the accepted Standard-Model (SM) prediction — one of the most exciting "hints" of physics beyond the SM in years. **But between 2021 and 2025 the story changed, and the change was on the *theory* side.** The hardest part of the SM prediction — the **hadronic vacuum polarization (HVP)**, the contribution from the strong force — could be computed two ways: a "data-driven" method using $e^+e^-$ collision data, and a first-principles **lattice QCD** calculation. A 2020 lattice result (BMW) disagreed with the data-driven number, and then in 2023 new $e^+e^-$ data (CMD-3) disagreed with the *older* $e^+e^-$ data. The result: the 2025 Muon $g\!-\!2$ Theory Initiative white paper adopted the **lattice consensus**, which shifts the SM prediction *up*, so that it now agrees with experiment to about **0.9 standard deviations**. The famous anomaly is, for now, **largely gone** — replaced by a sharp, unresolved *theory* puzzle about which hadronic calculation is right.

---

## 2. The Problem

**Plain statement.** We can measure how magnetic the muon is to about one part in a billion, and we can *calculate* it from theory to nearly the same precision. If the measurement and the calculation disagree, the gap would point to unknown particles secretly influencing the muon. For years there was such a gap. The twist is that the "calculation" isn't a single number — its trickiest piece (the effect of the strong nuclear force) can be worked out by two different roads, and **those two roads now disagree with each other by more than either disagrees with experiment.** So the real open problem has shifted: it is no longer clearly "experiment vs. theory," but "**theory vs. theory**" — which method correctly captures the strong-force contribution?

**Precise statement.** The muon anomaly is

$$
a_\mu=\frac{g-2}{2},
$$

computed in the SM as a sum of **QED** (electromagnetic), **electroweak**, and **hadronic** contributions:

$$
a_\mu^{\rm SM}=a_\mu^{\rm QED}+a_\mu^{\rm EW}+a_\mu^{\rm HVP}+a_\mu^{\rm HLbL}.
$$

QED (through five loops) and electroweak pieces are known to exquisite precision. The uncertainty is dominated by the two **hadronic** terms: **hadronic vacuum polarization (HVP)** and **hadronic light-by-light (HLbL)**. HVP is the largest and most contentious. It can be obtained:

- **Data-driven (dispersive):** via a dispersion integral over the measured $e^+e^-\to\text{hadrons}$ cross section (the "R-ratio"),
$$
a_\mu^{\rm HVP}=\frac{1}{4\pi^3}\int_{m_\pi^2}^{\infty}\! ds\;K(s)\,\sigma_{e^+e^-\to\text{had}}(s);
$$
- **Lattice QCD:** by directly computing the relevant correlator numerically from first-principles QCD.

The 2020 Theory Initiative white paper (arXiv:2006.04822 `[verified]`) used the **data-driven** value and found $a_\mu^{\rm SM}$ **below** experiment by $\sim4.2\sigma$. The 2020 **BMW lattice** result (arXiv:2002.12347 `[verified]`) gave a *larger* HVP, pulling the SM prediction *up* toward experiment and eroding the discrepancy. Then **CMD-3** (arXiv:2302.08834 `[verified]`) measured the dominant $e^+e^-\to\pi^+\pi^-$ channel and found a cross section *higher* than all previous $e^+e^-$ experiments — making the data-driven inputs mutually inconsistent. Facing this, the **2025 white paper** (arXiv:2505.21476 `[verified]`) adopted the **lattice-QCD average** for HVP, yielding an SM prediction that agrees with the measured value at $\approx0.9\sigma$. `[verified — the sequence and the 2025 verdict]`

---

### Visual — why the anomaly moved

```mermaid
flowchart TB
    EXP["Experiment (Fermilab final 2025): a_μ measured to 127 ppb"] --> CMP
    subgraph THEORY["SM prediction depends on the HVP method"]
        DD["Data-driven HVP (old e+e−) → SM LOW → 4.2σ gap (2020 WP)"]
        CMD3["CMD-3 (2023): higher π+π− cross section → data-driven inputs INCONSISTENT"]
        LAT["Lattice QCD (BMW 2020 + others) → SM HIGHER"]
        CMD3 --> LAT
        LAT --> WP25["2025 White Paper adopts LATTICE → SM ≈ experiment (0.9σ)"]
    end
    WP25 --> CMP{{"Open puzzle is now THEORY vs THEORY: which HVP is right?"}}
```

*The experimental value barely moved across 2021→2025. What moved was the SM prediction: new lattice results and the CMD-3 shift broke the old data-driven consensus, and the 2025 white paper's switch to lattice QCD shrank the "anomaly" from $\sim4.2\sigma$ to $\sim0.9\sigma$. The unresolved question is now the disagreement *between* the hadronic methods.*

---

## 3. Premise & why it matters

At stake is (a) whether the muon is a window onto new physics, and (b) a deep methodological question about how well we can compute the strong force.

- **If the lattice HVP is correct** (2025 white paper's choice), then muon $g\!-\!2$ is currently *consistent* with the SM, and it becomes a **precision confirmation** rather than an anomaly — still a powerful constraint on new physics, but not evidence for it. `[believed — as of 2025]`
- **If the (old) data-driven HVP were correct,** a real $\sim4\sigma$ discrepancy would remain, hinting at new particles coupling to the muon (e.g. light $Z'$, leptoquarks, SUSY). `[contested]`
- **Either way, the hadronic disagreement is a genuine problem** in low-energy QCD that must be resolved — the CMD-3 vs. earlier $e^+e^-$ tension is unexplained. `[settled — that it's unresolved]`

Why it ripples outward:

1. **It is a stress test of lattice QCD vs. dispersive methods** at sub-percent precision — a milestone for computational strong-force physics. `[believed]`
2. **It disciplines new-physics model-building.** Many BSM models were tuned to "explain" the $4.2\sigma$; with the anomaly reduced, those explanations are now *constraints*, not motivations — a healthy correction (see [`OP-hierarchy-problem.md`](OP-hierarchy-problem.md), [`OP-flavor-and-ckm.md`](OP-flavor-and-ckm.md) for the parallel B-anomaly story). `[believed]`
3. **It is a cautionary tale about few-$\sigma$ anomalies** — the exact lesson flagged in [`../../landscape.PPHY.md`](../../landscape.PPHY.md) §0.3. `[established]`

---

## 4. Background knowledge required

Each block: simple idea → key equation → analogy (and where it breaks).

### 4.1 The magnetic moment and $g$
**Simple.** A charged spinning particle acts like a small magnet; $g$ measures how strong, relative to the naive classical expectation. Dirac's theory predicts exactly $g=2$; interactions bump it slightly higher. `[settled]`

**Equation.** $\vec\mu=g\dfrac{q}{2m}\vec S$; the anomaly is $a=\dfrac{g-2}{2}$.

**Analogy.** Like measuring how much stronger a real bar magnet is than a "textbook ideal" magnet of the same size. **Breakdown:** the "extra strength" is quantum, from virtual particles, not from the magnet's shape.

### 4.2 Loop corrections and virtual particles
**Simple.** The anomaly comes from the muon momentarily emitting and reabsorbing particles (a "cloud"). Every particle that can appear contributes. `[settled]`

**Equation.** Schwinger's first correction: $a=\dfrac{\alpha}{2\pi}\approx0.00116$, from a single virtual photon; higher orders add smaller pieces.

**Analogy.** A celebrity's apparent "size" grows because of the entourage around them; unknown members of the entourage change it measurably. **Breakdown:** the entourage is virtual (quantum), not literally present.

### 4.3 Why the muon (not the electron)?
**Simple.** Heavier particles are more sensitive to heavy new physics; the muon is ~200× the electron's mass, so its anomaly is ~$40{,}000$× more sensitive to new particles, while still being measurable. `[settled]`

**Equation.** New-physics contribution scales as $\delta a_\ell\propto m_\ell^2/\Lambda_{\rm NP}^2$.

**Analogy.** A bigger antenna picks up fainter distant signals. **Breakdown:** the electron $g\!-\!2$ is measured even more precisely and tests QED itself; the muon trades some precision for far greater new-physics reach.

### 4.4 QED and electroweak contributions
**Simple.** The electromagnetic (QED) part is computed to five loops and the weak part to two loops; both are under superb control. `[settled]`

**Equation.** $a_\mu^{\rm QED}\approx116\,584\,718\times10^{-11}$ (dominant), $a_\mu^{\rm EW}\approx154\times10^{-11}$ (small, precise).

**Analogy.** The well-surveyed, paved part of the road. **Breakdown:** the potholes are all in the hadronic stretch.

### 4.5 Hadronic vacuum polarization (HVP)
**Simple.** The virtual cloud can briefly become a swarm of quarks/gluons (hadrons). This strong-force piece is the biggest source of theoretical uncertainty. `[settled — that it dominates the error]`

**Equation.** Data-driven: the dispersion integral over $\sigma_{e^+e^-\to\text{had}}$ (§2). Lattice: a Euclidean-time correlator integral.

**Analogy.** Estimating a crowd's total noise either by (a) adding up recordings of each section [data-driven] or (b) simulating the whole stadium [lattice]. **Breakdown:** the two methods have *different* systematic errors, which is exactly why they can disagree.

### 4.6 The R-ratio and $e^+e^-$ data
**Simple.** The data-driven HVP needs the measured rate of $e^+e^-\to\text{hadrons}$ across energies; the dominant channel is $e^+e^-\to\pi^+\pi^-$. `[settled]`

**Equation.** $R(s)=\dfrac{\sigma(e^+e^-\to\text{had})}{\sigma(e^+e^-\to\mu^+\mu^-)}$.

**Analogy.** A price index built from many store surveys; if one big survey (CMD-3) disagrees with the others, the index is in doubt. **Breakdown:** unlike prices, these cross sections are reproducible in principle — the disagreement signals an unresolved experimental systematic.

### 4.7 Lattice QCD
**Simple.** Put quarks and gluons on a spacetime grid and compute QCD numerically from first principles — no experimental cross-section input. `[settled — as a method]`

**Equation.** HVP from the vector-current correlator $C(t)$: $a_\mu^{\rm HVP}=\sum_t w(t)\,C(t)$ with known weights $w(t)$.

**Analogy.** A full physics simulation of the stadium instead of surveys. **Breakdown:** lattice has its own systematics (finite volume, lattice spacing, quark masses); reaching sub-percent precision required a decade of work, led by **BMW** (arXiv:2002.12347 `[verified]`).

### 4.8 Standard deviations ($\sigma$) and what "$0.9\sigma$" means
**Simple.** $\sigma$ measures how surprising a gap is; $\sim5\sigma$ is "discovery," $\sim3\sigma$ is "evidence," and $\lesssim1\sigma$ is "fully consistent, no tension." `[settled]`

**Equation.** significance $=|{\rm exp}-{\rm SM}|/\sqrt{\sigma_{\rm exp}^2+\sigma_{\rm SM}^2}$.

**Analogy.** How many "error bars" apart two numbers sit. **Breakdown:** a small $\sigma$ can hide *unquantified systematic* disagreements (like the HVP method split), which is the real story here.

---

## 5. The current state — what IS understood / settled

1. **The experiment is done and superb.** Fermilab's **final result (June 2025)** measures $a_\mu$ to **127 ppb** (arXiv:2506.03069 `[verified]`), consistent with its 2021 and 2023 releases and the earlier Brookhaven measurement. The experimental value is not in doubt. `[settled]`
2. **QED and electroweak contributions are under control.** No controversy there. `[settled]`
3. **The 2025 SM prediction uses lattice HVP and agrees with experiment at $\approx0.9\sigma$.** The 2025 Theory Initiative white paper (arXiv:2505.21476 `[verified]`) adopted the lattice-QCD average because the data-driven inputs became mutually inconsistent after CMD-3. `[verified]`
4. **The old $\sim4.2\sigma$ anomaly (2020 white paper, arXiv:2006.04822 `[verified]`) was driven by the data-driven HVP,** which is now not the recommended value. `[verified]`
5. **The hadronic methods genuinely disagree,** and *that* is the live, unresolved problem: CMD-3 (arXiv:2302.08834 `[verified]`) vs. earlier $e^+e^-$ data, and data-driven vs. lattice. `[settled — that it's unresolved]`

---

## 6. What is missing? (the precise gap)

> **We do not know which hadronic-vacuum-polarization determination is correct, so we cannot yet say whether muon $g\!-\!2$ is perfectly SM or hides a small new-physics effect.**

Three concrete missing pieces:

- **(a) Resolving the $e^+e^-$ tension.** Why does CMD-3's $\pi^+\pi^-$ cross section exceed previous measurements (BaBar, KLOE, CMD-2)? This must be settled experimentally (new/ re-analyzed data). `[settled — the gap]`
- **(b) Cross-validating lattice HVP.** Multiple independent lattice groups must agree at sub-percent precision, including the crucial "intermediate-window" comparisons where lattice and data-driven diverge. `[believed — converging]`
- **(c) The residual $0.9\sigma$.** Small, but its sign and size depend entirely on (a) and (b); a shift back toward data-driven values could revive a discrepancy. `[contested]`

---

## 7. Open questions & possible directions

1. **Which $e^+e^-$ dataset is right?** New measurements (Belle II, BaBar re-analyses, upcoming experiments) and the "MUonE" experiment (measuring HVP a third, independent way via $\mu$-$e$ scattering) aim to break the tie. `[believed resolvable]`
2. **Do all lattice groups converge?** The "intermediate window" observable, where lattice systematics are smallest, is the key battleground; broad lattice agreement there is emerging but must solidify. `[contested → converging]`
3. **Is there a small genuine new-physics contribution hiding under the method uncertainty?** Only resolvable once HVP is pinned down. `[speculative]`
4. **What about hadronic light-by-light (HLbL)?** The smaller hadronic term, now computed on the lattice and dispersively with reasonable agreement — but it must keep pace as precision improves. `[believed under control]`

---

## 8. Where do we go from here? (the competing camps)

- **Camp "lattice is right, SM is fine."** The 2025 white paper's choice; muon $g\!-\!2$ is consistent with the SM and is now a constraint on new physics. Strategy: consolidate lattice, understand why old $e^+e^-$ data were low. `[believed by many, as of 2025]`
- **Camp "don't abandon data-driven yet."** The dispersive method is mature; the CMD-3 discrepancy might be an outlier or reveal a subtle systematic in *other* experiments — resolve the $e^+e^-$ data before concluding. Strategy: new $e^+e^-$ measurements + MUonE. `[contested]`
- **Camp "third method breaks the tie."** MUonE ($\mu e\to\mu e$ scattering) offers a *space-like*, independent HVP determination that could adjudicate. Strategy: build and run it. `[believed valuable]`

Honest consensus `[believed]`: as of 2025, muon $g\!-\!2$ is **not** current evidence for new physics; the open problem has migrated to a concrete, resolvable disagreement in hadronic QCD. Anyone citing a "$4.2\sigma$ muon anomaly" as live evidence is using outdated (pre-2023) information. `[verified]`

---

## 9. How do we go from here, possibly? (concrete approaches, with tractability)

1. **Reproduce the data-driven HVP integral** *(tractable, laptop)*. Assemble public $e^+e^-$ cross-section data and evaluate the dispersion integral; quantify how much the CMD-3 shift changes $a_\mu^{\rm HVP}$ and the significance. A transparent "why the anomaly moved" note is genuinely useful. Pairs with [`../../landscape.PPHY.md`](../../landscape.PPHY.md) §6. `[believed tractable]`
2. **Compare lattice windows** *(medium)*. Using published lattice numbers, compare the short/intermediate/long-distance windows across groups and against data-driven values; visualize where they diverge. Data-analysis, laptop-scale.
3. **EFT interpretation of the residual** *(medium)*. Translate the current $0.9\sigma$ (and its uncertainty) into bounds on new-physics operators/models coupling to the muon. Analytic.
4. **MUonE sensitivity modeling** *(medium)*. Model how precisely $\mu e$ scattering could determine HVP and adjudicate the tension. Experiment-adjacent theory.
5. **Global significance tracking** *(tractable)*. Maintain a clear, dated tabulation of experiment vs. each SM determination — a living "state of the anomaly" resource.

A natural **falsifiable target**: once the $e^+e^-$ tension is resolved and lattice groups fully converge, the SM prediction becomes unambiguous, and muon $g\!-\!2$ will *either* snap back to a real discrepancy *or* confirm SM consistency — a decision the next few years should force.

---

## 10. Connections to other open problems

- **B-meson flavor anomalies** ([`OP-flavor-and-ckm.md`](OP-flavor-and-ckm.md)) — the *other* famous 2021 "hint" that faded; the two share the lesson that few-$\sigma$ anomalies and their theory inputs must be treated with care. `[established]`
- **Hierarchy problem** ([`OP-hierarchy-problem.md`](OP-hierarchy-problem.md)) — SUSY models were among those invoked to explain the muon anomaly; the reduced significance removes a motivation and adds a constraint. `[believed]`
- **Lattice QCD as a tool** ([`../../landscape.PPHY.md`](../../landscape.PPHY.md) §4.3) — muon $g\!-\!2$ is the flagship demonstration that lattice QCD can now decide sub-percent phenomenology. `[believed]`
- **Precision frontier strategy** — exemplifies how *theory* uncertainty, not just experimental reach, gates new-physics searches. `[established]`

---

## 11. Common misconceptions

- **"The muon $g\!-\!2$ is $4.2\sigma$ evidence for new physics."** Outdated. As of the 2025 white paper (lattice HVP), the tension is $\approx0.9\sigma$ — consistent with the SM. `[verified]`
- **"Fermilab's new data killed/created the anomaly."** No — the experimental value was stable across 2021–2025; the *theory* prediction moved. `[verified]`
- **"Lattice QCD and $e^+e^-$ data must agree, so one is just wrong."** They have different systematics; resolving *which* (or whether both need correction) is the open problem, not a foregone conclusion. `[contested]`
- **"CMD-3 confirmed the SM."** CMD-3 raised the $\pi^+\pi^-$ cross section, which *reduces* the anomaly, but it also created a tension *within* the $e^+e^-$ data that is itself unexplained. `[verified]`
- **"The anomaly is gone for good."** Not necessarily — if the $e^+e^-$ tension resolves toward the older data, a discrepancy could return. The verdict is provisional. `[contested]`
- **"HLbL is the main uncertainty."** No — HVP dominates; HLbL is smaller and currently under reasonable control. `[believed]`

---

## 12. Key references (all arXiv IDs verified by fetching the abstract page this session)

| Ref | arXiv | One-line description | Tag |
|---|---|---|---|
| Muon $g\!-\!2$ Theory Initiative, *…in the SM: an update* (2025 WP) | 2505.21476 | Adopts lattice HVP; SM now $\approx0.9\sigma$ from experiment | `[verified]` |
| Muon $g\!-\!2$ Theory Initiative (2020 WP) | 2006.04822 | Data-driven SM prediction; basis of the old $\sim4.2\sigma$ | `[verified]` |
| Fermilab Muon $g\!-\!2$, *final measurement to 127 ppb* | 2506.03069 | Final experimental value (June 2025) | `[verified]` |
| BMW collaboration, *leading hadronic contribution from lattice QCD* | 2002.12347 | 2020 lattice HVP; larger than data-driven, eroding the gap | `[verified]` |
| CMD-3, *$e^+e^-\to\pi^+\pi^-$ cross section* | 2302.08834 | Higher $\pi\pi$ cross section; breaks data-driven consensus | `[verified]` |

*Every arXiv identifier above was checked against its abstract page during preparation. The precise central values and significances quoted (e.g. $\approx0.9\sigma$, the earlier $\sim4.2\sigma$) are as reported by these sources and dated 2020–2025; treat any single-digit significance as provisional and re-check the Theory Initiative's latest statement before quoting. See [`../../landscape.PPHY.md`](../../landscape.PPHY.md) §4.2.*

---

## 13. Glossary

- **Anomaly $a_\mu$** — the excess $(g-2)/2$ of the muon's magnetic moment over the Dirac value.
- **BMW** — Budapest–Marseille–Wuppertal lattice collaboration; produced the pivotal 2020 lattice HVP.
- **CMD-3** — a Novosibirsk $e^+e^-$ experiment whose 2023 $\pi^+\pi^-$ result shifted the data-driven HVP.
- **Data-driven / dispersive method** — computing HVP from measured $e^+e^-\to$ hadrons cross sections.
- **Electroweak / QED contributions** — the well-controlled, non-hadronic parts of $a_\mu^{\rm SM}$.
- **Hadronic light-by-light (HLbL)** — a smaller hadronic contribution from four-photon–hadron interactions.
- **Hadronic vacuum polarization (HVP)** — the dominant hadronic (strong-force) contribution and main uncertainty.
- **Lattice QCD** — first-principles numerical QCD on a spacetime grid.
- **MUonE** — a proposed experiment determining HVP via $\mu e\to\mu e$ scattering (independent method).
- **R-ratio** — $\sigma(e^+e^-\to\text{had})/\sigma(e^+e^-\to\mu^+\mu^-)$; the data-driven input.
- **Theory Initiative / white paper** — the community effort producing the consensus SM prediction (2020, 2025).
- **$\sigma$ (standard deviation)** — a measure of statistical significance; $\lesssim1\sigma$ means no tension.

---

### Uncertainty scorecard (at a glance)
- Experimental $a_\mu$ (Fermilab final, 127 ppb): **[settled]**
- QED + electroweak SM contributions: **[settled]**
- 2025 SM prediction (lattice HVP) vs. experiment: **[≈0.9σ — consistent]**
- Old 2020 data-driven prediction vs. experiment: **[≈4.2σ — now not the recommended value]**
- Which HVP method is correct (data-driven vs. lattice): **[contested — the live problem]**
- Muon $g\!-\!2$ is current evidence for new physics: **[No, as of 2025]**
- Honest overall status: **the experiment is settled; the anomaly largely faded when theory adopted lattice HVP; the open puzzle is now a hadronic theory-vs-theory disagreement, resolvable this decade.**

*All five references were opened this session and are `[verified]`. This file supersedes any pre-2023 framing of a live "$4.2\sigma$ muon anomaly." See [`../../landscape.PPHY.md`](../../landscape.PPHY.md) §0.3 for the general "anomalies fade" caution.*
