# Positioning

**Proof, not trust.** Metrecept is a fail-closed execution gate with signed,
independently checkable receipts. The mandate is fixed before dispatch by a
policy key that stays off the agent host. The runtime signs each crossing —
allow or deny — into a contiguous sequence. A stranger can re-perform every
check offline, with no account and no network.

Source of this wording: the live site, https://metrecept.co.uk
("Anything we sign, anyone can check"; "Policies describe what should
happen. Receipts show what demonstrably happened — within the boundary they
can prove, and no further.").

## What Metrecept does

- **Governor at the gate.** An externally signed mandate (cap, allowlist,
  sequence) bounds what the agent may execute. Out-of-mandate actions are
  denied before dispatch — and the denial is receipted, not dropped.
- **A receipt per crossing.** Each allowed or denied action is signed under
  the runtime key and chained to the previous entry (`prev_digest`), so a
  missing entry shows as a sequence gap.
- **Independent verification.** Anyone can verify a Stage 3 bundle in the
  browser at https://metrecept.co.uk/verify or with the offline SDK
  (`metrecept verify`), with no account and no Metrecept service required.

## Who it is for

- **Autonomous AI agent companies** that need to show customers, auditors,
  insurers, or lenders what an unattended agent was authorised to do — and
  what it actually did.
- **Settlement and payment operators** running agent-initiated payouts under
  a mandate boundary.

## What it is not

- **Not a grader.** A receipt proves the supplied bundle's signatures,
  sequence, digests, Merkle proofs, and witness bound. It does not prove
  upstream inputs were truthful, wise, or lawful.
- **Not a reconstruction service.** Witnessing starts at installation.
  Missing history stays missing; the chain makes the gap visible.
- **Not yet a hosted service.** The hosted API and account portal are not
  live. The offline SDK and MCP server below work today with zero network.

## The offline tools (metrecept-sdk 0.3.0)

```bash
pip install metrecept-sdk
metrecept demo
metrecept verify ./demo_bundle --policy-pub ./demo_bundle/cfo_pub.jwk

pip install "metrecept-sdk[mcp]"
metrecept-mcp   # stdio; 3 tools
```

- `metrecept_verify_bundle` — verify a stage3-v1 bundle or single JWS locally
- `metrecept_evaluate_gate` — evaluate an action against a pinned mandate
- `metrecept_demo_bundle` — build a deterministic demo bundle (with tamper modes)

Parity: canonical JSON matches `chain.py` (`ensure_ascii=False`); Merkle
leaves/nodes use RFC 6962 `0x00`/`0x01` domain separation.

## See also

- [RECEIPTS.md](RECEIPTS.md): the receipt, field by field
- [ARCHITECTURE.md](ARCHITECTURE.md): how the hosted gateway is shaped
- https://metrecept.co.uk/architecture — trust boundary and threat model
- https://metrecept.co.uk/patterns — verification-over-trust cases
