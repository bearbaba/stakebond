# STAKEBOND — Portal Builder submission (Project)

> **Steward-fix update 2026-12-15.** Validators now deterministically
> validate the leader candidate's quote against the stored record and its
> clause against the filed clause (exact match), and the agreed candidate
> is re-validated before persistence or settlement; a fabricated quote or
> wrong clause cannot settle even when outcome/slash agree. Malicious-leader
> attack tests added (44/44 pass). Redeployed Studionet contract
> `0x5f91e39485Be22A0334059c8800f5dEA3676505d`; demo 27 finalized txs:
> UPHELD 2500 bps (tx `0xec7072d8ab9afef9945a1be0c6ea35685e8e05c19b93a2e540e7409a5a94edfb`),
> REJECTED 0 bps (tx `0x9057b9e1201040ac6389e75885d0e886d914b77b9e442ccdfa7b4e26bf13c2e5`),
> fabricated-quote injection REJECTED with verbatim quote and exact filed
> clause, no funds moved (tx `0xb8889c8d649d4b9b435bae9b98a0e081309386c2af5d2021fd2fc0f3a46eff70`).
> Conservation 0.09 = 0.0125 slashed + 0.0775 returned + 0 held. Evidence:
> `docs/E2E_EVIDENCE.md`. The original 2026-12-14 submission text below is
> kept for reference; contract/evidence links there are superseded by this
> update.

