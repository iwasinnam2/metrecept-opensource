# Security

Report a vulnerability privately to **founders@metrecept.co.uk** with the subject
`Security`. Please do not open a public issue for anything that could affect other users.

Include:

- Which surface: the published `metrecept-sdk` package, the offline MCP server, or the
  verifier pages on metrecept.co.uk
- Reproduction steps, and the exact command or page
- Whether any data or key was exposed

## In scope

- `metrecept-sdk` on PyPI, including the `[mcp]` stdio extra
- The verifier pages on metrecept.co.uk — they run locally and upload nothing

## Not in scope here

- The hosted gateway, witness and account services: proprietary and not live
- Third-party model providers and MCP clients

No private signing key ships in this repository, and nothing here should ever contain one.
