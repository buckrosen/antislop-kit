#!/usr/bin/env python3
"""Anti-Slop Kit MCP Server (Model Context Protocol, JSON-RPC 2.0 over stdio).

Zero external dependencies (Python 3.9+ stdlib only). Works in Cursor, Claude Desktop,
Claude Code, Antigravity, and Codex.

Tools exposed:
  - list_anti_slop_presets: List the 8 free MIT 9-section DESIGN.md + OKLCH presets.
  - get_preset_files: Return the full DESIGN.md + tokens.css for a chosen free MIT preset.
  - scan_ai_slop_score: Politely audit any public URL for default Inter/Tailwind AI-slop tells (0-100).
  - mint_custom_identity_kit: Compile a custom SIL OFL 1.1 Display WOFF2/TTF + DESIGN.md + SVG wordmark
    via the live Foundry Engine compiler and return preview + unlock links.
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path
from typing import Any, Dict

REPO_ROOT = Path(__file__).resolve().parent
PAGES_ORIGIN_URL = "https://buckrosen.github.io/antislop-kit/api-origin.json"
STUDIO_URL = "https://buckrosen.github.io/antislop-kit/"


def _resolve_api_base() -> str:
    local_cfg = REPO_ROOT / "docs" / "api-origin.json"
    try:
        with urllib.request.urlopen(PAGES_ORIGIN_URL, timeout=6.0) as r:
            base = json.loads(r.read().decode("utf-8")).get("api_base", "").rstrip("/")
            if base:
                return base
    except Exception:
        pass
    if local_cfg.exists():
        return json.loads(local_cfg.read_text(encoding="utf-8")).get("api_base", "").rstrip("/")
    return ""


def _list_presets() -> Dict[str, Any]:
    pdir = REPO_ROOT / "presets"
    items = []
    if pdir.exists():
        for d in sorted(pdir.iterdir()):
            if d.is_dir() and (d / "DESIGN.md").exists():
                first_line = (d / "DESIGN.md").read_text(encoding="utf-8").splitlines()
                title = next((ln.lstrip("# ").strip() for ln in first_line if ln.startswith("# ")), d.name)
                items.append({"slug": d.name, "title": title, "files": sorted(f.name for f in d.iterdir() if f.is_file())})
    return {"presets": items, "studio_url": STUDIO_URL}


def _get_preset(slug: str) -> Dict[str, Any]:
    clean = "".join(c for c in (slug or "") if c.isalnum() or c == "-")
    pdir = REPO_ROOT / "presets" / clean
    if not pdir.exists():
        return {"error": f"Unknown preset '{clean}'. Call list_anti_slop_presets first."}
    out: Dict[str, Any] = {"slug": clean, "studio_url": STUDIO_URL}
    for fname in ("DESIGN.md", "tokens.css", "tailwind.v4.theme.css", "tailwind.v3.config.js", "cursor-rule.mdc"):
        fp = pdir / fname
        if fp.exists():
            out[fname] = fp.read_text(encoding="utf-8")
    return out


def _post_json(path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    base = _resolve_api_base()
    if not base:
        return {"ok": False, "error": "Live compiler offline; use free MIT presets or visit " + STUDIO_URL}
    req = urllib.request.Request(
        base + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "AntiSlopMCP/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20.0) as resp:
        return json.loads(resp.read().decode("utf-8"))


TOOLS = [
    {
        "name": "list_anti_slop_presets",
        "description": "List all 8 free MIT-licensed Anti-Slop 9-section DESIGN.md + Tailwind v3/v4 OKLCH presets.",
        "inputSchema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "get_preset_files",
        "description": "Fetch full DESIGN.md, tokens.css, Tailwind v3/v4 configs, and Cursor rule for a free MIT preset.",
        "inputSchema": {
            "type": "object",
            "properties": {"slug": {"type": "string", "description": "Preset slug, e.g. swiss-editorial-fintech"}},
            "required": ["slug"],
        },
    },
    {
        "name": "scan_ai_slop_score",
        "description": "Politely audit any public website URL for default Inter/Roboto/indigo-gradient AI-slop tells (0-100 score).",
        "inputSchema": {
            "type": "object",
            "properties": {"url": {"type": "string", "description": "Public https:// URL to scan"}},
            "required": ["url"],
        },
    },
    {
        "name": "mint_custom_identity_kit",
        "description": "Compile a bespoke SIL OFL 1.1 Display font + 9-section DESIGN.md + Tailwind v3/v4 OKLCH tokens + SVG wordmark + 24h trial loader.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "brand_name": {"type": "string", "description": "App, startup, wedding, or channel name"},
                "vibe": {"type": "string", "description": "Style direction, e.g. 'Obsidian Terminal SaaS' or 'Tokyo Editorial Serif'"},
                "angle": {"type": "string", "enum": ["vibe", "brand", "wedding", "creator"], "default": "vibe"},
            },
            "required": ["brand_name", "vibe"],
        },
    },
]


def handle_request(msg: Dict[str, Any]) -> Dict[str, Any] | None:
    method = msg.get("method")
    req_id = msg.get("id")
    params = msg.get("params") or {}

    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "antislop-kit-mcp", "version": "1.0.0"},
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        try:
            if name == "list_anti_slop_presets":
                res = _list_presets()
            elif name == "get_preset_files":
                res = _get_preset(str(args.get("slug") or ""))
            elif name == "scan_ai_slop_score":
                res = _post_json("/api/scan-slop", {"url": str(args.get("url") or "")})
            elif name == "mint_custom_identity_kit":
                res = _post_json("/api/agent/mint", {
                    "brand_name": str(args.get("brand_name") or "Studio Nova"),
                    "vibe": str(args.get("vibe") or "Swiss Editorial Fintech"),
                    "angle": str(args.get("angle") or "vibe"),
                })
                res["studio_checkout_url"] = STUDIO_URL
            else:
                res = {"error": f"Unknown tool: {name}"}
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": json.dumps(res, indent=2)}]},
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"isError": True, "content": [{"type": "text", "text": f"Error: {type(exc).__name__}: {exc}"}]},
            }
    if req_id is not None:
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}
    return None


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        reply = handle_request(msg)
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
