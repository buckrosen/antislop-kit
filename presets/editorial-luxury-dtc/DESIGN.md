<!-- Design System compiled by Foundry Engine (https://reasons-necklace-hear-birthday.trycloudflare.com/remix/editorial-luxury-dtc) -->
# DESIGN.md — Editorial Luxury DTC Visual Identity System

## 1. Anti-Slop Rules (Mandatory for AI Coding Agents)
- **NEVER** default to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- Use `Cormorant Garamond` (bundled SIL OFL 1.1 derivative: `Editorial Display`) exclusively for H1/H2 display headlines (`32px–96px`).
- Use `Jost` for UI controls & body text (`14px–18px`). Never apply display axes to body copy.
- Keep `border-radius` strictly anchored to `2px` across cards and primary buttons.

## 2. Typography Tokens
- **Display Font:** `Cormorant Garamond` / `Editorial Display`
- **Variable Axes:** `{"wght": 650}`
- **Display Tracking:** `0.02em`
- **Body Font:** `Jost`
- **Mono Font:** `IBM Plex Mono`

## 3. Color Palette (OKLCH + Hex Fallback)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#F9F6F2` | `oklch(0.974 0.006 75.4)` | Primary page canvas |
| `--color-surface` | `#EFE9E1` | `oklch(0.937 0.013 75.4)` | Cards & elevated containers |
| `--color-fg` | `#1C1917` | `oklch(0.216 0.006 56.0)` | Primary typography |
| `--color-accent` | `#7C2D12` | `oklch(0.408 0.116 38.2)` | Primary CTA & highlights |
| `--color-muted` | `#78716C` | `oklch(0.553 0.012 58.1)` | Secondary metadata |

## 4. Bundled Files
- `tokens.css`, `tailwind.v3.config.js`, `tailwind.v4.theme.css`
- `display.ttf` (+ `display.woff2` when variable instancer enabled) & `OFL.txt`
- `wordmark.svg`, `favicon.svg`, `surface-bg.svg`, `og-card.svg`
