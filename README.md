# Physics — research portfolio & study notes

A working research portfolio spanning black-hole information, quantum gravity, cosmology,
computational astrophysics, particle physics, and the foundations of computation. Each area
holds research-planning docs (landscapes, prior-art sweeps, scoping lanes, pre-registrations)
plus deep-explainer notes, and a full set of **teach-styled HTML study notes**.

## 📚 Study notes (GitHub Pages)

The `notes/` folder contains **43 teach-styled HTML notes + an index hub**, published via
GitHub Pages. Once Pages is enabled, the site is served at:

> **https://starkaritra.github.io/physics-notes/** — open the index hub first.

Each note is built ground-up: WHY-before-HOW hook, a running analogy, a prerequisites
refresher, worked numeric example, end-to-end trace, hidden "check yourself" prompts, glossary,
and references — with honesty tags (`[settled]` / `[believed]` / `[contested]` / `[speculative]`,
and `[verified]` / `[unverified]` for research-planning docs) preserved throughout. Every note is
print-to-PDF ready (Ctrl/Cmd-P).

Deployment is handled by `.github/workflows/pages.yml`, which publishes **only** the `notes/`
folder — the raw research `.md` files remain in the repo but are not served on the public site.

## 🗂 Repository map

| Area | Contents |
|---|---|
| `Black Hole/` | Info-paradox & horizon deep-explainers (OP1–OP11); `induction/` — an ML-conjectures-humans-prove "barbell" program |
| `holoflow/` | Speculative "is a generative model's depth a physical scale?" arm — landscapes, kill-sweeps, pre-registrations, firewalls |
| `Quantum Theory of Gravity/` | QM–GR reconciliation landscape + scoped lanes (double copy, tabletop QG, spin-foam, it-from-qubit) |
| `Computational Astrophysics/` | ML/large-data opportunity map + project scoping (GW-ML, foundation-model eval, exoplanet Ariel) |
| `Particle Physics/` | Standard-Model open-problem landscape + OP explainers (hierarchy, strong-CP, neutrino mass, muon g−2, flavor) + ML collider anomaly lane |
| `godel-qm-consciousness/` | A parked foundations side-quest (Gödel × QM → consciousness) + companion docs |
| `notes/` | The published teach-styled HTML study notes + `index.html` hub |

## 🛠 Adding more notes

The note theme is locked via `notes/_head.htmlpart` + `notes/_foot.htmlpart`. To add a note:
author a body-only `notes/_body_<id>.htmlpart`, then run
`notes/_build.ps1 -Id <id> -Title "<title>"`. Rendering requires internet (MathJax, Mermaid,
and Google Fonts load from CDN).
