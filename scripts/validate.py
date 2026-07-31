#!/usr/bin/env python3
"""Validate the public Balance Labs Codex marketplace without external packages."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "balance-labs"
MANIFEST = PLUGIN / ".codex-plugin" / "plugin.json"
MCP = PLUGIN / ".mcp.json"
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
EXPECTED_NAME = "balance-labs"
EXPECTED_URL = "https://balancelabs.app/api/mcp"

SECRET_PATTERNS = {
    "Balance Labs PAT": re.compile(r"pat_live_[A-Za-z0-9_-]{8,}"),
    "JWT": re.compile(r"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}"),
    "private key": re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"),
    "OpenAI-style secret": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
}


def load_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path.relative_to(ROOT)} is not valid JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(ROOT)} must contain a JSON object")
    return value


def require(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def main() -> int:
    errors: list[str] = []
    manifest = load_json(MANIFEST)
    mcp = load_json(MCP)
    marketplace = load_json(MARKETPLACE)

    require(manifest.get("name") == EXPECTED_NAME, "plugin name must be balance-labs", errors)
    require(
        bool(re.fullmatch(r"\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?", str(manifest.get("version", "")))),
        "plugin version must use semantic versioning",
        errors,
    )
    require(manifest.get("mcpServers") == "./.mcp.json", "plugin must reference ./.mcp.json", errors)

    server = mcp.get("mcpServers", {}).get(EXPECTED_NAME, {})
    require(server.get("type") == "http", "MCP transport must be http", errors)
    require(server.get("url") == EXPECTED_URL, f"MCP URL must be {EXPECTED_URL}", errors)
    require(not server.get("headers"), "public MCP config must not contain credential headers", errors)

    entries = marketplace.get("plugins", [])
    entry = next((item for item in entries if item.get("name") == EXPECTED_NAME), None)
    require(entry is not None, "marketplace must include balance-labs", errors)
    if entry:
        require(entry.get("source", {}).get("path") == "./plugins/balance-labs", "marketplace source path is invalid", errors)
        require(entry.get("policy", {}).get("installation") == "AVAILABLE", "installation policy must be AVAILABLE", errors)
        require(entry.get("policy", {}).get("authentication") == "ON_INSTALL", "authentication policy must be ON_INSTALL", errors)
        require(entry.get("category") == "Finance", "marketplace category must be Finance", errors)

    interface = manifest.get("interface", {})
    for key in ("composerIcon", "logo", "logoDark"):
        relative = interface.get(key)
        require(isinstance(relative, str) and (PLUGIN / relative).is_file(), f"{key} asset is missing", errors)

    ignored_parts = {".git", "__pycache__"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in ignored_parts for part in path.parts):
            continue
        if path.suffix.lower() in {".png", ".ico", ".zip"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{path.relative_to(ROOT)} contains a possible {label}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Balance Labs plugin marketplace validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
