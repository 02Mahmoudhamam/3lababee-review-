# Review Execution Plan

**Status:** proposed by the reviewer for Mahmoud Hamam's approval, 2026-12-23 (Phase 2). No sprint has started, and the pilot is not selected: the choice is Mahmoud's. The plan sets an order and completion criteria only. It sets no dates and no effort estimates.

Progress is tracked in [SCOPE.md](SCOPE.md#review-tracker), never here. The technical map behind this plan is [TRACEABILITY.md](TRACEABILITY.md), and the review method is in [README Section 25](README.md#25-proposed-review-methodology).

## 1. Dependency and complexity analysis

### 1.1 Documented dependencies

The 29 tickets document 16 upstream-to-downstream links ([FLOWS.md](FLOWS.md#dependencies)). They form four separate chains. Twelve flows have no documented link: DF-014, DF-017, DF-019, DF-020, DF-021, DF-022, DF-024, DF-025, DF-027, DF-028, DF-029 and DF-031. DF-017 is an alternative to DF-015, not a dependency.

**Scheduled services** (7 links)

```mermaid
flowchart LR
  DF004[DF-004 Offer breakfast] --> DF001[DF-001 Breakfast request]
  DF005[DF-005 Offer dry clean] --> DF002[DF-002 Dry-clean request]
  DF001 --> DF003[DF-003 Manage subscriptions]
  DF002 --> DF003
  DF001 --> DF006[DF-006 Vendor manages requests]
  DF002 --> DF006
  DF003 --> DF006
```

**Shopping, orders and delivery** (8 links)

```mermaid
flowchart LR
  DF026[DF-026 Browse and cart] --> DF007[DF-007 Locker checkout]
  DF026 --> DF008[DF-008 Address checkout]
  DF007 --> DF009[DF-009 Vendor processes order]
  DF008 --> DF009
  DF009 --> DF012[DF-012 Pick up and deliver]
  DF009 --> DF018[DF-018 Change captain]
  DF012 --> DF013[DF-013 History and earnings]
  DF010[DF-010 Delivery team] --> DF011[DF-011 Join by invitation]
```

**Parcels** (1 link): DF-015 *Schedule a locker-to-locker dispatch* → DF-016 *Move a parcel between lockers*.

### 1.2 Implementation dependencies

Observed in the source and kept separate from the documented links. Dashed arrows are inferred from code ([TRACEABILITY.md](TRACEABILITY.md#implementation-dependencies), IL-01 to IL-19); they are not approved product relationships.

```mermaid
flowchart LR
  DF025[DF-025 Intro] -.-> DF024[DF-024 Sign in]
  DF024 -.-> SIGNED[All signed-in flows]
  DF031[DF-031 Account] -.-> DF028[DF-028 Shop registration]
  DF028 -.-> DF029[DF-029 AI Reels]
  DF028 -.-> DF026[DF-026 Browse and cart]
  DF027[DF-027 Buy a locker] -.-> DF007[DF-007 Locker checkout]
  DF027 -.-> DF015[DF-015 and DF-017 Dispatch]
  DF027 -.-> DF021[DF-021 Share access]
  VB[Vendor banking] -.-> DF009[DF-009 Vendor processes order]
  DF010[DF-010 Delivery team] -.-> DF009
  DF012[DF-012 Deliver] -.-> DF022[DF-022 Contact vendor]
  DF020[DF-020 Gifts] -.-> DF016[DF-016 Courier relay]
```

Shared services link more flows than any single dependency: the locker reservation service (IL-08: DF-003, DF-006, DF-007, DF-015, DF-017, DF-020), the door-opening facade (IL-10: eight flows) and the vendor bank details (IL-11: six flows and two separate forms).

### 1.3 Foundational, independent and high-dependency flows

| Category | Flows | Basis |
|---|---|---|
| Foundational | DF-024; DF-031 and DF-028; DF-027; DF-026; DF-010; DF-004 and DF-005 | Session for every signed-in flow (IL-01); the only route to vendor registration and the catalogue (IL-03, IL-05); the active locker subscription that locker checkout, dispatch and sharing read (IL-06); the cart (documented); the captain roster and shared-delivery settings (IL-14); the service catalogue and bank details (documented, IL-11) |
| High-dependency | DF-009, DF-012, DF-020, DF-006, DF-007 | DF-009 has 4 documented links plus the bank gate and roster; DF-012 depends on DF-009, DF-010 and DF-018 and the door facade; DF-020 reuses cart, checkout, vendor acceptance, reservations and the courier relay; DF-006 has 3 upstream flows plus reservations and captains; DF-007 needs DF-026, DF-027 and vendor banking |
| Largely independent | DF-025, DF-029, DF-019, DF-022, DF-013 | Few links; each consumes one upstream state at most (login, a provider, a request list, a completed order, delivery fees) |
| Whole flow blocked | DF-017 (Q-006), DF-021 (Q-005) | Reviewed for concept, evidence, missing requirements, boundaries and alternatives; their blockers stay visible |

### 1.4 Shared decisions and bottlenecks

A product question linked to several flows is drafted once, at the first flow that needs it, and later flows refer to that draft. The final answer belongs to the authorized company decision-maker (D04).

| Question | Topic | Linked flows | Blocking decision of | First drafted in |
|---|---|---:|---|---|
| Q-006 | Which delivery and gift routes apply to each product, registration status and locker ownership state? | 7 | DF-026, DF-007, DF-015, DF-017, DF-020 | DF-026 (S4) |
| Q-009 | Which service plans, durations, remaining-balance units and pause/resume rules should customers buy and vendors configure? | 6 | DF-001 | DF-004 (S8) |
| Q-002 | For each order type and destination, which payment methods are available, when is money due and which human or external evidence makes it paid? | 5 | DF-008 | DF-027 (S3) |
| Q-003 | Who verifies payment proof, may reject it or request replacement, and which state, retry, notification and preparation transition follows each outcome? | 4 | DF-009, DF-006 | DF-009 (S4) |
| Q-004 | Who can issue, share, regenerate or invalidate each order QR, order security code, delivery PIN and locker OTP? | 4 | DF-012, DF-014, DF-016 | DF-012 (S5) |
| Q-005 | Which locker owners, delegates, external drivers and captains may see, reserve or open which doors? | 4 | DF-021 | DF-014 (S6) |
| Q-008 | Which cancellation and refund rules apply before approval, before payment and during an active subscription? | 4 | DF-022, DF-003 | DF-022 (S5) |
| Q-018 | Which navigation entries, promotion and support features are in scope, and which role owns their operation? | 4 | DF-025, DF-031, DF-029, DF-013 | DF-025 (S1) |
| Q-010 | What capacity applies per service, slot or day? | 3 | DF-004, DF-005, DF-002 | DF-004 (S8) |
| Q-011 | What are the eligibility, invitation, verification and document-review policies for vendors and captains? | 3 | DF-024, DF-028, DF-011 | DF-024 (S1) |
| Q-012 | Who may assign or replace a captain, enable shared delivery and determine radius, time window and status meanings? | 3 | DF-010, DF-018 | DF-009 (S4) |
| Q-014 | Who approves purchase, installation, delivery and activation of lockers? | 2 | DF-027, DF-019 | DF-027 (S3) |

Q-006 is the main bottleneck: it is linked to seven flows and is the blocking decision of five, including the whole of DF-017. Q-018 blocks four smaller flows. Conflicts shared by several flows follow the same rule: CF-001 (5 flows), CF-018 (4), CF-003, CF-004, CF-010 and CF-016 (3 each). 84 rules appear in more than one flow and are assessed once per flow, with the earlier assessment cited.

### 1.5 Complexity profile

Relative complexity is a transparent score, not an effort estimate and not a measure of business importance. Score = size band (1 for at most 25 decision items, 2 for 26–60, 3 above 60) + 1 each for money handling, physical locker interaction and access credentials + 1 for three or more documented links + 1 for three or more actors. A score of 2 or less is **Low**, 3–4 **Medium**, 5 or more **High**. Money and locker columns follow [README 27.3](README.md#273-flow-specific-resources); credentials means a link to Q-004, Q-005 or Q-011.

| Flow | DS | UI | DR | Q | CF | Decision items | Actors | Documented links | Money | Locker | Credentials | Build 19 offline | Source rows | Complexity |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|---|
| DF-025 | 4 | 4 | 0 | 1 | 0 | 12 | 1 | 0 | — | — | — | Full | 30 | Low |
| DF-024 | 4 | 5 | 3 | 1 | 0 | 16 | 1 | 0 | — | — | Yes | Entry screens | 78 | Low |
| DF-031 | 3 | 5 | 2 | 1 | 0 | 12 | 2 | 0 | — | — | — | — | 49 | Low |
| DF-028 | 10 | 15 | 5 | 2 | 0 | 38 | 2 | 0 | — | — | Yes | — | 92 | Medium |
| DF-029 | 1 | 2 | 1 | 1 | 0 | 5 | 1 | 0 | — | — | — | — | 34 | Low |
| DF-027 | 6 | 9 | 2 | 2 | 1 | 22 | 2 | 0 | Yes | Yes | — | — | 63 | Medium |
| DF-019 | 2 | 2 | 2 | 1 | 0 | 8 | 1 | 0 | — | — | — | — | 26 | Low |
| DF-026 | 4 | 10 | 4 | 1 | 1 | 21 | 1 | 2 | — | — | — | — | 69 | Low |
| DF-007 | 15 | 29 | 27 | 2 | 2 | 93 | 3 | 2 | Yes | Yes | — | — | 86 | High |
| DF-008 | 11 | 29 | 28 | 2 | 3 | 83 | 3 | 2 | Yes | — | — | — | 70 | High |
| DF-009 | 22 | 31 | 22 | 4 | 4 | 102 | 2 | 4 | Yes | — | — | — | 96 | High |
| DF-010 | 7 | 12 | 11 | 3 | 3 | 37 | 1 | 1 | — | — | — | — | 55 | Low |
| DF-011 | 8 | 13 | 10 | 2 | 1 | 39 | 1 | 1 | — | — | Yes | — | 61 | Medium |
| DF-012 | 18 | 17 | 16 | 2 | 2 | 73 | 4 | 2 | — | Yes | Yes | — | 106 | High |
| DF-018 | 5 | 7 | 5 | 1 | 1 | 26 | 1 | 1 | — | — | — | — | 53 | Low |
| DF-013 | 6 | 5 | 4 | 1 | 0 | 22 | 1 | 1 | — | — | — | — | 40 | Low |
| DF-022 | 2 | 4 | 1 | 1 | 1 | 8 | 1 | 0 | — | — | — | — | 22 | Low |
| DF-014 | 19 | 27 | 23 | 3 | 2 | 91 | 3 | 0 | — | Yes | Yes | — | 86 | High |
| DF-015 | 14 | 17 | 15 | 2 | 2 | 62 | 1 | 1 | — | Yes | Yes | — | 79 | High |
| DF-016 | 14 | 14 | 9 | 2 | 2 | 52 | 2 | 1 | — | Yes | Yes | — | 80 | Medium |
| DF-017 | 5 | 4 | 5 | 1 | 2 | 24 | 2 | 0 | — | Yes | — | — | 36 | Low |
| DF-021 | 2 | 2 | 2 | 2 | 1 | 8 | 1 | 0 | — | Yes | Yes | — | 64 | Medium |
| DF-020 | 15 | 23 | 6 | 2 | 1 | 55 | 3 | 0 | Yes | Yes | — | — | 163 | High |
| DF-004 | 6 | 12 | 20 | 3 | 3 | 45 | 1 | 1 | — | — | — | — | 54 | Low |
| DF-005 | 5 | 11 | 19 | 2 | 3 | 41 | 1 | 1 | — | — | — | — | 45 | Low |
| DF-001 | 14 | 19 | 21 | 5 | 4 | 83 | 2 | 3 | Yes | — | — | — | 61 | High |
| DF-002 | 12 | 16 | 23 | 3 | 3 | 79 | 2 | 3 | Yes | Yes | — | — | 68 | High |
| DF-003 | 11 | 9 | 9 | 2 | 3 | 41 | 1 | 3 | Yes | — | — | — | 51 | Medium |
| DF-006 | 12 | 12 | 8 | 3 | 3 | 46 | 1 | 3 | Yes | — | — | — | 83 | Medium |

## 2. Execution groups and sprints

### 2.1 Evaluation of the proposed groups

| Proposed group | Assessment against the dependency evidence | Change |
|---|---|---|
| 1. Account foundations: DF-025, DF-024, DF-031 | Sound. DF-025 exits into DF-024 (IL-02); DF-024 is the session for every signed-in flow (IL-01); DF-031 is the only route into vendor registration (IL-03). Only these flows have build 19 runtime evidence today. | Keep |
| 2. Merchant and catalogue: DF-028, DF-029, Vendor banking | DF-028 and DF-029 belong together (IL-04). Vendor banking does not: the bank forms are unreachable from shop registration and are used by order acceptance (DF-009) and service setup (DF-004, DF-005), both reviewed later. | Keep DF-028, DF-029; move Vendor banking to the end (S9) |
| 3. Shopping and checkout: DF-026, DF-007, DF-008, DF-009, DF-022 | Locker checkout requires an ACTIVE locker subscription from DF-027 (IL-06), so locker ownership should come first. DF-022 needs a COMPLETED order, which only delivery or locker collection sets (IL-17). | Insert locker ownership before it (S3); move DF-022 to S5 |
| 4. Delivery operations: DF-010, DF-011, DF-018, DF-012, DF-013 | DF-018's captain swap triggers the handover rules inside DF-012 (IL-15), so DF-012 reads better first. | Order DF-010, DF-011, DF-012, DF-018, DF-013, then DF-022 |
| 5. Locker ownership and parcels: DF-027, DF-019, DF-021, DF-014, DF-015, DF-017, DF-016 | Two different concerns. Ownership (DF-027, DF-019) is a precondition of checkout; parcels and sharing depend on the door facade and availability check first seen in DF-012 and DF-014. DF-016 is downstream of DF-015; DF-017 is DF-015's alternative; DF-021 is whole-flow blocked. | Split: S3 ownership; S6 DF-014, DF-015, DF-016, DF-017, DF-021 |
| 6. Gifts: DF-020 | Reuses cart, checkout, vendor acceptance, reservations, the availability check, the door facade and the courier relay (IL-07 to IL-13). | Keep, after parcels (S7) |
| 7. Scheduled services: DF-004, DF-005, DF-001, DF-002, DF-006, DF-003 | The documented link DF-003 → DF-006 puts DF-003 first. The chain reuses reservations, the door facade and captains, so it benefits from coming last. | Order DF-004, DF-005, DF-001, DF-002, DF-003, DF-006 (S8) |

### 2.2 Milestones and sprints

| Sprint | Milestone | Objective | Flows, in order | Relative complexity | Blocking decisions |
|---|---|---|---|---|---|
| S1 | M1 | Account foundations | DF-025, DF-024, DF-031 | Low (highest flow) | DF-025: Q-018 (branch); DF-024: Q-011 (branch); DF-031: Q-018 (branch) |
| S2 | M1 | Merchant and catalogue | DF-028, DF-029 | Medium (highest flow) | DF-028: Q-011 (branch); DF-029: Q-018 (after submission) |
| S3 | M2 | Locker ownership | DF-027, DF-019 | Medium (highest flow) | DF-027: Q-014 (branch); DF-019: Q-014 (branch) |
| S4 | M2 | Shopping and checkout | DF-026, DF-007, DF-008, DF-009 | High (highest flow) | DF-026: Q-006 (downstream checkout); DF-007: Q-006 (branch); DF-008: Q-002 (branch); DF-009: Q-003 (branch) |
| S5 | M3 | Delivery operations and order aftercare | DF-010, DF-011, DF-012, DF-018, DF-013, DF-022 | High (highest flow) | DF-010: Q-012 (branch); DF-011: Q-011 (branch); DF-012: Q-004 (branch); DF-018: Q-012 (branch); DF-013: Q-018 (branch); DF-022: Q-008 (branch) |
| S6 | M4 | Parcels and shared locker access | DF-014, DF-015, DF-016, DF-017, DF-021 | High (highest flow) | DF-014: Q-004 (branch); DF-015: Q-006 (branch); DF-016: Q-004 (branch); DF-017: Q-006 (whole flow); DF-021: Q-005 (whole flow) |
| S7 | M4 | Gifts | DF-020 | High (highest flow) | DF-020: Q-006 (branch) |
| S8 | M5 | Scheduled services | DF-004, DF-005, DF-001, DF-002, DF-003, DF-006 | High (highest flow) | DF-004: Q-010 (branch); DF-005: Q-010 (branch); DF-001: Q-009 (branch); DF-002: Q-010 (branch); DF-003: Q-008 (branch); DF-006: Q-003 (branch) |
| S9 | M5 | Vendor banking and shared decisions | Vendor banking (supplementary area, no DF number) | Not scored (no ticket) | Q-017 · CF-025 |

Milestones: **M1** foundations, **M2** commerce, **M3** fulfilment, **M4** lockers and gifts, **M5** scheduled services and banking. The pilot is reviewed in its own sprint and is not counted twice. A short emulator walkthrough (W0, Section 4) may precede it; it reviews no flow.

### 2.3 Common requirements for every flow

- **Required evidence:** the ticket and workbook; the flow's rows in [review_matrix.csv](review_matrix.csv); build 19 observations where reachable; the handoff and source for each DS, UI and DR. Figma is unavailable (D06): node references are kept and no visual equivalence is claimed.
- **Runtime prerequisite:** the isolated emulator ([README 27.5](README.md#275-android-emulator-baseline)). Every flow except DF-025 also needs an approved non-production backend and fictional accounts for runtime evidence past the sign-in screen; until then those steps are *Unverified*, never *missing*.
- **Deliverables:** `reviews/DF-xxx/REVIEW.md` from the template; drafted answers in [reviews/QUESTIONS_AND_CONFLICTS.md](reviews/QUESTIONS_AND_CONFLICTS.md), one record per Q or CF shared by every flow; As-Is / To-Be records where a confirmed problem warrants one; the updated tracker row.
- **Completion criteria:** every DS, UI and DR has a design decision and an implementation assessment, or *Unverified* with the evidence that would settle it; every linked Q and CF has a drafted answer or a reference; findings carry the four ratings; Mahmoud has approved the flow. Explorer submission and export happen only after his approval and explicit authorization.

### 2.4 Sprint details

**S1 · Account foundations** (DF-025, DF-024, DF-031)

- Objective: Calibrate the method on the smallest fully observable flow; then the credential flow; then account settings and support.
- Dependencies: DF-025 ends in DF-024 (IL-02); DF-024 underpins all signed-in flows (IL-01); DF-031 leads into DF-028 (IL-03).
- Evidence and runtime prerequisites: Offline build 19 evidence exists for DF-025 and the DF-024 entry screens (RTB-E004 to RTB-E023). Sign-in, OTP and recovery need a backend and fictional accounts.
- Risks: DF-024 cannot be exercised past the entry screens offline; OTP and SMS must never be requested. Calibration results may need template adjustments before S2.
- Outstanding decisions: DF-025: Q-018 (branch); DF-024: Q-011 (branch); DF-031: Q-018 (branch).

**S2 · Merchant and catalogue** (DF-028, DF-029)

- Objective: Review shop registration, catalogue management and AI Reels application.
- Dependencies: After S1 (IL-03). DF-028 supplies the provider and catalogue for DF-029 and DF-026 (IL-04, IL-05).
- Evidence and runtime prerequisites: Vendor applicant and admin accounts, fictional documents and images; CMS access for provider approval.
- Risks: Registration is refused unless PROVIDER document types are published (backend precondition). No CMS reviewer page for AI Reels.
- Outstanding decisions: DF-028: Q-011 (branch); DF-029: Q-018 (after submission).

**S3 · Locker ownership** (DF-027, DF-019)

- Objective: Review locker purchase, scheduling, tracking and the pending-purchase prompt.
- Dependencies: After S1. Supplies the ACTIVE locker subscription read by DF-007, DF-015, DF-017, DF-021 and the subscription gate (IL-06).
- Evidence and runtime prerequisites: Customer and operations accounts; locker catalogue data; CliQ proof test mode; CMS access.
- Risks: Fulfilment, activation and proof endpoints have no CMS or app caller; activation cannot be observed without an operator path.
- Outstanding decisions: DF-027: Q-014 (branch); DF-019: Q-014 (branch).

**S4 · Shopping and checkout** (DF-026, DF-007, DF-008, DF-009)

- Objective: Review browsing, both checkouts and the vendor order lifecycle up to captain assignment.
- Dependencies: After S2 (catalogue) and S3 (locker ownership). DF-009 cross-references the captain roster (DF-010, S5) and vendor banking (S9).
- Evidence and runtime prerequisites: Customer and vendor accounts; store, products and variants; a locker with a free slot; payment test mode with fictional proofs.
- Risks: Largest decision volume (DF-007: 93 items, DF-009: 102). No payment gateway; manual proof only. Three vendor-timeout paths in code. Q-006 drafted here affects six later flows.
- Outstanding decisions: DF-026: Q-006 (downstream checkout); DF-007: Q-006 (branch); DF-008: Q-002 (branch); DF-009: Q-003 (branch).

**S5 · Delivery operations and order aftercare** (DF-010, DF-011, DF-012, DF-018, DF-013, DF-022)

- Objective: Review captain onboarding, delivery, reassignment, earnings and post-delivery vendor contact.
- Dependencies: After S4 (orders exist). DF-022 needs a COMPLETED order (IL-17).
- Evidence and runtime prerequisites: Vendor, captain and customer accounts; an assigned order; SMS to a controlled number for invitations; a completed order for DF-022.
- Risks: No CMS for captains. Locker delivery reaches the device boundary (IL-10) and stays Unverified without the gateway contract.
- Outstanding decisions: DF-010: Q-012 (branch); DF-011: Q-011 (branch); DF-012: Q-004 (branch); DF-018: Q-012 (branch); DF-013: Q-018 (branch); DF-022: Q-008 (branch).

**S6 · Parcels and shared locker access** (DF-014, DF-015, DF-016, DF-017, DF-021)

- Objective: Review receiving, dispatch, courier relay, recipient routing and shared access.
- Dependencies: After S3 (ownership) and S5 (door facade first reviewed in DF-012). DF-016 follows DF-015 (documented); DF-017 is compared with DF-015.
- Evidence and runtime prerequisites: Owner, sender, external-driver and courier roles; locker data; a locker simulator or authorized test hardware with the gateway contract; SMS to controlled numbers.
- Risks: Device gateway contract, simulator and firmware are absent (D09): no locker operations and no inferred hardware behaviour. DF-017 and DF-021 are whole-flow blocked.
- Outstanding decisions: DF-014: Q-004 (branch); DF-015: Q-006 (branch); DF-016: Q-004 (branch); DF-017: Q-006 (whole flow); DF-021: Q-005 (whole flow).

**S7 · Gifts** (DF-020)

- Objective: Review sending and receiving gifts across store and locker branches.
- Dependencies: After S4 and S6 (cart, checkout, vendor acceptance, reservations, courier relay: IL-07 to IL-13).
- Evidence and runtime prerequisites: Sender and recipient accounts; store and locker branches; payment test mode; the S6 locker prerequisites.
- Risks: Crosses the most implementation dependencies of any single flow; no CMS gift administration.
- Outstanding decisions: DF-020: Q-006 (branch).

**S8 · Scheduled services** (DF-004, DF-005, DF-001, DF-002, DF-003, DF-006)

- Objective: Review service offering, both subscription requests, customer management and vendor operations.
- Dependencies: After S4 to S6 (reservations, door facade, captains). Documented order DF-004 → DF-001, DF-005 → DF-002, then DF-003 → DF-006.
- Evidence and runtime prerequisites: Customer and vendor accounts; customers with and without a locker; payment test mode; active and paused subscriptions.
- Risks: High volume (DF-001: 83 items, DF-002: 79); no CMS client for the admin APIs; policy questions Q-009 and Q-010.
- Outstanding decisions: DF-004: Q-010 (branch); DF-005: Q-010 (branch); DF-001: Q-009 (branch); DF-002: Q-010 (branch); DF-003: Q-008 (branch); DF-006: Q-003 (branch).

**S9 · Vendor banking and shared decisions** (supplementary)

- Objective: review the Vendor banking area once both bank forms have been seen in context (S4, S8); then consolidate the shared Q and CF drafts across all flows before final approval.
- Dependencies: after S4 (order acceptance gate) and S8 (service setup form) (IL-11).
- Evidence and runtime prerequisites: vendor account; bank-transfer order and subscription test data; the 12 rules, 6 bank-board screens, Q-017 and CF-025 ([FLOWS.md](FLOWS.md#vendor-banking), [TRACEABILITY.md](TRACEABILITY.md#vendor-banking)).
- Deliverables: rule and screen assessments recorded through the explorer's *Rule library review*; a drafted answer to Q-017 and CF-025. No DF number is created.
- Risks: two separate forms and tables; no CMS view or verification of bank details.
- Outstanding decisions: Q-017, CF-025.

## 3. Primary execution order

Each of the 29 flows appears exactly once. Every documented upstream flow precedes its downstream flow, and `tools/validate_workspace.py` checks both properties.

| # | Flow | Title | Sprint | Cross-references |
|---:|---|---|---|---|
| 1 | DF-025 | Explore the introductory slides | S1 | Pilot candidate (Section 4); exits to DF-024 |
| 2 | DF-024 | Sign in or recover an account | S1 | — |
| 3 | DF-031 | Open account settings or contact support | S1 | Gift preferences are also read by DF-020 (S7) |
| 4 | DF-028 | Register a shop and manage its catalogue | S2 | — |
| 5 | DF-029 | Apply for AI Reels | S2 | Second entry from DF-028 |
| 6 | DF-027 | Buy, schedule and track a locker | S3 | Opened from DF-007, DF-020 and DF-001/DF-002 no-locker gates (IL-07) |
| 7 | DF-019 | Handle a pending locker purchase | S3 | — |
| 8 | DF-026 | Browse a store and add to cart | S4 | — |
| 9 | DF-007 | Check out to a locker | S4 | Locker ownership from S3; reservation service shared with S6, S7, S8 (IL-08) |
| 10 | DF-008 | Check out to an address | S4 | — |
| 11 | DF-009 | Process a shop order | S4 | Captain roster from DF-010 (S5, IL-14); bank gate from Vendor banking (S9, IL-11) |
| 12 | DF-010 | Manage the delivery team | S5 | — |
| 13 | DF-011 | Join by vendor invitation | S5 | — |
| 14 | DF-012 | Pick up and deliver an order | S5 | Door facade shared with S6, S7, S8 (IL-10) |
| 15 | DF-018 | Change an assigned captain | S5 | Handover rules in DF-012 (IL-15) |
| 16 | DF-013 | Review history, earnings and profile | S5 | — |
| 17 | DF-022 | Contact a vendor about a completed order | S5 | Needs a COMPLETED order (IL-17) |
| 18 | DF-014 | Receive an external delivery | S6 | Availability check shared with DF-015, DF-016, DF-020 (IL-09) |
| 19 | DF-015 | Schedule a locker-to-locker dispatch | S6 | — |
| 20 | DF-016 | Move a parcel between lockers | S6 | — |
| 21 | DF-017 | Route a dispatch by recipient status | S6 | Alternative to DF-015; whole flow blocked (Q-006) |
| 22 | DF-021 | Manage and share locker access | S6 | Whole flow blocked (Q-005) |
| 23 | DF-020 | Send or receive a gift | S7 | Courier relay from DF-016 (IL-13); store branch from S4 (IL-12) |
| 24 | DF-004 | Offer a breakfast service | S8 | Bank form reviewed again in S9 |
| 25 | DF-005 | Offer a dry-clean service | S8 | — |
| 26 | DF-001 | Breakfast subscription request | S8 | — |
| 27 | DF-002 | Dry-clean subscription request | S8 | — |
| 28 | DF-003 | Manage subscriptions and requests | S8 | — |
| 29 | DF-006 | Manage service requests and subscriptions | S8 | Captain service jobs (IL-18) |

Supporting references, not counted: **DF-023** (Design file prototype bindings) and **DF-030** (Sites file prototype bindings) are consulted with any flow whose screens they bind; Figma is unavailable, so their node references are kept as evidence pointers only. **Vendor banking** is reviewed in S9.

## 4. Pilot recommendation

The pilot validates the method end to end before it is applied to every flow. Four candidates were compared; the final choice is Mahmoud's.

| Criterion | DF-025 Intro slides | DF-024 Sign in or recover | DF-026 Browse and cart | DF-007 Locker checkout |
|---|---|---|---|---|
| Business value | Moderate: first impression and language choice; Q-018 exit destination | High: gate to every flow; verification policy (Q-011) | High: entry to commerce | Very high: money and locker capacity |
| Technical coverage | Mobile only; backend, persistence, CMS and device are *n/a* | Mobile, auth backend, SMS, Firebase, CMS settings | Mobile, catalogue backend, persistence, CMS | All layers, including reservations and payment proof |
| Runtime availability (build 19) | **Fully observable offline** (RTB-E004 to RTB-E012) | Entry screens only; sign-in and OTP need a backend | None offline | None offline |
| Dependency complexity | None; ends in DF-024 | Foundational; no upstream | Needs DF-028 data | Needs DF-026, DF-027 and vendor banking |
| Evidence availability | Handoff, build 19 and source | Handoff and source; runtime partial | Handoff and source | Handoff and source |
| Validates the method | Full cycle: Arabic walkthrough, design and implementation verdicts, runtime evidence, Q answer, As-Is / To-Be, explorer draft. Backend phases only as justified *N/A* | Full stack, but most runtime steps stay *Unverified* | Good transactional test, without runtime | Strong, but too large to adjust the method quickly |
| Can expose meaningful product issues | Modest, already visible: swipe-only slides against Next/Previous in the design, an extra language sheet, the notification prompt over the splash | High: verification policy, guest and Google sign-in outside the steps, remembered credentials | Moderate | High |
| Reviewer effort (relative) | Low: 4 DS, 4 UI, 0 DR, 1 Q, 12 items | Low to medium: 4 DS, 5 UI, 3 DR, 16 items, 78 source rows | Low to medium: 21 items | High: 93 items |

**Recommendation.** Start with **W0**, a short guided emulator walkthrough with Mahmoud. It reviews no flow: it starts the isolated emulator, confirms *Network is unreachable*, shows the app in English and Arabic, and agrees how screenshots, evidence IDs and redaction work. Then take **DF-025 as the pilot**: it is the only flow that can be evidenced at every reachable layer today, it is small enough to adjust the template and workflow after one pass, and it still exercises every part of the review record. Its weakness is that backend, persistence and CMS phases are only justified as *N/A*; **DF-024**, next in S1, then serves as the first full-stack calibration. If Mahmoud prefers a pilot with backend depth, DF-024 is the alternative, accepting that sign-in, OTP and recovery remain *Unverified* at runtime. DF-007 is not recommended as a pilot because of its size and its upstream dependencies.

## 5. Collaborative review workflow

Applied to each flow in the primary order. Since 2026-12-23 (D12) Mahmoud has authorized assessment drafts for all 29 flows without approval between flows or sprints; conversation steps 2, 7 and 16 become written Arabic progress updates, and step 18 (approval) still precedes any submission. Each flow is still assessed on its own evidence, never as one automatic batch verdict. Conversation with Mahmoud is in **Arabic**. Everything written to the repository (review files, findings, recommendations and draft explorer text) is in **professional English**.

| # | Step | Record (template section, review phase) |
|---:|---|---|
| 1 | Open the original Flow Explorer ticket with profile *Mahmoud Hamam*, and the workbook | — (reading only) |
| 2 | Explain the entire flow to Mahmoud in clear Arabic | — (conversation) |
| 3 | Explain its business purpose | §2 flow definition (A) |
| 4 | Identify the actors | §2 actor map (A) |
| 5 | Present all steps in their original sequence | §3 step assessment (C) |
| 6 | Present the related screens and business rules | §4, §5 (B) |
| 7 | Explain dependencies and unresolved questions; confirm Mahmoud's understanding before continuing | §2 handoffs, §11 (A) |
| 8 | Inspect authorized runtime behaviour on the isolated emulator | §7 runtime observations, §10 evidence (D) |
| 9 | Trace the implementation, starting from the flow's rows in the matrix | §8 source traceability (E–I) |
| 10 | Identify differences between intended and actual behaviour | §3–§5 implementation assessments, §9 (J) |
| 11 | Evaluate business value and product suitability | §6 perspectives A–B |
| 12 | Review UX and operational feasibility | §6 perspectives C, E |
| 13 | Prepare evidence-based findings | §12 findings (K) |
| 14 | Propose improvements and alternatives | §13 recommendations (L) |
| 15 | Present an As-Is versus To-Be comparison where a confirmed problem warrants it | §13 As-Is / To-Be block |
| 16 | Discuss unresolved business decisions with Mahmoud | §11, [reviews/QUESTIONS_AND_CONFLICTS.md](reviews/QUESTIONS_AND_CONFLICTS.md) (L) |
| 17 | Prepare the draft Flow Explorer responses | §14 proposed decisions (M, draft only) |
| 18 | Obtain Mahmoud's approval before any submission | §16 final approval; tracker row in SCOPE.md |

Submission and export (Phase M) take place only after step 18 and with Mahmoud's explicit authorization. A recommendation is never recorded as an approved requirement; product decisions belong to the authorized company decision-maker (D04).

## 6. Product improvement and As-Is / To-Be

Use the As-Is / To-Be block in [reviews/TEMPLATE.md](reviews/TEMPLATE.md#13-recommendations) only for a meaningful problem confirmed by evidence. It records the current journey, the problem, the evidence, the underlying cause (or *Unverified*), user, business and operational impact, the recommended journey, alternatives with their trade-offs, implementation considerations, the expected improvement and the retest criteria.

- Do not invent commercial metrics, customer feedback, financial figures or operational assumptions. Label hypotheses and proposed measurements as such.
- Challenge a product assumption when the evidence justifies it, never for stylistic preference alone.
- No application change is made during the review without separate authorization.

## 7. Maintaining this plan

Change the order only for a dependency or decision reason, and record the reason next to the change. Progress belongs in the [SCOPE.md tracker](SCOPE.md#review-tracker), not here.
