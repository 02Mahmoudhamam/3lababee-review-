# 3lababee · Improvement Roadmap

**Status:** internal review draft, awaiting Mahmoud Hamam's approval. This is a *Proposed* order of work, not an approved plan. It sets no dates, budgets or assignments; the authorized company decision-maker decides scope and timing.

The roadmap orders the review's 233 draft findings (208 flow findings and 25 shared findings, listed in [FINDINGS_REGISTER.csv](FINDINGS_REGISTER.csv)) into stages. A stage can start once its dependencies are met. Several stages can run in parallel where they touch different components. Each stage ends with a retest on an approved non-production backend: the review confirmed no runtime outcome for any authenticated journey, so a fix counts as verified only after that retest.

## Principles

- **Server first.** Most Critical and High findings come from rules enforced only in the app, or not at all. Each fix belongs on the server; app changes follow. The proposed baseline is [Q-025](../reviews/QUESTIONS_AND_CONFLICTS.md#q-025) and [Q-026](../reviews/QUESTIONS_AND_CONFLICTS.md#q-026).
- **One root cause, one fix.** A shared finding (SYS-Fnnn) is fixed once. Its flow instances are retested, not fixed separately. See [CROSS_FLOW_ANALYSIS.md](CROSS_FLOW_ANALYSIS.md).
- **Decision before design change.** Items rated *Notes only* wait for the related question or conflict to be decided. Defects that hold under any answer do not wait.
- **The severity floor stands.** Money, physical-access and personal-data defects are never below High (decision D02), so they are not deferred behind lower-rated work.

## Stage overview

```mermaid
flowchart LR
  S0["Stage 0<br/>Preconditions"] --> S1["Stage 1<br/>Server-side authorization<br/>and personal data"]
  S0 --> S2["Stage 2<br/>Money, consent<br/>and physical access"]
  S1 --> S2
  S1 --> S3["Stage 3<br/>State integrity<br/>and eligibility"]
  S2 --> S4["Stage 4<br/>Operations tooling"]
  S3 --> S4
  S1 --> S5["Stage 5<br/>Language and experience"]
  D["Management decisions<br/>(Q and CF records)"] --> S2
  D --> S3
  D --> S6["Stage 6<br/>Design alignment"]
  S4 --> S6
  S5 --> S6
```

| Stage | Purpose | Main records | Waits for |
|---|---|---|---|
| 0 | Make the system safe to test and the findings testable | SYS-F001, SYS-F002, SYS-F006, test environment, release baseline | Owner confirmations |
| 1 | Close the Critical access and personal-data exposures | SYS-F012, SYS-F013, SYS-F014, SYS-F016, SYS-F023 and their flow instances | Stage 0 |
| 2 | Stop the loss of paid orders, record refunds and consent, bind custody to the door | SYS-F024, SYS-F018, SYS-F020, SYS-F007, SYS-F008 | Stages 0 and 1; Q-002, Q-003, Q-005, Q-008, Q-015 |
| 3 | Make state changes consistent and eligibility server-enforced | SYS-F015, SYS-F017, SYS-F003 | Stage 1; Q-006, Q-009 |
| 4 | Give operations the tools the journeys assume | SYS-F004, SYS-F021, SYS-F022 | Stages 2 and 3 |
| 5 | Show every message in the user's language and resume interrupted journeys | SYS-F025, SYS-F019, SYS-F005 | Stage 1 for the error codes |
| 6 | Align the build with the decided design | Every *Notes only* item and *Confirmed Mismatch* assessment | Stages 4 and 5; all Q and CF decisions |

## Stage 0 · Preconditions

**Purpose.** Without encrypted transport and a test environment, no fix can be proven, and every other control can be bypassed on the network.

| Item | Records | Why first |
|---|---|---|
| Encrypted transport and certificate validation | [SYS-F001](../reviews/SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http), [SYS-F002](../reviews/SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) | Tokens, codes and personal data cross the network in clear text or to any host. Every other fix depends on this |
| Remove the hard-coded administrator credential | [SYS-F006](../reviews/SHARED_FINDINGS.md#sys-f006--a-hard-coded-administrator-credential-is-accepted-over-http-basic) | One credential opens every operator action |
| An approved, isolated test backend with fictional accounts | [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md), section 2.1 | Needed to retest anything in later stages |
| A release baseline: each component's source revision and the APK hash | [Q-028](../reviews/QUESTIONS_AND_CONFLICTS.md#q-028) | The review read build 16 source and observed build 19; equivalence is unproven |

**Exit criteria (from the records).** A release build makes no cleartext request, and a connection to a host with an invalid certificate fails. No credential literal remains in the security configuration, and an HTTP Basic request to an administrative path is refused. The test backend and accounts exist and are approved.

## Stage 1 · Server-side authorization and personal data

**Purpose.** Close the paths by which any token holder, including an anonymous guest, can act for another party or read their data.

| Theme | Shared record | Flow findings to retest |
|---|---|---|
| Endpoint access by role and account state | [SYS-F012](../reviews/SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts) | DF-014-F005, DF-028-F001 (Critical); DF-014-F002, DF-026-F002 |
| Ownership of the record acted on | [SYS-F013](../reviews/SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) | DF-007-F001, DF-007-F002, DF-007-F003, DF-012-F002, DF-021-F003, DF-022-F006 (Critical); DF-013-F004, DF-014-F001, DF-015-F002, DF-028-F004 |
| Account lookups | [SYS-F016](../reviews/SHARED_FINDINGS.md#sys-f016--account-lookups-resolve-any-account-by-phone-user-id-e-mail-or-exact-name-and-return-its-identity) | DF-015-F001 (Critical); DF-020-F001, DF-020-F002 |
| Public uploads | [SYS-F014](../reviews/SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory) | DF-011-F003, DF-028-F002 |
| Account status | [SYS-F023](../reviews/SHARED_FINDINGS.md#sys-f023--an-administrators-deactivation-is-not-a-distinct-account-state-so-verification-and-activation-paths-re-enable-the-account) | DF-011-F006, DF-024-F009 |

Flow-specific items in the same stage:

- authentication and recovery: DF-024-F001 (Critical; no attempt limit on the reset code), DF-024-F002, DF-024-F005, DF-024-F006, DF-031-F005;
- codes and PINs ([Q-004](../reviews/QUESTIONS_AND_CONFLICTS.md#q-004)): DF-012-F003, DF-014-F003;
- older endpoints that take the actor from the request: DF-012-F005;
- roles inside a store or a locker subscription: DF-009-F001, DF-018-F001, DF-010-F001, DF-010-F002, DF-021-F004, DF-021-F005, DF-021-F006;
- personal data kept or sent beyond need: DF-006-F001, DF-013-F004.

**Exit criteria (from the records).** A guest or unverified token receives 401 or 403 on every endpoint outside the allow-list, and every administrative operation returns 403 for a non-admin user. Every ownership-bound endpoint returns 403 or 404 for a caller who does not own the record, and no response carries another party's PIN, address or access code. Lookups refuse an e-mail, name or ID and are rate-limited. Document and receipt URLs need an authorized token. Phone verification and captain activation refuse a deactivated account.

## Stage 2 · Money, consent and physical access

**Purpose.** Proposed outcomes: a customer who has paid does not lose the order or the subscription (SYS-F024); a cancellation after payment opens a refund record (the proposed answer to Q-008); every custody step follows a recorded door opening (SYS-F018).

| Theme | Records | Decision needed |
|---|---|---|
| Payment window and receipt outcomes | [SYS-F024](../reviews/SHARED_FINDINGS.md#sys-f024--receipt-outcomes-do-not-govern-the-payment-window-so-a-customer-who-has-paid-can-lose-the-order-or-subscription): DF-001-F001, DF-008-F001; DF-027-F003 | [Q-002](../reviews/QUESTIONS_AND_CONFLICTS.md#q-002), [Q-003](../reviews/QUESTIONS_AND_CONFLICTS.md#q-003) |
| Refund records and cancellation | DF-003-F001, DF-007-F003 (refund part), DF-027-F003 | [Q-008](../reviews/QUESTIONS_AND_CONFLICTS.md#q-008), [CF-003](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-003), [CF-017](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-017) |
| In-app payment for locker purchases | DF-027-F001 (Critical) | [Q-002](../reviews/QUESTIONS_AND_CONFLICTS.md#q-002), [CF-019](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-019) |
| Payout accounts | [SYS-F007](../reviews/SHARED_FINDINGS.md#sys-f007--changes-to-a-vendors-payout-account-take-effect-for-customers-at-once-with-no-verification-audit-trail-or-notice), [SYS-F008](../reviews/SHARED_FINDINGS.md#sys-f008--bank-details-are-collected-in-two-unsynchronised-places-with-different-field-sets) | [Q-017](../reviews/QUESTIONS_AND_CONFLICTS.md#q-017), [CF-025](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-025) |
| Prices and money figures shown | DF-001-F002, DF-004-F002, DF-013-F001, DF-026-F001, DF-012-F007 (cash) | [Q-018](../reviews/QUESTIONS_AND_CONFLICTS.md#q-018) (DF-013 context) for captain pay |
| Policy and terms acceptance | [SYS-F020](../reviews/SHARED_FINDINGS.md#sys-f020--customers-accept-a-vendor-return-and-refund-policy-that-no-vendor-can-publish-and-acceptance-is-not-recorded); DF-024-F007 | [Q-015](../reviews/QUESTIONS_AND_CONFLICTS.md#q-015) |
| Custody bound to a door opening | [SYS-F018](../reviews/SHARED_FINDINGS.md#sys-f018--custody-steps-are-recorded-without-a-successful-door-opening): DF-002-F003, DF-012-F006, DF-016-F001 | [Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005) |
| Doors that open for the wrong party or not at all | DF-002-F001, DF-003-F005, DF-014-F004, DF-021-F002, DF-021-F007, DF-020-F007 | [Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005) |
| Holds and jobs that strand goods | DF-022-F004, DF-002-F002 | [Q-008](../reviews/QUESTIONS_AND_CONFLICTS.md#q-008), [CF-017](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-017) |

**Exit criteria (from the records).** In both the order and the subscription modules, nothing expires while a receipt awaits review; after a request for a new receipt the customer has a full window; an overdue review appears in an operations queue. Every payout account change creates a history record and a notice to the vendor. Checkout and the subscription confirmation show the applicable policy, and the order or request stores its identifier, version and acceptance time. On every listed path, a custody step without a successful opening of that leg's door is refused, and an accepted step links to its opening record.

## Stage 3 · State integrity and eligibility

**Purpose.** Proposed outcomes: concurrent actions produce one consistent outcome; only active, approved stores can sell; the database schema can be rebuilt from migrations.

| Theme | Records | Decision needed |
|---|---|---|
| Serialized state changes | [SYS-F015](../reviews/SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised): DF-009-F003, DF-012-F009, DF-018-F002, DF-027-F004 | None |
| Store status enforced on the server | [SYS-F017](../reviews/SHARED_FINDINGS.md#sys-f017--store-status-active-and-approved-is-enforced-only-by-the-shop-catalogue-and-client-navigation): DF-004-F001, DF-005-F001, DF-010-F005, DF-029-F001 | None |
| Schema created by migrations | [SYS-F003](../reviews/SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration) | None |
| Schedule and subscription consistency | DF-001-F002, DF-002-F006, DF-007-F006, DF-027-F002 | [Q-009](../reviews/QUESTIONS_AND_CONFLICTS.md#q-009), [CF-001](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-001) |
| Jobs left open after a cancellation | DF-012-F008 | [Q-007](../reviews/QUESTIONS_AND_CONFLICTS.md#q-007) |
| Routing and recipients | DF-017-F001 | [Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006) (blocks DF-017) |

**Exit criteria (from the records).** For each pair of concurrent actions named in the flow findings, a test produces one consistent outcome, and the database refuses a second live assignment. A store under review, rejected or deactivated cannot create, publish, invite or apply, and its offers are neither listed nor requestable. An empty database migrated with Flyway alone yields the full schema, and the ORM's validation passes against it.

## Stage 4 · Operations tooling

**Purpose.** The journeys assume an operator who can review documents, handle overdue receipts, release stuck holds and resolve failed relays. The CMS snapshot has no page for several of these actions.

| Theme | Records |
|---|---|
| Missing administrative pages | [SYS-F004](../reviews/SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis): DF-011-F005, DF-015-F005, DF-016-F004 and the operator queues defined in stage 2 |
| Door openings without a record | [SYS-F021](../reviews/SHARED_FINDINGS.md#sys-f021--unrestricted-door-openings-leave-no-durable-record) |
| Door error codes | [SYS-F022](../reviews/SHARED_FINDINGS.md#sys-f022--door-hardware-failures-lose-their-stable-error-code) |
| Bank data rules | [SYS-F009](../reviews/SHARED_FINDINGS.md#sys-f009--bank-field-rules-differ-from-the-bank-board), [SYS-F010](../reviews/SHARED_FINDINGS.md#sys-f010--the-bank-list-is-a-single-country-code-constant-and-the-stored-value-is-the-banks-name-not-its-id), [SYS-F011](../reviews/SHARED_FINDINGS.md#sys-f011--saved-account-confirmation-and-masking-of-banking-identifiers-are-not-implemented-consistently) |

**Exit criteria (from the records).** Each operator action named in the tickets can be done from an authenticated administrative tool, with an audit record. Each unrestricted door opening writes one record with actor, door, path and result. Each hardware error reaches the app with its code. Both bank forms enforce the same approved rules, stored bank values are codes, and identifiers are masked.

Which operator actions need a page first is a decision for the authorized company decision-maker. The review proposes the actions that release money or goods: overdue receipt reviews, refunds, stuck holds and failed relays.

## Stage 5 · Language and experience

| Theme | Records |
|---|---|
| Untranslated server errors | [SYS-F025](../reviews/SHARED_FINDINGS.md#sys-f025--server-failures-reach-the-user-as-the-servers-english-sentence-or-an-untranslated-error): DF-024-F008 and 41 literal *Error* fallbacks in 18 files ([SYS-E026](../reviews/SHARED_FINDINGS.md#evidence-register), a private search record summarized in the shared evidence register) |
| Push and SMS copy language | DF-031-F007 (anchor) |
| Links opened while signed out | [SYS-F019](../reviews/SHARED_FINDINGS.md#sys-f019--links-opened-while-signed-out-are-not-resumed-after-sign-in): DF-016-F003, DF-026-F006 |
| Start-up crash without a session | [SYS-F005](../reviews/SHARED_FINDINGS.md#sys-f005--start-up-sign-out-runs-before-firebase-is-initialized) |
| Client and server rules that disagree | DF-024-F003 and the *UX Friction* and *Navigation Issue* findings in each flow review |

**Exit criteria (from the records).** No screen shows a literal *Error* or an untranslated server sentence in Arabic. A product link and an invitation link opened while signed out open their destination after sign-in, once. No unhandled exception occurs on any cold start.

## Stage 6 · Design alignment

**Purpose.** Once the questions and conflicts are decided, align the build with the decided design.

- 893 decision items are *Notes only* until their questions or conflicts are decided ([CROSS_FLOW_ANALYSIS.md](CROSS_FLOW_ANALYSIS.md), section 6).
- 86 assessments are *Confirmed Mismatch* and 41 are *Missing*. Each is listed in sections 3 to 5 of its flow review.
- Figma was unavailable to the review. Visual equivalence is not claimed for any screen and needs a design check.

**Exit criteria.** Each decided record is reflected in the flow's design items, and the related assessments are re-run against the release build.

## What the roadmap does not cover

- Effort, cost, dates and team assignments.
- Findings that depend on configuration the review did not read (push and SMS transport, the actuator exposure, the device-gateway switch, the parcel-proof requirement). They wait for the owner confirmations in [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md), section 3.
- The leads in [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md), section 1.3, which are not findings until confirmed.
