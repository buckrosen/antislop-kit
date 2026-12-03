<!-- Design System compiled by Foundry Engine (https://reasons-necklace-hear-birthday.trycloudflare.com/remix/editorial-wedding-gazette) -->
# DESIGN.md — Editorial Black-Tie Gazette Visual Identity System

## 1. Anti-Slop Rules (Mandatory for AI Coding Agents)
- **NEVER** default to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- Use `Playfair Display` (bundled SIL OFL 1.1 derivative: `Editorial Display`) exclusively for H1/H2 display headlines (`32px–96px`).
- Use `Lora` for UI controls & body text (`14px–18px`). Never apply display axes to body copy.
- Keep `border-radius` strictly anchored to `0px` across cards and primary buttons.

## 2. Typography Tokens
- **Display Font:** `Playfair Display` / `Editorial Display`
- **Variable Axes:** `{"wght": 700, "opsz": 72}`
- **Display Tracking:** `0.01em`
- **Body Font:** `Lora`
- **Mono Font:** `IBM Plex Mono`

## 3. Color Palette (OKLCH + Hex Fallback)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#FAF8F3` | `oklch(0.979 0.007 88.6)` | Primary page canvas |
| `--color-surface` | `#F2EDE4` | `oklch(0.948 0.013 82.4)` | Cards & elevated containers |
| `--color-fg` | `#181615` | `oklch(0.202 0.004 48.5)` | Primary typography |
| `--color-accent` | `#6B4E3D` | `oklch(0.450 0.047 51.5)` | Primary CTA & highlights |
| `--color-muted` | `#5E564F` | `oklch(0.459 0.015 63.7)` | Secondary metadata |

## 4. Bundled Files
- `tokens.css`, `tailwind.v3.config.js`, `tailwind.v4.theme.css`
- `display.ttf` (+ `display.woff2` when variable instancer enabled) & `OFL.txt`
- `wordmark.svg`, `favicon.svg`, `surface-bg.svg`, `og-card.svg`
