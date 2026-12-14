# STAKEBOND

Staking-risk bond adjudication for validator operators: a validator posts a GEN bond against sealed staking conduct rules, challengers dispute breaches with evidence, and GenLayer validator consensus decides — with verbatim-grounded reasoning — whether part of the bond is slashed to the challenger or the claim is rejected and locked against re-filing.

## Why GenLayer

Whether a validator breached staking conduct rules — priming itself while its node was offline, missing duties, double-signing — is a judgment over unstructured evidence: logs, block references, signature audits, and the validator's defense. A deterministic contract cannot weigh that evidence, and a single off-chain judge would have to be trusted with other people's bonds. GenLayer runs the judgment inside validator consensus: every validator's LLM independently re-derives the outcome from the same sealed rules and evidence record, and the slash settles on-chain in the same transaction only when validators agree on the decision-bearing fields. The contract keeps everything that must not be trusted to an LLM — bond custody, basis-point bounds, slash arithmetic, payout, conservation — in deterministic code, and uses the LLM only for the part that needs judgment.

## How it works

1. **Register.** The operator seals a validator's staking conduct rules together with the exact bond amount and a defense window. A snapshot hash pins the rules, bond, and window on-chain.
2. **Post bond.** The registered validator address posts exactly the registered bond in test GEN. The contract holds it in escrow.
3. **File claim.** Any challenger except the validator files a claim citing a verbatim rule clause, a requested slash in basis points (1–10000), and an evidence brief.
4. **Defend.** The validator — or the operator on its behalf — submits a defense brief. If no defense arrives before the defense window passes, adjudication may proceed without one.
5. **Adjudicate.** The operator triggers consensus adjudication. Validator LLMs return an outcome (`UPHELD` / `PARTIAL` / `REJECTED`), a slash in basis points, a verbatim quote from the evidence record, and a verbatim clause from the sealed rules. Deterministic checks enforce grounding and outcome/bps consistency; validators must agree on `(outcome, slash_bps)`.
6. **Settle.** In the same transaction, `slash_amount = held * slash_bps // 10000` is paid to the challenger with zero-before-transfer accounting. A rejected claim locks that challenger from re-filing the same validator + clause fingerprint.
7. **Withdraw.** Once the operator closes the registration with no open claims, the validator withdraws the remaining bond exactly once.

Conservation — `held + slashed_paid + returned == bond` — is asserted on every money write.

## Interface

| Method | Caller | Purpose |
| --- | --- | --- |
| `register_validator(validator_id, validator_addr, rules_text, bond_wei, defense_window_secs)` | operator | Seal staking rules, bond amount, and defense window under a snapshot hash |
| `post_bond(validator_id)` *(payable)* | validator | Post exactly the registered bond |
| `file_claim(claim_id, validator_id, claim_text, evidence_text, cited_clause, requested_bps)` | challenger | Open a dispute claim citing a verbatim rule clause |
| `submit_defense(claim_id, defense_text)` | validator / operator | Submit or revise the defense brief |
| `adjudicate(claim_id)` | operator | Run consensus adjudication and settle the slash |
| `close_registration(validator_id)` | operator | Close a bonded registration with no open claims |
| `withdraw_bond(validator_id)` | validator | Withdraw the remaining bond exactly once |
| `get_protocol_version()` | view | Returns `stakebond-v1` |
| `get_validator(validator_id)` | view | Validator record as JSON, including a `conserved` flag |
| `get_claim(claim_id)` | view | Claim record as JSON |
| `get_verdict(claim_id)` | view | Verdict record as JSON (empty before adjudication) |
| `get_stats()` | view | Protocol counters as JSON |

## Security notes (summary)

- Claims, evidence, and defenses are untrusted data: wrapped in explicit delimiters in the judging prompt, and any submission containing those delimiters is rejected.
- Verdicts are grounded deterministically: the quote must appear verbatim in the claim/evidence/defense record and the clause verbatim in the sealed rules; `REJECTED` must slash 0, `UPHELD` must slash exactly the requested bps, `PARTIAL` must slash strictly between.
- Money moves zero-before-transfer, and conservation is asserted before storage is written.
- A rejected claim's fingerprint (challenger + validator + clause hash) is locked, so refuted allegations cannot be replayed as spam.
- Full checklist: [SECURITY.md](SECURITY.md). Consensus design: [docs/CONSENSUS.md](docs/CONSENSUS.md).

