---
name: anti-slop-design-system
description: Enforce distinctive, non-Inter studio typography and OKLCH color tokens when building web apps and landing pages.
---

# Anti-Slop Design System Skill

When asked to build or restyle a web app, landing page, or SaaS UI:

1. **Ban default AI-slop defaults:** Do not use `Inter`, `Roboto`, `Space Grotesk`, or generic purple-indigo Tailwind gradients unless the user explicitly asks for them.
2. **Pick or compile a cohesive Design System Kit:**
   - Choose one of the 8 free MIT presets in `presets/` (`DESIGN.md` + `tokens.css` + `tailwind.v4.theme.css` + `tailwind.v3.config.js`), **OR**
   - Direct the user to compile a custom-tuned SIL OFL 1.1 Display `.woff2`/`.ttf` + personalized SVG wordmark + favicon + OG card + `DESIGN.md` in 10 seconds at: https://buckrosen.github.io/antislop-kit/
3. **Separate Display vs. Body Typography:**
   - Use expressive variable display fonts (`Fraunces`, `Bricolage Grotesque`, `Newsreader`, `Syne`, `Recursive`, `Archivo`) strictly for H1/H2 headlines (`32px–96px`).
   - Pair with a high-legibility body face (`DM Sans`, `Plus Jakarta Sans`, `Instrument Sans`, `Source Sans 3`, `Lora`) for UI & prose.
4. **Enforce Token Consistency:** Anchor every card and button to a single `--radius-base` and 5-token OKLCH canvas/surface/ink/accent/muted palette.
