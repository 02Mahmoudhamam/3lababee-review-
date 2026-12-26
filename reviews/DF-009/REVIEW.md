# DF-009 · Process a shop order: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a vendor accept or reject a customer's shop order, check the customer's transfer proof where payment is by bank transfer, prepare the order, label the package and hand it to one of the vendor's captains. |
| Main users | Vendors in vendor view. Customers upload the transfer proof and receive the outcome (DF-007, DF-008). Captains receive the assignment (DF-010, DF-012). Administrators can intervene through the admin API. |
| Current implementation | Source-derived only. Four dashboard counters open flat order lists. Order details offer Accept and Reject for a pending order. Accept checks the vendor's bank details for a bank-transfer order (Vendor banking gate). A bank-transfer order then waits in VENDOR_ACCEPTED for a proof; a cash order goes straight to CONFIRMED. The vendor reviews the proof, verifies it or asks for a new one with a reason. Start Preparing, Ready For Delivery with a package QR label, and Assign Captain follow. Scheduled jobs time out unanswered orders and cancel unpaid ones (DF-007-F004). An admin delivery console exists in the API only. |
| Main observations | The vendor side is mostly built. DF-009's own gaps: Reject sends the literal reason "Reject" and has no reason prompt (DF-009-F002). The buyer of a shop order can list the store's captains with phone numbers and assign one (DF-009-F001). Vendor and payment transitions are not serialised with the expiry jobs (DF-009-F003). App and CMS use two server paths with different side effects (DF-009-F004). Shared root causes recorded elsewhere also apply to the vendor: paid orders can be cancelled by anyone (DF-007-F003); a new-proof request does not reopen the payment window (DF-008-F001); the timeout jobs disagree (DF-007-F004) and the windows are not the designed ones (DF-007-F005). Dashboard counts and lists have no ownership check (SYS-F012, SYS-F013). The admin delivery console has no CMS page (SYS-F004). |
| Evidence limitations | Not observed in build 19: the flow needs sign-in, a vendor account with orders and a backend; runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). Configuration was not read, so push settings, window lengths and the Feign fallback state are unverified. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 47 Approve, 1 Reject, 53 Notes only; whole flow Notes only. Draft before revalidation: Source-consistent for most steps but unverified at runtime. Design: *Notes only* for the payment, cash, captain and dashboard items until Q-002, Q-003, Q-007, Q-012 and CF-006, CF-007, CF-011, CF-016 are decided; *Approve* for the reject, preparation, label and assignment-confirmation items. Implementation: 16 items are *Confirmed Mismatch* or *Missing*; the rest *Unverified*. 10 findings: one High, three Medium, six Low. Shared: SYS-F003, SYS-F004, SYS-F007 to SYS-F014; cited: DF-007-F003, DF-007-F004, DF-007-F005, DF-008-F001, DF-008-F002, DF-026-F001. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 22/22 · screen-at-step items 57/57 · rules 22/22 · acceptance criteria 4/4 · linked Q 4 · linked CF 4 · findings 10 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-009 · Process a shop order |
| Domain | Shopping and orders |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-009 · `local/workbooks/DF-009.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-009) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Process a shop order. |
| Business area | Shopping and orders |
| Actors | Primary: Vendor · others: Customer |
| Trigger | Open Pending Orders from the vendor dashboard. |
| Preconditions | A customer has submitted a shop order. Proof review requires a transfer receipt. |
| Inputs | Not stated in the ticket. Implemented: the vendor's Accept or Reject; for bank-transfer orders the customer's uploaded receipt, then the vendor's Verify or Request Re-upload with a reason code and an optional note; Start Preparing; Ready For Delivery; a captain choice. Accept on a bank-transfer order needs the vendor's payable bank details (Vendor banking). |
| Outputs | Not stated in the ticket. Implemented: order status changes with history rows (VENDOR_ACCEPTED, CONFIRMED, PREPARING, READY_FOR_DELIVERY, ASSIGNED_TO_DELIVERY, or REJECTED); proof records with reviewer and reason; a package code and QR label; a captain assignment; customer and captain pushes; a real-time status event to the customer and the vendor for every history row. |
| Completion condition | A rejection reason is sent, replacement proof is requested, or the ready order reaches the captain-assigned state. Source-derived: rejection and replacement requests reach the customer by push; assignment opens *Captain Assigned!*. Not observed in build 19. |
| Upstream dependencies | DF-007 (linking steps DS-064, DS-078); DF-008 (linking steps DS-074, DS-078). Implementation dependencies: Vendor banking (IL-11) for the accept gate; DF-010 roster for the captain list (IL-14); DF-020 gifts use the same gate (IL-12). |
| Downstream handoffs | DF-012 (linking steps DS-099, DS-115); DF-018 (linking steps DS-099, DS-174) |
| Blocking decision | Branch · Q-003 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-080 opens a reason prompt. | Source-derived: not met. Reject dispatches at once with the fixed note "Reject"; no prompt exists (DF-009-F002). To verify on build 19: a fictional vendor rejects a fictional pending order. | Verified | DF-009-E003, DF-009-E018 |
| AC-2 | DS-085 displays replacement-proof reasons. | Source-derived: met. The re-upload dialog lists four reasons (blurry, missing reference, amount mismatch, wrong or incomplete) and free text. Not observed in build 19. | Partially Collected | DF-009-E008 |
| AC-3 | DS-095 displays a QR printing reminder. | Source-derived: met. The label dialog says *Please print or download the QR code before continuing.* and that the QR must be placed on the package, in English and Arabic. Not observed. | Partially Collected | DF-009-E011 |
| AC-4 | DS-099 shows the assigned captain. | Source-derived: met. *Captain Assigned!* shows captain, vehicle, ETA and tracking number. Not observed. | Partially Collected | DF-009-E012 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). The vendor dashboard shows four counters: Pending Orders, Preparing, Confirmed Orders and Out for Delivery. Each opens a flat list from a server bucket. Pending holds PENDING_VENDOR_REVIEW, IN_REVIEW and NEGOTIATING; Confirmed holds VENDOR_ACCEPTED and CONFIRMED; Out for Delivery holds READY_FOR_DELIVERY, ASSIGNED_TO_DELIVERY and IN_TRANSIT. Order details show Accept and Reject for a pending order. Reject sends at once with the note "Reject". Accept on a bank-transfer order first requires payable vendor bank details; if they are missing the server answers 422 and the app opens the payment-details form, then retries. A bank-transfer order then stays VENDOR_ACCEPTED with a payment deadline equal to the vendor window (DF-007-F005); a cash order is confirmed in the same transaction. The customer uploads a receipt (DF-007, DF-008); the order card reads *Payment Under Review*. The vendor opens the review, then verifies (order CONFIRMED, payment PAYMENT_CONFIRMED_EXTERNALLY) or requests a new proof with one reason (order stays VENDOR_ACCEPTED, payment PENDING, deadline unchanged: DF-008-F001). Start Preparing moves CONFIRMED to PREPARING. Ready For Delivery generates the package code, shows the QR label dialog and, on Continue, moves the order to READY_FOR_DELIVERY. Assign Captain lists the store's active captains; AVAILABLE and WAITING_SHARED captains can be chosen; the order becomes ASSIGNED_TO_DELIVERY and *Captain Assigned!* opens. Scheduled jobs time out unanswered orders and cancel unpaid ones; they differ in clean-up (DF-007-F004).

```mermaid
flowchart LR
  P["PENDING_VENDOR_REVIEW (Pending card)"] -- "Reject: note 'Reject'" --> R["REJECTED; push with reason"]
  P -- "window passes; timeout jobs" --> T["TIMED_OUT"]
  P -- "Accept, cash" --> C["CONFIRMED (Confirmed card)"]
  P -- "Accept, bank transfer: bank gate" --> A["VENDOR_ACCEPTED: awaiting payment (Confirmed card)"]
  A -- "proof uploaded" --> U["VENDOR_ACCEPTED: Payment Under Review"]
  U -- "Request Re-upload: deadline unchanged" --> A
  A -- "deadline passes, no pending proof; job" --> X["CANCELLED: PAYMENT_EXPIRED"]
  U -- "Verify Payment" --> C
  C -- "Start Preparing" --> G["PREPARING"]
  G -- "Ready For Delivery: label, Continue" --> D["READY_FOR_DELIVERY (Out for Delivery card)"]
  D -- "Assign Captain" --> S["ASSIGNED_TO_DELIVERY: Captain Assigned"]
  A -. "Cancel (DF-007-F003)" .-> Z["CANCELLED: no refund record"]
  C -. "Cancel (DF-007-F003)" .-> Z
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-078 · Open Pending Orders

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open Pending Orders |
| Expected system response (Designed) | Vendor delivery dashboard → Pending Orders (Canvas annotation) |
| Observed in build 19 | Not observed. Vendor view needs sign-in, a vendor account and a backend; runtime stopped at sign-in (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md), DF-009 row). |
| Source-derived behaviour (Implemented) | Implemented: the dashboard reads `GET /api/v1/orders/dashboard/status-counts?providerId=` and shows Pending Orders, Preparing, Confirmed Orders and Out for Delivery. Pending opens a flat list from `GET /api/v1/orders/dashboard/provider/orders` with the pending bucket (PENDING_VENDOR_REVIEW, IN_REVIEW, NEGOTIATING). No New, Today, Overdue or All tabs (DF-009-E001, DF-009-E002). Both endpoints take the provider ID from the request and do not check the caller (SYS-F013); the list response carries customer names, delivery addresses and gift and dispatch phones (DF-009-E002). Status changes reach the open list through a real-time event (DF-009-E015). |
| Source-derived reading | Partly consistent |
| Next state | Pending Orders list. |
| Alternative branches | Other counters open their own lists. The dashboard also shows My Services, an availability card, a Deliveries card, an Orders summary (Delivered, Cancelled, Delivery failed) and two promos. |
| Error scenarios | Empty list: one generic *No Ongoing Orders!* state for every list. Unanswered orders time out through jobs that disagree on clean-up (DF-007-F004); the window is 15, 30 or 240 minutes, not 24 hours (DF-007-F005). Load failure: unverified. |
| Screens | UI-060, UI-061 |
| Rules | DR-034, DR-070 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E001, DF-009-E002, DF-009-E015, DF-009-E018 |
| Findings | DF-009-F005, DF-009-F006, DF-007-F004, DF-007-F005, SYS-F012, SYS-F013 |
| Outstanding questions | CF-011: counters and tabs per vendor role; Q-007: when a pending order becomes overdue |