## Testing

Off-chain unit tests run against a local GenVM stub (`tests/stub_genlayer.py`) with scripted LLM responses:

```bash
~/workspace/genlayer/portal-venv/bin/python -m unittest discover -s tests -v
~/workspace/genlayer/portal-venv/bin/genvm-lint check contracts/StakeBond.py
```

Results: 41 tests pass; lint passes (3 checks, validation passed, 12 methods: 5 view, 7 write). The stub covers storage, role gates, the defense window, grounding checks, validator disagreement, slash math and rounding, the fingerprint lock, withdrawal gating, and conservation across validators. Real consensus and LLM behaviour are verified on Studionet by the demo script.

## Deploy and demo

```bash
~/workspace/genlayer/portal-venv/bin/python scripts/deploy_and_demo.py
```

The script deploys `StakeBond` (or reuses `STAKEBOND_ADDRESS` when set), registers two validators, posts both bonds, runs a priming-while-offline claim with a defense (expecting `UPHELD` or `PARTIAL` with the payout asserted against readbacks) and a refuted double-sign claim adjudicated after a zero-length defense window (expecting `REJECTED`), exercises the adversarial paths (close/withdraw with an open claim, adjudicate replay, rejected-fingerprint refile, withdraw replay), then closes both registrations and withdraws the remainders. The transcript is written to `tests/studionet-demo-transcript.txt`.

## Live on Studionet (2026-12-14)

- Contract: [0x5437D1621910FeECC360422436a366c497D3F446](https://explorer-studio.genlayer.com/address/0x5437D1621910FeECC360422436a366c497D3F446)
- Deploy tx: [0xca6c291cdb95ca1cd204d3e0d4cc05e4c16fe926d3e819191b9e6cc530641bfd](https://explorer-studio.genlayer.com/tx/0xca6c291cdb95ca1cd204d3e0d4cc05e4c16fe926d3e819191b9e6cc530641bfd)
- Adjudicate claim 1 — **UPHELD, 2500 bps, 0.0125 GEN paid to challenger**: [0x67ae7cfbca04c76313a17eb96def1bf403aafdc26d6acbcc02f4bd6ece884d04](https://explorer-studio.genlayer.com/tx/0x67ae7cfbca04c76313a17eb96def1bf403aafdc26d6acbcc02f4bd6ece884d04)
- Adjudicate claim 2 — **REJECTED, 0 bps, held unchanged, fingerprint locked**: [0xcc37d20c2503986e532e1a4e1c4b526b0c28e9bef8565b96492ce3595223130b](https://explorer-studio.genlayer.com/tx/0xcc37d20c2503986e532e1a4e1c4b526b0c28e9bef8565b96492ce3595223130b)
- Web explorer/usage: https://bearbaba.github.io/stakebond/
- Demo video: `demo-video.mp4` in this repo
- Full evidence: [docs/E2E_EVIDENCE.md](docs/E2E_EVIDENCE.md) — 20 finalized
  transactions including 6 negative proofs (close/withdraw with open claim,
  adjudicate replay, rejected-fingerprint refile, withdraw replays), each
  proven by unchanged state readbacks. Conservation: 0.08 GEN bonded =
  0.0125 slashed + 0.0675 returned + 0 held.

## Limits

- One defense brief per claim (revisable until adjudication); one claim per `claim_id`; claims require a posted bond with `held > 0` on an open (`BONDED`) registration.
- Slash percentages apply to the currently held bond, so successive upheld claims slash the remainder, not the original bond.
- Withdrawal requires operator closure; there is no time-based unlock path.
- Challengers post no bond; spam resistance for refuted claims comes from the fingerprint lock, not from challenger stake.
- Bonds are capped at 10^24 wei; rules text at 5,000 characters; evidence and defense briefs at 12,000 characters; defense windows at 30 days.
- The operator is trusted to register validators honestly and to trigger adjudication; the operator cannot alter rules, evidence, or verdicts after sealing, and cannot move bond funds except through adjudication settlement and validator withdrawal.
