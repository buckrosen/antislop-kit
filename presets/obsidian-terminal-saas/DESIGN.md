<!-- Design System compiled by Foundry Engine (https://reasons-necklace-hear-birthday.trycloudflare.com/remix/obsidian-terminal-saas) -->
# DESIGN.md — Obsidian Terminal SaaS Visual Identity System

## 1. Anti-Slop Rules (Mandatory for AI Coding Agents)
- **NEVER** default to `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients.
- Use `Recursive` (bundled SIL OFL 1.1 derivative: `Obsidian Display`) exclusively for H1/H2 display headlines (`32px–96px`).
- Use `Instrument Sans` for UI controls & body text (`14px–18px`). Never apply display axes to body copy.
- Keep `border-radius` strictly anchored to `4px` across cards and primary buttons.

## 2. Typography Tokens
- **Display Font:** `Recursive` / `Obsidian Display`
- **Variable Axes:** `{"wght": 760, "CASL": 0.15, "MONO": 0.85, "slnt": -4}`
- **Display Tracking:** `-0.03em`
- **Body Font:** `Instrument Sans`
- **Mono Font:** `IBM Plex Mono`

## 3. Color Palette (OKLCH + Hex Fallback)
| Token | Hex | OKLCH | Role |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#0B0E11` | `oklch(0.162 0.008 248.3)` | Primary page canvas |
| `--color-surface` | `#131920` | `oklch(0.211 0.017 252.5)` | Cards & elevated containers |
| `--color-fg` | `#F1F5F9` | `oklch(0.968 0.007 247.9)` | Primary typography |
| `--color-accent` | `#10B981` | `oklch(0.696 0.149 162.5)` | Primary CTA & highlights |
| `--color-muted` | `#94A3B8` | `oklch(0.711 0.035 256.8)` | Secondary metadata |

## 4. Bundled Files
- `tokens.css`, `tailwind.v3.config.js`, `tailwind.v4.theme.css`
- `display.ttf` (+ `display.woff2` when variable instancer enabled) & `OFL.txt`
- `wordmark.svg`, `favicon.svg`, `surface-bg.svg`, `og-card.svg`
