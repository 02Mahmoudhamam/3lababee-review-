# DF-027 · Buy, schedule and track a locker: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a customer buy a smart locker for an address they choose, and follow the purchase from submission until the locker is active. |
| Main users | Signed-in customers. Operations reviewers approve, fulfil and activate purchases outside the app. |
| Current implementation | Source-derived only. A three-step Flutter flow (location, options, summary) submits a purchase request. CliQ is the only accepted method. The backend stores a PENDING request with a server-priced amount due and the payment status AWAITING_PAYMENT. The CMS approves or rejects. Approval creates an inactive subscription. Fulfilment stages, payment-proof review and activation exist only as admin API endpoints. The customer follows a stage timeline in Manage my lockers. |
| Main observations | Source-derived. The app gives the customer no way to pay: no amount due, destination, reference or receipt upload (DF-027-F001). Activation requires a confirmed payment. The CMS snapshot has no page for fulfilment, payment-proof review or activation (SYS-F004). So on the reviewed baseline, a new purchase cannot reach an active locker without direct API calls. The customer picks a delivery window instead of an installation date and slot (DF-027-F006). The confirmation is a snackbar (DF-027-F007). The paid term starts at approval, before access (DF-027-F002). Rejection, cancellation and refund ignore money already sent (DF-027-F003). Lifecycle transitions are not serialized, and submission sends no idempotency key (DF-027-F004). Any signed-in user can create a subscription directly (DF-027-F005). |
| Evidence limitations | Not observed in build 19. The flow needs sign-in, a backend, test plans and locations. Runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). A read-only string listing of the build 19 package agrees with the source: there is no locker payment client (DF-027-E006). Code equivalence is still not proven (D07). Configuration was not read (push flags, upload base URL, platform payment details). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 9 Approve, 0 Reject, 12 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Confirmed Mismatch* for the flow, on exact source citations. DS-224 offers no slot, and DS-226 has no confirmation screen. DS-228 and DR-206 are *Missing*: no operator tool (SYS-F004). The other items are *Unverified* with source readings. Design: *Notes only* until Q-014, Q-002 and CF-019 are decided. DS-223 and five screen items are proposed for approval. Eight findings: one Critical, three High, two Medium, two Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 6/6 · screen-at-step items 13/13 · rules 2/2 · acceptance criteria 3/3 · linked Q 2 · linked CF 1 · findings 8 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-027 · Buy, schedule and track a locker |
| Domain | Lockers and parcels |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-027 · `local/workbooks/DF-027.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-027) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Buy, schedule and track a locker. |
| Business area | Lockers and parcels |
| Actors | Primary: Customer · others: Operations reviewer |
| Trigger | Select Buy Your Locker. |
| Preconditions | Customer can select a locker, installation location and available slot. Tracking requires an existing purchase. |
| Inputs | Not stated in the ticket. Implemented: an installation point (map pin, place search or manual address), the locker type and size (Ready-Made: Personal or Family; or Customized Design through support), a delivery window (7, 45 or 90 days), and the payment method (CliQ only). |
| Outputs | Not stated in the ticket. Implemented: a purchase request (PENDING, AWAITING_PAYMENT, amount due locked at submission), a tracking timeline and stage pushes. After approval and activation: an ACTIVE subscription that grants locker access. |
| Completion condition | The reservation reaches confirmation. Tracking shows progress through the final operations stage. |
| Upstream dependencies | None |
| Downstream handoffs | None |
| Blocking decision | Branch · Q-014 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-224 presents available installation slots. | Source-derived, with a completed search: not met. The options step offers delivery windows of 7, 45 or 90 days and an estimated date computed on the device. No date, slot or availability exists in the app or the backend request model. Build 19 not observed. | Verified | DF-027-E003 |
| AC-2 | DS-226 shows the reservation confirmation. | Source-derived: partly met. A green snackbar says *Request submitted. Pending admin approval.* and the flow closes. There is no confirmation screen (UI-211). Build 19 not observed. | Verified | DF-027-E005 |
| AC-3 | DS-227–DS-228 cover the status timeline and operations confirmation instruction. | Source-derived. The customer timeline runs from *Pending approval* to *Active* (met in source). The operations confirmation (Confirm Delivery, activation) exists only as admin API endpoints. The CMS snapshot has no page for it (SYS-F004). | Partially Collected | DF-027-E007, DF-027-E011, DF-027-E016 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). The customer taps *Buy your locker* on Home. The screen first loads the customer's requests. If one is awaiting approval, the pending prompt of DF-019 appears first. The flow opens on a map. The customer confirms an installation point by pin, place search or manual address. The options step offers *Ready-Made Locker* in two sizes (Personal, 2 doors; Family, 12 doors) and a delivery window of 7, 45 or 90 days. *Customized Design* routes to phone or WhatsApp support. The summary shows the type, delivery option, estimated date, location and total, plus CliQ and a disabled Visa card. *Confirm & Submit Reservation* creates a PENDING request with the amount due locked and the payment status AWAITING_PAYMENT. The app shows a snackbar and closes the flow. An administrator approves or rejects in the CMS. Approval creates an inactive subscription and starts its term. Everything after approval is an admin API call with no CMS page: fulfilment stages, payment-proof review and activation. Activation needs a confirmed payment, and the app offers no way to pay. The customer follows a tracking card in Manage my lockers.

```mermaid
flowchart LR
  H["Home: Buy your locker"] --> G{"Request awaiting approval?"}
  G -- yes --> P["Pending prompt (DF-019)"]
  P -- "Yes, buy another locker" --> L
  G -- no --> L["Location: pin, search or manual address"]
  L --> O["Options: Ready-Made size, delivery window 7, 45 or 90 days"]
  O --> S["Summary: total, CliQ (Visa disabled)"]
  S -- "Confirm and Submit" --> R["Server: PENDING, AWAITING_PAYMENT, amount due locked"]
  R --> K["Snackbar, flow closes"]
  R -. "CMS reject" .-> X["REJECTED"]
  R -. "CMS approve" .-> A["APPROVED: inactive subscription, term starts"]
  A -. "admin API only: stages, proof review" .-> D["PAID"]
  D -. "admin API only: activate" .-> V["ACTIVATED: locker access"]
  T["Manage my lockers: tracking card"] -.- R
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-223 · Choose an option and set the installation location

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose an option and set the installation location — Purchase |
| Expected system response (Designed) | Locker purchase options → Installation location (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The entry is the Home *Buy your locker* tile, behind sign-in. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-027 row). |
| Source-derived behaviour (Implemented) | Implemented: the Home tile *Buy your locker* (Arabic *اشترِ خزانتك*) pushes the buy-locker route with the user ID (DF-027-E001). After the pending check (DF-019), the flow opens on the location step. It shows a map centred on Amman, the current location, a place search, and a pin confirmed by reverse geocoding. If geocoding fails, the label falls back to coordinates, and a manual address form is available (DF-027-E002). The options step comes next. It offers *Ready-Made Locker* in Personal (2 doors) or Family (12 doors) sizes, or *Customized Design*, which leads to phone or WhatsApp support (DF-027-E003). The bloc loads plans only and sets an empty list of catalogue locations. The screen never dispatches a catalogue-location event, so the request always carries a custom latitude, longitude and address (DF-027-E002). The server accepts either a catalogue location or a custom point, never both (DF-027-E009, DF-027-E015). |
| Source-derived reading | Partly consistent: both designed choices exist, but in reverse order (location first, then options). The location is a free map point; existing catalogue locations are not offered. |
| Next state | Options, then the summary. There is no date and time step (DS-224). |
| Alternative branches | Current location, place search or manual entry (DF-027-E002). *Customized Design* leads to support instead of a request (DF-027-E003). Back from options clears the location (DF-027-E002). A second entry is the checkout no-locker gate, in the DF-007 area (DF-027-E001). |
| Error scenarios | Location denied or geocoding failed: coordinates become the label, or the manual form opens with the pin's coordinates (DF-027-E002). Plans fail to load: the options step stays disabled with no message (DF-027-F008). The server refuses a catalogue location that already has a subscription. A custom point is checked only at approval, when the administrator assigns a location (DF-027-E009, DF-027-E013). |
| Screens | UI-183, UI-182 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-027-E001, DF-027-E002, DF-027-E003, DF-027-E009, DF-027-E015 |
| Findings | DF-027-F008 |
| Outstanding questions | None: Q-014, Q-002 and CF-019 do not affect the option or location choice |

