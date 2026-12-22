# Metrecept — open client tools

**Proof, not trust.**

This repository is the public pointer for Metrecept's open surface. Everything you can
install, run and verify today ships from the published package and the website. Nothing
here needs a Metrecept account, an API key or a hosted service.

## What you can run today

```bash
pip install metrecept-sdk            # Python 3.11+
metrecept demo                       # writes ./demo_bundle/bundle.json + ./demo_bundle/cfo_pub.jwk
metrecept verify ./demo_bundle --policy-pub ./demo_bundle/cfo_pub.jwk
```

The same package ships an offline MCP server (stdio):

```bash
pip install "metrecept-sdk[mcp]"
metrecept-mcp
```

Three offline tools: `metrecept_verify_bundle`, `metrecept_evaluate_gate`,
`metrecept_demo_bundle`.

Browser verifier: <https://metrecept.co.uk/verify> — paste or drop a `stage3-v1` bundle.
No account, nothing uploaded, 0 B sent. A synthetic example loads at
<https://metrecept.co.uk/verify?sample=stage3-deny>, and the guided version is at
<https://metrecept.co.uk/demo>.

## The gate and the verifier

```python
from metrecept import Gate, verify_offline

gate = Gate(mandate_jws=..., policy_pub=...)            # policy key stays off the runtime host
result = gate.evaluate(
    {"action": "vendor_payout", "payee": "acme_supply", "amount_gbp": 14500},
    runtime_seed=..., runtime_kid=...,
)
result["verdict"]                 # "allow" | "deny" — a denial is receipted and stays in sequence

verify_offline(bundle)["verdict"] # "VERIFIED" | "PARTIAL" | "FAILED"
```

What the verifier checks in 0.3.0:

- Ed25519 (RFC 8032) signatures with RFC 7638 thumbprints; policy, runtime and witness
  kids must be three distinct keys.
- Chained receipts: `event_digest = SHA256(prev_digest + "|" + canonical(payload))`, indexes
  must increase by exactly 1.
- RFC 6962 Merkle proofs: leaf `SHA256(0x00 || SHA256(raw_sig))`, node `SHA256(0x01 || L || R)`.
- Pre-committed key rotation: a successor key must match the `next_kid_sha256` committed in
  the prior chain.
- A witness stub bounds the tail. Without one the verdict is `PARTIAL`, not `VERIFIED`.

Fail-closed codes include `ERR_UNTRUSTED_POLICY_KID`, `ERR_KEY_COLLAPSE`, `ERR_SEQ_GAP`,
`ERR_PREV_DIGEST_MISMATCH`, `ERR_EVENT_DIGEST_MISMATCH`, `ERR_STUB_HEAD_MISMATCH`,
`ERR_ROTATION_COMMITMENT_MISMATCH`, `ERR_KEY_REVOKED`, `ERR_MERKLE_PROOF_INVALID`.

## What a verdict does not mean

A valid signature proves this key signed this receipt — not that the underlying
instruction was truthful or legitimate. It does not prove events outside the supplied
bundle, before installation, or after the last witnessed head. Single-use, auto-expiring
fallback mandates are not validated in 0.3.0.

## What is not here, and not live

The public Merkle clock (`/v1/public/clock`), the honesty map
(`/v1/public/honesty`), and EdDSA receipt key discovery
(`/.well-known/jwks.json`, `/.well-known/http-message-signatures-directory`)
are live at `https://api.metrecept.co.uk`. The hosted gateway (edge proxy),
the hosted witness and account services, and the account portal remain
closed and unreleased. This repository therefore carries no hosted client,
no hosted MCP server, no keys, and no command that depends on a hosted
endpoint; the live endpoints above are read-only publications you can
check with `curl`.

Earlier revisions of this repository contained a hosted-gateway client for a service that is
not running, including package metadata that declared the same PyPI name as the current
offline SDK. Those files have been removed and remain only in git history.

## What this repository contains now

- `README.md`, `NOTICE`, `SECURITY.md`, `CONTRIBUTING.md`, `LICENSE`
- `mcp.json`, `plugin.json` — manifests that point an MCP client or agent plugin at the
  offline `metrecept-mcp` command (stdio, no account)
- `glama.json` — maintainers
- `logo.svg`

## Links

<https://metrecept.co.uk> · [/verify](https://metrecept.co.uk/verify) ·
[/demo](https://metrecept.co.uk/demo) · [/quickstart](https://metrecept.co.uk/quickstart) ·
[/architecture](https://metrecept.co.uk/architecture) · [/pricing](https://metrecept.co.uk/pricing)

Metrecept Limited (UK company no. 17422998). UK patent pending GB2620045.1.

## Security

Report vulnerabilities privately to founders@metrecept.co.uk — see [SECURITY.md](SECURITY.md).
