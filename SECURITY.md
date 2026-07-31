# Security policy

## Reporting a vulnerability

Please use GitHub's private vulnerability reporting for this repository. Do not include credentials, access tokens, account data, or trading details in a public issue.

If a Balance Labs credential may have been exposed, revoke it immediately at [MCP Keys](https://balancelabs.app/app/mcp-keys) and create a replacement.

## Credential policy

This repository must contain only public plugin metadata, public branding assets, and the public MCP endpoint. It must never contain:

- Balance Labs personal access tokens
- OAuth access or refresh tokens
- Supabase service-role keys
- MCP signing or internal-edge secrets
- Broker or exchange API credentials
- Private keys or environment files

The included validation workflow rejects common high-confidence secret formats before changes are merged.
