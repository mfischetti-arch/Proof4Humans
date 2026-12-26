# Proof4Humans

**Making AI-Generated Mathematics Easier to Read and Harder to Misread**

`Proof4Humans` (`#proof4humans` / `/proof4humans`) is a lightweight, author-side exposition protocol and executable agent skill for turning dense informal LaTeX, Markdown, or PDF mathematical drafts into readable, refereeable mathematics without dropping hypotheses, quantifiers, or proof steps.

It runs strictly **after** proof discovery and primary verification (Stage 0) and delivers a three-level reading zoom:

1. **Level 3 — Complete Readable Manuscript (`simple.pdf`):** full-detail rewrite produced via a six-step blur-and-rewrite loop and locked by independent cross-family read-only audits (`0B/0M | BLOAT_CHECK: PASS`).
2. **Level 1 — Blackboard-Talk Slides (`12–16` pp., 16:9 XeLaTeX):** rapid orientation deck with an honest verification cover box, a small worked example, and a *"where to poke first"* guide naming the `2–3` most critical lemmas.
3. **Level 2 — Guided Proof Walkthrough (`18–22` pp., 16:9 XeLaTeX):** step-by-step lecture deck audited independently to `0B/0M`.

## Repository Contents

- [`skills/proof4humans/SKILL.md`](skills/proof4humans/SKILL.md): Complete vendor-neutral executable agent skill (**v2.3**: six-step loop, `structure-preserving` vs. `restructuring` modes, 12 mathematical writing rules including strict idea/implementation/experiment separation and anti-noun-stacking, Zero-Context Cold-Reader pass, Third-Party Paper Mode, and 23 preventive traps).
- [`scripts/p4h_precheck.py`](scripts/p4h_precheck.py): Zero-dependency Python 3.10+ deterministic pre-check script enforcing timeout-guarded LaTeX builds, zero build errors/undefined refs/overfull boxes, `DUP_DEST == 0`, `\label`/`\cite`/table parity vs. Stage 0, raw Markdown leak screening, Trap `#20` slide source-pattern guard, and `--accessibility` screening for pseudo-technical buzzwords and dense compound headings (Traps `#21–#22`).
- [`LICENSE`](LICENSE) (MIT) and [`CITATION.cff`](CITATION.cff).
- Preprint PDF & reproducible LaTeX source: [Zenodo v2 (`10.5281/zenodo.25540007`)](https://doi.org/10.5281/zenodo.25540007) · Concept DOI [`10.5281/zenodo.25539432`](https://doi.org/10.5281/zenodo.25539432).

## Installing the Agent Skill

Copy `skills/proof4humans/` into your coding agent's skills directory:

- **Antigravity / Gemini:** `~/.gemini/config/skills/proof4humans/SKILL.md`
- **Claude Code:** `~/.claude/skills/proof4humans/SKILL.md`
- **Codex CLI:** `~/.codex/skills/proof4humans/SKILL.md`

Then invoke `/proof4humans` on any frozen Stage-0 `.tex`, `.md`, or `.pdf` manuscript (or arXiv source tarball) and choose `structure-preserving` (default) or `restructuring` mode.

## Running the Deterministic Pre-Check Script

```bash
# Check a Level-3 manuscript against Stage-0 source (with accessibility screen & timeout-guarded pdflatex build)
python scripts/p4h_precheck.py --tex simple.tex --stage0 orig/main.tex --accessibility --build --engine pdflatex

# Check a 16:9 XeLaTeX slide deck (enforcing Trap #20 anti-micro-font guard)
python scripts/p4h_precheck.py --tex deck.tex --slides --build --engine xelatex
```

The script exits with code `0` only if every enabled mechanical and typographic check passes.

## Public Three-Level Companion Examples on Zenodo

All six public bundles below remain unverified AI-generated preprints as stated in their Zenodo disclaimers and serve as working proof-of-concept outputs of the protocol:

| Bundle | Topic | Concept DOI |
|---|---|---|
| `B1` | MULTIFIT exact ratio for all $m$ | [`10.5281/zenodo.25263353`](https://doi.org/10.5281/zenodo.25263353) |
| `B2` | $\Delta$-modular integer programs | [`10.5281/zenodo.25343059`](https://doi.org/10.5281/zenodo.25343059) |
| `B3` | Optimal polygon coverings by equal disks | [`10.5281/zenodo.25368646`](https://doi.org/10.5281/zenodo.25368646) |
| `B4` | Exact split and lattice parity ranks | [`10.5281/zenodo.25158757`](https://doi.org/10.5281/zenodo.25158757) |
| `B5` | Hirsch bound ($d=4, n \in \{13,14\}$) | [`10.5281/zenodo.25343074`](https://doi.org/10.5281/zenodo.25343074) |
| `B6` | Conforti–Cornuéjols conjecture (partial) | [`10.5281/zenodo.25386935`](https://doi.org/10.5281/zenodo.25386935) |

## Disclaimer & License

`Proof4Humans` improves mathematical exposition and screens fidelity with independent adversarial AI audits, but **does not replace human peer review or formal proof kernels**. Code, skill, and scripts in this repository are released under the [MIT License](LICENSE).
