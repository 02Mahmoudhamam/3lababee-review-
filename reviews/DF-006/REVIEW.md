# DF-006 · Manage service requests and subscriptions: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Intended (ticket): manage service requests and subscriptions. The vendor reviews new subscription requests, verifies the customer's bank-transfer receipt, follows cancellations, runs each day's deliveries and sees its subscribers. |
| Main users | A signed-in vendor who owns a store offering a breakfast or dry-clean service. Every vendor decision affects the customer, who is notified by push. |
| Current implementation | Implemented: Flutter vendor screens (services entry, a request list with five tabs, payment reviews, today's operations, subscribers) call the vendor endpoints of the Kotlin subscription-services module. That module adds scheduled jobs, a push outbox, locker reservations and the locker service. Identity comes from the signed-in token, and every endpoint checks store ownership. No CMS page uses the module's admin APIs. |
| Main observations | Source-derived only; nothing was observed in build 19. The source is consistent with AC-1 to AC-3. One High finding: the vendor receives the customer's full phone number for every request and subscription in any status, with no time limit (DF-006-F001). Two further problems come from root causes first recorded in DF-001 and are cited, not counted again: a subscription whose receipt awaits the vendor's review expires at the payment deadline, so a customer who has paid is told the request expired and no refund is recorded (DF-001-F001); and acceptance does not re-check slot capacity (DF-001-F003). Further gaps: the receipt queue keeps proofs of subscriptions that have left payment verification (DF-006-F002); a delivery marked failed is neither notified nor made up (DF-006-F003). *Reject* and *Request New Proof* have the same outcome (Q-003). Customer cancellation is immediate and the vendor's tab is read-only (Q-008, CF-003). |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06); node IDs are kept. The source declares build 16, and equivalence with build 19 is not assumed (D07). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 31 Approve, 0 Reject, 14 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for every item except UI-152, which is *Missing* (completed search). Design: steps DS-047 to DS-053 and DS-056 to DS-058 are approved. DS-054 is *Notes only* until Q-003 is decided, and DS-055 until Q-008 and CF-003 are decided. Six findings: one High, two Medium, three Low. Two further problems come from the root causes of DF-001-F001 and DF-001-F003 and are cited, not counted again. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 12/12 · screen-at-step items 25/25 · rules 8/8 · acceptance criteria 3/3 · linked Q 3 · linked CF 3 · findings 6 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-006 · Manage service requests and subscriptions |
| Domain | Scheduled services |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-006 · `local/workbooks/DF-006.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-006) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Manage service requests and subscriptions. |
| Business area | Scheduled services |
| Actors | Primary: Vendor · others: none |
| Trigger | Select Manage Services on the vendor dashboard. |
| Preconditions | The vendor has a service. Request review requires a request in the relevant status. |
| Inputs | The vendor's choices: service; request; *Accept*, or *Reject* with a reason; receipt decision with a reason code; cycle status, problem reason and locker opening; subscriber filter and search text. |
| Outputs | Request status (PAYMENT_REQUIRED or REJECTED); receipt status and subscription status (PAYMENT_CONFIRMED, then ACTIVE); cycle status; locker openings; push notices to the customer. |
| Completion condition | The vendor reaches the relevant list or records the depicted request/proof choice. Resulting notifications and state changes are partly off-screen. |
| Upstream dependencies | DF-001 (linking steps DS-011, DS-014, DS-050, DS-053); DF-002 (linking steps DS-022, DS-024, DS-050, DS-053); DF-003 (linking steps DS-027, DS-055) |
| Downstream handoffs | None |
| Blocking decision | Branch · Q-003 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-050 opens the pending request with Accept and Reject. | Source reading. Implemented: a card on the *New* tab opens *Request Details*, which shows *Accept* and *Reject* only while the request is PENDING_VENDOR_APPROVAL; the card carries the same two actions. Runtime check pending a non-production backend. | Partially Collected | DF-006-E004, DF-006-E005 |
| AC-2 | DS-053 opens a proof request for review. | Source reading. Implemented: the *Payment Requests* tab lists receipts awaiting review; a card opens the receipt review screen with *Reject*, *Confirm* and *Request New Proof*. Runtime check pending. | Partially Collected | DF-006-E010 |
| AC-3 | DS-055 shows Cancel Requests and DS-058 opens the subscribers list. | Source reading. Implemented: a *Cancel Requests* tab lists cancelled subscriptions with no action; the *Subscribers* card on Manage Services opens the subscriber list. Runtime check pending. | Partially Collected | DF-006-E004, DF-006-E016, DF-006-E019 |

### Current journey (As-Is)

1. Implemented: on the vendor dashboard, the *My Services* card shows *Manage Services* when the vendor has a service, and when the load fails. It opens the services entry screen (DF-006-E001).
2. Implemented: the entry screen shows *Add Service* and five counters (*Subscribers*, *Total Revenue*, *Orders*, *Requests*, *Payments*), each of which opens its list. Below them is a card per service with its packages, *Edit* and *Delete* (DF-006-E002).
3. Implemented: *Requests* opens five tabs: *New*, *Payment Requests*, *Cancel Requests*, *Rejected*, *Expired*. A pending request is accepted or rejected from its card or from its details. Acceptance reserves every locker slot and starts a 24-hour payment window (default) (DF-006-E004 to DF-006-E009).
4. Implemented: *Payment Requests* lists receipts awaiting review. The vendor confirms, rejects (invalid proof or amount mismatch) or requests a new proof. Confirmation activates the subscription. Both other outcomes return the request to the customer for a new upload, within the original window (DF-006-E010 to DF-006-E012).
5. Implemented: *Cancel Requests* lists subscriptions the customer cancelled, with the customer's reason and no action (DF-006-E019).
6. Implemented: *Orders* opens today's cycles grouped by slot, with a date switcher. The vendor marks a cycle delivered, collected or returned, opens the locker, assigns a captain or reports a problem (DF-006-E014).
7. Implemented: *Subscribers* lists subscriptions with status filters and a search by customer name (DF-006-E016).
8. Designed but not implemented: the help *Services – How to Manage* (UI-152) (DF-006-E021).

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-047 · Manage Services

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Manage Services — Dashboard |
| Expected system response (Designed) | Vendor dashboard → Manage Services (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the *My Services* card loads the vendor's services. With services, and also when the load fails, it shows *Manage Services*, which opens the services entry screen; with no services it shows *Start offering* (DF-006-E001). The entry screen runs five loads in parallel: services with packages, pending requests, receipts awaiting review, today's cycles and subscriptions. It shows *Add Service*, the five counters and a card per service with its packages, *Edit* and *Delete* (DF-006-E002). The *Subscribers* counter counts every request in any status (DF-006-F005). No help entry exists (DF-006-E021). |
| Source-derived reading | Partly consistent |
| Next state | Manage Services (UI-039) |
| Alternative branches | Implemented: a vendor without a service gets *Start offering*, which leads to the service chooser (DF-004, DF-005). *Delete* on a package asks for confirmation and sets the package inactive; the dialog states that existing subscriptions continue (DF-006-E002). |
| Error scenarios | Implemented: a failed load leaves only its counter empty; the other counters and the service cards still render. Pull to refresh reloads (DF-006-E002). |
| Screens | UI-028, UI-039, UI-152 |
| Rules | DR-034, DR-046, DR-054 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E001, DF-006-E002, DF-006-E021, DF-009-E001 |
| Findings | DF-006-F005, DF-006-F006 |
| Outstanding questions | DR-046: what deletion means for active subscriptions (handoff product decision, Q-018). DR-034: counter names (CF-011). Neither affects the navigation approved here. |

### DS-048 · Add Service

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Add Service |
| Expected system response (Designed) | Manage Services → Service chooser (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Add Service* opens the service chooser. It offers *Daily Breakfast*, with a *Popular* badge, and *Dry Cleaning*; each opens its own setup, assessed in DF-004 and DF-005 (DF-006-E002, DF-006-E003). |
| Source-derived reading | Consistent |
| Next state | Service chooser (UI-029) |
| Alternative branches | Implemented: choosing a service type the vendor already offers re-opens setup (DF-004-F006). |
| Error scenarios | None specific to this step. |
| Screens | UI-039, UI-029 |
| Rules | DR-046 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E002, DF-006-E003 |
| Findings | — |
| Outstanding questions | — |

### DS-049 · Open Requests

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open Requests — Service selected |
| Expected system response (Designed) | Manage Services → New requests (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the *Requests* counter opens the request list. It has five tabs: *New* (PENDING_VENDOR_APPROVAL), *Payment Requests*, *Cancel Requests*, *Rejected* and *Expired*. Each tab asks the server for the requests of the vendor's active store in that status. A card shows the customer, package, plan name, a status chip, and while pending the approval countdown with *Accept* and *Reject* (DF-006-E004, DF-006-E006). List items carry the customer's full phone number (DF-006-F001). |
| Source-derived reading | Consistent |
| Next state | New requests (UI-040) |
| Alternative branches | Implemented: the push *New subscription request* opens the request's details directly (DF-006-E013). |
| Error scenarios | Implemented: a load error shows a message, with an offline variant and *Retry*; an empty tab shows an empty state (DF-006-E004). |
| Screens | UI-039, UI-040, UI-152 |
| Rules | DR-046, DR-047 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E004, DF-006-E006, DF-006-E013 |
| Findings | DF-006-F001 |
| Outstanding questions | CF-001: the plan names shown on the cards. |

### DS-050 · Open a new request

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open a new request — Request selected |
| Expected system response (Designed) | New requests → Pending request details (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: a card opens *Request Details*. It shows the status, the approval countdown while pending, the customer's name and full phone number, the package, plan and add-ons, and the locations and special instructions. A schedule preview comes from a dry run of the cycles. *Accept* and *Reject* appear only while the request is pending. The screen has no payment-proof section (DF-006-E005, DF-006-E006). |
| Source-derived reading | Consistent |
| Next state | Pending request details (UI-041) |
| Alternative branches | Implemented: for a cancelled or rejected request, the screen shows the customer's cancellation reason or the vendor's rejection reason (DF-006-E019). |
| Error scenarios | Implemented: a failed load shows an error with *Retry* (DF-006-E005). |
| Screens | UI-040, UI-041 |
| Rules | DR-047 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E005, DF-006-E006 |
| Findings | DF-006-F001 |
| Outstanding questions | CF-004: whether a pending request shows a payment-proof block. |

### DS-051 · Accept or Reject

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Accept or Reject — Status "Pending Approval" • Pending activation |
| Expected system response (Designed) | Pending request details → off-screen — request status changes. customer notified • Alternate evidence: Pending request details → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Accept* sends an `Idempotency-Key` header. The server locks the subscription row and checks the owner, the pending status and the approval deadline. It then regenerates the cycles, reserves every locker leg and sets the payment deadline (24 hours by default). The request moves to PAYMENT_REQUIRED and the customer gets *Request accepted … Complete payment within the deadline*. A locker conflict returns 409; the app lists the conflicting dates, and the whole acceptance rolls back. *Reject* requires a reason in the app and on the server. It moves the request to REJECTED, which is terminal, and the customer gets *Request declined* with the reason. A repeated accept or reject returns the current state. Acceptance does not re-check capacity per slot (DF-001-F003) (DF-006-E007, DF-006-E008, DF-006-E009, DF-006-E013). |
| Source-derived reading | Consistent |
| Next state | PAYMENT_REQUIRED: the customer pays in DF-001 or DF-002. Or REJECTED. |
| Alternative branches | Implemented: when the vendor does not respond, a reminder push is sent 4 hours before the approval deadline (default). After 24 hours (default) the request expires and the customer is notified (DF-006-E009). |
| Error scenarios | Implemented: acceptance after the approval deadline is refused. A slot conflict shows the conflicts dialog. A blank rejection reason is refused (DF-006-E007). |
| Screens | UI-041 |
| Rules | DR-047 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E007, DF-006-E008, DF-006-E009, DF-006-E013 |
| Findings | DF-001-F003 |
| Outstanding questions | — |

### DS-052 · Switch to Payment Requests

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Switch to Payment Requests — Tab |
| Expected system response (Designed) | New requests → Payment Requests (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the *Payment Requests* tab (status PAYMENT_REQUIRED) does not list the accepted requests. It shows the receipt queue: every receipt awaiting review on the vendor's services. Each card has a thumbnail, customer, plan, amount, and inline *Accept*, *Reject* and *Request New Proof*. Accepted requests with no receipt yet appear in no tab. The queue does not check the subscription's status, so it keeps receipts of expired, cancelled or already confirmed subscriptions (DF-006-F002) (DF-006-E010, DF-006-E011). |
| Source-derived reading | Partly consistent |
| Next state | Payment Requests (UI-042) |
| Alternative branches | — |
| Error scenarios | Implemented: a load error or an empty queue has its own state, with *Retry* (DF-006-E010). |
| Screens | UI-040, UI-042 |
| Rules | DR-048 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E010, DF-006-E011 |
| Findings | DF-006-F002 |
| Outstanding questions | — |

### DS-053 · Open a payment request

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open a payment request — Proof submitted |
| Expected system response (Designed) | Payment Requests → Proof review details (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: a receipt card opens the receipt review screen. It shows the receipt image, which can be zoomed and is loaded from the stored URL. It also shows the customer, package, amount and a countdown to the payment deadline, with *Reject*, *Confirm* and *Request New Proof*. The screen reloads the whole queue and picks the receipt by ID (DF-006-E010). The push *Payment proof uploaded* opens the request details instead, and that screen has no receipt (DF-006-F004). The stored receipt URL is any non-blank string (DF-008-F002 pattern), and the image is served from the public upload path ([SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory)) (DF-006-E011). |
| Source-derived reading | Consistent |
| Next state | Proof review details (UI-043) |
| Alternative branches | Implemented: opening from the push leads to the request details (DF-006-E013). |
| Error scenarios | Implemented: if the queue fails to load, *Confirm* has no effect, because the confirm handler acts only on a loaded queue (DF-006-E010). How the failed state renders is unverified. |
| Screens | UI-042, UI-043 |
| Rules | DR-048 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E010, DF-006-E011, DF-006-E013 |
| Findings | DF-006-F002, DF-006-F004 |
| Outstanding questions | — |

### DS-054 · Accept, Reject or Request New Proof

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Accept, Reject or Request New Proof — Status "Pending Payment approval" • Pending payment approval |
| Expected system response (Designed) | Proof review details → off-screen — payment decision • Alternate evidence: Proof review details → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Confirm* (inline or on the details screen) asks for no confirmation. It marks the receipt CONFIRMED, moves the subscription to PAYMENT_CONFIRMED, notifies the customer and attempts activation at once. An activation failure is shown to the vendor and retried every 30 minutes, up to 5 times (defaults). *Reject* uses a sheet with *Invalid proof* or *Amount mismatch* and a note; the inline card uses *Invalid proof* only. *Request New Proof* uses a dialog. Both call the same endpoint with a reason code. Each outcome sets a different rejected receipt status. Each keeps the subscription in PAYMENT_VERIFICATION with the original deadline, and each sends *Your payment proof was rejected. Please upload a new one.* The customer app shows a separate label per reason and offers a new upload in all three cases. No outcome ends the request. A receipt still awaiting review at the deadline lets the subscription expire (DF-001-F001) (DF-006-E010, DF-006-E011, DF-006-E012). |
| Source-derived reading | Partly consistent |
| Next state | PAYMENT_CONFIRMED, then ACTIVE. Or PAYMENT_VERIFICATION, waiting for a new receipt. Or EXPIRED at the deadline. |
| Alternative branches | Implemented: an administrator can extend the payment deadline through the API only. No CMS page exists (DF-006-E012, DF-006-E020). |
| Error scenarios | Implemented: a receipt already reviewed returns 409 PROOF_ALREADY_REVIEWED. Confirming a receipt whose subscription has left verification fails with INVALID_STATE_TRANSITION (DF-006-F002) (DF-006-E011). |
| Screens | UI-043 |
| Rules | DR-048 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E010, DF-006-E011, DF-006-E012 |
| Findings | DF-001-F001, DF-006-F002 |
| Outstanding questions | Q-003 (branch): whether *Reject* differs from *Request New Proof*, which state, deadline and notice follow each, and whether expiry waits for the review. |

### DS-055 · Switch to Cancel Requests

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Switch to Cancel Requests — Tab |
| Expected system response (Designed) | New requests → Cancel Requests (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the *Cancel Requests* tab lists the active store's CANCELLED subscriptions, whatever stage they were cancelled at. A card has no action; the details show the customer's reason. The customer cancels at once, at any stage that has not ended. The vendor gets *A customer cancelled their subscription*, and the cycles are released. No vendor control exists to cancel, approve or decline. A customer cancellation opens no refund record; an administrator's cancellation after payment opens one (DF-006-E004, DF-006-E019). |
| Source-derived reading | Consistent |
| Next state | Cancel Requests (UI-044) |
| Alternative branches | — |
| Error scenarios | As DS-049. |
| Screens | UI-040, UI-044 |
| Rules | DR-049 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E004, DF-006-E019 |
| Findings | — |
| Outstanding questions | Q-008 and CF-003: who approves a subscription cancellation, and who decides and records a refund. |

### DS-056 · Open Orders

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open Orders |
| Expected system response (Designed) | Manage Services → Today’s service orders (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the *Orders* counter shows the number of today's cycles and opens today's operations: the cycles of a date, grouped by slot, with a date switcher. A card shows the customer and full phone number, package and add-ons, the leg (delivery, drop-off or return), locker location and code, slot, status, instructions and any captain. No amount is shown. A morning push at 06:00 gives the day's counts (DF-006-E014). |
| Source-derived reading | Partly consistent |
| Next state | Today's service orders (UI-045) |
| Alternative branches | Implemented: the push *Today's action plan* opens the same screen (DF-006-E013). |
| Error scenarios | Implemented: an offline message or an error with *Retry*; an empty day has an empty state (DF-006-E014). |
| Screens | UI-039, UI-045 |
| Rules | DR-046, DR-050 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E014 |
| Findings | DF-006-F001 |
| Outstanding questions | CF-001: plan names, if the list is grouped by plan as drawn. |

### DS-057 · Open an order

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open an order |
| Expected system response (Designed) | Today’s service orders → Service order details (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: no separate order-details screen exists; the card carries the details of UI-046 inline (probable mapping, TRACEABILITY). Card actions: *Mark delivered* (breakfast), *Collected* and *Returned* (dry clean), *Open locker*, *Assign captain*, and *Report problem* (FAILED with a reason). DELIVERED notifies the customer; FAILED does not (DF-006-F003). *Open locker* works only on the operational date, and only when no captain holds the leg; it then calls the locker service. *Mark delivered* needs no record of a door opening (the DF-012-F006 pattern) (DF-006-E014, DF-006-E015). |
| Source-derived reading | Partly consistent |
| Next state | Cycle DELIVERED, IN_PROGRESS, COMPLETED or FAILED |
| Alternative branches | Implemented: when a captain holds the leg, the vendor cannot complete it or open the locker (DF-006-E014). |
| Error scenarios | Implemented: FAILED without a reason is refused. Opening the locker on another date, or while a captain holds the leg, is refused (DF-006-E014). |
| Screens | UI-045, UI-046 |
| Rules | DR-050 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E014, DF-006-E015 |
| Findings | DF-006-F001, DF-006-F003 |
| Outstanding questions | DR-050 product decision: whether the vendor may mark a scheduled service order delivered. Q-009: what a failed delivery owes the customer. |

### DS-058 · Open Subscribers

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open Subscribers — Active service |
| Expected system response (Designed) | Manage Services → Subscribers (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the *Subscribers* counter opens the list. Its filters are *All*, *Active*, *Payment confirmed*, *Paused*, *Completed* and *Cancelled*, and the app searches by customer name on the device. *All* returns every status, including pending, rejected and expired requests (DF-006-F005). The details screen loads the full phone number. A subscription whose activation failed offers *Retry activation* (DF-006-E016, DF-006-E017). |
| Source-derived reading | Partly consistent |
| Next state | Subscribers (UI-047) |
| Alternative branches | — |
| Error scenarios | Implemented: a load error with *Retry*; an empty state; search with no match shows the empty state (DF-006-E016). |
| Screens | UI-039, UI-047, UI-152 |
| Rules | DR-046, DR-051 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-006-E016, DF-006-E017 |
| Findings | DF-006-F001, DF-006-F005 |
| Outstanding questions | — |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-047 | UI-028 | Design 4197:317 | Dashboard "Hi Stars Cake": order counters, My Services › Manage Services, Orders Summary, promos: Primary screen | Approve | Unverified | Partially Collected | DF-006-E001, DF-009-E001 | Source-derived: *My Services* opens Manage Services and stays visible on a failed load. The counters and summary are as in DF-009: no *Returned* entry. Counter names are open (CF-011, Q-018). |
| DS-047 | UI-039 | Design 4223:589, Design 4270:2368 | "Manage Services": Add Service. Subscribers / Orders / Total Revenue / Requests. service card with Delete / Edit: Primary screen | Notes only | Unverified | Partially Collected | DF-006-E002 | Source-derived: five counters (a *Payments* counter is added), and service cards with packages, *Edit* and *Delete*. *Delete* sets a package inactive; no service can be deleted. What deletion means for active subscriptions is open (DR-046). |
| DS-047 | UI-152 | Design 5448:1098 | "Services – How to Manage", English and Arabic in one block: Help content | Notes only | Missing | Verified | DF-006-E021 | No vendor help screen, sheet or text exists (completed search; DF-006-F006). The content rests on DR-054, whose availability and pause items are open. |
| DS-048 | UI-039 | Design 4223:589, Design 4270:2368 | "Manage Services": Add Service. Subscribers / Orders / Total Revenue / Requests. service card with Delete / Edit: Primary screen | Approve | Unverified | Partially Collected | DF-006-E002 | Source-derived: *Add Service* opens the chooser. |
| DS-048 | UI-029 | Design 3782:520 | "What service do you offer?" — Daily Breakfast (Popular) / Dry Cleaning: Primary screen | Approve | Unverified | Partially Collected | DF-006-E003 | Source-derived: both cards, with a *Popular* badge on breakfast; each opens its setup. |
| DS-049 | UI-039 | Design 4223:589, Design 4270:2368 | "Manage Services": Add Service. Subscribers / Orders / Total Revenue / Requests. service card with Delete / Edit: Primary screen | Approve | Unverified | Partially Collected | DF-006-E002 | Source-derived: the *Requests* counter shows the pending count and opens the list. |
| DS-049 | UI-040 | Design 4230:321 | "Requests" — tab New. cards "Pending Approval" with Accept / Reject: Primary screen | Notes only | Unverified | Partially Collected | DF-006-E004 | Source-derived: five tabs. Cards show the stored plan names (one time, 2 weeks, 1, 2 or 3 months), not the drawn *Daily / Weekly / Monthly Plan* (CF-001). Countdown, with *Accept* and *Reject* while pending. |
| DS-049 | UI-152 | Design 5448:1098 | "Services – How to Manage", English and Arabic in one block: Help content | Notes only | Missing | Verified | DF-006-E021 | As at DS-047. |
| DS-050 | UI-040 | Design 4230:321 | "Requests" — tab New. cards "Pending Approval" with Accept / Reject: Primary screen | Approve | Unverified | Partially Collected | DF-006-E004 | A card opens the details. Plan labels: CF-001. |
| DS-050 | UI-041 | Design 4239:627 | "Request Details" — Pending Approval. Accept / Reject: Primary screen | Notes only | Unverified | Partially Collected | DF-006-E005 | Source-derived: details with the full phone number (DF-006-F001) and a schedule preview. No receipt block, unlike the design's *Payment Proof — Approval Need* (CF-004). |
| DS-051 | UI-041 | Design 4239:627 | "Request Details" — Pending Approval. Accept / Reject: Primary screen | Approve | Unverified | Partially Collected | DF-006-E005, DF-006-E007 | *Accept* shows a conflicts dialog when needed; *Reject* uses a sheet with a required reason. CF-004 as above. |
| DS-052 | UI-040 | Design 4230:321 | "Requests" — tab New. cards "Pending Approval" with Accept / Reject: Primary screen | Approve | Unverified | Partially Collected | DF-006-E004 | The tab bar switches to *Payment Requests*. Plan labels: CF-001. |
| DS-052 | UI-042 | Design 4230:552 | "Payment Requests" tab. "Pending Payment approval". Payment Proof. Accept / Reject / Request New Proof: State variant (tab) | Approve | Unverified | Partially Collected | DF-006-E010, DF-006-E011 | Source-derived: receipt cards with inline actions. Stale receipts stay listed (DF-006-F002). The three outcomes wait for Q-003. |
| DS-053 | UI-042 | Design 4230:552 | "Payment Requests" tab. "Pending Payment approval". Payment Proof. Accept / Reject / Request New Proof: State variant (tab) | Approve | Unverified | Partially Collected | DF-006-E010 | A card opens the receipt review. Q-003. |
| DS-053 | UI-043 | Design 4239:996 | "Request Details" — Pending Payment approval. Accept / Reject / Request New Proof: Primary screen | Approve | Unverified | Partially Collected | DF-006-E010 | Source-derived: zoomable receipt, amount, deadline countdown, three actions. Built as a separate receipt screen, not the request details. Q-003. |
| DS-054 | UI-043 | Design 4239:996 | "Request Details" — Pending Payment approval. Accept / Reject / Request New Proof: Primary screen | Notes only | Unverified | Partially Collected | DF-006-E010, DF-006-E011, DF-006-E012 | *Confirm* has no confirmation step. *Reject* and *Request New Proof* lead to the same state (Q-003; DF-001-F001). |
| DS-055 | UI-040 | Design 4230:321 | "Requests" — tab New. cards "Pending Approval" with Accept / Reject: Primary screen | Approve | Unverified | Partially Collected | DF-006-E004 | The tab bar switches to *Cancel Requests*. Plan labels: CF-001. |
| DS-055 | UI-044 | Design 4339:380 | "Cancel Requests" tab. one card with status "Canceled", no actions: State variant (tab) | Notes only | Unverified | Partially Collected | DF-006-E004, DF-006-E019 | Source-derived: read-only cards for cancelled subscriptions; the reason is on the details. CF-003 and Q-008. |
| DS-056 | UI-039 | Design 4223:589, Design 4270:2368 | "Manage Services": Add Service. Subscribers / Orders / Total Revenue / Requests. service card with Delete / Edit: Primary screen | Approve | Unverified | Partially Collected | DF-006-E002 | Source-derived: *Orders* shows today's cycle count and opens operations. |
| DS-056 | UI-045 | Design 4227:321, Design 4270:2373 | "Orders — Today's Orders" (service orders by plan): Primary screen | Approve | Unverified | Partially Collected | DF-006-E014 | Source-derived: grouped by slot, not by plan; no amount (DR-050). Grouping and labels wait for CF-001. |
| DS-057 | UI-045 | Design 4227:321, Design 4270:2373 | "Orders — Today's Orders" (service orders by plan): Primary screen | Approve | Unverified | Partially Collected | DF-006-E014 | As at DS-056. |
| DS-057 | UI-046 | Design 4239:1212 | "Order Details" — Active. customer, delivery location, package, time slot: Primary screen | Approve | Unverified | Partially Collected | DF-006-E014, DF-006-E017 | Source-derived: the card shows customer, location and locker, package and slot inline; no separate screen (probable mapping). The design approval covers the content only; the actions follow DR-050. |
| DS-058 | UI-039 | Design 4223:589, Design 4270:2368 | "Manage Services": Add Service. Subscribers / Orders / Total Revenue / Requests. service card with Delete / Edit: Primary screen | Approve | Unverified | Partially Collected | DF-006-E002, DF-006-E016 | *Subscribers* opens the list; the count includes non-subscribers (DF-006-F005). |
| DS-058 | UI-047 | Design 4312:1283 | "Subscriptions — Customers subscribed to your service": filters, search, cards: Primary screen | Approve | Unverified | Partially Collected | DF-006-E016 | Source-derived: six filters (the drawn four plus *Payment confirmed* and *Completed*) and a name search. *All* includes requests that never became subscriptions (DF-006-F005). |
| DS-058 | UI-152 | Design 5448:1098 | "Services – How to Manage", English and Arabic in one block: Help content | Notes only | Missing | Verified | DF-006-E021 | As at DS-047. |

### Screen observations

No build 19 screenshot of this flow exists. Source-derived notes only:

- Language. All 100 vendor keys for requests, receipt review, operations, counters and subscribers exist in both the English and the Arabic file; the layout direction was not observed. Push titles and bodies are defined in English in the server's event catalogue. Which language reaches the vendor or customer depends on the language the server holds for the user, and the app never sends it (DF-031-F007).
- Feedback. Countdowns show the approval and payment deadlines. Acceptance conflicts are listed in a dialog. *Reject* and *Request New Proof* use a sheet or dialog. *Confirm* acts on one tap (DF-006-R02).
- Loading, empty and error. Each list has a loading state, an empty state, and an error state with an offline variant and *Retry* (DF-006-E004, DF-006-E010, DF-006-E014, DF-006-E016).
- Navigation. Receipts are reviewed on a separate screen from the request details. The receipt push opens the request details (DF-006-F004).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-034 · The vendor dashboard shows four order counters, a My Services card ("Manage Services"), an Orders Summary (Delivered, Cancelled, Returned, Delivery Failed) and two promos.

| Field | Value |
|---|---|
| Requirement | The vendor dashboard shows four order counters, a My Services card ("Manage Services"), an Orders Summary (Delivered, Cancelled, Returned, Delivery Failed) and two promos. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens the dashboard |
| Enforced at | Client (dashboard layout); counts from the server. |
| Implementation behaviour | Implemented: four counters, *My Services*, two promos; the Orders summary has Delivered, Cancelled and Delivery failed, and no Returned (DF-009-E001). *My Services* shows *Manage Services* when services exist, and when the load fails (DF-006-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A vendor without services sees *Start offering*. |
| Consistency | Same reading as DF-009 for this rule. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-006-E001, DF-009-E001 |
| Rationale | The counter names and the tab set are open under CF-011 and Q-018. Whether Returned ships depends on that decision. |
| Findings | — |

### DR-046 · Manage Services shows Subscribers, Orders, Total Revenue and Requests, a card per service (status, time, package, areas, plans) with Delete and Edit, and "Add Service".

| Field | Value |
|---|---|
| Requirement | Manage Services shows Subscribers, Orders, Total Revenue and Requests, a card per service (status, time, package, areas, plans) with Delete and Edit, and "Add Service". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens Manage Services |
| Enforced at | Client (layout); counts from five server calls. |
| Implementation behaviour | Implemented: five counters. *Subscribers* is the size of the unfiltered subscription list, which holds every status. *Total Revenue* sums each service's revenue from paid statuses (PAYMENT_CONFIRMED, ACTIVE, PAUSED, COMPLETED). *Orders* counts today's cycles. *Requests* counts pending requests. *Payments* counts receipts awaiting review. Service cards list packages, with *Edit*, and *Delete*, which sets a package inactive after confirmation; no endpoint deletes a service (DF-006-E002; DF-004-E010). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A failed count stays empty while the rest renders. |
| Consistency | *Orders* counts cycles, not orders. The *Subscribers* count includes non-subscribers (DF-006-F005). The app's package-status call is documented as never affecting existing subscriptions. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-006-E002 |
| Rationale | The handoff leaves open what happens to active subscriptions when a vendor deletes a service (Q-018). The build answers it for packages only: deactivation leaves existing subscriptions running. |
| Findings | DF-006-F005 |

### DR-047 · A new service request ("Pending Approval") can be accepted or rejected by the vendor, from the list or from its details.

| Field | Value |
|---|---|
| Requirement | A new service request ("Pending Approval") can be accepted or rejected by the vendor, from the list or from its details. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens a new service request awaiting approval |
| Enforced at | Server (row lock, owner, state machine, approval deadline); client (actions shown only while pending). |
| Implementation behaviour | Implemented: both actions on the card and the details. Rejection requires a reason, which is sent to the customer. Acceptance reserves locker legs and starts the payment window. A repeated call returns the current state (DF-006-E007). Acceptance skips the capacity check (DF-001-F003). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | After the approval deadline both actions are refused, and the job expires the request. |
| Consistency | The handoff's product question asks whether a rejection reason is mandatory; the build makes it mandatory, which this review proposes to keep. Whether a receipt can exist before acceptance is CF-004, which does not affect this rule. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-006-E005, DF-006-E007, DF-006-E008 |
| Rationale | The rule is clear, and the linked Q and CF do not change it. |
| Findings | DF-001-F003 |

### DR-048 · A payment request ("Pending Payment approval") shows the payment proof and offers Accept, Reject and Request New Proof.

| Field | Value |
|---|---|
| Requirement | A payment request ("Pending Payment approval") shows the payment proof and offers Accept, Reject and Request New Proof. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens a submitted proof pending review |
| Enforced at | Server (receipt status guard, subscription lock, state machine); client (three actions). |
| Implementation behaviour | Implemented: three actions. *Reject* and *Request New Proof* differ only in the receipt status and the customer's label; both keep the subscription in verification under the original deadline (DF-006-E011). Expiry ignores a receipt awaiting review (DF-001-F001). The queue keeps receipts of subscriptions no longer in verification (DF-006-F002). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | An administrator can extend the deadline through the API (DF-006-E012). |
| Consistency | The order flow pauses expiry while a receipt awaits review; this flow does not (DF-006-E012). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-006-E010, DF-006-E011, DF-006-E012 |
| Rationale | Q-003 (branch) decides whether *Reject* and *Request New Proof* differ and what follows each. |
| Findings | DF-001-F001, DF-006-F002 |

### DR-049 · The vendor has a "Cancel Requests" tab. The only card drawn has status "Canceled" and no actions.

| Field | Value |
|---|---|
| Requirement | The vendor has a "Cancel Requests" tab. The only card drawn has status "Canceled" and no actions. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens Cancel Requests |
| Enforced at | Client (tab, read-only cards); server (customer cancellation without vendor approval). |
| Implementation behaviour | Implemented: the tab lists cancelled subscriptions with no action, and the details show the customer's reason. Customer cancellation is immediate. A refund record is opened only when an administrator cancels after payment (DF-006-E019). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Matches the drawn card. The tab name suggests requests that await a decision; none exist (CF-003). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-006-E004, DF-006-E019 |
| Rationale | Q-008 and CF-003 decide who approves a cancellation and who decides and records a refund. |
| Findings | — |

### DR-050 · Service orders are listed per day with customer, plan and amount. An order's details show customer, delivery locker (with ID and status) and time slot.

| Field | Value |
|---|---|
| Requirement | Service orders are listed per day with customer, plan and amount. An order's details show customer, delivery locker (with ID and status) and time slot. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor views service orders for the day |
| Enforced at | Server (today's plan per cycle); client (cards grouped by slot). |
| Implementation behaviour | Implemented: per day, with a date switcher. Each card shows customer, package, add-ons, leg, locker location and code, slot and status. There is no amount, and the list is grouped by slot. The vendor can mark cycles delivered, collected, returned or failed, and open the locker on the day (DF-006-E014). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A captain holding the leg blocks the vendor's completion and locker opening. |
| Consistency | Partial: no amount; details inline. Marking delivered needs no door-opening record (the DF-012-F006 pattern). A failed cycle is not notified (DF-006-F003). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-006-E014, DF-006-E015 |
| Rationale | The handoff leaves open whether the vendor may mark a scheduled service order delivered. Plan grouping waits for CF-001. |
| Findings | DF-006-F003 |

### DR-051 · Subscribers are listed with filters All / Active / Paused / Canceled and a search by customer name.

| Field | Value |
|---|---|
| Requirement | Subscribers are listed with filters All / Active / Paused / Canceled and a search by customer name. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens the subscriber list |
| Enforced at | Server (status filter); client (filter chips; name search on the device). |
| Implementation behaviour | Implemented: the four drawn filters plus *Payment confirmed* and *Completed*, and a name search (DF-006-E016). *All* returns every status (DF-006-F005). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent, apart from what *All* contains. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-006-E016 |
| Rationale | Q-009 governs pause rules, not whether pause exists (pause is designed on the customer side), so the filter set stands. |
| Findings | DF-006-F005 |

### DR-054 · Per the vendor help text, managing a service covers editing it, managing packages, changing its availability status, reviewing requests and payments, following active orders, and following pause, resume and cancel requests.

| Field | Value |
|---|---|
| Requirement | Per the vendor help text, managing a service covers editing it, managing packages, changing its availability status, reviewing requests and payments, following active orders, and following pause, resume and cancel requests. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor; when Vendor reads the service-management instructions |
| Enforced at | Help text: none (UI-152 absent). Capabilities: client and server. |
| Implementation behaviour | Implemented: editing a service and its packages (DF-004), package status, review of requests and receipts, today's operations, and read-only cancellations. The service update request accepts a status field; whether the app exposes it is DF-004 scope. Pause and resume are customer actions; the vendor sees them only as the *Paused* filter (DF-006-E016). The help text itself is absent (DF-006-E021). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Partly consistent in capability. The help is missing (DF-006-F006). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-006-E016, DF-006-E021 |
| Rationale | The handoff leaves open where a vendor changes availability or manages pause and resume requests (Q-018, Q-022). |
| Findings | DF-006-F006 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The vendor's confirmation of a bank transfer is the only payment check for subscriptions. A late review lets a paid request expire, and no refund is recorded. The vendor is told the customer did not pay. Refunds after cancellation are left to the store, with no record unless an administrator cancels. Customers' phone numbers stay available to every store they ever asked. Receipts go to the account in the service's bank details. A change to those details takes effect at once ([SYS-F007](../SHARED_FINDINGS.md#sys-f007--changes-to-a-vendors-payout-account-take-effect-for-customers-at-once-with-no-verification-audit-trail-or-notice); [VENDOR_BANKING.md](../VENDOR_BANKING.md)), so a request may be paid to an account the vendor no longer uses (Unverified impact). | DF-006-E012, DF-006-E017, DF-006-E019 | DF-001-F001, DF-006-F001 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The build settles several open decisions on its own: *Reject* equals *Request New Proof* (Q-003); cancellation is immediate and the vendor only sees it (Q-008, CF-003); failed deliveries are lost (Q-009); acceptance ignores capacity, although Q-010's drafted answer consumes capacity at acceptance. The vendor help is absent. | DF-006-E008, DF-006-E011, DF-006-E015, DF-006-E019, DF-006-E021 | DF-001-F003, DF-006-F003, DF-006-F006, DF-006-R04 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The inbox is clear: tabs, countdowns, a conflicts dialog and reason sheets. Gaps: no confirmation before confirming a payment; the receipt push opens a screen without the receipt; accepted requests that await payment are invisible; the subscriber count and *All* mix in rejected and expired requests. | DF-006-E010, DF-006-E013, DF-006-E016 | DF-006-F004, DF-006-F005, DF-006-R01, DF-006-R02 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strong points. Every vendor endpoint takes the user from the signed-in token (the `X-User-Id` header the app sends is ignored) and checks ownership through the vendor's stores. No [SYS-F013](../SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) instance and no DF-021-F003 pattern was found. [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts) is contained, because each handler requires a store owner. Decisions take a pessimistic row lock with idempotent state guards, so [SYS-F015](../SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised) does not apply. Pushes go through an outbox. Weak points: expiry ignores the receipt state; the queue and *Reject* ignore the subscription status; acceptance skips capacity; store status is not checked (DF-004-F001 root cause); the receipt URL is not validated (DF-008-F002 pattern; [SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory)); the ownership check relies on the `providers` table ([SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration)). | DF-006-E008, DF-006-E011, DF-006-E012, DF-006-E018 | DF-001-F001, DF-006-F002, DF-001-F003 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The admin APIs exist, but no CMS page uses them ([SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis)): SLA counters, deadline extension, force-expire, force-cancel, refund cases, service suspension and incidents. No review deadline or queue exists for subscription receipts. Support can rescue a request only by extending its deadline through the API before it expires. | DF-006-E012, DF-006-E020 | DF-006-R03 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Tie the payment window to receipt events, give the vendor a review deadline and add an operations queue (Q-003 D6-B). Show vendor and customer the deliveries remaining, including failed and paused ones (Q-009). | DF-006-E011, DF-006-E015 | DF-006-R04 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry, so runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-006). No DF-006 screen was reached. |
| Entry point | Vendor dashboard → *My Services* → *Manage Services* (DS-047). Requests, receipts, operations and subscribers open from its counters. Pushes open the request details or today's operations. |
| Evidence still needed | An approved non-production backend. A fictional vendor with an approved store and a published breakfast and dry-clean service. A fictional customer with requests in each status (pending, accepted, receipt under review, cancelled, rejected, expired) and an active subscription. A short payment window in the test configuration, to observe expiry during review. A test locker or locker simulator. English and Arabic. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-047 | Figma | Unverified: Figma unavailable (D06); nodes Design 4197:317 (UI-028), Design 4223:589 and 4270:2368 (UI-039), Design 5448:1098 (UI-152) kept | — | — | — | — |
| DS-047 | Flutter | [`_buildManageCard` my_services_card.dart:73-80](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/my_services_card.dart#L73-L80) | `_buildManageCard` | 73-80 | *Manage Services* opens the services entry screen | DF-006-E001 |
| DS-047 | Flutter | [`_hasServices` my_services_card.dart:27-29](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/my_services_card.dart#L27-L29) | `_hasServices` | 27-29 | A failed load still shows the entry | DF-006-E001 |
| DS-047 | Flutter | [`vendorServicesEntryScreen` app_router.dart:1063-1071](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1063-L1071) | `vendorServicesEntryScreen` | 1063-1071 | Route to Manage Services | DF-006-E001 |
| DS-047 | Flutter | [`_onLoad` vendor_services_entry_bloc.dart:62-149](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/bloc/vendor_services_entry_bloc.dart#L62-L149) | `_onLoad` | 62-149 | Five parallel loads; failed counts left empty | DF-006-E002 |
| DS-047 | Flutter | [`totalRevenue` vendor_services_entry_bloc.dart:94-106](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/bloc/vendor_services_entry_bloc.dart#L94-L106) | `totalRevenue` | 94-106 | Revenue summed from each service | DF-006-E002 |
| DS-047 | Flutter | [`_StatCard` vendor_services_entry_screen.dart:160-250](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/vendor_services_entry_screen.dart#L160-L250) | `_StatCard` | 160-250 | Five counters and their destinations | DF-006-E002 |
| DS-047 | Flutter | [`_confirmPackageDelete` vendor_services_entry_screen.dart:384-430](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/vendor_services_entry_screen.dart#L384-L430) | `_confirmPackageDelete` | 384-430 | *Delete* sets a package inactive after confirmation | DF-006-E002 |
| DS-047 | Backend | [`totalRevenue` SubscriptionServiceMappers.kt:355-363](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L355-L363) | `totalRevenue` | 355-363 | Revenue from paid statuses | DF-006-E002 |
| DS-047 | Flutter | [`FeatureHelpTopic` feature_help_button.dart:8-58](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/feature_help_button.dart#L8-L58) | `FeatureHelpTopic` | 8-58 | Help topics are customer-only; no vendor help (search) | DF-006-E021 |
| DS-048 | Figma | Unverified: Figma unavailable (D06); nodes Design 4223:589 and 4270:2368 (UI-039), Design 3782:520 (UI-029) kept | — | — | — | — |
| DS-048 | Flutter | [`vendorServiceApplyScreen` vendor_services_entry_screen.dart:44-54](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/vendor_services_entry_screen.dart#L44-L54) | `vendorServiceApplyScreen` | 44-54 | *Add Service* opens the chooser | DF-006-E002 |
| DS-048 | Flutter | [`DRY_CLEANING` vendor_service_apply_screen.dart:130-157](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L130-L157) | `DRY_CLEANING` | 130-157 | Breakfast (with *Popular*) and dry-clean cards | DF-006-E003 |
| DS-048 | Flutter | [`_openSetup` vendor_service_apply_screen.dart:60-66](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L60-L66) | `_openSetup` | 60-66 | Opens the chosen setup | DF-006-E003 |
| DS-049 | Figma | Unverified: Figma unavailable (D06); nodes Design 4223:589 and 4270:2368 (UI-039), Design 4230:321 (UI-040), Design 5448:1098 (UI-152) kept | — | — | — | — |
| DS-049 | Flutter | [`vendorSubscriptionRequestsScreen` app_router.dart:1149-1171](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1149-L1171) | `vendorSubscriptionRequestsScreen` | 1149-1171 | Request list with request and receipt blocs | DF-006-E004 |
| DS-049 | Flutter | [`kVendorRequestStatusTabs` vendor_requests_state.dart:3-11](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/bloc/vendor_requests_state.dart#L3-L11) | `kVendorRequestStatusTabs` | 3-11 | Five status tabs | DF-006-E004 |
| DS-049 | Flutter | [`_tabLabelKeys` vendor_requests_screen.dart:22-28](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart#L22-L28) | `_tabLabelKeys` | 22-28 | Tab labels; PAYMENT_REQUIRED is *Payment Requests* | DF-006-E004 |
| DS-049 | Flutter | [`serviceDurationLabel` request_card.dart:176-180](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/widgets/request_card.dart#L176-L180) | `serviceDurationLabel` | 176-180 | Card plan label | DF-006-E004 |
| DS-049 | Flutter | [`serviceDurationLabel` service_ui_helpers.dart:103-122](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/service_ui_helpers.dart#L103-L122) | `serviceDurationLabel` | 103-122 | Stored duration names (CF-001) | DF-006-E004 |
| DS-049 | API | [`getVendorSubscriptionRequests` alababee_api.dart:1535-1546](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1535-L1546) | `getVendorSubscriptionRequests` | 1535-1546 | List and detail calls; `X-User-Id` header sent, ignored by the server | DF-006-E004, DF-006-E018 |
| DS-049 | Backend | [`listRequests` VendorSubscriptionRequestController.kt:51-57](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionRequestController.kt#L51-L57) | `listRequests` | 51-57 | List endpoint | DF-006-E006 |
| DS-049 | Backend | [`listRequests` VendorDecisionService.kt:60-72](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L60-L72) | `listRequests` | 60-72 | Active-store services; pending by default | DF-006-E006 |
| DS-049 | Backend | [`toListItem` VendorDecisionService.kt:299-325](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L299-L325) | `toListItem` | 299-325 | Full and masked phone in every list item | DF-006-E006, DF-006-E017 |
| DS-050 | Figma | Unverified: Figma unavailable (D06); nodes Design 4230:321 (UI-040), Design 4239:627 (UI-041) kept | — | — | — | — |
| DS-050 | Flutter | [`vendorSubscriptionRequestDetailScreen` app_router.dart:1173-1186](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1173-L1186) | `vendorSubscriptionRequestDetailScreen` | 1173-1186 | Details route | DF-006-E005 |
| DS-050 | Flutter | [`isPending` vendor_request_detail_screen.dart:112-140](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart#L112-L140) | `isPending` | 112-140 | Pending flag and approval countdown | DF-006-E005 |
| DS-050 | Flutter | [`customerContactPhone` vendor_request_detail_screen.dart:169-174](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart#L169-L174) | `customerContactPhone` | 169-174 | Phone row | DF-006-E005, DF-006-E017 |
| DS-050 | Backend | [`requestDetail` VendorSubscriptionRequestController.kt:59-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionRequestController.kt#L59-L65) | `requestDetail` | 59-65 | Details endpoint | DF-006-E006 |
| DS-050 | Backend | [`requestDetail` VendorDecisionService.kt:74-143](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L74-L143) | `requestDetail` | 74-143 | Full phone in any status; schedule dry run | DF-006-E006, DF-006-E017 |
| DS-051 | Figma | Unverified: Figma unavailable (D06); node Design 4239:627 (UI-041) kept | — | — | — | — |
| DS-051 | Flutter | [`onAccept` request_card.dart:207-264](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/widgets/request_card.dart#L207-L264) | `onAccept` | 207-264 | Inline *Accept* and *Reject* while pending | DF-006-E004 |
| DS-051 | Flutter | [`isPending` vendor_request_detail_screen.dart:365-370](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart#L365-L370) | `isPending` | 365-370 | Details actions only while pending | DF-006-E005 |
| DS-051 | Flutter | [`_onAccept` vendor_requests_bloc.dart:101-163](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/bloc/vendor_requests_bloc.dart#L101-L163) | `_onAccept` | 101-163 | Idempotency key; conflicts dialog | DF-006-E007 |
| DS-051 | Flutter | [`_onReject` vendor_requests_bloc.dart:165-223](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/bloc/vendor_requests_bloc.dart#L165-L223) | `_onReject` | 165-223 | Reason required | DF-006-E007 |
| DS-051 | Backend | [`accept` VendorSubscriptionRequestController.kt:67-77](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionRequestController.kt#L67-L77) | `accept` | 67-77 | Documents 409 CAPACITY_FULL | DF-006-E007, DF-006-E008 |
| DS-051 | Backend | [`accept` VendorDecisionService.kt:149-198](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L149-L198) | `accept` | 149-198 | Lock, owner, status, deadline, cycles, reservations, payment deadline, push; no capacity check | DF-006-E007, DF-006-E008 |
| DS-051 | Backend | [`reject` VendorDecisionService.kt:200-233](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L200-L233) | `reject` | 200-233 | Reason required; REJECTED; push with reason | DF-006-E007 |
| DS-051 | Backend | [`allowed` SubscriptionStateMachine.kt:12-47](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionStateMachine.kt#L12-L47) | `allowed` | 12-47 | Subscription transitions; terminal states | DF-006-E007 |
| DS-051 | Backend | [`checkCycleAvailability` SubscriptionValidationService.kt:281-330](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L281-L330) | `checkCycleAvailability` | 281-330 | Capacity check declared for acceptance; not called by it | DF-006-E008 |
| DS-051 | Backend | [`SoldOutEvaluator` SoldOutEvaluator.kt:15-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SoldOutEvaluator.kt#L15-L26) | `SoldOutEvaluator` | 15-26 | Declares an authoritative re-check inside acceptance | DF-006-E008 |
| DS-051 | Backend | [`countOccupied` SubscriptionRepositories.kt:290-303](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/SubscriptionRepositories.kt#L290-L303) | `countOccupied` | 290-303 | Occupancy excludes pending requests | DF-006-E008 |
| DS-051 | Backend | [`ensureReservations` CycleReservationOrchestrator.kt:44-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L44-L106) | `ensureReservations` | 44-106 | Checks locker availability only | DF-006-E008 |
| DS-051 | Backend | [`expireApprovals` SubscriptionServiceScheduledJobs.kt:64-77](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L64-L77) | `expireApprovals` | 64-77 | Approval timeout: EXPIRED with notice | DF-006-E009 |
| DS-051 | Backend | [`remindVendorsExpiring` SubscriptionServiceScheduledJobs.kt:79-89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L79-L89) | `remindVendorsExpiring` | 79-89 | Vendor reminder before the approval deadline | DF-006-E009 |
| DS-051 | Backend | [`paymentUploadSlaHours` SubscriptionServiceConfiguration.kt:18-31](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionServiceConfiguration.kt#L18-L31) | `paymentUploadSlaHours` | 18-31 | Default windows, reminder lead and retries | DF-006-E009 |
| DS-051 | DB | [`payment_upload_sla_hours` V82__subscription_services_config_and_outbox.sql:6-7](../../local/source/3lababee-new/src/main/resources/db/migration/V82__subscription_services_config_and_outbox.sql#L6-L7) | `payment_upload_sla_hours` | 6-7 | 24-hour defaults | DF-006-E009 |
| DS-052 | Figma | Unverified: Figma unavailable (D06); nodes Design 4230:321 (UI-040), Design 4230:552 (UI-042) kept | — | — | — | — |
| DS-052 | Flutter | [`_PaymentReviewsTab` vendor_requests_screen.dart:100-116](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart#L100-L116) | `_PaymentReviewsTab` | 100-116 | The tab shows receipts only, not accepted requests | DF-006-E010 |
| DS-052 | Backend | [`paymentReviews` VendorSubscriptionRequestController.kt:91-96](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionRequestController.kt#L91-L96) | `paymentReviews` | 91-96 | Receipt queue endpoint | DF-006-E011 |
| DS-052 | Backend | [`pendingReviews` PaymentProofService.kt:112-136](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L112-L136) | `pendingReviews` | 112-136 | Queue items with phone, image URL and deadline | DF-006-E011 |
| DS-052 | Backend | [`findPendingReviewsForVendorServices` SubscriptionRepositories.kt:230-243](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/SubscriptionRepositories.kt#L230-L243) | `findPendingReviewsForVendorServices` | 230-243 | Filters receipt status only | DF-006-E011 |
| DS-053 | Figma | Unverified: Figma unavailable (D06); nodes Design 4230:552 (UI-042), Design 4239:996 (UI-043) kept | — | — | — | — |
| DS-053 | Flutter | [`Image.network` payment_review_card.dart:149-178](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/widgets/payment_review_card.dart#L149-L178) | `Image.network` | 149-178 | Thumbnail from the stored URL | DF-006-E010 |
| DS-053 | Flutter | [`vendorPaymentReviewDetailScreen` app_router.dart:1198-1217](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1198-L1217) | `vendorPaymentReviewDetailScreen` | 1198-1217 | Reloads the queue; picks the receipt | DF-006-E010 |
| DS-053 | Flutter | [`Image.network` vendor_payment_review_detail_screen.dart:81-103](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_review_detail_screen.dart#L81-L103) | `Image.network` | 81-103 | Zoomable receipt | DF-006-E010 |
| DS-053 | Flutter | [`DeadlineCountdown` vendor_payment_review_detail_screen.dart:145-155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_review_detail_screen.dart#L145-L155) | `DeadlineCountdown` | 145-155 | Payment deadline countdown | DF-006-E010 |
| DS-053 | Flutter | [`vendorSubscriptionRequestDetailScreen` notification_navigation.dart:233-243](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L233-L243) | `vendorSubscriptionRequestDetailScreen` | 233-243 | The receipt push opens the request details | DF-006-E013 |
| DS-053 | Backend | [`VENDOR_SUBSCRIPTION_PAYMENT_EXPIRED` AppPushEventType.kt:124-165](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L124-L165) | `VENDOR_SUBSCRIPTION_PAYMENT_EXPIRED` | 124-165 | Subscription push catalogue and routes | DF-006-E013 |
| DS-054 | Figma | Unverified: Figma unavailable (D06); node Design 4239:996 (UI-043) kept | — | — | — | — |
| DS-054 | Flutter | [`ConfirmVendorPaymentProofEvent` vendor_requests_screen.dart:404-430](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart#L404-L430) | `ConfirmVendorPaymentProofEvent` | 404-430 | Inline *Accept* confirms at once; inline *Reject* uses INVALID_PROOF | DF-006-E010 |
| DS-054 | Flutter | [`ConfirmVendorPaymentProofEvent` vendor_payment_review_detail_screen.dart:169-211](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_review_detail_screen.dart#L169-L211) | `ConfirmVendorPaymentProofEvent` | 169-211 | Three actions on the details | DF-006-E010 |
| DS-054 | Flutter | [`_confirmRequestNewProof` vendor_payment_review_detail_screen.dart:256-310](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_review_detail_screen.dart#L256-L310) | `_confirmRequestNewProof` | 256-310 | New-proof dialog | DF-006-E010 |
| DS-054 | Flutter | [`_showRejectSheet` vendor_payment_review_detail_screen.dart:312-330](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_review_detail_screen.dart#L312-L330) | `_showRejectSheet` | 312-330 | Reject sheet with two reasons | DF-006-E010 |
| DS-054 | Flutter | [`buildWhen` vendor_payment_review_detail_screen.dart:35-67](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_review_detail_screen.dart#L35-L67) | `buildWhen` | 35-67 | Activation failure shown; load error not rebuilt | DF-006-E010 |
| DS-054 | Flutter | [`_onConfirm` vendor_payment_review_bloc.dart:56-105](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/bloc/vendor_payment_review_bloc.dart#L56-L105) | `_onConfirm` | 56-105 | Acts only on a loaded queue | DF-006-E010 |
| DS-054 | Flutter | [`isRejectedProofStatus` subscription_status_helpers.dart:310-324](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_status_helpers.dart#L310-L324) | `isRejectedProofStatus` | 310-324 | Customer side: new upload offered for all three outcomes | DF-006-E011 |
| DS-054 | API | [`confirmVendorPaymentProof` alababee_api.dart:1569-1575](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1569-L1575) | `confirmVendorPaymentProof` | 1569-1575 | `Idempotency-Key` header sent | DF-006-E010, DF-006-E018 |
| DS-054 | Backend | [`confirmProof` VendorSubscriptionRequestController.kt:98-124](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionRequestController.kt#L98-L124) | `confirmProof` | 98-124 | Confirm, then activation | DF-006-E011 |
| DS-054 | Backend | [`rejectProof` VendorSubscriptionRequestController.kt:126-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionRequestController.kt#L126-L135) | `rejectProof` | 126-135 | One endpoint for both reject outcomes | DF-006-E011 |
| DS-054 | Backend | [`confirm` PaymentProofService.kt:143-172](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L143-L172) | `confirm` | 143-172 | Receipt guard; PAYMENT_CONFIRMED; push | DF-006-E011 |
| DS-054 | Backend | [`reject` PaymentProofService.kt:174-218](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L174-L218) | `reject` | 174-218 | No subscription status check; deadline unchanged; push | DF-006-E011, DF-006-E012 |
| DS-054 | Backend | [`PaymentProofRejectReason` SubscriptionEnums.kt:77-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L77-L120) | `PaymentProofRejectReason` | 77-120 | Three reasons map to three receipt statuses | DF-006-E011 |
| DS-054 | Backend | [`upload` PaymentProofService.kt:46-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L46-L106) | `upload` | 46-106 | Customer re-upload; any non-blank URL; same-URL guard only | DF-006-E011 |
| DS-054 | Backend | [`expirePayments` SubscriptionServiceScheduledJobs.kt:91-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L91-L104) | `expirePayments` | 91-104 | Selects PAYMENT_REQUIRED and PAYMENT_VERIFICATION past the deadline | DF-006-E012 |
| DS-054 | Backend | [`expireOne` SubscriptionJobWorkers.kt:35-64](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionJobWorkers.kt#L35-L64) | `expireOne` | 35-64 | Expires with no receipt check; releases cycles; notifies both | DF-006-E012 |
| DS-054 | Backend | [`expirePaymentOne` DeliveryFlowScheduledJobs.kt:106-115](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt#L106-L115) | `expirePaymentOne` | 106-115 | Order flow: a receipt under review pauses expiry | DF-006-E012 |
| DS-054 | Backend | [`applyExtendDeadline` SubscriptionAdminActionService.kt:261-299](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminActionService.kt#L261-L299) | `applyExtendDeadline` | 261-299 | Administrator-only deadline extension | DF-006-E012 |
| DS-054 | DB | [`payment_deadline_at` V81__service_subscriptions.sql:5-41](../../local/source/3lababee-new/src/main/resources/db/migration/V81__service_subscriptions.sql#L5-L41) | `payment_deadline_at` | 5-41 | Deadline set at acceptance | DF-006-E012 |
| DS-054 | DB | [`subscription_payment_proofs` V81__service_subscriptions.sql:61-71](../../local/source/3lababee-new/src/main/resources/db/migration/V81__service_subscriptions.sql#L61-L71) | `subscription_payment_proofs` | 61-71 | Append-only receipts table | DF-006-E011 |
| DS-055 | Figma | Unverified: Figma unavailable (D06); nodes Design 4230:321 (UI-040), Design 4339:380 (UI-044) kept | — | — | — | — |
| DS-055 | Flutter | [`_reasonBanners` vendor_request_detail_screen.dart:405-416](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart#L405-L416) | `_reasonBanners` | 405-416 | Cancellation and rejection reasons | DF-006-E019 |
| DS-055 | Backend | [`cancel` SubscriptionRequestService.kt:190-247](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L190-L247) | `cancel` | 190-247 | Immediate customer cancellation; no refund record | DF-006-E019 |
| DS-055 | Backend | [`applyForceCancel` SubscriptionAdminActionService.kt:169-228](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminActionService.kt#L169-L228) | `applyForceCancel` | 169-228 | Administrator cancellation opens a refund record after payment | DF-006-E019 |
| DS-055 | Backend | [`openedBy` AdminCases.kt:24-52](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/AdminCases.kt#L24-L52) | `openedBy` | 24-52 | Refund record entity | DF-006-E019 |
| DS-055 | Backend | [`openRefundCase` SubscriptionAdminOpsService.kt:380-422](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminOpsService.kt#L380-L422) | `openRefundCase` | 380-422 | Refund records via admin API only | DF-006-E019 |
| DS-056 | Figma | Unverified: Figma unavailable (D06); nodes Design 4223:589 and 4270:2368 (UI-039), Design 4227:321 and 4270:2373 (UI-045) kept | — | — | — | — |
| DS-056 | Flutter | [`vendorOperationsTodayScreen` app_router.dart:1219-1227](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1219-L1227) | `vendorOperationsTodayScreen` | 1219-1227 | Operations route | DF-006-E014 |
| DS-056 | Flutter | [`cyclesBySlot` vendor_operations_today_screen.dart:150-190](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/vendor_operations_today_screen.dart#L150-L190) | `cyclesBySlot` | 150-190 | Grouped by slot | DF-006-E014 |
| DS-056 | Flutter | [`_DateSwitcher` vendor_operations_today_screen.dart:267-318](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/vendor_operations_today_screen.dart#L267-L318) | `_DateSwitcher` | 267-318 | Date switcher | DF-006-E014 |
| DS-056 | Flutter | [`no_internet_connection` vendor_operations_today_screen.dart:133-146](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/vendor_operations_today_screen.dart#L133-L146) | `no_internet_connection` | 133-146 | Offline or error with *Retry* | DF-006-E014 |
| DS-056 | Backend | [`todayPlan` VendorSubscriptionOperationsController.kt:40-46](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionOperationsController.kt#L40-L46) | `todayPlan` | 40-46 | Plan endpoint | DF-006-E014 |
| DS-056 | Backend | [`todayPlan` VendorOperationsService.kt:76-139](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L76-L139) | `todayPlan` | 76-139 | Cycles of the day | DF-006-E014 |
| DS-056 | Backend | [`toPlanItem` VendorOperationsService.kt:449-508](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L449-L508) | `toPlanItem` | 449-508 | Fields; full phone; no amount | DF-006-E014, DF-006-E017 |
| DS-056 | Backend | [`pushDailyActionPlans` SubscriptionServiceScheduledJobs.kt:150-167](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L150-L167) | `pushDailyActionPlans` | 150-167 | Morning push | DF-006-E014 |
| DS-057 | Figma | Unverified: Figma unavailable (D06); nodes Design 4227:321 and 4270:2373 (UI-045), Design 4239:1212 (UI-046) kept | — | — | — | — |
| DS-057 | Flutter | [`_primaryAction` operation_cycle_card.dart:100-120](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart#L100-L120) | `_primaryAction` | 100-120 | *Mark delivered*, *Collected*, *Returned* | DF-006-E014 |
| DS-057 | Flutter | [`_contactPhone` operation_cycle_card.dart:84-90](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart#L84-L90) | `_contactPhone` | 84-90 | Full phone preferred | DF-006-E017 |
| DS-057 | Flutter | [`_promptProblem` operation_cycle_card.dart:558-591](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart#L558-L591) | `_promptProblem` | 558-591 | *Report problem* sets FAILED with a reason | DF-006-E015 |
| DS-057 | Backend | [`updateCycleStatus` VendorSubscriptionOperationsController.kt:48-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionOperationsController.kt#L48-L60) | `updateCycleStatus` | 48-60 | Status endpoint | DF-006-E014 |
| DS-057 | Backend | [`updateCycleStatus` VendorOperationsService.kt:145-171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L145-L171) | `updateCycleStatus` | 145-171 | Owner; reason for FAILED; captain guard | DF-006-E014 |
| DS-057 | Backend | [`applyCycleTransition` VendorOperationsService.kt:202-260](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L202-L260) | `applyCycleTransition` | 202-260 | DELIVERED notifies; FAILED releases, no notice | DF-006-E014, DF-006-E015 |
| DS-057 | Backend | [`CycleStateMachine` SubscriptionStateMachine.kt:68-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionStateMachine.kt#L68-L104) | `CycleStateMachine` | 68-104 | Cycle transitions; FAILED from any live status | DF-006-E014 |
| DS-057 | Backend | [`unlock` VendorSubscriptionOperationsController.kt:86-100](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionOperationsController.kt#L86-L100) | `unlock` | 86-100 | Locker opening endpoint | DF-006-E014 |
| DS-057 | Backend | [`unlockForCycle` VendorOperationsService.kt:272-425](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L272-L425) | `unlockForCycle` | 272-425 | Owner, leg, day and captain guards | DF-006-E014 |
| DS-057 | External | [`openLocker` VendorOperationsService.kt:383-398](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L383-L398) | `openLocker` | 383-398 | Locker service call (not exercised) | DF-006-E014 |
| DS-057 | Backend | [`releaseCycles` CycleReservationOrchestrator.kt:113-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L113-L121) | `releaseCycles` | 113-121 | Releases scheduled cycles only | DF-006-E015 |
| DS-057 | Backend | [`completeIfEnded` SubscriptionLifecycleService.kt:214-238](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L214-L238) | `completeIfEnded` | 214-238 | Failed cycles do not delay completion | DF-006-E015 |
| DS-057 | Backend | [`completeEnded` SubscriptionServiceScheduledJobs.kt:139-148](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L139-L148) | `completeEnded` | 139-148 | Nightly completion job | DF-006-E015 |
| DS-058 | Figma | Unverified: Figma unavailable (D06); nodes Design 4223:589 and 4270:2368 (UI-039), Design 4312:1283 (UI-047), Design 5448:1098 (UI-152) kept | — | — | — | — |
| DS-058 | Flutter | [`vendorSubscriptionsScreen` app_router.dart:1229-1237](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1229-L1237) | `vendorSubscriptionsScreen` | 1229-1237 | Subscribers route | DF-006-E016 |
| DS-058 | Flutter | [`_filters` vendor_subscriptions_screen.dart:32-40](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/subscriptions/vendor_subscriptions_screen.dart#L32-L40) | `_filters` | 32-40 | Six filters | DF-006-E016 |
| DS-058 | Flutter | [`customerName` vendor_subscriptions_screen.dart:200-212](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/subscriptions/vendor_subscriptions_screen.dart#L200-L212) | `customerName` | 200-212 | Name search on the device | DF-006-E016 |
| DS-058 | Flutter | [`_onLoad` vendor_subscriptions_bloc.dart:31-51](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/subscriptions/bloc/vendor_subscriptions_bloc.dart#L31-L51) | `_onLoad` | 31-51 | Load per filter | DF-006-E016 |
| DS-058 | Flutter | [`subscriptionsCount` vendor_services_entry_bloc.dart:144-147](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/bloc/vendor_services_entry_bloc.dart#L144-L147) | `subscriptionsCount` | 144-147 | Count of the unfiltered list | DF-006-E002, DF-006-E016 |
| DS-058 | Backend | [`subscriptions` VendorSubscriptionRequestController.kt:154-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionRequestController.kt#L154-L176) | `subscriptions` | 154-176 | All statuses without a filter; contact always included | DF-006-E016, DF-006-E017 |
| DS-058 | Backend | [`subscriptionDetail` VendorSubscriptionRequestController.kt:178-197](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionRequestController.kt#L178-L197) | `subscriptionDetail` | 178-197 | Details with full phone (ticket cited in code) | DF-006-E016, DF-006-E017 |
| DS-058 | Backend | [`toSummary` SubscriptionServiceMappers.kt:415-470](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L415-L470) | `toSummary` | 415-470 | Summary with full phone | DF-006-E016, DF-006-E017 |
| DS-058 | Backend | [`customerRef` SubscriptionServiceMappers.kt:223-230](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L223-L230) | `customerRef` | 223-230 | Name, masked and full phone | DF-006-E017 |
| All | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:13-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L13-L38) | `resolveArgument` | 13-38 | User taken from the signed-in token | DF-006-E018 |
| All | Backend | [`ownedServiceIds` VendorAccessSupport.kt:52-56](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorAccessSupport.kt#L52-L56) | `ownedServiceIds` | 52-56 | Authorization across every owned store | DF-006-E018 |
| All | Backend | [`activeStoreServiceIds` VendorAccessSupport.kt:59-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorAccessSupport.kt#L59-L66) | `activeStoreServiceIds` | 59-66 | Lists scoped to the active store | DF-006-E018 |
| All | Backend | [`ownedRows` ProviderOwnershipOperations.kt:76-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderOwnershipOperations.kt#L76-L80) | `ownedRows` | 76-80 | No store status filter | DF-006-E018 |
| All | Backend | [`assertVendorOwns` VendorDecisionService.kt:343-356](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L343-L356) | `assertVendorOwns` | 343-356 | Ownership of a subscription | DF-006-E018 |
| All | Backend | [`loadForReview` PaymentProofService.kt:220-234](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L220-L234) | `loadForReview` | 220-234 | Row lock and ownership for receipts | DF-006-E018 |
| All | Backend | [`assertVendorOwns` VendorOperationsService.kt:540-545](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L540-L545) | `assertVendorOwns` | 540-545 | Ownership of a cycle | DF-006-E018 |
| All | Backend | [`findByIdForUpdate` SubscriptionRepositories.kt:29-35](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/SubscriptionRepositories.kt#L29-L35) | `findByIdForUpdate` | 29-35 | Pessimistic lock on the subscription | DF-006-E018 |
| All | Backend | [`findByIdForUpdate` SubscriptionRepositories.kt:249-252](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/SubscriptionRepositories.kt#L249-L252) | `findByIdForUpdate` | 249-252 | Cycle lock (admin and some vendor paths) | DF-006-E018 |
| All | Backend | [`deliver` SubscriptionPushDispatcher.kt:36-69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/notifications/SubscriptionPushDispatcher.kt#L36-L69) | `deliver` | 36-69 | Push through the outbox | DF-006-E013 |
| — | Backend | [`suspendService` SubscriptionAdminOpsService.kt:312-330](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminOpsService.kt#L312-L330) | `suspendService` | 312-330 | Administrator suspension: "stop NEW sales/requests" | DF-006-E020 |
| All | CMS | [`Subscriptions` Sidebar.tsx:110-114](../../local/source/3lababee-cms-portal-only/src/presentation/components/Sidebar.tsx#L110-L114) | `Subscriptions` | 110-114 | Only locker and user subscription pages; no subscription-services page (search) | DF-006-E020 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Services list fails to load on the dashboard | DS-047 | Offline | Source-derived | Not designed | *Manage Services* stays visible. | Partially Collected | DF-006-E001 | — |
| NS-2 One of the five Manage Services loads fails | DS-047 | Offline | Source-derived | Not designed | That counter stays empty; the rest renders; pull to refresh retries. | Partially Collected | DF-006-E002 | — |
| NS-3 Vendor never answers a request | DS-051 | Timeout | Source-derived | Not designed (Q-003 asks for deadlines on receipts only) | Reminder 4 hours before the deadline; EXPIRED after 24 hours; customer notified (defaults). | Partially Collected | DF-006-E009 | — |
| NS-4 Accept after the approval deadline | DS-051 | Timeout | Source-derived | Refused | Refused with "The approval window for this request has passed". | Partially Collected | DF-006-E007 | — |
| NS-5 Accept tapped twice, or on two devices | DS-051 | Concurrency | Source-derived | One acceptance | Row lock and state guard; a repeat returns the current state. | Partially Collected | DF-006-E007, DF-006-E018 | — |
| NS-6 Locker slot taken at acceptance | DS-051 | Hardware | Source-derived | Not designed | 409 with the conflicting dates in a dialog; nothing is saved. | Partially Collected | DF-006-E007, DF-006-E008 | — |
| NS-7 Slot capacity already used by accepted subscriptions | DS-051 | Capacity | Source-derived | Implemented (declared in the code): refused with CAPACITY_FULL | Accepted; no capacity check. | Verified | DF-006-E008 | DF-001-F003 |
| NS-8 Reject with a blank reason | DS-051 | Validation | Source-derived | Not designed | Refused in the app and on the server. | Partially Collected | DF-006-E007 | — |
| NS-9 Accepted request with no receipt yet | DS-052 | State | Source-derived | Not designed | Listed in no vendor tab until a receipt arrives. | Partially Collected | DF-006-E010 | — (DF-006-R01) |
| NS-10 Customer never uploads a receipt | DS-054 | Timeout | Source-derived | Not designed | EXPIRED at the deadline; slots released; both notified. | Partially Collected | DF-006-E012 | — |
| NS-11 Receipt still under review at the deadline | DS-054 | Timeout | Source-derived | Proposed: expiry waits for the review (Q-003) | EXPIRED, terminal; the customer is told the request expired, the vendor that the customer did not pay. | Verified | DF-006-E012 | DF-001-F001 |
| NS-12 Reject or Request New Proof near the deadline | DS-054 | Timeout | Source-derived | Proposed: a new window (Q-003) | The original deadline stays; the customer may have minutes to pay again. | Verified | DF-006-E011, DF-006-E012 | DF-001-F001 |
| NS-13 Receipt of an expired, cancelled or confirmed subscription | DS-052, DS-054 | State | Source-derived | Designed: only receipts pending payment approval (DR-048) | Still listed. *Reject* tells the customer to upload again; *Confirm* fails with INVALID_STATE_TRANSITION. | Verified | DF-006-E011 | DF-006-F002 |
| NS-14 Same receipt reviewed on two devices | DS-054 | Concurrency | Source-derived | One decision | Row lock; the second gets 409 PROOF_ALREADY_REVIEWED. | Partially Collected | DF-006-E011 | — |
| NS-15 Payment confirmed but activation fails | DS-054 | Failure | Source-derived | Not designed | The vendor sees an error; a job retries every 30 minutes, up to 5 times; *Retry activation* in Subscribers. | Partially Collected | DF-006-E010, DF-006-E016 | — |
| NS-16 Receipt queue fails to load on the review screen | DS-053, DS-054 | Offline | Source-derived | Not designed | *Confirm* has no effect; how the screen renders is unverified. | Partially Collected | DF-006-E010 | — |
| NS-17 Receipt URL points to an arbitrary or unreachable location | DS-053 | Data | Source-derived | Proposed (security baseline): only uploaded receipts | The record accepts any non-blank URL, and the app loads it (the DF-008-F002 pattern; SYS-F014). | Partially Collected | DF-006-E011 | — (DF-008-F002) |
| NS-18 Vendor opens the *Payment proof uploaded* push | DS-053 | Navigation | Source-derived | Proposed: opens the receipt | Opens the request details, which have no receipt. | Verified | DF-006-E013, DF-006-E005 | DF-006-F004 |
| NS-19 Customer cancels an active subscription | DS-055 | Cancellation | Source-derived | Open (Q-008, CF-003) | Immediate; vendor notified; read-only in *Cancel Requests*; no refund record. | Partially Collected | DF-006-E019 | — |
| NS-20 Customer cancels while a receipt is under review | DS-055 | Cancellation | Source-derived | Open (Q-008) | Recorded as cancelled before payment; no refund record, although money may have been sent. | Partially Collected | DF-006-E019 | — (Q-008) |
| NS-21 Vendor marks a breakfast cycle delivered without opening the locker | DS-057 | Hardware | Source-derived | Open (DR-050 product decision) | Accepted; the customer is told the delivery is in the locker. | Partially Collected | DF-006-E014 | — (DF-012-F006) |
| NS-22 Vendor reports a problem on a collected dry-clean cycle | DS-057 | Failure | Source-derived | Not designed | FAILED; return slot released; no customer notice; nothing tracks the return of the items. | Verified | DF-006-E015 | DF-006-F003 |
| NS-23 Locker opening on another date or with a captain on the leg | DS-057 | Permission | Source-derived | Refused | Refused. | Partially Collected | DF-006-E014 | — |
| NS-24 Another vendor sends a foreign request, receipt or cycle ID | All | Permission | Source-derived | Refused | Refused; identity from the token; ownership checked on every endpoint. | Partially Collected | DF-006-E018 | — |
| NS-25 Vendor's store deactivated or not approved | All | Permission | Source-derived | Proposed: no new commitments | Every vendor action still works for owned services; no store status check (root cause recorded as DF-004-F001). | Partially Collected | DF-006-E018 | — (DF-004-F001) |
| NS-26 Administrator suspends a service with pending requests | DS-051 | State | Source-derived | Implemented (declared in the code): suspension stops new sales and requests | The vendor can still accept a pending request; acceptance does not check the service status. Intent for pending requests unverified. | Partially Collected | DF-006-E007, DF-006-E020 | — |
| NS-27 Two cycle updates at once | DS-057 | Concurrency | Source-derived | One update | The vendor path reads the cycle without a lock and relies on its version column. A conflict raises an optimistic-lock error, and the response is unverified. | Partially Collected | DF-006-E014, DF-006-E018 | — |
| NS-28 *All* subscribers | DS-058 | Data | Source-derived | Designed: customers subscribed to the service | Includes pending, rejected and expired requests. | Verified | DF-006-E016 | DF-006-F005 |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-006-E001 | Source citation | Flutter | Mobile: `lib/presentation/screens/vendor_flow/vendor_dashboard/widget/my_services_card.dart:13-16, 27-29, 73-89`; `lib/application/app_router.dart:1063-1071`. Dashboard composition: DF-009-E001 | 2026-12-24 | Yes | DS-047, UI-028, DR-034 |
| DF-006-E002 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/vendor_flow/vendor_services/bloc/vendor_services_entry_bloc.dart:62-149`; `.../vendor_services/vendor_services_entry_screen.dart:44-54, 160-250, 384-430`; `lib/data/api_services/alababee_api.dart:1474-1533`. Backend: `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:66-74, 355-363`; `main/subscriptionservices/api/VendorSubscriptionServiceController.kt:44-46, 120-153` | 2026-12-24 | Yes | DS-047, DS-048, DS-049, DS-056, DS-058, UI-039, DR-046, DF-006-F005 |
| DF-006-E003 | Source citation | Flutter | Mobile: `lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart:15, 60-66, 130-157` | 2026-12-24 | Yes | DS-048, UI-029 |
| DF-006-E004 | Source citation | Flutter, API, DB | Mobile: `lib/application/app_router.dart:1149-1186`; `lib/presentation/screens/vendor_flow/vendor_services/requests/bloc/vendor_requests_state.dart:3-11`; `.../requests/vendor_requests_screen.dart:22-28, 100-116, 124-289`; `.../requests/widgets/request_card.dart:30, 58-84, 176-264`; `lib/presentation/screens/services_flow/service_ui_helpers.dart:103-122`; `lib/data/api_services/alababee_api.dart:1535-1562`; `assets/translations/en.json:3030-3034`. Resources: `db/migration/V81__service_subscriptions.sql:12` | 2026-12-24 | Yes | DS-049, DS-050, DS-052, DS-055, UI-040, UI-044, CF-001 |
| DF-006-E005 | Source citation | Flutter | Mobile: `lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart:112-140, 169-174, 309-329, 365-416` (no receipt or payment content in the file) | 2026-12-24 | Yes | DS-050, DS-051, UI-041, CF-004, DF-006-F004 |
| DF-006-E006 | Source citation | Backend | Backend: `main/subscriptionservices/api/VendorSubscriptionRequestController.kt:38-65`; `main/subscriptionservices/service/VendorDecisionService.kt:60-143, 299-325` | 2026-12-24 | Yes | DS-049, DS-050 |
| DF-006-E007 | Source citation | Flutter, Backend | Mobile: `lib/presentation/screens/vendor_flow/vendor_services/requests/bloc/vendor_requests_bloc.dart:101-229`. Backend: `main/subscriptionservices/api/VendorSubscriptionRequestController.kt:67-89`; `main/subscriptionservices/service/VendorDecisionService.kt:149-233, 240-297`; `main/subscriptionservices/domain/SubscriptionStateMachine.kt:12-47`; `main/subscriptionservices/service/SubscriptionTransitionSupport.kt:24-48` | 2026-12-24 | Yes | DS-051, DR-047 |
| DF-006-E008 | Source citation and search | Backend | Backend: `main/subscriptionservices/service/VendorDecisionService.kt:172-177`; `main/subscriptionservices/service/SubscriptionValidationService.kt:281-330`; `main/subscriptionservices/service/SoldOutEvaluator.kt:15-26`; `main/subscriptionservices/repo/SubscriptionRepositories.kt:290-303`; `main/subscriptionservices/service/CycleReservationOrchestrator.kt:44-106`; `main/subscriptionservices/api/VendorSubscriptionRequestController.kt:68`; `main/subscriptionservices/api/dto/SubscriptionDtos.kt:107`. Mobile: `assets/translations/en.json:2833`. Search: `checkCycleAvailability` is called only at `SubscriptionValidationService.kt:154` and `SubscriptionLifecycleService.kt:154`; `CAPACITY_FULL` is raised only at `SubscriptionValidationService.kt:314` | 2026-12-24 | Yes | DS-051, DR-047, DF-001-F003 |
| DF-006-E009 | Source citation | Backend, DB | Backend: `main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt:64-89`; `main/subscriptionservices/jobs/SubscriptionJobWorkers.kt:66-76`; `main/subscriptionservices/domain/SubscriptionServiceConfiguration.kt:18-31`. Resources: `db/migration/V82__subscription_services_config_and_outbox.sql:6-7` | 2026-12-24 | Yes | DS-051 |
| DF-006-E010 | Source citation | Flutter, API | Mobile: `lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart:294-504`; `.../payment_reviews/widgets/payment_review_card.dart:94, 141-213`; `lib/application/app_router.dart:1188-1217`; `.../payment_reviews/vendor_payment_review_detail_screen.dart:35-67, 81-155, 169-211, 256-330`; `.../payment_reviews/bloc/vendor_payment_review_bloc.dart:35-144`; `lib/data/api_services/alababee_api.dart:1564-1582`; `assets/translations/en.json:2998-3000` | 2026-12-24 | Yes | DS-052, DS-053, DS-054, UI-042, UI-043, DR-048 |
| DF-006-E011 | Source citation | Backend, Flutter, DB | Backend: `main/subscriptionservices/api/VendorSubscriptionRequestController.kt:91-135`; `main/subscriptionservices/service/PaymentProofService.kt:46-234`; `main/subscriptionservices/domain/SubscriptionEnums.kt:77-120`; `main/subscriptionservices/repo/SubscriptionRepositories.kt:230-243`. Mobile: `lib/presentation/screens/services_flow/subscription_status_helpers.dart:291-324`; `assets/translations/en.json:2545-2551`. Resources: `db/migration/V81__service_subscriptions.sql:61-71` | 2026-12-24 | Yes | DS-052, DS-053, DS-054, DR-048, Q-003, DF-006-F002 |
| DF-006-E012 | Source citation | Backend, DB | Backend: `main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt:91-104`; `main/subscriptionservices/jobs/SubscriptionJobWorkers.kt:35-64`; `main/subscriptionservices/repo/SubscriptionRepositories.kt:91-95`; `main/subscriptionservices/service/VendorDecisionService.kt:179-180`; `main/subscriptionservices/service/PaymentProofService.kt:194-216`; `main/subscriptionservices/service/SubscriptionAdminActionService.kt:261-299`; `main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt:106-115`; `main/notifications/AppPushEventType.kt:127, 162`. Resources: `db/migration/V81__service_subscriptions.sql:25` | 2026-12-24 | Yes | DS-054, DR-048, Q-003, DF-001-F001 |
| DF-006-E013 | Source citation | Backend, Flutter | Backend: `main/notifications/AppPushEventType.kt:124-165`; `main/subscriptionservices/notifications/SubscriptionPushDispatcher.kt:36-69`. Mobile: `lib/application/notification_navigation.dart:46-49, 233-246` | 2026-12-24 | Yes | DS-049, DS-051, DS-053, DS-054, DS-055, DS-056, DF-006-F004 |
| DF-006-E014 | Source citation | Flutter, Backend, External | Mobile: `lib/application/app_router.dart:1219-1227`; `lib/presentation/screens/vendor_flow/vendor_services/operations/vendor_operations_today_screen.dart:133-190, 267-318`; `.../operations/widgets/operation_cycle_card.dart:69-146, 292-294, 406-414`. Backend: `main/subscriptionservices/api/VendorSubscriptionOperationsController.kt:30-104`; `main/subscriptionservices/service/VendorOperationsService.kt:76-171, 202-260, 272-425, 449-508`; `main/subscriptionservices/domain/SubscriptionStateMachine.kt:68-104`; `main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt:150-167` | 2026-12-24 | Yes | DS-056, DS-057, UI-045, UI-046, DR-050 |
| DF-006-E015 | Source citation | Backend, Flutter | Backend: `main/subscriptionservices/service/VendorOperationsService.kt:236-240`; `main/subscriptionservices/service/CycleReservationOrchestrator.kt:113-121`; `main/subscriptionservices/service/SubscriptionLifecycleService.kt:214-238`; `main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt:139-148`; `main/notifications/AppPushEventType.kt:124-165` (no customer event for a cycle the vendor marks failed). Mobile: `lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart:508-591` | 2026-12-24 | Yes | DS-057, DR-050, Q-009, DF-006-F003 |
| DF-006-E016 | Source citation | Flutter, Backend | Mobile: `lib/application/app_router.dart:1229-1237`; `lib/presentation/screens/vendor_flow/vendor_services/subscriptions/vendor_subscriptions_screen.dart:32-40, 121, 200-212`; `.../subscriptions/bloc/vendor_subscriptions_bloc.dart:31-108`; `.../vendor_services/bloc/vendor_services_entry_bloc.dart:144-147`. Backend: `main/subscriptionservices/api/VendorSubscriptionRequestController.kt:154-197`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:415-470` | 2026-12-24 | Yes | DS-058, UI-047, DR-051, DR-054, DF-006-F005 |
| DF-006-E017 | Source citation | Backend, Flutter | Backend: `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:139-155, 223-230, 415-470`; `main/subscriptionservices/service/VendorDecisionService.kt:94-100, 299-325`; `main/subscriptionservices/service/PaymentProofService.kt:120-127`; `main/subscriptionservices/service/VendorOperationsService.kt:477-483`; `main/subscriptionservices/api/VendorSubscriptionRequestController.kt:154-197`. Mobile: `lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart:169-174`; `.../operations/widgets/operation_cycle_card.dart:84-90` | 2026-12-24 | Yes | DS-049, DS-050, DS-053, DS-056, DS-057, DS-058, DF-006-F001 |
| DF-006-E018 | Source citation | Backend, API | Backend: `main/config/CurrentUserIdArgumentResolver.kt:13-38`; `main/subscriptionservices/api/VendorSubscriptionRequestController.kt:38-49`; `main/subscriptionservices/service/VendorAccessSupport.kt:24-72`; `main/shops/repo/provider/ProviderOwnershipOperations.kt:76-97`; `main/subscriptionservices/service/VendorDecisionService.kt:343-356`; `main/subscriptionservices/service/PaymentProofService.kt:220-234`; `main/subscriptionservices/service/VendorOperationsService.kt:145-171, 540-545`; `main/subscriptionservices/repo/SubscriptionRepositories.kt:29-35, 249-252`. Mobile: `lib/data/api_services/alababee_api.dart:1473-1640` | 2026-12-24 | Yes | All steps |
| DF-006-E019 | Source citation | Backend, Flutter | Backend: `main/subscriptionservices/service/SubscriptionRequestService.kt:190-247`; `main/subscriptionservices/service/SubscriptionAdminActionService.kt:169-228`; `main/subscriptionservices/domain/AdminCases.kt:24-52`; `main/subscriptionservices/service/SubscriptionAdminOpsService.kt:380-422`. Mobile: `lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart:405-416`; `assets/translations/en.json:1159` | 2026-12-24 | Yes | DS-055, UI-044, DR-049, Q-008, CF-003 |
| DF-006-E020 | Source search | CMS, Backend | CMS: `src/presentation/components/Sidebar.tsx:110-114`; a search of the CMS `src` for "subscription-services", "admin/subscription" and "refund-cases" found nothing (matrix CMS row). Backend: `main/subscriptionservices/api/SubscriptionServiceAdminController.kt:43-44, 156`; `main/subscriptionservices/api/SubscriptionServiceAdminOpsController.kt:41-42, 102-145`; `main/subscriptionservices/service/SubscriptionAdminOpsService.kt:312-348` | 2026-12-24 | Yes | All steps, SYS-F004 |
| DF-006-E021 | Source search | Flutter | Search of `lib` and `assets/translations` for "How to Manage", "how_to_manage", "Open the Dashboard", "Open My Services", "manage your service", "services_help" and "vendor_help": no match. `help_services` serves only the customer topic (`lib/presentation/widgets/feature_help_button.dart:8-58`, used by `services_hub_screen.dart:186`). The vendor settings FAQ entry (`lib/presentation/screens/vendor_flow/vendor_settings/vendor_settings_screen.dart:108-114`) opens the shared FAQ, whose service answers address customers (`en.json` faq_26 to faq_30) | 2026-12-24 | Yes | UI-152, DR-054, DF-006-F006 |

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-003 | DS-052 to DS-054, UI-042, UI-043, DR-048: whether *Reject* differs from *Request New Proof*, what follows each, and the payment window while a receipt is reviewed. | DS-054, UI-042 and UI-043 at every step, and DR-048 stay *Notes only*. The build makes both outcomes non-terminal and identical, and lets a request expire while its receipt is under review (DF-001-F001). | [Q-003](../QUESTIONS_AND_CONFLICTS.md#q-003) | Drafted |
| Q-008 | DS-055, UI-044, DR-049: who approves a subscription cancellation, and who decides and records a refund. | DS-055, UI-044 and DR-049 stay *Notes only*. Build: the customer cancels at once; the vendor only sees it; a refund record exists only when an administrator cancels after payment. | [Q-008](../QUESTIONS_AND_CONFLICTS.md#q-008) | Drafted |
| Q-009 | DS-056 to DS-058, UI-045 to UI-047, DR-050, DR-051: the plans and remaining deliveries the vendor sees, pause, and what a failed delivery owes. | It does not change the approved step and subscriber-list designs, because pause is designed on the customer side. The failed-delivery outcome (DF-006-F003) waits for it. | [Q-009](../QUESTIONS_AND_CONFLICTS.md#q-009) | Drafted |
| CF-001 | UI-040 request cards (*Daily / Weekly / Monthly Plan*), UI-045 orders by plan. | UI-040 and UI-045 items stay *Notes only*. The build shows the stored duration names. | [CF-001](../QUESTIONS_AND_CONFLICTS.md#cf-001) | Drafted |
| CF-003 | DS-055, UI-044, DR-049: *Cancel Anytime* against vendor approval and a *Cancel Requests* tab with no control. | *Notes only*, with Q-008. Build: read-only tab; immediate customer cancellation. | [CF-003](../QUESTIONS_AND_CONFLICTS.md#cf-003) | Drafted |
| CF-004 | DS-050, DS-051, UI-041: a *Payment Proof — Approval Need* block on a request still pending approval. | UI-041 items stay *Notes only*. Build: a receipt can be uploaded only after acceptance, and the pending details have no receipt block. | [CF-004](../QUESTIONS_AND_CONFLICTS.md#cf-004) | Drafted |

## 12. Findings

Shared findings that apply to this flow, cited and not restated: [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) and [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) for the app's traffic. [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration) for the `providers` table that the ownership check reads. [SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis): no CMS page uses the subscription-services admin APIs (DF-006-E020). [SYS-F007](../SHARED_FINDINGS.md#sys-f007--changes-to-a-vendors-payout-account-take-effect-for-customers-at-once-with-no-verification-audit-trail-or-notice) to SYS-F011 for the bank details customers pay into ([VENDOR_BANKING.md](../VENDOR_BANKING.md)). [SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory) for subscription receipts in the public `docs` directory. [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts) applies at class level but is contained by the store-owner check. No instance of [SYS-F013](../SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) or [SYS-F015](../SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised) was found in this flow (SYS-E024 census; DF-006-E018). Root causes recorded elsewhere: DF-004-F001 (store status ignored), DF-008-F002 (receipt URL not validated), DF-012-F006 (delivery without a door record), DF-031-F007 (push language), DF-013-F004 (customer data kept for stores).

### DF-006-F001 · The vendor receives every customer's full phone number for requests and subscriptions in any status, with no time limit

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-006 · DS-049, DS-050, DS-053, DS-056, DS-057, DS-058 · UI-040, UI-041, UI-042, UI-043, UI-045, UI-046, UI-047 |
| Affected actor | Customer; vendor |
| Preconditions | A signed-in vendor with a store and a service. |
| Reproduction steps | Not reproducible at runtime: the isolated environment has no backend. Source evidence. |
| Expected behaviour | Designed: UI-046 shows the customer for an active order; the handoff says nothing on how long the store may see contact data. Implemented (declared in the code): tickets 20/8-FA-001 and 17/8-003-FA ask for the full number on the subscriber details. Proposed (security baseline: data minimisation): the full number only while the store serves the subscription, from acceptance to its end plus a period set by product; masked before acceptance and afterwards. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: full and masked numbers are returned in request list items and details for every status, including pending, rejected, expired and cancelled. They are also in receipt review items and in today's plan. The subscriber list and details always include the contact; without a filter the list returns every status, including requests that never became subscriptions. No time limit applies (DF-006-E017). |
| Evidence IDs | DF-006-E017 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | No design statement exists, hence *Not Applicable*. The tickets asked for the full number for subscribers being served. It was added to the shared summary mapper and the request DTOs without a status or time limit. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A customer the store declined, whose request expired, or who cancelled, stays reachable by that store indefinitely. Every store the customer ever asked keeps the number. |
| Business impact | Exposure to privacy complaints and regulatory duties. Rating basis: a personal-data defect (D02: never below High), consistent with DF-013-F004. |
| Operational impact | None directly. Support cannot withdraw a store's access to a past customer's number. |
| Recommendation type | Correct |
| Recommended correction | Apply one server-side rule in every vendor DTO: masked before acceptance; full from acceptance until the subscription ends, plus a period set by product; masked afterwards. Keep the masked number for display. |
| Alternatives | Route contact through an in-app call or message relay, so the store never holds the number. More work; covers orders too. |
| Acceptance criteria | Pending, rejected and expired requests, and subscriptions past the retention period, return only the masked number in every vendor endpoint. |
| Retest requirements | On a non-production backend: create requests in each status and compare the vendor responses against the rule. |
| Shared reference | None. Same pattern as DF-013-F004 (captains' order history; a different module and actor), kept as a separate finding. First recorded here; the DF-002 review held the request-stage exposure for this flow. |
| Status | Draft |

### DF-006-F002 · Proof reviews stay in the vendor queue after the subscription has left payment verification

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-006 · DS-052, DS-053, DS-054 · UI-042, UI-043 · DR-048 |
| Affected actor | Vendor; customer |
| Preconditions | A receipt awaiting review whose subscription is no longer in PAYMENT_VERIFICATION. This happens when it expired (DF-001-F001), when the customer or an administrator cancelled or expired it, or when another receipt of the same subscription was confirmed. Several pending receipts are possible, because the upload guard compares only the URL. |
| Reproduction steps | Not reproducible at runtime: the isolated environment has no backend. Source evidence. |
| Expected behaviour | Designed: DR-048 lists payment requests "Pending Payment approval". Implemented (declared in the code): the queue is the "vendor payment-review inbox". |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the queue query filters on the receipt status only, so such receipts stay listed and counted under *Payments*. *Confirm* fails at the state machine with INVALID_STATE_TRANSITION. *Reject* checks only the receipt status: it succeeds, records an event and tells the customer *Your payment proof was rejected. Please upload a new one.* That customer's request has expired, has been cancelled or is already confirmed, and the server would refuse a new upload (DF-006-E011). |
| Evidence IDs | DF-006-E011 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Neither the queue query nor the reject path checks the subscription status. Confirming one receipt leaves the others awaiting review. Basis: source-derived. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Misleading instructions after the request has ended or been confirmed. A confirmed customer might transfer again (hypothesis, not established). |
| Business impact | Confusion and support contacts. No money moves through the system. Severity becomes High if a second transfer is shown to result. |
| Operational impact | The vendor sees a raw error when confirming a stale receipt, and the *Payments* count is inflated. |
| Recommendation type | Correct |
| Recommended correction | List only receipts whose subscription is in PAYMENT_VERIFICATION. In *Reject*, require that status. When a receipt is confirmed, or the subscription leaves verification, close the other pending receipts with a superseded status. Map INVALID_STATE_TRANSITION to a clear message. |
| Alternatives | Hide stale receipts in the app only: smaller change, but the reject endpoint still notifies. |
| Acceptance criteria | The queue never shows a receipt of a subscription outside verification. Rejecting such a receipt is refused, and no push is sent. |
| Retest requirements | On a non-production backend: expire, cancel and confirm subscriptions with pending receipts; the queue is empty for them; *Reject* is refused. |
| Shared reference | None. Related to DF-001-F001. |
| Status | Draft |

### DF-006-F003 · A delivery the vendor marks failed is not notified to the customer and is not made up

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-006 · DS-057 · UI-045, UI-046 · DR-050 |
| Affected actor | Customer; vendor |
| Preconditions | An active subscription. The vendor uses *Report problem* on a cycle that is SCHEDULED, IN_PROGRESS or DELIVERED. |
| Reproduction steps | Not reproducible at runtime: the isolated environment has no backend. Source evidence. |
| Expected behaviour | No design statement covers failed service deliveries: DR-050 is silent and Q-009 is open on balance units. Proposed (platform practice): the customer is told when a paid delivery fails, and the outcome (make-up, credit or refund) is defined. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: FAILED stores the reason, releases the cycle's reservations and records an event. No customer push exists for a cycle the vendor marks failed; the captain-failure push goes to the vendor. The end date is not extended, unlike a pause. The completion job ignores failed cycles and completes the subscription. A dry-clean cycle failed after collection releases the return slot, and nothing tracks the return of the customer's items (DF-006-E015). |
| Evidence IDs | DF-006-E015 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | No design statement exists, hence *Not Applicable*. The cycle model has no outcome for a failure beyond releasing reservations. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A paid delivery can be lost without notice. Dry-clean items collected and then failed have no tracked return. |
| Business impact | Complaints and refunds handled outside the platform. Becomes High under D02 if Q-009 decides that failed deliveries are owed to the customer. |
| Operational impact | Support learns of failures only from the customer. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Notify the customer on FAILED, with the reason. Under Q-009, add a make-up delivery by extending the end date, as pause does, or open a refund record. For dry cleaning after collection, require a return path before a cycle can be failed. |
| Alternatives | Notification only, leaving compensation to the store: smallest change, but the outcome stays unrecorded. |
| Acceptance criteria | The customer receives a notice for every failed cycle. The agreed compensation is applied and visible to both parties. A collected dry-clean order cannot end without a return or a recorded resolution. |
| Retest requirements | On a non-production backend: fail a breakfast cycle and a collected dry-clean cycle, then check the notices, end date and records. |
| Shared reference | None. Q-009; Q-013 for failure reasons on orders. The notice part overlaps DF-002-F007 (a failed dry-clean cycle sends nothing); this finding covers both services and the missing make-up. |
| Status | Draft |

### DF-006-F004 · The payment-proof notification opens request details that show no proof and no review action

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-006 · DS-053 · UI-041, UI-043 |
| Affected actor | Vendor |
| Preconditions | A customer uploads a receipt, and the vendor opens the push *Payment proof uploaded*. |
| Reproduction steps | Not reproducible at runtime: the isolated environment has no backend. Source evidence. |
| Expected behaviour | Not designed: the handoff does not specify where notifications lead. Proposed (platform practice): a notification opens the screen where its action can be taken. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the push uses the vendor requests route. With an entity ID, the app opens the request details. That screen has no receipt or payment content, and its actions exist only while the request is pending (DF-006-E013, DF-006-E005). |
| Evidence IDs | DF-006-E005, DF-006-E013 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | No design statement exists, hence *Not Applicable*. Receipt review was built as a separate screen, but all request pushes share one route. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Slower reviews, which increases the risk in DF-001-F001. |
| Business impact | Minor. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Route the push to the *Payment Requests* tab, or to the receipt review if the push carries the receipt ID. Alternatively, show *Review payment* on the request details while in verification. |
| Alternatives | — |
| Acceptance criteria | Opening the push shows the receipt and its actions in at most one further tap. |
| Retest requirements | On a non-production backend: upload a receipt and open the vendor push. |
| Shared reference | None |
| Status | Draft |

### DF-006-F005 · The Subscribers count and the All filter include requests that never became subscriptions

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-006 · DS-047, DS-058 · UI-039, UI-047 · DR-046, DR-051 |
| Affected actor | Vendor |
| Preconditions | The vendor has requests that were pending, rejected or expired. |
| Reproduction steps | Not reproducible at runtime: the isolated environment has no backend. Source evidence. |
| Expected behaviour | Designed: a *Subscribers* counter (DR-046); a list headed "Customers subscribed to your service", with filters All, Active, Paused and Canceled (DR-051). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the counter is the length of the unfiltered vendor subscription list. Without a filter the server returns every status, including PENDING_VENDOR_APPROVAL, PAYMENT_REQUIRED, PAYMENT_VERIFICATION, REJECTED and EXPIRED. *All* shows the same set (DF-006-E002, DF-006-E016). |
| Evidence IDs | DF-006-E002, DF-006-E016 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The list endpoint's "no status" means every status, and the counter reuses it. Basis: source-derived. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None directly. Rejected and expired requesters appear in the store's subscriber list, with their numbers (DF-006-F001). |
| Business impact | The vendor's main metric is overstated. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Count and list as subscribers only statuses from payment confirmation onwards (the exact set to be confirmed by product). Keep requests in the request tabs. |
| Alternatives | Rename the counter: weaker, because the list header still says *subscribed*. |
| Acceptance criteria | A rejected or expired request appears neither in the count nor under *All*. |
| Retest requirements | On a non-production backend: create one request per status; check the count and *All*. |
| Shared reference | None |
| Status | Draft |

### DF-006-F006 · The vendor service-management help (UI-152) is not implemented

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-006 · DS-047, DS-049, DS-058 · UI-152 · DR-054 |
| Affected actor | Vendor |
| Preconditions | A vendor on Manage Services. |
| Reproduction steps | Not reproducible at runtime. A completed source search found no implementation. |
| Expected behaviour | Designed: *Services – How to Manage*, in English and Arabic (UI-152), with the content of DR-054. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: none. No vendor help screen, sheet, string or entry exists. The only services help is the customer topic, and the vendor FAQ addresses customers (DF-006-E021). |
| Evidence IDs | DF-006-E021 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | Unverified: the help may postdate the build or be intended for another channel. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None. |
| Business impact | Vendors get no in-app guidance on requests, receipts and operations. |
| Operational impact | More vendor support questions (hypothesis). |
| Recommendation type | Implement |
| Recommended correction | Once Q-018 and Q-022 settle the availability and pause items of DR-054, and the full text is taken from Figma, add the help as a sheet reachable from Manage Services, in both languages. |
| Alternatives | Defer, and remove UI-152 from the design. |
| Acceptance criteria | A help entry on Manage Services opens the approved text in English and Arabic. |
| Retest requirements | Open the help in both languages on build 19 or later. |
| Shared reference | Same pattern as DF-004-F008 (UI-151) and DF-005-R04. |
| Status | Draft |

## 13. Recommendations

Improvements that are not defects, and design changes proposed from the six perspectives.

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-006-R01 | C. UI/UX | Implement | List accepted requests awaiting payment, with their payment deadline, under *Payment Requests*. | The tab shows receipts only, so accepted requests are invisible until a receipt arrives (DF-006-E010). | No |
| DF-006-R02 | C. UI/UX | Implement | Ask for confirmation before confirming a receipt, showing the amount and the customer, inline and on the review screen. | Confirmation activates the subscription on one tap and cannot be undone by the vendor (DF-006-E010). | No |
| DF-006-R03 | E. Operational | Implement | Add CMS pages for the subscription-services admin APIs: overdue receipt reviews, deadline extension, refund records, service suspension and incidents. | The APIs exist without any client (DF-006-E020; SYS-F004). | Yes: scope and operating roles |
| DF-006-R04 | B. Product | Requires Product Decision | One receipt decision path with reasons, a review deadline, and an operations queue (Q-003 D6-B). | The two reject outcomes are identical, and expiry ignores the review (DF-006-E011, DF-006-E012; DF-001-F001). | Yes: Q-003 |

### DF-006-R04 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the vendor confirms, rejects (invalid or amount mismatch) or requests a new receipt. Both non-confirm outcomes keep the subscription in verification under the deadline set at acceptance, and send the same push. The request expires at that deadline even while a receipt awaits review. No review deadline, reminder or operations queue exists for subscription receipts (DF-006-E011, DF-006-E012). |
| Intended behaviour | Designed: three actions (DR-048); outcomes off-screen. No business statement exists; Q-003 is open. |
| Identified problem | Paid customers can lose their request (DF-001-F001). The vendor's two reject buttons suggest a difference that does not exist. Nobody is alerted when a review is late. |
| Supporting evidence (IDs) | DF-006-E011, DF-006-E012, DF-006-E013 |
| Root cause | Unverified: the subscription module copied the order receipt review without its expiry pause, and before Q-003 was decided. |
| User impact | Customers: lost payments and unclear instructions. Vendors: an ambiguous choice and no reminder. |
| Business impact | Hypothesis: fewer disputes and refunds outside the platform once expiry waits for the review. Not measured. |
| Operational impact | Operations gain a queue for late reviews instead of handling complaints after expiry. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the vendor either confirms, or asks for a new receipt with a reason (invalid, amount mismatch, unclear). Asking renews the customer's window and tells the customer the reason and the new time. While a receipt awaits review, the request does not expire. The vendor has a review deadline set by product, with a reminder. When it passes, the review goes to an operations queue in the CMS. A paid subscription ends only through cancellation with a recorded refund (Q-008). |
| Alternatives, with advantages and disadvantages | (a) Keep three buttons, and make *Reject* terminal as a payment dispute handled by operations: matches the drawn buttons, but adds a dispute process and contradicts the drafted Q-003 answer C. (b) As built, plus the expiry pause only: smallest change, but the duplicate buttons remain. |
| Dependencies and implementation considerations | Q-003 for the outcome set, and Q-008 for refunds. DF-006-R03 for the CMS queue. Renewing the deadline needs the reject service and a customer notice. Pausing expiry needs the worker change of DF-001-F001. Align with the order flow (DF-008-F001). |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: no request expires while its receipt is under review, and review times shorten. Measure from the subscription events: expiries with a receipt awaiting review, and the time from upload to decision. |
| Acceptance and retest criteria | As DF-001-F001. Additionally, a review not decided by its deadline appears in the operations queue, and the vendor sees one decline action with reasons. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: outcome set, review deadline, refund rule) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Receipt uploaded"] --> a2["Vendor: Confirm, Reject or Request New Proof"]
    a2 --> a3["Reject and New Proof: same state, same push, original deadline"]
    a1 --> a4["Deadline passes during review: EXPIRED, no refund record"]
  end
  subgraph ToBe["To-Be (Proposed, Q-003 D6-B)"]
    b1["Receipt uploaded: expiry paused"] --> b2["Vendor: Confirm, or ask for a new receipt with a reason"]
    b2 --> b3["Asking renews the customer's window"]
    b1 --> b4["Review deadline missed, so the review goes to an operations queue in the CMS"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-006 (whole flow) | Notes only | Unverified | Partially Collected | DF-006-E002, DF-006-E004, DF-006-E010, DF-006-E011, DF-006-E012, DF-006-E014, DF-006-E016, DF-006-E018 | In the source, requests, receipt review, read-only cancellations, daily operations and subscribers are built, with ownership checked on every endpoint. Not yet observed in build 19. The receipt outcomes (Q-003), cancellation and refunds (Q-008, CF-003), plan names (CF-001) and the pending-proof block (CF-004) remain open. A request expires while its receipt is under review, and customers' full numbers are shown in every status. |
| `DF-006/DS-047` | Approve | Unverified | Partially Collected | DF-006-E001, DF-006-E002, DF-006-E021, DF-009-E001 | Dashboard to Manage Services as designed; five counters; help absent. |
| `DF-006/DS-047/UI-028` | Approve | Unverified | Partially Collected | DF-006-E001, DF-009-E001 | No Returned entry; counter names open (CF-011). |
| `DF-006/DS-047/UI-039` | Notes only | Unverified | Partially Collected | DF-006-E002 | Delete sets a package inactive; the effect of deletion on active subscriptions is open. |
| `DF-006/DS-047/UI-152` | Notes only | Missing | Verified | DF-006-E021 | Vendor help not built (completed search). |
| `DF-006/DS-048` | Approve | Unverified | Partially Collected | DF-006-E002, DF-006-E003 | Add Service opens the chooser. |
| `DF-006/DS-048/UI-039` | Approve | Unverified | Partially Collected | DF-006-E002 | Add Service entry. |
| `DF-006/DS-048/UI-029` | Approve | Unverified | Partially Collected | DF-006-E003 | Breakfast (Popular) and dry clean. |
| `DF-006/DS-049` | Approve | Unverified | Partially Collected | DF-006-E004, DF-006-E006, DF-006-E013 | Five request tabs. |
| `DF-006/DS-049/UI-039` | Approve | Unverified | Partially Collected | DF-006-E002 | Requests counter opens the list. |
| `DF-006/DS-049/UI-040` | Notes only | Unverified | Partially Collected | DF-006-E004 | Plan names on cards wait for CF-001. |
| `DF-006/DS-049/UI-152` | Notes only | Missing | Verified | DF-006-E021 | Vendor help not built. |
| `DF-006/DS-050` | Approve | Unverified | Partially Collected | DF-006-E005, DF-006-E006 | Card opens Request Details. |
| `DF-006/DS-050/UI-040` | Approve | Unverified | Partially Collected | DF-006-E004 | CF-001. |
| `DF-006/DS-050/UI-041` | Notes only | Unverified | Partially Collected | DF-006-E005 | No proof block on a pending request (CF-004). |
| `DF-006/DS-051` | Approve | Unverified | Partially Collected | DF-006-E007, DF-006-E008, DF-006-E009, DF-006-E013 | Accept reserves lockers and starts the payment window; reject needs a reason; capacity is not re-checked. |
| `DF-006/DS-051/UI-041` | Approve | Unverified | Partially Collected | DF-006-E005, DF-006-E007 | CF-004. |
| `DF-006/DS-052` | Approve | Unverified | Partially Collected | DF-006-E010, DF-006-E011 | Payment Requests lists receipts only; stale receipts remain. |
| `DF-006/DS-052/UI-040` | Approve | Unverified | Partially Collected | DF-006-E004 | CF-001. |
| `DF-006/DS-052/UI-042` | Approve | Unverified | Partially Collected | DF-006-E010, DF-006-E011 | Three receipt actions wait for Q-003. |
| `DF-006/DS-053` | Approve | Unverified | Partially Collected | DF-006-E010, DF-006-E011, DF-006-E013 | Card opens the receipt review; the push opens the request details instead. |
| `DF-006/DS-053/UI-042` | Approve | Unverified | Partially Collected | DF-006-E010 | Q-003. |
| `DF-006/DS-053/UI-043` | Approve | Unverified | Partially Collected | DF-006-E010 | Separate receipt screen; Q-003. |
| `DF-006/DS-054` | Notes only | Unverified | Partially Collected | DF-006-E010, DF-006-E011, DF-006-E012 | Reject and Request New Proof have the same outcome; expiry ignores a receipt under review (Q-003). |
| `DF-006/DS-054/UI-043` | Notes only | Unverified | Partially Collected | DF-006-E010, DF-006-E011, DF-006-E012 | Confirm has no confirmation step; Q-003. |
| `DF-006/DS-055` | Approve | Unverified | Partially Collected | DF-006-E004, DF-006-E019 | Read-only cancellations; customer cancels at once (Q-008, CF-003). |
| `DF-006/DS-055/UI-040` | Approve | Unverified | Partially Collected | DF-006-E004 | CF-001. |
| `DF-006/DS-055/UI-044` | Notes only | Unverified | Partially Collected | DF-006-E004, DF-006-E019 | Read-only cards with the customer's reason (CF-003). |
| `DF-006/DS-056` | Approve | Unverified | Partially Collected | DF-006-E014 | Today's cycles by slot, with a date switcher. |
| `DF-006/DS-056/UI-039` | Approve | Unverified | Partially Collected | DF-006-E002 | Orders counter counts today's cycles. |
| `DF-006/DS-056/UI-045` | Approve | Unverified | Partially Collected | DF-006-E014 | Grouped by slot, no amount; plan grouping waits for CF-001. |
| `DF-006/DS-057` | Approve | Unverified | Partially Collected | DF-006-E014, DF-006-E015 | Details inline on the card; failed cycles not notified. |
| `DF-006/DS-057/UI-045` | Approve | Unverified | Partially Collected | DF-006-E014 | As at DS-056. |
| `DF-006/DS-057/UI-046` | Approve | Unverified | Partially Collected | DF-006-E014, DF-006-E017 | Customer, locker and slot inline. |
| `DF-006/DS-058` | Approve | Unverified | Partially Collected | DF-006-E016, DF-006-E017 | Subscriber list with filters and name search. |
| `DF-006/DS-058/UI-039` | Approve | Unverified | Partially Collected | DF-006-E002, DF-006-E016 | Count includes non-subscribers. |
| `DF-006/DS-058/UI-047` | Approve | Unverified | Partially Collected | DF-006-E016 | Six filters; All includes requests. |
| `DF-006/DS-058/UI-152` | Notes only | Missing | Verified | DF-006-E021 | Vendor help not built. |
| `DF-006/DR-034` | Notes only | Unverified | Partially Collected | DF-006-E001, DF-009-E001 | No Returned entry; tab set open (CF-011, Q-018). |
| `DF-006/DR-046` | Notes only | Unverified | Partially Collected | DF-006-E002 | Five counters; deletion effect open. |
| `DF-006/DR-047` | Approve | Unverified | Partially Collected | DF-006-E005, DF-006-E007, DF-006-E008 | Accept and reject from list and details; reason required. |
| `DF-006/DR-048` | Notes only | Unverified | Partially Collected | DF-006-E010, DF-006-E011, DF-006-E012 | Q-003. |
| `DF-006/DR-049` | Notes only | Unverified | Partially Collected | DF-006-E004, DF-006-E019 | Q-008, CF-003. |
| `DF-006/DR-050` | Approve | Unverified | Partially Collected | DF-006-E014, DF-006-E015 | No amount; whether the vendor may mark delivered is open. |
| `DF-006/DR-051` | Approve | Unverified | Partially Collected | DF-006-E016 | Filters and search built; All includes requests. |
| `DF-006/DR-054` | Notes only | Unverified | Partially Collected | DF-006-E016, DF-006-E021 | Help absent; availability and pause handling open. |

## 15. Remaining limitations

- Runtime: no DF-006 screen was reached. Runtime stopped at sign-in (RTB-E014). An approved non-production backend, a fictional vendor with an approved store and services, and a fictional customer with requests in every status are needed. Expiry during review needs a short configured payment window.
- Hardware: locker opening and reservation behaviour were read in the source only; no locker or simulator was used.
- Figma: unavailable (D06). Node IDs are kept, and no visual equivalence is claimed. The full UI-152 text is known only through DR-054.
- Build provenance: the source declares build 16; equivalence with build 19 is not assumed (D07).
- Not traced: how the receipt review screen renders a failed load. Whether the receipt push carries the receipt ID. How a cycle-version conflict is answered. Whether limited-access tokens produce a signed-in user for these endpoints. The language the server uses for pushes (DF-031-F007).
- Configuration: the 24-hour windows, the 4-hour reminder and the retry values are code and migration defaults; the deployed configuration was not read.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 46 of 46 flow items and 6 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-006 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:35.923Z) |
| Native submission status | Submitted in the explorer and exported natively; 52 records in the flow export |
| Expected scoped decision items | 46 |
| Submitted scoped decision items | 46 |
| Approved count | 31 |
| Rejected count | 0 |
| Notes-only count | 15 |
| Linked questions answered | 3 (Q-003, Q-008, Q-009) |
| Linked conflicts answered | 3 (CF-001, CF-003, CF-004) |
| Missing review items | 0 |
| Pending management decisions | CF-001, CF-003, CF-004, Q-003, Q-008, Q-009 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `3b02a8504619cbfda70bc662d9b042cf48d39b4ef9d95eb2d575083307b41fb4`) |

### Submission summary

- **Overall engineering assessment.** The vendor's management of service requests and subscriptions is a clear and largely implementable design: Manage Services, adding a service, new requests with Accept and Reject, payment proof review, cancellations, today's orders and subscribers. Of the 45 component items, 31 are approved and 14 are Notes only; none is rejected. The flow as a whole stays Notes only because proof outcomes, cancellation authority and service deletion depend on open decisions. Implementation statements are source verified (build 16); no step was observed in build 19.
- **Main strengths.** Every step exists in the source in English and Arabic. Identity comes from the signed-in token and every endpoint checks store ownership. Acceptance locks the request, reserves locker legs and starts the payment window; rejection requires a reason; decisions notify the customer; repeated calls are safe.
- **Main concerns.** The design does not define how "Reject" differs from "Request New Proof" (Q-003); the Cancel Requests tab has no decision control while DF-003 designs vendor approval (CF-003); a pending request shows a proof block before payment is requested (CF-004); request cards use a plan vocabulary in conflict (CF-001); "Delete" has no defined effect on active subscribers.
- **Remaining implementation risks.** The vendor receives every customer's full phone number in any status with no time limit, a personal-data defect rated High (DF-006-F001). Stale proofs stay in the review queue and can be rejected after the request ended (DF-006-F002). A failed delivery is not notified or made up (DF-006-F003). A receipt under review can still expire and acceptance skips the capacity check (DF-001-F001, DF-001-F003). The proof notification opens a screen without the proof (DF-006-F004), and the Subscribers count is overstated (DF-006-F005).
- **Remaining business decisions.** Q-003 (proof outcomes, deadlines and expiry during review); Q-008 and CF-003 (cancellation authority and refunds); CF-004 (when proof may be submitted); CF-001 and Q-009 (plan names, failed-delivery entitlement); Q-018 and Q-022 (service deletion, availability, pause and resume handling, help content).
- **Recommended improvements.** Engineering should correct DF-006-F001 regardless of the open decisions. The product owner should decide Q-003, then CF-003 with Q-008, then CF-004 and the deletion rule. Afterwards the proof queue, failed-delivery handling and help should be aligned and every branch retested in both languages with fictional vendor and customer accounts on an isolated environment. Evidence: source verified (build 16); runtime pending; business decision pending: Q-003, Q-008, Q-009, CF-001, CF-003, CF-004.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 12 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-006/DS-047/UI-028` | Notes only | Approve | The dashboard's role at DS-047 is the Manage Services entry, which is clear; CF-011 governs counters decided in DF-009. Aligned with DS-036 in DF-004. |
| `DF-006/DS-050/UI-040` | Notes only | Approve | Opening a request from its card is clear; the plan-label conflict is assessed once at DS-049/UI-040. |
| `DF-006/DS-051/UI-041` | Notes only | Approve | The Accept and Reject actions are clear; the CF-004 proof block is assessed once at DS-050/UI-041. |
| `DF-006/DS-052/UI-040` | Notes only | Approve | The tab switch is clear; the plan-label conflict is assessed once at DS-049/UI-040. |
| `DF-006/DS-052/UI-042` | Notes only | Approve | The list of proofs awaiting review is clear; the outcomes of its actions are kept at Notes only at DS-054. |
| `DF-006/DS-053/UI-042` | Notes only | Approve | Opening the proof review from the card is clear and no open decision affects it. |
| `DF-006/DS-053/UI-043` | Notes only | Approve | Displaying the proof for review is clear; the Q-003 outcomes are kept at DS-054/UI-043. |
| `DF-006/DS-055` | Notes only | Approve | Opening the tab is clear under every CF-003 option; the tab content stays Notes only at UI-044 and DR-049. Aligned with DS-026 in DF-003. |
| `DF-006/DS-055/UI-040` | Notes only | Approve | The tab switch is clear; the plan-label conflict is assessed once at DS-049/UI-040. |
| `DF-006/DS-056/UI-045` | Notes only | Approve | The daily order list is clear; the plan vocabulary changes labels only and is decided under CF-001. |
| `DF-006/DS-057/UI-045` | Notes only | Approve | Opening an order from the list is clear; grouping and labels are assessed at DS-056/UI-045. |
| `DF-006/DR-050` | Notes only | Approve | The listing and details content is clear; Q-007 concerns status actions outside this rule, and plan labels follow CF-001 without changing the list. |
