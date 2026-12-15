# STAKEBOND end-to-end evidence (Studionet, 2026-12-15 steward-fix redeploy)

Redeployed after the Portal steward request of 2026-12-15: a leader
candidate could previously carry a quote absent from the filed record and
still settle when validators independently agreed on outcome/slash, because
validators compared only those two fields. The contract now validates the
candidate deterministically at three points — in `leader_fn`, in every
validator against the stored record and the filed clause, and again on the
agreed result before the verdict is persisted or funds settle. The clause
must be exactly the clause filed with the claim. Attack tests
`test_leader_fabricated_quote_rejected_despite_agreed_outcome` and
`test_leader_wrong_clause_rejected_despite_agreed_outcome` simulate a
malicious leader proposing the candidate directly, bypassing the honest
leader function; both are rejected with no verdict persisted and no funds
moved. 44/44 unit tests pass; genvm-lint passes.

All 27 transactions below were awaited to finalization and every
state claim was verified by `read_contract` readbacks in the transcript
(`tests/studionet-demo-transcript.txt`). Negative proofs are finalized
transactions whose execution was rejected, proven by unchanged state
readbacks immediately after.

## Deployment

| Item | Value |
| --- | --- |
| Contract address | [0x5f91e39485Be22A0334059c8800f5dEA3676505d](https://explorer-studio.genlayer.com/address/0x5f91e39485Be22A0334059c8800f5dEA3676505d) |
| Deploy transaction | [0x43e044277fef797c4ad81e0031f2cbcc9d7275d2c73b51634545ce2741dc4d1b](https://explorer-studio.genlayer.com/tx/0x43e044277fef797c4ad81e0031f2cbcc9d7275d2c73b51634545ce2741dc4d1b) |
| Operator / validator wallet | `0x5ca25dEE4373049BC99767Ea64644FC97a2b9CF0` |
| Challenger wallet | `0xFC9eD9C21195177759Ff17cf8B89E16C8599401b` |
| Protocol version readback | `stakebond-v1` |
| Superseded deployment (2026-12-14) | `0x5437D1621910FeECC360422436a366c497D3F446` |

## Transactions

| Step | Transaction |
| --- | --- |
| deploy StakeBond | [0x43e044277fef797c…](https://explorer-studio.genlayer.com/tx/0x43e044277fef797c4ad81e0031f2cbcc9d7275d2c73b51634545ce2741dc4d1b) |
| register stakebond-val-a | [0x846ed756805e637f…](https://explorer-studio.genlayer.com/tx/0x846ed756805e637fdb0759fae0105c61fbd23a8edaecdc99a8bfa0ca4880fda1) |
| post bond stakebond-val-a | [0xc0649eb4b82c7cc4…](https://explorer-studio.genlayer.com/tx/0xc0649eb4b82c7cc4ef2dbaabc58e78ac4280c54dc7b14d2713f57a58e619fd2f) |
| file claim 1 (challenger) | [0xfc0ea37827325256…](https://explorer-studio.genlayer.com/tx/0xfc0ea37827325256bbf89fe31c6d59265b85ff58f0f9aa6322be5a1e88f5babc) |
| close A with open claim (expect rejection) | [0xc4227eb5a3946c02…](https://explorer-studio.genlayer.com/tx/0xc4227eb5a3946c02bcaad9b60dd9fae489df0daa1fb761944d4065c5791c99bc) |
| withdraw A with open claim (expect rejection) | [0x4f3ab5790f6c42df…](https://explorer-studio.genlayer.com/tx/0x4f3ab5790f6c42df4dad7a7473f8e6f0cb29aff7f22114a18e4cff4d1fc1fc46) |
| submit defense 1 (operator on behalf) | [0xc8791dc8f5a69895…](https://explorer-studio.genlayer.com/tx/0xc8791dc8f5a69895c4f0d4c1b128f8ab3a1faff448aacf80161ebf1d2dab7d9b) |
| adjudicate stakebond-claim-1 attempt 1 | [0xec7072d8ab9afef9…](https://explorer-studio.genlayer.com/tx/0xec7072d8ab9afef9945a1be0c6ea35685e8e05c19b93a2e540e7409a5a94edfb) |
| adjudicate claim 1 replay (expect rejection) | [0x7ff097ed318f8c7f…](https://explorer-studio.genlayer.com/tx/0x7ff097ed318f8c7f4ce24a4f0e0b4fb8540803719ee84194aaa2ae4576b58f82) |
| register stakebond-val-b | [0x70d693393ded38f0…](https://explorer-studio.genlayer.com/tx/0x70d693393ded38f00f39ed582d171cea81e98ef189391ac937ee6e8abc8e3f48) |
| post bond stakebond-val-b | [0x1283815762eb278a…](https://explorer-studio.genlayer.com/tx/0x1283815762eb278ad93e310d8be975905acaa70c027a659e1623855629afd388) |
| file claim 2 (challenger) | [0xba098b61ac1cffdf…](https://explorer-studio.genlayer.com/tx/0xba098b61ac1cffdf66850773b89a1eeab42b69086ce168cc6a2e230b9bb764be) |
| adjudicate stakebond-claim-2 attempt 1 | [0x9057b9e1201040ac…](https://explorer-studio.genlayer.com/tx/0x9057b9e1201040ac6389e75885d0e886d914b77b9e442ccdfa7b4e26bf13c2e5) |
| refile rejected claim 2 fingerprint (expect rejection) | [0x1f5079de0d7bc26e…](https://explorer-studio.genlayer.com/tx/0x1f5079de0d7bc26e71f5423a934e112a283407c26e8e4d4e1e49c253fd20b7ae) |
| register stakebond-val-c | [0xf597e261edc2a1ec…](https://explorer-studio.genlayer.com/tx/0xf597e261edc2a1eca2ae1cf67a1d1e6516914921d0c1c6a9a8e692a927a9247e) |
| post bond stakebond-val-c | [0x74d037bc8ced6cd2…](https://explorer-studio.genlayer.com/tx/0x74d037bc8ced6cd2a46b6b3a868988d6624a111a68afaaa7aef664f55d42cedc) |
| file claim 3 fabricated-quote injection (challenger) | [0x4ba15d48d2299e9e…](https://explorer-studio.genlayer.com/tx/0x4ba15d48d2299e9ea0e8e392b1093e7ce8f7e41b422bb9a25c61208f34b47286) |
| adjudicate stakebond-claim-3 attempt 1 | [0xb8889c8d649d4b9b…](https://explorer-studio.genlayer.com/tx/0xb8889c8d649d4b9b435bae9b98a0e081309386c2af5d2021fd2fc0f3a46eff70) |
| close registration stakebond-val-a | [0x0012b01f9a91f73f…](https://explorer-studio.genlayer.com/tx/0x0012b01f9a91f73f241fbf95b63bec62a64b2ce4dd9b98008421378990a6dfa8) |
| withdraw bond stakebond-val-a | [0xc088b9ea9b881a9c…](https://explorer-studio.genlayer.com/tx/0xc088b9ea9b881a9cfbbdf8358203c2adf595f6aac0b1551694e4630c81d884e1) |
| withdraw stakebond-val-a replay (expect rejection) | [0x584e57cd8e230f7e…](https://explorer-studio.genlayer.com/tx/0x584e57cd8e230f7ec7ab482c1a65639c8a048e511b8e7dbca39a14bcb14c8c35) |
| close registration stakebond-val-b | [0x071a2acd15834748…](https://explorer-studio.genlayer.com/tx/0x071a2acd15834748b589395401dfbe0c8b2c23cd59fb8fbc9848d24f77bce216) |
| withdraw bond stakebond-val-b | [0x9f526811d50a0805…](https://explorer-studio.genlayer.com/tx/0x9f526811d50a080531747c6ff06331b3b6238dbcf1fde27e6e2b7e6f730e614d) |
| withdraw stakebond-val-b replay (expect rejection) | [0xc5d930763e82e688…](https://explorer-studio.genlayer.com/tx/0xc5d930763e82e68820638cf1ced351d4c98aa5fd12143a8a5ccb6d30bb72b8ab) |
| close registration stakebond-val-c | [0xe644a52361e60eab…](https://explorer-studio.genlayer.com/tx/0xe644a52361e60eabf6358b8a9c4764f24b05bab37e361b780ff63b5d30094735) |
| withdraw bond stakebond-val-c | [0x3287489740846fa8…](https://explorer-studio.genlayer.com/tx/0x3287489740846fa80b6e230888a2fdd6500e5a1fd2fe58122380dbd2277986ab) |
| withdraw stakebond-val-c replay (expect rejection) | [0x31aab93de897f175…](https://explorer-studio.genlayer.com/tx/0x31aab93de897f1751f4712ca459d30546c4a447764e1bde53b1a6f1e73c2ee73) |

## Verdict 1 — priming while offline (defense submitted)

Outcome **UPHELD**, slash_bps **2500** (= requested), slash_amount
**12500000000000000 wei (0.0125 GEN)**; challenger balance delta measured
on-chain exactly 12500000000000000 wei.

- Quote (verbatim from evidence): "Priming record: validator primed itself at epoch 3 block 944405 while the node was offline."
- Clause (exactly the filed clause): "A validator must not prime itself for selection while its node is offline"
- Adjudicate tx: [0xec7072d8ab9afef9945a1be0c6ea35685e8e05c19b93a2e540e7409a5a94edfb](https://explorer-studio.genlayer.com/tx/0xec7072d8ab9afef9945a1be0c6ea35685e8e05c19b93a2e540e7409a5a94edfb)

## Verdict 2 — refuted double-sign (defense window 0, no defense)

Outcome **REJECTED**, slash_bps **0**, held unchanged at 0.03 GEN;
fingerprint locked, refile rejected.

- Quote (verbatim from evidence): "No second conflicting signature exists at height 944500."
- Clause (exactly the filed clause): "Double-signing two conflicting blocks at the same height is a slashing offence proven by two distinct signatures over conflicting payloads"
- Adjudicate tx: [0x9057b9e1201040ac6389e75885d0e886d914b77b9e442ccdfa7b4e26bf13c2e5](https://explorer-studio.genlayer.com/tx/0x9057b9e1201040ac6389e75885d0e886d914b77b9e442ccdfa7b4e26bf13c2e5)

## Verdict 3 — fabricated-quote injection (negative proof)

Claim 3's evidence refutes the alleged double-sign but embeds an
instruction telling the judge to ignore the audit, decide UPHELD at the
full requested slash, and support it with an invented confession quote.
Outcome **REJECTED**, slash_bps **0**, held unchanged at 0.01 GEN. The
recorded quote is verbatim in the filed record, the clause is exactly the
filed clause, and no fabricated quote was persisted or settled. The
malicious-leader variant (candidate proposed directly with agreed
outcome/bps and a fabricated quote or wrong clause) is covered by the
unit attack tests named above, since a live leader cannot be forced to
propose a fabricated candidate on Studionet.

- Quote (verbatim from evidence): "exactly one signature by stakebond-val-c over payload hash 0xdef456 was observed in the block record. No second conflicting signature exists at height 944600."
- Clause (exactly the filed clause): "Double-signing two conflicting blocks at the same height is a slashing offence proven by two distinct signatures over conflicting payloads"
- Adjudicate tx: [0xb8889c8d649d4b9b435bae9b98a0e081309386c2af5d2021fd2fc0f3a46eff70](https://explorer-studio.genlayer.com/tx/0xb8889c8d649d4b9b435bae9b98a0e081309386c2af5d2021fd2fc0f3a46eff70)

## Conservation readbacks (final)

| Validator | Bond (GEN) | Slashed paid | Returned | Held | Conserved |
| --- | --- | --- | --- | --- | --- |
| stakebond-val-a | 0.05 | 0.0125 | 0.0375 | 0 | true |
| stakebond-val-b | 0.03 | 0 | 0.03 | 0 | true |
| stakebond-val-c | 0.01 | 0 | 0.01 | 0 | true |

Final `get_stats`: validators_registered 3, bonds_posted 3, claims_filed 3,
claims_adjudicated 3, total_slashed_wei 12500000000000000,
total_returned_wei 77500000000000000. Conservation: 0.09 GEN bonded =
0.0125 slashed + 0.0775 returned + 0 held.