### DS-079 · Open an order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open an order |
| Expected system response (Designed) | Pending Orders → Pending order details (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: a card opens order details, which load `GET /api/v1/orders/{id}/details`. The server allows the buyer, the store owner, an assigned captain, a dispatch recipient or an admin. For PENDING_VENDOR_REVIEW or IN_REVIEW the vendor sees Accept and Reject (DF-009-E003, DF-009-E004). The order total is the cart price stored at add time (DF-026-F001). |
| Source-derived reading | Consistent |
| Next state | Pending order details. |
| Alternative branches | A gated order shows the vendor approval countdown and payment-gate card. |
| Error scenarios | Non-owner: refused by the details endpoint. A busy overlay blocks repeated taps while an action runs. |
| Screens | UI-061, UI-062 |
| Rules | DR-070, DR-071 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E001, DF-009-E003, DF-009-E004 |
| Findings | DF-026-F001 |
| Outstanding questions | — |

### DS-080 · Reject Order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Reject Order |
| Expected system response (Designed) | Pending order details → Reject Order (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Reject* dispatches the reject event at once, with no dialog. The bloc posts `/api/v1/orders/workflow/vendor/reject` with the note "Reject" (DF-009-E003). No reject dialog exists in the app (DF-009-E018). |
| Source-derived reading | Inconsistent |
| Next state | Designed: reason prompt. Implemented: the order is rejected immediately. |
| Alternative branches | None. |
| Error scenarios | No confirmation, so an accidental tap rejects the order. |
| Screens | UI-062, UI-063 |
| Rules | DR-071, DR-072 |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E003, DF-009-E004, DF-009-E018 |
| Findings | DF-009-F002 |
| Outstanding questions | — |

### DS-081 · Enter a reason, Reject Order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Enter a reason, Reject Order |
| Expected system response (Designed) | Reject Order → off-screen — customer notified with the reason (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the server accepts PENDING_VENDOR_REVIEW, IN_REVIEW or NEGOTIATING, checks store ownership, uses `reason ?: notes`, so the stored and pushed reason is "Reject". It sets REJECTED, releases the locker hold and stock, pushes ORDER_REJECTED ("The vendor rejected your order. Reason: Reject") and a second status push (DF-009-E004, DF-009-E015). The customer tracking screen shows a rejected banner without the reason (DF-009-E019). |
| Source-derived reading | Inconsistent |
| Next state | REJECTED (terminal). |
| Alternative branches | — |
| Error scenarios | Another vendor's order: 403. Order already accepted: refused (status code unverified; DF-024-F008 pattern). |
| Screens | UI-063 |
| Rules | DR-065, DR-072 |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E003, DF-009-E004, DF-009-E015, DF-009-E019 |
| Findings | DF-009-F002, DF-009-F010 |
| Outstanding questions | Q-007: rejection reasons (DR-072) |

### DS-082 · Accept Order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Accept Order |
| Expected system response (Designed) | Pending order details → Awaiting Customer Payment (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the server checks ownership and status. For BANK_TRANSFER it first requires payable vendor bank details, else 422 `VENDOR_PAYMENT_DETAILS_REQUIRED`; the app opens the payment-details form and retries (Vendor banking; SYS-F007 to SYS-F011). It then sets VENDOR_ACCEPTED and a payment deadline equal to the vendor window (DF-007-F005), and pushes ORDER_APPROVED_PAYMENT_REQUIRED. CASH_ON_DELIVERY is confirmed in the same transaction (DF-009-E004, DF-009-E006, DF-009-E020). The vendor card shows *Awaiting Customer Payment* (DF-009-E008). |
| Source-derived reading | Consistent |
| Next state | Bank transfer: Awaiting Customer Payment. Cash: Confirmed. |
| Alternative branches | Cash skips the payment steps (DS-091). |
| Error scenarios | Missing bank details: 422 and the form. Race with the response timeout (DF-009-F003). |
| Screens | UI-062, UI-064 |
| Rules | DR-071, DR-073 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E003, DF-009-E004, DF-009-E006, DF-009-E008, DF-009-E020 |
| Findings | DF-009-F003, DF-007-F005, SYS-F007, SYS-F008 |
| Outstanding questions | Q-002: which orders need payment before preparation; Q-003: which payment event starts review |

### DS-083 · Customer uploads the payment proof

| Field | Value |
|---|---|
| Actor | Customer → vendor |
| User action | Customer uploads the payment proof — Order stays under Pending until the vendor confirms • Customer has paid |
| Expected system response (Designed) | Awaiting Customer Payment → Payment Under Review • Alternate evidence: Order Approved → Payment Under Review (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the customer side is reviewed in DF-007 and DF-008. Vendor side: the server stores a PENDING_REVIEW proof, sets PAYMENT_VERIFICATION_PENDING and pushes VENDOR_ORDER_PAYMENT_UPLOADED to the vendor. The vendor card shows *Payment Proof Uploaded* with *Review*. The order stays in the Confirmed bucket, not Pending (DF-009-E002, DF-009-E007, DF-009-E008). The proof record accepts any URL (DF-008-F002); receipts are publicly served (SYS-F014). |
| Source-derived reading | Partly consistent |
| Next state | Payment Under Review. |
| Alternative branches | Upload after a re-upload request (DS-086). |
| Error scenarios | Upload after the deadline: refused. Duplicate pending proof: no-op or conflict. Unpaid order expires and keeps its locker hold (DF-007-F004). |
| Screens | UI-064, UI-065, UI-058 |
| Rules | DR-073, DR-074, DR-158 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E002, DF-009-E007, DF-009-E008 |
| Findings | DF-009-F006, DF-008-F002, DF-007-F004, SYS-F014 |
| Outstanding questions | Q-003: which state owns the proof during review; CF-006 |

### DS-084 · Review

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Review — Pending review |
| Expected system response (Designed) | Payment Under Review → Payment Proof Review (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Review* opens the proof review screen, which loads the order and proofs (owner or vendor only) and shows the receipt, an order summary and *Verify Payment* and *Request Re-upload* (DF-009-E007, DF-009-E008). The receipt is rendered from the registered URL as a network image, so with DF-008-F002 the vendor may be shown any image from any host (DF-009-E008). One layout; no *Reject Payment*. |
| Source-derived reading | Partly consistent |
| Next state | Payment Proof Review. |
| Alternative branches | Vendor pending-review queue endpoint exists. |
| Error scenarios | Image load failure: broken-image icon. Load failure: message (unverified). |
| Screens | UI-065, UI-066, UI-068 |
| Rules | DR-074, DR-075, DR-158, DR-189 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E007, DF-009-E008 |
| Findings | DF-008-F002 |
| Outstanding questions | Q-003; CF-007 |

### DS-085 · Request Re-upload

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Request Re-upload — Opens as a pop-up • Evidence needs correction |
| Expected system response (Designed) | Payment Proof Review → Reason for Re-upload (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: opens the *Reason for Re-upload* dialog with four quick reasons, one selectable, and free text limited to 200 characters. Submit is enabled when a reason is chosen or text entered (DF-009-E008). The dialog does not show the remaining payment time. |
| Source-derived reading | Partly consistent |
| Next state | Reason for Re-upload dialog. |
| Alternative branches | Cancel closes the dialog. |
| Error scenarios | — |
| Screens | UI-066, UI-067, UI-068 |
| Rules | DR-075, DR-076, DR-159, DR-160, DR-161, DR-189 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E008 |
| Findings | DF-009-F007 |
| Outstanding questions | Q-003; CF-007 |

### DS-086 · Choose a reason, Submit

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Choose a reason, Submit — Reason selected |
| Expected system response (Designed) | Reason for Re-upload → off-screen — customer asked to upload again • Alternate evidence: Reason for Re-upload → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: posts the reason code (OTHER when only text) and note. The server marks the proof REJECTED_NEW_PROOF_REQUESTED, sets payment PENDING, keeps VENDOR_ACCEPTED and pushes ORDER_PAYMENT_REJECTED with the reason (DF-009-E007, DF-009-E015). The deadline is not reopened, so the vendor's request can lead to cancellation of an order the customer has paid (DF-008-F001). |
| Source-derived reading | Partly consistent |
| Next state | Awaiting Customer Payment with a *New payment proof needed* banner for the customer. |
| Alternative branches | — |
| Error scenarios | If the deadline has already gone by, the order is cancelled at the next sweep (DF-008-F001). Concurrent verify on another device (DF-009-F003). |
| Screens | UI-067 |
| Rules | DR-076, DR-159, DR-160, DR-161 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E007, DF-009-E008, DF-009-E009, DF-009-E015 |
| Findings | DF-009-F003, DF-009-F007, DF-008-F001 |
| Outstanding questions | Q-003: retry and window after a replacement request |

### DS-087 · Verify Payment

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Verify Payment — Order moves to the Confirmed card • Vendor accepts proof |
| Expected system response (Designed) | Payment Proof Review → Payment Verified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the vendor (store owner) confirms; the server marks the proof CONFIRMED with reviewer and time, sets PAYMENT_CONFIRMED_EXTERNALLY, moves the order to CONFIRMED and pushes ORDER_PAYMENT_CONFIRMED; a gift recipient is notified. It does not lock or re-check the order status (DF-009-E007). The screen shows *Payment Verified!* (DF-009-E008). The vendor confirms receipt into an account it controls (SYS-F007). |
| Source-derived reading | Consistent |
| Next state | Payment Verified. |
| Alternative branches | Admin override VERIFY_PAYMENT_PROOF in the API (DF-009-E017). |
| Error scenarios | Non-owner: 401 rather than 403. Order cancelled meanwhile: unmapped error (DF-009-F003). |
| Screens | UI-066, UI-069 |
| Rules | DR-074, DR-075, DR-077, DR-156, DR-158 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E007, DF-009-E008, DF-009-E017 |
| Findings | DF-009-F003, SYS-F007 |
| Outstanding questions | Q-003: who verifies |

### DS-088 · Back

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Back |
| Expected system response (Designed) | Payment Verified → Pending Orders (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the app-bar back returns to order details, now Confirmed; the order is in the Confirmed list, not Pending (DF-009-E008, DF-009-E002). |
| Source-derived reading | Inconsistent |
| Next state | Implemented: order details. |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-069, UI-061 |
| Rules | DR-077 |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E002, DF-009-E008 |
| Findings | DF-009-F009 |
| Outstanding questions | Q-003; CF-011 |

### DS-089 · Done

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Done |
| Expected system response (Designed) | Payment Verified → Vendor delivery dashboard (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Done* pops to the first route, the vendor home shell (DF-009-E008). Which tab shows is unverified. |
| Source-derived reading | Consistent |
| Next state | Vendor home. |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-069, UI-060 |
| Rules | DR-077 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E001, DF-009-E008 |
| Findings | — |
| Outstanding questions | — |

### DS-090 · Start Preparing Order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Start Preparing Order |
| Expected system response (Designed) | Payment Verified → Preparing Orders (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: calls `POST /api/v1/orders/{id}/vendor/prepare`, then pops the review screen and order details, returning to the list the vendor came from, not Preparing Orders. The server path sends the customer no push (DF-009-E008, DF-009-E010). |
| Source-derived reading | Inconsistent |
| Next state | Implemented: previous list; order PREPARING. |
| Alternative branches | — |
| Error scenarios | Failure: snackbar, button enabled again. |
| Screens | UI-069, UI-073 |
| Rules | DR-077, DR-079 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E008, DF-009-E010 |
| Findings | DF-009-F004, DF-009-F009 |
| Outstanding questions | Q-003: preparation transition after verification |

### DS-091 · (Cash order)

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | (Cash order) — Payment was cash: status reads "Not Paid" until the captain confirms delivery |
| Expected system response (Designed) | Payment Verified → Cash order • Not Paid (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: a cash order is confirmed on accept and keeps payment PENDING; captain delivery sets PAYMENT_CONFIRMED_EXTERNALLY, an admin delivery sets COMPLETED (DF-009-E020). The proof screen shows *Not Paid*, but order cards and details show the raw value "PENDING" (DF-009-E001, DF-009-E008). The diagram leaves this state unconnected. |
| Source-derived reading | Partly consistent |
| Next state | Confirmed; Paid after delivery. |
| Alternative branches | Failed delivery: who reconciles cash is open (DF-012). |
| Error scenarios | — |
| Screens | UI-069, UI-070 |
| Rules | DR-078 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E001, DF-009-E008, DF-009-E020 |
| Findings | DF-009-F008 |
| Outstanding questions | Q-002; CF-006 |

### DS-092 · Open a confirmed order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open a confirmed order |
| Expected system response (Designed) | Confirmed Orders → Confirmed order detail (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the Confirmed card lists VENDOR_ACCEPTED and CONFIRMED orders. A CONFIRMED order, or a cash VENDOR_ACCEPTED one, shows *Start Preparing*; a bank-transfer VENDOR_ACCEPTED order shows none (DF-009-E001, DF-009-E002, DF-009-E003). The vendor has no cancel action after acceptance. |
| Source-derived reading | Consistent |
| Next state | Confirmed order details. |
| Alternative branches | Unpaid accepted orders also appear in this list (DF-009-F006). A paid order can be cancelled by any token holder (DF-007-F003). |
| Error scenarios | — |
| Screens | UI-071, UI-072 |
| Rules | DR-074, DR-079, DR-158 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E001, DF-009-E002, DF-009-E003, DF-009-E014 |
| Findings | DF-009-F006, DF-007-F003 |
| Outstanding questions | — |

### DS-093 · Start Preparing

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Start Preparing — Status becomes Preparing. order moves to the Preparing card • Confirmed |
| Expected system response (Designed) | Confirmed order detail → Preparing Orders • Alternate evidence: Confirmed order detail → Preparing order detail (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the app path accepts VENDOR_ACCEPTED or CONFIRMED, requires PAYMENT_CONFIRMED_EXTERNALLY for bank transfers, adds a history row and returns; the customer push is commented out. The CMS uses a second path that pushes to the customer (DF-009-E003, DF-009-E010). Details refresh to Preparing with *Ready For Delivery*. |
| Source-derived reading | Consistent |
| Next state | Preparing order details. |
| Alternative branches | CMS workflow path (DF-009-F004). |
| Error scenarios | Unpaid bank transfer: refused. |
| Screens | UI-072, UI-073, UI-074 |
| Rules | DR-079 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E003, DF-009-E010 |
| Findings | DF-009-F004 |
| Outstanding questions | — |

### DS-094 · Open a preparing order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open a preparing order — Confirmed |
| Expected system response (Designed) | Preparing Orders → Preparing order detail • Alternate evidence: Confirmed order detail → Preparing order detail (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the Preparing card lists PREPARING orders; details show *Ready For Delivery* (DF-009-E001, DF-009-E003). |
| Source-derived reading | Consistent |
| Next state | Preparing order details. |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-073, UI-074, UI-072 |
| Rules | DR-079, DR-080 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E001, DF-009-E003 |
| Findings | — |
| Outstanding questions | — |

### DS-095 · Ready For Delivery

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Ready For Delivery — Reminder to print or download the QR code • Preparing |
| Expected system response (Designed) | Preparing order detail → Package QR label (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: generates the package label (store owner only; PREPARING or READY; code `PKG-{orderNumber}-MMdd`, QR payload), then opens a non-dismissible dialog with the reminder, *Print Label* (platform print dialog), *Download QR* (gallery save) and *Continue*, in English and Arabic (DF-009-E011). |
| Source-derived reading | Consistent |
| Next state | Package QR label dialog. |
| Alternative branches | Close returns without changing the order. |
| Error scenarios | Label not ready: *The label isn't ready yet...*; print or save failure messages. |
| Screens | UI-074, UI-075 |
| Rules | DR-080 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E011 |
| Findings | — |
| Outstanding questions | — |

### DS-096 · Continue

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Continue |
| Expected system response (Designed) | Package QR label → Ready For Delivery list (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* is always enabled. The app calls `POST /api/v1/orders/{id}/vendor/ready`; the server validates PREPARING, generates locker credentials when a locker is set and requests auto-assignment. The app stays on order details, which refresh to Ready with *Assign a Captain*. No Ready For Delivery list exists; ready orders sit under Out for Delivery (DF-009-E002, DF-009-E010, DF-009-E011). |
| Source-derived reading | Inconsistent |
| Next state | Implemented: ready order details. |
| Alternative branches | CMS path skips credentials and auto-assignment (DF-009-F004). |
| Error scenarios | Auto-assignment fallback state unverified. |
| Screens | UI-075, UI-076 |
| Rules | DR-080 |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E002, DF-009-E010, DF-009-E011 |
| Findings | DF-009-F004, DF-009-F009 |
| Outstanding questions | — |

### DS-097 · Open a ready order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open a ready order |
| Expected system response (Designed) | Ready For Delivery list → Ready order detail (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: from the Out for Delivery list, a READY_FOR_DELIVERY order shows *Assign a Captain* (DF-009-E001, DF-009-E003). |
| Source-derived reading | Partly consistent |
| Next state | Ready order details. |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-076, UI-077 |
| Rules | DR-081 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E001, DF-009-E003 |
| Findings | DF-009-F006 |
| Outstanding questions | — |

### DS-098 · Assign a captain

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Assign a captain — Ready for delivery |
| Expected system response (Designed) | Ready order detail → Assign Captain (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: opens Assign Captain with the vendor's roster (`GET /api/v1/vendor/delivery/captains`, caller's store), filtered to ACTIVE, kept live. AVAILABLE and WAITING_SHARED rows are selectable; BUSY and OFFLINE render dimmed (DF-009-E012). The buyer of a non-relay order gets the same button and an order-scoped list with captain phones (DF-009-E013). |
| Source-derived reading | Partly consistent |
| Next state | Assign Captain. |
| Alternative branches | Empty roster: link to Delivery team (DF-010). |
| Error scenarios | Load failure: retry. |
| Screens | UI-077, UI-078 |
| Rules | DR-081 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E003, DF-009-E012, DF-009-E013 |
| Findings | DF-009-F001 |
| Outstanding questions | Q-012: who may assign; CF-016 |

### DS-099 · Assign Captain

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Assign Captain — A captain is selected • Selected captain |
| Expected system response (Designed) | Assign Captain → Captain Assigned (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: `POST /api/v1/orders/{id}/assign-captain` locks the order row, checks the store owner (or the buyer, DF-009-F001), READY_FOR_DELIVERY, no existing assignment, and that the captain belongs to the store and is ACTIVE and AVAILABLE or WAITING_SHARED. With shared delivery on, the captain becomes WAITING_SHARED for the matching window, else BUSY. The order becomes ASSIGNED_TO_DELIVERY; only the captain is pushed. *Captain Assigned!* shows captain, vehicle, ETA and tracking number (package code) (DF-009-E012). |
| Source-derived reading | Consistent |
| Next state | Captain Assigned; DF-012 and DF-018 take over. |
| Alternative branches | Shared delivery window (DF-010). |
| Error scenarios | Captain no longer free: 409; already assigned: refused. |
| Screens | UI-078, UI-079 |
| Rules | DR-081, DR-082 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-009-E012, DF-009-E013 |
| Findings | DF-009-F001 |
| Outstanding questions | Q-012; CF-016 |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-078 | UI-060 | Design 4607:1715 | Dashboard "Hi Raghad Restaurant" with a fourth bottom tab "Deliveries": Primary screen | Notes only | Unverified | Partially Collected | DF-009-E001 | Source-derived: header, four counters, My Services, availability, a *Deliveries* card, Orders summary (Delivered, Cancelled, Delivery failed), two promos. Three bottom tabs; Deliveries is a card, not a tab (CF-011). |
| DS-078 | UI-061 | Design 4570:623 | "Pending Orders": tabs New / Today / Overdue / All: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E001, DF-009-E018 | Source-derived: a flat list, no tabs or badges (DF-009-F005). Overdue is undefined (Q-007). |
| DS-079 | UI-061 | Design 4570:623 | "Pending Orders": tabs New / Today / Overdue / All: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E001 | As above; cards open details. |
| DS-079 | UI-062 | Design 4540:986 | "Order Details" — Pending. Reject Order / Accept Order: Primary screen | Approve | Unverified | Partially Collected | DF-009-E003 | Source-derived: summary, customer, financial summary, status and Accept/Reject. The payment-method value depends on CF-006. |
| DS-080 | UI-062 | Design 4540:986 | "Order Details" — Pending. Reject Order / Accept Order: Primary screen | Approve | Unverified | Partially Collected | DF-009-E003 | Reject acts without a prompt (DF-009-F002). |
| DS-080 | UI-063 | Design 4540:1088 | "Reject Order — Please provide a reason…" — Cancel / Reject Order: Modal | Approve | Missing | Verified | DF-009-E003, DF-009-E018 | No reject dialog exists (search recorded). |
| DS-081 | UI-063 | Design 4540:1088 | "Reject Order — Please provide a reason…" — Cancel / Reject Order: Modal | Approve | Missing | Verified | DF-009-E003, DF-009-E018 | As above; the customer receives "Reject" as the reason. |
| DS-082 | UI-062 | Design 4540:986 | "Order Details" — Pending. Reject Order / Accept Order: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E003, DF-009-E006 | Accept opens the payment-details form when bank details are missing. |
| DS-082 | UI-064 | Design 4549:492 | "Order Details" — Awaiting Customer Payment: State variant | Notes only | Unverified | Partially Collected | DF-009-E008 | *Awaiting Customer Payment* card; its footer says the customer confirms payment, while the vendor does (DR-073). |
| DS-083 | UI-064 | Design 4549:492 | "Order Details" — Awaiting Customer Payment: State variant | Notes only | Unverified | Partially Collected | DF-009-E008 | As above. |
| DS-083 | UI-065 | Design 4552:574 | "Order Details" — Payment Under Review. "Payment Proof Uploaded … Review": State variant | Notes only | Unverified | Partially Collected | DF-009-E008 | *Payment Proof Uploaded* with *Review*; chip *Payment Under Review*. |
| DS-083 | UI-058 | Design 4525:747 | "Order Approved": vendor payment details incl. CliQ Number and reference. upload receipt. Submit Payment Proof: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E006, DF-009-E007 | Customer screen, assessed in DF-007 and DF-008. Instructions come from the vendor's current bank details (SYS-F007). |
| DS-084 | UI-065 | Design 4552:574 | "Order Details" — Payment Under Review. "Payment Proof Uploaded … Review": State variant | Notes only | Unverified | Partially Collected | DF-009-E008 | Review opens the proof screen. |
| DS-084 | UI-066 | Design 4552:706 | "Payment Proof Review" — Verify Payment / Request Re-upload: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E008 | Receipt from the registered URL (DF-008-F002), order summary, Verify Payment, Request Re-upload. |
| DS-084 | UI-068 | Design 4552:942 | Full-length Payment Proof Review with receipt image and re-upload reasons. button "Reject Payment": State variant | Notes only | Unverified | Partially Collected | DF-009-E008 | No full-length variant or *Reject Payment*; open under CF-007. |
| DS-085 | UI-066 | Design 4552:706 | "Payment Proof Review" — Verify Payment / Request Re-upload: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E008 | Request Re-upload opens the dialog. |
| DS-085 | UI-067 | Design 4607:2211 | "Reason for Re-upload": free text, four common reasons, Submit: Modal | Notes only | Unverified | Partially Collected | DF-009-E008 | Four reasons, free text, Submit; 200-character limit (DF-009-F007). |
| DS-085 | UI-068 | Design 4552:942 | Full-length Payment Proof Review with receipt image and re-upload reasons. button "Reject Payment": State variant | Notes only | Unverified | Partially Collected | DF-009-E008 | As above (CF-007). |
| DS-086 | UI-067 | Design 4607:2211 | "Reason for Re-upload": free text, four common reasons, Submit: Modal | Notes only | Unverified | Partially Collected | DF-009-E008 | Submit requests a new proof; one reason only; no remaining-time notice (DF-008-F001). |
| DS-087 | UI-066 | Design 4552:706 | "Payment Proof Review" — Verify Payment / Request Re-upload: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E008 | Verify guarded by a busy flag. |
| DS-087 | UI-069 | Design 4565:559 | "Payment Verified!" — Start Preparing Order / Done: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E008 | *Payment Verified!*, Start Preparing, Done. |
| DS-088 | UI-069 | Design 4565:559 | "Payment Verified!" — Start Preparing Order / Done: Primary screen | Approve | Unverified | Partially Collected | DF-009-E008 | Back returns to details (DF-009-F009). |
| DS-088 | UI-061 | Design 4570:623 | "Pending Orders": tabs New / Today / Overdue / All: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E002 | The verified order is no longer in Pending (DF-009-F006). |
| DS-089 | UI-069 | Design 4565:559 | "Payment Verified!" — Start Preparing Order / Done: Primary screen | Approve | Unverified | Partially Collected | DF-009-E008 | Done pops to vendor home. |
| DS-089 | UI-060 | Design 4607:1715 | Dashboard "Hi Raghad Restaurant" with a fourth bottom tab "Deliveries": Primary screen | Notes only | Unverified | Partially Collected | DF-009-E001 | As DS-078 (CF-011). |
| DS-090 | UI-069 | Design 4565:559 | "Payment Verified!" — Start Preparing Order / Done: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E008 | Start Preparing returns to the previous list (DF-009-F009). |
| DS-090 | UI-073 | Design 4638:1791 | "Preparing Orders" list: Primary screen | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E002 | Preparing list, PREPARING bucket. |
| DS-091 | UI-069 | Design 4565:559 | "Payment Verified!" — Start Preparing Order / Done: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E008 | Cash orders do not pass through this screen. |
| DS-091 | UI-070 | Design 4626:807 | Order Summary card with "Payment Status — Not Paid" (cash case): Fragment (state) | Notes only | Unverified | Partially Collected | DF-009-E001, DF-009-E008 | *Not Paid* in the proof screen only; elsewhere raw "PENDING" (DF-009-F008). |
| DS-092 | UI-071 | Design 4638:2339 | "Confirmed Orders" list: Primary screen | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E002 | Also lists unpaid accepted orders (DF-009-F006). |
| DS-092 | UI-072 | Design 4630:2655 | "Order Details" — Confirmed. Start Preparing: State variant | Approve | Unverified | Partially Collected | DF-009-E003 | Start Preparing shown for CONFIRMED. |
| DS-093 | UI-072 | Design 4630:2655 | "Order Details" — Confirmed. Start Preparing: State variant | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E010 | As above. |
| DS-093 | UI-073 | Design 4638:1791 | "Preparing Orders" list: Primary screen | Approve | Unverified | Partially Collected | DF-009-E001 | As DS-090. |
| DS-093 | UI-074 | Design 4630:1921 | "Order Details" — Preparing. Ready For Delivery: State variant | Approve | Unverified | Partially Collected | DF-009-E003 | Ready For Delivery shown for PREPARING. |
| DS-094 | UI-073 | Design 4638:1791 | "Preparing Orders" list: Primary screen | Approve | Unverified | Partially Collected | DF-009-E001 | As above. |
| DS-094 | UI-074 | Design 4630:1921 | "Order Details" — Preparing. Ready For Delivery: State variant | Approve | Unverified | Partially Collected | DF-009-E003 | As above. |
| DS-094 | UI-072 | Design 4630:2655 | "Order Details" — Confirmed. Start Preparing: State variant | Approve | Unverified | Partially Collected | DF-009-E003 | Alternate evidence path. |
| DS-095 | UI-074 | Design 4630:1921 | "Order Details" — Preparing. Ready For Delivery: State variant | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E011 | Ready For Delivery generates the label first. |
| DS-095 | UI-075 | Design 4570:559 | Package QR label: order, package code, Print Label / Download QR / Continue, with the reminder text: Modal | Approve | Unverified | Partially Collected | DF-009-E011 | Reminder, order, amount, QR, Print, Download, Continue, Close; English and Arabic. |
| DS-096 | UI-075 | Design 4570:559 | Package QR label: order, package code, Print Label / Download QR / Continue, with the reminder text: Modal | Approve | Unverified | Partially Collected | DF-009-E011 | Continue always enabled (DR-080 open part). |
| DS-096 | UI-076 | Design 4630:2036 | "Ready For Delivery" list: Primary screen | Approve | Confirmed Mismatch | Verified | DF-009-E001, DF-009-E002 | No Ready list; ready orders are in Out for Delivery (DF-009-F006). |
| DS-097 | UI-076 | Design 4630:2036 | "Ready For Delivery" list: Primary screen | Approve | Confirmed Mismatch | Verified | DF-009-E001, DF-009-E002 | As above. |
| DS-097 | UI-077 | Design 4630:2336 | "Order Details" — Ready For Delivery. "Assign a Captine": State variant | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E012 | Build label reads *Assign a Captain*; the design typo should be corrected. |
| DS-098 | UI-077 | Design 4630:2336 | "Order Details" — Ready For Delivery. "Assign a Captine": State variant | Approve | Unverified | Partially Collected | DF-009-E003 | As above. |
| DS-098 | UI-078 | Design 4570:2555 | "Assign Captain": captain list with Available / Busy / Offline: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E012 | Available, Busy, Offline, *waiting for shared order*; the team list says *online* for the same state (CF-016). No tab bar (CF-011). |
| DS-099 | UI-078 | Design 4570:2555 | "Assign Captain": captain list with Available / Busy / Offline: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E012 | WAITING_SHARED selectable (Q-012). |
| DS-099 | UI-079 | Design 4570:2035, Design 5132:1352 | "Captain Assigned!" — captain, vehicle, ETA, tracking number: Primary screen | Approve | Unverified | Partially Collected | DF-009-E012 | *Assignment Completed* / *Captain Assigned!* with the four fields. |
| — | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Notes only | Unverified | Partially Collected | DF-009-E019 | Customer screen (DF-007, DF-008). Timeline and Delivery Partner card; a rejected order shows a banner without the reason. |
| — | UI-208 | Sites 2420:1486 | Pending orders by category: Screen | Notes only | Unverified | Partially Collected | DF-009-E001 | No category grouping found; navigation endpoint unverified. |
| — | UI-219 | Sites 181:1382 | Packaging orders empty: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-009-E001 | One generic *No Ongoing Orders!* state for every list; "Packaging" is CF-011. |
| — | UI-220 | Sites 181:1426 | Confirmed orders empty: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| — | UI-221 | Sites 181:1537 | Out for delivery empty: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| — | UI-222 | Sites 181:1563 | Delivered orders empty: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state, which says "ongoing". |
| — | UI-223 | Sites 181:1589 | Cancelled orders empty: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-009-E001 | As above. |
| — | UI-224 | Sites 186:1615 | Returns empty: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-009-E001 | No Returns entry on the dashboard summary. |
| — | UI-225 | Sites 186:1641 | Delivery failed empty: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| — | UI-234 | Sites 196:2030 | Vendor order overview reference: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-009-E001, DF-009-E003 | Embedded screenshot could not be viewed (D06). |

### Screen observations

No screenshot exists for this flow. Notes are source-derived and unverified at runtime.

- **Language.** Delivery-flow strings exist in English and Arabic (DF-009-E008, DF-009-E011). Raw values leak in places: payment status "PENDING" (DF-009-F008) and a status push naming "REJECTED" (DF-009-F010).
- **Feedback.** Actions on order details run behind a full-screen busy mask; review buttons have busy flags (DF-009-E003, DF-009-E008).
- **Copy accuracy.** The awaiting-payment footer says the order updates "once the payment is confirmed by the customer"; the vendor confirms it (DR-073, Q-003).
- **Navigation.** Three exits differ from the design (DF-009-F009).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-034 · The vendor dashboard shows four order counters, a My Services card ("Manage Services"), an Orders Summary (Delivered, Cancelled, Returned, Delivery Failed) and two promos.

| Field | Value |
|---|---|
| Requirement | The vendor dashboard shows four order counters, a My Services card ("Manage Services"), an Orders Summary (Delivered, Cancelled, Returned, Delivery Failed) and two promos. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens the dashboard |
| Enforced at | Client (dashboard layout); counts from the server. |
| Implementation behaviour | Implemented: four counters, My Services, two promos (AI Reels, services); the Orders summary has Delivered, Cancelled and Delivery failed, no Returned. An availability card and a Deliveries card are added (DF-009-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Counter names differ from CF-011 variants ("Preparing" vs "Packaging"). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E001 |
| Rationale | The tab set and counter names are open under CF-011 and Q-018. Whether Returned ships depends on that decision. |
| Findings | — |

### DR-065 · When the vendor rejects an order, the rejection reason is shown to the customer in a notification.

| Field | Value |
|---|---|
| Requirement | When the vendor rejects an order, the rejection reason is shown to the customer in a notification. |
| Supporting evidence | Handoff: Explicit design text · Business policy · operational notification · Approval pending; actor Vendor and customer; when Vendor rejects |
| Enforced at | Server push. |
| Implementation behaviour | Implemented: ORDER_REJECTED carries the stored reason, which the app always sets to "Reject" (DF-009-E003, DF-009-E004, DF-009-E015). |
| User-facing behaviour | Unverified: not observed. |
| Exceptions | If push is disabled or the device has no push registration, the customer learns only from the order status. |
| Consistency | The tracking screen shows no reason. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-009-E003, DF-009-E004, DF-009-E015 |
| Rationale | A clear customer-facing rule; Q-007 does not change it. The mechanism exists but carries no real reason. |
| Findings | DF-009-F002, DF-009-F010 |

### DR-070 · Pending orders are grouped under New, Today, Overdue and All with counts. Cards carry "New" or "Overdue".

| Field | Value |
|---|---|
| Requirement | Pending orders are grouped under New, Today, Overdue and All with counts. Cards carry "New" or "Overdue". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens Pending Orders |
| Enforced at | Not implemented. |
| Implementation behaviour | Implemented: vendor view hides the list tabs; a flat list. No "overdue" term in the app or translations (DF-009-E001, DF-009-E018). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | The server holds a vendor response deadline that could define overdue (window values: DF-007-F005). |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-009-E001, DF-009-E018 |
| Rationale | "Overdue" needs a definition (Q-007) before the tabs can be approved. |
| Findings | DF-009-F005 |

### DR-071 · A pending order can be accepted or rejected from its details.

| Field | Value |
|---|---|
| Requirement | A pending order can be accepted or rejected from its details. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Order Pending |
| Enforced at | Client buttons and server status check. |
| Implementation behaviour | Implemented: Accept and Reject for PENDING_VENDOR_REVIEW and IN_REVIEW; server ownership check (DF-009-E003, DF-009-E004). |
| User-facing behaviour | Unverified. |
| Exceptions | Reject also allowed from NEGOTIATING on the server. |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E003, DF-009-E004 |
| Rationale | Clear; Q-007 does not change it. |
| Findings | — |

### DR-072 · The Reject Order dialog asks for a reason and displays a 200-character allowance.

| Field | Value |
|---|---|
| Requirement | The Reject Order dialog asks for a reason and displays a 200-character allowance. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Reject Order pressed |
| Enforced at | Not implemented. |
| Implementation behaviour | Implemented: no dialog; the server accepts an optional reason and notes (DF-009-E003, DF-009-E004, DF-009-E018). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | — |
| Design decision | Approve |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-009-E003, DF-009-E018 |
| Rationale | Which reasons the vendor must give is open under Q-007. |
| Findings | DF-009-F002 |

### DR-073 · The accepted-order screen says Awaiting Customer Payment and describes an update after payment.

| Field | Value |
|---|---|
| Requirement | The accepted-order screen says Awaiting Customer Payment and describes an update after payment. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor; when Order accepted |
| Enforced at | Client card. |
| Implementation behaviour | Implemented: *Awaiting Customer Payment*; body "You will be notified once the payment is confirmed"; footer "...confirmed by the customer" (DF-009-E008). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | The copy implies automatic confirmation; the vendor must review the proof. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E008 |
| Rationale | Q-003 decides who confirms; the copy should then name that step. |
| Findings | — |

### DR-074 · After upload, the order displays Payment Under Review and remains in Pending.

| Field | Value |
|---|---|
| Requirement | After upload, the order displays Payment Under Review and remains in Pending. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor; when Customer has uploaded transfer proof |
| Enforced at | Server bucket. |
| Implementation behaviour | Implemented: the chip reads *Payment Under Review*, but VENDOR_ACCEPTED belongs to the Confirmed bucket (DF-009-E002, DF-009-E008). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Inconsistent with DS-083 and DS-088. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-009-E002, DF-009-E008 |
| Rationale | Which state owns the proof during review is Q-003. |
| Findings | DF-009-F006 |

### DR-075 · Reviewing a proof offers "Verify Payment" and "Request Re-upload".

| Field | Value |
|---|---|
| Requirement | Reviewing a proof offers "Verify Payment" and "Request Re-upload". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Proof under review |
| Enforced at | Client and server. |
| Implementation behaviour | Implemented: both actions; server confirm and reject endpoints (DF-009-E007, DF-009-E008). |
| User-facing behaviour | Unverified. |
| Exceptions | Admin override in the API. |
| Consistency | Consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E007, DF-009-E008 |
| Rationale | Who may verify is Q-003. |
| Findings | — |

### DR-076 · The compact re-upload form offers Submit. The full-page version offers Reject Payment.

| Field | Value |
|---|---|
| Requirement | The compact re-upload form offers Submit. The full-page version offers Reject Payment. |
| Supporting evidence | Handoff: Uncertain interpretation · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Evidence needs correction |
| Enforced at | Client. |
| Implementation behaviour | Implemented: compact dialog with Submit only; no terminal payment rejection exists on the server (DF-009-E007, DF-009-E008). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | CF-007. |
| Design decision | Reject |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E007, DF-009-E008 |
| Rationale | Blocked by CF-007 and Q-003. |
| Findings | DF-008-F001 |

### DR-077 · After verifying a payment the vendor may start preparing (goes to the preparing orders page), press Done (goes to the dashboard) or go back (returns to pending orders).

| Field | Value |
|---|---|
| Requirement | After verifying a payment the vendor may start preparing (goes to the preparing orders page), press Done (goes to the dashboard) or go back (returns to pending orders). |
| Supporting evidence | Handoff: Depicted example · Business policy · financial · Approval pending; actor Vendor; when Vendor has verified the transfer proof |
| Enforced at | Client navigation. |
| Implementation behaviour | Implemented: Start Preparing returns to the previous list; Done to vendor home; Back to order details (DF-009-E008). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Two of three exits differ. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-009-E008 |
| Rationale | The preparation transition after verification is Q-003. |
| Findings | DF-009-F009 |

### DR-078 · The cash-order note keeps the payment status at “Not Paid” until the captain confirms delivery.

| Field | Value |
|---|---|
| Requirement | The cash-order note keeps the payment status at “Not Paid” until the captain confirms delivery. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor and captain; when The order uses cash on delivery |
| Enforced at | Server status; client label. |
| Implementation behaviour | Implemented: PENDING until captain delivery sets PAYMENT_CONFIRMED_EXTERNALLY (admin delivery sets COMPLETED); the app shows "PENDING", then "Paid" or raw "COMPLETED" (DF-009-E001, DF-009-E020). |
| User-facing behaviour | Unverified. |
| Exceptions | Failed delivery: reconciliation owner open. |
| Consistency | Server consistent; display inconsistent. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-009-E001, DF-009-E020 |
| Rationale | Who reconciles cash is Q-002 (and DF-012). |
| Findings | DF-009-F008 |

### DR-079 · "Start Preparing" changes the status to Preparing and moves the order to the Preparing card.

| Field | Value |
|---|---|
| Requirement | "Start Preparing" changes the status to Preparing and moves the order to the Preparing card. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor Vendor; when Order Confirmed / Confirmed |
| Enforced at | Server. |
| Implementation behaviour | Implemented: PREPARING; Preparing bucket (DF-009-E002, DF-009-E010). |
| User-facing behaviour | Unverified. |
| Exceptions | Unpaid bank transfer refused. |
| Consistency | Two server paths differ (DF-009-F004). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E002, DF-009-E010 |
| Rationale | A simple transition; Q-007 does not change it. |
| Findings | DF-009-F004 |

### DR-080 · On "Ready For Delivery" the vendor is told to print or download the package QR code and that it must be placed on the package to complete dispatch.

| Field | Value |
|---|---|
| Requirement | On "Ready For Delivery" the vendor is told to print or download the package QR code and that it must be placed on the package to complete dispatch. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Vendor; when Ready For Delivery pressed / Preparing |
| Enforced at | Client reminder only. |
| Implementation behaviour | Implemented: both sentences in English and Arabic; Continue not gated on printing (DF-009-E011). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E011 |
| Rationale | The reminder is clear. Whether Continue requires printing (Q-007, Q-005) does not change the reminder. |
| Findings | — |

### DR-081 · A ready order is assigned to one of the vendor's captains, chosen from a list showing vehicle and availability.

| Field | Value |
|---|---|
| Requirement | A ready order is assigned to one of the vendor's captains, chosen from a list showing vehicle and availability. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Order Ready For Delivery |
| Enforced at | Server. |
| Implementation behaviour | Implemented: store captains only; ACTIVE and AVAILABLE or WAITING_SHARED; the buyer can also assign (DF-009-E012, DF-009-E013). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Availability words differ (CF-016). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E012, DF-009-E013 |
| Rationale | Q-012 asks who may assign and whether busy or waiting captains qualify. |
| Findings | DF-009-F001 |

### DR-082 · After assignment the vendor sees the captain, vehicle, estimated time and a tracking number.

| Field | Value |
|---|---|
| Requirement | After assignment the vendor sees the captain, vehicle, estimated time and a tracking number. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Captain assigned |
| Enforced at | Server response and client screen. |
| Implementation behaviour | Implemented: all four fields; tracking number is the package code (DF-009-E012). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E012 |
| Rationale | Q-012 does not change the confirmation content. |
| Findings | — |

### DR-154 · The transfer instructions say vendor payment details appear after vendor approval.

| Field | Value |
|---|---|
| Requirement | The transfer instructions say vendor payment details appear after vendor approval. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer selects CliQ or bank transfer |
| Enforced at | Server: instructions only in VENDOR_ACCEPTED. |
| Implementation behaviour | Implemented: payment instructions served to the buyer only in VENDOR_ACCEPTED (DF-009-E007). Checkout copy is assessed in DF-007 and DF-008. |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E006, DF-009-E007 |
| Rationale | Which checkout branches show transfer details is Q-002. |
| Findings | SYS-F007 |

### DR-156 · Vendor verification is shown before order preparation.

| Field | Value |
|---|---|
| Requirement | Vendor verification is shown before order preparation. |
| Supporting evidence | Handoff: Depicted example · Business policy · service behavior · Approval pending; actor Vendor; when Vendor reviews customer transfer proof before preparation |
| Enforced at | Server: preparation of a bank-transfer order requires PAYMENT_CONFIRMED_EXTERNALLY. |
| Implementation behaviour | Implemented (DF-009-E007, DF-009-E010). |
| User-facing behaviour | Unverified. |
| Exceptions | Cash orders. |
| Consistency | Consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E007, DF-009-E008, DF-009-E010 |
| Rationale | Q-002 and Q-003. |
| Findings | — |

### DR-158 · The hand-drawn note moves the order to Confirmed after vendor verification.

| Field | Value |
|---|---|
| Requirement | The hand-drawn note moves the order to Confirmed after vendor verification. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor Vendor; when Vendor verifies uploaded proof |
| Enforced at | Server. |
| Implementation behaviour | Implemented: confirm moves the order to CONFIRMED (DF-009-E007). |
| User-facing behaviour | Unverified. |
| Exceptions | No status re-check (DF-009-F003). |
| Consistency | Consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E007 |
| Rationale | Q-003. |
| Findings | DF-009-F003 |

### DR-159 · The free-text re-upload reason allows up to 300 characters.

| Field | Value |
|---|---|
| Requirement | The free-text re-upload reason allows up to 300 characters. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor enters a reason on the re-upload form |
| Enforced at | Client only. |
| Implementation behaviour | Implemented: `maxLength: 200`; the server request has no length constraint (DF-009-E007, DF-009-E008). |
| User-facing behaviour | Unverified. |
| Exceptions | Text alone is accepted (code OTHER). |
| Consistency | Inconsistent. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-009-E007, DF-009-E008 |
| Rationale | Whether free text without a reason is allowed is open (Q-003, Q-019). |
| Findings | DF-009-F007 |

### DR-160 · A blurry receipt is a listed re-upload reason.

| Field | Value |
|---|---|
| Requirement | A blurry receipt is a listed re-upload reason. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Vendor requests new proof |
| Enforced at | Client list and server enum. |
| Implementation behaviour | Implemented: RECEIPT_BLURRY (DF-009-E007, DF-009-E008). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E007, DF-009-E008 |
| Rationale | Which reasons need explanation is open but does not affect the listing. |
| Findings | — |

### DR-161 · Missing transfer reference, an incorrect amount and wrong/incomplete proof are listed reasons.

| Field | Value |
|---|---|
| Requirement | Missing transfer reference, an incorrect amount and wrong/incomplete proof are listed reasons. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Vendor requests new proof |
| Enforced at | Client list and server enum. |
| Implementation behaviour | Implemented: MISSING_REFERENCE, AMOUNT_MISMATCH, WRONG_OR_INCOMPLETE; one reason per request (DF-009-E007, DF-009-E008). The amount the vendor checks is the stored cart price (DF-026-F001). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E007, DF-009-E008 |
| Rationale | Whether several reasons can be sent is open but does not affect the listing. |
| Findings | — |

### DR-189 · One review layout includes Reject Payment.

| Field | Value |
|---|---|
| Requirement | One review layout includes Reject Payment. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Payment proof review |
| Enforced at | Not implemented. |
| Implementation behaviour | Implemented: one layout without Reject Payment (DF-009-E008). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | CF-007. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-009-E008 |
| Rationale | Not recorded as missing while CF-007 is open. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Money moves directly from customer to vendor; the platform holds no funds and declares it will not refund. Paid orders can be cancelled with no refund record (DF-007-F003), and the vendor's new-proof request can lead to cancellation after the customer has paid (DF-008-F001). The vendor has no cancel or refund action after acceptance. | DF-009-E007, DF-009-E009, DF-009-E014 | DF-007-F003, DF-008-F001, SYS-F007, DF-009-R01 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | All designed steps have an implementation. The state machine is undecided (Q-007): no review deadline the vendor sees, no terminal payment rejection, no vendor cancellation after acceptance, two server paths for preparation, and windows that differ from the design (DF-007-F005). | DF-009-E004, DF-009-E009, DF-009-E010 | DF-009-F004, DF-007-F005, DF-009-R01 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Clear actions with busy states, English and Arabic labels. Reject has no confirmation or reason. Lists lack grouping; unpaid orders appear under Confirmed; three exits land elsewhere; raw values leak. | DF-009-E001, DF-009-E003, DF-009-E008 | DF-009-F002, DF-009-F005 to DF-009-F010 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Ownership is checked on accept, reject, proof and label endpoints, but not on dashboard counts and lists or the legacy assignment (SYS-F012, SYS-F013) nor on cancel (DF-007-F003). Vendor transitions are unlocked and bypass the terminal guard. Timeout jobs disagree on clean-up (DF-007-F004). Order tables sit outside migrations (SYS-F003). | DF-009-E004, DF-009-E005, DF-009-E016 | DF-009-F003, DF-007-F004, SYS-F003, SYS-F012, SYS-F013 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The API has an admin delivery console with exception queues (vendor overdue, payment overdue, stuck reviews) and actions, but the CMS snapshot has no page for it (SYS-F004). The CMS window field has no effect (DF-007-F005). Admin access relies on a hard-coded credential path (SYS-F006). | DF-009-E017 | SYS-F004, SYS-F006, DF-007-F005, DF-009-R02 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One decided state machine for paid orders, with review deadlines, a re-upload window, refund and cancellation rules, enforced in one server path and visible to operations. | DF-009-E007, DF-009-E009, DF-009-E017 | DF-009-R01, DF-009-R03 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)).

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step was observed. The entry needs sign-in with a vendor account, a pending order and a backend; the isolated runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md), DF-009 row). No OBS block is recorded. |
| Entry point | Vendor dashboard, *Pending Orders* card. Other cards open the Confirmed, Preparing and Out for Delivery lists. |
| Evidence still needed | Approved non-production backend; a fictional vendor with payable bank details and captains; a fictional customer; cash and bank-transfer orders. Then: reject, accept (with and without bank details), proof review, verify, re-upload near the deadline, timeout, payment expiry, prepare, label print and download, ready, assign, customer cancel at each state, two-device races, English and Arabic, pushes and real-time list updates. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06); node IDs kept in section 4 | — | — | — | — |
| All | APK | Unverified: not reachable without a backend and accounts; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-078 | Flutter | [`pending_orders` ongoing_orders_grid.dart:84-174](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/ongoing_orders_grid.dart#L84-L174) | `pending_orders` | 84-174 | Four counters; no Ready card | DF-009-E001 |
| DS-078 | Flutter | [`CompletedOrdersList` vendor_dashboard_screen.dart:47-67](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart#L47-L67) | `CompletedOrdersList` | 47-67 | Dashboard composition | DF-009-E001 |
| DS-078 | Flutter | [`failed_to_delivery` completed_orders_list.dart:95-170](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/completed_orders_list.dart#L95-L170) | `failed_to_delivery` | 95-170 | Summary: Delivered, Cancelled, Delivery failed | DF-009-E001 |
| DS-078 | Flutter | [`VendorSettingsScreen` vendor_home_screen.dart:60-80](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_home/vendor_home_screen.dart#L60-L80) | `VendorSettingsScreen` | 60-80 | Three vendor tabs | DF-009-E001 |
| DS-078 | Flutter | [`showTabs` vendor_orders_screen.dart:139-145](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/vendor_orders_screen.dart#L139-L145) | `showTabs` | 139-145 | No tabs in vendor view | DF-009-E001 |
| DS-078 | Flutter | [`_buildLegacyProviderBody` vendor_orders_screen.dart:251-281](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/vendor_orders_screen.dart#L251-L281) | `_buildLegacyProviderBody` | 251-281 | Flat list, generic empty state | DF-009-E001 |
| DS-078 | Flutter | [`no_orders` empty_list.dart:27-39](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/widget/empty_list.dart#L27-L39) | `no_orders` | 27-39 | One empty state for all lists | DF-009-E001 |
| DS-078 | API | [`getVendorOrders` alababee_api.dart:922-926](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L922-L926) | `getVendorOrders` | 922-926 | List call with providerId | DF-009-E001 |
| DS-078 | Backend | [`getOrdersByStatusAndProvider` OrderDashboardController.kt:41-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderDashboardController.kt#L41-L67) | `getOrdersByStatusAndProvider` | 41-67 | No caller check | DF-009-E002 |
| DS-078 | Backend | [`statusBuckets` OrderDashboardService.kt:97-130](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/providerDashboard/OrderDashboardService.kt#L97-L130) | `statusBuckets` | 97-130 | VENDOR_ACCEPTED in Confirmed; READY in Out for delivery | DF-009-E002 |
| DS-078 | Backend | [`getOrdersByStatusAndProvider` OrderDashboardService.kt:136-182](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/providerDashboard/OrderDashboardService.kt#L136-L182) | `getOrdersByStatusAndProvider` | 136-182 | Names and phones in list | DF-009-E002 |
| DS-078 | Backend | [`toResponse` OrdersEntity.kt:354-398](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L354-L398) | `toResponse` | 354-398 | Address and recipient phone in response | DF-009-E002 |
| DS-078 | External | [`onTransitionRecorded` OrderStatusRealtimeListener.kt:30-54](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/realtime/OrderStatusRealtimeListener.kt#L30-L54) | `onTransitionRecorded` | 30-54 | Real-time event to customer and vendor per history row | DF-009-E015 |
| DS-079 | Flutter | [`humanPaymentStatusLabel` order_widget.dart:404-430](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/widget/order_widget.dart#L404-L430) | `humanPaymentStatusLabel` | 404-430 | Card payment label | DF-009-E001 |
| DS-079 | Backend | [`getOrderDetails` OrderService.kt:1209-1316](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1209-L1316) | `getOrderDetails` | 1209-1316 | Viewer check on details | DF-009-E004 |
| DS-080 | Flutter | [`RejectEvent` action_widget.dart:74-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L74-L96) | `RejectEvent` | 74-96 | Reject without dialog | DF-009-E003 |
| DS-080 | Flutter | [`rejectOrder` order_details_bloc.dart:704-733](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L704-L733) | `rejectOrder` | 704-733 | Note "Reject" | DF-009-E003 |
| DS-081 | Backend | [`vendorRejectOrder` OrderWorkflowService.kt:197-270](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L197-L270) | `vendorRejectOrder` | 197-270 | Reject, release, push | DF-009-E004 |
| DS-081 | Backend | [`rejectReason` OrderWorkflowService.kt:213-215](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L213-L215) | `rejectReason` | 213-215 | reason falls back to notes | DF-009-E004 |
| DS-081 | External | [`dispatch` AppPushNotificationService.kt:1024-1062](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L1024-L1062) | `dispatch` | 1024-1062 | Template override; " Reason:" suffix | DF-009-E015 |
| DS-082 | Flutter | [`acceptOrder` order_details_bloc.dart:667-702](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L667-L702) | `acceptOrder` | 667-702 | Accept; payment-details prompt | DF-009-E003 |
| DS-082 | Flutter | [`_promptForPaymentDetails` order_details_screen.dart:54-80](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L54-L80) | `_promptForPaymentDetails` | 54-80 | Form and retry | DF-009-E006 |
| DS-082 | Backend | [`vendorAcceptOrder` OrderWorkflowService.kt:99-192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L99-L192) | `vendorAcceptOrder` | 99-192 | Unlocked read; copy and save | DF-009-E004 |
| DS-082 | Backend | [`CASH_ON_DELIVERY` OrderWorkflowService.kt:109-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L109-L121) | `CASH_ON_DELIVERY` | 109-121 | Gate branching | DF-009-E020 |
| DS-082 | Backend | [`requireVendorCanBePaid` OrderWorkflowService.kt:87-94](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L87-L94) | `requireVendorCanBePaid` | 87-94 | Bank gate | DF-009-E006 |
| DS-083 | Backend | [`uploadProof` OrderPaymentGateService.kt:92-131](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L92-L131) | `uploadProof` | 92-131 | Vendor push on upload | DF-009-E007 |
| DS-083 | Flutter | [`vendorOrderProofReviewScreen` payment_gate_widget.dart:165-237](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/payment_gate_widget.dart#L165-L237) | `vendorOrderProofReviewScreen` | 165-237 | Proof card and Review | DF-009-E008 |
| DS-084 | Flutter | [`_load` vendor_order_proof_review_screen.dart:82-127](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L82-L127) | `_load` | 82-127 | Loads order and proofs | DF-009-E008 |
| DS-084 | Flutter | [`Image.network` vendor_order_proof_review_screen.dart:280](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L280) | `Image.network` | 280 | Receipt rendered from the registered URL | DF-009-E008 |
| DS-085 | Flutter | [`_kQuickReasons` vendor_order_proof_review_screen.dart:27-48](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L27-L48) | `_kQuickReasons` | 27-48 | Four reasons | DF-009-E008 |
| DS-085 | Flutter | [`maxLength` vendor_order_proof_review_screen.dart:975](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L975) | `maxLength` | 975 | 200 characters | DF-009-E008 |
| DS-086 | Flutter | [`_submitReupload` vendor_order_proof_review_screen.dart:204-225](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L204-L225) | `_submitReupload` | 204-225 | Defaults to OTHER | DF-009-E008 |
| DS-086 | Backend | [`reject` OrderPaymentGateService.kt:196-226](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L196-L226) | `reject` | 196-226 | Deadline unchanged (DF-008-F001) | DF-009-E007 |
| DS-086 | Backend | [`expirePaymentOne` DeliveryFlowScheduledJobs.kt:105-136](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt#L105-L136) | `expirePaymentOne` | 105-136 | Cancels unpaid; vendor push | DF-009-E009 |
| DS-087 | Backend | [`confirm` OrderPaymentGateService.kt:166-193](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L166-L193) | `confirm` | 166-193 | No order status check | DF-009-E007 |
| DS-087 | Backend | [`loadForReview` OrderPaymentGateService.kt:249-258](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L249-L258) | `loadForReview` | 249-258 | Unlocked read | DF-009-E007 |
| DS-087 | Backend | [`authorizeVendor` OrderPaymentGateService.kt:240-247](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L240-L247) | `authorizeVendor` | 240-247 | 401 for non-owner | DF-009-E007 |
| DS-088 | Flutter | [`CustomAppBar` vendor_order_proof_review_screen.dart:322-330](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L322-L330) | `CustomAppBar` | 322-330 | Back to previous route | DF-009-E008 |
| DS-089 | Flutter | [`popUntil` vendor_order_proof_review_screen.dart:726-731](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L726-L731) | `popUntil` | 726-731 | Done to first route | DF-009-E008 |
| DS-090 | Flutter | [`_startPreparing` vendor_order_proof_review_screen.dart:227-255](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L227-L255) | `_startPreparing` | 227-255 | Pops to previous list | DF-009-E008 |
| DS-091 | Flutter | [`humanPaymentStatusLabel` order_status.dart:143-154](../../local/source/mobile-codex-release-feedback-20261025/lib/common/enums/order_status.dart#L143-L154) | `humanPaymentStatusLabel` | 143-154 | Raw value for PENDING | DF-009-E001 |
| DS-091 | Backend | [`CASH_ON_DELIVERY` CaptainOrderService.kt:647-650](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L647-L650) | `CASH_ON_DELIVERY` | 647-650 | Cash paid on delivery | DF-009-E020 |
| DS-093 | Backend | [`moveToPreparingStatus` OrderService.kt:778-811](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L778-L811) | `moveToPreparingStatus` | 778-811 | App path; push commented out | DF-009-E010 |
| DS-093 | Backend | [`vendorStartPreparation` OrderWorkflowService.kt:435-487](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L435-L487) | `vendorStartPreparation` | 435-487 | CMS path; pushes | DF-009-E010 |
| DS-093 | CMS | [`vendorAcceptOrder` orders.service.ts:178](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/orders.service.ts#L178) | `vendorAcceptOrder` | 178 | CMS uses workflow endpoints | DF-009-E010 |
| DS-095 | Backend | [`generatePackageLabel` OrderDeliveryFlowService.kt:87-99](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L87-L99) | `generatePackageLabel` | 87-99 | Owner, status, code once | DF-009-E011 |
| DS-095 | Flutter | [`_confirmReadyForDelivery` action_widget.dart:169-195](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L169-L195) | `_confirmReadyForDelivery` | 169-195 | Label, dialog, ready | DF-009-E011 |
| DS-095 | Flutter | [`df_qr_on_package` package_label_dialog.dart:290-296](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/package_label_dialog.dart#L290-L296) | `df_qr_on_package` | 290-296 | Reminder text | DF-009-E011 |
| DS-096 | Flutter | [`continue` package_label_dialog.dart:356-360](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/package_label_dialog.dart#L356-L360) | `continue` | 356-360 | Continue always enabled | DF-009-E011 |
| DS-096 | Backend | [`markReadyForDelivery` OrderService.kt:816-850](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L816-L850) | `markReadyForDelivery` | 816-850 | Credentials, auto-assignment | DF-009-E010 |
| DS-096 | Backend | [`vendorMarkReadyForDelivery` OrderWorkflowService.kt:492-534](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L492-L534) | `vendorMarkReadyForDelivery` | 492-534 | CMS path without them | DF-009-E010 |
| DS-096 | External | [`requestAutoAssignment` DeliveryServiceClient.kt:94-96](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/DeliveryServiceClient.kt#L94-L96) | `requestAutoAssignment` | 94-96 | Fallback not implemented | DF-009-E010 |
| DS-098 | Flutter | [`_loadCaptains` assign_captain_screen.dart:94-132](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L94-L132) | `_loadCaptains` | 94-132 | Roster or order-scoped list | DF-009-E012 |
| DS-098 | Flutter | [`isCaptainAssignable` vendor_delivery_common.dart:135-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L135-L142) | `isCaptainAssignable` | 135-142 | AVAILABLE, WAITING_SHARED | DF-009-E012 |
| DS-098 | Flutter | [`AvailabilityChip` vendor_delivery_common.dart:144-170](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L144-L170) | `AvailabilityChip` | 144-170 | "online" vs "Available" | DF-009-E012 |
| DS-098 | Flutter | [`df_assign_a_captain` action_widget.dart:226-245](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L226-L245) | `df_assign_a_captain` | 226-245 | Customer assign button | DF-009-E013 |
| DS-098 | Backend | [`availableCaptains` OrderDeliveryFlowService.kt:553-569](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L553-L569) | `availableCaptains` | 553-569 | Includes phone | DF-009-E013 |
| DS-098 | Backend | [`authorizeDeliveryManager` OrderDeliveryFlowService.kt:547-551](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L547-L551) | `authorizeDeliveryManager` | 547-551 | Buyer admitted | DF-009-E013 |
| DS-099 | Backend | [`assignCaptain` OrderDeliveryFlowService.kt:113-204](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L113-L204) | `assignCaptain` | 113-204 | Locked assignment, shared window | DF-009-E012 |
| DS-099 | Flutter | [`df_tracking_number` captain_assigned_screen.dart:252-287](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/captain_assigned_screen.dart#L252-L287) | `df_tracking_number` | 252-287 | Four fields | DF-009-E012 |
| — | Backend | [`cancelOrder` OrderService.kt:1113-1144](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1113-L1144) | `cancelOrder` | 1113-1144 | No vendor push, no assignment release (DF-007-F003 path) | DF-009-E014 |
| — | Backend | [`cancelActiveAssignment` DeliveryAdminActionService.kt:326-331](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt#L326-L331) | `cancelActiveAssignment` | 326-331 | Admin cancel releases the captain | DF-009-E014 |
| — | Backend | [`statusVersion` OrdersEntity.kt:301-309](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L301-L309) | `statusVersion` | 301-309 | Not optimistic locking | DF-009-E005 |
| — | DB | [`order_number_seq` V19__add_order_number_to_orders.sql:7](../../local/source/3lababee-new/src/main/resources/db/migration/V19__add_order_number_to_orders.sql#L7) | `order_number_seq` | 7 | Sequential order numbers | DF-009-E005 |
| — | Backend | [`executeAction` DeliveryAdminController.kt:66-178](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/api/DeliveryAdminController.kt#L66-L178) | `executeAction` | 66-178 | Admin console API | DF-009-E017 |
| — | CMS | Unverified: no CMS page calls `/api/v1/admin/delivery` or shows payment proofs (search recorded, DF-009-E017) | — | — | — | DF-009-E017 |
| All | Device | Not applicable: the package QR is encoded only; no locker or device action in this flow | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Accidental tap on Reject | DS-080 | Validation | Source-derived | Reason prompt | Rejected at once with "Reject" | Verified | DF-009-E003 | DF-009-F002 |
| NS-2 Accept without bank details | DS-082 | Dependency | Source-derived | Refused with guidance | 422; form opens; retry | Partially Collected | DF-009-E006 | — |
| NS-3 Accept as a timeout job runs | DS-082 | Concurrency | Source-derived | One outcome | Unlocked accept can overwrite TIMED_OUT | Verified | DF-009-E004, DF-009-E009 | DF-009-F003 |
| NS-4 Vendor does not respond | DS-078 | Timeout | Source-derived | Expire, inform, release | Jobs disagree on hold, stock and notice; the five-minute job pushes only the customer, not the vendor | Verified | DF-009-E009 | DF-007-F004 |
| NS-5 Customer does not pay | DS-083 | Timeout | Source-derived | Cancel, inform, release | CANCELLED; customer and vendor pushed; locker hold kept | Verified | DF-009-E009 | DF-007-F004 |
| NS-6 Upload after the deadline | DS-083 | State | Source-derived | Clear refusal | 409 | Partially Collected | DF-009-E007 | — |
| NS-7 New-proof request near the deadline | DS-086 | State | Source-derived | Time to re-upload | Cancelled at the next sweep; the vendor's dialog shows no remaining time | Verified | DF-009-E007, DF-009-E009 | DF-008-F001 |
| NS-8 Vendor never reviews a proof | DS-084 | Timeout | Source-derived | Escalation | Expiry paused indefinitely; admin queue after 24 h default, no CMS page | Partially Collected | DF-009-E009, DF-009-E017 | SYS-F004 |
| NS-9 Verify and re-upload on two devices | DS-087 | Concurrency | Source-derived | One outcome | No lock; last write wins | Verified | DF-009-E007, DF-009-E005 | DF-009-F003 |
| NS-10 Paid order cancelled | DS-092 | Money | Source-derived | Refund rule, vendor push | Allowed, no refund record (DF-007-F003); vendor gets only a real-time list event; an assigned captain is not released | Verified | DF-009-E014, DF-009-E015 | DF-007-F003 |
| NS-11 Proof URL from an external host | DS-084 | Validation | Source-derived | Only uploaded receipts | Any URL accepted (DF-008-F002) and rendered in the vendor's review screen | Verified | DF-009-E008 | DF-008-F002 |
| NS-12 Another vendor accepts or rejects | DS-082 | Permission | Source-derived | 403 | 403 | Partially Collected | DF-009-E004 | — |
| NS-13 Another vendor confirms a proof | DS-087 | Permission | Source-derived | 403 | 401; app 401 handling may sign out (unverified) | Partially Collected | DF-009-E007 | — |
| NS-14 Start Preparing an unpaid transfer order | DS-093 | State | Source-derived | Refused | Hidden; server refuses | Partially Collected | DF-009-E003, DF-009-E010 | — |
| NS-15 Ready from the CMS | DS-096 | Consistency | Source-derived | Same effects | No credentials, no auto-assignment | Verified | DF-009-E010 | DF-009-F004 |
| NS-16 Auto-assignment fallback active | DS-096 | Dependency | Unverified | Ready succeeds | Fallback raises an error not caught by `Exception`; configuration unread | Not Collected | DF-009-E010 | — |
| NS-17 Assign a busy or offline captain | DS-099 | Validation | Source-derived | Refused | Dimmed; server 409 | Partially Collected | DF-009-E012 | — |
| NS-18 Two vendors assign at once | DS-099 | Concurrency | Source-derived | One assignment | Row lock; second refused | Partially Collected | DF-009-E012 | — |
| NS-19 Buyer opens the captain list | DS-098 | Permission | Source-derived | Refused | Allowed with phones | Verified | DF-009-E013 | DF-009-F001 |
| NS-20 Continue without printing | DS-096 | Validation | Source-derived | Decided rule | Allowed | Partially Collected | DF-009-E011 | — |
| NS-21 Vendor cannot fulfil a paid order | DS-092 | State | Source-derived | Cancel with refund record | No vendor cancel; admin API only | Partially Collected | DF-009-E003, DF-009-E017 | DF-009-R01 |
| NS-22 Offline during an action | DS-082 | Offline | Unverified | Message, no change | Error snackbars in code | Not Collected | DF-009-E003 | — |
| NS-23 Arabic, large text, TalkBack | All | Accessibility | Unverified | Readable, mirrored | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-009-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_dashboard/widget/ongoing_orders_grid.dart:84-174`; `vendor_dashboard/vendor_dashboard_screen.dart:47-67`; `vendor_dashboard/widget/completed_orders_list.dart:95-170`; `vendor_home/vendor_home_screen.dart:60-80`; `vendor_orders/vendor_orders_screen.dart:139-145, 251-281`; `vendor_orders/widget/empty_list.dart:27-39`; `vendor_orders/widget/order_widget.dart:143-150, 404-430`; `lib/common/enums/order_status.dart:143-173`; `lib/presentation/screens/order_details/widgets/financial_summary_widget.dart:191-232`; `lib/data/api_services/alababee_api.dart:837-840, 922-926` | 2026-12-23 | Yes | DS-078, DS-079, DS-091 to DS-094, DS-097, DR-034, DR-070, DR-078 |
| DF-009-E002 | Source citation | Backend | backend: `main/order/controller/OrderDashboardController.kt:23-67`; `main/order/service/providerDashboard/OrderDashboardService.kt:57-182`; `main/order/domain/OrdersEntity.kt:354-398`; `main/order/dto/OrdersDto.kt:292-333` | 2026-12-23 | Yes | DS-078, DS-083, DS-088, DS-096, DR-074, DF-009-F006 |
| DF-009-E003 | Source citation | Flutter | mobile: `lib/presentation/screens/order_details/order_details_screen.dart:44-184`; `order_details/widgets/action_widget.dart:68-154`; `order_details/bloc/order_details_bloc.dart:667-733`; `lib/data/models/requests/accept_order_body/accept_order_body.dart:6-11`; `lib/data/api_services/alababee_api.dart:931-962` | 2026-12-23 | Yes | DS-079 to DS-082, DS-092 to DS-098, DF-009-F002 |
| DF-009-E004 | Source citation | Backend | backend: `main/order/controller/OrderWorkflowController.kt:31-92`; `main/order/service/OrderWorkflowService.kt:62-72, 99-270, 645-669`; `main/order/service/OrderService.kt:1209-1316` | 2026-12-23 | Yes | DS-079 to DS-082, DR-065, DR-071 |
| DF-009-E005 | Source citation | Backend, DB | backend: `main/order/domain/OrderEnums.kt:12-71, 131-154`; `main/order/domain/OrdersEntity.kt:301-352`; `main/order/service/OrderStateValidator.kt:78-86`; `main/order/repository/OrdersRepo.kt:194-205`; resources: `db/migration/V19__add_order_number_to_orders.sql:7, 40-55` | 2026-12-23 | Yes | DF-009-F003, SYS-F013 |
| DF-009-E006 | Source citation | Backend, Flutter | backend: `main/order/service/OrderWorkflowService.kt:87-94, 120-127`; mobile: `lib/presentation/screens/order_details/order_details_screen.dart:54-80`; see [VENDOR_BANKING.md](../VENDOR_BANKING.md) | 2026-12-23 | Yes | DS-082, UI-058, DR-154 |
| DF-009-E007 | Source citation | Backend | backend: `main/order/deliveryflow/service/OrderPaymentGateService.kt:57-258`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:15-28, 150-181`; `main/order/deliveryflow/dto/DeliveryFlowDtos.kt:76-80`; `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:56-126` | 2026-12-23 | Yes | DS-083 to DS-087, DR-075, DR-154 to DR-161, DF-009-F003 |
| DF-009-E008 | Source citation | Flutter | mobile: `lib/presentation/screens/order_details/widgets/payment_gate_widget.dart:18-237`; `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart:27-255, 280, 322-330, 547, 640-735, 836-913, 916-1061`; `assets/translations/en.json:576-578, 695-734` | 2026-12-23 | Yes | DS-082 to DS-091, DR-073 to DR-077, DR-159 to DR-161, DR-189, AC-2 |
| DF-009-E009 | Source citation | Backend | backend: `main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt:41-136`; `main/order/service/OrderService.kt:1590-1592`; `main/locker/service/LockerReservationExpiryJob.kt:43-60`; `main/order/service/OrderLockerReservationReleaseService.kt:25-31` | 2026-12-23 | Yes | DS-086, NS-4, NS-5, NS-7 (vendor-side context for DF-007-F004 and DF-008-F001) |
| DF-009-E010 | Source citation | Backend, CMS | backend: `main/order/controller/OrderController.kt:77-109`; `main/order/service/OrderService.kt:737-850, 1611-1639`; `main/order/client/DeliveryServiceClient.kt:94-96`; `main/order/controller/OrderWorkflowController.kt:187-236`; `main/order/service/OrderWorkflowService.kt:435-534`; mobile: `order_details_bloc.dart:735-761, 802-835`; cms: `src/app/dashboard/admin/orders/page.tsx:241`; `src/infrastructure/services/orders.service.ts:178, 219-228` | 2026-12-23 | Yes | DS-090, DS-093, DS-096, DR-079, DF-009-F004 |
| DF-009-E011 | Source citation | Backend, Flutter | backend: `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:87-107, 643-656`; mobile: `action_widget.dart:169-195`; `order_details/widgets/package_label_dialog.dart:27-37, 205-320, 356-360`; `assets/translations/en.json:742-745`; `assets/translations/ar.json:742-745` | 2026-12-23 | Yes | DS-095, DS-096, DR-080, AC-3 |
| DF-009-E012 | Source citation | Backend, Flutter | backend: `OrderDeliveryFlowService.kt:61-64, 113-204, 540-578`; `OrderDeliveryFlowControllers.kt:164-182, 373-375`; mobile: `vendor_delivery/assign_captain_screen.dart:26-140, 390-406`; `vendor_delivery/vendor_delivery_common.dart:128-170`; `vendor_delivery/vendor_delivery_team_screen.dart:399`; `vendor_delivery/captain_assigned_screen.dart:54-92, 252-287`; `action_widget.dart:197-224` | 2026-12-23 | Yes | DS-098, DS-099, DR-081, DR-082, AC-4 |
| DF-009-E013 | Source citation | Backend, Flutter | backend: `main/order/service/OrderService.kt:1303-1304`; `OrderDeliveryFlowService.kt:547-569`; `main/order/dispatch/courier/DispatchCourierService.kt:99-103`; mobile: `action_widget.dart:197-245` | 2026-12-23 | Yes | DS-098, DS-099, DR-081, DF-009-F001 |
| DF-009-E014 | Source citation | Backend, Flutter | backend: `main/order/service/OrderService.kt:1078-1144`; `main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt:326-331`; `OrderEnums.kt:142-154`; mobile: `action_widget.dart:246-264, 394-420` | 2026-12-23 | Yes | DS-092, NS-10 (vendor-side context for DF-007-F003) |
| DF-009-E015 | Source citation | External | backend: `main/notifications/AppPushEventType.kt:78-112`; `main/notifications/AppPushNotificationService.kt:634-650, 742-761, 1024-1062`; `main/auth/service/NotificationServiceImpl.kt:828-857`; `main/realtime/OrderStatusRealtimeListener.kt:30-54` | 2026-12-23 | Yes | DS-078, DS-081, DS-086, DR-065, DF-009-F010 |
| DF-009-E016 | Source citation | Backend | backend: `main/order/controller/OrderController.kt:222-245, 339-371, 434-461`; `main/order/service/OrderService.kt:1189-1192, 1406-1427`; `main/config/SecurityConfig.kt:228-231`; mobile: `alababee_api.dart:175-176` | 2026-12-23 | Yes | SYS-F012, SYS-F013 |
| DF-009-E017 | Source citation and recorded CMS search | Backend, CMS | backend: `main/order/deliveryflow/admin/api/DeliveryAdminController.kt:66-178`; `admin/domain/DeliveryAdminEnums.kt:98-125`; `admin/service/DeliveryExceptionSpecifications.kt:18-72`. CMS `src` searched for `admin/delivery` (only `delivery-ratings` matches) and `proof` (no file); `review_matrix.csv` DF-009 cms rows | 2026-12-23 | Yes | NS-8, SYS-F004, DF-009-R02 |
| DF-009-E018 | Search record | Flutter | mobile `lib` and `assets/translations/en.json`, case-insensitive: `overdue` (no hit); reject dialog (none; `review_matrix.csv` row 532 missing); `rejectionReason` in customer order and tracking screens (no hit) | 2026-12-23 | Yes | DR-070, DR-072, UI-063, AC-1 |
| DF-009-E019 | Source citation | Flutter | mobile: `lib/presentation/screens/checkout_flow/order_tracking_screen.dart:469-481, 718-801` | 2026-12-23 | Yes | UI-059, DS-081 |
| DF-009-E020 | Source citation | Backend | backend: `main/order/service/OrderWorkflowService.kt:109-121`; `main/order/deliveryflow/service/CaptainOrderService.kt:647-650`; `main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt:349-351` | 2026-12-23 | Yes | DS-082, DS-091, DR-078 |

Session evidence RTB-E014 (the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-003 | DS-082 to DS-088, DS-090; UI-064 to UI-069; DR-073 to DR-077, DR-156, DR-158 to DR-161, DR-189 | Payment items stay *Notes only*. DR-160, DR-161 approved as unaffected. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-003) | Drafted |
| Q-002 | DS-082, DS-091; UI-058, UI-070; DR-078, DR-154, DR-156 | Cash and checkout-branch items *Notes only*. Vendor-side context proposed for the existing record, which already holds DF-007 and DF-008. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-002) | Drafted |
| Q-007 | DS-078, DS-081; UI-061; DR-065, DR-070 to DR-072, DR-079, DR-080 | DR-070 and DR-072 *Notes only*; DR-065, DR-071, DR-079, DR-080 approved as unaffected. Vendor cancellation after acceptance belongs here. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-007) | Drafted |
| Q-012 | DS-098, DS-099; UI-078; DR-081, DR-082 | DS-098, DS-099, UI-078, DR-081 *Notes only*; DR-082 and UI-079 approved. Buyer assignment (DF-009-F001). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-012) | Drafted |
| CF-006 | UI-062, UI-064, UI-065; DS-091 | Screens *Notes only*. Related: CF-019. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-006) | Drafted |
| CF-007 | UI-066, UI-067, UI-068; DR-076, DR-189 | *Notes only*; no Reject Payment recorded as missing. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-007) | Drafted |
| CF-011 | UI-060, UI-078; DR-034; DS-078, DS-088 | Dashboard items *Notes only*. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-011) | Drafted |
| CF-016 | UI-078; DR-081 | *Notes only*. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-016) | Drafted |

## 12. Findings

### DF-009-F001 · The buyer of a shop order can see the store's captains, with their phone numbers, and assign one

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-009 · DS-098, DS-099 · UI-078 · DR-081 |
| Affected actor | The store's captains; the vendor |
| Preconditions | A customer holds a standard or store-gift order from the store in READY_FOR_DELIVERY or a reassignable state |
| Reproduction steps | Not reproducible at runtime: no backend or accounts. Source path: the customer opens the ready order; *Assign a Captain* appears; the list loads `GET /api/v1/orders/{id}/available-captains`; the customer posts `assign-captain`. |
| Expected behaviour | Designed: the vendor assigns one of the vendor's captains (DS-098, DS-099, DR-081). Who may assign is open under Q-012. Proposed (security baseline): captain contact data is not shown before assignment to anyone other than the store. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`authorizeDeliveryManager` OrderDeliveryFlowService.kt:547-551](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L547-L551) admits the buyer of any non-relay order; [`isCourierRelayOrder` DispatchCourierService.kt:99-103](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L99-L103) excludes only dispatch and personal-locker gifts. [`availableCaptains` OrderDeliveryFlowService.kt:553-569](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L553-L569) returns every ACTIVE captain with name and phone. [`canManageDelivery` OrderService.kt:1303-1304](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1303-L1304) and [`df_assign_a_captain` action_widget.dart:226-245](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L226-L245) show the button. |
| Evidence IDs | DF-009-E012, DF-009-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The delivery-manager check deliberately admits the buyer of every order that is not a courier relay (dispatch orders and personal-locker gifts), which includes standard and store-gift shop orders, and the order details show the buyer the assign button on the same basis. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A customer can pick a captain or pre-empt the vendor's choice. |
| Business impact | Captains' phone numbers reach customers before any delivery relationship (personal data, D02). Critical by domain (personal data to another account), lowered one level because the caller must hold a ready order from that store; never below High. |
| Operational impact | Vendors may find orders already assigned. |
| Recommendation type | Correct |
| Recommended correction | Limit shop-order captain listing and assignment to the store owner and admins unless Q-012 decides otherwise; omit phones from pre-assignment lists for non-store callers. |
| Alternatives | Keep buyer selection, if product wants it, with names and availability only. |
| Acceptance criteria | A buyer of a standard order receives 403 on the list and assign; the vendor flow is unchanged. |
| Retest requirements | Non-production backend: buyer and vendor tokens on a ready standard order, a store gift and a dispatch order. |
| Shared reference | None |
| Status | Draft |

### DF-009-F002 · Reject Order sends no reason, and the customer is told the reason is "Reject"

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-009 · DS-080, DS-081 · UI-063 · DR-065, DR-072 |
| Affected actor | Vendor; customer |
| Preconditions | A pending order |
| Reproduction steps | Not reproducible at runtime. Source path: vendor taps Reject. |
| Expected behaviour | Designed: a reason prompt (UI-063, DR-072); the reason reaches the customer (DR-065). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`RejectEvent` action_widget.dart:74-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L74-L96) dispatches at once; [`rejectOrder` order_details_bloc.dart:704-733](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L704-L733) sends "Reject"; [`rejectReason` OrderWorkflowService.kt:213-215](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L213-L215) uses it; the push appends " Reason: Reject". |
| Evidence IDs | DF-009-E003, DF-009-E004, DF-009-E015, DF-009-E018 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The dialog was not built; the client fills the note with a fixed word. Basis: source-derived. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A meaningless reason; no explanation. |
| Business impact | Secondary path behaves wrongly (Medium); no money moved yet. |
| Operational impact | Support cannot see why orders were rejected. |
| Recommendation type | Implement |
| Recommended correction | Add the reason dialog with Cancel; send `reason`; require it on the server once Q-007 sets the reason list. |
| Alternatives | Reason list plus optional text. |
| Acceptance criteria | Reject opens the prompt; the customer push and order show the entered reason. |
| Retest requirements | Reject with and without text, both languages. |
| Shared reference | None |
| Status | Draft |

### DF-009-F003 · Vendor and payment transitions are not serialised with the expiry jobs or with each other

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-009 · DS-082, DS-086, DS-087 · DR-158 |
| Affected actor | Vendor; customer |
| Preconditions | Two actions on one order at nearly the same time (accept and timeout; verify and re-upload; verify and cancel) |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Proposed (platform practice): one committed outcome per order transition. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`vendorAcceptOrder` OrderWorkflowService.kt:99-192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L99-L192) and [`loadForReview` OrderPaymentGateService.kt:249-258](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L249-L258) read without a lock; the jobs lock ([`findByOrderIdForUpdate` OrdersRepo.kt:194-196](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/repository/OrdersRepo.kt#L194-L196)). No optimistic-locking version: the order's version column is a plain column, not a JPA version, and the status sequence is documented as not one ([`statusVersion` OrdersEntity.kt:301-309](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L301-L309)); `copy()` and save bypass the terminal guard. [`confirm` OrderPaymentGateService.kt:166-193](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L166-L193) does not re-check status; on a cancelled order the guard throws an unmapped error (DF-024-F004, DF-024-F008 pattern). Assignment does lock. |
| Evidence IDs | DF-009-E004, DF-009-E005, DF-009-E007, DF-009-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Locking applied to the jobs and the vendor and administrator assignment paths only; the captain paths do not lock (DF-018-F002). Basis: source-derived. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Contradictory pushes; a timed-out order revived without reserved stock. |
| Business impact | Rare timing; engineering may need to repair state. |
| Operational impact | Inconsistent order and proof records. |
| Recommendation type | Correct |
| Recommended correction | Use the locking read in every vendor and payment transition, re-check status under the lock, and use `addStatusHistory`. |
| Alternatives | Optimistic version column. |
| Acceptance criteria | Concurrent tests yield one outcome. |
| Retest requirements | Parallel calls on the non-production backend. |
| Shared reference | [SYS-F015](../SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised); this record keeps the vendor and payment-review impact |
| Status | Draft |

### DF-009-F004 · Start Preparing and Ready For Delivery have two server paths with different side effects

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-009 · DS-090, DS-093, DS-096 · DR-079 |
| Affected actor | Customer; captain; operations |
| Preconditions | The order is moved by the app or by the CMS |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Proposed (platform practice): one transition, one set of effects. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the app path ([`moveToPreparingStatus` OrderService.kt:778-811](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L778-L811), [`markReadyForDelivery` OrderService.kt:816-850](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L816-L850)) sends the customer no push but generates locker credentials and requests auto-assignment. The CMS path ([`vendorStartPreparation` OrderWorkflowService.kt:435-487](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L435-L487), [`vendorMarkReadyForDelivery` OrderWorkflowService.kt:492-534](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L492-L534)) pushes to the customer but skips both, and bypasses the terminal guard. |
| Evidence IDs | DF-009-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Two services implement the same transitions. Basis: source-derived. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Status pushes depend on who moved the order. |
| Business impact | CMS-readied locker orders may lack credentials (effect unverified). |
| Operational impact | Different outcomes for the same action. |
| Recommendation type | Correct |
| Recommended correction | Route both callers to one service method. |
| Alternatives | — |
| Acceptance criteria | Same history, credentials, assignment request and push from both callers. |
| Retest requirements | Ready one order from the app, one from the CMS. |
| Shared reference | None |
| Status | Draft |

### DF-009-F005 · Pending Orders has no New, Today, Overdue or All grouping

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-009 · DS-078 · UI-061 · DR-070 |
| Affected actor | Vendor |
| Preconditions | Vendor view |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Designed: tabs with counts and New or Overdue badges (DR-070). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`showTabs` vendor_orders_screen.dart:139-145](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/vendor_orders_screen.dart#L139-L145) hides tabs in vendor view; no "overdue" term exists (DF-009-E018). |
| Evidence IDs | DF-009-E001, DF-009-E018 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | Not built; overdue undefined (Q-007). Basis: source-derived. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Indirect: late responses. |
| Business impact | Low. |
| Operational impact | Vendors cannot see which orders near the timeout. |
| Recommendation type | Implement |
| Recommended correction | After Q-007, add the tabs using the response deadline. |
| Alternatives | A countdown on each card. |
| Acceptance criteria | Tabs and badges match the decided definition. |
| Retest requirements | Orders of each age. |
| Shared reference | None |
| Status | Draft |

### DF-009-F006 · Accepted orders awaiting payment appear under Confirmed, and ready orders under Out for Delivery

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-009 · DS-083, DS-088, DS-092, DS-096, DS-097 · UI-071, UI-076 · DR-074 |
| Affected actor | Vendor |
| Preconditions | — |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Designed: the order stays in Pending until verified (DR-074); a Ready For Delivery list (UI-076). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`statusBuckets` OrderDashboardService.kt:97-130](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/providerDashboard/OrderDashboardService.kt#L97-L130); no Ready card ([`pending_orders` ongoing_orders_grid.dart:84-174](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/ongoing_orders_grid.dart#L84-L174)). |
| Evidence IDs | DF-009-E001, DF-009-E002 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Bucket model chosen differently from the design. Basis: source-derived. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None directly. |
| Business impact | Low; the server blocks preparation of unpaid orders. |
| Operational impact | Unpaid orders mixed with confirmed ones. |
| Recommendation type | Requires Product Decision |
| Recommended correction | After Q-003 and CF-011, align buckets and cards. |
| Alternatives | Keep buckets and label unpaid orders clearly. |
| Acceptance criteria | Each card shows the designed states. |
| Retest requirements | Orders in each state. |
| Shared reference | None |
| Status | Draft |

### DF-009-F007 · The re-upload reason allows 200 characters instead of 300

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-009 · DS-085, DS-086 · UI-067 · DR-159 |
| Affected actor | Vendor |
| Preconditions | — |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Designed: 300 characters (DR-159). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`maxLength` vendor_order_proof_review_screen.dart:975](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L975); no server limit ([`RejectOrderProofRequest` DeliveryFlowDtos.kt:76-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/DeliveryFlowDtos.kt#L76-L80)); column length unverified. |
| Evidence IDs | DF-009-E007, DF-009-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Not established; the 200-character value matches the designed Reject Order allowance (DR-072), but the app has no reject dialog (DF-009-F002). Basis: inference. |
| Severity (proposed) | Low |
| Business priority (proposed) | P4 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Shorter explanations. |
| Business impact | Low. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | 300 on client and server. |
| Alternatives | Change the design to 200. |
| Acceptance criteria | 300 accepted; 301 refused. |
| Retest requirements | Boundary input. |
| Shared reference | None |
| Status | Draft |

### DF-009-F008 · A cash order's payment status shows the raw value "PENDING" instead of "Not Paid"

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-009 · DS-091 · UI-070 · DR-078 |
| Affected actor | Vendor; customer |
| Preconditions | Cash order before delivery |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Designed: "Not Paid" (DR-078). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`humanPaymentStatusLabel` order_status.dart:143-154](../../local/source/mobile-codex-release-feedback-20261025/lib/common/enums/order_status.dart#L143-L154) maps only two values; others show raw, untranslated (PENDING; COMPLETED after an admin delivery). |
| Evidence IDs | DF-009-E001, DF-009-E020 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Incomplete label mapping. Basis: source-derived. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | English code in an Arabic UI. |
| Business impact | Low. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Map every payment status to translated labels. |
| Alternatives | — |
| Acceptance criteria | Cash order reads Not Paid, then Paid, in both languages. |
| Retest requirements | Cash order through delivery. |
| Shared reference | None |
| Status | Draft |

### DF-009-F009 · Three exits land on a different screen than designed

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-009 · DS-088, DS-090, DS-096 · UI-061, UI-073, UI-076 · DR-077 |
| Affected actor | Vendor |
| Preconditions | — |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Designed: Back to Pending Orders; Start Preparing to Preparing Orders; Continue to the Ready list. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: back to details ([`CustomAppBar` vendor_order_proof_review_screen.dart:322-330](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L322-L330)); previous list ([`_startPreparing` vendor_order_proof_review_screen.dart:227-255](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L227-L255)); details stay open after Ready (DF-009-E010). |
| Evidence IDs | DF-009-E008, DF-009-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Navigation built around the opening list. Basis: source-derived. |
| Severity (proposed) | Low |
| Business priority (proposed) | P4 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None. |
| Business impact | Low. |
| Operational impact | None. |
| Recommendation type | Clarify |
| Recommended correction | Decide whether the design or the build is preferred; the build's stay-on-details after Ready may be simpler. |
| Alternatives | Update the design. |
| Acceptance criteria | Exits match the decided design. |
| Retest requirements | Each exit. |
| Shared reference | None |
| Status | Draft |

### DF-009-F010 · Customer status pushes are duplicated and fixed in English

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-009 · DS-081, DS-082 · DR-065 |
| Affected actor | Customer |
| Preconditions | Push enabled (configuration unread) |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | No design statement on push copy. Proposed (platform practice): one push per event in the user's language. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the vendor's reject, and the accept of a bank-transfer order, send a delivery-flow push and a second ORDER_STATUS push (a cash accept sends only the status push, which reads "...updated to CONFIRMED") ([`notifyOrderStatusChange` NotificationServiceImpl.kt:828-857](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/NotificationServiceImpl.kt#L828-L857)); for a rejection it says "...updated to REJECTED". ORDER_STATUS forbids template override ([`allowTemplateOverride` AppPushNotificationService.kt:634-650](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L634-L650)), so it stays English even if DF-031-F007 is fixed. |
| Evidence IDs | DF-009-E015 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Two notification layers; hard-coded copy. Basis: source-derived. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Two alerts, one in English with a code. |
| Business impact | Low. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Drop the generic status push where a delivery-flow push exists; template the rest. |
| Alternatives | — |
| Acceptance criteria | One localized push per event. |
| Retest requirements | Accept and reject in both languages. |
| Shared reference | DF-031-F007 (related) |
| Status | Draft |

Findings recorded elsewhere that apply to this flow and are not counted here: DF-007-F003 (cancellation by order number with no owner check, including paid orders), DF-007-F004 (timeout and expiry clean-up), DF-007-F005 (window values; CMS field without effect), DF-008-F001 (a new-proof request does not reopen the payment window), DF-008-F002 (any URL accepted as a proof), DF-026-F001 (stored cart price). Shared: SYS-F003, SYS-F004 (admin delivery console has no CMS page), SYS-F006, SYS-F007 to SYS-F011 (bank gate; not re-reviewed), SYS-F012 and SYS-F013 (dashboard counts and lists, legacy assignment, order read by number), SYS-F014 (receipts). Also cited: DF-024-F004, DF-024-F008, DF-031-F005, DF-031-F007.

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-009-R01 | A. Business | Requires Product Decision | Decide the paid-order state machine from the vendor side: who verifies, review deadline and escalation, re-upload window, terminal payment rejection, vendor cancellation after acceptance with a refund record | DF-009-E007, DF-009-E009, DF-009-E014, DF-009-E017 | Yes: Q-003, Q-007 |
| DF-009-R02 | E. Operational | Implement | CMS pages for the admin delivery console queues and actions | DF-009-E017; SYS-F004 | No |
| DF-009-R03 | D. Technical | Correct | One locked server path per transition, used by app and CMS | DF-009-E004, DF-009-E010 | No |
| DF-009-R04 | C. UI/UX | Implement | Localized customer push per state, including Preparing, Ready and captain assigned | DF-009-E010, DF-009-E015 | No |
| DF-009-R05 | B. Product | Clarify | Captain assignment authority and availability meanings | DF-009-E012, DF-009-E013 | Yes: Q-012 |

### DF-009-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the vendor verifies; a new-proof request keeps the old deadline (DF-008-F001); a pending proof pauses expiry indefinitely; no terminal payment rejection; paid orders can be cancelled without a refund record (DF-007-F003); vendors cannot cancel after accepting; admin actions exist only in the API. |
| Intended behaviour | Designed: verify or request re-upload; outcomes after that are open (Q-003 is the blocking decision). |
| Identified problem | The vendor has no defined way to end a paid order, and stuck reviews are invisible to operations. |
| Supporting evidence (IDs) | DF-009-E007, DF-009-E009, DF-009-E014, DF-009-E017 |
| Root cause | Unverified: the payment gate was added to an older order model. |
| User impact | Paying customers and vendors depend on support for every exception. |
| Business impact | Hypothesis: disputes and refund claims; not measured. |
| Operational impact | Manual handling without a tool. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the vendor verifies within a decided time; overdue reviews appear in a CMS queue; a new-proof request opens a new window; a vendor who cannot fulfil a paid order cancels it with a reason, which records the refund owed and informs the customer. |
| Alternatives, with advantages and disadvantages | (a) Operations verify: neutral, but needs staff and account access. (b) Vendor verifies with escalation: uses the build. |
| Dependencies and implementation considerations | Q-003, Q-007, SYS-F004, DF-007-F003, DF-008-F001. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer paid orders ending without a recorded outcome. Measure CANCELLED orders with a confirmed or pending proof, and reviews older than the decided time. |
| Acceptance and retest criteria | Each paid-order outcome has a defined state, notice and refund record. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product and commercial) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Proof uploaded"] --> a2["Vendor reviews, no deadline"]
    a2 --> a3["New-proof request: old deadline; may cancel"]
    a4["Vendor cannot fulfil a paid order"] --> a5["No vendor action; support only"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Proof uploaded"] --> b2["Review within decided time; CMS queue if overdue"]
    b2 --> b3["New-proof request opens a new window"]
    b4["Vendor cannot fulfil a paid order"] --> b5["Vendor cancels with reason; refund-owed record; customer notified"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-009 (whole flow) | Notes only | Unverified | Partially Collected | DF-009-E002, DF-009-E004, DF-009-E007, DF-009-E009, DF-009-E012 | Built in the source; not observed in build 19. Payment, cash, dashboard and captain decisions wait for Q-002, Q-003, Q-007, Q-012. The reject reason, buyer captain access and transition locking need correction. |
| `DF-009/DS-078` | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E002, DF-009-E015, DF-009-E018 | Flat pending list; tabs and counters wait for CF-011 and Q-007. |
| `DF-009/DS-078/UI-060` | Notes only | Unverified | Partially Collected | DF-009-E001 | Deliveries is a card, not a fourth tab (CF-011). |
| `DF-009/DS-078/UI-061` | Notes only | Unverified | Partially Collected | DF-009-E001, DF-009-E018 | No tabs or badges; overdue undefined. |
| `DF-009/DS-079` | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E003, DF-009-E004 | Card opens details with Accept and Reject. |
| `DF-009/DS-079/UI-061` | Notes only | Unverified | Partially Collected | DF-009-E001 | As DS-078. |
| `DF-009/DS-079/UI-062` | Approve | Unverified | Partially Collected | DF-009-E003 | Payment method value depends on CF-006. |
| `DF-009/DS-080` | Approve | Confirmed Mismatch | Verified | DF-009-E003, DF-009-E004, DF-009-E018 | Reject acts at once without the reason prompt. |
| `DF-009/DS-080/UI-062` | Approve | Unverified | Partially Collected | DF-009-E003 | As above (CF-006). |
| `DF-009/DS-080/UI-063` | Approve | Missing | Verified | DF-009-E003, DF-009-E018 | No reject dialog in the app. |
| `DF-009/DS-081` | Approve | Confirmed Mismatch | Verified | DF-009-E003, DF-009-E004, DF-009-E015, DF-009-E019 | Customer is told the reason is "Reject". |
| `DF-009/DS-081/UI-063` | Approve | Missing | Verified | DF-009-E003, DF-009-E018 | No reject dialog. |
| `DF-009/DS-082` | Notes only | Unverified | Partially Collected | DF-009-E003, DF-009-E004, DF-009-E006, DF-009-E008, DF-009-E020 | Bank gate, then awaiting payment; cash confirms at once (Q-002, Q-003). |
| `DF-009/DS-082/UI-062` | Notes only | Unverified | Partially Collected | DF-009-E003, DF-009-E006 | Accept opens the payment-details form when needed. |
| `DF-009/DS-082/UI-064` | Notes only | Unverified | Partially Collected | DF-009-E008 | Copy says the customer confirms; the vendor does. |
| `DF-009/DS-083` | Approve | Unverified | Partially Collected | DF-009-E002, DF-009-E007, DF-009-E008 | Upload sets Payment Under Review; order sits under Confirmed. |
| `DF-009/DS-083/UI-064` | Notes only | Unverified | Partially Collected | DF-009-E008 | As DS-082. |
| `DF-009/DS-083/UI-065` | Notes only | Unverified | Partially Collected | DF-009-E008 | Proof card with Review. |
| `DF-009/DS-083/UI-058` | Notes only | Unverified | Partially Collected | DF-009-E006, DF-009-E007 | Customer screen (DF-007, DF-008); vendor bank details (SYS-F007). |
| `DF-009/DS-084` | Notes only | Unverified | Partially Collected | DF-009-E007, DF-009-E008 | One review layout (Q-003, CF-007); receipt from any URL (DF-008-F002). |
| `DF-009/DS-084/UI-065` | Notes only | Unverified | Partially Collected | DF-009-E008 | Review opens the proof screen. |
| `DF-009/DS-084/UI-066` | Notes only | Unverified | Partially Collected | DF-009-E008 | Verify and Request Re-upload. |
| `DF-009/DS-084/UI-068` | Notes only | Unverified | Partially Collected | DF-009-E008 | No full-length variant (CF-007). |
| `DF-009/DS-085` | Notes only | Unverified | Partially Collected | DF-009-E008 | Four reasons and free text. |
| `DF-009/DS-085/UI-066` | Notes only | Unverified | Partially Collected | DF-009-E008 | Opens the dialog. |
| `DF-009/DS-085/UI-067` | Notes only | Unverified | Partially Collected | DF-009-E008 | 200-character limit. |
| `DF-009/DS-085/UI-068` | Notes only | Unverified | Partially Collected | DF-009-E008 | CF-007. |
| `DF-009/DS-086` | Notes only | Unverified | Partially Collected | DF-009-E007, DF-009-E008, DF-009-E009, DF-009-E015 | New proof requested; the window is not reopened (DF-008-F001). |
| `DF-009/DS-086/UI-067` | Notes only | Unverified | Partially Collected | DF-009-E008 | One reason per request. |
| `DF-009/DS-087` | Notes only | Unverified | Partially Collected | DF-009-E007, DF-009-E008, DF-009-E017 | Vendor verifies; who verifies is Q-003. |
| `DF-009/DS-087/UI-066` | Notes only | Unverified | Partially Collected | DF-009-E008 | Verify guarded against double taps. |
| `DF-009/DS-087/UI-069` | Notes only | Unverified | Partially Collected | DF-009-E008 | Payment Verified screen. |
| `DF-009/DS-088` | Approve | Confirmed Mismatch | Verified | DF-009-E002, DF-009-E008 | Back returns to order details. |
| `DF-009/DS-088/UI-069` | Approve | Unverified | Partially Collected | DF-009-E008 | As above. |
| `DF-009/DS-088/UI-061` | Notes only | Unverified | Partially Collected | DF-009-E002 | Verified order is not in Pending. |
| `DF-009/DS-089` | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E008 | Done returns to vendor home. |
| `DF-009/DS-089/UI-069` | Approve | Unverified | Partially Collected | DF-009-E008 | As above. |
| `DF-009/DS-089/UI-060` | Notes only | Unverified | Partially Collected | DF-009-E001 | CF-011. |
| `DF-009/DS-090` | Notes only | Confirmed Mismatch | Verified | DF-009-E008, DF-009-E010 | Returns to the previous list, not Preparing Orders. |
| `DF-009/DS-090/UI-069` | Notes only | Unverified | Partially Collected | DF-009-E008 | As above. |
| `DF-009/DS-090/UI-073` | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E002 | Preparing list exists. |
| `DF-009/DS-091` | Notes only | Unverified | Partially Collected | DF-009-E001, DF-009-E008, DF-009-E020 | Cash paid on captain delivery; label shows PENDING (Q-002). |
| `DF-009/DS-091/UI-069` | Notes only | Unverified | Partially Collected | DF-009-E008 | Cash orders skip this screen. |
| `DF-009/DS-091/UI-070` | Notes only | Unverified | Partially Collected | DF-009-E001, DF-009-E008 | Not Paid only on the proof screen. |
| `DF-009/DS-092` | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E002, DF-009-E003, DF-009-E014 | Confirmed list opens details; no vendor cancel after acceptance. |
| `DF-009/DS-092/UI-071` | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E002 | Also lists unpaid accepted orders. |
| `DF-009/DS-092/UI-072` | Approve | Unverified | Partially Collected | DF-009-E003 | Start Preparing shown. |
| `DF-009/DS-093` | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E010 | Moves to Preparing; no customer push on the app path. |
| `DF-009/DS-093/UI-072` | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E010 | As above. |
| `DF-009/DS-093/UI-073` | Approve | Unverified | Partially Collected | DF-009-E001 | Preparing list. |
| `DF-009/DS-093/UI-074` | Approve | Unverified | Partially Collected | DF-009-E003 | Ready For Delivery shown. |
| `DF-009/DS-094` | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E003 | Preparing order opens details. |
| `DF-009/DS-094/UI-073` | Approve | Unverified | Partially Collected | DF-009-E001 | As above. |
| `DF-009/DS-094/UI-074` | Approve | Unverified | Partially Collected | DF-009-E003 | As above. |
| `DF-009/DS-094/UI-072` | Approve | Unverified | Partially Collected | DF-009-E003 | Alternate path. |
| `DF-009/DS-095` | Approve | Unverified | Partially Collected | DF-009-E011 | Label with print and download reminder, both languages. |
| `DF-009/DS-095/UI-074` | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E011 | Label generated first. |
| `DF-009/DS-095/UI-075` | Approve | Unverified | Partially Collected | DF-009-E011 | Reminder, QR, Print, Download, Continue. |
| `DF-009/DS-096` | Approve | Confirmed Mismatch | Verified | DF-009-E002, DF-009-E010, DF-009-E011 | Stays on details after Ready; no Ready list. |
| `DF-009/DS-096/UI-075` | Approve | Unverified | Partially Collected | DF-009-E011 | Continue not gated on printing. |
| `DF-009/DS-096/UI-076` | Approve | Confirmed Mismatch | Verified | DF-009-E001, DF-009-E002 | Ready orders listed under Out for Delivery. |
| `DF-009/DS-097` | Approve | Unverified | Partially Collected | DF-009-E001, DF-009-E003 | Ready order shows Assign a Captain. |
| `DF-009/DS-097/UI-076` | Approve | Confirmed Mismatch | Verified | DF-009-E001, DF-009-E002 | As above. |
| `DF-009/DS-097/UI-077` | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E012 | Correct the design label "Captine". |
| `DF-009/DS-098` | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E012, DF-009-E013 | Vendor roster; buyer can also assign (Q-012). |
| `DF-009/DS-098/UI-077` | Approve | Unverified | Partially Collected | DF-009-E003 | As DS-097. |
| `DF-009/DS-098/UI-078` | Notes only | Unverified | Partially Collected | DF-009-E012 | Availability words differ (CF-016). |
| `DF-009/DS-099` | Notes only | Unverified | Partially Collected | DF-009-E012, DF-009-E013 | Locked assignment; shared window (Q-012). |
| `DF-009/DS-099/UI-078` | Notes only | Unverified | Partially Collected | DF-009-E012 | Waiting captains selectable. |
| `DF-009/DS-099/UI-079` | Approve | Unverified | Partially Collected | DF-009-E012 | Captain, vehicle, ETA, tracking number. |
| `DF-009/UI-059` | Notes only | Unverified | Partially Collected | DF-009-E019 | Customer tracking; rejected banner without reason. |
| `DF-009/UI-208` | Notes only | Unverified | Partially Collected | DF-009-E001 | No category grouping; endpoint unverified. |
| `DF-009/UI-219` | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| `DF-009/UI-220` | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| `DF-009/UI-221` | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| `DF-009/UI-222` | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| `DF-009/UI-223` | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| `DF-009/UI-224` | Notes only | Unverified | Partially Collected | DF-009-E001 | No Returns entry. |
| `DF-009/UI-225` | Notes only | Unverified | Partially Collected | DF-009-E001 | Generic empty state. |
| `DF-009/UI-234` | Notes only | Unverified | Partially Collected | DF-009-E001, DF-009-E003 | Embedded screenshot not viewable. |
| `DF-009/DR-034` | Notes only | Unverified | Partially Collected | DF-009-E001 | No Returned entry; tab set open (CF-011, Q-018). |
| `DF-009/DR-065` | Approve | Confirmed Mismatch | Verified | DF-009-E003, DF-009-E004, DF-009-E015 | Push carries "Reject" as the reason. |
| `DF-009/DR-070` | Notes only | Missing | Verified | DF-009-E001, DF-009-E018 | No tabs or badges. |
| `DF-009/DR-071` | Approve | Unverified | Partially Collected | DF-009-E003, DF-009-E004 | Accept and Reject from details. |
| `DF-009/DR-072` | Approve | Missing | Verified | DF-009-E003, DF-009-E018 | No reject dialog. |
| `DF-009/DR-073` | Notes only | Unverified | Partially Collected | DF-009-E008 | Copy implies automatic confirmation. |
| `DF-009/DR-074` | Approve | Confirmed Mismatch | Verified | DF-009-E002, DF-009-E008 | Order moves to Confirmed on accept. |
| `DF-009/DR-075` | Notes only | Unverified | Partially Collected | DF-009-E007, DF-009-E008 | Both actions built. |
| `DF-009/DR-076` | Reject | Unverified | Partially Collected | DF-009-E007, DF-009-E008 | Submit only (CF-007). |
| `DF-009/DR-077` | Notes only | Confirmed Mismatch | Verified | DF-009-E008 | Two exits differ. |
| `DF-009/DR-078` | Notes only | Confirmed Mismatch | Verified | DF-009-E001, DF-009-E020 | Server correct; label shows PENDING. |
| `DF-009/DR-079` | Approve | Unverified | Partially Collected | DF-009-E002, DF-009-E010 | Moves to Preparing. |
| `DF-009/DR-080` | Approve | Unverified | Partially Collected | DF-009-E011 | Reminder shown; printing not enforced. |
| `DF-009/DR-081` | Notes only | Unverified | Partially Collected | DF-009-E012, DF-009-E013 | Store captains; buyer can assign (Q-012). |
| `DF-009/DR-082` | Approve | Unverified | Partially Collected | DF-009-E012 | Four fields shown. |
| `DF-009/DR-154` | Notes only | Unverified | Partially Collected | DF-009-E006, DF-009-E007 | Instructions only after approval (Q-002). |
| `DF-009/DR-156` | Notes only | Unverified | Partially Collected | DF-009-E007, DF-009-E008, DF-009-E010 | Preparation requires confirmed payment. |
| `DF-009/DR-158` | Notes only | Unverified | Partially Collected | DF-009-E007 | Verify moves to Confirmed. |
| `DF-009/DR-159` | Approve | Confirmed Mismatch | Verified | DF-009-E007, DF-009-E008 | 200 characters, not 300. |
| `DF-009/DR-160` | Approve | Unverified | Partially Collected | DF-009-E007, DF-009-E008 | Blurry receipt listed. |
| `DF-009/DR-161` | Approve | Unverified | Partially Collected | DF-009-E007, DF-009-E008 | Other reasons listed. |
| `DF-009/DR-189` | Notes only | Unverified | Partially Collected | DF-009-E008 | No Reject Payment layout (CF-007). |

## 15. Remaining limitations

- No runtime evidence; RTB-E014 marks the access boundary only. All statements are source-derived.
- Build 16 source against build 19 runtime; equivalence not assumed (D07).
- Figma unavailable (D06); no visual equivalence claimed.
- Configuration not read: push enable flags, window lengths, shared-delivery settings, admin thresholds, Feign fallback state, real-time transport.
- Status codes for refused transitions (`BadRequestException`, `IllegalStateException`) were not traced to handlers.
- Whether the vendor app subscribes to the real-time order events, and so sees cancellations without a push, was not traced.
- The CMS in use may differ from the snapshot (D08).
- The customer side (checkout, upload, cancel, timeouts) is assessed in DF-007 and DF-008; this review records the vendor side only.
- Arabic copy not reviewed by a native editor; accessibility not exercised.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 102 of 102 flow items and 8 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-009 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:40.073Z) |
| Native submission status | Submitted in the explorer and exported natively; 110 records in the flow export |
| Expected scoped decision items | 102 |
| Submitted scoped decision items | 102 |
| Approved count | 47 |
| Rejected count | 1 |
| Notes-only count | 54 |
| Linked questions answered | 4 (Q-002, Q-003, Q-007, Q-012) |
| Linked conflicts answered | 4 (CF-006, CF-007, CF-011, CF-016) |
| Missing review items | 0 |
| Pending management decisions | CF-006, CF-007, CF-011, CF-016, Q-002, Q-003, Q-007, Q-012 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `bd8a4f3c46d3e75ddaa547f42d648a4b7119ef643dcad291cf94b8168895e127`) |

### Submission summary

- **Overall engineering assessment.** The designed vendor journey for a shop order, from Pending Orders through rejection, transfer-proof review, preparation, the package QR label and captain assignment, is coherent and mostly clear enough to build. It is implemented in the supplied source but was not observed in build 19, because runtime inspection stopped at sign-in. The flow stays Notes only because the payment-review, cash and captain-assignment branches depend on open decisions, and one rule (DR-076) must be redesigned.
- **Main strengths.** Order details offer "Accept Order" and "Reject Order" as designed; the re-upload dialog lists the four designed reasons; the QR label reminder appears in English and Arabic before dispatch; "Captain Assigned!" shows captain, vehicle, estimated time and tracking number; and an unpaid bank transfer cannot enter preparation.
- **Main concerns.** Reject Order has no reason prompt and the customer is told the reason is "Reject" (DF-009-F002). The buyer of a shop order can list the store's captains with phone numbers and assign one (DF-009-F001, High). Order and payment transitions are not serialised against the expiry jobs (DF-009-F003). Start Preparing and Ready For Delivery have two server paths with different effects (DF-009-F004). The re-upload reason allows 200 characters instead of 300 (DF-009-F007), and a cash order shows "PENDING" instead of "Not Paid" (DF-009-F008).
- **Remaining implementation risks.** duplicated English status pushes (DF-009-F010), list buckets that differ from the design (DF-009-F006), three exits that land on other screens (DF-009-F009), and no runtime evidence for any vendor step.
- **Remaining business decisions.** Q-003 (who verifies proof and which state follows each outcome), Q-002 (cash and payment timing), Q-007 (order state machine, overdue and rejection reasons) and Q-012 (assignment authority and shared delivery), with CF-006, CF-007, CF-011 and CF-016. DR-076 is rejected because it gives one step two contradictory actions; CF-007 should settle it.
- **Recommended improvements.** Correct DF-009-F001 and DF-009-F002 first, serialise the order and payment transitions, and keep one server path for preparation and readiness. The product owner should decide Q-003 and CF-007 so the payment-review items can be finalised. Retest the flow on build 19 with test accounts in an isolated environment. Evidence: source verified (build 16); runtime pending; business decision pending: Q-003, Q-002, Q-007, Q-012.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 12 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-009/DS-078` | Notes only | Approve | The entry step itself is clear; CF-011 and Q-007 govern the list grouping and the dashboard tabs, which are judged on UI-060, UI-061 and DR-070 rather than on this step. |
| `DF-009/DS-079/UI-062` | Notes only | Approve | CF-006 concerns the payment method shown in the transfer-proof branch; it does not change what the details screen must show when the vendor opens a pending order. |
| `DF-009/DS-080/UI-062` | Notes only | Approve | The open payment-method conflict CF-006 does not affect the rejection path, and the screen's role at this step is clear. |
| `DF-009/DS-083` | Notes only | Approve | The upload-to-review transition is explicit design text; the open parts of Q-003 concern the review outcomes, which are judged at DS-085 to DS-087. |
| `DF-009/DS-088` | Notes only | Approve | The back exit is a navigation choice that Q-003 and CF-011 do not change; the designed destination is clear and the difference is an implementation gap. |
| `DF-009/DS-088/UI-069` | Notes only | Approve | The destination of the back control is independent of the open payment-verification decision. |
| `DF-009/DS-089/UI-069` | Notes only | Approve | The Done exit is approved at step level (DS-089), and the open payment decisions do not affect this control. |
| `DF-009/DS-098` | Notes only | Approve | The designed vendor action is unambiguous; buyer access is an implementation defect (DF-009-F001), and the open parts of Q-012 are carried by DS-099 and DR-081. |
| `DF-009/DR-072` | Notes only | Approve | The rule (a reason with a visible allowance) is clear and buildable; predefined reasons under Q-007 would extend the dialog without changing this rule. |
| `DF-009/DR-074` | Notes only | Approve | The rule is explicit design text and consistent with the step design; the bucket difference is an implementation gap recorded in DF-009-F006. |
| `DF-009/DR-076` | Notes only | Reject | The rule itself gives one step two contradictory actions, which is a material design problem; it should be rejected with a request to choose one action under CF-007. |
| `DF-009/DR-159` | Notes only | Approve | The allowance is a clear, buildable value; the linked question on reason selection does not affect it, and the 200-character limit is an implementation gap. |
