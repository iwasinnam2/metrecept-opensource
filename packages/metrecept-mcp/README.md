# metrecept-mcp — moved into metrecept-sdk

The MCP server now ships inside the `metrecept-sdk` distribution (0.3.0) as an
optional extra. The standalone `metrecept-mcp` PyPI distribution is retired
and will not return.

```bash
pip install "metrecept-sdk[mcp]"
metrecept-mcp   # stdio; offline tools: verify_bundle, evaluate_gate, demo_bundle
```

Source: `src/metrecept/` in the Metrecept monorepo; this repo mirrors the
distribution metadata only. Site: https://metrecept.co.uk/quickstart