### DS-224 · Choose a date and available time slot

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose a date and available time slot — Location selected |
| Expected system response (Designed) | Installation location → Choose date and time (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the options step offers chips *Within 7 Days*, *Within 45 Days* and *Within 90 Days*, snapped to the tiers configured for the plan. It shows an estimated delivery date that the device computes as today plus the chosen days (DF-027-E003). The date is neither sent nor stored. The request carries `deliveryDays`, which selects the server-side price tier (DF-027-E009, DF-027-E015). A completed search found no date picker, time picker, slot or availability model in the buy-locker screens, the bloc or the backend request model (DF-027-E003). |
| Source-derived reading | Inconsistent |
| Next state | Summary (UI-210 role) |
| Alternative branches | Changing the size re-snaps the delivery tier to the plan's tiers (DF-027-E003). |
| Error scenarios | A plan without tiers: the server accepts the request and prices it at the plan price for the billing cycle. A plan with tiers and an unknown day count: the server refuses the request (DF-027-E009). |
| Screens | UI-182, UI-184 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-027-E003, DF-027-E009, DF-027-E015 |
| Findings | DF-027-F006 |
| Outstanding questions | Q-014: who approves installation. The design does not say where slot availability comes from or who confirms the appointment, so no design verdict is possible yet. |

### DS-225 · Review installation details and payment method

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Review installation details and payment method — Slot chosen |
| Expected system response (Designed) | Choose date and time → Locker purchase review and payment (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the summary shows the locker type, delivery option, estimated delivery date, location and a total in JOD (the plan's price for the chosen tier) (DF-027-E004). It offers two payment cards, CliQ and Visa, with CliQ preselected. Visa shows a banner (*Visa and card payments are not available yet. Choose CliQ to submit your request.*) and disables submission. No installation date or slot appears, because none is chosen. The footer reads *Your information is secure and encrypted.* The help text says *No payment is made in the app at this step.* (DF-027-E004). The server accepts CLIQ only and refuses CARD with 422 PAYMENT_METHOD_NOT_AVAILABLE. It recomputes the price from the tier and never takes a client figure (DF-027-E009, DF-027-E010). |
| Source-derived reading | Partly consistent: review and method choice exist; Visa is shown but cannot be used; no slot appears. |
| Next state | Submission (DS-226) |
| Alternative branches | Back returns to the options step (DF-027-E002). |
| Error scenarios | Visa selected: the banner appears and submission stays disabled (DF-027-E004). When the exact tier is missing, the device total falls back to the cheapest tier or the plan price. The server would then refuse the request or price it differently (DF-027-E004, DF-027-E009). The footer's encryption claim does not hold while API traffic defaults to HTTP (SYS-F001). |
| Screens | UI-184, UI-210 |
| Rules | — |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-027-E004, DF-027-E009, DF-027-E010 |
| Findings | — (SYS-F001 cited) |
| Outstanding questions | CF-019 decides which methods UI-210 offers: CliQ and Visa here, cash or CliQ in the shop. Q-002 decides when money is due and what makes it paid. |

### DS-226 · Confirm and submit reservation

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Confirm and submit reservation — Details reviewed |
| Expected system response (Designed) | Locker purchase review and payment → Locker reservation submitted (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Confirm & Submit Reservation* is enabled only with a location, a plan and CliQ. The bloc enters a submitting state, so a second tap is ignored. It builds the request: custom point, plan, billing cycle (always ANNUALLY), delivery days and CLIQ. It then posts `POST /api/v1/locker-subscriptions/requests` without an idempotency key (DF-027-E005). The server takes the caller from the token. It checks the location and the plan, and prices the tier. It locks the amount due and sets PENDING and AWAITING_PAYMENT. It records the PENDING_APPROVAL stage (DF-027-E009, DF-027-E010, DF-027-E019). The response carries the amount due, a payment reference derived from the request ID and `canUploadPaymentProof`. The app's request model has none of these fields (DF-027-E006, DF-027-E008). On success the app shows a green snackbar, *Request submitted. Pending admin approval.*, and closes the flow. There is no confirmation screen (DF-027-E005). |
| Source-derived reading | Inconsistent |
| Next state | The screen that opened the flow. Manage my lockers reloads when the flow returns a positive result. |
| Alternative branches | None. |
| Error scenarios | On a server or network error, the app shows the server's message (fallback *Request failed*). The summary then returns with the data kept (DF-027-E005). A timeout after the server saved the request leads to a duplicate on retry (DF-027-F004). A second pending request is accepted (DF-019, Q-014). |
| Screens | UI-210, UI-211 |
| Rules | — |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-027-E005, DF-027-E006, DF-027-E008, DF-027-E009, DF-027-E010 |
| Findings | DF-027-F001, DF-027-F004, DF-027-F007 |
| Outstanding questions | Q-002 decides what UI-211 must say about payment: when money is due, how to pay, what makes it paid. Q-014 decides who approves and what follows. |

### DS-227 · Track purchase from order to activation

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Track purchase from order to activation — Existing purchase |
| Expected system response (Designed) | Manage my lockers → Locker purchase progress (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *My Orders And Lockers* shows a *Track locker order* call to action while a trackable request exists. It opens Manage my lockers (DF-027-E007). Each relevant request appears there as a tracking card with the current stage and a timeline. The timeline runs Pending approval, Approved, Preparing, Out for delivery, Delivered, Activation in progress, Active, or ends at Rejected or Cancelled. The card also shows the location, billing cycle, submission date and any rejection reason (DF-027-E007). The server computes the stage from the request status and, while APPROVED, from the latest fulfilment stage. Each stage is stamped once in an events table (DF-027-E011, DF-027-E015). A stage change sends a push after commit when push is enabled (DF-027-E017). The card shows no price, amount due, payment status or payment instruction, and the timeline has no payment step (DF-027-E006, DF-027-E007). If the server sends no timeline, the app derives one from the status (DF-027-E007). |
| Source-derived reading | Partly consistent: the order-to-activation timeline exists. Payment is absent from it, and the intermediate stages move only through an admin API with no tool (DS-228). |
| Next state | The card stays at *Approved* until an administrator sets a fulfilment stage or activates (DS-228). |
| Alternative branches | From the pending prompt, *Follow the previous request* shows the same cards (DF-019). A pending card offers *Withdraw* only when the customer holds no subscription (DF-019-F001). |
| Error scenarios | Manage my lockers shows an error view if loading fails. Push copy is fixed English unless an active template exists, and the templates are seeded inactive (DF-027-E017). The server does not know the app language (DF-031-F007). |
| Screens | UI-195, UI-251, UI-226 |
| Rules | DR-199 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-027-E006, DF-027-E007, DF-027-E011, DF-027-E015, DF-027-E017 |
| Findings | DF-027-F001 |
| Outstanding questions | Q-014 decides who updates installation, delivery and activation. Q-002 decides whether payment appears as a stage. |

### DS-228 · Follow the final activation stage

| Field | Value |
|---|---|
| Actor | Operations reviewer |
| User action | Follow the final activation stage — Operations review |
| Expected system response (Designed) | Locker purchase progress → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed. No operator tool was run, and no backend is authorized. The app side stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the backend has admin endpoints for each operator action (DF-027-E008, DF-027-E009, DF-027-E010). They list approved requests and confirm or reject a payment proof. They also set PREPARING, OUT_FOR_DELIVERY, DELIVERED and ACTIVATION_IN_PROGRESS (forward only; a repeat is a no-op), and activate. Activation needs APPROVED and a payment status of PAID. Legacy rows with no payment status are exempt. Activation does not require DELIVERED. It moves the subscription from PENDING_ACTIVATION to ACTIVE, which every access gate checks (DF-027-E013). No device or gateway call is made: access comes from the status change alone (DF-027-E018). The CMS snapshot calls only the pending list, approve and reject. A completed search found no page for several actions: the approved list, fulfilment stages, payment-proof review, activation and the platform payment details (DF-027-E016; SYS-F004). |
| Source-derived reading | Not implemented |
| Next state | ACTIVATED: the customer's card shows *Active* and a push says *Your locker is ready* (DF-027-E017). |
| Alternative branches | An administrator can activate without recording any fulfilment stage (DF-027-E009). |
| Error scenarios | Activation before payment: refused with PAYMENT_NOT_CONFIRMED (DF-027-E009, DF-027-E010). A backward stage, or a stage on a request that is not APPROVED: refused. A proof confirmed on a request already rejected: accepted (DF-027-F003). Concurrent operator actions are not serialized (DF-027-F004). |
| Screens | UI-251 |
| Rules | DR-206 |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-027-E008, DF-027-E009, DF-027-E010, DF-027-E013, DF-027-E016, DF-027-E018 |
| Findings | SYS-F004 (cited), DF-027-F003, DF-027-F004 |
| Outstanding questions | Q-014: who confirms delivery, and whether that confirmation activates the locker |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-223 | UI-183 | Sites 584:1761 | Locker purchase options: Screen | Approve | Unverified | Partially Collected | DF-027-E003 | Implemented as the options step (`_LockerOptionsStep`): *Ready-Made Locker* with Personal and Family sizes, or *Customized Design* through support. In the build it comes after the location step. No visual equivalence is claimed. |
| DS-223 | UI-182 | Sites 584:1689 | Installation location: Screen | Approve | Unverified | Partially Collected | DF-027-E002 | Implemented as the map location step: pin, current location, place search, manual address. Catalogue locations are not offered. |
| DS-224 | UI-182 | Sites 584:1689 | Installation location: Screen | Approve | Unverified | Partially Collected | DF-027-E002 | The confirmed location moves the customer on to the options step, not to a date and time screen. |
| DS-224 | UI-184 | Sites 584:2303 | Choose date and time: Screen | Approve | Confirmed Mismatch | Verified | DF-027-E003 | Not built. Delivery-window chips (7, 45, 90 days) and an estimated date take its place; a completed search found no slot model (DF-027-F006). The design verdict waits on slot ownership (Q-014). |
| DS-225 | UI-184 | Sites 584:2303 | Choose date and time: Screen | Approve | Confirmed Mismatch | Verified | DF-027-E003 | The origin state of DS-225 does not exist; the summary follows the options step. |
| DS-225 | UI-210 | Sites 2505:903 | Locker purchase review and payment: Screen | Notes only | Unverified | Partially Collected | DF-027-E004 | Implemented as the summary step: type, delivery option, estimated date, location, total, CliQ and a disabled Visa card. No amount-due instructions. Methods wait on CF-019 and Q-002. |
| DS-226 | UI-210 | Sites 2505:903 | Locker purchase review and payment: Screen | Notes only | Unverified | Partially Collected | DF-027-E004, DF-027-E005 | *Confirm & Submit Reservation* is enabled only with CliQ. What the customer must be told about payment waits on Q-002. |
| DS-226 | UI-211 | Sites 2505:904 | Locker reservation submitted: Screen | Notes only | Confirmed Mismatch | Verified | DF-027-E005 | Not built: a snackbar and the flow closes (DF-027-F007). Its content depends on Q-002 (payment instructions) and Q-014 (next steps). |
| DS-227 | UI-195 | Sites 1566:756 | Manage my lockers: Screen | Approve | Unverified | Partially Collected | DF-027-E007 | Manage my lockers lists purchase requests as tracking cards, as the step expects. Q-014 does not change this entry. |
| DS-227 | UI-251 | Sites 2884:962 | Locker purchase progress: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-027-E006, DF-027-E007, DF-027-E011 | Implemented as the tracking card and timeline. It has no payment step and no price. Who moves the stages (Q-014), and whether payment is a stage (Q-002), are open. |
| DS-227 | UI-226 | Sites 2882:938 | Track locker order entry: Unframed state / label anchor | Approve | Unverified | Partially Collected | DF-027-E007 | Implemented as the *Track locker order* call to action on *My Orders And Lockers*. It is shown while a trackable request exists. |
| DS-228 | UI-251 | Sites 2884:962 | Locker purchase progress: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-027-E007, DF-027-E011 | The customer timeline ends at *Active*. The operator side has no screen (DS-228, SYS-F004). The delivery confirmation and its link to activation wait on Q-014. |
| — | UI-248 | Sites 252:686 | Choose a new locker installation location: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-027-E002 | The handoff links this embedded screenshot without a step and marks its navigation endpoint unverified. Implemented: the map location step is the only way to choose a new installation location. No design verdict without a step. |

### Screen observations

- **Language.** Every string of the buy-locker flow, the tracking card and the pending prompt has an English and an Arabic key (DF-027-E004, DF-027-E005, DF-027-E007). A native editor has not reviewed the copy.
- **Wording.** The button says *Confirm & Submit Reservation*, the design says *reservation*, and the backend says *purchase request*. The summary footer claims *Your information is secure and encrypted.*, which the default transport does not support (SYS-F001).
- **Help.** Every *Buy new lockers* page carries a help button. The help text describes the steps and says that no payment is made in the app at this step (DF-027-E004).
- **Payment cards.** Visa is shown although it cannot be used; the banner explains it (CF-019).
- **Not assessed.** Large text, right-to-left layout at runtime and TalkBack. Figma is unavailable, so no visual equivalence is claimed.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-199 · The tracking instruction calls for the locker order status through activation.

| Field | Value |
|---|---|
| Requirement | The tracking instruction calls for the locker order status through activation. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Existing purchase |
| Enforced at | Backend: the stage resolver and the request events table ([`currentStage` LockerRequestTracking.kt:75-87](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/tracking/LockerRequestTracking.kt#L75-L87)). App: the tracking card timeline ([`lockerOrderTimelineOf` locker_request_tracking.dart:192-252](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locker_request_tracking.dart#L192-L252)). |
| Implementation behaviour | Implemented: seven forward stages from Pending approval to Active, plus Rejected and Cancelled. Four intermediate stages can be set by an administrator. Stages move forward only, each is stamped once, and each change sends a push (DF-027-E011, DF-027-E015, DF-027-E017). |
| User-facing behaviour | Implemented: a tracking card with the timeline, shown in Manage my lockers and in the pending prompt's previous-request view (DF-027-E007). |
| Exceptions | No payment stage. The stage stays at *Approved* unless an administrator calls the fulfilment API, which no tool offers (SYS-F004). Activation can skip the intermediate stages. |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-027-E007, DF-027-E011, DF-027-E015, DF-027-E017 |
| Rationale | The source meets the rule's tracking requirement. Who updates the stages is open under Q-014, and whether payment is a stage is open under Q-002. |
| Findings | DF-027-F001 |

### DR-206 · The locker-tracking annotation calls for Confirm Delivery at the final operations stage.

| Field | Value |
|---|---|
| Requirement | The locker-tracking annotation calls for Confirm Delivery at the final operations stage. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Operations reviewer; when The operations reviewer reaches the final locker tracking stage |
| Enforced at | Not in any operator tool. Backend only: DELIVERED is one admin-settable stage ([`updateFulfillmentStage` LockerSubscriptionRequestService.kt:182-216](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt#L182-L216)). Activation is a separate action. |
| Implementation behaviour | Implemented: an administrator can record DELIVERED through the API. It does not activate, and activation does not require it (DF-027-E008, DF-027-E009). |
| User-facing behaviour | Customer: a *Delivered* step on the timeline and the push *Your locker was delivered*. Operator: no Confirm Delivery control; the CMS snapshot has no fulfilment page (DF-027-E016; SYS-F004). |
| Exceptions | Delivery can be skipped entirely before activation. |
| Consistency | Missing (operator control) |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-027-E008, DF-027-E009, DF-027-E016 |
| Rationale | A completed CMS search found no caller of the fulfilment or activation endpoints. The backend capability exists, but no operator can use it from a tool. Whether delivery confirmation should activate the locker is open under Q-014. |
| Findings | — (SYS-F004 cited) |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The flow takes orders but cannot collect money through the product. The customer is never shown the amount, destination or reference, yet activation waits for a confirmed payment. Money that arrives on a request later rejected has no refund state. The paid term starts at approval, so the customer loses the waiting time. | DF-027-E006, DF-027-E009, DF-027-E010, DF-027-E013 | DF-027-F001, DF-027-F002, DF-027-F003, DF-027-R01, DF-027-R03 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The built journey differs from the design in three places: no installation slot, no confirmation screen, and payment outside the app. The payment cards conflict with the shop (CF-019). Authority over approval, delivery and activation is open (Q-014). The flow connects to DF-019 (pending prompt), the DF-007 area (no-locker gate entry) and Manage my lockers. | DF-027-E001, DF-027-E003, DF-027-E004, DF-027-E005 | DF-027-F006, DF-027-F007, DF-027-R02, Q-014, Q-002, CF-019 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Clear map-first steps, help on every page, and English and Arabic copy. Friction: no confirmation screen, no payment instructions, no slot, a silent plan-load failure, and a Visa card that cannot be used. The operator has no screen at all after approval. | DF-027-E002, DF-027-E003, DF-027-E004, DF-027-E005, DF-027-E016 | DF-027-F001, DF-027-F007, DF-027-F008 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strong points: a server-authoritative price, CLIQ enforcement, a PAID gate on activation, forward-only stages, a row lock on payment actions, after-commit pushes and identity from the token. Gaps: lifecycle actions are not locked and the entity has no `@Version`; the create call has no idempotency key; proof review ignores the request status; the direct creation endpoint has no role check. Shared: transport (SYS-F001, SYS-F002) and tables outside Flyway (SYS-F003). SYS-F006 reaches this flow's pending and approved lists, which take no reviewer ID (notes). | DF-027-E005, DF-027-E009, DF-027-E010, DF-027-E012, DF-027-E014, DF-027-E019 | DF-027-F003, DF-027-F004, DF-027-F005, DF-027-R04, DF-027-R05, SYS-F001, SYS-F002, SYS-F003, SYS-F006 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Operators can approve or reject in the CMS. Everything after approval needs direct API calls: stages, proof review, activation and the platform payment details (SYS-F004). Flow consequence: every new purchase stops at *Approved*, unpaid, with no tool to move it on. No job expires unpaid or unreviewed requests. There is no refund state to record a return of money. | DF-027-E016, DF-027-E018 | SYS-F004, DF-027-F003 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Finish the payment journey end to end: instructions after submission, receipt upload, a payment step in the timeline and an operator queue. This turns a request that can never be paid in the product into a self-service purchase. | DF-027-E006, DF-027-E008, DF-027-E010, DF-027-E016 | DF-027-R01 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The entry needs sign-in, a backend, and test plans and locations. The isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-027). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Home, *Buy your locker* tile (signed in). Second entry: the checkout no-locker gate. Tracking: *Track locker order* on *My Orders And Lockers*, then Manage my lockers. |
| Evidence still needed | Use the approved non-production backend with a fictional customer and fictional operator, and make no real payment. Configure test plans with delivery tiers and the platform payment details. Then capture: each step in English and Arabic; a CARD attempt; a failed plan load; submission and a retry after a forced timeout. On the operator side: approval with a location, each fulfilment stage, a receipt upload by API, proof rejection and confirmation, activation before and after payment, and the pushes and timeline that follow. |

## 8. Source traceability

Roots: mobile `mobile-codex-release-feedback-20261025/`; backend `3lababee-new/src/main/kotlin/org/cyber/alababee/`; migrations `3lababee-new/src/main/resources/db/migration/`; cms `3lababee-cms-portal-only/`.

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06). Nodes kept: Sites 584:1761, 584:1689, 584:2303, 2505:903, 2505:904, 1566:756, 2884:962, 2882:938, 252:686; notes 2884:939 (DR-199) and 1528:862 (DR-206) | — | — | The designed transitions are inferred | — |
| All | APK | Unverified: not reachable without sign-in and a backend; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-226, DS-227 | APK | Read-only string listing of `lib/x86_64/libapp.so` in the build 19 package (method of SYS-E003; saved census DF-027-E020) | — | — | Request, list and withdraw paths present; no payment, proof, fulfilment or activate path | DF-027-E006, DF-027-E020 |
| DS-223 | Flutter | [`onAddTap` dashboard_screen.dart:161-168](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/dashboard_screen.dart#L161-L168) | `onAddTap` | 161-168 | The Home tile pushes the buy-locker route | DF-027-E001 |
| DS-223 | Flutter | [`AddView` main_dashboard_body.dart:70-76](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/main_dashboard_body.dart#L70-L76) | `AddView` | 70-76 | The tile is bound to `onAddTap` | DF-027-E001 |
| DS-223 | Flutter | [`book_a_locker` add_view.dart:44-49](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/add_view.dart#L44-L49) | `book_a_locker` | 44-49 | Tile label *Buy your locker* | DF-027-E001 |
| DS-223 | Flutter | [`buyLockerSubscriptionScreen` app_router.dart:798-802](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L798-L802) | `buyLockerSubscriptionScreen` | 798-802 | Router case for the buy-locker screen | DF-027-E001 |
| DS-223 | Flutter | [`buyLockerSubscriptionScreen` no_locker_gate_screen.dart:163-167](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/no_locker_gate_screen.dart#L163-L167) | `buyLockerSubscriptionScreen` | 163-167 | Second entry from the checkout no-locker gate | DF-027-E001 |
| DS-223 | Flutter | [`_BuyLockerStep` buy_locker_subscription_map_flow.dart:3](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L3) | `_BuyLockerStep` | 3 | Three steps in order: location, options, summary | DF-027-E002 |
| DS-223 | Flutter | [`_applyConfirmedLocation` buy_locker_subscription_map_flow.dart:197-210](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L197-L210) | `_applyConfirmedLocation` | 197-210 | A confirmed point becomes a custom location | DF-027-E002 |
| DS-223 | Flutter | [`_confirmPinLocation` buy_locker_subscription_map_flow.dart:323-355](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L323-L355) | `_confirmPinLocation` | 323-355 | Reverse geocoding; coordinates as the label on failure | DF-027-E002 |
| DS-223 | Flutter | [`showPlacesSearchSheet` buy_locker_subscription_map_flow.dart:371-395](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L371-L395) | `showPlacesSearchSheet` | 371-395 | Place search for the address | DF-027-E002 |
| DS-223 | Flutter | [`_openManualFallback` buy_locker_subscription_map_flow.dart:398-445](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L398-L445) | `_openManualFallback` | 398-445 | Manual address form | DF-027-E002 |
| DS-223 | Flutter | [`_goBack` buy_locker_subscription_map_flow.dart:566-582](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L566-L582) | `_goBack` | 566-582 | Back from options clears the location; back from location leaves the screen | DF-027-E002 |
| DS-223 | Flutter | [`_onLoadLocationsAndPlans` buy_locker_subscription_bloc.dart:44-66](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/bloc/buy_locker_subscription_bloc.dart#L44-L66) | `_onLoadLocationsAndPlans` | 44-66 | Plans only; empty location list; on error, no state change | DF-027-E002, DF-027-E003 |
| DS-223 | Flutter | [`_LockerOptionsStep` buy_locker_subscription_map_flow.dart:952-1155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L952-L1155) | `_LockerOptionsStep` | 952-1155 | Ready-Made header, sizes, delivery chips, estimated date; Continue disabled without a plan | DF-027-E003 |
| DS-223 | Backend | [`createRequest` LockerSubscriptionRequestService.kt:56-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt#L56-L121) | `createRequest` | 56-121 | Location ID or custom point; guard for a catalogue location only | DF-027-E009 |
| DS-223 | Backend | [`requireLocationAvailableForNewSubscription` UserSubscriptionLocationGuard.kt:16-25](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/userSubscriptions/service/UserSubscriptionLocationGuard.kt#L16-L25) | `requireLocationAvailableForNewSubscription` | 16-25 | One subscription per location, checked in code | DF-027-E013 |
| DS-223 | DB | [`chk_location_or_custom` V37__create_locker_subscription_requests.sql:2-27](../../local/source/3lababee-new/src/main/resources/db/migration/V37__create_locker_subscription_requests.sql#L2-L27) | `chk_location_or_custom` | 2-27 | Request table; location or custom point. Its plan, location and subscription references point to tables outside Flyway (SYS-F003) | DF-027-E015 |
| DS-224 | Flutter | [`_DeliveryTimeChip` buy_locker_subscription_map_flow.dart:1323-1340](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L1323-L1340) | `_DeliveryTimeChip` | 1323-1340 | *Within N Days* chips where the design has date and slot | DF-027-E003 |
| DS-224 | Flutter | [`kLockerDeliveryDayOptions` buy_locker_subscription_state.dart:5](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/bloc/buy_locker_subscription_state.dart#L5) | `kLockerDeliveryDayOptions` | 5 | Default tiers 7, 45, 90 days | DF-027-E003 |
| DS-224 | Flutter | [`estimatedDeliveryDate` buy_locker_subscription_state.dart:150-151](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/bloc/buy_locker_subscription_state.dart#L150-L151) | `estimatedDeliveryDate` | 150-151 | Device date: now plus the chosen days; not sent | DF-027-E003 |
| DS-224 | Backend | [`quotedPrice` LockerSubscriptionRequestService.kt:73-84](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt#L73-L84) | `quotedPrice` | 73-84 | Delivery days select the server price tier | DF-027-E009 |
| DS-224 | DB | [`locker_plan_delivery_prices` V71__locker_delivery_pricing_and_activation.sql:10-24](../../local/source/3lababee-new/src/main/resources/db/migration/V71__locker_delivery_pricing_and_activation.sql#L10-L24) | `locker_plan_delivery_prices` | 10-24 | Tier table; PENDING_ACTIVATION status; delivery days and quoted price on the request | DF-027-E015 |
| DS-224 | All layers | Searched: no slot, date picker, time picker or availability model | — | — | Completed search record | DF-027-E003 |
| DS-225 | Flutter | [`_OrderSummaryStep` buy_locker_subscription_map_flow.dart:1503-1678](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L1503-L1678) | `_OrderSummaryStep` | 1503-1678 | Summary rows, payment cards, submit, footer | DF-027-E004 |
| DS-225 | Flutter | [`SelectPaymentMethodEvent` buy_locker_subscription_map_flow.dart:1588-1608](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L1588-L1608) | `SelectPaymentMethodEvent` | 1588-1608 | CliQ and Visa cards | DF-027-E004 |
| DS-225 | Flutter | [`card_payment_coming_soon_banner` buy_locker_subscription_map_flow.dart:1609-1634](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L1609-L1634) | `card_payment_coming_soon_banner` | 1609-1634 | Banner when Visa is chosen | DF-027-E004 |
| DS-225 | Flutter | [`secure_checkout_footer` buy_locker_subscription_map_flow.dart:1664-1669](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L1664-L1669) | `secure_checkout_footer` | 1664-1669 | Encryption claim in the footer | DF-027-E004 |
| DS-225 | Flutter | [`totalPurchasePrice` buy_locker_subscription_state.dart:153-161](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/bloc/buy_locker_subscription_state.dart#L153-L161) | `totalPurchasePrice` | 153-161 | Device total with fallbacks | DF-027-E004 |
| DS-225 | Flutter | [`canSubmitOrder` buy_locker_subscription_state.dart:175-176](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/bloc/buy_locker_subscription_state.dart#L175-L176) | `canSubmitOrder` | 175-176 | Submission requires CliQ | DF-027-E004 |
| DS-225 | Flutter | [`feature_help_buy_locker_steps` en.json:1186-1188](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1186-L1188) | `feature_help_buy_locker_steps` | 1186-1188 | Help: CliQ only; no payment in the app at this step; works once delivered and activated | DF-027-E004 |
| DS-225 | Backend | [`resolvePaymentMethod` LockerSubscriptionRequestService.kt:294-304](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt#L294-L304) | `resolvePaymentMethod` | 294-304 | CARD refused with 422 | DF-027-E009 |
| DS-225 | Backend | [`LockerPaymentMethod` LockerRequestPayment.kt:20-35](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/payment/LockerRequestPayment.kt#L20-L35) | `LockerPaymentMethod` | 20-35 | CLIQ and CARD; only CLIQ accepted; default CLIQ | DF-027-E010 |
| DS-226 | Flutter | [`_onSubmitSubscriptionRequest` buy_locker_subscription_bloc.dart:281-332](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/bloc/buy_locker_subscription_bloc.dart#L281-L332) | `_onSubmitSubscriptionRequest` | 281-332 | Submitting state, request body, error handling | DF-027-E005 |
| DS-226 | Flutter | [`request_submitted_pending_approval` buy_locker_subscription_screen.dart:190-217](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L190-L217) | `request_submitted_pending_approval` | 190-217 | Snackbar and close; no confirmation screen | DF-027-E005 |
| DS-226 | Flutter | [`createSubscriptionRequest` locker_dashboard_repository_imp.dart:204-214](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/locker_dashboard_repository_imp.dart#L204-L214) | `createSubscriptionRequest` | 204-214 | No idempotency key passed | DF-027-E005 |
| DS-226 | Flutter | [`_checkoutIdempotencyKey` locker_dashboard_repository_imp.dart:143](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/locker_dashboard_repository_imp.dart#L143) | `_checkoutIdempotencyKey` | 143 | The smart-shop checkout does send one | DF-027-E005 |
| DS-226 | API | [`createSubscriptionRequest` alababee_api.dart:430-434](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L430-L434) | `createSubscriptionRequest` | 430-434 | `POST v1/locker-subscriptions/requests` | DF-027-E005 |
| DS-226 | API | [`withdrawSubscriptionRequest` alababee_api.dart:421-445](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L421-L445) | `withdrawSubscriptionRequest` | 421-445 | The full locker request client: plans, create, request, list, withdraw; no payment endpoint | DF-027-E006 |
| DS-226 | Flutter | [`SubscriptionRequestItem` subscription_request_item.dart:28-89](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/locker_subscription/subscription_request_item.dart#L28-L89) | `SubscriptionRequestItem` | 28-89 | No payment status, amount due, reference, proof or `canWithdraw` field | DF-027-E006 |
| DS-226 | Backend | [`createRequest` LockerSubscriptionRequestController.kt:33-47](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt#L33-L47) | `createRequest` | 33-47 | Create endpoint | DF-027-E008 |
| DS-226 | Backend | [`paymentReference` SubscriptionRequestDtos.kt:183-208](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/dto/SubscriptionRequestDtos.kt#L183-L208) | `paymentReference` | 183-208 | Response payment fields the app ignores | DF-027-E008 |
| DS-226 | Backend | [`amountDue` LockerRequestPaymentRules.kt:28-36](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/payment/LockerRequestPaymentRules.kt#L28-L36) | `amountDue` | 28-36 | Amount locked at submission: tier price or plan price | DF-027-E010 |
| DS-226 | DB | [`payment_status` V158__locker_request_payment.sql:10-31](../../local/source/3lababee-new/src/main/resources/db/migration/V158__locker_request_payment.sql#L10-L31) | `payment_status` | 10-31 | Payment columns; NULL marks a legacy request exempt from the gate | DF-027-E015 |
| DS-227 | Flutter | [`LockerOrderTrackingCta` locker_dashboard_screen.dart:330-346](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L330-L346) | `LockerOrderTrackingCta` | 330-346 | *Track locker order* opens Manage my lockers | DF-027-E007 |
| DS-227 | Flutter | [`manageMyLockersScreen` app_router.dart:789-796](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L789-L796) | `manageMyLockersScreen` | 789-796 | Router case for Manage my lockers | DF-027-E001 |
| DS-227 | Flutter | [`LockerOrderTrackingCard` manage_my_lockers_content.dart:92-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L92-L96) | `LockerOrderTrackingCard` | 92-96 | Purchase requests listed as tracking cards | DF-027-E007 |
| DS-227 | Flutter | [`LockerOrderStage` locker_request_tracking.dart:9-33](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locker_request_tracking.dart#L9-L33) | `LockerOrderStage` | 9-33 | Client stages and journey; no payment stage | DF-027-E007 |
| DS-227 | Flutter | [`lockerOrderStageOf` locker_request_tracking.dart:109-124](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locker_request_tracking.dart#L109-L124) | `lockerOrderStageOf` | 109-124 | Server stage first, else derived from the status | DF-027-E007 |
| DS-227 | Flutter | [`LockerOrderTrackingCard` locker_order_tracking_card.dart:17-71](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/widgets/locker_order_tracking_card.dart#L17-L71) | `LockerOrderTrackingCard` | 17-71 | Card content; *Withdraw* only when a callback is given | DF-027-E007 |
| DS-227 | Flutter | [`LockerOrderTimeline` locker_order_tracking_card.dart:217-241](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/widgets/locker_order_tracking_card.dart#L217-L241) | `LockerOrderTimeline` | 217-241 | Timeline widget | DF-027-E007 |
| DS-227 | Backend | [`getMyRequests` LockerSubscriptionRequestController.kt:49-62](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt#L49-L62) | `getMyRequests` | 49-62 | The customer's requests with stage and timeline | DF-027-E008 |
| DS-227 | Backend | [`LockerRequestTrackingStage` LockerRequestTracking.kt:15-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/tracking/LockerRequestTracking.kt#L15-L55) | `LockerRequestTrackingStage` | 15-55 | Server stages; admin-settable subset | DF-027-E011 |
| DS-227 | Backend | [`timeline` LockerRequestTracking.kt:104-139](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/tracking/LockerRequestTracking.kt#L104-L139) | `timeline` | 104-139 | Server-rendered timeline | DF-027-E011 |
| DS-227 | DB | [`ux_locker_request_events_stage` V134__locker_request_fulfillment_tracking.sql:25-40](../../local/source/3lababee-new/src/main/resources/db/migration/V134__locker_request_fulfillment_tracking.sql#L25-L40) | `ux_locker_request_events_stage` | 25-40 | Events table; one stamp per stage | DF-027-E015 |
| DS-227 | External | [`notifyLockerRequestStageChanged` AppPushNotificationService.kt:772-799](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L772-L799) | `notifyLockerRequestStageChanged` | 772-799 | Stage push, gated by push flags; fixed English copy | DF-027-E017 |
| DS-228 | Backend | [`updateFulfillmentStage` LockerSubscriptionRequestController.kt:105-127](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt#L105-L127) | `updateFulfillmentStage` | 105-127 | Admin stage endpoint; *activation does not require it* | DF-027-E008 |
| DS-228 | Backend | [`activate` LockerSubscriptionRequestController.kt:129-144](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt#L129-L144) | `activate` | 129-144 | Admin activation endpoint | DF-027-E008 |
| DS-228 | Backend | [`confirmPaymentProof` LockerSubscriptionRequestController.kt:203-219](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt#L203-L219) | `confirmPaymentProof` | 203-219 | Admin proof confirmation endpoint | DF-027-E008 |
| DS-228 | Backend | [`activate` LockerSubscriptionRequestService.kt:222-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt#L222-L249) | `activate` | 222-249 | APPROVED and payment settled, then activation | DF-027-E009 |
| DS-228 | Backend | [`isPaymentSettledForActivation` LockerRequestPaymentRules.kt:51-56](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/payment/LockerRequestPaymentRules.kt#L51-L56) | `isPaymentSettledForActivation` | 51-56 | PAID, or no payment status (legacy) | DF-027-E010 |
| DS-228 | Backend | [`confirmProof` LockerRequestPaymentService.kt:101-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/payment/LockerRequestPaymentService.kt#L101-L120) | `confirmProof` | 101-120 | Proof confirmed, request PAID | DF-027-E010 |
| DS-228 | Backend | [`loadForReview` LockerRequestPaymentService.kt:156-172](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/payment/LockerRequestPaymentService.kt#L156-L172) | `loadForReview` | 156-172 | Locks the row; checks the proof, not the request status | DF-027-E010 |
| DS-228 | Backend | [`createSubscription` EnhancedLockerSubscriptionServiceImpl.kt:100-140](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt#L100-L140) | `createSubscription` | 100-140 | At approval: inactive subscription; start and end dates set | DF-027-E013 |
| DS-228 | Backend | [`activateSubscription` EnhancedLockerSubscriptionServiceImpl.kt:143-171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt#L143-L171) | `activateSubscription` | 143-171 | ACTIVE; dates unchanged | DF-027-E013 |
| DS-228 | Backend | [`isLive` PersonalLockerDoorControlService.kt:383-386](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L383-L386) | `isLive` | 383-386 | Door control needs active, ACTIVE and an end date in the future | DF-027-E013 |
| DS-228 | Backend | [`isLive` AccessibleSubscriptionResolver.kt:54-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/AccessibleSubscriptionResolver.kt#L54-L55) | `isLive` | 54-55 | Access resolution needs ACTIVE | DF-027-E013 |
| DS-228 | Backend | [`AdminPlatformPaymentDetailsController` AdminPlatformPaymentDetailsController.kt:23-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/settings/payment/api/AdminPlatformPaymentDetailsController.kt#L23-L40) | `AdminPlatformPaymentDetailsController` | 23-40 | Admin API for the platform's CliQ and bank details | DF-027-E016 |
| DS-228 | DB | [`platform_payment_details` V158__locker_request_payment.sql:55-66](../../local/source/3lababee-new/src/main/resources/db/migration/V158__locker_request_payment.sql#L55-L66) | `platform_payment_details` | 55-66 | Comment says it is edited from the CMS settings page | DF-027-E015 |
| DS-228 | CMS | [`approveSubscriptionRequest` locker-subscription.service.ts:401-423](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/locker-subscription.service.ts#L401-L423) | `approveSubscriptionRequest` | 401-423 | The CMS approves with a location | DF-027-E016 |
| DS-228 | CMS | [`handleApprove` LockerManagementDashboard.tsx:1124-1138](../../local/source/3lababee-cms-portal-only/src/presentation/components/lockers/LockerManagementDashboard.tsx#L1124-L1138) | `handleApprove` | 1124-1138 | Approve action in the dashboard; reject at 1140-1150 | DF-027-E016 |
| All | CMS | Searched: no caller of the approved list, fulfilment, activation, payment-proof or payment-details endpoints; cited as SYS-F004 | — | — | Recorded search, re-run | DF-027-E016 |
| All | Device | Searched: no locker client or device gateway call in the request, payment or subscription services; [`useForLockerFlows` DeviceGatewayProperties.kt:16](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/hardware/devicegateway/DeviceGatewayProperties.kt#L16) defaults to false | `useForLockerFlows` | 16 | Access is a status change; no hardware is touched | DF-027-E018 |
| All | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | The user ID comes from the token principal, not the `X-User-Id` header | DF-027-E019 |
| — | Backend | [`createSubscription` EnhancedLockerSubscriptionController.kt:102-129](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/EnhancedLockerSubscriptionController.kt#L102-L129) | `createSubscription` | 102-129 | Direct creation with no role check | DF-027-E014 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Location denied or geocoding fails | DS-223 | Device | Source-derived | A usable address | Coordinates become the label, or the manual form opens with the pin's coordinates | Partially Collected | DF-027-E002 | — |
| NS-2 Plans fail to load | DS-223 | Offline | Source-derived | Proposed (platform practice): a message and a retry | The options step stays disabled with no message and no retry | Partially Collected | DF-027-E003 | DF-027-F008 |
| NS-3 Visa selected | DS-225 | Validation | Source-derived | Designed: Visa offered (open under CF-019) | Banner; submission disabled. The server refuses CARD with 422 | Partially Collected | DF-027-E004, DF-027-E010 | — |
| NS-4 Double tap on submit | DS-226 | Concurrency | Source-derived | One request | The bloc ignores taps while submitting | Partially Collected | DF-027-E005 | — |
| NS-5 Timeout after the server saved; customer retries | DS-226 | Idempotency | Source-derived | Proposed (platform practice): one request per intent | No idempotency key and no duplicate check; a second request is created | Partially Collected | DF-027-E005, DF-027-E009 | DF-027-F004 |
| NS-6 Second purchase while one is pending | DS-226 | Duplicate | Source-derived | Designed: allowed after the prompt (DR-003) | The server accepts any number of pending requests | Partially Collected | DF-027-E009 | — (Q-014) |
| NS-7 Activation before payment | DS-228 | State transition | Source-derived | Implemented (declared in the code): activation waits for the money | Refused with PAYMENT_NOT_CONFIRMED. Legacy rows with no payment status are exempt | Partially Collected | DF-027-E009, DF-027-E010, DF-027-E015 | — |
| NS-8 Administrator rejects a request whose payment is under review or paid | DS-228 | State transition | Source-derived | Implemented (declared in the code): cancelling after money may have left needs a person; a REJECTED order takes no payment | `reject` checks only PENDING; the payment status is kept; no refund state | Partially Collected | DF-027-E009, DF-027-E010 | DF-027-F003 |
| NS-9 Proof confirmed after the request was rejected or withdrawn | DS-228 | State transition | Source-derived | Refused | Accepted: the check covers only the proof's status; the request becomes PAID while REJECTED or CANCELLED | Partially Collected | DF-027-E010 | DF-027-F003 |
| NS-10 Withdraw while a receipt upload commits | DS-227 | Concurrency | Source-derived | One consistent outcome | Withdraw reads without a lock; its save can write CANCELLED over UNDER_REVIEW with a proof pending. Not reproduced | Partially Collected | DF-027-E009, DF-027-E012 | DF-027-F004 |
| NS-11 Two administrators approve at once | DS-228 | Concurrency | Source-derived | One subscription | No lock: both may pass the PENDING check and the location guard, giving two subscriptions. Not reproduced | Partially Collected | DF-027-E009, DF-027-E012, DF-027-E013 | DF-027-F004 |
| NS-12 Approved locker cannot be delivered | DS-228 | Cancellation | Source-derived | A defined exit with a refund | No transition out of APPROVED except activation; the inactive subscription keeps the location | Partially Collected | DF-027-E009, DF-027-E013 | DF-027-F003 |
| NS-13 Request never paid or never reviewed | DS-226, DS-228 | Timeout | Source-derived | Proposed (platform practice): a time limit or a reminder | No scheduled job: requests stay PENDING or APPROVED indefinitely | Partially Collected | DF-027-E018 | — (Q-014) |
| NS-14 Activation without delivery | DS-228 | State transition | Source-derived | Open under Q-014 (DR-206) | Allowed; DELIVERED is not required | Partially Collected | DF-027-E008, DF-027-E009 | — |
| NS-15 Customer calls the direct subscription endpoint | — | Permission | Source-derived | Implemented (declared in the code): subscriptions come from an approved purchase | Accepted: a PENDING_ACTIVATION subscription that blocks the location | Partially Collected | DF-027-E013, DF-027-E014 | DF-027-F005 |
| NS-16 Another customer's request ID on withdraw, payment view or receipt upload | DS-227 | Permission | Source-derived | Refused | Owner check (or administrator) on all three; identity from the token | Partially Collected | DF-027-E009, DF-027-E010, DF-027-E019 | — |
| NS-17 Platform payment details not configured | DS-228 | Configuration | Source-derived | Payment possible | Receipt upload refused with PAYMENT_DETAILS_NOT_CONFIGURED; no CMS page sets the details | Partially Collected | DF-027-E010, DF-027-E016 | — (SYS-F004) |
| NS-18 Request data and receipts in transit | All | Security | Source-derived | Proposed (security baseline): encrypted, validated transport | The HTTP default and disabled certificate validation apply to every call here | Partially Collected | DF-027-E004 | SYS-F001, SYS-F002 |
| NS-19 Arabic layout, large text and TalkBack | DS-223 to DS-227 | Accessibility | Unverified | Readable, mirrored, operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-027-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/dashboard/dashboard_screen.dart:161-168`; `lib/presentation/screens/dashboard/widgets/main_dashboard_body.dart:57-76`; `lib/presentation/screens/dashboard/widgets/add_view.dart:44-49`; `lib/application/app_router.dart:789-802`; `lib/common/constants/routes.dart:57`; `lib/presentation/screens/checkout_flow/no_locker_gate_screen.dart:163-167`; `assets/translations/en.json:112` and the same key in `ar.json` | 2026-12-23 | Yes | DS-223, DS-227 |
| DF-027-E002 | Source citation and search | Flutter | mobile: `lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart:3, 16, 197-210, 323-355, 371-395, 398-445, 566-582, 643-648`; `.../bloc/buy_locker_subscription_bloc.dart:44-66`. Search: the buy-locker screens dispatch only ClearLocationSelectionEvent, LoadLocationsAndPlansEvent, SelectLockerSizeEvent, SelectDeliveryDaysEvent, SelectPaymentMethodEvent, SetCustomLocationEvent and SubmitSubscriptionRequestEvent. SelectLocationEvent, SearchLocationsEvent, LoadMoreLocationsEvent and SelectBillingCycleEvent of this bloc are never dispatched. | 2026-12-23 | Yes | DS-223, DS-224, UI-182, UI-248 |
| DF-027-E003 | Source citation and search | Flutter, Backend | mobile: `buy_locker_subscription_map_flow.dart:952-1155, 1323-1340, 1384`; `.../bloc/buy_locker_subscription_state.dart:5, 147-161`; `.../bloc/buy_locker_subscription_bloc.dart:44-66`; `assets/translations/en.json:1188`. Search of the buy-locker folder for `timeSlot`, `time_slot`, `DatePicker`, `showDatePicker`, `showTimePicker`, `availability`, `calendar`: no hit except a calendar icon. Backend `main/locker/subscriptionrequest/`: no slot, appointment or installation-date field. | 2026-12-23 | Yes | DS-223, DS-224, UI-183, UI-184, AC-1, DF-027-F006, DF-027-F008 |
| DF-027-E004 | Source citation | Flutter | mobile: `buy_locker_subscription_map_flow.dart:1503-1678`; `.../bloc/buy_locker_subscription_state.dart:153-161, 175-176`; `assets/translations/en.json:390, 459, 1186-1188, 2276` and the same keys in `ar.json` | 2026-12-23 | Yes | DS-225, DS-226, UI-210, CF-019, DF-027-F001 |
| DF-027-E005 | Source citation | Flutter | mobile: `.../bloc/buy_locker_subscription_bloc.dart:281-332`; `.../buy_locker_subscription_screen.dart:190-217`; `lib/data/repository/locker_dashboard_repository_imp.dart:143, 204-226`; `lib/data/api_services/alababee_api.dart:430-445`; `assets/translations/en.json:2217` | 2026-12-23 | Yes | DS-226, UI-211, AC-2, DF-027-F004, DF-027-F007 |
| DF-027-E006 | Search record and package string listing | Flutter, APK | mobile: `lib/data/api_services/alababee_api.dart:421-445`; `lib/data/models/responses/locker_subscription/subscription_request_item.dart:28-89`. Search of `lib/` and `assets/translations/` for `payment/proofs`, `requestId}/payment`, `LockerRequestPayment`, `lockerPayment`, `paymentReference`, `cliqAlias`, `amountDue`, `amount_due`: no locker hit (the `payment-proofs` hits belong to orders and subscription services). Build 19: read-only string listing of `lib/x86_64/libapp.so` in `local/originals/alababee-1.0.0-19-release.apk` (SYS-E003 method). The request, list, withdraw, approve and reject paths are present. `/payment`, `/payment/proofs`, `/proofs`, `/fulfillment`, `/activate`, `cliqAlias`, `paymentReference`, `amountDue` and `canWithdraw` are absent. The package hash was unchanged. The listing is not a runtime observation. Its counts were later saved as the static census DF-027-E020. | 2026-12-23 | Yes | DS-226, DS-227, DF-027-F001 |
| DF-027-E007 | Source citation | Flutter | mobile: `lib/utils/locker_request_tracking.dart:9-33, 109-134, 159-176, 192-252`; `lib/presentation/screens/lockers_flow/widgets/locker_order_tracking_card.dart:17-71, 182-190, 217-241`; `lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart:330-346`; `lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart:185-200`; `.../manage_my_lockers/widgets/manage_my_lockers_content.dart:92-96`; `.../manage_my_lockers/widgets/no_subscription_lockers_view.dart:28-51`; `assets/translations/en.json:2712` | 2026-12-23 | Yes | DS-227, DS-228, UI-195, UI-226, UI-251, DR-199, AC-3 |
| DF-027-E008 | Source citation | Backend | backend: `main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt:33-62, 64-103, 105-144, 146-201, 203-257`; `main/locker/subscriptionrequest/dto/SubscriptionRequestDtos.kt:56-60, 66-93, 183-208, 335-364` | 2026-12-23 | Yes | DS-226 to DS-228, DR-206, DF-027-F001 |
| DF-027-E009 | Source citation | Backend | backend: `main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt:56-121, 144-172, 182-216, 222-249, 251-272, 274-291, 294-304, 319-334, 340-368` | 2026-12-23 | Yes | DS-223 to DS-228, DR-206, DF-027-F003, DF-027-F004 |
| DF-027-E010 | Source citation | Backend | backend: `main/locker/subscriptionrequest/payment/LockerRequestPaymentService.kt:24-31, 37, 46-95, 101-150, 156-181`; `.../payment/LockerRequestPaymentRules.kt:17-67`; `.../payment/LockerRequestPayment.kt:20-104`; `.../payment/LockerPaymentRefusal.kt:18-41`. Line 37 holds a default upload base URL with an http scheme and an IPv4 literal; the value is not reproduced. | 2026-12-23 | Yes: host not reproduced | DS-225, DS-226, DS-228, DF-027-F001, DF-027-F003, Q-002 |
| DF-027-E011 | Source citation | Backend | backend: `main/locker/subscriptionrequest/tracking/LockerRequestTracking.kt:15-55, 73-139` | 2026-12-23 | Yes | DS-227, DS-228, DR-199 |
| DF-027-E012 | Source citation and search | Backend | backend: `main/locker/subscriptionrequest/LockerSubscriptionRequest.kt:13-120`; `main/locker/subscriptionrequest/LockerSubscriptionRequestRepository.kt:14-17`. Search: no `@Version` in `main/locker/`. The request repository's `findByIdForUpdate` is called only from `LockerRequestPaymentService.kt:61, 157`. `@Version` is used by the product, product-attribute, subscription-service, dispatch-invitation and chat-draft entities; the main order entity has none (`OrdersEntity.kt:300-309`, "Not a JPA `@Version`"). | 2026-12-23 | Yes | DF-027-F004 |
| DF-027-E013 | Source citation and search | Backend | backend: `main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt:100-171`; `main/locker/userSubscriptions/service/UserSubscriptionLocationGuard.kt:16-25`; `main/locker/access/AccessibleSubscriptionResolver.kt:54-55`; `main/locker/access/PersonalLockerDoorControlService.kt:383-386`. Search: `activateSubscription(` is called only from `LockerSubscriptionRequestService.kt:240`. | 2026-12-23 | Yes | DS-228, DF-027-F002, DF-027-F005 |
| DF-027-E014 | Source citation | Backend, Flutter, CMS | backend: `main/locker/EnhancedLockerSubscriptionController.kt:102-166`; `main/config/SecurityConfig.kt:228-231`; mobile: `lib/data/api_services/alababee_api.dart:424-428` (declared, no screen calls it); cms: `src/infrastructure/services/locker-subscription.service.ts:161-166` | 2026-12-23 | Yes | DF-027-F005 |
| DF-027-E015 | Migration citation | DB | migrations: `V37__create_locker_subscription_requests.sql:2-27`; `V71__locker_delivery_pricing_and_activation.sql:10-24`; `V134__locker_request_fulfillment_tracking.sql:15-40, 68-75`; `V158__locker_request_payment.sql:10-78` | 2026-12-23 | Yes | DS-223 to DS-228, DR-199, SYS-F003 |
| DF-027-E016 | Source citation and recorded CMS search (re-run) | CMS, Backend | cms: `src/infrastructure/services/locker-subscription.service.ts:384-445`; `src/presentation/components/lockers/LockerManagementDashboard.tsx:230-245, 1124-1150`; `src/app/dashboard/locker-subscriptions/page.tsx:4-7`. Re-run on cms `src`, case-insensitive: `fulfil`, `/activate`, `payment/proofs`, `payment-proofs`, `requests/approved`, `paymentStatus` (orders only), `cliq`, `iban`, `payment-details`, `bankName`. No locker-request hit. The settings pages (app-configs, email, firebase, legal, localizations, map, roles, sms, stripe) include no payment-details page. backend: `main/settings/payment/api/AdminPlatformPaymentDetailsController.kt:23-40`. `review_matrix.csv`, row DF-027, layer `cms`; SYS-E005. | 2026-12-23 | Yes | DS-228, DR-206, AC-3, SYS-F004 |
| DF-027-E017 | Source citation | External, DB | backend: `main/notifications/AppPushNotificationService.kt:772-799`; `main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt:340-368`; migrations: `V134__locker_request_fulfillment_tracking.sql:68-75`, `V158__locker_request_payment.sql:68-78` (templates seeded inactive) | 2026-12-23 | Yes | DS-227, DR-199 |
| DF-027-E018 | Search record | Backend, Device | backend: `main/locker/LockerSubscriptionScheduler.kt:8-28` (no request job). The request repository is referenced only by the request service, the payment service and itself. Search for `LockerClient`, `LockerServiceClient`, `DeviceGateway`, `openLocker`, `lockerClient` in `main/locker/subscriptionrequest/` and `EnhancedLockerSubscriptionServiceImpl.kt`: none. `main/order/client/hardware/devicegateway/DeviceGatewayProperties.kt:16`. | 2026-12-23 | Yes | DS-228, NS-13, Q-014 |
| DF-027-E019 | Source citation | Backend | backend: `main/config/CurrentUserIdArgumentResolver.kt:28-37`; `main/config/SecurityConfig.kt:201-206` | 2026-12-23 | Yes | DS-226, NS-16 |
| DF-027-E020 | Binary string census of build 19 (static, read-only) | APK | `local/evidence/DF-027/logs/DF-027-build19-locker-payment-string-census.txt` | 2026-12-23 | Yes: counts only | DF-027-F001 |

Session evidence is cited, not registered: RTB-E014 marks the sign-in access boundary only ([RUNTIME.md](../RUNTIME.md)).

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-014 | DS-224 (installation approval); DS-226 (what follows submission); DS-227, UI-251 and DR-199 (who moves the stages); DS-228, UI-251 and DR-206 (who confirms delivery, and whether that activates) | DS-224, DS-226 to DS-228, UI-251, DR-199, DR-206 and the whole flow stay *Notes only* until it is decided. The built model: the CMS approves, an admin API does the rest, and activation waits for payment but not delivery. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-014) | Drafted |
| Q-002 | DS-225, DS-226 (UI-210, UI-211): when the locker price is due and what makes it paid; DS-227 (UI-251): whether payment is a stage. Locker context only; the shop contexts belong to DF-007, DF-008, DF-009 and DF-020. | DS-225, DS-226, their screens and UI-251 stay *Notes only*. Built: CliQ or bank transfer, a receipt confirmed by an administrator, activation after PAID; the app offers no payment step. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-002) | Drafted |
| CF-019 | DS-225, DS-226 (UI-210): CliQ and Visa on the locker review, against cash or CliQ in the shop (UI-056) | UI-210 stays *Notes only*. Built: CliQ only; Visa shown and refused. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-019) | Drafted |

## 12. Findings

### DF-027-F001 · The customer has no way to pay for a locker purchase in the app

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-027 · DS-225, DS-226, DS-227 (consequence at DS-228) · UI-210, UI-211, UI-251 · DR-199 |
| Affected actor | Customer buying a locker; operations reviewer waiting to activate |
| Preconditions | A purchase submitted with payment tracking in place (payment status AWAITING_PAYMENT) |
| Reproduction steps | Not reproducible at runtime here. Static path: 1. Submit a purchase (DS-226). 2. Look for the amount due, the destination, the reference or a receipt upload. Check the summary, the confirmation, the tracking card and Manage my lockers. 3. Ask an administrator to activate. Result (source-derived): the app has no payment information and no upload. Activation is refused with PAYMENT_NOT_CONFIRMED. |
| Expected behaviour | Implemented (declared in the backend): the customer transfers the amount due by CliQ or bank transfer to the platform's details. The customer uploads the receipt, and an administrator confirms it. Activation waits for that confirmation (`LockerRequestPaymentService` header comment; `isPaymentSettledForActivation`). Designed: UI-210 is *Locker purchase review and payment*. When money is due and what makes it paid are open under Q-002. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the backend exposes a payment view to the owner: amount due, currency, reference, CliQ alias, IBAN, bank and account name, and proofs. It also accepts a receipt upload from the owner (DF-027-E008, DF-027-E010). The mobile client declares no locker payment endpoint, and the request model has no payment field. A completed search of `lib/` and the translations found no locker payment screen or call (DF-027-E006). The build 19 library contains the request, list and withdraw paths but none of the locker payment paths or field names (`payment/proofs`, `cliqAlias`, `amountDue`, `paymentReference`: 0 occurrences); this static census supports, but cannot by itself prove, the absence in build 19 (DF-027-E020). The help text says *No payment is made in the app at this step.* (DF-027-E004). Activation requires PAID. Only legacy rows with no payment status are exempt (DF-027-E009, DF-027-E010, DF-027-E015). |
| Evidence IDs | DF-027-E004, DF-027-E006, DF-027-E008, DF-027-E009, DF-027-E010, DF-027-E015, DF-027-E020 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The backend payment feature (V158) has no client in the mobile snapshot or in build 19. The app was not extended when payment became a precondition of activation. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The customer is not told how much to pay, where, or with which reference, and cannot send a receipt. The purchase waits with no explanation. |
| Business impact | README 29.2 Critical (d). On the reviewed baseline, no new purchase can reach an active locker without engineering calling the API, because the CMS snapshot also lacks the operator pages (SYS-F004). Locker revenue depends on off-system handling. If the CMS in use can record and confirm a receipt for the customer, the rating falls to High (c). |
| Operational impact | Support must give payment details by phone or chat and collect receipts off-system. Operations cannot match money to requests in a tool. |
| Recommendation type | Implement |
| Recommended correction | After submission and on the tracking card, show the amount due, destination and reference from `GET .../requests/{requestId}/payment`. Let the customer upload a receipt through the existing file upload and `POST .../payment/proofs`. Show the proof status and rejection reasons. Add the request's payment fields to the model, and correct the help text. |
| Alternatives | A card gateway, if Q-002 and CF-019 allow cards. Or record off-app payments in an operator tool only; the app must then still say how to pay. |
| Acceptance criteria | After submitting, the customer sees the amount due, destination and reference. The customer uploads a receipt and sees its review status. After confirmation the purchase shows as paid, and the activation gate passes. |
| Retest requirements | Non-production backend with platform payment details configured, a fictional customer and no real transfer. Test upload, rejection with a reason, a new upload and confirmation, in English and Arabic. |
| Shared reference | SYS-F004 (operator side); SYS-F001 (receipts in transit) |
| Status | Draft |

### DF-027-F002 · The paid term starts at approval, before the customer has access

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-027 · DS-227, DS-228 · UI-251 |
| Affected actor | Customer |
| Preconditions | A purchase approved, then delivered and activated later |
| Reproduction steps | Not reproducible here. Static: approve a request (the app always sends the annual cycle) with the 90-day tier. Activate after delivery, then compare the subscription's end date with the activation date. |
| Expected behaviour | No design or declared rule sets when the term starts. Proposed (platform practice): the paid term begins when access begins, or the customer is told before paying that it begins at approval. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: approval creates the subscription inactive, with the start date now and the end date one month or one year later. Activation sets ACTIVE and leaves both dates unchanged. Door control and other access checks require the end date to be in the future (DF-027-E013). The app always sends ANNUALLY (DF-027-E005). The delivery window alone can be 90 days (DF-027-E003). |
| Evidence IDs | DF-027-E003, DF-027-E005, DF-027-E013 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The term dates are set when the subscription row is created. Activation was added later (V71) as a status change only. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer loses the part of the paid term spent waiting for delivery and installation. |
| Business impact | A money defect, never below High (README 29.2). Disputes and refund requests are likely. Whether the price covers a service term at all is a product fact the sources do not state. |
| Operational impact | Complaints to support; date corrections need database access. |
| Recommendation type | Requires Product Decision |
| Recommended correction | If the term starts at activation, set the start and end dates in `activateSubscription`. Otherwise state the rule on UI-210 and in the help text. |
| Alternatives | Extend the end date by the waiting time at activation. |
| Acceptance criteria | The end date equals the activation date plus the cycle, or the customer sees the rule before submitting. |
| Retest requirements | Non-production: approve, wait, activate; check the dates and the access check. |
| Shared reference | None |
| Status | Draft |

### DF-027-F003 · Rejection, cancellation and refund ignore money already sent

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-027 · DS-226, DS-227, DS-228 · UI-251 · DR-206 |
| Affected actor | Customer; operations reviewer |
| Preconditions | A request whose payment is under review or paid, or an approved request that cannot be fulfilled |
| Reproduction steps | Not reproducible here. Static. 1. A receipt is uploaded on a PENDING request (UNDER_REVIEW), and an administrator rejects the request: accepted, payment status kept. 2. The administrator confirms the still-pending proof: accepted, and the REJECTED request becomes PAID. 3. An APPROVED request whose locker cannot be delivered has no transition except activation. |
| Expected behaviour | Implemented (declared in the code), three statements. First: "Once a transfer may have left the customer's account, cancelling needs a person, not a button" (`MONEY_IN_FLIGHT`). Second: "a REJECTED or CANCELLED order takes no payment, whatever paymentStatus says" (`LockerRequestPaymentDto`). Third: the withdraw refusal tells the customer to contact support to cancel. Proposed (platform practice): a person can cancel a paid order and record the refund. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `reject` checks only that the request is PENDING. It ignores the payment status and records no refund (DF-027-E009). `loadForReview` checks the proof's status, not the request's, so a proof can be confirmed on a REJECTED or CANCELLED request (DF-027-E010). The payment status has no refund value (DF-027-E010). An APPROVED request can only be activated: there is no reject, cancel or refund path. Its inactive subscription keeps the location (DF-027-E009, DF-027-E013). Support has no action to cancel a PENDING request whose money is in flight. |
| Evidence IDs | DF-027-E009, DF-027-E010, DF-027-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Payment tracking (V158) was added beside the request lifecycle. `reject`, the review guard and the end states were not updated. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | A customer whose money arrived may read *Locker purchase declined* with no refund record. Or the customer waits indefinitely on an approved order that cannot be delivered. |
| Business impact | Money is recorded against closed orders with no refund state, and only the database can repair it (README 29.2 Critical (d)). It is lowered one level because it needs an operator action on a request with money in flight, a limited segment. |
| Operational impact | Database edits to close such orders; disputes handled outside any tool. |
| Recommendation type | Correct |
| Recommended correction | Refuse `reject` while the payment is UNDER_REVIEW or PAID, unless a refund path is chosen. Check the request status in `loadForReview`. Add refund states, and a cancel action for PENDING and APPROVED requests that releases the subscription. Expose these to operators (SYS-F004). |
| Alternatives | Allow the rejection but create a refund task for operations automatically. |
| Acceptance criteria | No request ends REJECTED or CANCELLED with money recorded unless a refund is recorded. No proof can be confirmed on a closed request. An approved order can be cancelled, and its location is released. |
| Retest requirements | Non-production: each path above, checking states and pushes. |
| Shared reference | Q-014 (cancellation authority); Q-002 (what makes money paid) |
| Status | Draft |

### DF-027-F004 · Lifecycle transitions are not serialized, and submission has no idempotency key

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-027 · DS-226, DS-227, DS-228 |
| Affected actor | Customer; operations reviewer |
| Preconditions | Two actions on one request at about the same time, or a retried submission |
| Reproduction steps | Not reproducible here: race conditions, static analysis only. |
| Expected behaviour | Implemented (declared in the code): every payment action locks the request row so that an upload and a review never interleave (`LockerRequestPaymentService` header comment). Proposed (platform practice): every state change on the request is serialized, and a retried create returns the same request. The smart-shop checkout in the same app already sends an idempotency key. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: only the payment service reads the request with a pessimistic write lock (`findByIdForUpdate`). `approve`, `reject`, `withdrawByUser`, `activate` and `updateFulfillmentStage` use a plain `findById`. The entity has no `@Version`. Neither does the main order entity, whose sequence column is documented as not a JPA version; the product, product-attribute and subscription-service entities have one (DF-027-E009, DF-027-E012). Without `@DynamicUpdate`, a save writes every column (framework default). So a withdraw that read AWAITING_PAYMENT before an upload committed can write CANCELLED over UNDER_REVIEW, with a proof still pending (see DF-027-F003). Two concurrent approvals can both pass the PENDING check and create two subscriptions. The create call sends no idempotency key, and the server does not detect duplicates (DF-027-E005, DF-027-E009). |
| Evidence IDs | DF-027-E005, DF-027-E009, DF-027-E010, DF-027-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Locking was added to the payment actions only. The older lifecycle actions were not brought under the same lock. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Rare: a duplicate request after a timeout, or a cancelled order with money under review. |
| Business impact | Inconsistent money and order records, and duplicate subscriptions holding locations. A money defect is never below High (README 29.2); the low frequency keeps it at High. |
| Operational impact | Data repair by engineering. |
| Recommendation type | Correct |
| Recommended correction | Use `findByIdForUpdate`, or add `@Version`, in every lifecycle action. Send an idempotency key on create and honour it on the server. |
| Alternatives | A database constraint allowing one subscription per request. |
| Acceptance criteria | Concurrent actions on one request produce one consistent outcome. A retried create with the same key returns the first request. |
| Retest requirements | Non-production: parallel withdraw and upload, parallel approvals, and a create retry after a forced timeout. |
| Shared reference | [SYS-F015](../SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised) (the same root cause in DF-009 and DF-012); this record keeps the locker-request impact and the missing idempotency key |
| Status | Draft |

### DF-027-F005 · Any signed-in user can create a locker subscription directly

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-027 · DS-226, DS-228 (location availability) |
| Affected actor | Any authenticated account |
| Preconditions | A known plan ID and a free location ID |
| Reproduction steps | Not reproducible here. Static: as a customer, send `POST /api/v1/locker-subscriptions/create` with a plan and a location. |
| Expected behaviour | Implemented (declared in the code): a purchase approval creates the subscription (`createSubscription` comment). The review endpoints are restricted to administrators because "any authenticated account could ... approve, activate or reject a subscription" (controller comment). Proposed (security baseline): direct creation is limited to administrators. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the endpoint has no role check. Outside `/api/v1/admin/**`, the security rules require only authentication (DF-027-E014). The endpoint creates a PENDING_ACTIVATION subscription for the caller. It grants no access, because activation is administrator-only and all access checks require ACTIVE. It does reserve the location: the location guard then refuses approval of a paying customer's request for that location (DF-027-E013). The CMS uses this endpoint for administrator-created subscriptions. The mobile client declares it, but no screen calls it (DF-027-E014). |
| Evidence IDs | DF-027-E013, DF-027-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The endpoint predates the request-and-approval model and was not restricted when that model arrived. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A paying customer's approval can be blocked by a location held this way. |
| Business impact | Locations can be held without payment. No money, door access or personal data is exposed. |
| Operational impact | Operators must find and remove such subscriptions, with no tool for it. |
| Recommendation type | Correct |
| Recommended correction | Restrict the endpoint to the ADMIN role, or move administrator creation under `/api/v1/admin/**` and update the CMS call. |
| Alternatives | Remove the endpoint and create administrator subscriptions through an approved request. |
| Acceptance criteria | A non-administrator receives 403; the CMS still creates subscriptions. |
| Retest requirements | Non-production, with customer and administrator tokens. |
| Shared reference | [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts); the ownership gaps on upgrade and cancel in the same controller are instances of [SYS-F013](../SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) |
| Status | Draft |

### DF-027-F006 · The customer chooses a delivery window, not an installation date and time slot

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-027 · DS-224, DS-225 · UI-184, UI-210 |
| Affected actor | Customer; operations staff arranging the installation |
| Preconditions | A purchase in progress |
| Reproduction steps | Not reproducible at runtime. Static: the options step offers only delivery chips and an estimated date. |
| Expected behaviour | Designed: DS-224 *Choose a date and available time slot*; UI-184 *Choose date and time*; AC-1 *DS-224 presents available installation slots*. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: *Within 7, 45 or 90 Days* chips select a price tier. The estimated date is computed on the device and never sent or stored. A completed search found no slot model or field in the app or the backend (DF-027-E003, DF-027-E009, DF-027-E015). |
| Evidence IDs | DF-027-E003, DF-027-E009, DF-027-E015 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The build replaced appointment scheduling with priced delivery tiers. No availability model exists. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | The customer cannot plan to be present for installation. The date shown is not a commitment and is not stored. |
| Business impact | Failed installation visits and rescheduling calls. Money and access are not affected. |
| Operational impact | Operations arrange appointments off-app. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide between slots and windows (DF-027-R02). For slots: availability, the chosen slot on the request, and an operator view. For windows: update the design and AC-1, and store the promised date. |
| Alternatives | Keep windows; operations propose a slot later and the customer confirms. |
| Acceptance criteria | As decided: the customer chooses an available slot that is stored, or the stored promised window is shown on the summary and the card. |
| Retest requirements | As decided, on the non-production backend. |
| Shared reference | Q-014 (installation approval) |
| Status | Draft |

### DF-027-F007 · Submission ends with a snackbar, not the designed confirmation screen

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-027 · DS-226 · UI-211 |
| Affected actor | Customer |
| Preconditions | A successful submission |
| Reproduction steps | Not reproducible at runtime. Static: submit; the bloc emits the submitted state; the screen shows a snackbar and closes. |
| Expected behaviour | Designed: *Locker reservation submitted* (UI-211); AC-2 *DS-226 shows the reservation confirmation*. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: a green snackbar says *Request submitted. Pending admin approval.*, and the flow closes to the screen that opened it. There is no summary, reference or next step (DF-027-E005). |
| Evidence IDs | DF-027-E005 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Submission reuses a snackbar-and-close pattern. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | No record of what was ordered, its reference or what to do next (payment, DF-027-F001). |
| Business impact | More support contacts. |
| Operational impact | Support answers "did my order go through" questions. |
| Recommendation type | Implement |
| Recommended correction | A confirmation screen with the request summary, the amount due, the reference and next steps, built with DF-027-R01. |
| Alternatives | Open the new request's tracking card directly after submission. |
| Acceptance criteria | After submission, a confirmation screen shows the summary and next steps, with *Track order* and *Done*. |
| Retest requirements | Non-production: submit in English and Arabic. |
| Shared reference | None |
| Status | Draft |

### DF-027-F008 · A failed plan load leaves the options step disabled with no message

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-027 · DS-223 · UI-183 |
| Affected actor | Customer |
| Preconditions | The plans request fails (offline, server error) |
| Reproduction steps | Not reproducible at runtime. Static: the plan load returns an error; the bloc keeps its initial state. |
| Expected behaviour | Proposed (platform practice): a load failure shows a message and a retry. No design statement covers it. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: on error, `_onLoadLocationsAndPlans` returns without a new state; the comment says the options step stays disabled until plans load. Continue stays disabled, because no plan is selected. There is no message and no retry other than leaving and re-entering (DF-027-E003). |
| Evidence IDs | DF-027-E003 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The error branch was left without a state. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A customer offline or hit by a server error sees a dead Continue button. |
| Business impact | Abandoned purchases in poor connectivity. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Emit an error state with a message and a retry action. |
| Alternatives | Retry automatically when connectivity returns. |
| Acceptance criteria | A failed plan load shows a message and a working retry. |
| Retest requirements | Non-production: plans endpoint unavailable, then restored. |
| Shared reference | None |
| Status | Draft |

The missing operator pages are the shared finding [SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis). Its consequence here is recorded at DS-228, DR-206 and section 6 (E), not as a separate finding. Transport risks are [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) and [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app). The tables outside Flyway are [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-027-R01 | F. Improvement | Implement | Complete the payment journey in four parts. Show the amount due, destination and reference after submission. Let the customer upload a receipt. Add a payment step to the timeline. Give operations a queue to confirm receipts, record delivery and activate. | Corrects DF-027-F001 and the flow consequence of SYS-F004 (DF-027-E006, DF-027-E008, DF-027-E010, DF-027-E016) | Yes: methods and timing (Q-002, CF-019); who confirms (Q-014) |
| DF-027-R02 | B. Product | Requires Product Decision | Decide between installation slots (designed) and delivery windows (built). For slots, add availability and a stored appointment. | DF-027-F006 (DF-027-E003) | Yes |
| DF-027-R03 | A. Business | Requires Product Decision | Decide when the paid term starts. If at activation, set the dates there. | DF-027-F002 (DF-027-E013) | Yes |
| DF-027-R04 | D. Technical | Correct | Serialize lifecycle transitions and add an idempotency key on create. Check the request status in proof review, and block rejection while money is in flight. Add refund states and a cancel path after approval. | DF-027-F003, DF-027-F004 (DF-027-E009, DF-027-E010, DF-027-E012) | Yes: refund and cancellation policy (Q-014) |
| DF-027-R05 | D. Technical | Correct | Restrict direct subscription creation to administrators | DF-027-F005 (DF-027-E014) | No |

### DF-027-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented (source-derived): the customer submits with CliQ, sees a snackbar and follows a card without payment information. Operators approve in the CMS. Everything after approval, including the receipt, needs direct API calls. Activation is refused until PAID, which the product cannot reach. |
| Intended behaviour | Designed: UI-210 is the review *and payment* screen, and tracking runs through activation (DR-199) with Confirm Delivery (DR-206). Implemented (declared in the backend): the customer pays by CliQ or transfer, uploads the receipt, and an administrator confirms it before activation. |
| Identified problem | The payment loop has a backend but no customer client and no operator tool, so a new purchase cannot complete in the product. |
| Supporting evidence (IDs) | DF-027-E004, DF-027-E005, DF-027-E006, DF-027-E008, DF-027-E010, DF-027-E016 |
| Root cause | See DF-027-F001 and SYS-F004 |
| User impact | The customer knows what to pay and how, sends the receipt in the app, and sees the purchase progress to *Active*. |
| Business impact | Hypothesis: purchases reach activation without manual support work, and money is matched to requests by reference. Not measured. |
| Operational impact | One queue for receipts, delivery and activation, with an audit trail, instead of direct API calls. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: after submission, a confirmation screen with the amount due, destination and reference. When payment is due under Q-002, the customer uploads a receipt from the confirmation or the card. The card shows *Payment under review*, *Payment rejected* (with the reason) or *Paid*. Operators confirm or reject receipts, record delivery and activate in the CMS. Activation waits for payment and the delivery decision of Q-014. |
| Alternatives, with advantages and disadvantages | (a) Mobile client only, operators by API: small change, but operations still need engineering. (b) Mobile client and CMS queue: complete, two layers. (c) Card gateway: removes receipt review, but needs a gateway contract and CF-019 settled. |
| Dependencies and implementation considerations | Q-002 and CF-019 for methods and timing; Q-014 for authority. The platform payment details must be configured (no CMS page today). Receipts must travel over an encrypted channel (SYS-F001, SYS-F002). The `/uploads/**` exposure in the notes should be resolved first. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: a higher share of submitted purchases reach *Active*, with a shorter time from submission to activation. Measure both from the request events table before and after. |
| Acceptance and retest criteria | As in DF-027-F001 and SYS-F004, plus DF-027-F003 for rejected receipts and refunds. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: Q-002, Q-014, CF-019) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (source-derived)"]
    a1["Summary: CliQ"] --> a2["Submit"] --> a3["Snackbar, flow closes"]
    a3 --> a4["Card: Pending approval, no payment info"]
    a4 -. "CMS approve" .-> a5["Approved"]
    a5 -. "no upload, no tool" .-> a6["Activation refused until PAID"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Summary: CliQ, amount"] --> b2["Submit"] --> b3["Confirmation: amount, destination, reference"]
    b3 --> b4["Upload receipt when due (Q-002)"] --> b5["Under review"]
    b5 -- "operator rejects with reason" --> b4
    b5 -- "operator confirms in CMS" --> b6["Paid"]
    b6 --> b7["Delivery recorded (Q-014)"] --> b8["Activated"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-027 (whole flow) | Notes only | Confirmed Mismatch | Verified | DF-027-E003, DF-027-E005, DF-027-E006, DF-027-E016 | In the source, the purchase request and the tracking timeline are built in English and Arabic. Not yet observed in build 19 (no test account or backend). The app has no payment step, there is no slot choice and no confirmation screen, and operators have no CMS page after approval. Decisions wait for Q-014, Q-002 and CF-019. |
| `DF-027/DS-223` | Approve | Unverified | Partially Collected | DF-027-E001, DF-027-E002, DF-027-E003, DF-027-E009, DF-027-E015 | Location and locker options are built, with location first. Catalogue locations are not offered; the customer drops a pin or types an address. |
| `DF-027/DS-223/UI-183` | Approve | Unverified | Partially Collected | DF-027-E003 | Ready-Made (Personal or Family) or Customized Design through support. |
| `DF-027/DS-223/UI-182` | Approve | Unverified | Partially Collected | DF-027-E002 | Map pin, current location, place search and manual address. |
| `DF-027/DS-224` | Approve | Confirmed Mismatch | Verified | DF-027-E003, DF-027-E009, DF-027-E015 | No date or time slot: the customer picks a delivery window (7, 45 or 90 days) that sets the price. Slot ownership waits for Q-014. |
| `DF-027/DS-224/UI-182` | Approve | Unverified | Partially Collected | DF-027-E002 | The confirmed location leads to the options step. |
| `DF-027/DS-224/UI-184` | Approve | Confirmed Mismatch | Verified | DF-027-E003 | The date and time screen is not built. |
| `DF-027/DS-225` | Notes only | Unverified | Partially Collected | DF-027-E004, DF-027-E009, DF-027-E010 | The summary shows type, delivery, estimated date, location and total. CliQ only; Visa is shown but refused. Methods wait for CF-019 and Q-002. |
| `DF-027/DS-225/UI-184` | Approve | Confirmed Mismatch | Verified | DF-027-E003 | The origin screen of this step does not exist. |
| `DF-027/DS-225/UI-210` | Notes only | Unverified | Partially Collected | DF-027-E004 | Review and payment-method screen without payment instructions. |
| `DF-027/DS-226` | Notes only | Confirmed Mismatch | Verified | DF-027-E005, DF-027-E006, DF-027-E008, DF-027-E009, DF-027-E010 | Submission creates a pending purchase with the amount due locked. The app shows a snackbar instead of the confirmation screen, and no payment instructions. |
| `DF-027/DS-226/UI-210` | Notes only | Unverified | Partially Collected | DF-027-E004, DF-027-E005 | Submit is enabled only with CliQ. |
| `DF-027/DS-226/UI-211` | Notes only | Confirmed Mismatch | Verified | DF-027-E005 | The confirmation screen is not built. |
| `DF-027/DS-227` | Notes only | Unverified | Partially Collected | DF-027-E006, DF-027-E007, DF-027-E011, DF-027-E015, DF-027-E017 | A tracking card shows the stages from pending approval to active. No payment stage. Who moves the stages waits for Q-014. |
| `DF-027/DS-227/UI-195` | Approve | Unverified | Partially Collected | DF-027-E007 | Manage my lockers lists purchase requests as tracking cards. |
| `DF-027/DS-227/UI-251` | Notes only | Unverified | Partially Collected | DF-027-E006, DF-027-E007, DF-027-E011 | Timeline built without price or payment status. |
| `DF-027/DS-227/UI-226` | Approve | Unverified | Partially Collected | DF-027-E007 | *Track locker order* appears on My Orders And Lockers while a request is trackable. |
| `DF-027/DS-228` | Notes only | Missing | Verified | DF-027-E008, DF-027-E009, DF-027-E010, DF-027-E013, DF-027-E016, DF-027-E018 | Delivery stages, payment confirmation and activation exist only as admin API calls; the CMS snapshot has no page for them. Activation waits for payment but not delivery. |
| `DF-027/DS-228/UI-251` | Notes only | Unverified | Partially Collected | DF-027-E007, DF-027-E011 | The customer timeline ends at Active. |
| `DF-027/UI-248` | Notes only | Unverified | Partially Collected | DF-027-E002 | Not tied to a step. The map location step is the built way to choose a new installation location. |
| `DF-027/DR-199` | Notes only | Unverified | Partially Collected | DF-027-E007, DF-027-E011, DF-027-E015, DF-027-E017 | Status is tracked through activation. Who updates it waits for Q-014. |
| `DF-027/DR-206` | Notes only | Missing | Verified | DF-027-E008, DF-027-E009, DF-027-E016 | No Confirm Delivery control in any operator tool. Delivery can be recorded only through the API and does not activate the locker. |

## 15. Remaining limitations

- No runtime evidence: the flow needs sign-in, a backend, and test plans and locations. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19 (D07). The package string listing supports the absence of a payment client in build 19, but it is not a runtime observation. Its counts were later saved as the static census DF-027-E020.
- Figma is unavailable (D06). Node content is known only from the handoff titles; no visual equivalence is claimed.
- The CMS in use today may differ from the April 2026 snapshot (D08). The severity of DF-027-F001 depends on it.
- Configuration was not read, because it may hold secrets. Unknown as a result are the push flags, the upload base URL, whether platform payment details are set, and whether the push templates are active in the deployed database.
- The race conditions (NS-10, NS-11) and the HTTP status mapping of validation failures were not reproduced or traced.
- The deployed schema of the subscription, plan and location tables is unknown (SYS-F003), including any database uniqueness of one subscription per location.
- Whether the price covers the locker hardware, a service term or both is not stated in any source (DF-027-F002).
- Door access after activation belongs to DF-014 to DF-016 and DF-021. No hardware was operated or simulated.
- The Arabic copy was not reviewed by a native editor. Accessibility was not exercised.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 22 of 22 flow items and 3 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-027 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:34:03.522Z) |
| Native submission status | Submitted in the explorer and exported natively; 25 records in the flow export |
| Expected scoped decision items | 22 |
| Submitted scoped decision items | 22 |
| Approved count | 9 |
| Rejected count | 0 |
| Notes-only count | 13 |
| Linked questions answered | 2 (Q-002, Q-014) |
| Linked conflicts answered | 1 (CF-019) |
| Missing review items | 0 |
| Pending management decisions | CF-019, Q-002, Q-014 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `133706e7c8442f41d41f147984acf938b413606dc04339230894ab0c1de6b070`) |

### Submission summary

- **Overall engineering assessment.** In the build 16 source, the purchase request and the tracking timeline are built in English and Arabic. Nothing in this flow was observed in build 19, because there is no test account or non-production backend. Option and location choice, the date and slot step and the tracking entry screens are clear designs; payment, confirmation content and the operations stages wait for decisions.
- **Main strengths.** A location-first purchase with map pin, place search and manual address; ready-made and customized options; a pending request with the amount due locked on the server; and a tracking card from pending approval to active in the customer app.
- **Main concerns.** The customer has no way to pay for a locker purchase in the app (DF-027-F001, Critical). The paid term starts at approval, before the customer has access (DF-027-F002). Rejection, cancellation and refund ignore money already sent (DF-027-F003). Lifecycle transitions are not serialized, and submission has no idempotency key (DF-027-F004). The customer chooses a priced delivery window, not an installation date and slot (DF-027-F006). The confirmation screen is not built (DF-027-F007).
- **Remaining implementation risks.** Any signed-in user can create a subscription directly (DF-027-F005, instance of SYS-F012). A failed plan load leaves the options step disabled with no message (DF-027-F008). Operators have no CMS page for delivery, payment confirmation or activation in the April 2026 snapshot.
- **Remaining business decisions.** Q-014 decides who confirms delivery and who may activate (DS-228, DR-199, DR-206). Q-002 and CF-019 decide the permitted locker payment methods and therefore the review, submission and confirmation content. No open question covers the start of the paid term; it should be added to Q-014.
- **Recommended improvements.** Keep the purchase and scheduling screens as designed, or change the design through DF-027-R02 if the product owner prefers priced windows. Decide Q-014, Q-002 and CF-019. Add an in-app payment step consistent with the server payment view, start the term at activation once decided, and serialize transitions. Observe the flow in build 19 on a non-production backend before closing it.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 3 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-027/DS-224` | Notes only | Approve | The draft linked slot ownership to Q-014, but Q-014 covers delivery confirmation and activation authority, and no open question covers slot selection. The designed step is clear (AC-1), so it is approved, and the missing date and slot choice is recorded as an implementation gap (DF-027-F006). |
| `DF-027/DS-224/UI-184` | Notes only | Approve | A screen that is clear in the design but not built is an implementation gap, not a reason to withhold the design decision. No open Q or CF changes the date and time screen. |
| `DF-027/DS-225/UI-184` | Notes only | Approve | The screen role as the origin of the review step is clear in the design and is not governed by CF-019 or Q-002, which concern the payment method on the review screen. The missing screen is an implementation gap (DF-027-F006). |
