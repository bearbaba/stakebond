# STAKEBOND security checklist

Each item maps to the unit test(s) in `tests/test_stakebond.py` that prove it against the local GenVM stub. Real consensus and LLM behaviour are verified on Studionet by `scripts/deploy_and_demo.py`.

## Registration and bond custody

- [ ] Only the operator may register validators — `test_register_by_non_operator_reverts`
- [ ] One registration per validator id; duplicate ids revert — `test_register_duplicate_id_reverts`
- [ ] Bond amount is bounded (`0 < bond <= 10^24` wei) — `test_register_zero_bond_reverts`, `test_register_oversized_bond_reverts`
- [ ] Rules text is size-bounded and sealed with a snapshot hash over id, address, rules, bond, and window — `test_register_oversized_rules_reverts`, `test_register_records_rules_bond_and_snapshot`
- [ ] Only the registered validator address may post the bond — `test_post_bond_wrong_sender_reverts`
- [ ] The posted amount must equal the registered bond exactly — `test_post_bond_wrong_amount_reverts`
- [ ] The bond can be posted only once — `test_post_bond_twice_reverts`
- [ ] A correct posting holds the full amount and conserves — `test_post_bond_holds_exact_amount`

## Claims

- [ ] A claim requires a posted bond on an open registration — `test_file_claim_without_bond_reverts`, `test_claim_after_close_reverts`
- [ ] The validator cannot claim against itself — `test_file_claim_by_validator_self_reverts`
- [ ] One claim per claim id — `test_file_claim_duplicate_id_reverts`
- [ ] The cited clause must appear verbatim in the sealed rules — `test_file_claim_clause_not_in_rules_reverts`
- [ ] Requested slash is bounded to 1–10000 bps — `test_file_claim_bps_out_of_range_reverts`
- [ ] Claim/evidence text containing the reserved UNTRUSTED delimiters is rejected (prompt-injection breakout) — `test_file_claim_delimiter_breakout_reverts`
- [ ] Filing records evidence hashes, the claim fingerprint, and the open-claim count — `test_file_claim_records_fingerprint_and_open_count`

## Defense and adjudication gates

- [ ] Only the validator or the operator may submit the defense — `test_defense_by_stranger_reverts`, `test_defense_by_validator_and_operator_work`
- [ ] The defense is sealed once a verdict exists — `test_defense_after_verdict_reverts`
- [ ] Only the operator may trigger adjudication — `test_adjudicate_by_non_operator_reverts`
- [ ] Adjudication before the defense window passes, with no defense, reverts — `test_adjudicate_before_defense_within_window_reverts`
- [ ] Adjudication after the window, with no defense, works — `test_adjudicate_after_window_without_defense_works`
- [ ] A claim can be adjudicated only once — `test_double_adjudicate_reverts`

## Verdict grounding and consensus

- [ ] A quote that is not verbatim in the claim/evidence/defense record is rejected — `test_ungrounded_quote_rejected_by_leader`
- [ ] A clause that is not verbatim in the sealed rules is rejected — `test_ungrounded_clause_rejected_by_leader`
- [ ] A leader candidate with the agreed outcome/bps but a fabricated quote absent from the filed record is rejected by validators; nothing persists or settles — `test_leader_fabricated_quote_rejected_despite_agreed_outcome`
- [ ] A leader candidate citing a different clause than the one filed with the claim is rejected despite agreed outcome/bps — `test_leader_wrong_clause_rejected_despite_agreed_outcome`
- [ ] Candidate grounding (quote in stored record, clause exactly the filed clause) is enforced deterministically before persistence/settlement — `test_validate_candidate_grounds_quote_and_filed_clause`
- [ ] Slash bps above the requested amount are rejected — `test_bps_above_requested_rejected`
- [ ] Outcome/bps consistency is enforced (`REJECTED` ⇒ 0, `UPHELD` ⇒ requested, `PARTIAL` ⇒ strictly between) — `test_outcome_bps_inconsistency_rejected`
- [ ] Validator disagreement on `(outcome, slash_bps)` leaves the claim open with funds untouched — `test_validator_disagreement_leaves_claim_open`
- [ ] The verdict digest re-derives from the claim, snapshot, evidence hashes, outcome, bps, and grounded quote/clause — `test_verdict_digest_rederives`

## Settlement and money safety

- [ ] `UPHELD` pays `held * requested_bps // 10000` to the challenger — `test_upheld_full_slash_math_and_payout`
- [ ] `PARTIAL` pays the agreed lower bps — `test_partial_slash_math`
- [ ] Slash rounding floors exactly — `test_slash_rounding_floor_exact`
- [ ] Successive slashes apply to the remaining held bond — `test_second_slash_applies_to_remaining_held`
- [ ] `REJECTED` moves no money and locks the challenger + validator + clause fingerprint against re-filing — `test_rejected_zero_slash_and_fingerprint_lock`
- [ ] Storage is settled before any transfer (zero-before-transfer), and conservation `held + slashed_paid + returned == bond` is asserted on every money write — asserted in `_save_validator`; exercised by `test_upheld_full_slash_math_and_payout`, `test_withdraw_after_close_pays_remainder_once`, `test_conservation_across_two_validators`

## Closure and withdrawal

- [ ] The operator cannot close a registration with open claims — `test_close_with_open_claim_reverts`
- [ ] Withdrawal with an open claim reverts — `test_withdraw_with_open_claim_reverts`
- [ ] Withdrawal before operator closure reverts — `test_withdraw_before_close_reverts`
- [ ] After closure the validator — and only the validator — withdraws the remainder exactly once; replay reverts — `test_withdraw_after_close_pays_remainder_once`

## Residual trust and limits

- The operator registers validators and triggers adjudication. The operator cannot edit sealed rules, claim/evidence/defense records, or verdicts, and cannot withdraw bond funds.
- Challengers stake nothing; the fingerprint lock stops replays of refuted allegations but does not price first-time frivolous claims. A deployment that needs stronger spam resistance should add a challenger bond.
- LLM judgment quality is a consensus property, not a code property: grounding checks bound what a verdict can cite, but a verdict that is grounded yet wrong on the merits is possible. The defense window and the verbatim-quote requirement are the mitigations shipped here.
