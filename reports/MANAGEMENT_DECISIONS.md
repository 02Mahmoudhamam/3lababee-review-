# 3lababee · Management Decisions

**Status:** internal review draft, awaiting Mahmoud Hamam's approval. The proposed answers are recommendations, not approved requirements. Product and commercial decisions belong to the authorized company decision-maker; Mahmoud Hamam approves the engineering review.

This document lists every decision the review needs, grouped by who makes it. The reasoning and evidence behind each item are in the linked records; the cross-flow context is in [CROSS_FLOW_ANALYSIS.md](CROSS_FLOW_ANALYSIS.md).

## 1. Decisions for Mahmoud Hamam (engineering review)

### 1.1 Approve or return the review drafts

| Item | Count | Where |
|---|---|---|
| Flow reviews | 29, all *Awaiting approval* | [reviews/README.md](../reviews/README.md) (flow index) |
| Vendor banking review | 1 | [VENDOR_BANKING.md](../reviews/VENDOR_BANKING.md) |
| Flow findings | 208, all *Draft* | Each flow review, section 12; [FINDINGS_REGISTER.csv](FINDINGS_REGISTER.csv) |
| Shared findings | 25, all *Draft* | [SHARED_FINDINGS.md](../reviews/SHARED_FINDINGS.md) |
| Proposed answers to questions and conflicts | 31 Q and 25 CF, all *Drafted* | [QUESTIONS_AND_CONFLICTS.md](../reviews/QUESTIONS_AND_CONFLICTS.md) |
| Decisions on candidates held for sprint 9 | 35 | [SHARED_FINDINGS.md, sprint 9 decisions](../reviews/SHARED_FINDINGS.md#sprint-9-decisions-on-held-candidates) |

### 1.2 Severity ratings that need a decision

The review proposes a rating and records the alternative. Decision D02 sets the floor: money, physical-access and personal-data defects are never rated below High.

| Finding | Proposed | Alternative and what decides it |
|---|---|---|
| DF-007-F002 | Critical | High: if the legacy unlock endpoint is unreachable in the deployment, the disclosed access code is still a physical-access credential, which D02 keeps at High or above |
| DF-007-F003 | Critical | High; the Critical rating rests on a paid order cancelled with no refund state, and an in-transit hold that only engineering can restore |
| DF-012-F002 | Critical | High: without the exposure to any token holder, the harm through the assigned captain would be contained |
| DF-022-F004 | High | Critical; both ratings were recorded open in sprint 5 |
| DF-018-F002 | High | Medium; the physical-access floor (D02) keeps it at High while a removed captain can still open the destination door |
| DF-013-F002 | Medium | High, if the decision-maker confirms that captains are paid the figures shown (Q-018); an incorrect credit then becomes a money defect |
| DF-013-F001, DF-010-F001 | High | Confirm |
| DF-011-F001 | Medium | Confirm; the harm path through a leaked link is rated in DF-011-F002 |
| DF-014-F005 | Critical | High, if drivers' numbers are company-issued business contacts |
| DF-014-F002 | High | Critical, if repairing a hold cancelled after a deposit needs engineering |
| DF-014-F004 | High | Medium |
| DF-015-F001 and SYS-F016 | Critical | Confirm; the dispatch instance returns phone numbers and locker locations |
| DF-015-F002 | High | Confirm |
| DF-016-F001, DF-016-F004 | High | Critical, if no operator or administrator path can close a dispatch order or open the compartment (not traced) |
| DF-017-F001 | High | Conditional on Q-006 |
| DF-021-F006 | High | Critical while DF-027-F005 is open |
| DF-020-F007 | High (physical-access rule) | Medium, if read as a consent issue only |
| DF-020-F003 | Medium | High, if the message disclosed to the store is treated as personal data |
| DF-020-F002 | High | Critical (README 29.2 c), recommended by the Phase 7 revalidation: a sequential user ID is enough to find a recipient, so recipients' locker addresses can be listed at scale, the basis on which DF-015-F001 is rated Critical |
| DF-020-F001 | High | Critical (README 29.2 c), if listing account names through sequential user IDs is treated as exposure at scale; the finding records no rating basis |
| DF-001-F001 | High | Critical, because nothing prevents the expiry and no refund record exists |
| DF-005-F001 | High (raised from Medium) | Confirm |
| DF-003-F005 | High (raised from Medium, physical-access rule) | Confirm |
| DF-002-F001 | High | Critical, if build 19 confirms there is no customer path and no keypad entry (hardware, unverified) |
| DF-003-F001 | High | Closes as a design change if immediate cancellation is adopted (CF-003) |
| DF-028-F001 | Critical | High; Critical rests on a guest token, which needs no account, reaching provider review and administration |
| SYS-F008 | High (raised from Medium) | Confirm; a stale copy can show customers an account the vendor no longer uses |

### 1.3 Leads that are not findings

These were seen during the review but could not be confirmed without reading configuration or the deployment, which the review does not do. Each needs either an owner confirmation (section 3) or an engineering check before it becomes a finding or is closed:

- authentication codes, issue counts and throttling held in process memory;
- a backend utility under `db/` with a hard-coded test account (location and category only);
- SMS gateway credentials sent as URL parameters;
- `/actuator/**` permitted at the HTTP layer;
- a QR fallback with a hard-coded external host;
- ownership refusals returning 401 instead of 403;
- personal data in warning and debug logs;
- a Connect-module address API without a caller check.

### 1.4 Other points for Mahmoud

- The Jordanian IBAN length in the proposed answer to [Q-017](../reviews/QUESTIONS_AND_CONFLICTS.md#q-017) comes from the ISO registry, not from workspace documents. Check it before approval.
- Captain names are visible to the buyer through the full status history before the reveal rule allows. Decide whether a name alone is personal data under D02 (sprint 9 decisions).

### 1.5 Explorer submission (Phase 7)

Done on 2026-12-26 under Mahmoud's Phase 7 authorization. After a full revalidation, the engineering decisions on all 1,244 flow-bound items (516 Approve, 9 Reject, 719 Notes only), the 11 Vendor banking rule-library rules and the answers to all 56 questions and conflicts were submitted in the original explorer under the Mahmoud Hamam profile and exported natively ([submissions/README.md](../submissions/README.md)). The answers are engineering recommendations: each decision in section 2 remains with the authorized company decision-maker. Items that depend on an open question stay *Notes only* in the explorer until it is decided; after a decision, the affected items should be re-reviewed and re-exported.

## 2. Decisions for the authorized company decision-maker

### 2.1 Decisions to take first

These decisions unblock the most items, or close the money and access defects.

| Decision | Why first | Proposed answer in short |
|---|---|---|
| An approved, isolated test environment with fictional accounts | Every journey behind sign-in is *Evidence Blocked*: it could not be run without a backend, so no runtime outcome can be confirmed | Provide a non-production backend and test accounts |
| [Q-001](../reviews/QUESTIONS_AND_CONFLICTS.md#q-001), [Q-028](../reviews/QUESTIONS_AND_CONFLICTS.md#q-028), [CF-022](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-022) | Without a named release and baseline, design and build cannot be compared conclusively | Name the release build, languages and approved boards; supply each component's source revision and the APK hash; the explorer's design references govern the 29 flows |
| [Q-003](../reviews/QUESTIONS_AND_CONFLICTS.md#q-003), [Q-002](../reviews/QUESTIONS_AND_CONFLICTS.md#q-002) | Paid customers can lose orders and subscriptions (SYS-F024) | One payment rule: no expiry during review; a new-receipt request reopens the window |
| [Q-008](../reviews/QUESTIONS_AND_CONFLICTS.md#q-008), [CF-003](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-003), [CF-017](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-017) | Paid cancellations leave no refund record | Immediate cancellation with a cut-off; an automatic refund record; the vendor decides the refund under its policy |
| [Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005) | Blocks DF-021 as a whole; defines proof of custody (SYS-F018) | Every opening bound to a named party and recorded |
| [Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006) | Blocks DF-017 as a whole; affects 7 flows | A route-neutral cart with address delivery and the locker purchase as the fallback |
| [Q-009](../reviews/QUESTIONS_AND_CONFLICTS.md#q-009), [CF-001](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-001), [CF-002](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-002) | Blocks most service items in six flows | Durations priced per delivery or pickup; one plan vocabulary; balance in deliveries or pickups |
| [Q-015](../reviews/QUESTIONS_AND_CONFLICTS.md#q-015) | Customers accept a policy that does not exist (SYS-F020) | A versioned policy shown before acceptance, with the acceptance recorded |
| [Q-025](../reviews/QUESTIONS_AND_CONFLICTS.md#q-025), [Q-026](../reviews/QUESTIONS_AND_CONFLICTS.md#q-026) | Set the engineering baseline behind the Critical findings | The backend is the single authority; every access rule is enforced on the server |

### 2.2 All questions and conflicts

Every record has a drafted answer. The decision authority is as recorded in each record.

#### Payments, receipts and refunds

| Record | Subject | Flows linked | Decision authority |
|---|---|---|---|
| [Q-002](../reviews/QUESTIONS_AND_CONFLICTS.md#q-002) | Payment methods, when money is due and what makes it paid, by order type and destination | DF-007, DF-008, DF-009, DF-020, DF-027 | Authorized company decision-maker (commercial): needs a management decision. Mahmoud Hamam approves the engineering reading. |
| [Q-003](../reviews/QUESTIONS_AND_CONFLICTS.md#q-003) | Who verifies a transfer receipt, and what follows each outcome | DF-001, DF-002, DF-006, DF-009 | Authorized company decision-maker (product and commercial): needs a management decision. Mahmoud Hamam approves the engineering reading. |
| [Q-008](../reviews/QUESTIONS_AND_CONFLICTS.md#q-008) | Cancellation, refund and return rules, and who approves and communicates each decision | DF-001, DF-003, DF-006, DF-022 | Authorized company decision-maker (commercial and legal): needs a management decision. Mahmoud Hamam approves the engineering reading. |
| [Q-015](../reviews/QUESTIONS_AND_CONFLICTS.md#q-015) | Store policies, consent wording and the act of acceptance | DF-001 | Authorized company decision-maker (legal and commercial wording, policy ownership). Mahmoud Hamam approves the engineering reading. |
| [Q-017](../reviews/QUESTIONS_AND_CONFLICTS.md#q-017) | Bank identifiers, validation checks, supported banks and who accepts them | None (programme level) | Authorized company decision-maker (product); Mahmoud Hamam for the engineering rules |
| [Q-019](../reviews/QUESTIONS_AND_CONFLICTS.md#q-019) | Approved screens and wording for proof decisions, payment statuses and confirmations | None (programme level) | Design owner (screens and copy); authorized company decision-maker (payment outcomes) |
| [CF-003](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-003) | Subscription cancellation: immediate, or reviewed by the vendor | DF-001, DF-003, DF-006 | Authorized company decision-maker (cancellation and refund policy). Mahmoud Hamam approves the engineering reading. |
| [CF-004](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-004) | Payment proof before vendor approval | DF-001, DF-002, DF-006 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-006](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-006) | Cash shown during transfer-proof review | DF-009 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-007](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-007) | Re-upload dialog *Submit* against the full-length *Reject Payment* | DF-009 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-017](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-017) | Return and cancellation ownership | DF-003, DF-022 | Authorized company decision-maker (product): needs a management decision. Mahmoud Hamam approves the engineering reading. |
| [CF-019](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-019) | Payment methods by product | DF-008, DF-027 | Authorized company decision-maker (commercial and product). Mahmoud Hamam approves the engineering reading. |
| [CF-025](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-025) | Bank verification | None (programme level) | Authorized company decision-maker (product and commercial): the verification model, operator capacity, and the delay for new vendors. Mahmoud Hamam (engineering): the design of history, notice and proof copy. |

#### Delivery, lockers and physical access

| Record | Subject | Flows linked | Decision authority |
|---|---|---|---|
| [Q-004](../reviews/QUESTIONS_AND_CONFLICTS.md#q-004) | Order codes, delivery PIN and locker OTP: issue, sharing, expiry, retry limits and reassignment | DF-012, DF-014, DF-016, DF-021 | Authorized company decision-maker (verification methods, attempt numbers, customer experience): needs a product decision. Mahmoud Hamam approves the engineering reading and the security controls. |
| [Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005) | Door authority and proof of deposit, collection and transfer | DF-014, DF-015, DF-016, DF-021 | Authorized company decision-maker (roles and proof): needs a product decision. Mahmoud Hamam approves enforcement. |
| [Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006) | Delivery and gift routes per product and locker state, and the fallback when no locker is available | DF-001, DF-007, DF-008, DF-015, DF-017, DF-020, DF-026 | Authorized company decision-maker (product and commercial: routes, fallback, Fast Delivery). Mahmoud Hamam approves the engineering reading. |
| [Q-013](../reviews/QUESTIONS_AND_CONFLICTS.md#q-013) | Steps before a delivery failure, reason codes and escalation in each language | DF-012 | Authorized company decision-maker (operations policy): needs an operations decision. Mahmoud Hamam approves the engineering reading. |
| [Q-014](../reviews/QUESTIONS_AND_CONFLICTS.md#q-014) | Who approves locker purchase, installation, delivery and activation, and what a customer can do while a purchase is pending | DF-019, DF-027 | Authorized company decision-maker (product and operations ownership). Mahmoud Hamam approves the engineering reading. |
| [Q-020](../reviews/QUESTIONS_AND_CONFLICTS.md#q-020) | Approved sequence and states for courier verification, door opening, deposit proof and completion notice | DF-014 | Authorized company decision-maker (product): needs a product decision. Mahmoud Hamam (engineering). |
| [CF-008](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-008) | Delivery failure reasons | DF-012 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-009](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-009) | Dispatch wizard steps and the step-2 parcel field | DF-015, DF-017 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-010](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-010) | Who supplies the external driver's code, and what it is called | DF-014, DF-016, DF-021 | Authorized company decision-maker (product and copy). |
| [CF-015](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-015) | Delivery Completed: a screen, or a notification | DF-014, DF-016 | Authorized company decision-maker (product). |
| [CF-018](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-018) | Locker eligibility: when may a customer without an available locker switch to address or Fast Delivery? | DF-001, DF-007, DF-008, DF-026 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-020](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-020) | Gift destination: a recipient locker for both origins, or an address route | DF-020 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-023](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-023) | Inline verification failure | DF-012 | Authorized company decision-maker (copy). Mahmoud Hamam approves the engineering reading. |
| [CF-024](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-024) | Address before or after parcel details | DF-015, DF-017 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |

#### Scheduled services

| Record | Subject | Flows linked | Decision authority |
|---|---|---|---|
| [Q-009](../reviews/QUESTIONS_AND_CONFLICTS.md#q-009) | Service plans, durations, balance units and pause or resume rules | DF-001, DF-002, DF-003, DF-004, DF-005, DF-006 | Authorized company decision-maker (product and commercial). Mahmoud Hamam approves the engineering reading. |
| [Q-010](../reviews/QUESTIONS_AND_CONFLICTS.md#q-010) | Service capacity basis, who sets return times, and edits that affect existing subscriptions | DF-002, DF-004, DF-005 | Authorized company decision-maker (product: capacity basis and edit policy). Mahmoud Hamam approves the engineering reading. |
| [Q-021](../reviews/QUESTIONS_AND_CONFLICTS.md#q-021) | Approved plan vocabulary, balance units, capacity text and editable schedule | None (programme level) | Design owner (copy); authorized company decision-maker (product) |
| [CF-001](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-001) | Service plan vocabulary | DF-001, DF-002, DF-004, DF-005, DF-006 | Authorized company decision-maker (product and copy). Mahmoud Hamam approves the engineering reading. |
| [CF-002](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-002) | Remaining balance: time, deliveries or packages | DF-003 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-012](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-012) | Service capacity: per day or per slot | DF-004, DF-005 | Authorized company decision-maker (product), with Q-010. Mahmoud Hamam approves the engineering reading. |
| [CF-021](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-021) | Dry-clean return time: who selects it, and how both languages explain it | DF-002, DF-005 | Authorized company decision-maker (product: who selects the return time; copy in both languages). Mahmoud Hamam approves the engineering reading. |

#### Vendors, captains, catalogue and copy

| Record | Subject | Flows linked | Decision authority |
|---|---|---|---|
| [Q-007](../reviews/QUESTIONS_AND_CONFLICTS.md#q-007) | The order state machine: overdue, rejection, cancellation and the actor for each change | DF-009, DF-010 | Authorized company decision-maker (product and commercial): needs a management decision. Mahmoud Hamam approves the engineering reading. |
| [Q-011](../reviews/QUESTIONS_AND_CONFLICTS.md#q-011) | Vendor and captain eligibility, invitation, verification and document review | DF-011, DF-024, DF-028 | Authorized company decision-maker (product: registration disclosure, messages, deactivation policy; for DF-028 also vendor eligibility, invitation and target review time; for DF-011 also the captain reviewer, timing, eligibility and consent): needs a management decision. Mahmoud Hamam approves the engineering reading (limits and error contract). |
| [Q-012](../reviews/QUESTIONS_AND_CONFLICTS.md#q-012) | Captain assignment: who may assign or replace a captain, and what the availability states mean | DF-009, DF-010, DF-018 | Authorized company decision-maker (product and operations). Mahmoud Hamam approves the engineering reading. |
| [Q-016](../reviews/QUESTIONS_AND_CONFLICTS.md#q-016) | Catalogue fields, prices, paid extras and category deletion rules, and who can change them | DF-028 | Authorized company decision-maker (catalogue policy: publication, review, rotation imagery, store-wide fees and tax): needs a management decision. Mahmoud Hamam approves the engineering reading. |
| [Q-018](../reviews/QUESTIONS_AND_CONFLICTS.md#q-018) | Navigation entries, promotion and support features: scope and operating role | DF-013, DF-025, DF-029, DF-031 | Authorized company decision-maker (product; for DF-031 also operations: support ownership, channels, hours and role-switch policy; for DF-029 also commercial: reviewer role, eligibility, charge and terms; for DF-013 also commercial: the earnings model and who settles captain pay): needs a management decision. Mahmoud Hamam approves the engineering reading. |
| [Q-023](../reviews/QUESTIONS_AND_CONFLICTS.md#q-023) | Arabic and English copy, sample values, status labels, tabs and entity names | DF-004, DF-010 | Authorized company decision-maker (product and copy). Mahmoud Hamam approves the engineering reading. |
| [Q-024](../reviews/QUESTIONS_AND_CONFLICTS.md#q-024) | Invitation text, masking, timers, password fields, document errors and completion feedback | DF-011 | Authorized company decision-maker (copy, link lifetime, review screen). Mahmoud Hamam approves the engineering reading (field rules and error codes). |
| [CF-005](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-005) | Payment and delivery labels on the checkout summary and confirmation | DF-007, DF-008 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |
| [CF-011](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-011) | Vendor dashboard counter names and tab sets | DF-009, DF-010 | Authorized company decision-maker (product, with Q-018). Mahmoud Hamam approves the engineering reading. |
| [CF-013](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-013) | Captain verification: registered digits or a newly issued code | DF-011 | Authorized company decision-maker (product and SMS cost). Mahmoud Hamam approves the engineering reading. |
| [CF-014](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-014) | Localized sample values | DF-004, DF-010 | Authorized company decision-maker (market scope). Mahmoud Hamam approves the engineering reading. |
| [CF-016](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-016) | Captain availability words | DF-009, DF-010, DF-018 | Authorized company decision-maker (product). Mahmoud Hamam approves the engineering reading. |

#### Release, governance and platform rules

| Record | Subject | Flows linked | Decision authority |
|---|---|---|---|
| [Q-001](../reviews/QUESTIONS_AND_CONFLICTS.md#q-001) | First release: revision, languages, journeys and approved references | None (programme level) | Authorized company decision-maker (product owner). Mahmoud Hamam approves the engineering reading. |
| [Q-022](../reviews/QUESTIONS_AND_CONFLICTS.md#q-022) | States, overlay boundaries and control destinations on unresolved boards | None (programme level) | Authorized company decision-maker (product), with design |
| [Q-025](../reviews/QUESTIONS_AND_CONFLICTS.md#q-025) | Which system owns authoritative transitions, retries and proof of completion | None (programme level) | Mahmoud Hamam (engineering); authorized company decision-maker for the operations queue |
| [Q-026](../reviews/QUESTIONS_AND_CONFLICTS.md#q-026) | UI messages versus identity, authorization, credentials and device acknowledgements | None (programme level) | Mahmoud Hamam (engineering); authorized company decision-maker for the account and store status rules |
| [Q-027](../reviews/QUESTIONS_AND_CONFLICTS.md#q-027) | How dependencies expose failure, recovery and duplicate events | None (programme level) | Mahmoud Hamam (engineering); authorized company decision-maker (operations) |
| [Q-028](../reviews/QUESTIONS_AND_CONFLICTS.md#q-028) | Version-pinned approved files or a signed release baseline | None (programme level) | Authorized company decision-maker (release owner) |
| [Q-029](../reviews/QUESTIONS_AND_CONFLICTS.md#q-029) | Protected annotations, comments or their authorized export | None (programme level) | Design owner |
| [Q-030](../reviews/QUESTIONS_AND_CONFLICTS.md#q-030) | Unresolved arrows, click destinations and unrendered controls | None (programme level) | Design owner |
| [Q-031](../reviews/QUESTIONS_AND_CONFLICTS.md#q-031) | Is a locally readable Sites source included | None (programme level) | Owner of the handoff |
| [CF-022](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-022) | Release authority: inherited screens, alternative screens and reference boards | None (programme level) | Authorized company decision-maker (product owner) |

## 3. Confirmations needed from the system owner

These are facts, not choices. The review could not obtain them within its rules: no configuration files that may hold secrets, no live services, no production data.

| Confirmation | Needed for |
|---|---|
| The source revision of each component that built the release, and the release APK's hash (Q-028) | Turning source-derived statements into release statements |
| The CMS revision in use | Confirming the CMS gaps (SYS-F004) |
| Push, SMS and inbox configuration; whether the SMS gateway uses HTTPS | Notification findings and the SMS lead |
| Exposure of `/actuator/**` in deployed environments | The actuator lead |
| Deployment topology (one or several backend instances) | Whether in-memory codes, counts and throttles are a defect |
| The parcel-proof requirement and the device-gateway switch | DF-012-F005 and DF-012-F006 |
| Whether the test account in the `db/` utility exists in any environment | The hard-coded account lead |
| Ownership of the hard-coded QR fallback host | The QR host lead |
| Whether a locker board keypad accepts a reservation code | DF-002-F001 and the custody findings |

## 4. What this review does not decide

The review does not approve requirements, set prices, choose vendors or banks, accept legal terms, set dates or budgets, or assign people. Each proposed answer remains a draft until the decision-maker records a decision, with its channel and date, in the record's *Decision source* field.
