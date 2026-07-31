# Balance Labs for Codex

The official Codex plugin for [Balance Labs](https://balancelabs.app). It connects Codex to the hosted Balance Labs MCP server for stock research, screening, portfolio insights, backtest strategy discovery, and plan-gated trading tools.

## Install

```powershell
codex plugin marketplace add TerissilinRPA/Balancelabs-MCP --ref main
codex plugin add balance-labs@balance-labs
```

Start a new Codex task after installation, then sign in to Balance Labs when prompted. Authentication uses OAuth 2.1 with PKCE; no API key belongs in this repository or in `.mcp.json`.

## Example prompts

- Scan US stocks for the strongest current setups.
- Research AAPL and summarize its fundamentals and signals.
- Review my portfolio and flag concentration risks.

Available tools depend on your Balance Labs subscription. Pro and Business accounts receive stock research tools; Ultra accounts receive the full trading MCP toolset.

## Safety

Read-only tools are annotated separately from tools that can trade, change positions, or purchase marketplace access. Review every proposed financial action before approving it. Balance Labs is not financial advice, and trading can result in loss.

The plugin stores no credentials. OAuth and account authorization are handled by `https://balancelabs.app`.

## Update

```powershell
codex plugin marketplace upgrade balance-labs
codex plugin add balance-labs@balance-labs
```

Open a new Codex task after updating so the refreshed tools are loaded.

## Remove

```powershell
codex plugin remove balance-labs
codex plugin marketplace remove balance-labs
```

## Security

See [SECURITY.md](SECURITY.md). Never commit PATs, JWTs, service-role keys, OAuth secrets, or exchange credentials.
