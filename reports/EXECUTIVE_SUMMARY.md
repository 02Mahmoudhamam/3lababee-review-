# 3lababee · Executive Summary

**Status:** internal review draft by Mahmoud Hamam's engineering review, awaiting Mahmoud's approval. Findings, ratings and answers are proposals. Product and commercial decisions belong to the authorized company decision-maker. Nothing has been submitted to the Flow Explorer or sent outside the review.

## What was reviewed

The review assessed all 29 business flows in the design handoff, the Vendor banking area, and every open question (31) and design conflict (25). Each flow was traced step by step through the mobile app, the backend and the CMS source. The release app (build 19) was run on an isolated emulator.

**Limits.** No test backend or test accounts were available, so no journey behind sign-in could be run. Most conclusions therefore rest on reading the source, which declares build 16; the release is build 19, and the two are not proven identical. The design files (Figma) were unavailable. Configuration files were not read, and no locker hardware was used.

## Conclusions

1. **The product is largely built.** Most designed steps exist in the source. The scheduled-services module in particular is carefully engineered: server-side pricing, ownership checks, row locks and safe retries.
2. **Access control is the main weakness.** Fifteen of the sixteen Critical findings are permission or role concerns, including transport security and a hard-coded administrator credential. Many server endpoints accept any signed-in caller, including an anonymous guest, and several trust the user ID that the app sends. As a result, other customers' phone numbers, addresses, order lists, delivery PINs and locker codes can be read, and orders can be cancelled by strangers.
3. **Paying customers are at risk.** A customer who has paid can still lose an order or subscription, because the payment deadline is not renewed: for orders, a request for a new receipt does not reopen it; for subscriptions, it keeps running while the vendor reviews the receipt. Cancellations open no refund record. A new locker purchase cannot be paid in the app at all.
4. **Physical access is not tied to the door.** Several paths record a parcel as collected or delivered without a door opening, or let a door open for someone who no longer holds the job.
5. **Operations lack tools.** The CMS snapshot reviewed has no page for many actions the journeys depend on, among them subscription-service administration, overdue receipt reviews and deadline extensions, locker purchase review and activation, captain document review, and stalled parcel relays.
6. **Traffic is unencrypted by default, and certificate checks are off.** The review proposes fixing this first, because every other control depends on it.

## Findings at a glance

| Severity (proposed) | Findings |
|---|---:|
| Critical | 16 |
| High | 75 |
| Medium | 81 |
| Low | 61 |
| **Total** | **233** |

The 233 findings comprise 208 found in individual flows and 25 shared findings that each describe one root cause across several flows. Each root cause is recorded once, as a shared finding; a flow keeps its own finding only where its impact differs, and then points to the shared one. Every finding is in [FINDINGS_REGISTER.csv](FINDINGS_REGISTER.csv).

## Decisions needed first

These decisions unblock the most work or close the money and access defects. Proposed answers are in [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md).

1. Provide an approved, isolated test environment with fictional accounts, so fixes can be proven.
2. Name the release build and supply its source revisions (Q-001, Q-028).
3. Adopt one payment rule: nothing expires while a receipt awaits review (Q-002, Q-003).
4. Decide cancellation and refund ownership, with an automatic refund record (Q-008, CF-003, CF-017).
5. Decide who may open which locker door, and what proves custody (Q-005; this also unblocks DF-021, locker sharing).
6. Decide delivery routes and the fallback when no locker is available (Q-006; this also unblocks DF-017, dispatch routing by recipient).

## Proposed order of work

The [IMPROVEMENT_ROADMAP.md](IMPROVEMENT_ROADMAP.md) proposes seven stages without dates. The first three are:

- **Stage 0, preconditions:** encrypted traffic and certificate checks, removal of a hard-coded administrator credential, and the test environment.
- **Stage 1, server-side access control:** enforce role, ownership and account status on the server, closing the Critical exposures.
- **Stage 2, money and physical access:** protect paid orders, record refunds and policy acceptance, and tie every custody step to a recorded door opening.

## Reports

| Report | Contents |
|---|---|
| [PRODUCT_AND_BUSINESS_REVIEW.md](PRODUCT_AND_BUSINESS_REVIEW.md) | Each journey: purpose, what works, gaps and decisions; money, trust and legal risks |
| [TECHNICAL_REVIEW.md](TECHNICAL_REVIEW.md) | Architecture, security, data and state, locker integration, build provenance |
| [CROSS_FLOW_ANALYSIS.md](CROSS_FLOW_ANALYSIS.md) | Problems shared across flows, and the decisions that hold up several flows |
| [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md) | Every decision needed, by decision-maker, with proposed answers |
| [IMPROVEMENT_ROADMAP.md](IMPROVEMENT_ROADMAP.md) | Proposed stages, dependencies and exit criteria |
| [REVIEW_COVERAGE.md](REVIEW_COVERAGE.md) | What was covered, evidence depth, limits and integrity checks |
| [FINDINGS_REGISTER.csv](FINDINGS_REGISTER.csv) | All 233 findings |
