<!-- Design System compiled by Anti-Slop Kit / Foundry Engine (https://buckrosen.github.io/antislop-kit/) -->
# DESIGN.md — Editorial Luxury DTC Visual Identity System

## 1. Visual Theme & Atmosphere
- **Direction:** `Editorial Luxury DTC` — Quiet luxury engineered for modern commerce.
- **Tone:** High-craft, editorial clarity with zero generic template defaults.
- **Density:** Balanced whitespace rhythm with high typographic contrast between Display headings and neutral body UI.

## 2. Color Palette & Roles (OKLCH + Hex)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#F9F6F2` | `oklch(0.974 0.006 75.4)` | Primary page canvas |
| `--color-surface` | `#EFE9E1` | `oklch(0.937 0.013 75.4)` | Cards, modals & elevated panels |
| `--color-fg` | `#1C1917` | `oklch(0.216 0.006 56.0)` | Primary ink & headings |
| `--color-accent` | `#7C2D12` | `oklch(0.408 0.116 38.2)` | Primary CTA, focus rings & active badges |
| `--color-muted` | `#78716C` | `oklch(0.553 0.012 58.1)` | Secondary copy, captions & borders |

## 3. Typography Rules
- **Display Font (`32px–96px` H1/H2 only):** `Cormorant Garamond` (SIL OFL 1.1 derivative: `Editorial Display`)
- **Variable Axes:** `{"wght": 650}`
- **Display Tracking / Line-Height:** `0.02em` / `1.04`
- **Body Font (`14px–18px` UI & prose):** `Jost` (`line-height: 1.55`)
- **Monospace (`12px–14px` code/metrics):** `IBM Plex Mono`
- **Fluid Scale:** `--text-hero: clamp(2.5rem, 5.5vw, 4.75rem)`, `--text-h2: clamp(1.75rem, 3.2vw, 2.75rem)`

## 4. Component Stylings
- **Primary Button:** Background `--color-accent`, text `--color-bg`, `border-radius: 2px`, `font-weight: 700`, `padding: 12px 20px`, hover `filter: brightness(1.06)`.
- **Cards & Panels:** Background `--color-surface`, `1px solid` hairline ink border at `12%` opacity, `border-radius: 2px`.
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
- **DO** separate Display (`Cormorant Garamond`) from Body (`Jost`) across every screen.
- **DO** preserve `2px` radius consistently across interactive elements.
- **DON'T** fall back to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- **DON'T** invent ad-hoc hex colors outside the 5 semantic tokens above.

## 8. Responsive Behavior
- **Breakpoints:** Mobile `< 640px`, Tablet `640px–960px`, Desktop `> 960px`.
- **Touch Targets:** Minimum `44px` height on mobile buttons and inputs; stack two-column grids cleanly below `920px`.

## 9. Agent Prompt Guide
Paste this into Cursor, Claude Code, Antigravity, Lovable, or v0 when scaffolding new screens:
> "Follow `DESIGN.md` and import `tokens.css` strictly. Use `Cormorant Garamond` (`--font-display`) for headlines, `Jost` for body UI, `2px` border radius, and only the 5 semantic OKLCH palette tokens. Never introduce Inter or purple gradients."
