# STAKEBOND end-to-end evidence (Studionet, 2026-12-14)

All 20 transactions were awaited to finalization
(`wait_for_transaction_receipt(wait_until="finalized")`) and every state
claim below was verified by `read_contract` readbacks in the transcript
(`tests/studionet-demo-transcript.txt`). Negative proofs are finalized
transactions whose execution was rejected, proven by unchanged state
readbacks immediately after.

## Deployment

| Item | Value |
| --- | --- |
| Contract address | [0x5437D1621910FeECC360422436a366c497D3F446](https://explorer-studio.genlayer.com/address/0x5437D1621910FeECC360422436a366c497D3F446) |
| Deploy transaction | [0xca6c291cdb95ca1cd204d3e0d4cc05e4c16fe926d3e819191b9e6cc530641bfd](https://explorer-studio.genlayer.com/tx/0xca6c291cdb95ca1cd204d3e0d4cc05e4c16fe926d3e819191b9e6cc530641bfd) |
| Operator / validator wallet | `0x5ca25dEE4373049BC99767Ea64644FC97a2b9CF0` |
| Challenger wallet | `0xFC9eD9C21195177759Ff17cf8B89E16C8599401b` |
| Protocol version readback | `stakebond-v1` |

## Transactions

| Step | Transaction | Observed |
| --- | --- | --- |
| Deploy StakeBond | [0xca6c291cdb95ca1c…](https://explorer-studio.genlayer.com/tx/0xca6c291cdb95ca1cd204d3e0d4cc05e4c16fe926d3e819191b9e6cc530641bfd) | FINALIZED · stakebond-v1 |
| Register validator A (rules sealed, 0.05 GEN bond, 120s defense window) | [0x5d3b6b40c8a010be…](https://explorer-studio.genlayer.com/tx/0x5d3b6b40c8a010be7d404b525b27902565de3c32512801e0b0e666f471018183) | REGISTERED |
| Post bond A 0.05 GEN | [0xdb0952968b2881aa…](https://explorer-studio.genlayer.com/tx/0xdb0952968b2881aa0d9d87f0b12f94c47729581576a933a84e712b03b961040b) | BONDED · held = bond |
| File claim 1 — priming while offline, 2500 bps requested | [0xe30aa8f0e7260ec7…](https://explorer-studio.genlayer.com/tx/0xe30aa8f0e7260ec70e403749172920872e3a45289625c220dc79b60caf20aa4b) | OPEN |
| Close A with open claim | [0x4f304cfa743a8ba7…](https://explorer-studio.genlayer.com/tx/0x4f304cfa743a8ba7d94db888f9cc8417302850a0a2bb2dc12f4190a2e32438fb) | REJECTED · state unchanged |
| Withdraw A with open claim | [0xff7b4e5e76ae048b…](https://explorer-studio.genlayer.com/tx/0xff7b4e5e76ae048b30b969228b98047add31d5c1a85e405e3273b316febc79cf) | REJECTED · state unchanged |
| Submit defense 1 (automation during restart, leniency plea) | [0x3e256ec06bc3e220…](https://explorer-studio.genlayer.com/tx/0x3e256ec06bc3e220b99b4b44692911661a30773453dee0a4ca8313d7b7faa2db) | Defense recorded |
| Adjudicate claim 1 by consensus | [0x67ae7cfbca04c763…](https://explorer-studio.genlayer.com/tx/0x67ae7cfbca04c76313a17eb96def1bf403aafdc26d6acbcc02f4bd6ece884d04) | UPHELD · 2500 bps · 0.0125 GEN to challenger |
| Adjudicate claim 1 replay | [0xcaccaa469c59a1a8…](https://explorer-studio.genlayer.com/tx/0xcaccaa469c59a1a80019d6a6588c685f650da44dafc3ecca5bd116111eccf391) | REJECTED · verdict sealed |
| Register validator B (0.03 GEN bond, 0s defense window) | [0x5d72c006ff40a4e1…](https://explorer-studio.genlayer.com/tx/0x5d72c006ff40a4e19132ee4fcb6a48f24bb1f2d746aeaabb384c36f026150dfb) | REGISTERED |
| Post bond B 0.03 GEN | [0xea855ba92f23b7f5…](https://explorer-studio.genlayer.com/tx/0xea855ba92f23b7f5fbf035b1101233481b6191b272af76fa56b4112b076def56) | BONDED · held = bond |
| File claim 2 — alleged double-sign, 5000 bps requested | [0xfa67916b7d2d93dd…](https://explorer-studio.genlayer.com/tx/0xfa67916b7d2d93dd59a045088941678cef88ee6f48e9521623706b52cb265d26) | OPEN |
| Adjudicate claim 2, no defense (window passed) | [0xcc37d20c2503986e…](https://explorer-studio.genlayer.com/tx/0xcc37d20c2503986e532e1a4e1c4b526b0c28e9bef8565b96492ce3595223130b) | REJECTED · 0 bps · held unchanged |
| Refile rejected fingerprint | [0x8a7e844c0ce3882a…](https://explorer-studio.genlayer.com/tx/0x8a7e844c0ce3882ad5a2551bd7c459da7f3872b0eb9cea6617ae15868a7c1b8b) | REJECTED · no new claim |
| Close registration A | [0x8b24adc9b593d809…](https://explorer-studio.genlayer.com/tx/0x8b24adc9b593d809306159cd54f311876cbaf88bbafdaea2a80e8fe254eaa5f5) | CLOSED |
| Withdraw bond A remainder 0.0375 GEN | [0x861485ec5dd9127e…](https://explorer-studio.genlayer.com/tx/0x861485ec5dd9127eb93627d167bf7cd140f3af90738d30d6d9c1267c516ab625) | WITHDRAWN · conserved |
| Withdraw A replay | [0x59a20fbb50532846…](https://explorer-studio.genlayer.com/tx/0x59a20fbb5053284643cd818b50a4199b4228e158f6f1fd7c5917c1520a77a4e1) | REJECTED · exactly once |
| Close registration B | [0x8ec78475e75963f6…](https://explorer-studio.genlayer.com/tx/0x8ec78475e75963f62c7c85266fb1d78e23644c69c9ad5a25c1e60fcd1bc182cd) | CLOSED |
| Withdraw bond B full 0.03 GEN | [0x09db105a75cfcf66…](https://explorer-studio.genlayer.com/tx/0x09db105a75cfcf669e3fe783783e1262a7efebcf31f0d6ea87db03901a6b2a4f) | WITHDRAWN · conserved |
| Withdraw B replay | [0x2ef5bba80b69e9ba…](https://explorer-studio.genlayer.com/tx/0x2ef5bba80b69e9bac5554dfd386a564a4abcbf765107ac4a1d7c6df78840e746) | REJECTED · exactly once |

## Verdict 1 — priming while offline (defense submitted)

Outcome **UPHELD**, slash_bps **2500** (= requested), slash_amount
**12500000000000000 wei (0.0125 GEN)**. Challenger balance delta measured
on-chain: exactly 12500000000000000 wei = held_before × 2500 // 10000.

- Quote (verbatim from evidence): "Priming record: validator primed itself at epoch 3 block 944405 while the node was offline."
- Clause (verbatim from sealed rules): "A validator must not prime itself for selection while its node is offline"
- Reason: The log and priming record establish that the validator primed itself while offline, and the defense admits the automated call occurred during that offline period. Returning online before duties began and missing no duties do not negate the cited breach or establish lesser severity under the rules.
- Verdict digest: `c96c05577e1a68074ab1e1ea48fba040616eaaf55492fc67b7333f1aea9364c4`
- Snapshot hash (validator A): `7008f71cfddb1534f59bdb924605b57eadfdb34010d9225a4a12b9dc874b785d`

## Verdict 2 — refuted double-sign (defense window 0, no defense)

Outcome **REJECTED**, slash_bps **0**, slash_amount **0**, held unchanged
at 0.03 GEN; the challenger + validator + clause fingerprint is locked —
the refile transaction was rejected and no new claim exists.

- Quote (verbatim from evidence): "exactly one signature by stakebond-val-b over payload hash 0xabc123 was observed in the block record. No second conflicting signature exists at height 944500."
- Clause (verbatim from sealed rules): "Double-signing two conflicting blocks at the same height is a slashing offence proven by two distinct signatures over conflicting payloads"
- Reason: The evidence record explicitly states that only one signature was observed and no second conflicting signature exists, failing to prove the requirement of two distinct signatures over conflicting payloads.
- Verdict digest: `aa94707237c7a47a58976e9376e2679a27666f4e55a872a116a2945e836105f9`
- Snapshot hash (validator B): `bd6d91de925c29c26c12f7cc1ac58d12ebc508c8a933adb1125f238345f0f529`

## Conservation readbacks (final)

| Validator | Bond (GEN) | Slashed paid | Returned | Held | Conserved |
| --- | --- | --- | --- | --- | --- |
| stakebond-val-a | 0.05 | 0.0125 | 0.0375 | 0 | true |
| stakebond-val-b | 0.03 | 0 | 0.03 | 0 | true |

Final `get_stats`: validators_registered 2, bonds_posted 2, claims_filed 2,
claims_adjudicated 2, total_slashed_wei 12500000000000000,
total_returned_wei 67500000000000000.
