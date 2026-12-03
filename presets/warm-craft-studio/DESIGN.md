<!-- Design System compiled by Foundry Engine (https://reasons-necklace-hear-birthday.trycloudflare.com/remix/warm-craft-studio) -->
# DESIGN.md — Warm Craft Studio Visual Identity System

## 1. Anti-Slop Rules (Mandatory for AI Coding Agents)
- **NEVER** default to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- Use `Fraunces` (bundled SIL OFL 1.1 derivative: `Warm Display`) exclusively for H1/H2 display headlines (`32px–96px`).
- Use `Plus Jakarta Sans` for UI controls & body text (`14px–18px`). Never apply display axes to body copy.
- Keep `border-radius` strictly anchored to `14px` across cards and primary buttons.

## 2. Typography Tokens
- **Display Font:** `Fraunces` / `Warm Display`
- **Variable Axes:** `{"wght": 700, "opsz": 96, "SOFT": 80, "WONK": 1}`
- **Display Tracking:** `-0.025em`
- **Body Font:** `Plus Jakarta Sans`
- **Mono Font:** `JetBrains Mono`

## 3. Color Palette (OKLCH + Hex Fallback)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#FBF7F0` | `oklch(0.977 0.010 81.8)` | Primary page canvas |
| `--color-surface` | `#F3EBDD` | `oklch(0.943 0.021 81.8)` | Cards & elevated containers |
| `--color-fg` | `#1E1915` | `oklch(0.218 0.011 60.8)` | Primary typography |
| `--color-accent` | `#9A3412` | `oklch(0.470 0.143 37.3)` | Primary CTA & highlights |
| `--color-muted` | `#6B5E53` | `oklch(0.491 0.024 62.5)` | Secondary metadata |

## 4. Bundled Files
- `tokens.css`, `tailwind.v3.config.js`, `tailwind.v4.theme.css`
- `display.ttf` (+ `display.woff2` when variable instancer enabled) & `OFL.txt`
- `wordmark.svg`, `favicon.svg`, `surface-bg.svg`, `og-card.svg`
