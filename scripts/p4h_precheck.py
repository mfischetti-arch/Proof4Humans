#!/usr/bin/env python3
"""Proof4Humans deterministic mechanical, typographic, and accessibility pre-check (Step 2.5 / Traps #16-#23).

Zero-dependency Python 3.10+ stdlib utility that checks a LaTeX manuscript or
16:9 XeLaTeX slide deck before spending paid cross-family audit tokens:
  1. Timeout-guarded two-pass LaTeX build (--interaction=nonstopmode, Trap #17).
  2. Log audit: 0 errors, 0 undefined refs/cites, 0 overfull boxes, DUP_DEST == 0 (Trap #16).
  3. Label and citation parity against an optional Stage-0 source .tex file (Trap #2).
  4. Stray raw Markdown markup screening outside verbatim/URLs (Trap #9).
  5. Slide legibility guard (--slides): bans \\tiny and aggressive \\resizebox (< 0.75) (Trap #20).
  6. Accessibility guard (--accessibility): screens AI/pseudo-technical buzzwords (Trap #21)
     and dense >=4-word technical noun stacks in titles/headings (Trap #22).

MIT License — Copyright (c) 2026 Matteo Fischetti.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


def strip_comments(tex: str) -> str:
    """Remove unescaped TeX comments line by line."""
    out = []
    for line in tex.splitlines():
        m = re.search(r"(?<!\\)%", line)
        out.append(line[: m.start()] if m else line)
    return "\n".join(out)


def extract_labels(tex: str) -> set[str]:
    return set(re.findall(r"\\label\{([^}]+)\}", strip_comments(tex)))


def extract_citations(tex: str) -> set[str]:
    keys: set[str] = set()
    for grp in re.findall(r"\\cite(?:\[[^\]]*\])*\{([^}]+)\}", strip_comments(tex)):
        for k in grp.split(","):
            k = k.strip()
            if k:
                keys.add(k)
    return keys


def check_markdown_leaks(tex: str) -> list[tuple[int, str]]:
    """Flag obvious stray Markdown **bold** or `backticks` outside comments/math."""
    hits: list[tuple[int, str]] = []
    for idx, raw in enumerate(tex.splitlines(), 1):
        line = re.sub(r"(?<!\\)%.*$", "", raw)
        if re.search(r"\*\*[^*\s][^*]*\*\*", line):
            hits.append((idx, f"possible Markdown bold (**...**): {line.strip()[:80]}"))
        if re.search(r"(?<!`)`[^`\n]{2,40}`(?!')", line) and not re.search(r"``|''", line):
            # Ignore standard TeX left quotes (`word')
            if not re.search(r"`[^`']+'", line):
                hits.append((idx, f"possible Markdown backticks: {line.strip()[:80]}"))
    return hits


def extract_table_count(tex: str) -> int:
    clean = strip_comments(tex)
    return len(re.findall(r"\\begin\{(?:table\*?|longtable)\}", clean))


def check_slide_legibility(tex: str, min_resize_scale: float = 0.75) -> list[tuple[int, str]]:
    """Trap #20 source guard: screen individual \\tiny, explicit <9pt sizes, and single scaling <0.75.

    Complemented by PNG visual inspection for nested or graphical scaling across lines/environments.
    """
    issues: list[tuple[int, str]] = []
    for idx, raw in enumerate(tex.splitlines(), 1):
        line = re.sub(r"(?<!\\)%.*$", "", raw)
        if re.search(r"\\tiny\b", line):
            issues.append((idx, f"banned \\tiny font on slide: {line.strip()[:80]}"))
        for m in re.finditer(r"\\scalebox\{([0-9.]+)\}", line):
            val = float(m.group(1))
            if val < min_resize_scale:
                issues.append((idx, f"\\scalebox{{{val}}} < {min_resize_scale}: {line.strip()[:80]}"))
        for m in re.finditer(r"\\resizebox\{([0-9.]+)\\(?:textwidth|linewidth|columnwidth)\}", line):
            val = float(m.group(1))
            if val < min_resize_scale:
                issues.append((idx, f"\\resizebox scale {val} < {min_resize_scale}: {line.strip()[:80]}"))
        for m in re.finditer(r"\\fontsize\{([0-9.]+)(pt|bp)?\}", line):
            val = float(m.group(1))
            unit = m.group(2) or "pt"
            pt = val * (72.27 / 72.0) if unit == "bp" else val
            if pt < 9.0:
                issues.append((idx, f"\\fontsize{{{val}{unit}}} ({pt:.2f}pt) < 9pt on slide: {line.strip()[:80]}"))
    return issues


_BUZZWORD_RE = re.compile(
    r"\b(?:literature\s+delta|VIPR\s+bridge|certification\s+layer|headline\s+result|"
    r"practical\s+takeaway|operator\s+scaling|payloads?)\b",
    re.I,
)
_HEADING_RE = re.compile(
    r"\\(?:title|(?:sub)*section|paragraph|begin\{(?:theorem|lemma|proposition|corollary)\}\[)([^\]\n{}]+)"
)
_STACK_WORD_RE = re.compile(r"\b(?:[A-Z][a-z]+(?:-[A-Za-z0-9]+)+(?:\s+[A-Z][a-z]+(?:-[A-Za-z0-9]+)*){2,})\b")


def check_accessibility(tex: str) -> list[tuple[int, str]]:
    """Traps #21-#22 deterministic screen: pseudo-technical buzzwords and >=4-word compound headings."""
    issues: list[tuple[int, str]] = []
    for idx, raw in enumerate(tex.splitlines(), 1):
        line = re.sub(r"(?<!\\)%.*$", "", raw)
        for m in _BUZZWORD_RE.finditer(line):
            issues.append((idx, f"Trap #21 pseudo-technical/AI-speak '{m.group(0)}': {line.strip()[:80]}"))
        if _HEADING_RE.search(line):
            for m in _STACK_WORD_RE.finditer(line):
                parts = re.split(r"[\s-]+", m.group(0).strip())
                if len(parts) >= 4:
                    issues.append((idx, f"Trap #22 dense noun stack ({len(parts)} words) '{m.group(0)}': {line.strip()[:80]}"))
    return issues


