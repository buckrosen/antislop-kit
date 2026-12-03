<!-- Design System compiled by Foundry Engine (https://reasons-necklace-hear-birthday.trycloudflare.com/remix/kinetic-neo-brutalist-ai) -->
# DESIGN.md — Kinetic Neo-Brutalist AI Visual Identity System

## 1. Anti-Slop Rules (Mandatory for AI Coding Agents)
- **NEVER** default to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- Use `Syne` (bundled SIL OFL 1.1 derivative: `Kinetic Display`) exclusively for H1/H2 display headlines (`32px–96px`).
- Use `Manrope` for UI controls & body text (`14px–18px`). Never apply display axes to body copy.
- Keep `border-radius` strictly anchored to `2px` across cards and primary buttons.

## 2. Typography Tokens
- **Display Font:** `Syne` / `Kinetic Display`
- **Variable Axes:** `{"wght": 800}`
- **Display Tracking:** `-0.04em`
- **Body Font:** `Manrope`
- **Mono Font:** `Space Mono`

## 3. Color Palette (OKLCH + Hex Fallback)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#111111` | `oklch(0.178 0.000 89.9)` | Primary page canvas |
| `--color-surface` | `#1C1C1C` | `oklch(0.226 0.000 89.9)` | Cards & elevated containers |
| `--color-fg` | `#F7F7F2` | `oklch(0.975 0.007 106.5)` | Primary typography |
| `--color-accent` | `#D9F99D` | `oklch(0.938 0.122 124.3)` | Primary CTA & highlights |
| `--color-muted` | `#A3A3A3` | `oklch(0.715 0.000 89.9)` | Secondary metadata |

## 4. Bundled Files
- `tokens.css`, `tailwind.v3.config.js`, `tailwind.v4.theme.css`
- `display.ttf` (+ `display.woff2` when variable instancer enabled) & `OFL.txt`
- `wordmark.svg`, `favicon.svg`, `surface-bg.svg`, `og-card.svg`
