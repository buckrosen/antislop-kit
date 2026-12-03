<!-- Design System compiled by Foundry Engine (https://reasons-necklace-hear-birthday.trycloudflare.com/remix/retro-creator-merch) -->
# DESIGN.md — 70s Retro Coffee Club Visual Identity System

## 1. Anti-Slop Rules (Mandatory for AI Coding Agents)
- **NEVER** default to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- Use `Fraunces` (bundled SIL OFL 1.1 derivative: `70s Display`) exclusively for H1/H2 display headlines (`32px–96px`).
- Use `Work Sans` for UI controls & body text (`14px–18px`). Never apply display axes to body copy.
- Keep `border-radius` strictly anchored to `18px` across cards and primary buttons.

## 2. Typography Tokens
- **Display Font:** `Fraunces` / `70s Display`
- **Variable Axes:** `{"wght": 860, "opsz": 110, "SOFT": 100, "WONK": 1}`
- **Display Tracking:** `-0.03em`
- **Body Font:** `Work Sans`
- **Mono Font:** `Space Mono`

## 3. Color Palette (OKLCH + Hex Fallback)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#FDF6E9` | `oklch(0.975 0.019 83.1)` | Primary page canvas |
| `--color-surface` | `#F5E4C3` | `oklch(0.924 0.047 83.9)` | Cards & elevated containers |
| `--color-fg` | `#2B1B12` | `oklch(0.240 0.030 50.2)` | Primary typography |
| `--color-accent` | `#C2410C` | `oklch(0.553 0.174 38.4)` | Primary CTA & highlights |
| `--color-muted` | `#7C5A43` | `oklch(0.497 0.057 55.1)` | Secondary metadata |

## 4. Bundled Files
- `tokens.css`, `tailwind.v3.config.js`, `tailwind.v4.theme.css`
- `display.ttf` (+ `display.woff2` when variable instancer enabled) & `OFL.txt`
- `wordmark.svg`, `favicon.svg`, `surface-bg.svg`, `og-card.svg`
