# Anti-Slop Kit — `DESIGN.md`, OKLCH Tokens, MCP Server & SIL OFL 1.1 Type Systems

<p align="center">
  <a href="https://buckrosen.github.io/antislop-kit/">
    <img src="docs/before-after-banner.svg" alt="Before Inter AI-Slop vs After Anti-Slop Studio" width="100%"/>
  </a>
</p>

**Live Interactive Studio & AI-Slop URL Scanner:** **[https://buckrosen.github.io/antislop-kit/](https://buckrosen.github.io/antislop-kit/)** *(8 languages · 12 global SIL OFL 1.1 masters · Founding Buyer #1 starts at **$1**)*
**Official MCP Registry:** `io.github.buckrosen/antislop-kit` (`active` · Streamable HTTP + Zero-Dependency Stdio)

Most apps generated with Cursor, Claude Code, Antigravity, Lovable, Bolt, and v0 ship with the exact same visual tell: `Inter` + neutral gray + purple-indigo gradient.

This repository gives you:
1. **8 Free Open-Source 9-Section `DESIGN.md` Systems (`presets/`, MIT License)** — ready-to-drop `DESIGN.md`, `.cursor/rules/*.mdc`, `tokens.css`, dual **Tailwind v3 + v4 `@theme` OKLCH tokens**, and curated non-`Inter` display/body font pairings.
2. **Official MCP Server (Remote Streamable HTTP + Local Zero-Dependency Python `stdio`)** — works directly in Claude Code, Cursor, VS Code, Claude Desktop, Antigravity, and Codex (`list_anti_slop_presets`, `get_preset_files`, `scan_ai_slop_score`, `mint_custom_identity_kit`, `create_kit_checkout`).
3. **Drop-In Agent Skill (`skill/SKILL.md`)** — portable across every coding agent.
4. **Live Custom Identity Compiler ([Launch Studio →](https://buckrosen.github.io/antislop-kit/))** — tune 12 global SIL OFL 1.1 variable masters (Latin, Cyrillic, Arabic, Hindi, Japanese, Korean), scan your URL's **AI-Slop Score (0–100)**, and export a self-hosted commercial `.zip` bundle (`.woff2` + `.ttf` + `OFL.txt`, SVG wordmark & favicon, OG card, `DESIGN.md`, dual Tailwind configs, US `5×7"` & ISO `A5` Wedding Suites + animated MP4s, or POD cut-ready SVG badge kits).

---

## Included Free Open-Source Presets (`presets/`)

| Preset | Display Master (SIL OFL 1.1) | Body Pairing | Canvas / Accent | Files |
| :--- | :--- | :--- | :--- | :--- |
| **Obsidian Terminal SaaS** | Recursive (`MONO 0.85`, `slnt -4`) | Instrument Sans | `#0B0E11` / `#10B981` | [`presets/obsidian-terminal-saas`](presets/obsidian-terminal-saas) |
| **Swiss Editorial Fintech** | Bricolage Grotesque (`wdth 92`) | DM Sans | `#FAF8F5` / `#C2410C` | [`presets/swiss-editorial-fintech`](presets/swiss-editorial-fintech) |
| **Warm Craft Studio** | Fraunces (`SOFT 80`, `WONK 1`) | Plus Jakarta Sans | `#FBF7F0` / `#9A3412` | [`presets/warm-craft-studio`](presets/warm-craft-studio) |
| **Kinetic Neo-Brutalist AI** | Syne (`wght 800`) | Manrope | `#111111` / `#D9F99D` | [`presets/kinetic-neo-brutalist-ai`](presets/kinetic-neo-brutalist-ai) |
| **Minimalist Founder Serif** | Newsreader (`opsz 64`) | Source Sans 3 | `#F8F7F4` / `#1D4ED8` | [`presets/minimalist-founder-serif`](presets/minimalist-founder-serif) |
| **Editorial Luxury DTC** | Cormorant Garamond (`wght 650`) | Jost | `#F9F6F2` / `#7C2D12` | [`presets/editorial-luxury-dtc`](presets/editorial-luxury-dtc) |
| **Editorial Black-Tie Gazette** | Playfair Display (`opsz 72`) | Lora | `#FAF8F3` / `#6B4E3D` | [`presets/editorial-wedding-gazette`](presets/editorial-wedding-gazette) |
| **70s Retro Coffee Club** | Fraunces (`SOFT 100`, `wght 860`) | Work Sans | `#FDF6E9` / `#C2410C` | [`presets/retro-creator-merch`](presets/retro-creator-merch) |

---

## Quick Start (1-Line Remote MCP, Local MCP, or Presets)

```bash
# Option A: Connect zero-install Remote Streamable HTTP MCP (Claude Code)
claude mcp add --transport http antislop-kit https://completing-dale-determining-mercury.trycloudflare.com/mcp
```

```bash
# Option B: Drop any free MIT preset straight into your project
git clone https://github.com/buckrosen/antislop-kit.git
cp antislop-kit/presets/swiss-editorial-fintech/DESIGN.md ./DESIGN.md
cp antislop-kit/presets/swiss-editorial-fintech/tokens.css ./src/tokens.css
```

```json
// Option C: Local zero-dependency Python stdio MCP Server (Cursor / Claude Desktop / Codex)
{
  "mcpServers": {
    "antislop-kit": {
      "command": "python3",
      "args": ["/path/to/antislop-kit/mcp_server.py"]
    }
  }
}
```

Want a **personalized bundle** with your brand's compiled `.woff2`/`.ttf` (12 global SIL OFL 1.1 masters), SVG wordmark, favicon, OG card, ISO A5 + US 5×7 print suites, and live AI-Slop audit?
→ **[Open the Live Studio (https://buckrosen.github.io/antislop-kit/)](https://buckrosen.github.io/antislop-kit/)** *(Transparent Founding Escalator: **$1 USD** for Buyer #1, stepping up +1 USD per real sale until 19 USD regular)*.

---

## Honest Provenance & Licensing
* All code, CSS tokens, Tailwind configs, `DESIGN.md` rulebooks, MCP server, and generated SVG brand assets are **MIT / Commercial-safe**.
* Bundled display font binaries are custom-instantiated derivatives of open-source **SIL OFL 1.1** variable masters (Reserved Font Names stripped, verbatim `OFL.txt` and author copyright bundled). We never claim fonts were drawn from scratch by AI and never sell naked OFL font files standalone.
