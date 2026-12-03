# Research Release Blog — Design System & SVG Craftsmanship

## Contents
1. Editorial Color Palette & Typography
2. Page Component Conventions
3. Bespoke Inline SVG Rules (Anti-Overlap Checklist)
4. Standard Figure Archetypes for Research Blogs
5. Browser Verification Checklist

---

## 1. Editorial Color Palette & Typography

Follow a restrained **Physical Intelligence / Distill.pub** editorial light aesthetic:

| Role | Hex | Usage |
|---|---|---|
| Page Canvas | `#fafaf9` | Warm alabaster background (`--bg`) |
| Card Surface | `#ffffff` | Figure cards, tables, KPI cards (`--surface`) |
| Primary Ink | `#0f172a` / `#111827` | Display headings, bold numbers |
| Body Ink | `#374151` | Prose paragraphs |
| Muted Ink | `#6b7280` | Captions, axes, metadata |
| Border | `#e5e7eb` / `#cbd5e1` | Subtle dividers and figure frames |
| **Ours / Primary Method** | `#059669` (fill `#ecfdf5`, border `#6ee7b7`) | Emerald — always reserve for the proposed method |
| **Strong / Proxy Control** | `#d97706` (fill `#fffbeb`, border `#fcd34d`) | Amber — visibility/proxy/competing baseline |
| **Secondary / Self-Sup / Auxiliary** | `#2563eb` (fill `#eff6ff`, border `#93c5fd`) | Cobalt blue — self-supervised, ablation, Stage 1 |
| **Failure / Distortion / Warning** | `#dc2626` (fill `#fef2f2`, border `#fca5a5`) | Coral red — failure mode, negative-gradient bug |
| **Baselines / Reference** | `#64748b`, `#94a3b8` | Cool slates — vanilla SFT, static, random, upper bound |

**Typography stack (offline-safe, zero external font fetches):**
- Display headings (`h1`, `h2`): `Georgia, "Noto Serif SC", "Songti SC", serif`
- Body & SVG labels: `-apple-system, BlinkMacSystemFont, "Inter", "PingFang SC", "Microsoft YaHei", sans-serif`
- Formulas, IDs, code, metrics: `"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace`

**Consistent Color Semantics Across All Figures:** Assign each method ONE fixed hex color across Figures 1–6 and Tables (e.g., Ours = `#059669`, Proxy Control = `#f59e0b`, Vanilla = `#64748b`). Never swap colors between figures.

---

## 2. Page Component Conventions

- **Max reading width**: `980px` centered container so prose stays scannable and 960–980px SVGs render at crisp ~1:1 pixel ratio.
- **Sticky top bar**: Brand dot + 5 anchor links (`Core Problem`, `Claims`, `Algorithm`, `Experiments`, `Paper Blueprint`) plus a 3px top scroll progress bar.
- **KPI Strip (4 cards)**: 2 highlighted emerald cards for headline wins, 2 neutral cards for key ablations/transfers. Always put the exact denominator or baseline delta in the sub-label.
- **Claim Cards (2×2 grid)**: Each card has `CLAIM N · Category`, bold 1-sentence claim headline, 2-line mechanism explanation, and a shaded bottom **Empirical Proof** bar with exact numbers and $p$-values.
- **Dark Math Box (`#0f172a`)**: Monospace formulas with emerald/blue/amber span highlights and `#94a3b8` comment lines explaining every term — avoids external MathJax/KaTeX dependencies while looking sharp offline.
- **Callout Boxes**: Left-bordered cards (`red` for root-cause bug/failure discoveries, `blue` for supplementary controlled checks, `amber` for honest limitations & next steps).
- **Tables**: Right-align numeric columns, left-align method names, highlight the proposed method row with `.ours` (`#ecfdf5` fill + `#a7f3d0` borders).

---

## 3. Bespoke Inline SVG Rules (Anti-Overlap Checklist)

Every SVG must look like a hand-crafted vector figure in a top conference paper:

