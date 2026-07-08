# Lane: Holographic / circuit complexity growth

> Scoping + prior-art for the **holographic-complexity** trunk. See `../STRATEGY.md` for the
> shared barbell strategy. Prior-art by researchAS (arXiv-verified, 2026-06-21).

## One-line idea
Use **symbolic regression** as a conjecture-engine on **random-quantum-circuit** data (laptop-trivial)
to discover/sharpen a **quantitative law of complexity growth** — then **derive a piece analytically**
(Paper B). ML is the engine; the derivation is the credential.

## ⚠️ Two factual corrections (premise errors caught by the sweep)
1. **The anchor paper does NOT exist.** `arXiv:2106.12587` is *"Stabilizer Rényi entropy"*
   (Leone–Oliviero–Hamma), **not** "Learning the Growth of Circuit Complexity by Symbolic
   Regression." That citation (from an earlier web search) was **hallucinated** — do not cite it.
   Exhaustive arXiv search: `"circuit complexity"+"symbolic regression"` = **0 results**.
2. **The Nature Physics 2022 theorem authors are Haferkamp, Faist, Kothakonda, Eisert,
   *Yunger Halpern*** — **not Brandão**. `arXiv:2106.05305`.

## Prior-art verdict: PARTIALLY-COVERED (novel method, CROWDED headline, narrow real white-space)
- **Method × domain pairing = genuine WHITE-SPACE.** No arXiv paper applies symbolic regression /
  ML to *discover laws of complexity growth*. The closest (DeQompile `2504.08310`) uses SR to
  *decompile* circuits — different target. `[believed; strong on arXiv]`
- **Headline targets = CROWDED & PROVEN.** Linear growth → exponential-time saturation is a
  **theorem** (HFKEH 2022 `2106.05305`), reinforced by design bounds (Brandão et al. `1912.04297`)
  and strengthened recently (Du–Liu–Ma `2408.16602`). SR "discovering linear-then-saturate" would
  **re-derive a proven result** → not publishable as discovery. `[known]`
- **Net:** publishable **only** if the ML targets a quantity with **no established closed form**, and
  the human-derived piece proves something **about that quantity**, not the proven envelope.

## Closest prior art (arXiv-verified)
**Proven core (what NOT to "rediscover"):**
- HFKEH 2022 `2106.05305` (Nat.Phys.) — *proves* linear complexity growth to exp-time saturation
  for Haar 2-qubit-gate circuits. CROWDED.
- Brandão–Chemissany–Hunter-Jones–Kueng–Preskill 2021 `1912.04297` (PRX Quantum) — k-design ↔
  growth; rigorous linear lower bounds. CROWDED.
- Du–Liu–Ma 2024 `2408.16602` — strengthens growth theorems to measurement/open settings. ADJACENT.

**Conceptual backdrop (holographic, qualitative):**
- Stanford–Susskind 2014 `1406.2678` (Complexity=Volume); Susskind–Zhao 2014 `1408.2823`
  (**switchback** origin); Brown–Susskind 2018 `1701.01107` (2nd law of complexity);
  Nielsen 2005 `quant-ph/0502070` (geometric complexity — the likely analytic toolkit).
- Switchback returns 21 holographic hits (Swingle–Wang `1712.09826`; Chapman–Marrochio–Myers
  `1805.07262`) — holographic switchback well-mapped; a **random-circuit timing law is not.**

**ML-adjacent (method is respectable, not pointed here):**
- Che–Gneiting–Wang–Nori 2026 `2508.04486` (complexity as ML distance metric); Wu–Duan–Deng 2020
  `1912.04303` (ANN computes OTOCs); Fan–Jejjala–Lei 2026 `2601.01779` (transformer symbolic
  simplification); Xie–Sarkar–Feld 2025 `2504.08310` (SR decompiles circuits — only SR×circuit paper).

## Candidate analytic cores (survive the prior art)
1. **Finite-size correction law for the growth slope** — HFKEH prove the *leading* linear rate; the
   **n-dependence of the prefactor / subleading correction** (e.g. c(n)=c∞−a/n+…) for a specified
   ensemble is **not an established closed form.** SR conjectures the form from laptop data; you prove
   the leading correction. **← safest, highest-value anchor.** `[believed open]`
2. **Saturation-time distribution** (not just its exp scaling) — shape/mean/variance/concentration
   vs n is open. SR → conjecture a Gumbel-type law → prove a concentration bound. `[believed open]`
3. **Quantitative switchback-timing law for an explicit circuit ensemble** — closed-form delay vs
   precursor weight from a concrete random-circuit model (not a gravity dual). Most novel, but
   **verify harder** that operator-growth/Lieb–Robinson literature doesn't already nail it. `[guess]`

## Tractability note
Data generation is **laptop-trivial** (Clifford/stabilizer proxies + small-n exact). The human-derived
correction (#1) is a bounded, provable target using design theory / Nielsen geometry — a clean
"ML conjectures, human proves" story aimed where the proof actually adds knowledge.

## Open verification debts (before committing)
- Semantic Scholar was rate-limited (429); Google/Bing blocked → **no second index cross-check.**
  Non-existence claim is **High on arXiv, Med globally.** Retry Scholar for the phantom title +
  "finite-size correction complexity growth random circuit."
- Full-read HFKEH §discussion + `2408.16602` intro to confirm neither already answers sub-question #1.
- For sub-question #3, search operator-growth/Lieb–Robinson lit for an existing switchback closed form.
