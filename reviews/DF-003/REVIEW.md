# DF-003 · Manage subscriptions and requests: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a customer see their service subscriptions and requests in one place. From there the customer can pause, resume or cancel each item, or go back to payment, depending on its stage. |
| Main users | Customers with a breakfast or dry-cleaning subscription or request. Vendors receive the outcome (DF-006). Delivery agents carry the affected cycles. |
| Current implementation | Source-derived only. The services hub always shows a *My Active Subscriptions* card. It opens a list with *Requests* and *Active Services* tabs. Active cards offer Pause and Cancel; paused cards offer Resume and Cancel. Request cards have no buttons and open the detail screen, where *Manage subscription* offers the actions. Every cancellation uses one generic dialog and takes effect on the server at once. The server records a stage (before approval, before payment, after payment), releases future cycles and sends a push to the customer and the vendor. Pause skips future cycles. Resume rebuilds them on the original days and slot from the next day; there is no schedule screen. While payment is due, the detail screen switches to the payment layout. |
| Main observations | An active cancellation is not sent to the vendor for approval (DF-003-F001). No refund record opens when the customer has paid, and a receipt under review counts as no payment; a receipt sent on time can still expire the request, and a rejection does not reopen the window. Both come from the root cause of DF-001-F001 and are cited, not counted again. The three designed cancellation dialogs are one generic dialog (DF-003-F002). The resume schedule screen does not exist (DF-003-F003). Pause has no cut-off, limit or vendor notice (DF-003-F004). A pause or cancellation can leave a delivery agent's job open, and in the source nothing stops the agent from opening the released compartment (DF-003-F005). The card's balance counts calendar days, which keep falling during a pause (DF-003-F006). Request cards lack the designed actions (DF-003-F007). Every endpoint takes the user from the session and checks ownership, so DF-021-F003 does not recur here. Subscription transitions lock the row, so SYS-F015 does not extend here. No CMS page exists for these subscriptions or for refund cases (SYS-F004). |
| Evidence limitations | Not observed in build 19. Every step is behind sign-in and needs a backend with an existing request or subscription. Runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). Push configuration was not read. The door opening for a released reservation was traced in the source only; the board's response was not observed (DF-003-F005). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 26 Approve, 0 Reject, 14 Notes only; whole flow Notes only. Draft before revalidation: Source-derived. Seventeen items rest on exact citations or completed searches (*Confirmed Mismatch* or *Missing*, evidence *Verified*). The rest are *Unverified* with *Partially Collected* evidence. Proposed for approval: the entry, Keep, the Requests tab, Continue Payment, the two chooser variants, UI-013 and DR-023. Everything else, and the whole flow, is *Notes only* until Q-008 (with CF-003 and CF-017) and Q-009 (with CF-002) are decided. Seven findings: two High, three Medium, two Low. Two further problems come from the root cause of DF-001-F001 and are cited, not counted again. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 11/11 · screen-at-step items 20/20 · rules 9/9 · acceptance criteria 3/3 · linked Q 2 · linked CF 3 · findings 7 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-003 · Manage subscriptions and requests |
| Domain | Scheduled services |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-003 · `local/workbooks/DF-003.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-003) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Manage subscriptions and requests. |
| Business area | Scheduled services |
| Actors | Primary: Customer · others: none |
| Trigger | Open My Services from the chooser or active subscriptions card. |
| Preconditions | An active, paused, pending-approval or awaiting-payment item exists for the corresponding branch. |
| Inputs | Not stated in the ticket. Implemented: taps on the hub card, the tabs, the cards and *Manage subscription*, plus an optional cancellation reason. Resume takes no schedule input. |
| Outputs | Not stated in the ticket. Implemented: a status change (PAUSED, ACTIVE, or CANCELLED with a cancellation stage and reason); cycles and locker reservations released or rebuilt; customer pushes; a vendor push on cancellation; the payment layout for an unpaid request. |
| Completion condition | The selected branch reaches its depicted state, such as a paused card with Resume, or sends a cancellation request. Source-derived: the paused card with Resume exists. A cancellation takes effect at once instead of being sent as a request (DF-003-F001). Not observed in build 19. |
| Upstream dependencies | DF-001 (linking steps DS-014, DS-025); DF-002 (linking steps DS-024, DS-025). Implementation dependency: the request and payment records those flows create (DF-001, DF-002), and the locker reservation service (IL-08, described in DF-007). |
| Downstream handoffs | DF-006 (linking steps DS-027, DS-055). Implemented: the vendor's *Cancel Requests* tab lists subscriptions that are already cancelled (DF-003-E022). |
| Blocking decision | Branch · Q-008 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-029 replaces Pause with Resume on the paused example. | Source-derived: Resume is offered only for PAUSED and Pause only for ACTIVE. The paused card and the detail sheet show Resume and Cancel, and Pause disappears. Met in the source; not observed in build 19. To verify: a fictional paused subscription on the approved non-production backend, in both languages. | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E011 |
| AC-2 | DS-030 opens scheduling for resumption. | Source-derived, with a completed search. Resume posts at once with no body. No scheduling screen, route or strings exist. The server reuses the original days and slot. Not met in the source. To verify at runtime: Resume on a fictional paused subscription. | Verified | DF-003-E005, DF-003-E011, DF-003-E019 |
| AC-3 | DS-026 shows the cancellation request dialog for an active item, while DS-034 shows the awaiting-payment warning. | Source-derived, with a completed search. One generic dialog serves every status, and none of the designed request or awaiting-payment wording exists. Not met in the source. | Verified | DF-003-E004, DF-003-E020 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19):

- **Entry.** The services hub shows the Scheduled Services chooser and, above it, a *My Active Subscriptions* card. The card shows *N Active* when at least one subscription is ACTIVE or PAUSED. A tap opens *My subscriptions*: on *Active Services* when that count is positive, otherwise on *Requests*. A subscription push, or a service row in the customer's locker reservations, opens the detail screen directly.
- **Active Services tab.** Active cards offer Pause and Cancel; paused cards offer Resume and Cancel.
  - Pause from the card acts at once; from the detail screen it asks for confirmation first.
  - Resume always acts at once. The server rebuilds the skipped deliveries on the original days and slot from the next day, or refuses when a slot is taken.
  - Cancel opens one generic dialog. On confirmation the server cancels at once, whatever the stage.
- **Requests tab.** Request cards have no buttons; a tap opens the detail screen. When payment is due, the detail screen is the payment layout (bank details, upload, countdown). Its *Manage subscription* button offers the same Cancel dialog.

```mermaid
flowchart LR
  H["Services hub: chooser and My Active Subscriptions card"] -- "tap" --> L["My subscriptions: Requests and Active Services tabs"]
  L -- "Active card: Pause (one tap)" --> P["PAUSED: card shows Resume and Cancel"]
  P -- "Resume (one tap, no schedule screen)" --> R{"Original days and slot free from the next day?"}
  R -- "yes" --> A["ACTIVE; end date extended"]
  R -- "no: 409 RESUME_CONFLICTS" --> P
  L -- "Active or paused card: Cancel" --> D["Generic dialog: Cancel subscription?"]
  D -- "Back" --> L
  D -- "Cancel subscription" --> C["CANCELLED at once; cycles released; customer and vendor pushes"]
  L -- "Request card tap" --> X["Detail; payment layout while payment is due"]
  X -- "Manage subscription: Cancel" --> D
  X -- "Upload receipt (DF-001, DF-002)" --> V["PAYMENT_VERIFICATION; deadline keeps running"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-025 · Open my subscriptions

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Open my subscriptions |
| Expected system response (Designed) | Scheduled Services → My Active Subscriptions (Canvas annotation) |
| Observed in build 19 | Not observed. The list is behind sign-in and needs a backend with an existing request or subscription. The isolated runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md), DF-003 row). |
| Source-derived behaviour (Implemented) | Implemented: the services hub combines the chooser (UI-003) and the *My Active Subscriptions* card (UI-004). The card always renders. It shows an *N Active* chip only when the count of ACTIVE or PAUSED subscriptions is positive, with Arabic plural forms (DF-003-E001). A tap opens the list on *Active Services* when that count is positive, otherwise on *Requests* (DF-003-E001, DF-003-E002). The list calls `GET /api/v1/subscription-services/subscriptions/my`. The server takes the user from the session and returns only that user's subscriptions (DF-003-E005, DF-003-E008, DF-003-E014). |
| Source-derived reading | Consistent |
| Next state | My subscriptions list (UI-021, UI-022) on the selected tab |
| Alternative branches | A subscription push, or a service row in the customer's locker reservations, opens the detail screen directly. After a new request is submitted, the confirmation returns to the hub (DF-003-E001). With no subscriptions, an empty state offers *Browse services* (DF-003-E002). |
| Error scenarios | Offline or server failure: an error state with an offline message and Retry (DF-003-E002). A failed count read shows the card without a chip (DF-003-E001). Guest session: 401 (DF-003-E008). |
| Screens | UI-003, UI-021, UI-004 |
| Rules | DR-022 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E001, DF-003-E002, DF-003-E005, DF-003-E008, DF-003-E014 |
| Findings | — |
| Outstanding questions | — (CF-002 affects the card's content, which is judged under DR-022, not the entry) |

### DS-026 · Cancel (on an active subscription)

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Cancel (on an active subscription) — Active |
| Expected system response (Designed) | My Active Subscriptions → Active cancellation request (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: active and paused cards show Cancel; request cards do not (DF-003-E003). Cancel opens one dialog, the same for every status. It reads *Cancel subscription?* and *This can't be undone. Remaining deliveries will be cancelled.*, offers an optional reason field, and has two buttons: *Back* and *Cancel subscription* (DF-003-E004). The detail screen's *Manage subscription* sheet opens the same dialog (DF-003-E004). The designed acknowledgement and the *Send Cancellation Request* action do not exist (DF-003-E020). |
| Source-derived reading | Partly consistent |
| Next state | The cancellation dialog; then DS-027 or DS-028 |
| Alternative branches | The same dialog opens from the detail screen. |
| Error scenarios | A second action while one is in flight is ignored (DF-003-E005). |
| Screens | UI-021, UI-024 |
| Rules | DR-022, DR-025, DR-136 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E002, DF-003-E003, DF-003-E004 |
| Findings | DF-003-F002 |
| Outstanding questions | Q-008 and CF-003: is an active cancellation immediate, or a request the vendor approves? What must the dialog say about refunds (DR-136)? |

### DS-027 · Send Cancellation Request

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Send Cancellation Request — "I understand" acknowledged (interpretation of the checkbox) • Customer continues |
| Expected system response (Designed) | Active cancellation request → off-screen — request goes to the vendor • Alternate evidence: Active cancellation request → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: confirming sends `POST /api/v1/subscription-services/subscriptions/{id}/cancel` with the optional reason (DF-003-E005). The server locks the row and checks ownership. For ACTIVE or PAUSED it records stage AFTER_PAYMENT, releases every SCHEDULED cycle and its locker reservations, and sets CANCELLED at once. It queues a push to the customer and one to the vendor, with the reason (DF-003-E009, DF-003-E012, DF-003-E017). There is no pending state, no vendor decision and no refund record. The code declares that the cancellation-pending state is intentionally never produced (DF-003-E009). The vendor's *Cancel Requests* tab lists subscriptions that are already cancelled (DF-003-E022). |
| Source-derived reading | Inconsistent |
| Next state | CANCELLED. The card moves under Active Services with status *Cancelled*; the vendor is told after the fact. |
| Alternative branches | The reason is optional; when given, the vendor push includes it. |
| Error scenarios | A failed reservation release is logged and ignored (NS-12). A delivery agent's live job on a released cycle stays open (DF-003-F005). Repeating the request after success changes nothing. |
| Screens | UI-024 |
| Rules | DR-025, DR-136 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E005, DF-003-E008, DF-003-E009, DF-003-E012, DF-003-E017, DF-003-E022 |
| Findings | DF-003-F001, DF-001-F001, DF-003-F005 |
| Outstanding questions | Q-008, CF-003 (who approves an active cancellation), CF-017 (who records the refund outcome) |

### DS-028 · Keep Subscription

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Keep Subscription — Customer declines cancellation |
| Expected system response (Designed) | Active cancellation request → My Active Subscriptions (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Back* closes the dialog. Nothing is sent, and the list is unchanged (DF-003-E004). |
| Source-derived reading | Consistent |
| Next state | My subscriptions list, unchanged |
| Alternative branches | None |
| Error scenarios | None |
| Screens | UI-024, UI-021 |
| Rules | DR-025, DR-136 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E004 |
| Findings | DF-003-F002 (the button reads *Back*, not *Keep Subscription*) |
| Outstanding questions | — (Q-008 and CF-003 decide what *Send* does. *Keep* leaves the subscription unchanged under every option) |

### DS-029 · Pause

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Pause — Paused item then shows "Resume" |
| Expected system response (Designed) | My Active Subscriptions → Paused card with Resume (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: Pause on an active card acts at once, with no confirmation. On the detail screen a confirmation reads *Pausing skips upcoming deliveries until you resume. Continue?* (DF-003-E002, DF-003-E004). The server locks the row and accepts only ACTIVE; a PAUSED subscription is returned unchanged. Every SCHEDULED cycle whose slot starts after now becomes SKIPPED_PAUSED, and its reservations are released. The server sets PAUSED and the pause time, and queues a customer push: *Your subscription is paused. Your end date will be extended.* (DF-003-E011, DF-003-E012, DF-003-E017). The card then shows *Paused* with Resume and Cancel (DF-003-E003). The detail screen shows a banner with the days paused so far (DF-003-E006). |
| Source-derived reading | Consistent |
| Next state | Paused card with Resume (UI-022) |
| Alternative branches | Pause from the detail sheet, with confirmation |
| Error scenarios | Status other than ACTIVE: 422 INVALID_STATE_TRANSITION, shown with the server's English message (DF-003-E007). No cut-off: a cycle due minutes later is skipped, and the vendor gets no push (DF-003-F004). A delivery agent's live job stays open (DF-003-F005). |
| Screens | UI-021, UI-022 |
| Rules | DR-022, DR-023 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E002, DF-003-E003, DF-003-E004, DF-003-E005, DF-003-E006, DF-003-E011, DF-003-E012, DF-003-E017 |
| Findings | DF-003-F004, DF-003-F005 |
| Outstanding questions | Q-009: the pause cut-off, limits and maximum length, and whether the vendor is told |

### DS-030 · Resume

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Resume — Resume offered |
| Expected system response (Designed) | Paused card with Resume → Resume Service (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: Resume on the card and in the detail sheet sends `POST .../subscriptions/{id}/resume` at once, with no body and no confirmation (DF-003-E003, DF-003-E004, DF-003-E005). No Resume Service screen, route or strings exist (search DF-003-E019). |
| Source-derived reading | Inconsistent |
| Next state | The server outcome of DS-031, with no screen in between |
| Alternative branches | None |
| Error scenarios | See DS-031 |
| Screens | UI-022, UI-023 |
| Rules | DR-023, DR-024 |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E003, DF-003-E004, DF-003-E005, DF-003-E011, DF-003-E019 |
| Findings | DF-003-F003 |
| Outstanding questions | Q-009: does the vendor approve a resumed schedule, and how do unavailable slots appear? |

### DS-031 · Resume Subscription

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Resume Subscription — New schedule selected |
| Expected system response (Designed) | Resume Service → My Active Subscriptions • Alternate evidence: Resume Service → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the server locks the row and accepts only PAUSED; an ACTIVE subscription is returned unchanged. It rebuilds exactly the skipped deliveries from the next day, on the subscription's original delivery days and slot, and checks every new slot first (DF-003-E011). If all slots are free, it saves and reserves them, moves the end date to the last new date, adds the paused days, sets ACTIVE and queues a customer push. If any slot is taken, it answers 409 RESUME_CONFLICTS and commits nothing. The customer cannot choose a date, days or time (DF-003-E019). On a conflict the app shows the server's English message, and the subscription stays paused (DF-003-E007). |
| Source-derived reading | Inconsistent |
| Next state | Active card with Pause and Cancel; on a conflict, still paused with an error message |
| Alternative branches | None |
| Error scenarios | RESUME_CONFLICTS offers no alternative slot. No administrator action resumes a subscription (DF-003-E010). |
| Screens | UI-023, UI-021 |
| Rules | DR-024 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E005, DF-003-E007, DF-003-E010, DF-003-E011, DF-003-E019 |
| Findings | DF-003-F003 |
| Outstanding questions | Q-009 (resumption rules) |

### DS-032 · Open the Requests tab

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Open the Requests tab — Tab switch. same list state also underlies UI-025 |
| Expected system response (Designed) | My Active Subscriptions → Cancel before payment (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the list has two tabs, *Requests* and *Active Services*. Requests holds PENDING_VENDOR_APPROVAL, PAYMENT_REQUIRED, PAYMENT_VERIFICATION, PAYMENT_CONFIRMED, REJECTED and EXPIRED. Active Services holds everything else, including requests cancelled before activation (DF-003-E002). Request cards show the status (*Waiting for vendor*, *Payment required*, *Verifying payment*) and open the detail screen on tap. They have no *Cancel Request* or *View Details* buttons (DF-003-E002, DF-003-E003). |
| Source-derived reading | Partly consistent |
| Next state | Requests list. The cancel-before-payment dialog (UI-026) is reached from the detail screen (DS-034). |
| Alternative branches | The hub opens directly on Requests when no subscription is running. |
| Error scenarios | As DS-025 |
| Screens | UI-021, UI-026 |
| Rules | DR-028 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E002, DF-003-E003 |
| Findings | DF-003-F007 |
| Outstanding questions | — (Q-009 decides where View Details leads for each status, judged under DR-028; the tab switch is unaffected) |

### DS-033 · Cancel Request, then "Yes, Cancel Request"

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Cancel Request, then "Yes, Cancel Request" — Status "Pending Vendor Approval" • Pending vendor approval |
| Expected system response (Designed) | Cancel pending request → off-screen — request cancelled immediately • Alternate evidence: Cancel pending request → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: for a request awaiting vendor approval, the customer opens the detail screen and chooses *Manage subscription* → *Cancel subscription*. The same generic dialog appears (DF-003-E004, DF-003-E006). The server records stage BEFORE_APPROVAL, releases any reserved cycles, sets CANCELLED at once and sends a push to the customer and the vendor (DF-003-E009, DF-003-E012, DF-003-E017). No payment exists at this stage. The cancelled request then appears under Active Services (DF-003-E002). |
| Source-derived reading | Partly consistent |
| Next state | CANCELLED |
| Alternative branches | None in the app: the card has no *Cancel Request* button. |
| Error scenarios | If the vendor accepts or rejects at the same moment, both paths lock the subscription row, so the second sees the first's result (DF-003-E018). |
| Screens | UI-025 |
| Rules | DR-026, DR-028 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E002, DF-003-E004, DF-003-E006, DF-003-E009, DF-003-E012, DF-003-E017, DF-003-E018 |
| Findings | DF-003-F002, DF-003-F007 |
| Outstanding questions | Q-008: confirm the before-approval rule (immediate, no payment or refund) and its wording |

### DS-034 · Cancel Request, then "Cancel Request"

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Cancel Request, then "Cancel Request" — Status "Awaiting Payment" • Awaiting payment |
| Expected system response (Designed) | Cancel before payment → off-screen — reserved schedule released • Alternate evidence: Cancel before payment → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: for a request awaiting payment, the detail screen opens in the payment layout, with bank details, the upload and a countdown to the deadline. *Manage subscription* → *Cancel subscription* opens the generic dialog (DF-003-E004, DF-003-E006). The server records BEFORE_PAYMENT, releases the reserved cycles and locker reservations, sets CANCELLED at once and sends a push to both parties (DF-003-E009, DF-003-E012, DF-003-E017). The release matches *reserved schedule released*, but the dialog says neither that nor that there is no charge (DF-003-E020). After a receipt is uploaded (PAYMENT_VERIFICATION), the same path also records BEFORE_PAYMENT and opens no refund record (DF-001-F001). |
| Source-derived reading | Partly consistent |
| Next state | CANCELLED |
| Alternative branches | Cancellation after a receipt was uploaded (DF-001-F001) |
| Error scenarios | If the payment window passes first, the scheduled job expires the request (DF-003-E013). |
| Screens | UI-026 |
| Rules | DR-027, DR-028, DR-137 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E004, DF-003-E006, DF-003-E009, DF-003-E012, DF-003-E013, DF-003-E017, DF-003-E020 |
| Findings | DF-001-F001, DF-003-F002 |
| Outstanding questions | Q-008: how long the schedule is held before an unpaid cancellation or expiry, and which rule applies once a receipt is under review |

### DS-035 · Continue Payment

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue Payment — Awaiting payment |
| Expected system response (Designed) | Cancel before payment → Approved breakfast request and proof • Alternate evidence: Cancel before payment → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 is the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: there is no *Continue Payment* button. The dialog opens from the payment layout itself, and *Back* returns to it (DF-003-E004, DF-003-E006). From the list, a tap on the request card opens the detail screen in the payment layout. It shows *Vendor Approved Your Request!*, the vendor's bank details (returned only while payment is due), the receipt upload, and a countdown to the payment deadline, which also runs while the receipt is under review (DF-003-E006, DF-003-E014). After a rejection, a banner appears and a new upload is allowed until the deadline (DF-003-E006, DF-003-E013). |
| Source-derived reading | Partly consistent |
| Next state | Payment layout (UI-013). The upload continues in DF-001 and DF-002. |
| Alternative branches | A push about the request opens the detail screen (DF-003-E001). |
| Error scenarios | The deadline keeps running while the vendor reviews: a receipt sent on time can expire, and a rejection does not reopen the window (DF-001-F001). Upload after the deadline: 422 PAYMENT_WINDOW_EXPIRED, shown with the server's English message (DF-003-E007, DF-003-E013). |
| Screens | UI-026, UI-013 |
| Rules | DR-027, DR-137 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-003-E001, DF-003-E004, DF-003-E006, DF-003-E007, DF-003-E013, DF-003-E014 |
| Findings | DF-001-F001 |
| Outstanding questions | — (Q-008 sets the hold time. That changes the deadline shown, not the return to payment) |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-025 | UI-003 | Design 3922:230, Design 4327:373 | "Scheduled Services": "What would you like to subscribe to?" — Daily Breakfast (Popular), Dry Cleaning, "More services coming soon!": Primary screen | Approve | Unverified | Partially Collected | DF-003-E001 | Implemented in `ServicesHubScreen`: the chooser heading, Daily Breakfast with a Popular badge, Dry Cleaning and a coming-soon section. The build always includes the subscriptions card, so UI-003 and UI-004 are one screen. Not observed; visual equivalence is not claimed. |
| DS-025 | UI-021 | Design 3702:572, Design 3702:571 | "My Active Subscriptions": cards with Pause / Cancel: Primary screen | Notes only | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E014 | Implemented as `MySubscriptionsScreen`, titled *My subscriptions* (the design says *My Active Subscriptions*), with Requests and Active Services tabs. Active cards show Pause and Cancel. The card omits the locker and delivery days and counts calendar days (DF-003-F006). The verdict waits for CF-002 (balance unit). |
| DS-025 | UI-004 | Design 5147:1212, Design 5147:1213 | Same chooser plus a "My Active Subscriptions … 3 Active" card: State variant | Approve | Unverified | Partially Collected | DF-003-E001 | Implemented as `MyActiveSubscriptionsCard`: *My Active Subscriptions*, *View and manage your current subscriptions*, and an *N Active* chip for a positive count, with Arabic plural forms. The code comment cites node 5147:1213. Not observed. |
| DS-026 | UI-021 | Design 3702:572, Design 3702:571 | "My Active Subscriptions": cards with Pause / Cancel: Primary screen | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | Cancel appears on active and paused cards only. Card content as DS-025 (CF-002). |
| DS-026 | UI-024 | Design 4343:480 | "Cancel subscription?" … Keep Subscription / Send Cancellation Request: Modal | Notes only | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | Generic dialog: *Cancel subscription?* / *This can't be undone. Remaining deliveries will be cancelled.*, optional reason, *Back* / *Cancel subscription*. No acknowledgement and no request wording (DF-003-F002). Whether the modal describes a request or an immediate cancellation depends on Q-008 and CF-003. |
| DS-027 | UI-024 | Design 4343:480 | "Cancel subscription?" … Keep Subscription / Send Cancellation Request: Modal | Notes only | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | The confirm button reads *Cancel subscription* and cancels at once; nothing goes to the vendor as a request (DF-003-F001, DF-003-F002). |
| DS-028 | UI-024 | Design 4343:480 | "Cancel subscription?" … Keep Subscription / Send Cancellation Request: Modal | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | *Back* in place of *Keep Subscription*. Same modal as above (DF-003-F002). |
| DS-028 | UI-021 | Design 3702:572, Design 3702:571 | "My Active Subscriptions": cards with Pause / Cancel: Primary screen | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | The list is unchanged after *Back*. Card content as DS-025 (CF-002). |
| DS-029 | UI-021 | Design 3702:572, Design 3702:571 | "My Active Subscriptions": cards with Pause / Cancel: Primary screen | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | Pause on the card acts at once, with no confirmation (DF-003-R04). Card content as DS-025 (CF-002). |
| DS-029 | UI-022 | Design 4339:552 | Same list with tabs Requests / Active Services. second card shows Resume / Cancel: State variant | Notes only | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E006 | Paused card: badge *Paused*, Resume and Cancel; both tabs present. The remaining days keep falling during the pause (DF-003-F006). UI-022 is CF-002's evidence screen; the verdict waits for it. |
| DS-030 | UI-022 | Design 4339:552 | Same list with tabs Requests / Active Services. second card shows Resume / Cancel: State variant | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | Resume sends the request at once; no screen follows (DF-003-F003). Card content waits for CF-002. |
| DS-030 | UI-023 | Design 4345:773 | "Resume Service — Choose a new schedule for your remaining deliveries": Primary screen | Approve | Missing | Verified | DF-003-E019 | No screen, route, strings or schedule input exist; completed search (DF-003-F003). Whether the vendor approves a resumed schedule is open under Q-009. |
| DS-031 | UI-023 | Design 4345:773 | "Resume Service — Choose a new schedule for your remaining deliveries": Primary screen | Notes only | Missing | Verified | DF-003-E019 | As above. The server reuses the original days and slot. |
| DS-031 | UI-021 | Design 3702:572, Design 3702:571 | "My Active Subscriptions": cards with Pause / Cancel: Primary screen | Notes only | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E007 | After a resume the card shows Pause and Cancel again. On a conflict the list shows the server's English message. Card content waits for CF-002. |
| DS-032 | UI-021 | Design 3702:572, Design 3702:571 | "My Active Subscriptions": cards with Pause / Cancel: Primary screen | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | Requests tab: cards show status only, with no buttons (DF-003-F007). The status labels *Waiting for vendor* and *Payment required* differ from the designed *Pending Vendor Approval* and *Awaiting Payment*. |
| DS-032 | UI-026 | Design 4348:894 | Requests tab, status "Awaiting Payment". "Cancel before payment?" — Continue Payment / Cancel Request: Modal | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | Reached only from the detail screen, and as the generic dialog (DF-003-F002). The hold time is open under Q-008. |
| DS-033 | UI-025 | Design 4348:1311 | Requests tab, status "Pending Vendor Approval". "Cancel request?" — Keep Request / Yes, Cancel Request: Modal | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | The generic dialog has no *Keep Request* / *Yes, Cancel Request* and does not say the cancellation is immediate with no payment or refund (DR-026). It speaks of remaining deliveries that do not exist yet (DF-003-F002). |
| DS-034 | UI-026 | Design 4348:894 | Requests tab, status "Awaiting Payment". "Cancel before payment?" — Continue Payment / Cancel Request: Modal | Notes only | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | No *Cancel before payment?*, no statement that the schedule is released or that there is no charge (DR-027, DR-137), and no *Continue Payment* (DF-003-F002). |
| DS-035 | UI-026 | Design 4348:894 | Requests tab, status "Awaiting Payment". "Cancel before payment?" — Continue Payment / Cancel Request: Modal | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | No *Continue Payment*; *Back* returns to the payment layout the dialog was opened from. |
| DS-035 | UI-013 | Design 3460:94 | "Vendor Approved Your Request!" bank details, upload receipt, Submit Payment Proof (breakfast): Primary screen | Approve | Unverified | Partially Collected | DF-003-E006, DF-003-E014 | Implemented as `PaymentRequiredView` in the detail screen: *Vendor Approved Your Request!* (the designed title's words), the bank details card (served only while payment is due), the receipt upload, a countdown and a rejected-receipt banner. The upload itself is DF-001's and DF-002's context. Not observed. |

### Screen observations

No screenshot exists for this flow. The notes below are source-derived (Implemented) and unverified at runtime.

- **Information architecture.** The build merges UI-003 and UI-004 into one hub. UI-021 and UI-022 are one list with two tabs. UI-024, UI-025 and UI-026 are one dialog. UI-023 does not exist. Requests cancelled before activation appear under *Active Services* (DF-003-F007).
- **Language.** Every list, card, dialog and status string has an English and an Arabic entry (DF-003-E002, DF-003-E004). Server error messages for subscription codes are not translated, so an Arabic user sees English text for a resume conflict, an invalid state or an expired payment window (DF-003-E007). Right-to-left layout and text fit were not observed.
- **Confirmation states.** Pause asks for confirmation on the detail screen but not on the card. Resume never asks. Cancel always asks, with the same wording at every stage (DF-003-F002, DF-003-R04).
- **Feedback, loading and errors.** One action runs at a time; the card shows progress while it runs. A failure shows a message and keeps the list. Load failures show an offline or error state with Retry, and an empty list shows *Browse services* (DF-003-E002, DF-003-E005).
- **Status copy.** Labels are *Waiting for vendor*, *Payment required*, *Verifying payment*, *Active*, *Paused* and *Cancelled*. The design uses *Pending Vendor Approval* and *Awaiting Payment* (DF-003-E002).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-022 · An active subscription card shows status, locker, days and time, next delivery or drop-off, and remaining balance, with the actions Pause and Cancel.

| Field | Value |
|---|---|
| Requirement | An active subscription card shows status, locker, days and time, next delivery or drop-off, and remaining balance, with the actions Pause and Cancel. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Subscription Active. Figma nodes 3702:572, 3702:571 (unavailable). Product decision: should the balance count deliveries, packages or time (CF-002, Q-009, Q-021)? |
| Enforced at | Client (card), from server summary fields |
| Implementation behaviour | Implemented: the card shows the status badge, the plan duration label, and the next delivery or drop-off with its day, date and time window. It also shows *Remaining: N days*: whole days to the end date, hidden when negative. Active cards have Pause and Cancel (DF-003-E003). The server summary carries the locker name and the delivery days, which the card does not show, and no balance count (DF-003-E014). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Paused: Resume replaces Pause, and the remaining days keep falling until a resume extends the end date. Requests: no actions. |
| Consistency | The card counts days. The server keeps the number of deliveries across a pause (DF-003-E011). The detail screen's *Upcoming deliveries (N)* counts every cycle of any status (DF-003-E006). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-003-E003, DF-003-E006, DF-003-E014 |
| Rationale | The balance unit is open under CF-002 and Q-009; the rest of the rule is clear. The source is partly consistent: the locker and delivery days are missing, and the balance keeps falling during a pause (DF-003-F006). |
| Findings | DF-003-F006 |

### DR-023 · A paused subscription offers Resume in place of Pause.

| Field | Value |
|---|---|
| Requirement | A paused subscription offers Resume in place of Pause. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Subscription paused. Figma node 4339:552 (unavailable). Product decision: which status label a paused card shows (Q-009, Q-021). |
| Enforced at | Client, from the server status |
| Implementation behaviour | Implemented: Resume is offered only for PAUSED and Pause only for ACTIVE. The paused card and the detail sheet show Resume and not Pause (DF-003-E002, DF-003-E003, DF-003-E004). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | None |
| Consistency | Card and sheet agree. The label is *Paused* in both languages. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-003-E002, DF-003-E003, DF-003-E004 |
| Rationale | Q-009's open point for this rule is the paused label. It does not change that Resume replaces Pause. The source is consistent; a build 19 observation is needed to verify it. |
| Findings | — |

### DR-024 · To resume, the customer picks a new schedule for the remaining deliveries: a date, preferred days and a preferred time.

| Field | Value |
|---|---|
| Requirement | To resume, the customer picks a new schedule for the remaining deliveries: a date, preferred days and a preferred time. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer selects Resume on a paused service. Figma node 4345:773 (unavailable). Product decision: does the vendor approve a resumed schedule, and how do unavailable slots appear (Q-009)? |
| Enforced at | Not enforced: no client screen, and the server takes no schedule |
| Implementation behaviour | Implemented: Resume posts with no body. The server rebuilds the skipped deliveries on the original days and slot from the next day, or refuses with 409 RESUME_CONFLICTS (DF-003-E005, DF-003-E011). A completed search found no resume screen (DF-003-E019). |
| User-facing behaviour | Unverified: not observed in build 19. Per the source, the customer cannot choose a schedule. |
| Exceptions | On a conflict nothing changes and the subscription stays paused. |
| Consistency | The pause push promises an extended end date, and a resume does extend it. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-003-E005, DF-003-E011, DF-003-E019 |
| Rationale | Q-009 must settle vendor approval of resumed schedules and how unavailable slots appear. Whatever the answer, the source contradicts the rule: no schedule is chosen (DF-003-F003). |
| Findings | DF-003-F003 |

### DR-025 · An active cancellation is sent to the vendor for approval.

| Field | Value |
|---|---|
| Requirement | An active cancellation is sent to the vendor for approval. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Customer and vendor; when Customer selects Cancel on an active service. Figma node 4343:480 (unavailable). Product decision: who approves an active cancellation, and how is the customer told (Q-008)? CF-003. |
| Enforced at | Not enforced: the server cancels at once |
| Implementation behaviour | Implemented: the customer cancellation writes CANCELLED in one transaction. The code declares that the cancellation-pending state is never produced (DF-003-E009). The vendor's *Cancel Requests* tab lists subscriptions that are already cancelled; it has no approve or decline control (DF-003-E022). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | None |
| Consistency | The design conflicts with itself: a *Cancel Anytime* badge (UI-006) and a vendor tab with no decision control (UI-044) (CF-003). The build follows the immediate reading. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-003-E009, DF-003-E022 |
| Rationale | CF-003 and Q-008 must decide whether an active cancellation needs vendor approval. The source contradicts the rule as written (DF-003-F001). |
| Findings | DF-003-F001 |

### DR-026 · The confirmation says cancellation at Pending Vendor Approval is immediate and involves no payment or refund.

| Field | Value |
|---|---|
| Requirement | The confirmation says cancellation at Pending Vendor Approval is immediate and involves no payment or refund. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer cancels a request pending vendor approval. Figma node 4348:1311 (unavailable). Q-008. |
| Enforced at | Client (copy); server (behaviour) |
| Implementation behaviour | Implemented: the server cancels at once with stage BEFORE_APPROVAL, and no money is involved (DF-003-E009). The confirmation is the generic dialog. It says nothing about immediacy, payment or refund, and speaks of remaining deliveries (DF-003-E004, DF-003-E020). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | None |
| Consistency | The behaviour matches the rule; the wording does not. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-003-E004, DF-003-E009, DF-003-E020 |
| Rationale | Q-008 covers the before-approval rule and has not been decided; the review proposes keeping this rule as designed. The confirmation text contradicts the rule (DF-003-F002). |
| Findings | DF-003-F002 |

### DR-027 · The cancellation dialog says the reserved schedule will be released.

| Field | Value |
|---|---|
| Requirement | The cancellation dialog says the reserved schedule will be released. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer cancels an unpaid request awaiting payment. Figma node 4348:894 (unavailable). Product decision: how long is an awaiting-payment reservation held (Q-008)? |
| Enforced at | Client (copy); server (release) |
| Implementation behaviour | Implemented: cancellation releases every scheduled cycle and its locker reservations (DF-003-E012). The dialog does not say so (DF-003-E004, DF-003-E020). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | If the locker service fails to cancel a reservation, the failure is logged and ignored (NS-12). |
| Consistency | The behaviour matches the rule; the wording does not. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-003-E004, DF-003-E012, DF-003-E020 |
| Rationale | The hold time is open under Q-008. The dialog text contradicts the rule (DF-003-F002). |
| Findings | DF-003-F002 |

### DR-028 · My Services has two tabs, Requests and Active Services. Request cards show the status with "Cancel Request" and "View Details".

| Field | Value |
|---|---|
| Requirement | My Services has two tabs, Requests and Active Services. Request cards show the status with "Cancel Request" and "View Details". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens My Services. Product decision: where does View Details lead for each status (Q-009)? |
| Enforced at | Client |
| Implementation behaviour | Implemented: the two tabs exist. Request cards show the status, have no buttons, and open the detail screen on tap. Cancel is in the detail screen's *Manage subscription* sheet (DF-003-E002, DF-003-E003). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A request cancelled before activation moves to Active Services. |
| Consistency | Status labels differ from the designed wording. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-003-E002, DF-003-E003 |
| Rationale | Q-009 must decide where View Details leads for each status. The source is partly consistent: the tabs and the status exist, the card actions do not (DF-003-F007). |
| Findings | DF-003-F007 |

### DR-136 · The vendor handles any refund under its own refund policy.

| Field | Value |
|---|---|
| Requirement | The vendor handles any refund under its own refund policy. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor and customer; when Customer requests cancellation of an active service. Figma nodes 4343:480, 3702:571 (unavailable). Product decision: who decides refund eligibility and communicates the amount (Q-008)? |
| Enforced at | Outside the system (vendor); an administrator-only record exists |
| Implementation behaviour | Implemented: a customer cancellation moves no money and opens no refund record (DF-003-E009). At submission, the review screen says refunds are handled by the vendor under its policy. The cancellation dialog says nothing about refunds (DF-003-E004). An administrator's forced cancellation after payment opens an external refund case. Refund cases exist only through the admin API, with no CMS page (DF-003-E010, DF-003-E021). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A receipt under review counts as before payment (DF-001-F001). |
| Consistency | Money stays outside the platform, as designed and as declared in the code. The trace of a refund owed differs between the administrator and customer paths. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-003-E004, DF-003-E009, DF-003-E010, DF-003-E021 |
| Rationale | Q-008 must decide who sets refund eligibility and tells the customer. The source is partly consistent: the vendor owns refunds, but the customer path leaves no record (DF-001-F001). |
| Findings | DF-001-F001 |

### DR-137 · The cancellation dialog says there is no charge at that stage.

| Field | Value |
|---|---|
| Requirement | The cancellation dialog says there is no charge at that stage. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer cancels while the request awaits payment. Figma node 4348:894 (unavailable). Product decision: how long is a schedule held before an unpaid cancellation (Q-008)? |
| Enforced at | Client (copy) |
| Implementation behaviour | Implemented: the server records BEFORE_PAYMENT and charges nothing (DF-003-E009). The generic dialog has no no-charge statement (DF-003-E004, DF-003-E020). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | After a receipt is uploaded, *no charge* may not be true (DF-001-F001). |
| Consistency | The behaviour matches the rule; the wording does not. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-003-E004, DF-003-E009, DF-003-E020 |
| Rationale | The hold time and the receipt-under-review case are open under Q-008. The dialog text contradicts the rule (DF-003-F002). |
| Findings | DF-003-F002 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Customers stay in control of their subscriptions, but money handling is incomplete. A cancellation after payment, including one with a receipt under review, leaves no refund record. A receipt sent on time can expire the request, and the vendor is then told the customer did not pay. Every active cancellation bypasses the vendor's designed say. Refunds stay outside the platform, by design (DR-136) and as declared in the code. The platform's exposure is therefore trust and support load, not funds held. The bank details on UI-013 come from the vendor banking area, where SYS-F007 and SYS-F008 apply. | DF-003-E009, DF-003-E010, DF-003-E013 | DF-003-F001, DF-001-F001, SYS-F007, SYS-F008, Q-008 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The tabs, the paused card and the payment layout exist. Four designed behaviours do not: vendor approval of an active cancellation, the stage dialogs, the resume schedule screen and the request-card actions. Open decisions: Q-008 (with CF-003, CF-017) and Q-009 (with CF-002). Service subscriptions are a separate model from the locker subscriptions of DF-021 and DF-027: different tables, endpoints and CMS menu, and no personal locker subscription is required. DF-027-F004, DF-027-F005, DF-021-F003 and DF-007-F006 concern the locker model and do not apply here. Downstream, DF-006 has no approve or decline control (CF-003). | DF-003-E002, DF-003-E009, DF-003-E012, DF-003-E019, DF-003-E021, DF-003-E022 | DF-003-F001, DF-003-F002, DF-003-F003, DF-003-F007, DF-003-R01, DF-003-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Paths are short for running subscriptions. Offline and empty states exist, and the detail shows the days paused. Friction: pause from the card is one tap with no confirmation, unlike the detail screen. A resume conflict leaves the customer paused, with an English server message and no alternative. Request cards need an extra screen to reach Cancel. The same dialog speaks of deliveries on a request. Status labels differ from the design. The remaining days keep falling during a pause. Accessibility and right-to-left layout were not exercised. | DF-003-E002, DF-003-E003, DF-003-E004, DF-003-E006, DF-003-E007 | DF-003-F002, DF-003-F003, DF-003-F006, DF-003-F007, DF-003-R03, DF-003-R04 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strengths: every customer endpoint takes the user from the session principal and each service checks the owner, so there is no SYS-F013 instance (contrast DF-021-F003); guests get 401. Customer, vendor, receipt-review and expiry transitions lock the subscription row, and the entities carry versions, so SYS-F015 does not extend here. Repeats are safe by state; the app's idempotency header is ignored for these calls. Pushes go through an outbox and are sent only after commit. Weaknesses: one deadline covers both upload and review (DF-001-F001). Releasing cycles ignores live delivery-agent jobs, and the agent's door opening does not request the locker client's reservation check, so a released compartment can still be opened (DF-003-F005). A failed reservation release is swallowed. A vendor cycle update does not lock the subscription, and a version conflict has no mapped response. The app has no translations for subscription error codes. The receipt URL may be any non-empty string, analogous to DF-008-F002 and DF-001's context, and receipts are public (SYS-F014). Traffic is subject to SYS-F001 and SYS-F002. | DF-003-E008, DF-003-E011, DF-003-E012, DF-003-E013, DF-003-E016, DF-003-E017, DF-003-E018 | DF-001-F001, DF-003-F005, SYS-F001, SYS-F002, SYS-F014 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The CMS has no page for service subscriptions, refund cases or the payment-deadline extension (SYS-F004). Refund cases and administrator actions need direct API calls. No administrator action resumes or reinstates a subscription. Vendors get no push about a pause; they see it only in their lists and in the 06:00 daily count. Delivery agents are not told about a pause or cancellation (DF-003-F005). Notification templates are seeded inactive, so copy is English by default. The server's locale may not reflect the app language (DF-031-F007). | DF-003-E010, DF-003-E013, DF-003-E016, DF-003-E017, DF-003-E021 | SYS-F004, DF-003-F004, DF-003-F005, DF-031-F007, DF-003-R05 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Decide one cancellation policy per stage and carry it through the system: stage-specific dialogs, a refund record for paid stages that vendor and operations can see, and a payment window that stops running while the vendor reviews. Then show the balance in deliveries, frozen while paused, and offer a resume picker built on the existing availability check. | DF-003-E009, DF-003-E010, DF-003-E011, DF-003-E013 | DF-003-R01, DF-003-R02 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The entry needs sign-in, a backend and an existing request or subscription. The isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-003: "Services hub, *My Active Subscriptions*, signed-in customer"). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Services hub, *My Active Subscriptions* card (signed-in customer). Secondary entries: a subscription push, and a service row in the customer's locker reservations. |
| Evidence still needed | On the approved non-production backend, with a fictional customer, a fictional vendor and a fictional delivery agent: (1) the hub card with zero and several running subscriptions; (2) both tabs with a request at each stage; (3) the cancellation dialog at pending approval, awaiting payment, receipt under review, active and paused, with the server state, vendor list and pushes that follow; (4) pause from the card and from the detail; (5) resume with a free slot and with a taken slot; (6) a receipt sent on time with a late vendor review; (7) a rejection near the deadline; (8) a pause or cancellation after an agent collected the goods. All in English and Arabic. |

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06). Nodes kept: Design 3922:230, 4327:373 (UI-003); 5147:1212, 5147:1213 (UI-004); 3702:572, 3702:571 (UI-021); 4339:552 (UI-022); 4345:773 (UI-023); 4343:480 (UI-024); 4348:1311 (UI-025); 4348:894 (UI-026); 3460:94 (UI-013) | — | — | Designed transitions are canvas annotations or inferred | — |
| All | APK | Unverified: not reachable without sign-in, a backend and an existing request or subscription; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-025 | Flutter | [`MyActiveSubscriptionsCard` services_hub_screen.dart:76-97](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L76-L97) | `MyActiveSubscriptionsCard` | 76-97 | The hub card opens the list on Active Services when the running count is positive, otherwise on Requests | DF-003-E001 |
| DS-025 | Flutter | [`showPopularBadge` services_hub_screen.dart:104-130](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L104-L130) | `showPopularBadge` | 104-130 | Chooser cards: Daily Breakfast with the Popular badge, Dry Cleaning | DF-003-E001 |
| DS-025 | Flutter | [`showChip` my_active_subscriptions_card.dart:28-56](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/widgets/my_active_subscriptions_card.dart#L28-L56) | `showChip` | 28-56 | The card always renders; the *N Active* chip appears only for a positive count | DF-003-E001 |
| DS-025 | Flutter | [`activeSubscriptionsChipKey` my_active_subscriptions_card.dart:15-26](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/widgets/my_active_subscriptions_card.dart#L15-L26) | `activeSubscriptionsChipKey` | 15-26 | Arabic plural categories for the chip | DF-003-E001 |
| DS-025 | Flutter | [`myServiceSubscriptionsScreen` app_router.dart:1024-1040](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1024-L1040) | `myServiceSubscriptionsScreen` | 1024-1040 | List route; default tab Requests | DF-003-E001 |
| — | Flutter | [`myServiceSubscriptionsScreen` customer_order_flow.dart:202-214](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/customer_order_flow.dart#L202-L214) | `myServiceSubscriptionsScreen` | 202-214 | A service row in the locker reservations opens the detail, or the list when no ID is sent | DF-003-E001 |
| — | Flutter | [`service_subscription` notification_navigation.dart:222-231](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L222-L231) | `service_subscription` | 222-231 | A subscription push opens the detail | DF-003-E001 |
| DS-025 | Flutter | [`MySubscriptionsScreen` my_subscriptions_screen.dart:18-26](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart#L18-L26) | `MySubscriptionsScreen` | 18-26 | List screen with its initial tab | DF-003-E002 |
| DS-025 | Flutter | [`_buildError` my_subscriptions_screen.dart:86-119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart#L86-L119) | `_buildError` | 86-119 | Offline or error message with Retry | DF-003-E002 |
| DS-025 | Flutter | [`_buildEmpty` my_subscriptions_screen.dart:203-234](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart#L203-L234) | `_buildEmpty` | 203-234 | Empty state | DF-003-E002 |
| DS-025 | Flutter | [`filtered` my_subscriptions_state.dart:61-75](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/bloc/my_subscriptions_state.dart#L61-L75) | `filtered` | 61-75 | Running count (ACTIVE, PAUSED); Requests versus Active Services | DF-003-E002 |
| DS-025 | Flutter | [`_daysLeft` subscription_card.dart:48-53](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/widgets/subscription_card.dart#L48-L53) | `_daysLeft` | 48-53 | Balance: whole days to the end date, hidden when negative | DF-003-E003 |
| DS-025 | Flutter | [`my_subscriptions_remaining_days` subscription_card.dart:177-186](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/widgets/subscription_card.dart#L177-L186) | `my_subscriptions_remaining_days` | 177-186 | *Remaining: N days* column | DF-003-E003 |
| DS-025 | Flutter | [`my_subscriptions_remaining_days` en.json:1755-1769](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1755-L1769) | `my_subscriptions_remaining_days` | 1755-1769 | List copy, including *My subscriptions* and *{days} days* | DF-003-E003 |
| DS-025 | API | [`getMyServiceSubscriptions` alababee_api.dart:1420-1455](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1420-L1455) | `getMyServiceSubscriptions` | 1420-1455 | List, detail, upload, cancel, pause and resume calls. The app sends a user-ID header that the server ignores. Traffic is subject to SYS-F001 and SYS-F002 | DF-003-E005 |
| DS-025 | Backend | [`mySubscriptions` ServiceSubscriptionController.kt:72-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L72-L80) | `mySubscriptions` | 72-80 | List for the session user, with an optional status filter | DF-003-E008 |
| DS-025 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:13-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L13-L37) | `resolveArgument` | 13-37 | User from the session principal; guests get 401. Declared: replaces the previously trusted header | DF-003-E008 |
| DS-025 | Backend | [`detail` SubscriptionRequestService.kt:153-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L153-L184) | `detail` | 153-184 | List by user. Detail with owner check, bank details only while payable, access code only for delivered cycles | DF-003-E014 |
| DS-025 | Backend | [`toSummary` SubscriptionServiceMappers.kt:425-479](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L425-L479) | `toSummary` | 425-479 | Summary: next cycle, locker name and delivery days; no balance count | DF-003-E014 |
| DS-025 | DB | [`service_subscriptions` V81__service_subscriptions.sql:5](../../local/source/3lababee-new/src/main/resources/db/migration/V81__service_subscriptions.sql#L5) | `service_subscriptions` | 5 | Subscription table | DF-003-E009 |
| DS-026 | Flutter | [`_buildLoaded` my_subscriptions_screen.dart:121-201](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart#L121-L201) | `_buildLoaded` | 121-201 | Card tap opens the detail; Pause and Resume act at once; Cancel opens the dialog | DF-003-E002 |
| DS-026 | Flutter | [`showPause` subscription_card.dart:90-95](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/widgets/subscription_card.dart#L90-L95) | `showPause` | 90-95 | Cancel appears only together with Pause or Resume | DF-003-E003 |
| DS-026 | Flutter | [`_confirmCancel` my_subscriptions_screen.dart:267-321](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart#L267-L321) | `_confirmCancel` | 267-321 | One dialog for every status, with an optional reason | DF-003-E004 |
| DS-026 | Flutter | [`_promptCancelReason` subscription_actions_sheet.dart:124-170](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/subscription_actions_sheet.dart#L124-L170) | `_promptCancelReason` | 124-170 | The same dialog from the detail sheet | DF-003-E004 |
| DS-026 | Flutter | [`subscription_detail_cancel_confirm` en.json:2487-2511](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2487-L2511) | `subscription_detail_cancel_confirm` | 2487-2511 | Dialog and action copy | DF-003-E004 |
| DS-026 | Flutter | [`subscription_detail_cancel_confirm` ar.json:2499](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L2499) | `subscription_detail_cancel_confirm` | 2499 | Arabic equivalent | DF-003-E004 |
| DS-026 | Flutter | Searched: none of the designed cancellation strings exist (search record DF-003-E020) | — | — | UI-024, UI-025 and UI-026 wording absent | DF-003-E020 |
| DS-027 | Flutter | [`_runSubscriptionAction` my_subscriptions_bloc.dart:144-177](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/bloc/my_subscriptions_bloc.dart#L144-L177) | `_runSubscriptionAction` | 144-177 | One action at a time; failure message; reload on success | DF-003-E005 |
| DS-027 | API | [`cancelServiceSubscription` alababee_api.dart:1420-1455](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1420-L1455) | `cancelServiceSubscription` | 1420-1455 | POST cancel with the reason and an idempotency header | DF-003-E005 |
| DS-027 | Backend | [`cancel` ServiceSubscriptionController.kt:104-113](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L104-L113) | `cancel` | 104-113 | Declared: after payment, the refund is handled per vendor policy | DF-003-E008 |
| DS-027 | Backend | [`cancel` SubscriptionRequestService.kt:190-247](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L190-L247) | `cancel` | 190-247 | Lock, owner check, stage, release, CANCELLED at once, pushes | DF-003-E009 |
| DS-027 | Backend | [`CANCELLATION_PENDING` SubscriptionSpecStatusMapper.kt:7-17](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionSpecStatusMapper.kt#L7-L17) | `CANCELLATION_PENDING` | 7-17 | Declared: the cancellation-pending state is intentionally never produced | DF-003-E009 |
| DS-027 | Backend | [`SubscriptionStateMachine` SubscriptionStateMachine.kt:10-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionStateMachine.kt#L10-L60) | `SubscriptionStateMachine` | 10-60 | ACTIVE and PAUSED go to CANCELLED directly; ACTIVE to PAUSED and back | DF-003-E011 |
| DS-027 | Backend | [`releaseCycles` CycleReservationOrchestrator.kt:108-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L108-L121) | `releaseCycles` | 108-121 | Only SCHEDULED cycles change; reservations cancelled; no agent job checked | DF-003-E012 |
| DS-027 | Backend | [`safeCancel` CycleReservationOrchestrator.kt:209-216](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L209-L216) | `safeCancel` | 209-216 | A release failure is logged and ignored | DF-003-E012 |
| DS-027 | Backend | [`CycleStateMachine` SubscriptionStateMachine.kt:68-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionStateMachine.kt#L68-L104) | `CycleStateMachine` | 68-104 | No move out of CANCELLED or SKIPPED_PAUSED. A breakfast cycle stays SCHEDULED until delivered | DF-003-E012 |
| DS-027 | Backend | [`applyForceCancel` SubscriptionAdminActionService.kt:169-227](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminActionService.kt#L169-L227) | `applyForceCancel` | 169-227 | The administrator path opens an external refund case after payment | DF-003-E010 |
| DS-027 | Backend | [`openRefundCase` SubscriptionAdminOpsService.kt:400-422](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminOpsService.kt#L400-L422) | `openRefundCase` | 400-422 | Refund case opened manually | DF-003-E010 |
| DS-027 | Backend | [`refundCases` SubscriptionServiceAdminOpsController.kt:126-155](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceAdminOpsController.kt#L126-L155) | `refundCases` | 126-155 | Admin refund-case API; no mobile or CMS caller | DF-003-E010 |
| DS-027 | Backend | [`RefundCaseStatus` SubscriptionEnums.kt:179-192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L179-L192) | `RefundCaseStatus` | 179-192 | Declared: money always moves outside 3lababee | DF-003-E010 |
| DS-027 | DB | [`service_refund_cases` V88__subscription_admin_ops.sql:14](../../local/source/3lababee-new/src/main/resources/db/migration/V88__subscription_admin_ops.sql#L14) | `service_refund_cases` | 14 | Refund-case table | DF-003-E010 |
| DS-027 | Backend | [`requireBeforePickup` ServiceCycleDeliveryService.kt:203-232](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L203-L232) | `requireBeforePickup` | 203-232 | The vendor cannot take a leg back after pickup | DF-003-E016 |
| DS-027 | Backend | [`openLocker` ServiceCycleDeliveryService.kt:340-389](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L340-L389) | `openLocker` | 340-389 | The door opening reads the reservation's code without checking the reservation's status | DF-003-E016 |
| DS-027 | Backend | [`validateStrictCollectionGrant` LockerServiceClientImpl.kt:178-224](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L178-L224) | `validateStrictCollectionGrant` | 178-224 | The reservation's status is checked only for a collection that requests strict custody; the agent's opening does not request it | DF-003-E023 |
| DS-027 | Backend | [`applyCycleTransition` ServiceCycleDeliveryService.kt:399-445](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L399-L445) | `applyCycleTransition` | 399-445 | Completion goes through the cycle state machine | DF-003-E016 |
| DS-027 | Backend | [`reportFailure` ServiceCycleDeliveryService.kt:452-498](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L452-L498) | `reportFailure` | 452-498 | The agent's only exit is to report a problem | DF-003-E016 |
| DS-027 | Backend | [`returnToStore` ServiceCycleDeliveryService.kt:526-546](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L526-L546) | `returnToStore` | 526-546 | Then the agent returns the goods to the store | DF-003-E016 |
| DS-027 | Flutter | [`_tabLabelKeys` vendor_requests_screen.dart:23-29](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart#L23-L29) | `_tabLabelKeys` | 23-29 | The vendor tab for CANCELLED subscriptions (DF-006) | DF-003-E022 |
| DS-027 | Flutter | [`vendor_requests_tab_cancelled` en.json:3031](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3031) | `vendor_requests_tab_cancelled` | 3031 | Labelled *Cancel Requests* | DF-003-E022 |
| DS-027 | External | [`VENDOR_SUBSCRIPTION_CANCELLED` AppPushEventType.kt:121-165](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L121-L165) | `VENDOR_SUBSCRIPTION_CANCELLED` | 121-165 | Customer, agent and vendor subscription events; no vendor event for a pause or resume | DF-003-E017 |
| DS-027 | External | [`enqueue` SubscriptionServiceNotifications.kt:91-111](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/notifications/SubscriptionServiceNotifications.kt#L91-L111) | `enqueue` | 91-111 | Pushes queued in an outbox inside the transaction | DF-003-E017 |
| DS-027 | External | [`deliver` SubscriptionPushDispatcher.kt:36-69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/notifications/SubscriptionPushDispatcher.kt#L36-L69) | `deliver` | 36-69 | Delivery after commit, with retries | DF-003-E017 |
| DS-028 | Flutter | [`_confirmCancel` my_subscriptions_screen.dart:267-321](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart#L267-L321) | `_confirmCancel` | 267-321 | *Back* closes the dialog; nothing is sent | DF-003-E004 |
| DS-029 | Flutter | [`showSubscriptionActionsSheet` subscription_actions_sheet.dart:12-93](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/subscription_actions_sheet.dart#L12-L93) | `showSubscriptionActionsSheet` | 12-93 | Detail sheet: Pause asks for confirmation; Resume and Renew act at once | DF-003-E004 |
| DS-029 | Flutter | [`canCancelSubscription` subscription_status_helpers.dart:199-212](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_status_helpers.dart#L199-L212) | `canCancelSubscription` | 199-212 | Pause for ACTIVE, Resume for PAUSED, Cancel for any known non-terminal status | DF-003-E002 |
| DS-029 | Flutter | [`subscription_detail_paused_extended` subscription_detail_screen.dart:504-515](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart#L504-L515) | `subscription_detail_paused_extended` | 504-515 | Paused banner with the days paused | DF-003-E006 |
| DS-029 | API | [`pauseServiceSubscription` alababee_api.dart:1420-1455](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1420-L1455) | `pauseServiceSubscription` | 1420-1455 | POST pause, no body | DF-003-E005 |
| DS-029 | Backend | [`pause` ServiceSubscriptionController.kt:115-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L115-L135) | `pause` | 115-135 | Pause and resume handlers | DF-003-E008 |
| DS-029 | Backend | [`pause` SubscriptionLifecycleService.kt:50-82](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L50-L82) | `pause` | 50-82 | ACTIVE only; skips cycles whose slot starts after now; customer push only | DF-003-E011 |
| DS-029 | Backend | [`pausedDaysTotal` ServiceSubscription.kt:118-147](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L118-L147) | `pausedDaysTotal` | 118-147 | Payment deadline, pause time, paused days, cancellation stage and reason | DF-003-E011 |
| DS-029 | Backend | [`completeEnded` SubscriptionServiceScheduledJobs.kt:128-148](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L128-L148) | `completeEnded` | 128-148 | Ending-soon and completion jobs act on ACTIVE only | DF-003-E015 |
| DS-029 | Backend | [`completeIfEnded` SubscriptionLifecycleService.kt:212-238](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L212-L238) | `completeIfEnded` | 212-238 | Completion requires ACTIVE | DF-003-E015 |
| DS-029 | External | [`SUBSCRIPTION_PAUSED` AppPushEventType.kt:121-165](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L121-L165) | `SUBSCRIPTION_PAUSED` | 121-165 | *Your end date will be extended.* | DF-003-E017 |
| DS-029 | DB | [`service_cycles` V81__service_subscriptions.sql:76](../../local/source/3lababee-new/src/main/resources/db/migration/V81__service_subscriptions.sql#L76) | `service_cycles` | 76 | Cycle table | DF-003-E012 |
| DS-030 | Flutter | [`showResume` subscription_card.dart:190-226](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/widgets/subscription_card.dart#L190-L226) | `showResume` | 190-226 | Resume or Pause button, and Cancel, on the card | DF-003-E003 |
| DS-030 | Flutter | [`ResumeSubscriptionEvent` subscription_actions_sheet.dart:46-58](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/subscription_actions_sheet.dart#L46-L58) | `ResumeSubscriptionEvent` | 46-58 | Resume dispatched at once from the sheet | DF-003-E004 |
| DS-030 | API | [`resumeServiceSubscription` alababee_api.dart:1420-1455](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1420-L1455) | `resumeServiceSubscription` | 1420-1455 | POST resume with no body | DF-003-E005 |
| DS-030 | Backend | [`resume` ServiceSubscriptionController.kt:115-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L115-L135) | `resume` | 115-135 | No request body; 409 RESUME_CONFLICTS | DF-003-E008 |
| DS-030 | Flutter | Searched: no resume schedule screen, route, strings or input (search record DF-003-E019) | — | — | UI-023 not implemented | DF-003-E019 |
| DS-031 | Backend | [`resume` SubscriptionLifecycleService.kt:84-210](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L84-L210) | `resume` | 84-210 | PAUSED only; rebuild, check, reserve, extend the end date, push | DF-003-E011 |
| DS-031 | Backend | [`deliverySlot` SubscriptionLifecycleService.kt:98-109](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L98-L109) | `deliverySlot` | 98-109 | The original slot is reused | DF-003-E011 |
| DS-031 | Backend | [`RESUME_CONFLICTS` SubscriptionLifecycleService.kt:140-166](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L140-L166) | `RESUME_CONFLICTS` | 140-166 | From the next day, on the original days; any conflict commits nothing | DF-003-E011 |
| DS-031 | Flutter | [`_isStableErrorCode` api_error_message.dart:155-193](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L155-L193) | `_isStableErrorCode` | 155-193 | No subscription error codes, so the server's message is shown | DF-003-E007 |
| DS-031 | Flutter | [`apiErrorMessage` api_error_message.dart:60-112](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L60-L112) | `apiErrorMessage` | 60-112 | Offline, timeout and server messages | DF-003-E007 |
| DS-032 | Flutter | [`isSubscriptionRequestStage` subscription_status_helpers.dart:47-63](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_status_helpers.dart#L47-L63) | `isSubscriptionRequestStage` | 47-63 | Request statuses; CANCELLED is excluded | DF-003-E002 |
| DS-032 | Flutter | [`subscription_status_pending_vendor_approval` en.json:2644-2653](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2644-L2653) | `subscription_status_pending_vendor_approval` | 2644-2653 | Status labels | DF-003-E002 |
| DS-033 | Flutter | [`showSubscriptionActionsSheet` subscription_detail_screen.dart:329-351](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart#L329-L351) | `showSubscriptionActionsSheet` | 329-351 | *Manage subscription* opens the sheet whenever an action exists, also on the payment layout | DF-003-E006 |
| DS-033 | Backend | [`BEFORE_APPROVAL` SubscriptionRequestService.kt:203-213](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L203-L213) | `BEFORE_APPROVAL` | 203-213 | Stage mapping; a receipt under review counts as before payment | DF-003-E009 |
| DS-034 | Flutter | [`_showsPaymentRequiredLayout` subscription_detail_screen.dart:41-49](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart#L41-L49) | `_showsPaymentRequiredLayout` | 41-49 | Payment layout while an upload is expected | DF-003-E006 |
| DS-034 | Backend | [`CancellationStage` SubscriptionEnums.kt:153-157](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L153-L157) | `CancellationStage` | 153-157 | The three recorded stages | DF-003-E009 |
| DS-035 | Flutter | [`PaymentRequiredView` subscription_detail_screen.dart:226-237](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart#L226-L237) | `PaymentRequiredView` | 226-237 | The detail screen renders UI-013 | DF-003-E006 |
| DS-035 | Flutter | [`DeadlineCountdown` payment_required_view.dart:93-108](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L93-L108) | `DeadlineCountdown` | 93-108 | Countdown to the payment deadline | DF-003-E006 |
| DS-035 | Flutter | [`isRejectedProofStatus` payment_required_view.dart:126-127](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L126-L127) | `isRejectedProofStatus` | 126-127 | Rejected-receipt banner | DF-003-E006 |
| DS-035 | Flutter | [`activeDeadlineFor` subscription_status_helpers.dart:238-252](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_status_helpers.dart#L238-L252) | `activeDeadlineFor` | 238-252 | The countdown also runs during verification | DF-003-E006 |
| DS-035 | Flutter | [`_onUploadProof` subscription_detail_bloc.dart:129-171](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart#L129-L171) | `_onUploadProof` | 129-171 | Generic file upload, then the receipt call | DF-003-E006 |
| DS-035 | Flutter | [`subscription_payment_approved_title` en.json:2529](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2529) | `subscription_payment_approved_title` | 2529 | *Vendor Approved Your Request!* | DF-003-E006 |
| DS-035 | Backend | [`uploadProof` ServiceSubscriptionController.kt:82-102](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L82-L102) | `uploadProof` | 82-102 | Detail and receipt-upload handlers | DF-003-E008 |
| DS-035 | Backend | [`bankDetailsIfPayable` SubscriptionServiceMappers.kt:591-599](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L591-L599) | `bankDetailsIfPayable` | 591-599 | Bank details only while payment is due | DF-003-E014 |
| DS-035 | Backend | [`upload` PaymentProofService.kt:46-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L46-L106) | `upload` | 46-106 | Lock, owner, status and deadline checks; any non-empty image URL accepted | DF-003-E013 |
| DS-035 | Backend | [`reject` PaymentProofService.kt:174-218](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L174-L218) | `reject` | 174-218 | The request stays in verification; the deadline is not extended | DF-003-E013 |
| DS-035 | Backend | [`expirePayments` SubscriptionServiceScheduledJobs.kt:91-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L91-L104) | `expirePayments` | 91-104 | Runs every five minutes; includes PAYMENT_VERIFICATION | DF-003-E013 |
| DS-035 | Backend | [`expireOne` SubscriptionJobWorkers.kt:35-64](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionJobWorkers.kt#L35-L64) | `expireOne` | 35-64 | Does not check for a receipt awaiting review | DF-003-E013 |
| DS-035 | Backend | [`paymentUploadSlaHours` SubscriptionServiceConfiguration.kt:9-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionServiceConfiguration.kt#L9-L40) | `paymentUploadSlaHours` | 9-40 | 24 hours by default | DF-003-E013 |
| DS-035 | Backend | [`paymentDeadlineAt` VendorDecisionService.kt:180](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L180) | `paymentDeadlineAt` | 180 | The deadline is set at vendor acceptance | DF-003-E013 |
| DS-035 | Backend | [`EXTEND_PAYMENT_DEADLINE` SubscriptionAdminActionService.kt:270-298](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminActionService.kt#L270-L298) | `EXTEND_PAYMENT_DEADLINE` | 270-298 | Administrator extension while payment is pending; API only | DF-003-E013 |
| — | Backend | [`renewPrefill` SubscriptionRequestService.kt:254-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L254-L288) | `renewPrefill` | 254-288 | Renewal starts a new request; CANCELLED is not renewable | DF-003-E015 |
| — | Backend | [`SubscriptionDurationType` SubscriptionEnums.kt:61-75](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L61-L75) | `SubscriptionDurationType` | 61-75 | Plan durations | DF-003-E015 |
| — | Backend | [`lockerSubscriptionRequired` SubscriptionValidationService.kt:120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L120) | `lockerSubscriptionRequired` | 120 | No personal locker subscription required; separate from DF-021 and DF-027 | DF-003-E012 |
| — | Backend | [`SubscriptionServiceExceptionHandler` SubscriptionServiceExceptions.kt:62-125](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/exception/SubscriptionServiceExceptions.kt#L62-L125) | `SubscriptionServiceExceptionHandler` | 62-125 | 404, 422, 409 with the conflict list, 403 | DF-003-E018 |
| — | Backend | [`OptimisticLockException` GlobalExceptionHandler.kt:432-440](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L432-L440) | `OptimisticLockException` | 432-440 | Only the JPA exception is mapped, with a cart message | DF-003-E018 |
| — | Backend | [`Version` ServiceSubscription.kt:170-172](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L170-L172) | `Version` | 170-172 | Optimistic version on the subscription | DF-003-E018 |
| — | Backend | [`Version` ServiceCycle.kt:82-84](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceCycle.kt#L82-L84) | `Version` | 82-84 | Optimistic version on the cycle | DF-003-E018 |
| — | Backend | [`updateCycleStatus` VendorOperationsService.kt:145-169](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L145-L169) | `updateCycleStatus` | 145-169 | The vendor cycle update loads the cycle without locking the subscription | DF-003-E018 |
| — | Backend | [`accept` VendorDecisionService.kt:150-205](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L150-L205) | `accept` | 150-205 | Vendor accept and reject lock the subscription row | DF-003-E018 |
| — | External | [`notifySubscriptionEvent` AppPushNotificationService.kt:711-736](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L711-L736) | `notifySubscriptionEvent` | 711-736 | Default copy unless an active template applies | DF-003-E017 |
| — | External | [`dispatch` AppPushNotificationService.kt:1024-1047](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L1024-L1047) | `dispatch` | 1024-1047 | Template chosen by the recipient's stored locale | DF-003-E017 |
| — | DB | [`notification_templates` V84__subscription_notification_templates.sql:1-6](../../local/source/3lababee-new/src/main/resources/db/migration/V84__subscription_notification_templates.sql#L1-L6) | `notification_templates` | 1-6 | Templates seeded inactive; Arabic falls back to English | DF-003-E017 |
| All | CMS | Searched: no CMS page, component or service calls `/api/v1/subscription-services` or the admin refund-case routes. Confirms the recorded search; cited as SYS-F004 | — | — | Recorded search, re-run | DF-003-E021 |
| All | CMS | [`locker-subscriptions` Sidebar.tsx:105-114](../../local/source/3lababee-cms-portal-only/src/presentation/components/Sidebar.tsx#L105-L114) | `locker-subscriptions` | 105-114 | The menu has only locker subscriptions and user (locker) subscriptions | DF-003-E021 |
| All | Device | Not applicable to DS-025 to DS-035: no locker gateway call within the steps. A consequence outside the steps: a delivery agent's door opening after a release (DF-003-F005, NS-11) | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Double tap on Pause, Resume or Cancel | DS-027, DS-029, DS-030 | Concurrency | Source-derived | One action | Handlers drop events while one runs, and the list ignores actions while one is in flight. The server treats a repeat as no change: PAUSED stays, ACTIVE stays, a terminal status is returned as is | Partially Collected | DF-003-E005, DF-003-E009, DF-003-E011 | — |
| NS-2 Response lost after the server applied the action | DS-027, DS-029, DS-031 | Timeout | Source-derived | A safe retry and the true state shown | The app shows a network message. A retry changes nothing because of the stored state; the app's idempotency header is ignored for these calls. The list reloads after a successful retry | Partially Collected | DF-003-E005, DF-003-E007, DF-003-E009, DF-003-E011 | — |
| NS-3 No network when the list opens | DS-025 | Offline | Source-derived | A clear message and a retry | Error state with an offline message and Retry. Not observed | Partially Collected | DF-003-E002 | — |
| NS-4 Original slot taken during the pause | DS-031 | Conflict | Source-derived | The customer can choose another schedule | 409 RESUME_CONFLICTS; nothing is committed. The server's English message is shown and the subscription stays paused, with no alternative offered | Partially Collected | DF-003-E007, DF-003-E011 | DF-003-F003 |
| NS-5 Customer cancels while the vendor reviews the receipt | DS-034 | Concurrency | Source-derived | One outcome, with the money traced | Both paths lock the subscription row. If the cancellation comes first, the review is refused because the status changed. If the review comes first, the later cancellation is recorded after payment, with no refund record | Partially Collected | DF-003-E009, DF-003-E013, DF-003-E018 | DF-001-F001 |
| NS-6 Cancel after uploading a receipt, before review | DS-034 | Money | Source-derived | Treated as possibly paid | Recorded BEFORE_PAYMENT, with no refund record. The vendor push carries only the reason | Partially Collected | DF-003-E009, DF-003-E010, DF-003-E017 | DF-001-F001 |
| NS-7 Receipt sent on time, vendor reviews after the deadline | DS-035 | Timeout | Source-derived | The request is kept until the vendor decides | The job expires the request, releases the schedule and tells the vendor the customer did not pay | Partially Collected | DF-003-E013, DF-003-E017 | DF-001-F001 |
| NS-8 Receipt rejected shortly before the deadline | DS-035 | Validation | Source-derived | Time to correct the receipt | A new upload is allowed only until the original deadline; after it, 422 PAYMENT_WINDOW_EXPIRED in English | Partially Collected | DF-003-E007, DF-003-E013 | DF-001-F001 |
| NS-9 Pause minutes before a delivery slot | DS-029 | Business rule | Source-derived | A cut-off protects a committed cycle | Every cycle whose slot starts after now is skipped; the vendor gets no push | Partially Collected | DF-003-E011, DF-003-E017 | DF-003-F004 |
| NS-10 Pause or cancel after a delivery agent was assigned or collected the goods | DS-027, DS-029 | State transition | Source-derived | The job ends and the agent is told | The job stays live and completion is refused. The vendor cannot take the leg back after pickup. The agent can only report a problem and return the goods. No push is sent | Partially Collected | DF-003-E012, DF-003-E016 | DF-003-F005 |
| NS-11 The agent opens the locker for a released cycle | DS-027, DS-029 | Physical access | Source-derived | The door stays closed | The service reads the reservation's code without checking its status, and the locker client checks the reservation's status only for a strict collection, which this call does not request: the door opens. The board's response was not observed | Verified | DF-003-E016, DF-003-E023 | DF-003-F005 |
| NS-12 Locker service unavailable while reservations are released | DS-027, DS-029, DS-034 | External | Source-derived | The release is retried or flagged | The failure is logged and ignored; the code assumes the reservation expires anyway. Unverified: whether the slot stays blocked until then | Partially Collected | DF-003-E012 | — |
| NS-13 Vendor updates a cycle while the customer pauses or cancels | DS-027, DS-029 | Concurrency | Source-derived | One outcome and a clear message | The vendor path loads the cycle without locking the subscription. The cycle version makes one write fail. No handler maps that failure, so the response is likely a generic error (unverified) | Partially Collected | DF-003-E018 | — |
| NS-14 Another user's subscription ID | DS-025, DS-027, DS-029, DS-031 | Permission | Source-derived | Refused | 403 NOT_SUBSCRIPTION_OWNER. Identity comes from the session; the header the app sends is ignored. Not an instance of SYS-F013 (contrast DF-021-F003) | Partially Collected | DF-003-E008, DF-003-E009, DF-003-E014 | — |
| NS-15 Guest session | DS-025 | Permission | Source-derived | Sign-in required | 401 from the identity resolver | Partially Collected | DF-003-E008 | — |
| NS-16 Subscription left paused | DS-029 | Business rule | Source-derived | A maximum pause or a reminder | No limit and no job. The completion and ending-soon jobs act on ACTIVE only | Partially Collected | DF-003-E011, DF-003-E015 | DF-003-F004 |
| NS-17 Cancel a request awaiting vendor approval | DS-033 | State transition | Source-derived | Immediate, no money, and the result clear in the list | Immediate, stage BEFORE_APPROVAL, vendor push. The card moves to Active Services | Partially Collected | DF-003-E002, DF-003-E009 | DF-003-F007 |
| NS-18 Push not delivered, or Arabic user | DS-027, DS-029, DS-031 | Notification | Source-derived | Delivered in the user's language | The outbox retries. Copy is English unless an Arabic template is active, and templates are seeded inactive. The stored locale may not reflect the app language (DF-031-F007) | Partially Collected | DF-003-E017 | — |
| NS-19 Arabic layout, large text and TalkBack on the list and dialogs | DS-025, DS-026, DS-032 | Accessibility | Unverified | Readable, mirrored and operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-003-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart:70-130`; `lib/presentation/screens/services_flow/services_hub/widgets/my_active_subscriptions_card.dart:13-56`; `lib/application/app_router.dart:1024-1056`; `lib/utils/customer_order_flow.dart:202-214`; `lib/application/notification_navigation.dart:222-231`; `lib/presentation/screens/services_flow/subscription_setup/subscription_submitted_screen.dart:17-27` | 2026-12-24 | Yes | DS-025, DS-035, UI-003, UI-004 |
| DF-003-E002 | Source citation | Flutter | mobile: `lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart:18-234`; `lib/presentation/screens/services_flow/my_subscriptions/bloc/my_subscriptions_state.dart:5, 56-75`; `lib/presentation/screens/services_flow/subscription_status_helpers.dart:47-77, 88-148, 199-212`; `assets/translations/en.json:1755-1769, 2644-2653` | 2026-12-24 | Yes | DS-025, DS-026, DS-029, DS-032, DS-033, UI-021, UI-022, DR-023, DR-028, AC-1, DF-003-F007 |
| DF-003-E003 | Source citation | Flutter | mobile: `lib/presentation/screens/services_flow/my_subscriptions/widgets/subscription_card.dart:22-232`; `assets/translations/en.json:1755-1769`; `assets/translations/ar.json:1767` | 2026-12-24 | Yes | DS-026, DS-029, DS-030, DS-032, UI-021, UI-022, DR-022, DR-023, DR-028, CF-002, AC-1, DF-003-F006, DF-003-F007 |
| DF-003-E004 | Source citation | Flutter | mobile: `lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart:185-193, 267-321`; `lib/presentation/screens/services_flow/subscription_detail/widgets/subscription_actions_sheet.dart:12-170`; `assets/translations/en.json:93, 2487-2511, 2566`; `assets/translations/ar.json:2487-2511` | 2026-12-24 | Yes | DS-026, DS-028, DS-029, DS-030, DS-033, DS-034, DS-035, UI-024, UI-025, UI-026, DR-023, DR-026, DR-027, DR-136, DR-137, AC-3, DF-003-F002 |
| DF-003-E005 | Source citation | Flutter, API | mobile: `lib/presentation/screens/services_flow/my_subscriptions/bloc/my_subscriptions_bloc.dart:18-177`; `lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart:174-214`; `lib/data/repository/subscription_services_repository_imp.dart:161-271`; `lib/data/api_services/alababee_api.dart:1420-1457` | 2026-12-24 | Yes | DS-025, DS-027, DS-029, DS-030, DS-031, DR-024, AC-2, DF-003-F003 |
| DF-003-E006 | Source citation | Flutter | mobile: `lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart:41-49, 198-545`; `lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart:24-127`; `lib/presentation/screens/services_flow/subscription_detail/widgets/subscription_cycles_list.dart:56-60`; `lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart:129-171`; `lib/presentation/screens/services_flow/subscription_status_helpers.dart:225-252, 317-324`; `assets/translations/en.json:2508-2511, 2529` | 2026-12-24 | Yes | DS-029, DS-033, DS-034, DS-035, UI-013, UI-022, DR-022, DF-001-F001 |
| DF-003-E007 | Source citation | Flutter | mobile: `lib/utils/api_error_message.dart:60-193` | 2026-12-24 | Yes | DS-031, DS-035, UI-021, DF-003-F003 |
| DF-003-E008 | Source citation | Backend | backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:72-164`; `main/config/CurrentUserIdArgumentResolver.kt:13-37` | 2026-12-24 | Yes | DS-025, DS-027 |
| DF-003-E009 | Source citation | Backend, DB | backend: `main/subscriptionservices/service/SubscriptionRequestService.kt:190-247`; `main/subscriptionservices/domain/SubscriptionEnums.kt:36-51, 153-157`; `main/subscriptionservices/domain/ServiceSubscription.kt:142-147`; `main/subscriptionservices/mapper/SubscriptionSpecStatusMapper.kt:7-17`; resources: `db/migration/V81__service_subscriptions.sql:5` | 2026-12-24 | Yes | DS-027, DS-033, DS-034, DR-025, DR-026, DR-136, DR-137, Q-008, CF-003, DF-003-F001, DF-001-F001 |
| DF-003-E010 | Source citation | Backend, DB | backend: `main/subscriptionservices/service/SubscriptionAdminActionService.kt:169-227`; `main/subscriptionservices/service/SubscriptionAdminOpsService.kt:379-447`; `main/subscriptionservices/api/SubscriptionServiceAdminOpsController.kt:126-155`; `main/subscriptionservices/domain/SubscriptionEnums.kt:166-192`; resources: `db/migration/V88__subscription_admin_ops.sql:14` | 2026-12-24 | Yes | DS-031, DR-136, Q-008, CF-017, DF-001-F001 |
| DF-003-E011 | Source citation | Backend | backend: `main/subscriptionservices/service/SubscriptionLifecycleService.kt:29-210`; `main/subscriptionservices/domain/SubscriptionStateMachine.kt:10-60`; `main/subscriptionservices/domain/ServiceSubscription.kt:118-131` | 2026-12-24 | Yes | DS-029, DS-030, DS-031, DR-024, Q-009, CF-002, AC-1, AC-2, DF-003-F003, DF-003-F004 |
| DF-003-E012 | Source citation | Backend, DB | backend: `main/subscriptionservices/service/CycleReservationOrchestrator.kt:37-121, 209-216`; `main/subscriptionservices/domain/SubscriptionStateMachine.kt:68-104`; `main/subscriptionservices/domain/SubscriptionEnums.kt:122-140`; `main/subscriptionservices/service/SubscriptionValidationService.kt:120`; resources: `db/migration/V81__service_subscriptions.sql:76` | 2026-12-24 | Yes | DS-027, DS-029, DS-033, DS-034, DR-027, DF-003-F005 |
| DF-003-E013 | Source citation | Backend | backend: `main/subscriptionservices/service/PaymentProofService.kt:46-106, 174-218`; `main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt:91-104`; `main/subscriptionservices/jobs/SubscriptionJobWorkers.kt:35-64`; `main/subscriptionservices/domain/SubscriptionServiceConfiguration.kt:9-40`; `main/subscriptionservices/service/VendorDecisionService.kt:180`; `main/subscriptionservices/service/SubscriptionAdminActionService.kt:270-298` | 2026-12-24 | Yes | DS-034, DS-035, Q-008, DF-001-F001 |
| DF-003-E014 | Source citation | Backend | backend: `main/subscriptionservices/service/SubscriptionRequestService.kt:153-184, 294-302`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:223-251, 425-599` | 2026-12-24 | Yes | DS-025, DS-035, UI-013, UI-021, DR-022, CF-002, DF-003-F006 |
| DF-003-E015 | Source citation | Backend | backend: `main/subscriptionservices/service/SubscriptionLifecycleService.kt:212-238`; `main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt:128-167`; `main/subscriptionservices/service/SubscriptionRequestService.kt:254-288`; `main/subscriptionservices/domain/SubscriptionEnums.kt:61-75` | 2026-12-24 | Yes | DS-029, CF-002, Q-009, DF-003-F004 |
| DF-003-E016 | Source citation | Backend | backend: `main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt:203-232, 340-389, 399-498, 526-546, 646-653` | 2026-12-24 | Yes | DS-027, DS-029, DF-003-F005 |
| DF-003-E017 | Source citation | External, DB | backend: `main/notifications/AppPushEventType.kt:121-165`; `main/notifications/AppPushNotificationService.kt:711-736, 1024-1047`; `main/subscriptionservices/notifications/SubscriptionServiceNotifications.kt:91-111`; `main/subscriptionservices/notifications/SubscriptionPushDispatcher.kt:36-69`; resources: `db/migration/V84__subscription_notification_templates.sql:1-6` | 2026-12-24 | Yes | DS-027, DS-029, DS-033, DS-034, DF-001-F001, DF-003-F004 |
| DF-003-E018 | Source citation | Backend | backend: `main/subscriptionservices/domain/ServiceSubscription.kt:170-172`; `main/subscriptionservices/domain/ServiceCycle.kt:82-84`; `main/subscriptionservices/exception/SubscriptionServiceExceptions.kt:62-125`; `main/globalExceptions/GlobalExceptionHandler.kt:432-440`; `main/subscriptionservices/service/VendorOperationsService.kt:145-169`; `main/subscriptionservices/service/VendorDecisionService.kt:150-205` | 2026-12-24 | Yes | DS-033 |
| DF-003-E019 | Search record (resume schedule) | Flutter, API, Backend | Terms `resume`, `Resume Service`, `new schedule`, `remaining deliveries` and `Resume Subscription` (case-insensitive) in mobile `lib` and `assets/translations/en.json`, and in the route table `lib/common/constants/routes.dart` and `lib/application/app_router.dart`. Hits in `lib/presentation/screens/services_flow`: the card and sheet buttons, the blocs and events, the status helper, conflict handling in the setup bloc, and an app-lifecycle refresh. No screen, route or schedule input. Translations: only `subscription_detail_action_resume` and `subscription_detail_pause_confirm`. API: resume takes no body (`lib/data/api_services/alababee_api.dart:1453-1457`). Backend: `resume` takes no request body (`main/subscriptionservices/api/ServiceSubscriptionController.kt:126-135`; `main/subscriptionservices/service/SubscriptionLifecycleService.kt:85`). Confirms the recorded matrix search (row DF-003, layer screen, status missing) | 2026-12-24 | Yes | UI-023, DS-030, DS-031, DR-024, AC-2, DF-003-F003 |
| DF-003-E020 | Search record (designed cancellation copy) | Flutter | Terms `Keep Subscription`, `Send Cancellation Request`, `I understand`, `Yes, Cancel Request`, `Keep Request`, `Continue Payment`, `Cancel before payment`, `reserved schedule` and `no charge` (case-insensitive) in mobile `lib` and `assets/translations/en.json`. Hits only in unrelated keys: `cancel_request` (line 123) and `gift_pending_cancel` (line 1383), both *Cancel request*, and acknowledgements for dispatch (line 876) and duplicate subscriptions (line 2559). The subscription dialogs use none of them | 2026-12-24 | Yes | UI-024, UI-025, UI-026, DR-026, DR-027, DR-137, AC-3, DF-003-F002 |
| DF-003-E021 | Recorded CMS search (re-run) | CMS | `review_matrix.csv`, row DF-003, layer `cms`. Re-run on cms `src` and `docs`, case-insensitive: `subscription-services`, `refund-cases`, `refund_case`, `refundCase`, `service-subscriptions`, `subscriptionServices`, `serviceSubscription`. No hit. The menu has only locker subscriptions and user (locker) subscriptions (`src/presentation/components/Sidebar.tsx:105-114`; `src/infrastructure/services/user-subscription.service.ts:57`) | 2026-12-24 | Yes | DR-136, SYS-F004, DF-001-F001 |
| DF-003-E022 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart:23-29`; `assets/translations/en.json:3028-3034` | 2026-12-24 | Yes | DS-027, DR-025, CF-003, DF-003-F001 |
| DF-003-E023 | Source citation | Backend | backend: `main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt:335-389`; `main/locker/service/ReservationService.kt:400-412`; `main/order/client/LockerServiceClientImpl.kt:88-127, 140-224, 272-297`; `main/order/client/LockerServiceClient.kt:105-124`; `main/subscriptionservices/service/CycleReservationOrchestrator.kt:209-216` | 2026-12-24 | Yes | DS-027, DS-029, DF-003-F005 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and its baseline log, and is cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-008 | DS-026, DS-027, DS-033, DS-034, DS-035; UI-024, UI-025, UI-026; DR-025, DR-026, DR-027, DR-136, DR-137 (who approves an active cancellation, refunds by stage, how long an unpaid schedule is held) | Blocks DS-026, DS-027, DS-033, DS-034, UI-024, UI-025, UI-026, DR-025, DR-026, DR-027, DR-136 and DR-137 (*Notes only*). DS-028 and DS-035 are proposed for approval because no option changes them. The DF-003 context is merged (option D3-C, consistent with D1-B for DF-001 and R-B for DF-022). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-008) | Drafted |
| Q-009 | DS-029, DS-030, DS-031, DS-032; UI-021, UI-022, UI-023; DR-022, DR-023, DR-024, DR-028 (balance unit, pause and resume rules, where View Details leads) | Blocks DS-029, DS-030, DS-031, UI-021, UI-022, UI-023, DR-022, DR-024 and DR-028. DR-023 and DS-032 are proposed for approval: the paused label and the View Details destination do not change them. The DF-003 context is merged (option D3-B, consistent with the DF-004, DF-005, DF-001 and DF-002 answers). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-009) | Drafted |
| CF-002 | DS-025, DS-029; UI-021, UI-022; DR-022 | Blocks UI-021, UI-022 and DR-022. DF-003 is the primary context; the full record is drafted (option D3-B: deliveries or pickups left, frozen during a pause). | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-002) | Drafted |
| CF-003 | DS-026, DS-027; UI-024; DR-025, DR-136 (with UI-006 in DF-001 and UI-044 in DF-006) | Blocks DS-026, DS-027, UI-024 and DR-025. The DF-003 context is merged into the record drafted from DF-001 (option D3-A: immediate cancellation under the Q-008 rules, consistent with option C for DF-001). | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-003) | Drafted |
| CF-017 | DS-027 (UI-024); DR-136 | Blocks no item on its own. It sets who records the refund outcome after an active cancellation. The DF-003 context is merged (option D3-B, consistent with the recorded option B). | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-017) | Drafted |

## 12. Findings

### DF-003-F001 · An active cancellation takes effect at once, without the designed vendor approval

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-003 · DS-026, DS-027 · UI-024 · DR-025 (downstream DF-006 DS-055, UI-044) |
| Affected actor | Customer with an active or paused subscription; vendor |
| Preconditions | The subscription is ACTIVE, PAUSED or PAYMENT_CONFIRMED; the customer has a valid session |
| Reproduction steps | Not reproducible at runtime: behind sign-in, with no backend or test accounts. Source-derived path: tap Cancel on an active card (or *Manage subscription* → *Cancel subscription* on the detail screen), then *Cancel subscription*. The app posts the cancellation, and the server sets CANCELLED at once. |
| Expected behaviour | Designed: *An active cancellation is sent to the vendor for approval* (DR-025), and UI-024 offers *Send Cancellation Request*. The handoff leaves open who approves and how the customer is told (Q-008). The design also shows a *Cancel Anytime* badge (UI-006) and a vendor *Cancel Requests* tab with no approve or decline control (UI-044); this conflict is recorded as CF-003. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: in one transaction, `cancel` locks the row, checks the owner, records stage AFTER_PAYMENT, releases every scheduled cycle, writes CANCELLED and queues the customer and vendor pushes ([`cancel` SubscriptionRequestService.kt:190-247](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L190-L247)). The state machine lets ACTIVE and PAUSED go directly to CANCELLED (DF-003-E011). The code declares that the specification's cancellation-pending state is intentionally never produced ([`CANCELLATION_PENDING` SubscriptionSpecStatusMapper.kt:7-17](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionSpecStatusMapper.kt#L7-L17)). The vendor's *Cancel Requests* tab lists subscriptions that are already CANCELLED (DF-003-E022). |
| Evidence IDs | DF-003-E009, DF-003-E011, DF-003-E022 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The cancellation-pending state and the vendor decision were deferred (declared in the code), so the customer cancellation writes the terminal status directly. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | The cancellation is final at once and cannot be undone in the app. A cancelled subscription cannot be renewed and must be requested again. The customer is not told how a refund is decided (DF-003-F002). |
| Business impact | Every active cancellation bypasses the designed vendor control. Rated High (README 29.2, High (a)): the primary path of DS-027 gives a result the design does not allow, in a common case, and recovery needs a new request. If the decision-maker adopts immediate cancellation under CF-003, this finding closes as a design change. |
| Operational impact | The vendor learns after the fact, by push. Cycles due the same day are released without the vendor's say, including legs a delivery agent already carries (DF-003-F005). No administrator action reverses a cancellation. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide Q-008 and CF-003 (DF-003-R01). If vendor approval stays: add a pending-cancellation state; vendor approve and decline actions with a deadline and a default outcome; the DF-006 controls; and the customer notices. If immediate cancellation is chosen: change DR-025 and the UI-024 copy, and apply the cut-off proposed under Q-008 (option D3-C). |
| Alternatives | Immediate cancellation with no cut-off (as built), accepting that committed same-day cycles are lost. |
| Acceptance criteria | Cancelling an active subscription follows the decided rule: either a pending request the vendor decides, or an immediate cancellation that respects the cut-off. The customer and the vendor see the same state. |
| Retest requirements | On the non-production backend with fictional accounts: cancel an active and a paused subscription. Check the server state, the vendor list in DF-006, both pushes, and both languages. |
| Shared reference | None. Related: CF-003, Q-008. |
| Status | Draft |

### DF-003-F002 · One generic cancellation dialog replaces the three designed stage dialogs

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-003 · DS-026, DS-027, DS-028, DS-033, DS-034, DS-035 · UI-024, UI-025, UI-026 · DR-026, DR-027, DR-137 (DR-136 at the active stage) |
| Affected actor | Customer |
| Preconditions | Any cancellable item |
| Reproduction steps | Not reproducible at runtime. Source-derived: open Cancel on an active card, and on the detail screen of a pending request and of an unpaid request. The same dialog appears each time. |
| Expected behaviour | Designed: UI-024 has an *I understand* acknowledgement, *Keep Subscription* and *Send Cancellation Request*. UI-025, *Cancel request?*, has *Keep Request* and *Yes, Cancel Request*, and says the cancellation is immediate with no payment or refund (DR-026). UI-026, *Cancel before payment?*, says the reserved schedule will be released (DR-027) and that there is no charge (DR-137), with *Continue Payment* and *Cancel Request*. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: one dialog for every status: *Cancel subscription?*, *This can't be undone. Remaining deliveries will be cancelled.*, an optional reason, *Back* and *Cancel subscription* ([`_confirmCancel` my_subscriptions_screen.dart:267-321](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/my_subscriptions_screen.dart#L267-L321); [`_promptCancelReason` subscription_actions_sheet.dart:124-170](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/subscription_actions_sheet.dart#L124-L170)). None of the designed strings exist (DF-003-E020). |
| Evidence IDs | DF-003-E004, DF-003-E020 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The dialog was written once for running subscriptions and reused for requests. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer is not told the financial consequence at the moment of cancelling: no charge, schedule released, or refund under the vendor's policy. On a request, the text speaks of deliveries that do not exist yet. |
| Business impact | The designed business-policy wording is missing at the point of decision. Rated Medium: the flow completes and money is not moved by the wording, but the copy carries business policy on charges and refunds, so it is more than a cosmetic issue. |
| Operational impact | Likely contacts asking whether a refund applies; not measured. |
| Recommendation type | Correct |
| Recommended correction | Show a stage-specific dialog in both languages: pending approval, awaiting payment (with *Continue Payment*), receipt under review, and active or paused. Use the wording settled under Q-008. |
| Alternatives | Keep one dialog and change only its body text by stage. |
| Acceptance criteria | Each stage shows its designed or decided wording and actions, in English and Arabic. |
| Retest requirements | Each stage, in both languages, from the card and from the detail screen. |
| Shared reference | None |
| Status | Draft |

### DF-003-F003 · Resume restarts the original schedule, with no screen to choose a new date, days or time

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-003 · DS-030, DS-031 · UI-022, UI-023 · DR-024 |
| Affected actor | Customer with a paused subscription |
| Preconditions | The subscription is PAUSED |
| Reproduction steps | Not reproducible at runtime. Source-derived: tap Resume. The subscription resumes on its original days and slot, or stays paused with the server's message if any of those slots is taken. |
| Expected behaviour | Designed: *Resume Service — Choose a new schedule for your remaining deliveries* (UI-023), and *To resume, the customer picks a new schedule ...: a date, preferred days and a preferred time* (DR-024). Q-009 asks whether the vendor approves a resumed schedule and how unavailable slots appear. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: Resume sends the request at once, with no body ([`resumeServiceSubscription` alababee_api.dart:1453-1457](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1453-L1457)). The server rebuilds the skipped deliveries from the next day on the original days and slot, and answers 409 RESUME_CONFLICTS if any slot is taken ([`RESUME_CONFLICTS` SubscriptionLifecycleService.kt:140-166](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L140-L166)). The app has no translation for that code and shows the server's English message ([`_isStableErrorCode` api_error_message.dart:155-193](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L155-L193)). No resume screen exists (search DF-003-E019). No administrator action resumes a subscription (DF-003-E010). |
| Evidence IDs | DF-003-E005, DF-003-E007, DF-003-E010, DF-003-E011, DF-003-E019 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | Resume was built as a server-side rebuild of the original schedule, and the API carries no schedule. Basis: source-derived (completed search); build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | The customer cannot move the remaining deliveries to other days or another time. If the original slot was taken during the pause, the customer cannot resume, and an Arabic user is not told why in Arabic. |
| Business impact | A secondary path. A later retry may succeed, because the dates move each day, and cancellation remains available. Not rated higher: no money is moved or recorded. What happens to unused paid deliveries if the customer cancels instead falls under Q-008. |
| Operational impact | Support has no tool to resume a subscription or choose another slot for the customer. |
| Recommendation type | Implement |
| Recommended correction | Add the resume screen (UI-023). Offer the original schedule by default and let the customer pick another start date, days and slot from the availability check the server already runs. Accept that schedule in the resume call, then apply the Q-009 decision on vendor approval. Translate the conflict code. |
| Alternatives | Keep the automatic resume, and on a conflict offer the next free slot found by the server. |
| Acceptance criteria | A paused customer can resume on the original or a new schedule. Unavailable slots are shown as unavailable. A conflict never leaves the customer without an option. |
| Retest requirements | Resume with the original slot free, with it taken, and with a new schedule, in both languages. |
| Shared reference | None |
| Status | Draft |

### DF-003-F004 · Pause has no cut-off, no limit and no vendor notice

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-003 · DS-029 · UI-021, UI-022 |
| Affected actor | Customer; vendor |
| Preconditions | The subscription is ACTIVE |
| Reproduction steps | Not reproducible at runtime. Source-derived: pause a subscription minutes before its next slot. The cycle is skipped, and only the customer receives a push. Leave it paused indefinitely: nothing ends or reminds. |
| Expected behaviour | No design or business statement says when a pause takes effect, how often or how long a customer may pause, or whether the vendor is told; Q-009 asks for pause and resume rules. Implemented (declared in the code): the customer push says *Your end date will be extended*. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: pause skips every scheduled cycle whose slot starts after now ([`slotStart` SubscriptionLifecycleService.kt:61-63](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L61-L63)), with no minimum notice, count or length. The only push goes to the customer; no vendor event exists for a pause or resume (DF-003-E017). PAUSED has no expiry, and the ending-soon and completion jobs act on ACTIVE only (DF-003-E015). The vendor sees the change only in its lists and in the 06:00 daily count. |
| Evidence IDs | DF-003-E011, DF-003-E015, DF-003-E017 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | There is no rule to implement: the handoff leaves pause rules to Q-009, and the code applies none. The assessment is *Not Applicable* because nothing is designed to compare against. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | None directly. Customers may pause freely. |
| Business impact | A vendor can prepare a cycle that is then skipped without notice, and capacity can stay unused while a subscription stays paused indefinitely. A secondary path with no money moved; rated Medium. |
| Operational impact | Vendors and delivery agents learn about pauses late or not at all (DF-003-F005). |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide under Q-009: a pause cut-off before a cycle, a maximum pause length and what happens at its end, and any limit on pauses. Then enforce them on the server, push to the vendor on pause and resume, and state the rules in the pause confirmation. |
| Alternatives | Keep unlimited pauses, but add the cut-off and the vendor push. |
| Acceptance criteria | A pause respects the decided cut-off. The vendor is told. A paused subscription ends or resumes as decided. |
| Retest requirements | Pause before and inside the cut-off; check the vendor push; leave a subscription paused past the maximum. |
| Shared reference | None |
| Status | Draft |

### DF-003-F005 · A pause or cancellation leaves a delivery agent's live job on a released cycle, and the agent can still open the released compartment

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-003 · DS-027, DS-029 · UI-021 |
| Affected actor | Delivery agent; vendor; customer |
| Preconditions | A delivery agent is assigned to a cycle that is still SCHEDULED (breakfast cycles stay SCHEDULED until delivered), or has collected its goods. The customer then pauses (before the slot starts) or cancels. |
| Reproduction steps | Not reproducible at runtime. Source-derived: the vendor assigns an agent and the agent collects the breakfast. The customer pauses or cancels, and the cycle is released. The agent's job stays live: completing it is refused, and the vendor cannot take it back. |
| Expected behaviour | No design statement covers this. Implemented (declared in the code): after pickup the vendor must *Arrange its return with support*, and the agent may open *the only door this agent may open, and only while the job is live* (DF-003-E016). Proposed (engineering baseline, the same principle as DF-012-F008 for orders): ending a cycle ends or flags every live job on it and tells the agent. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `releaseCycles` changes only the cycle and its reservations; it neither looks up assignments nor sends an agent push ([`releaseCycles` CycleReservationOrchestrator.kt:108-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L108-L121)). Completion is refused by the cycle state machine ([`CycleStateMachine` SubscriptionStateMachine.kt:68-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionStateMachine.kt#L68-L104)). The vendor's release of the agent is refused after pickup ([`requireBeforePickup` ServiceCycleDeliveryService.kt:203-232](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L203-L232)). The agent can close the job only by reporting a problem and returning to the store (DF-003-E016). The agent's door opening checks only that the job is live, then reads the reservation's code without checking the reservation's or the cycle's status ([`openLocker` ServiceCycleDeliveryService.kt:335-389](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L335-L389)). Cancelling a reservation changes only its status and keeps the code ([`cancelReservation` ReservationService.kt:400-412](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L400-L412)). The locker client checks the reservation's status only for a collection that requests strict custody ([`validateStrictCollectionGrant` LockerServiceClientImpl.kt:178-224](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L178-L224)); the flag is off by default and this call does not set it ([`LockerOpenRequest` LockerServiceClient.kt:105-124](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClient.kt#L105-L124)). A deposit is refused only when the door holds another delivery's parcel ([`refuseCustodyMismatch` LockerServiceClientImpl.kt:140-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L140-L176)). In the source, the door of a released reservation therefore opens for the agent (NS-11; DF-003-E023). |
| Evidence IDs | DF-003-E012, DF-003-E016, DF-003-E023 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Releasing cycles ignores live agent assignments, and the agent's door opening does not request the locker client's reservation check. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The released delivery does not reach the customer. If the released compartment has since been booked for another customer, an agent with a live collection job can open a door that no longer belongs to the job. |
| Business impact | The vendor's prepared goods are wasted, and the agent's time is lost. Rating basis: a physical-access defect (D02: never below High), because a door opens for a released reservation. High rather than Critical: it needs an agent with a live job on a cycle released after assignment, each leg opens once, a deposit is refused when another parcel is behind the door, and the opening was traced in the source only. |
| Operational impact | The agent is kept busy on a dead job until they report a problem. Support may be contacted about goods that cannot be delivered. |
| Recommendation type | Correct |
| Recommended correction | When a pause or cancellation releases a cycle with a live assignment: close the assignment before pickup, or mark it for return after pickup. Send the existing *Service delivery cancelled* agent push, and refuse door openings for released reservations, either by requesting the locker client's strict reservation check or by checking the cycle and reservation status before the opening. Consider keeping a cycle due once an agent has collected it (cut-off, Q-009). |
| Alternatives | Refuse a pause or cancellation of a cycle already collected, and release only the later cycles. |
| Acceptance criteria | After a pause or cancellation, no live agent job remains on a released cycle. The agent is told, and no door opens for a released reservation. |
| Retest requirements | On the non-production backend with a test board or the hardware integration disabled: assign, collect, then pause; assign, then cancel; try to open the locker and to complete, for a deposit and a collection leg. |
| Shared reference | None. Analogous to DF-012-F008 (orders; a different module). First confirmed here; the same agent path serves breakfast (DF-001) and dry-clean (DF-002) cycles. |
| Status | Draft |

### DF-003-F006 · The card's balance counts calendar days that keep falling during a pause, and the card omits the locker and delivery days

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-003 · DS-025, DS-029 · UI-021, UI-022 · DR-022 |
| Affected actor | Customer |
| Preconditions | An active or paused subscription |
| Reproduction steps | Not reproducible at runtime. Source-derived: pause a subscription and watch *Remaining* fall day by day; the card shows no locker and no delivery days. |
| Expected behaviour | Designed: the card shows status, locker, days and time, next delivery or drop-off, and remaining balance, with Pause and Cancel (DR-022). The balance unit is open (CF-002). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: *Remaining: N days* is the number of whole days to the end date, hidden when negative ([`_daysLeft` subscription_card.dart:48-53](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/widgets/subscription_card.dart#L48-L53)). The summary carries the locker name and the delivery days, which the card does not use ([`deliveryDays` SubscriptionServiceMappers.kt:453-463](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L453-L463)). The end date moves only on resume, so the count falls during a pause, while the server keeps the number of deliveries (DF-003-E011). The detail screen's *Upcoming deliveries (N)* counts every cycle of any status (DF-003-E006). |
| Evidence IDs | DF-003-E003, DF-003-E006, DF-003-E011, DF-003-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The card is built from date fields; the locker and days fields are not rendered. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The balance seems to shrink during a pause, which contradicts the push promising an extended end date. The customer must open the detail screen to see the locker and days. |
| Business impact | A minor trust issue; the flow completes. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Show the locker and delivery days on the card. Show the balance in the unit decided under CF-002, frozen during a pause. Count only upcoming cycles in *Upcoming deliveries*. |
| Alternatives | Hide the balance during a pause. |
| Acceptance criteria | The card shows every DR-022 element, and the balance does not change during a pause. |
| Retest requirements | Active and paused subscriptions, breakfast and dry cleaning, in both languages. |
| Shared reference | None |
| Status | Draft |

### DF-003-F007 · Request cards have no Cancel Request or View Details action, and cancelled requests move to Active Services

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-003 · DS-032, DS-033, DS-034 · UI-021, UI-025, UI-026 · DR-028 |
| Affected actor | Customer |
| Preconditions | A request at pending approval or awaiting payment |
| Reproduction steps | Not reproducible at runtime. Source-derived: open the Requests tab. The cards have no buttons. Cancel a request from its detail screen; it then appears under Active Services. |
| Expected behaviour | Designed: request cards show the status with *Cancel Request* and *View Details* (DR-028). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: Cancel appears only together with Pause or Resume ([`showPause` subscription_card.dart:90-95](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/my_subscriptions/widgets/subscription_card.dart#L90-L95)), so request cards have no buttons; a tap opens the detail screen. The request filter excludes CANCELLED ([`isSubscriptionRequestStage` subscription_status_helpers.dart:47-63](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_status_helpers.dart#L47-L63)), so a request cancelled before activation is listed under Active Services. The labels *Waiting for vendor* and *Payment required* differ from the designed wording (DF-003-E002). |
| Evidence IDs | DF-003-E002, DF-003-E003 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The card's actions were designed around running subscriptions; the tab filter treats only open request states as requests. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | An extra screen to reach Cancel. A cancelled request appears among the services, which can confuse. |
| Business impact | Minor; the flow completes. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Add *Cancel Request* and *View Details* to request cards. Keep requests cancelled before activation under Requests, or add an ended filter. Align the status labels after Q-009 settles where View Details leads. |
| Alternatives | Keep the tap-to-detail and add only *Cancel Request*. |
| Acceptance criteria | Request cards show both actions, and a request cancelled before activation stays under Requests. |
| Retest requirements | Requests at each stage, in both languages. |
| Shared reference | None |
| Status | Draft |

Shared findings that apply to this flow:
- [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) and [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app): the app's traffic.
- [SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis): no CMS page for service subscriptions, refund cases or the payment-deadline extension, confirmed by the re-run search (DF-003-E021).
- [SYS-F007](../SHARED_FINDINGS.md#sys-f007--changes-to-a-vendors-payout-account-take-effect-for-customers-at-once-with-no-verification-audit-trail-or-notice) and [SYS-F008](../SHARED_FINDINGS.md#sys-f008--bank-details-are-collected-in-two-unsynchronised-places-with-different-field-sets): the bank details shown on UI-013.
- [SYS-F011](../SHARED_FINDINGS.md#sys-f011--saved-account-confirmation-and-masking-of-banking-identifiers-are-not-implemented-consistently): the administrative subscription detail. The customer detail returns bank details only while payment is due.
- [SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory): receipts uploaded from UI-013, recorded in the DF-001 and DF-002 contexts.

Three shared findings do not apply:
- [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts): no flow-specific impact here.
- [SYS-F013](../SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends): these endpoints take the identity from the session (DF-003-E008).
- [SYS-F015](../SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised): subscription transitions lock the row (DF-003-E018).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-003-R01 | B. Product | Requires Product Decision | Decide cancellation and refunds by stage (Q-008, CF-003, CF-017). The review proposes option D3-C: immediate cancellation with a cut-off, stage-specific dialogs, and an automatic refund record for paid stages that the vendor completes. | Active cancellation bypasses the designed vendor approval, and paid cancellations leave no refund record (DF-003-E004, DF-003-E009, DF-003-E010, DF-003-E022) | Yes: Q-008, CF-003, CF-017 |
| DF-003-R02 | B. Product | Requires Product Decision | Define the pause and resume rules and the balance unit (Q-009, CF-002): a pause cut-off and maximum length, vendor notice, a deliveries-left count frozen during a pause, and a resume screen that offers the original schedule or available alternatives. | DF-003-E003, DF-003-E011, DF-003-E015, DF-003-E019 | Yes: Q-009, CF-002 |
| DF-003-R03 | C. UI/UX | Correct | Replace the generic dialog with stage dialogs. Give request cards *Cancel Request* and *View Details*, and keep cancelled requests under Requests. | DF-003-F002, DF-003-F007 (DF-003-E002, DF-003-E003, DF-003-E004, DF-003-E020) | Yes: the wording follows Q-008 |
| DF-003-R04 | C. UI/UX | Correct | Ask for confirmation before a pause from the list, as the detail screen does. Translate the subscription error codes (RESUME_CONFLICTS, INVALID_STATE_TRANSITION, PAYMENT_WINDOW_EXPIRED, NOT_SUBSCRIPTION_OWNER) instead of showing the server's English text. | DF-003-E002, DF-003-E004, DF-003-E007 | No |
| DF-003-R05 | E. Operational | Implement | Give operations a CMS view of service subscriptions, refund cases and the payment-deadline extension, and notify vendors of pauses and resumes. | DF-003-E010, DF-003-E013, DF-003-E017, DF-003-E021; SYS-F004 | No |

### DF-003-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: every stage cancels at once through one generic dialog. All scheduled cycles are released, including a cycle an agent already carries. The vendor is told afterwards. No refund record opens on the customer path, and a receipt under review counts as no payment. |
| Intended behaviour | Designed: immediate and free before approval (DR-026); schedule released and no charge before payment (DR-027, DR-137); an active cancellation sent to the vendor for approval (DR-025), with any refund handled by the vendor under its policy (DR-136). The design conflicts with its own *Cancel Anytime* badge (CF-003). |
| Identified problem | Cancellation and refund rules are not carried end to end. The designed approval is absent, paid cancellations leave no refund trace, and the customer is not told the consequence at each stage. |
| Supporting evidence (IDs) | DF-003-E004, DF-003-E009, DF-003-E010, DF-003-E012, DF-003-E020, DF-003-E022 |
| Root cause | Unverified: the pending-cancellation state was deferred (declared in the code), and refund tracking was built only for administrators. |
| User impact | Customers cancel without knowing whether a refund applies. Paid customers have no record of a refund owed. |
| Business impact | Hypothesis: disputes and support contacts about refunds after cancellation. Not measured. |
| Operational impact | Vendors and operations cannot see which cancellations owe a refund, and operations have no CMS page. |
| Recommended future behaviour (To-Be, Proposed) | Proposed (option D3-C, subject to the decision-maker): before approval and before payment, the cancellation is immediate with no charge and the schedule is released. With a receipt under review, or after payment, the cancellation takes effect from the first cycle after a cut-off that the decision-maker sets. An external refund case opens automatically, and the vendor records the refund outcome under its policy. Each stage has its own dialog in both languages, and the customer and vendor see the same state and refund status. |
| Alternatives, with advantages and disadvantages | (a) D3-B, as designed (vendor approval): it matches the design, but needs a new state, vendor controls in DF-006, a deadline and default outcome, and adds waiting while the refund decision stays the vendor's anyway. (b) D3-A, as built: no work, but the money gaps remain. (c) D3-C: keeps the *Cancel Anytime* promise and makes refunds traceable; it changes DR-025. |
| Dependencies and implementation considerations | Q-008, CF-003, CF-017; DF-006 vendor list; SYS-F004 (CMS page); DF-001-F001, DF-003-F002, DF-003-F005; the Q-009 cut-off. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: every paid cancellation has a refund outcome recorded within an agreed time. Measure the share of paid cancellations with a closed refund case, and the time to close, from the refund-case table. |
| Acceptance and retest criteria | Cancel at each stage and check the dialog, server state, refund case, vendor view and pushes, in both languages. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product and commercial: approval, cut-off, refund ownership) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Cancel at any stage"] --> a2["Generic dialog"] --> a3["CANCELLED at once; all scheduled cycles released"]
    a3 --> a4["Vendor push afterwards; no refund record on the customer path"]
  end
  subgraph ToBe["To-Be (Proposed, option D3-C)"]
    b1["Cancel"] --> b2["Stage dialog: no charge before payment; refund under vendor policy after payment"]
    b2 --> b3["CANCELLED; cycles after the cut-off released; committed cycle stays due"]
    b3 --> b4["Paid stages: refund case opened; vendor records the outcome; visible in CMS"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-003 (whole flow) | Notes only | Unverified | Partially Collected | DF-003-E002, DF-003-E004, DF-003-E009, DF-003-E011, DF-003-E013, DF-003-E019, DF-003-E020 | In the source, the list, tabs, pause and payment return are built in English and Arabic. Not yet observed in build 19 (no test account or backend). Cancellation is immediate at every stage, through one generic dialog; the resume schedule screen is absent. Cancellation and refund rules (Q-008, CF-003, CF-017) and the balance unit and pause rules (Q-009, CF-002) are open. |
| `DF-003/DS-025` | Approve | Unverified | Partially Collected | DF-003-E001, DF-003-E002, DF-003-E005, DF-003-E008, DF-003-E014 | The hub card opens the list, on Active Services when a subscription is running and on Requests otherwise. Not yet observed in build 19. |
| `DF-003/DS-025/UI-003` | Approve | Unverified | Partially Collected | DF-003-E001 | The chooser offers breakfast and dry cleaning; in the build it always includes the subscriptions card. |
| `DF-003/DS-025/UI-021` | Notes only | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E014 | The list and cards exist. The balance unit waits for CF-002; the card omits the locker and delivery days. |
| `DF-003/DS-025/UI-004` | Approve | Unverified | Partially Collected | DF-003-E001 | The *My Active Subscriptions* card shows the running count, with Arabic plural forms. |
| `DF-003/DS-026` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E004 | Cancel opens a confirmation dialog. Whether an active cancellation is a vendor request or immediate depends on Q-008 and CF-003. |
| `DF-003/DS-026/UI-021` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | Cancel appears on active and paused cards. The card content waits for CF-002. |
| `DF-003/DS-026/UI-024` | Notes only | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | The build shows a generic dialog, with no acknowledgement and no request wording. The content follows the Q-008 decision. |
| `DF-003/DS-027` | Notes only | Confirmed Mismatch | Verified | DF-003-E005, DF-003-E008, DF-003-E009, DF-003-E012, DF-003-E017, DF-003-E022 | In the build the cancellation takes effect at once, with no vendor approval and no refund record. Open under Q-008, CF-003 and CF-017. |
| `DF-003/DS-027/UI-024` | Notes only | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | The confirm button cancels at once; nothing is sent as a request. |
| `DF-003/DS-028` | Approve | Unverified | Partially Collected | DF-003-E004 | Declining the cancellation leaves the subscription unchanged. |
| `DF-003/DS-028/UI-024` | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | The decline button reads *Back*, not *Keep Subscription*. The modal content follows Q-008. |
| `DF-003/DS-028/UI-021` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | The list is unchanged. The card content waits for CF-002. |
| `DF-003/DS-029` | Notes only | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E004, DF-003-E005, DF-003-E006, DF-003-E011, DF-003-E012, DF-003-E017 | Pause skips future cycles and shows Resume. The cut-off, limits and vendor notice wait for Q-009. |
| `DF-003/DS-029/UI-021` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | Pause on the card acts without confirmation. The card content waits for CF-002. |
| `DF-003/DS-029/UI-022` | Notes only | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E006 | The paused card shows Resume and Cancel. The balance during a pause waits for CF-002. |
| `DF-003/DS-030` | Approve | Confirmed Mismatch | Verified | DF-003-E003, DF-003-E004, DF-003-E005, DF-003-E011, DF-003-E019 | Resume acts at once; there is no schedule screen. Vendor approval of a resumed schedule is open under Q-009. |
| `DF-003/DS-030/UI-022` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | Resume is offered on the paused card. The card content waits for CF-002. |
| `DF-003/DS-030/UI-023` | Approve | Missing | Verified | DF-003-E019 | The Resume Service screen is not implemented. |
| `DF-003/DS-031` | Notes only | Confirmed Mismatch | Verified | DF-003-E005, DF-003-E007, DF-003-E010, DF-003-E011, DF-003-E019 | The server resumes on the original days and slot. On a conflict the subscription stays paused, with an English message. |
| `DF-003/DS-031/UI-023` | Notes only | Missing | Verified | DF-003-E019 | The Resume Service screen is not implemented. |
| `DF-003/DS-031/UI-021` | Notes only | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E007 | After a resume the card shows Pause and Cancel again. The card content waits for CF-002. |
| `DF-003/DS-032` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | The Requests tab lists open requests with their status. |
| `DF-003/DS-032/UI-021` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | Request cards have no Cancel Request or View Details actions. Where View Details leads is open under Q-009. |
| `DF-003/DS-032/UI-026` | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | The build shows a generic dialog, with no awaiting-payment wording. The content follows Q-008. |
| `DF-003/DS-033` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E004, DF-003-E006, DF-003-E009, DF-003-E012, DF-003-E017, DF-003-E018 | A pending request is cancelled at once with no money involved, from the detail screen. The rule awaits Q-008. |
| `DF-003/DS-033/UI-025` | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | The generic dialog does not say the cancellation is immediate with no payment or refund. |
| `DF-003/DS-034` | Approve | Unverified | Partially Collected | DF-003-E004, DF-003-E006, DF-003-E009, DF-003-E012, DF-003-E013, DF-003-E017, DF-003-E020 | An unpaid request is cancelled at once and its schedule released. The hold time and the receipt-under-review rule await Q-008. |
| `DF-003/DS-034/UI-026` | Notes only | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | No release or no-charge wording, and no Continue Payment. |
| `DF-003/DS-035` | Approve | Unverified | Partially Collected | DF-003-E001, DF-003-E004, DF-003-E006, DF-003-E007, DF-003-E013, DF-003-E014 | Leaving the dialog returns to the payment screen. The payment deadline needs correction. |
| `DF-003/DS-035/UI-026` | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E020 | There is no Continue Payment button; Back returns to the payment screen. |
| `DF-003/DS-035/UI-013` | Approve | Unverified | Partially Collected | DF-003-E006, DF-003-E014 | The payment screen shows the approval title, bank details, upload and countdown. Not yet observed in build 19. |
| `DF-003/DR-022` | Notes only | Unverified | Partially Collected | DF-003-E003, DF-003-E006, DF-003-E014 | The card shows status, schedule, next delivery and a balance in days. The balance unit waits for CF-002; the locker and days are missing. |
| `DF-003/DR-023` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003, DF-003-E004 | A paused subscription offers Resume in place of Pause. |
| `DF-003/DR-024` | Approve | Confirmed Mismatch | Verified | DF-003-E005, DF-003-E011, DF-003-E019 | The customer cannot choose a new schedule; resume reuses the original one. Vendor approval is open under Q-009. |
| `DF-003/DR-025` | Notes only | Confirmed Mismatch | Verified | DF-003-E009, DF-003-E022 | An active cancellation is immediate in the build. Vendor approval is open under Q-008 and CF-003. |
| `DF-003/DR-026` | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E009, DF-003-E020 | The behaviour matches (immediate, no money), but the confirmation does not say so. |
| `DF-003/DR-027` | Approve | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E012, DF-003-E020 | The schedule is released, but the dialog does not say so. The hold time is open under Q-008. |
| `DF-003/DR-028` | Approve | Unverified | Partially Collected | DF-003-E002, DF-003-E003 | The two tabs exist; request cards lack Cancel Request and View Details. Where View Details leads is open under Q-009. |
| `DF-003/DR-136` | Notes only | Unverified | Partially Collected | DF-003-E004, DF-003-E009, DF-003-E010, DF-003-E021 | Refunds stay with the vendor, but a customer cancellation leaves no refund record. Refund eligibility is open under Q-008. |
| `DF-003/DR-137` | Notes only | Confirmed Mismatch | Verified | DF-003-E004, DF-003-E009, DF-003-E020 | No charge is made, but the dialog does not say so. |

## 15. Remaining limitations

- **No runtime evidence.** The flow needs sign-in, a backend and an existing request or subscription. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- **Build provenance.** The source declares build 16 and the runtime is build 19; equivalence is not assumed (D07). The *Confirmed Mismatch* and *Missing* items rest on exact citations or completed searches, with build 19 equivalence unproven.
- **Figma.** Figma is unavailable (D06). The content of the nodes is known only from the handoff titles; no visual equivalence is claimed.
- **Locker door opening.** Traced in the source only: nothing on the server refuses an agent's door opening for a released reservation (NS-11, DF-003-F005). The board's response was not observed.
- **Error contract.** The response to a version conflict (NS-13) and to a reservation-release failure (NS-12) was not traced to the client.
- **Push configuration.** Push and inbox configuration was not read, because configuration files may hold secrets. Delivery of pushes to customers, vendors and agents is unverified.
- **CMS currency.** The CMS in use today may differ from the snapshot (D08); service-subscription pages may exist there.
- **Language and accessibility.** Arabic copy was not reviewed by a native editor, and accessibility (TalkBack, large text) was not exercised.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 41 of 41 flow items and 5 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-003 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:31.791Z) |
| Native submission status | Submitted in the explorer and exported natively; 46 records in the flow export |
| Expected scoped decision items | 41 |
| Submitted scoped decision items | 41 |
| Approved count | 26 |
| Rejected count | 0 |
| Notes-only count | 15 |
| Linked questions answered | 2 (Q-008, Q-009) |
| Linked conflicts answered | 3 (CF-002, CF-003, CF-017) |
| Missing review items | 0 |
| Pending management decisions | CF-002, CF-003, CF-017, Q-008, Q-009 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `7b5c305354aa0a3776c18f7944732419f660cb8d8bf06e9eb91adfeed84d51a9`) |

### Submission summary

- **Overall engineering assessment.** The design for managing service subscriptions and requests is largely clear and implementable. Of the 40 component items, 26 are approved and 14 are Notes only; none is rejected. The flow as a whole stays Notes only because its active-cancellation, refund and balance rules depend on open product decisions. All implementation statements are source verified (build 16); no step was observed in build 19 because every step is behind sign-in.
- **Main strengths.** The entry, the two tabs, the Keep and Continue Payment exits, the paused card with "Resume", the resume scheduling screen and the before-approval and before-payment cancellations are coherent designs. In the source the list, tabs, pause and payment return exist in English and Arabic, every endpoint takes the customer from the session and checks ownership, and transitions lock the subscription row.
- **Main concerns.** An active cancellation takes effect at once instead of going to the vendor (DF-003-F001); one generic dialog replaces the three stage dialogs and their charge and refund wording (DF-003-F002); the resume schedule screen is absent (DF-003-F003); the balance counts calendar days that fall during a pause (DF-003-F006); request cards lack their actions (DF-003-F007).
- **Remaining implementation risks.** A pause or cancellation can leave a delivery agent's live job open, and in the source the agent can still open the released compartment, a physical-access risk rated High (DF-003-F005). Pause has no cut-off or vendor notice (DF-003-F004). A paid cancellation leaves no refund record and a receipt sent on time can expire the request (DF-001-F001). Subscription error messages are shown in English only. No CMS page exists for service subscriptions or refund cases (SYS-F004).
- **Remaining business decisions.** CF-003 and Q-008 decide whether an active cancellation needs vendor approval, the refund rule by stage and the wording when money may already have been transferred; CF-017 decides who records the refund outcome; CF-002 and Q-009 decide the balance unit, the pause cut-off and limits, and whether the vendor approves a resumed schedule.
- **Recommended improvements.** The product owner should decide CF-003, Q-008 and CF-017 first, then CF-002 and Q-009. Engineering should correct DF-003-F005 regardless of those decisions, then implement the stage dialogs, the resume screen and the request-card actions, and retest every branch in both languages on an isolated environment with test accounts. Evidence: source verified (build 16); runtime pending; business decision pending: Q-008, Q-009, CF-002, CF-003, CF-017.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 18 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-003/DS-026` | Notes only | Approve | Opening a confirmation dialog from Cancel is unaffected by Q-008 and CF-003; those decisions govern the dialog content and the outcome, which remain Notes only at UI-024 and DS-027. |
| `DF-003/DS-026/UI-021` | Notes only | Approve | The Cancel action on the active card is clearly designed; the balance-unit question (CF-002) concerns another element of the card and is kept at DS-025/UI-021 and DR-022. |
| `DF-003/DS-028/UI-024` | Notes only | Approve | The decline exit is the only part of the modal used at this step and no option of Q-008 or CF-003 changes it; the request wording stays Notes only at DS-026 and DS-027. |
| `DF-003/DS-028/UI-021` | Notes only | Approve | The return to an unchanged list is clear; the balance-unit conflict is assessed once at DS-025/UI-021. |
| `DF-003/DS-029/UI-021` | Notes only | Approve | The Pause control on the card is clearly designed; Q-009 governs the pause rules, which keep the step DS-029 at Notes only. |
| `DF-003/DS-030` | Notes only | Approve | Opening the scheduling screen is clearly designed and unaffected by the Q-009 vendor-approval question, which governs the submission at DS-031. |
| `DF-003/DS-030/UI-022` | Notes only | Approve | The Resume entry on the paused card is clearly designed; the balance question is kept at DS-029/UI-022. |
| `DF-003/DS-030/UI-023` | Notes only | Approve | The schedule picker is clearly designed for this step; how a resumed schedule is approved is a Q-009 question for the submission at DS-031. |
| `DF-003/DS-032/UI-021` | Notes only | Approve | The request-card layout is clearly designed; the View Details destination question does not change the card content. |
| `DF-003/DS-032/UI-026` | Notes only | Approve | At the tab switch only the underlying Requests list state is in scope; the modal wording is assessed at DS-034 and DS-035. |
| `DF-003/DS-033` | Notes only | Approve | Before vendor approval no money has moved, so no Q-008 option changes the immediate free cancellation; the server already implements it. |
| `DF-003/DS-033/UI-025` | Notes only | Approve | The modal is correct and unambiguous for the before-approval stage; the defect is in the implementation only. |
| `DF-003/DS-034` | Notes only | Approve | The cancellation and schedule release are clear and unaffected by the hold-time question; the no-charge wording is assessed separately at DS-034/UI-026 and DR-137. |
| `DF-003/DS-035/UI-026` | Notes only | Approve | The Continue Payment exit is clear and unaffected by the open cancellation rules; the missing button is an implementation gap. |
| `DF-003/DR-024` | Notes only | Approve | The customer's choice of a new schedule is unaffected by the Q-009 vendor-approval question, which is kept at DS-031. |
| `DF-003/DR-026` | Notes only | Approve | The statement is true for a stage with no payment, and no realistic Q-008 option changes it; only the wording is missing in the build. |
| `DF-003/DR-027` | Notes only | Approve | The release statement is correct whatever hold time Q-008 sets; the hold time governs expiry, not this wording. |
| `DF-003/DR-028` | Notes only | Approve | The tab and card structure is clear; the View Details destination is a detail that does not change the rule. |
