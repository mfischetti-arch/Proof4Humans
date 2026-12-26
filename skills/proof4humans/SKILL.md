---
name: proof4humans
description: >-
  Three-level human-facing mathematical exposition protocol (Proof4Humans / #proof4humans, v2.3):
  Stage-0 frozen source -> Step 1 blurred blueprint encoding (Light) -> Step 2 fresh-context
  simple-first decoding (Med, Simplicity-First License + Rules 1-12 + Anti-Appendix-Dump) ->
  Step 2.5 mandatory mechanical, typographic, visual, and zero-context Cold-Reader pre-check ->
  Step 3 parallel cross-family read-only audit #1 (High + Max vs. unmodified Stage 0) -> Step 4
  clarity-preserving surgical repair -> Step 5 targeted diff-based verification audit #2+ and
  Cold-Reader/bloat check until 0B/0M & BLOAT_CHECK: PASS, followed optionally by parallel
  Level-1 Talk Slides (12-16 pp.) and Level-2 Guided Proof Walkthrough (18-22 pp., audited by
  Max to 0B/0M). Includes 23 phase-specific traps.
  Use strictly after proof discovery and primary verification to turn dense informal LaTeX,
  Markdown, or PDF proofs into clearer, more checkable mathematics while screening against fidelity loss.
---

# `/proof4humans` (v2.3) — Making AI-Generated Mathematics Easier to Read and Harder to Misread

> **Core mechanism:** Separate *stylistic forgetting* from *logical verification*. A lightweight **Encoder** compresses the frozen input into a structured logical blueprint (`blueprint.md`), discarding tangled syntax while locking theorem statements and invariants; a fresh **Writer** drafts cleanly (`simple.tex`) under twelve mathematical writing rules; a **zero-context Cold Reader** screens pages 1–4 for jargon, compound-noun stacks, and premature implementation clutter without seeing Stage 0 or code; and two independent read-only **Auditors** compare `simple.tex` directly against the unmodified Stage-0 source until reaching `0B/0M | BLOAT_CHECK: PASS`.

---

## 0. Stage-0 Boundaries, Privacy & Model Assignment

- **Frozen Stage-0 input (`YY`):** Runs strictly *after* proof discovery and primary verification are complete. Input may be a `.tex`, `.md`, or `.pdf` file, or a multi-file arXiv tarball.
  - **Multi-file tarballs:** Inspect *every* included `.tex` file (tables, macros, bibliography); copy verbatim data tables and bibliography entries into the output directory rather than retranscribing them.
  - **Read-only rule:** NEVER overwrite or silently edit Stage 0. Write all outputs into a dedicated subfolder (e.g., `p4h_out/`) so unmodified Stage 0 stays intact as the audit oracle.
- **Privacy & embargo:** For unpublished or collaborator-embargoed drafts, keep all artifacts strictly local; never send private manuscripts to third-party public endpoints that do not meet confidentiality rules, and never leak local filesystem paths or private identifiers into external bundles.
- **Honest verification disclosure & Third-Party Paper Mode:** Always state plainly what machines versus human specialists checked. When rewriting a third-party research paper into Master's-level lecture notes, place a prominent Page-1 attribution box naming the original authors and arXiv/DOI identifier, and isolate any genuine typos found in the source inside a separate **Upstream Errata Appendix (`tab:errata`)** without silently patching Stage 0.

### Asymmetric Three-Family Model Assignment

Map the four functional roles onto four capability tiers across three independent provider families whenever available (`Light`, `Med`, `High`, `Max` denote *distinct model tiers*, not merely effort knobs of one model):

| Functional Role | Recommended Tier & Family | Responsibility |
|---|---|---|
| **Encoder** | `Light` (Family 1) | Step 1 blurred blueprint (`blueprint.md`) + initial upstream errata ledger |
| **Writer** | `Med` (Family 1) | Step 2 fresh-context draft (`simple.tex`), Step 2.5 pre-check, Step 4 surgical repair, optional slide decks |
| **Auditor 1** | `High` (Family 2) | Steps 3 & 5 read-only adversarial audit vs. unmodified Stage 0 |
| **Auditor 2** | `Max` (Family 3) | Steps 3 & 5 read-only adversarial audit vs. unmodified Stage 0 + Level-2 walkthrough audit |

- **Effort & process isolation:** Run all tiers at `high` reasoning effort for routine or lecture-note builds; escalate Auditors to `xhigh` for flagship public releases. Invoke external CLI auditors via clean headless subprocesses inside read-only sandboxes with local user-profile settings disabled (e.g., `--setting-sources ""` on CLI tools that support it).
- **Why two independent auditor families:** Empirically across multi-auditor benchmarks, one auditor family repeatedly catches critical mathematical blockers missed by the other (`0B` vs. `1B`/`4B`/`11B`), while the second catches dropped priority attributions and editorial/pedagogical slips.
- **Single-provider fallback:** If only one provider subscription is available, use fresh isolated sessions for drafting vs. auditing and explicitly disclose the reduced cross-family orthogonality.

---

## 1. Level 3 — Complete Readable Manuscript (`simple.pdf`, Six-Step Loop)

Always produce and lock the complete readable manuscript **first** via the six-step loop:

### Step 1 — Blurred Blueprint Encoding (`blueprint.md`) — Encoder (`Light`)
- **Select blur mode first (ask the user if unspecified):**
  - `structure-preserving` *(default for published or collaborative papers)*: strip tangled phrasing while preserving section order, theorem sequence, and the `\label{...}` inventory for easy side-by-side verification.
  - `restructuring` *(for raw, unstructured AI drafts)*: authorize reordering dependencies, factoring repeated cases into cleaner lemmas, and routing routine calculations to an appendix while keeping the lemma dependency graph strictly acyclic.
- Read the complete unmodified Stage-0 input and write `blueprint.md` (typically `1,800–6,000` words on full papers; never `<900` words on a full proof; `~1,050` words on short proof slices):
  - **Part I — Logical Skeleton:** exact theorem/lemma/corollary statements (preserving every quantifier, domain, inequality sense, and boundary hypothesis), proof dependency structure, explicit representation bridges, and planned small worked examples.
  - **Part II — Exact Inventory & Upstream Errata Ledger:** complete list of `\label`, custom macros, `\cite` keys, verbatim table/bib files, verification certificate names, and any candidate typos spotted in Stage 0 (never patched silently).
- Verify Traps `#1–#4` and `#12` before closing Step 1.

### Step 2 — Fresh-Context Simple-First Decoding (`simple.tex`) — Writer (`Med`)
Open a **fresh Writer session** seeing only `blueprint.md` plus verbatim Stage-0 tables and bibliography entries. Draft `simple.tex` under a **Simplicity-First License** (linear prose targeting `18–25` words/sentence, zero stacked nested parentheticals, no repetitive *"Section roadmap"* banners or QA hype), an **Anti-Appendix-Dump** policy (structured lookup tables instead of walls of appendix prose), and **Twelve Mathematical Writing Rules**:

1. **Top-down orientation before algebra:** Open every major section and non-trivial proof (`>15` lines) with `2–4` plain sentences stating the goal, why the naive attempt stalls, and what idea resolves it.
2. **Motivate every auxiliary object before naming it:** State the structural or inductive role of an auxiliary variable set, polynomial, or lifted polyhedron in one sentence before introducing its symbol.
3. **State representation bridges explicitly:** Whenever switching language (polyhedra <-> probability distributions, cuts <-> flows, primal LP <-> polar), state the exact equivalence once.
4. **Insert tiny exact-rational examples and selective diagrams where intuition stalls:** Add self-contained `3–8` line concrete examples verified in exact rational arithmetic (Python `fractions.Fraction`, zero floats). Where a geometric, combinatorial, or algorithmic mechanism benefits visually, add `1–2` clean illustrative TikZ figures (never decorative clutter), verifying plotted coordinates numerically and inspecting rendered PNGs in Step 2.5.
5. **Impose hierarchy and factor repetitive cases:** Spend prose on load-bearing steps, unpack telegraphic jumps, factor equivalent subcases into a single lemma or table, and break monolithic paragraphs.
6. **Draw a sharp line between paper proofs and machine certificates:** State plainly what is proved on paper versus verified by exact-rational scripts, SAT/RUP certificates, or Lean 4 modules, citing exact filenames and theorem names.
7. **Keep informal summaries, analogies, and hedges logically faithful (anti-compression):** Never trade a load-bearing hypothesis, quantifier, inequality sense, sufficiency-vs.-necessity distinction, exact denominator, or author caveat for a punchier heading or summary, and always mark analogies explicitly as analogies.
8. **Write in the reader's mathematical vocabulary (anti-encyclopedic drift):** Calibrate prose to a working mathematician's background; remove unnecessary CS/ML/QA jargon or define any indispensable external term in plain mathematics first.
9. **Define every local technical term at first use:** Never introduce locally coined terminology or compressed labels (e.g., *"strict fixed-normal dual bounds"*, *"absorbed valid cuts"*) in the Abstract, Introduction, or headings before defining them in plain mathematics. Use transparent plain-English paraphrases in the Abstract and opening overview (*"valid inequalities with slightly perturbed coefficients"*).
10. **Prefer simple academic English — ban undefined pseudo-technical buzzwords (Trap `#21`):** Eliminate vague phrases that sound technical without carrying an established mathematical definition, as well as AI/consultant clichés (e.g., *"literature delta"*, *"VIPR bridge"*, *"certification layer"*, *"headline result"*, *"practical takeaway"*, *"payload"*, *"contract"*, *"arm"*). Say directly what you mean (*"comparison with prior work"*, *"how to build a VIPR proof from the multipliers"*).
11. **Avoid dense cumulations of technical terms (`<= 3` modifiers, Trap `#22`):** Ban chains of `>= 4` consecutive technical or hyphenated modifiers before a head noun in titles, theorem names, headings, and prose (e.g., *"Upward-Only Negated-Accumulation Dual Soundness"*). Unpack them naturally with prepositions (*"soundness of dual bounds via upward-rounded sums"*).
12. **Separate general ideas, implementation details, and numerical results (Trap `#23`):** Keep three layers cleanly decoupled: (a) *Opening / Idea sections* present pure mathematical ideas and at most one tiny worked example — zero `.py`/`.json` filenames, zero code flags, zero benchmark tables; (b) *Implementation section* covers floating-point guards, data structures, and software pointers; (c) *Experiments section* presents benchmark tables and empirical metrics.

### Step 2.5 — Mandatory Mechanical, Typographic, Visual, and Cold-Reader Pre-Check — Writer (`Med`)
**Never spend audit tokens until Step 2.5 passes 100%.** Run `scripts/p4h_precheck.py --accessibility` comparing `simple.tex` against Stage 0:
- Timeout-guarded build (`timeout=30s`, `--interaction=nonstopmode --disable-installer`, Trap `#17`).
- Zero LaTeX errors, zero undefined refs/citations, zero overfull boxes, and zero duplicate `hyperref` destinations (`DUP_DEST == 0`, Trap `#16`).
- Shim legacy `xtab`/`supertabular` tables cleanly onto `longtable`, placing counter/anchor tweaks strictly *before* `\begin{longtable}` (Traps `#14`, `#17`).
- Render Page 1, every newly drawn TikZ figure, and the rewrite's appendices to PNG and inspect visually for label/tick collisions (Trap `#13`).
- Screen self-audit checklist against Traps `#5–#9`, `#15`, `#19`, and `#21–#23`.
- **Mandatory Zero-Context Cold-Reader Pass:** Because Auditors 1 & 2 read `simple.tex` alongside Stage 0 and source code, they already know the project's internal vocabulary and become blind to *audit-driven compound-noun creep* (where Step-4 repairs compress referee caveats into dense 4-word labels). Run a fresh Cold-Reader session given **ONLY** Pages 1–4 of `simple.tex` (NO Stage 0, NO code, NO prior audits) to flag: (a) any technical term used before definition, (b) any undefined pseudo-technical phrase or AI-speak (Trap `#21`), (c) any noun stack of `>= 4` technical modifiers (Trap `#22`), and (d) any code/benchmark intrusion into conceptual idea sections (Trap `#23`). Any unresolved hit forces `BLOAT_CHECK: FAIL` even at `0B/0M`.

### Step 3 — Parallel Cross-Family Audit #1 (Read-Only vs. Stage 0) — Auditors 1 & 2 (`High` + `Max`)
Run Auditor 1 and Auditor 2 in parallel, read-only, comparing `simple.tex` directly against unmodified Stage 0 on the **six-point rubric**:
1. Statement & quantifier invariance (zero dropped hypotheses, zero unproved strengthenings, zero sufficiency/necessity flips).
2. Proof-step completeness and non-circularity.
3. Independent exact-arithmetic recomputation of every worked example.
4. Complete `\label`, `\ref`, `\eqref`, `\cite`, figure, and table parity with Stage 0.
5. Rule-7 fidelity of all newly added summaries, roadmaps, headings, analogies, and caveats.
6. Strict separation of upstream source errata (logged separately, never silently patched).

Grade every finding as **Blocker (`B`)**, **Major (`M`)**, or **Minor (`m`)**, check for defensive bloat, and conclude with:
`VERDICT: XB / YM / Zm | BLOAT_CHECK: PASS|FAIL`

### Step 4 — Clarity-Preserving Surgical Repair — Writer (`Med`)
Fix **100% of `B` and `M`** findings (plus clean `m` items) under a strict non-bloating constraint:
- Insert missing hypotheses or quantifiers inline in `3–10` plain words; never tack on stacked parenthetical caveats.
- Route secondary edge checks or provenance details to compact structured Appendix rows.
- Re-check edited lines for fresh overclaims or bloat regressions (Trap `#10`) and re-run Step 2.5 build checks.

### Step 5 — Targeted Verification Audit #2+ and Cold-Reader / Bloat Check — Auditors 1 & 2 (`High` + `Max`)
Scope Verification Audit `#2+` to the previous round's reports, the unified diff (`v_{k-1} -> v_k`), and the full `simple.tex` (consulting Stage 0 on touched or disputed blocks), plus a regression, Cold-Reader (Rules 9–12 / Traps `#19`, `#21–#23`), and bloat check confirming zero Step-4 compound-noun creep. Repeat Steps 4–5 until **both auditors certify `0B/0M | BLOAT_CHECK: PASS`** and the zero-context Cold-Reader pass is clean.

---

## 2. Optional Companion Slide Decks (Generated in Parallel After Level-3 Lock)

Once `simple.pdf` is double-locked at `0B/0M`, optionally generate two 16:9 XeLaTeX companion decks in parallel:

- **Level 1 — Blackboard-Talk Slides (`12–16` pp., `Med`):** Slide 1 carries an honest verification cover box (and Concept DOI / third-party attribution; never an invented conference venue); one load-bearing idea per slide; at least one small verified worked example with vector diagrams; and a dedicated `20`-minute *"where to poke first"* slide naming the `2–3` most critical lemmas by exact theorem/section/equation number. Verify `100%` of rendered PNGs (dual `High + Max` audit for flagship releases).
- **Level 2 — Guided Proof Walkthrough (`18–22` pp., `Med` + `Max`):** Step-by-step walkthrough of proof architecture, key inequalities, and worked examples. Inspect PNGs in batches of `4–5` per turn after a 1-minute hypothesis pre-check (Trap `#18`), and audit with `Max` alone until `0B/0M`.
- **Slide Legibility & Anti-Overpacking Guard (Trap `#20`):** Explicitly ban `\tiny` and aggressive `\resizebox` shrinking (`< 0.75`) on slides. Keep body text and diagram labels legible (`>= 9pt`) and split dense derivations across two frames instead of cramming one slide; enforce deterministically with `scripts/p4h_precheck.py --slides`.

---

## 3. Catalog of 23 Phase-Specific Traps

| # | Phase | Observed Failure Mode | Preventive Control |
|---|---|---|---|
| 1 | Step 1 | Quantifier truncation (e.g., dropping $i' \le m$) | Copy all theorem statements and quantifiers verbatim into `blueprint.md`. |
| 2 | Step 1 | Label, citation, or macro erosion across files | Automated parity check of all `\label`, `\cite`, and tables vs. Stage 0. |
| 3 | Step 1 | Over-blurring (`<900` words) losing proof structure | Blur style only, never logical dependencies (`1.8k–6k` words on full papers). |
| 4 | Step 1 | Direction or sign inversion ($P_r$/$Q_c$, $\le$/$\ge$) | State orientation, dual sign conventions, and inequality sense explicitly. |
| 5 | Step 2/2.5 | Roadmap overclaiming (observed audit blocker) | Cross-check every informal roadmap sentence against its theorem hypotheses. |
| 6 | Step 2/2.5 | Boundary, base-case, or tie-breaking slips | Audit strict vs. weak inequalities, base cases, and tie rules explicitly. |
| 7 | Step 2/2.5 | Symbol reuse and nested `(i)–(iii)` label clashes | Maintain disjoint notation; never reuse an index or item label in one proof. |
| 8 | Step 2/2.5 | Unqualified thresholds or empty index ranges | Restrict summation/index ranges and positivity thresholds explicitly. |
| 9 | Step 2/2.5 | Hand-waving filler or raw Markdown (`*...*`) leaks | Ban filler transitions; regex-screen LaTeX for stray Markdown markup. |
| 10 | Step 4 | Repair overclaim or inline bloat / noun-stack creep | Keep inline fixes to `3–10` plain words; re-audit edited lines + Cold-Reader check. |
| 11 | L1/L2 Slides | Dropped slide hypotheses, clipping, or embargo leaks | Full PNG visual check; explicit `"see Thm. X"` pointers; zero private names. |
| 12 | Step 1/2 | Silently patching upstream source typos | Preserve source faithfully; log upstream issues separately in `tab:errata`. |
| 13 | Step 2.5 | TikZ axis-tick, arrow, or label overlap | Render every TikZ figure to PNG and visually inspect before auditing. |
| 14 | Step 2.5 | Legacy `xtab`/`supertabular` build breakage | Normalize legacy multi-page tables via clean `longtable` shims. |
| 15 | Step 2/3 | Pedagogical over-promising, roadmap banners, QA hype | Remove repetitive roadmap banners and slogans; preserve author hedges. |
| 16 | Step 2.5 | Duplicate `hyperref` PDF destinations | Grep `.log` for `destination with the same identifier` (`DUP_DEST == 0`). |
| 17 | Step 2.5/4 | `\Misplaced \omit` `pdflatex` hang | Wrap builds in `timeout=30s`; place counter tweaks *before* `\begin{longtable}`. |
| 18 | L2 Slides | 1-PNG/turn prompt-cache cost blowup | Batch `4–5` slide PNGs per turn after a 1-minute automated pre-check. |
| 19 | Step 2/2.5 | Undefined abstract codes or locally coined terms | Define every local technical term at first use; Abstract uses plain math only. |
| 20 | L1/L2 Slides | Micro-font overpacking (`\tiny`, `\resizebox < 0.75`) | Ban `\tiny` and aggressive scaling via pre-compile check; labels `>= 9pt`; split dense slides. |
| 21 | Step 2/2.5/5 | Undefined pseudo-technical buzzwords & AI-speak | Ban *"literature delta"*, *"VIPR bridge"*, *"certification layer"*, *"payload"*, *"arm"*, *"contract"*; use simple English. |
| 22 | Step 2/4/5 | Dense technical noun stacks (`>= 4` modifiers) | Cap noun stacks at `<= 3` modifiers; unpack titles/headings with prepositions (`--accessibility` + Cold Reader). |
| 23 | Step 2/2.5/5 | Interleaving general ideas, code details & numbers | Separate cleanly: Ideas (zero filenames/flags/tables) -> Implementation -> Numerical Experiments. |

---

## 4. Packaging & Release Hygiene

Before sharing or archiving a completed kit:
1. Delete transient LaTeX files (`*.aux`, `*.log`, `*.out`, `*.toc`, `*.fls`, `*.fdb_latexmk`, `*.synctex.gz`).
2. Keep pre-audit `blueprint.md` and intermediate audit logs out of public/external release bundles; archive intermediate rounds locally if needed.
3. Verify zero local path leaks and valid archive integrity (`testzip() == None`) before uploading or sharing.