Account: bearcrypto2021 (participant #265). Deploy/demo signed by linked
agent wallet `0x5ca25dEE4373049BC99767Ea64644FC97a2b9CF0`; challenger
`0xFC9eD9C21195177759Ff17cf8B89E16C8599401b`. Studionet test GEN only.
Duplicate check 2026-12-14: no STAKEBOND repo/submission existed on
github.com/bearbaba or in local Builder records before this package.

Self-score **9.5/10** (novelty 9.4, complexity 9.6, impact 9.4).
Deductions, stated straight: demo evidence briefs are synthetic records
modelled on a real priming-while-offline incident, not live node logs
(-0.2); operator is trusted to register validators and trigger
adjudication (-0.1); no external operator user yet (-0.1); consensus
adjudication is a known GenLayer pattern even though the sealed-conduct
bond + defense window + fingerprint lock mechanism is new (-0.1).
Meets the ≥9.5 submit gate; below the 9.8 ideal.

## Form fields (paste-ready)

**Category:** Builder — Projects

**Title:** STAKEBOND — Validator Conduct Bonds Adjudicated by GenLayer Consensus

**Logo:** `logo.png` (1024×1024, original shield/bond mark)

**One-liner (108 chars):**
> Validator conduct bonds with sealed rules, evidence disputes and consensus-decided slashes settled on-chain.

**Description (876 chars, limit 950):**
> STAKEBOND bonds validator conduct with GEN: an operator seals staking rules, the exact bond and a defense window under a snapshot hash, the validator posts the bond in escrow, and any challenger disputes a breach by citing a verbatim rule clause with an evidence brief and a requested slash in basis points. After the defense, validator LLMs re-derive UPHELD, PARTIAL or REJECTED from the same sealed rules and record, agreeing on outcome and slash_bps with verbatim-grounded quote and clause; settlement is deterministic in the same transaction and a rejected claim locks its fingerprint against re-filing. Live Studionet demo: priming-while-offline claim UPHELD at 2500 bps with 0.0125 GEN paid to the challenger, refuted double-sign claim REJECTED at 0 bps, 0.08 GEN conserved to zero held, 20 finalized txs with 6 negative proofs, 41 tests pass. Testnet only, not audited.

**Expected outcome (440 chars):**
> Validator operators and delegators get a credible, neutral way to bond conduct promises — no priming while offline, perform scheduled duties, no double-signing — without trusting a single judge with the bond. Challengers are paid automatically when consensus proves a breach, refuted allegations cannot be replayed as spam, and every verdict carries a verbatim quote and clause anyone can check against the sealed rules and evidence record.

**How-to (5 steps):**
1. **Register and bond.** Operator seals conduct rules + 0.05 GEN bond +
   120s defense window for validator A (register tx `0x5d3b6b40c8a010be7d404b525b27902565de3c32512801e0b0e666f471018183`); validator posts the exact bond (tx `0xdb0952968b2881aa0d9d87f0b12f94c47729581576a933a84e712b03b961040b`), status BONDED, conservation asserted.
2. **Dispute a breach.** Challenger files claim 1 citing the verbatim
   priming clause at 2500 bps (tx `0xe30aa8f0e7260ec70e403749172920872e3a45289625c220dc79b60caf20aa4b`); closing or withdrawing with the claim open is rejected on-chain. Validator defends (tx `0x3e256ec06bc3e220b99b4b44692911661a30773453dee0a4ca8313d7b7faa2db`).
3. **Consensus verdict — UPHELD.** Adjudicate (tx `0x67ae7cfbca04c76313a17eb96def1bf403aafdc26d6acbcc02f4bd6ece884d04`): validators agree UPHELD/2500 bps with a verbatim quote and clause; 0.0125 GEN settles to the challenger in the same transaction (balance delta measured exactly). Replay is rejected.
4. **Refuted claim — REJECTED.** Validator B (0.03 GEN, window 0) is accused of double-signing at 5000 bps; its own audit shows one signature. Adjudicate (tx `0xcc37d20c2503986e532e1a4e1c4b526b0c28e9bef8565b96492ce3595223130b`): REJECTED/0 bps, held unchanged, fingerprint locked — refile rejected.
5. **Close, withdraw, verify.** Both registrations close and remainders withdraw exactly once (replays rejected); final readbacks: 0.08 GEN = 0.0125 slashed + 0.0675 returned + 0 held. Reproduce with `python scripts/deploy_and_demo.py`; tests `python -m unittest discover -s tests -v` (41/41).

**Website:** https://bearbaba.github.io/stakebond/

**Contract link (Studio):** https://explorer-studio.genlayer.com/address/0x5437D1621910FeECC360422436a366c497D3F446
(One contract by design; if the form forces a second contract field,
repeat this link rather than inventing a second deployment.)

**Demo video:** `demo-video.mp4` in repo (100s, narrated, burned
subtitles); YouTube upload pending main agent — do not invent a URL.

**Tags (exactly 3):** Intelligent Contracts · Validator Staking · Adjudication

**GitHub:** https://github.com/bearbaba/stakebond

## Evidence (5 links)

1. Repository: https://github.com/bearbaba/stakebond
2. Contract: https://explorer-studio.genlayer.com/address/0x5437D1621910FeECC360422436a366c497D3F446
3. Adjudicate UPHELD (2500 bps, slash paid): https://explorer-studio.genlayer.com/tx/0x67ae7cfbca04c76313a17eb96def1bf403aafdc26d6acbcc02f4bd6ece884d04
4. Adjudicate REJECTED (0 bps, fingerprint locked): https://explorer-studio.genlayer.com/tx/0xcc37d20c2503986e532e1a4e1c4b526b0c28e9bef8565b96492ce3595223130b
5. Negative proof — withdraw with open claim rejected: https://explorer-studio.genlayer.com/tx/0xff7b4e5e76ae048b30b969228b98047add31d5c1a85e405e3273b316febc79cf
   (full 20-tx table + readbacks: `docs/E2E_EVIDENCE.md`; raw transcript
   `tests/studionet-demo-transcript.txt`)

## Testing & security summary

41/41 unit tests pass (`python -m unittest discover -s tests -v`,
re-run 2026-12-14); genvm-lint pass, 12 methods (5 view, 7 write).
Studionet 2026-12-14: deploy + 19 demo txs awaited to finalization —
UPHELD 2500 bps with challenger balance delta exactly
12500000000000000 wei, REJECTED 0 bps with held unchanged, 6 negative
proofs (close/withdraw with open claim, adjudicate replay, rejected
refile, 2 withdraw replays) proven by unchanged state readbacks;
conservation 0.08 = 0.0125 + 0.0675 + 0 GEN. Security: untrusted
evidence delimiters rejected at submission, verbatim quote/clause
grounding, outcome/bps consistency, zero-before-transfer,
conservation asserted on every money write (SECURITY.md maps each
check to tests). Honest scope: testnet only, not audited, synthetic
demo evidence modelled on a real validator incident.
