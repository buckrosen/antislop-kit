<!-- Design System compiled by Anti-Slop Kit / Foundry Engine (https://buckrosen.github.io/antislop-kit/) -->
# DESIGN.md — Obsidian Terminal SaaS Visual Identity System

## 1. Visual Theme & Atmosphere
- **Direction:** `Obsidian Terminal SaaS` — Engineered signal. Zero generic defaults.
- **Tone:** High-craft, editorial clarity with zero generic template defaults.
- **Density:** Balanced whitespace rhythm with high typographic contrast between Display headings and neutral body UI.

## 2. Color Palette & Roles (OKLCH + Hex)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#0B0E11` | `oklch(0.162 0.008 248.3)` | Primary page canvas |
| `--color-surface` | `#131920` | `oklch(0.211 0.017 252.5)` | Cards, modals & elevated panels |
| `--color-fg` | `#F1F5F9` | `oklch(0.968 0.007 247.9)` | Primary ink & headings |
| `--color-accent` | `#10B981` | `oklch(0.696 0.149 162.5)` | Primary CTA, focus rings & active badges |
| `--color-muted` | `#94A3B8` | `oklch(0.711 0.035 256.8)` | Secondary copy, captions & borders |

## 3. Typography Rules
- **Display Font (`32px–96px` H1/H2 only):** `Recursive` (SIL OFL 1.1 derivative: `Obsidian Display`)
- **Variable Axes:** `{"wght": 760, "CASL": 0.15, "MONO": 0.85, "slnt": -4}`
- **Display Tracking / Line-Height:** `-0.03em` / `1.04`
- **Body Font (`14px–18px` UI & prose):** `Instrument Sans` (`line-height: 1.55`)
- **Monospace (`12px–14px` code/metrics):** `IBM Plex Mono`
- **Fluid Scale:** `--text-hero: clamp(2.5rem, 5.5vw, 4.75rem)`, `--text-h2: clamp(1.75rem, 3.2vw, 2.75rem)`

## 4. Component Stylings
- **Primary Button:** Background `--color-accent`, text `--color-bg`, `border-radius: 4px`, `font-weight: 700`, `padding: 12px 20px`, hover `filter: brightness(1.06)`.
- **Cards & Panels:** Background `--color-surface`, `1px solid` hairline ink border at `12%` opacity, `border-radius: 4px`.
- **Inputs:** `1px solid` border, `border-radius: 4px`, focus ring `2px solid --color-accent`.
- **Navigation:** Sticky hairline header on `--color-surface`, minimal tabs without cluttered drop-shadows.

## 5. Layout Principles
- **Container Max-Width:** `1180px` centered (`24px` desktop gutter, `16px` mobile gutter).
- **Spacing Scale:** Strict 4px/8px grid (`8 / 12 / 16 / 24 / 32 / 48 / 64px`).
- **Visual Hierarchy:** One unmistakable hero statement + live interactive preview above the fold.

## 6. Depth & Elevation
- Prefer crisp `1px` structural hairlines and surface tonal steps (`--color-bg` → `--color-surface`) over heavy blurry drop shadows.
- Subtle shadow ceiling: `0 2px 16px rgba(0, 0, 0, 0.04)` on floating panels only.

## 7. Do's and Don'ts (Anti-Slop Guardrails)
- **DO** separate Display (`Recursive`) from Body (`Instrument Sans`) across every screen.
- **DO** preserve `4px` radius consistently across interactive elements.
- **DON'T** fall back to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- **DON'T** invent ad-hoc hex colors outside the 5 semantic tokens above.

## 8. Responsive Behavior
- **Breakpoints:** Mobile `< 640px`, Tablet `640px–960px`, Desktop `> 960px`.
- **Touch Targets:** Minimum `44px` height on mobile buttons and inputs; stack two-column grids cleanly below `920px`.

## 9. Agent Prompt Guide
Paste this into Cursor, Claude Code, Antigravity, Lovable, or v0 when scaffolding new screens:
> "Follow `DESIGN.md` and import `tokens.css` strictly. Use `Recursive` (`--font-display`) for headlines, `Instrument Sans` for body UI, `4px` border radius, and only the 5 semantic OKLCH palette tokens. Never introduce Inter or purple gradients."
