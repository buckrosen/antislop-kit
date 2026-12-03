<!-- Design System compiled by Foundry Engine (https://reasons-necklace-hear-birthday.trycloudflare.com/remix/swiss-editorial-fintech) -->
# DESIGN.md — Swiss Editorial Fintech Visual Identity System

## 1. Anti-Slop Rules (Mandatory for AI Coding Agents)
- **NEVER** default to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- Use `Bricolage Grotesque` (bundled SIL OFL 1.1 derivative: `Swiss Display`) exclusively for H1/H2 display headlines (`32px–96px`).
- Use `DM Sans` for UI controls & body text (`14px–18px`). Never apply display axes to body copy.
- Keep `border-radius` strictly anchored to `6px` across cards and primary buttons.

## 2. Typography Tokens
- **Display Font:** `Bricolage Grotesque` / `Swiss Display`
- **Variable Axes:** `{"wght": 750, "wdth": 92, "opsz": 72}`
- **Display Tracking:** `-0.035em`
- **Body Font:** `DM Sans`
- **Mono Font:** `IBM Plex Mono`

## 3. Color Palette (OKLCH + Hex Fallback)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#FAF8F5` | `oklch(0.980 0.005 78.3)` | Primary page canvas |
| `--color-surface` | `#FFFFFF` | `oklch(1.000 0.000 89.9)` | Cards & elevated containers |
| `--color-fg` | `#111827` | `oklch(0.210 0.032 264.7)` | Primary typography |
| `--color-accent` | `#C2410C` | `oklch(0.553 0.174 38.4)` | Primary CTA & highlights |
| `--color-muted` | `#57534E` | `oklch(0.444 0.010 73.6)` | Secondary metadata |

## 4. Bundled Files
- `tokens.css`, `tailwind.v3.config.js`, `tailwind.v4.theme.css`
- `display.ttf` (+ `display.woff2` when variable instancer enabled) & `OFL.txt`
- `wordmark.svg`, `favicon.svg`, `surface-bg.svg`, `og-card.svg`
