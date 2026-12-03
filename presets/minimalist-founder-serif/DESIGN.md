<!-- Design System compiled by Anti-Slop Kit / Foundry Engine (https://buckrosen.github.io/antislop-kit/) -->
# DESIGN.md — Minimalist Founder Serif Visual Identity System

## 1. Visual Theme & Atmosphere
- **Direction:** `Minimalist Founder Serif` — Built to look like a category leader on Day 1.
- **Tone:** High-craft, editorial clarity with zero generic template defaults.
- **Density:** Balanced whitespace rhythm with high typographic contrast between Display headings and neutral body UI.

## 2. Color Palette & Roles (OKLCH + Hex)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#F8F7F4` | `oklch(0.976 0.004 91.4)` | Primary page canvas |
| `--color-surface` | `#EFECE6` | `oklch(0.944 0.009 84.6)` | Cards, modals & elevated panels |
| `--color-fg` | `#18181B` | `oklch(0.210 0.006 285.9)` | Primary ink & headings |
| `--color-accent` | `#1D4ED8` | `oklch(0.488 0.217 264.4)` | Primary CTA, focus rings & active badges |
| `--color-muted` | `#52525B` | `oklch(0.442 0.015 285.8)` | Secondary copy, captions & borders |

## 3. Typography Rules
- **Display Font (`32px–96px` H1/H2 only):** `Newsreader` (SIL OFL 1.1 derivative: `Minimalist Display`)
- **Variable Axes:** `{"wght": 620, "opsz": 64}`
- **Display Tracking / Line-Height:** `-0.02em` / `1.04`
- **Body Font (`14px–18px` UI & prose):** `Source Sans 3` (`line-height: 1.55`)
- **Monospace (`12px–14px` code/metrics):** `IBM Plex Mono`
- **Fluid Scale:** `--text-hero: clamp(2.5rem, 5.5vw, 4.75rem)`, `--text-h2: clamp(1.75rem, 3.2vw, 2.75rem)`

## 4. Component Stylings
- **Primary Button:** Background `--color-accent`, text `--color-bg`, `border-radius: 8px`, `font-weight: 700`, `padding: 12px 20px`, hover `filter: brightness(1.06)`.
- **Cards & Panels:** Background `--color-surface`, `1px solid` hairline ink border at `12%` opacity, `border-radius: 8px`.
- **Inputs:** `1px solid` border, `border-radius: 6px`, focus ring `2px solid --color-accent`.
- **Navigation:** Sticky hairline header on `--color-surface`, minimal tabs without cluttered drop-shadows.

## 5. Layout Principles
- **Container Max-Width:** `1180px` centered (`24px` desktop gutter, `16px` mobile gutter).
- **Spacing Scale:** Strict 4px/8px grid (`8 / 12 / 16 / 24 / 32 / 48 / 64px`).
- **Visual Hierarchy:** One unmistakable hero statement + live interactive preview above the fold.

## 6. Depth & Elevation
- Prefer crisp `1px` structural hairlines and surface tonal steps (`--color-bg` → `--color-surface`) over heavy blurry drop shadows.
- Subtle shadow ceiling: `0 2px 16px rgba(0, 0, 0, 0.04)` on floating panels only.

## 7. Do's and Don'ts (Anti-Slop Guardrails)
- **DO** separate Display (`Newsreader`) from Body (`Source Sans 3`) across every screen.
- **DO** preserve `8px` radius consistently across interactive elements.
- **DON'T** fall back to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- **DON'T** invent ad-hoc hex colors outside the 5 semantic tokens above.

## 8. Responsive Behavior
- **Breakpoints:** Mobile `< 640px`, Tablet `640px–960px`, Desktop `> 960px`.
- **Touch Targets:** Minimum `44px` height on mobile buttons and inputs; stack two-column grids cleanly below `920px`.

## 9. Agent Prompt Guide
Paste this into Cursor, Claude Code, Antigravity, Lovable, or v0 when scaffolding new screens:
> "Follow `DESIGN.md` and import `tokens.css` strictly. Use `Newsreader` (`--font-display`) for headlines, `Source Sans 3` for body UI, `8px` border radius, and only the 5 semantic OKLCH palette tokens. Never introduce Inter or purple gradients."
