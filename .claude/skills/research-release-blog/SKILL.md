---
name: research-release-blog
description: Turn a mid-stage or late-stage research project into a publication-style, self-contained HTML algorithm release blog (Physical Intelligence / Distill.pub style) with bespoke inline SVG diagrams, artifact-sourced metrics, embedded real visual proofs, claim-to-evidence mapping, and a paper-writing blueprint. Use when the user feels lost in complex experiments, wants to clarify what a project actually discovered and claims, asks to write an HTML blog imitating an algorithm release post with polished figures, or wants to bridge mid/late-stage research findings into a paper draft (triggers include "算法发布 blog", "research blog", "写个 html 梳理项目", "理清 claim 和实验", "project page").
---

# Research Release Blog

Distill a complex mid- or late-stage research project into a **single, offline, publication-grade HTML release blog** (inspired by Physical Intelligence / Distill.pub / Anthropic Research). The page serves three purposes simultaneously:
1. **Un-confuse the researcher**: compress weeks of scattered experiments into one coherent narrative (Problem → Claims → Algorithm → Experimental Proof → Paper Blueprint).
2. **Stress-test every claim**: bind each claim directly to artifact-sourced numbers, controls, statistical tests, and honest boundaries.
3. **Accelerate paper writing**: produce camera-ready narrative framing, formula blocks, reviewer-objection rebuttal tables, and vector SVG figures reusable in manuscripts.

## Workflow

Execute these six steps in order. Never fabricate numbers or skip visual verification.

### Step 1: Audit Ground-Truth Artifacts First
Read the project's core synthesis documents (`THESIS.md`, `LAB.md`, `RESULTS*.md`, `README.md`) and raw experiment artifacts (`exp/*.json`, logs, tables) before outlining a single section.
- Extract **exact verified metrics** (counts, means, Wilson CIs, paired McNemar / Fisher $p$-values, secondary metrics such as occlusion rate, compute cost, step counts).
- Hunt for **counter-intuitive paradoxes** hidden in the raw JSONs (e.g., a control beats the method on a proxy metric like visibility or loss, yet loses on task success — these become the strongest hero evidence).
- Locate **real visual evidence** already on disk (simulation frames, robot rollouts, error maps, failure vs. success pairs in `.webp`/`.png`/`.jpg`) to embed inline as base64 data URIs.

### Step 2: Distill the Narrative Spine (5-Section Arc)
Structure the blog into five crisp sections with zero filler:
1. **Hero & TL;DR KPI Strip**: One punchy title (`Catchy Insight: Subtitle`), 2-sentence abstract, metadata badges (backbones, benchmarks, artifact anchor), and 4 high-contrast KPI cards.
2. **§01 Problem & Intuition**: Explain the single root problem in plain language so a reader grasps it in 30 seconds. Pair a 3-panel conceptual teaser SVG (**Figure 1**: Baseline failure vs. Naive/Proxy trap vs. Our method) with real side-by-side visual evidence when available.
3. **§02 Core Claims (3–5 Claim Cards)**: State each paper-ready claim cleanly (`Problem Reframing`, `Method/Paradigm`, `Key Algorithmic Insight`, `Generalization/Scaling`), with an attached green **Empirical Proof** strip citing exact numbers and $p$-values.
4. **§03 Algorithm Deep-Dive**:
   - **Architecture & Data-Flow Diagram SVG (Figure 2)**: Show training pipeline (top) and test-time deployment (bottom) in one glance.
   - **3-Step Plain-Language Breakdown + Dark-Theme Math Box**: Present clean, exact objectives/formulas ready to lift into Paper Section 3.
   - **Mechanism / Ablation Spotlight (Figure 3)**: Visually explain *why* an obvious alternative fails (e.g., representation distortion, negative gradient collapse, OOD shift) paired with the ablation chart + 95% confidence intervals.
5. **§04 Experimental Proofs (Data-Driven SVGs + Clean Tables)**: Group results by which Claim they prove (Main Benchmark, Mechanism/Intrinsic Metric, Scaling & Cross-Domain Transfer). Every chart must read directly from raw artifact JSONs via a generator script — never hardcode stale numbers.
6. **§05 Paper-Writing Blueprint**:
   - **Reviewer Attack → Evidence Rebuttal Table**: List the 4–5 sharpest reviewer objections and map each to the exact control experiment and paper section.
   - **Honest Limitations & Camera-Ready Sprint Checklist**: Name real weaknesses (under-trained subsets, low-$n$ tests, physical/sensor bottlenecks) and concrete next runs.
   - **Draft Title & BibTeX Block**.

### Step 3: Build via a Reproducible Python Generator
Write a small generator script (e.g., `build_blog.py`) that:
1. Loads `assets/blog_shell.html` (or copies its CSS/layout design) and injects content via safe `@@PLACEHOLDER@@` string replacement — **avoid Python f-strings over CSS/HTML/JS** to prevent `{}` escaping bugs.
2. Reads all numbers dynamically from the project's JSON/CSV experiment artifacts.
3. Base64-encodes real comparison images so the final `.html` is **100% self-contained and offline-readable** (zero external CDNs, fonts, or broken relative paths).
4. Generates every conceptual diagram and data chart as **bespoke inline `<svg viewBox="0 0 980 ...">`** following [references/design-system.md](references/design-system.md).

### Step 4: Enforce Visual Craftsmanship (Read Before Drawing SVGs)
Before writing SVG code, read [references/design-system.md](references/design-system.md) for the exact editorial palette, card layout tokens, and SVG anti-overlap rules (box padding, `paint-order: stroke` label halos, coordinate budgets, and Wilson CI whiskers).

### Step 5: Mandatory Browser Visual Audit & Polish
Never ship an uninspected HTML blog. After generating the file:
1. Open the local `file://` HTML in a real browser (`browser.open`) at desktop width (`~1365×768`).
2. Verify via DOM evaluation: `scrollWidth <= clientWidth` (zero horizontal overflow), all `<svg>` elements rendered with non-zero bounding boxes, and all `<img>` elements have `complete === true` and `naturalWidth > 0`.
3. Capture screenshots scrolled to **Hero + every `<figure>` card** and inspect them visually for:
   - Text overflowing or touching rounded box borders;
   - Dashed reference lines cutting through value labels;
   - Overlapping bar annotations or cramped axis ticks.
4. Fix every visual flaw in the generator script, rebuild, and re-screenshot the patched figures to confirm perfection.

### Step 6: Deliver & Sync
- Save the standalone `.html` at the project root (e.g., `blog_<topic>.html`) and mirror to the user's note vault (e.g., Obsidian) if the project tracks one.
- Report exact file paths, figure inventory, verified metrics, and browser audit outcomes concisely.

## Bundled Resources
- **HTML/CSS Starter Shell**: `assets/blog_shell.html` — Copy or load this self-contained editorial template (reading progress bar, sticky nav, KPI grid, claim cards, math box, responsive tables, callouts, BibTeX block).
- **Design & SVG Craftsmanship Guide**: [references/design-system.md](references/design-system.md) — Load before generating SVGs and styling figures to guarantee publication-grade typography, color harmony, and zero label collisions.
