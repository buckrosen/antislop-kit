<!-- Design System compiled by Foundry Engine (https://reasons-necklace-hear-birthday.trycloudflare.com/remix/minimalist-founder-serif) -->
# DESIGN.md — Minimalist Founder Serif Visual Identity System

## 1. Anti-Slop Rules (Mandatory for AI Coding Agents)
- **NEVER** default to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- Use `Newsreader` (bundled SIL OFL 1.1 derivative: `Minimalist Display`) exclusively for H1/H2 display headlines (`32px–96px`).
- Use `Source Sans 3` for UI controls & body text (`14px–18px`). Never apply display axes to body copy.
- Keep `border-radius` strictly anchored to `8px` across cards and primary buttons.

## 2. Typography Tokens
- **Display Font:** `Newsreader` / `Minimalist Display`
- **Variable Axes:** `{"wght": 620, "opsz": 64}`
- **Display Tracking:** `-0.02em`
- **Body Font:** `Source Sans 3`
- **Mono Font:** `IBM Plex Mono`

## 3. Color Palette (OKLCH + Hex Fallback)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#F8F7F4` | `oklch(0.976 0.004 91.4)` | Primary page canvas |
| `--color-surface` | `#EFECE6` | `oklch(0.944 0.009 84.6)` | Cards & elevated containers |
| `--color-fg` | `#18181B` | `oklch(0.210 0.006 285.9)` | Primary typography |
| `--color-accent` | `#1D4ED8` | `oklch(0.488 0.217 264.4)` | Primary CTA & highlights |
| `--color-muted` | `#52525B` | `oklch(0.442 0.015 285.8)` | Secondary metadata |

## 4. Bundled Files
- `tokens.css`, `tailwind.v3.config.js`, `tailwind.v4.theme.css`
- `display.ttf` (+ `display.woff2` when variable instancer enabled) & `OFL.txt`
- `wordmark.svg`, `favicon.svg`, `surface-bg.svg`, `og-card.svg`
