# STAKEBOND consensus design

## What validators re-derive

When the operator calls `adjudicate(claim_id)`, the contract builds one judging prompt from sealed, on-chain state:

- the validator's staking rules, sealed at registration and pinned by `snapshot_sha256`;
- the claim's cited clause and requested slash in basis points;
- the untrusted record — claim text, evidence brief, and defense brief (or an explicit "no defense submitted" marker) — wrapped in `<<<UNTRUSTED_EVIDENCE>>>` delimiters.

Every validator independently runs its LLM over this prompt and produces a verdict object: `outcome`, `slash_bps`, `quote`, `clause`, `reason`. Nothing about the verdict is taken on trust from the leader: each validator first deterministically grounds the leader candidate itself (quote verbatim in the stored record, clause exactly the clause filed with the claim, outcome/bps consistency), then re-derives the verdict from the same sealed inputs and compares the decision-bearing fields. A leader candidate with a fabricated quote or a different clause is rejected even when the independent outcome and slash agree.

## Decision-bearing fields

Validators must agree on exactly two fields:

- `outcome` — `UPHELD`, `PARTIAL`, or `REJECTED`;
- `slash_bps` — the slash in basis points applied to the currently held bond.

These are the fields that determine where money goes. The `reason` text, and the specific `quote`/`clause` strings, are not required to match across validators: two honest validators can ground the same outcome in different verbatim quotes. Requiring textual identity would make consensus brittle without changing the economic result, so equivalence is defined over the outcome and the slash, and grounding is enforced separately and deterministically (below).

## Deterministic vs LLM split

The LLM decides only the judgment: whether the evidence record proves a breach of the cited clause, and at what severity. Everything else is deterministic code, checked for every candidate verdict at three points: inside `leader_fn`, by each validator on the leader candidate it is asked to accept, and once more on the agreed result before the verdict is persisted or any funds settle:

| Check | Rule |
| --- | --- |
| Quote grounding | `quote` is a nonempty verbatim substring of the claim + evidence + defense record |
| Clause grounding | `clause` is exactly the clause filed with the claim (itself verified verbatim in the sealed rules at filing) |
| Bps bounds | `slash_bps` is an integer in `0..10000` and at most the claim's `requested_bps` |
| Outcome consistency | `REJECTED` ⇒ `slash_bps == 0`; `UPHELD` ⇒ `slash_bps == requested_bps`; `PARTIAL` ⇒ `0 < slash_bps < requested_bps` |
| Explanation | `reason` is nonempty (stored truncated, never decision-bearing) |

Settlement is fully deterministic and happens in the same transaction after consensus:

- `slash_amount = held * slash_bps // 10000` (integer floor; slashes apply to the currently held bond, so successive upheld claims slash the remainder);
- storage is settled before any transfer (zero-before-transfer): `held` decreases, `slashed_paid` increases, the claim closes, and the verdict is recorded;
- conservation `held + slashed_paid + returned == bond` is asserted on the write;
- the slash is transferred to the challenger; a `REJECTED` outcome additionally locks the claim fingerprint (challenger + validator + clause hash) against re-filing.

The verdict digest pins the claim id, validator id, registration snapshot hash, claim/evidence/defense hashes, outcome, bps, slash amount, and the grounded quote and clause, so any third party can re-derive it from public records.

## Equivalence reasoning

Two verdicts are equivalent when they agree on `(outcome, slash_bps)`. This is the right equivalence for three reasons:

1. **It is exactly the economic content of the verdict.** The payout is a pure function of `held` and `slash_bps`; identical decision-bearing fields produce identical state transitions and identical transfers.
2. **It tolerates legitimate variation in justification.** Validators may pick different verbatim quotes or phrase reasons differently while reaching the same judgment. Textual equivalence would reject honest agreement.
3. **Grounding still binds every verdict — including the leader's.** Validators deterministically validate the leader candidate's quote against the stored record and its clause against the filed clause before comparing outcome/slash, and the agreed candidate is re-validated before persistence or settlement. A fabricated quote, a wrong clause, or an out-of-bounds slash fails closed: no verdict is recorded, no funds move, and the claim stays open for a later retry.

If validators disagree, `run_nondet_unsafe` yields no agreed result, the transaction records no verdict, and the claim remains `OPEN` with the bond untouched — disagreement can delay settlement but can never misdirect funds.

## Time and the defense window

Adjudication requires either a submitted defense or a passed defense window: `now > filed_at + defense_window_secs`, where `now` is the transaction timestamp (identical for leader and validators) and the window is sealed per validator at registration. A window of 0 lets adjudication proceed without a defense on the next transaction, which the demo uses for its second validator. The window rule is deterministic and is checked before any LLM call, so no consensus round is spent on a claim the validator still has time to defend.