1. **Standard `viewBox`**: Use `viewBox="0 0 960 H"` or `viewBox="0 0 980 H"` with `style="width:100%;height:auto;display:block"`. Never use fixed pixel widths on `<svg>`.
2. **Estimate text width before placing inside boxes**:
   - Approximate width: Latin/digit char `≈ 0.58 × font_size`, CJK char `≈ 1.0 × font_size`.
   - Leave at least `12px` horizontal padding inside every rounded `<rect>` badge or formula box.
   - If a summary line approaches box width, drop `font-size` by 1.5–2pt or split into two lines.
3. **Layer order (`z-index` via DOM order)**:
   - Draw background panels and grid lines **first**.
   - Draw dashed reference lines (e.g., mean line) **before** bars and data labels.
   - Apply a background-matched text halo on labels that might cross grid/reference lines:
     `style="paint-order:stroke;stroke:#f8fafc;stroke-width:4px;stroke-linejoin:round"`
4. **Never place annotations on top of scene objects**:
   - In conceptual diagrams, position callout text above/beside obstacles with explicit leader arrows rather than overlapping dashed regions.
5. **Statistical rigor on data charts**:
   - Include **95% Wilson confidence interval whiskers** on binary success-rate ablation bars (`lo, hi` computed analytically in Python).
   - Annotate exact bar values directly above/beside bars (`font-weight="700"`), and mark zero-height bars with a thin `2px` baseline stub (`opacity="0.45"`) so the method is visibly present.
6. **Legend discipline**:
   - Keep legend entries on 1–2 clean horizontal rows at the top of the chart; never collide with the tallest bar's numeric label (`max_y` should be at least `1.15×` the highest plotted bar).
7. **Self-contained only**:
   - Zero external `<image href="http...">`, zero `<foreignObject>`, zero scripts inside SVGs. Use unique `<defs>` marker IDs per figure (`arr-fig1-*`, `arr-fig2-*`) so multiple inline SVGs on the same HTML page never collide!

---

## 4. Standard Figure Archetypes for Research Blogs

Pick 4–6 of these archetypes tailored to the project's evidence:

| Archetype | Purpose | Layout Pattern |
|---|---|---|
| **Fig 1 · 3-Panel Problem Teaser** | Contrast Baseline Failure vs. Proxy Trap vs. Ours | 3 equal vertical cards (`300px` wide) with top pill, mini schematic, 2 bullet diagnostics, and bottom metric summary box |
| **Real Visual Proof Twin** | Ground abstract claims in real frames/outputs | 2-column `.twin-grid` embedding base64 `.webp`/`.png` failure vs. success pair with red/green pills |
| **Fig 2 · End-to-End Method Pipeline** | Demystify training + inference in one diagram | Top row: 4 sequential stage boxes + dashed replay/feedback arc; Bottom box: clean deployment architecture (`Inputs → Backbone → Head → Outputs`) |
| **Fig 3 · Mechanism + Ablation Split** | Explain *why* a key design choice works | Left (`45%`): red `✕ Naive` vs. green `✓ Ours` causal flow boxes; Right (`55%`): horizontal bar chart with 95% Wilson CI whiskers |
| **Fig 4 · Main Benchmark + Paradox Inset** | Prove primary claim + highlight killer insight | Left (`75%`): grouped bar chart across tasks + highlighted `Mean` column; Right (`25%`): amber callout card spotlighting proxy-vs-task paradox |
| **Fig 5 · Intrinsic / Diagnostic Proof** | Validate intermediate signals or self-supervision | 2-panel split: Left horizontal correlation bars ($\rho$ / AUROC + dashed mean line); Right grouped error/metric reduction bars |
| **Fig 6 · Generalization Double-Proof** | Prove scaling & cross-domain/hardware transfer | 2 equal cards: Left cross-backbone/scale bars; Right second-benchmark bars with curved dashed lift arrow & multiplier badge (`4×`) |

---

## 5. Browser Verification Checklist

After generating the HTML via Python, run a headless browser check and visually inspect screenshots:
- [ ] `document.documentElement.scrollWidth <= document.documentElement.clientWidth` (no horizontal scroll).
- [ ] Every `<svg>` has valid non-zero `width` and `height`.
- [ ] Every embedded `<img>` has `complete === true` and `naturalWidth > 0`.
- [ ] Every figure screenshot inspected: zero text clipping, zero border collisions, zero dashed lines bisecting labels, zero colliding `<defs>` marker IDs.