def run_build(tex_path: Path, engine: str, timeout: int, passes: int) -> dict[str, int | str]:
    cmd = [engine, "--interaction=nonstopmode"]
    if engine in ("pdflatex", "xelatex", "lualatex"):
        # --disable-installer is supported by MiKTeX; omit cleanly if TeX Live rejects it
        test_cmd = cmd + ["--disable-installer", tex_path.name]
    else:
        test_cmd = cmd + [tex_path.name]

    for p in range(passes):
        try:
            proc = subprocess.run(
                test_cmd,
                cwd=tex_path.parent,
                timeout=timeout,
                capture_output=True,
                text=True,
                encoding="latin-1",
            )
            if proc.returncode != 0 and "unrecognized option '--disable-installer'" in (proc.stdout + proc.stderr):
                test_cmd = cmd + [tex_path.name]
                proc = subprocess.run(
                    test_cmd,
                    cwd=tex_path.parent,
                    timeout=timeout,
                    capture_output=True,
                    text=True,
                    encoding="latin-1",
                )
        except subprocess.TimeoutExpired:
            return {"status": f"TIMEOUT after {timeout}s on pass {p + 1}", "errors": 1}

    log_path = tex_path.with_suffix(".log")
    if not log_path.exists():
        return {"status": "MISSING_LOG", "errors": 1}

    log = log_path.read_text(encoding="latin-1", errors="replace")
    errs = len(re.findall(r"^!", log, re.M))
    undef = len(re.findall(r"Warning: (?:Reference|Citation).*undefined", log))
    over = len(re.findall(r"Overfull \\[hv]box", log))
    under = len(re.findall(r"Underfull \\[hv]box", log))
    dup = len(re.findall(r"destination with the same identifier", log))
    m_pages = re.search(r"Output written on [^\(]+\((\d+) pages?", log)
    pages = int(m_pages.group(1)) if m_pages else -1
    return {
        "status": "OK" if (errs == 0 and undef == 0 and over == 0 and dup == 0) else "FAIL",
        "pages": pages,
        "errors": errs,
        "undef": undef,
        "overfull": over,
        "underfull": under,
        "dup_dest": dup,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Proof4Humans deterministic Step-2.5 pre-check")
    ap.add_argument("--tex", required=True, type=Path, help="Target .tex file to inspect")
    ap.add_argument("--stage0", type=Path, help="Optional unmodified Stage-0 .tex file for label/cite parity")
    ap.add_argument("--slides", action="store_true", help="Enable Trap #20 anti-micro-font slide guard")
    ap.add_argument("--accessibility", action="store_true", help="Enable Traps #21-#22 buzzword & noun-stack screen")
    ap.add_argument("--min-scale", type=float, default=0.75, help="Minimum allowed resize/scale factor on slides")
    ap.add_argument("--build", action="store_true", help="Run timeout-guarded LaTeX build and inspect .log")
    ap.add_argument("--engine", default="pdflatex", choices=["pdflatex", "xelatex", "lualatex"])
    ap.add_argument("--timeout", type=int, default=30, help="Per-pass compile timeout in seconds (Trap #17)")
    ap.add_argument("--passes", type=int, default=2, help="Number of LaTeX compilation passes")
    args = ap.parse_args()

    if not args.tex.exists():
        print(f"[ERROR] File not found: {args.tex}", file=sys.stderr)
        return 2

    tex = args.tex.read_text(encoding="utf-8", errors="replace")
    failures = 0

    # 1. Markdown leaks (Trap #9)
    md_hits = check_markdown_leaks(tex)
    if md_hits:
        failures += 1
        print(f"[FAIL] Markdown leaks ({len(md_hits)}):")
        for ln, msg in md_hits[:10]:
            print(f"  L{ln}: {msg}")
    else:
        print("[PASS] Markdown leak check: 0 hits")

    # 2. Label / Citation parity vs. Stage 0 (Trap #2)
    if args.stage0:
        if not args.stage0.exists():
            print(f"[ERROR] Stage-0 file not found: {args.stage0}", file=sys.stderr)
            return 2
        s0 = args.stage0.read_text(encoding="utf-8", errors="replace")
        missing_labels = sorted(extract_labels(s0) - extract_labels(tex))
        missing_cites = sorted(extract_citations(s0) - extract_citations(tex))
        s0_tables = extract_table_count(s0)
        tex_tables = extract_table_count(tex)
        table_mismatch = tex_tables != s0_tables
        if missing_labels or missing_cites or table_mismatch:
            failures += 1
            print(
                f"[FAIL] Stage-0 parity: {len(missing_labels)} missing labels, "
                f"{len(missing_cites)} missing cites, tables {tex_tables}/{s0_tables}"
            )
            if missing_labels:
                print(f"  Missing labels: {', '.join(missing_labels[:15])}")
            if missing_cites:
                print(f"  Missing cites:  {', '.join(missing_cites[:15])}")
        else:
            print(
                f"[PASS] Stage-0 parity: {len(extract_labels(s0))} labels, "
                f"{len(extract_citations(s0))} citations, {tex_tables}/{s0_tables} tables preserved"
            )

    # 3. Slide legibility (Trap #20)
    if args.slides:
        slide_issues = check_slide_legibility(tex, min_resize_scale=args.min_scale)
        if slide_issues:
            failures += 1
            print(f"[FAIL] Slide legibility (Trap #20, {len(slide_issues)} issues):")
            for ln, msg in slide_issues[:15]:
                print(f"  L{ln}: {msg}")
        else:
            print(f"[PASS] Slide legibility (Trap #20): no \\tiny, no scale < {args.min_scale}, no font < 9pt")

    # 3b. Accessibility guard (Traps #21-#22)
    if args.accessibility:
        acc_issues = check_accessibility(tex)
        if acc_issues:
            failures += 1
            print(f"[FAIL] Accessibility screen (Traps #21-#22, {len(acc_issues)} issues):")
            for ln, msg in acc_issues[:15]:
                print(f"  L{ln}: {msg}")
        else:
            print("[PASS] Accessibility screen (Traps #21-#22): 0 buzzwords / dense compound headings")

    # 4. Timeout-guarded build + log check (Traps #16, #17)
    if args.build:
        res = run_build(args.tex, engine=args.engine, timeout=args.timeout, passes=args.passes)
        if res["status"] != "OK":
            failures += 1
            print(f"[FAIL] LaTeX build ({args.engine}): {res}")
        else:
            print(
                f"[PASS] LaTeX build ({args.engine}): {res['pages']} pp. | "
                f"ERR={res['errors']} UNDEF={res['undef']} OVF={res['overfull']} "
                f"UDF={res['underfull']} DUP_DEST={res['dup_dest']}"
            )

    print(f"\nPRECHECK_VERDICT: {'PASS' if failures == 0 else 'FAIL'} ({failures} failed gate(s))")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
