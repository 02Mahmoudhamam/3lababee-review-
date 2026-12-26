# DF-014 · Receive an external delivery: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a locker owner book a door in their smart locker for a parcel that comes from outside 3lababee, give the outside courier a way to open that door once, and tell the owner when the parcel can be collected. |
| Main users | Locker owners (subscription holders, or managers the subscription is shared with) in the customer app. External couriers who are not registered, using a web page on their own phone. The system sends SMS messages and push notifications. Operators have no CMS view of this flow. |
| Current implementation | Source-derived only. *Receive New Order* on the locker dashboard opens a form: order description, size, location, date and time, and the courier's phone. *Check availability* preselects a door through the shared best-match service. A disclaimer must be accepted. The server then creates an ACTIVE hold with a six-digit access code and an opaque link, plus a zero-amount LOCKER_QR order, and sends the courier an SMS with the link. The owner sees a QR, the access code and a *Share* action. The courier's page has three steps: send an SMS code to the phone on the booking, verify it, and open the door once. The order becomes DELIVERED and the owner is notified at that moment. *Finish* ends the link. The owner collects with *Open locker to collect*, which completes the order. |
| Main observations | The owner side matches the design in the source, but the server books any door the request names, including doors at other locations (DF-014-F001). Any signed-in caller can cancel the booking, which can strand a deposited parcel (DF-014-F002). The owner's *One-Time Security Number* is never checked, so regenerating it does not lock out the previous courier, although the app says it does (DF-014-F003). The courier can open the door before the booked window starts (DF-014-F004). The receive API lists every active driver's name and phone number to any registered account (DF-014-F005). The owner is told the parcel was delivered when the door opens, before the deposit (DF-014-F006). The courier page has none of the designed driver, order and navigation steps, and the SMS does not say where the locker is (DF-014-F007). The page reports an SMS code as sent even when sending failed (DF-014-F008). There is no CMS view (SYS-F004). |
| Evidence limitations | Not observed in build 19. The owner side needs sign-in, a locker subscription and a backend, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). The courier page is served by the backend, which the isolated runtime does not reach. No locker, board or gateway was contacted. Figma is unavailable (D06). Configuration was not read: public base URL, OTP settings, push, device gateway. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 16 Approve, 0 Reject, 74 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* with *Partially Collected* evidence for most items. *Missing* for the courier's driver, order and navigation steps (DS-142 to DS-144; UI-121 to UI-123 at six steps; DR-114, DR-115), the resend timer (DR-173) and the status change on scan (DR-111). *Confirmed Mismatch* for the security-code entry (UI-119 at four steps; DR-113) and its single-use state (DR-170). Design: *Approve* for the owner's form, availability and disclaimer steps (DS-187, DS-188, DS-229, DS-230; UI-249; UI-255 at two steps; DR-119, DR-174, DR-175). *Notes only* elsewhere until Q-004, Q-005, Q-020, CF-010 and CF-015 are decided. Eight findings: one Critical, four High, two Medium and one Low. SYS-F004, SYS-F012 and SYS-F013 apply. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 19/19 · screen-at-step items 48/48 · rules 23/23 · acceptance criteria 4/4 · linked Q 3 · linked CF 2 · findings 8 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-014 · Receive an external delivery |
| Domain | Lockers and parcels |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-014 · `local/workbooks/DF-014.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-014) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Receive an external delivery. |
| Business area | Lockers and parcels |
| Actors | Primary: Locker owner · others: External driver, System |
| Trigger | Reserve a locker for a new incoming order. |
| Preconditions | Owner has a smart locker. The driver is external to the app. |
| Inputs | Not stated in the ticket. Implemented: order description (RECEIVE, shown as *Package*), order size, a location where the owner holds or shares an active subscription, pickup date and time, the courier's mobile number, and acceptance of the disclaimer. The courier enters an SMS verification code. |
| Outputs | Not stated in the ticket. Implemented: an ACTIVE INCOMING_DELIVERY hold with a six-digit access code and an opaque courier link; a LOCKER_QR order (CONFIRMED, zero amount); an SMS with the link to the courier; the QR and access-code view. After the door opens: the order becomes DELIVERED and a push goes to the owner. After *Finish*: the link is spent. After collection: the order becomes COMPLETED. |
| Completion condition | The driver reaches the deposit completion state. The design describes an owner notification and collection. Source-derived: the courier page shows *Delivery completed* after *Finish*. The owner's notification is sent earlier, when the door opens (DF-014-F006). Not observed in build 19. |
| Upstream dependencies | None documented. Implementation dependency: an active locker subscription at the chosen location (DF-027). Availability uses the shared locker matching described in DF-007 (IL-09; DF-007-E006). |
| Downstream handoffs | None documented. Door opening crosses the device boundary (IL-10). Owner collection uses the order pickup path shared with DF-007 (DF-007-E025). |
| Blocking decision | Branch · Q-004 (which credentials the courier receives, who can regenerate them, and how a courier is replaced) |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-137 offers the reservation QR to share. | Source-derived: the QR view shows a QR card and *Share*. The share text carries the courier link, location and address, door, a map pin, the window, the reservation reference and the access code. The QR content depends on the configured base URL, which was not read. Met in the source; not observed in build 19. To verify: a fictional owner on the approved non-production backend, sharing in English and Arabic. | Partially Collected | DF-014-E003, DF-014-E004 |
| AC-2 | DS-141 shows verification failure and DS-142 shows driver details on acceptance. | Source-derived: a wrong SMS code shows *Invalid or expired code* in the page's message area. After acceptance the page shows only *Open locker*: no driver details exist (search record DF-014-E019). Not met for DS-142. To verify: open a test booking's link on a phone and enter a wrong and a right code. | Partially Collected | DF-014-E010, DF-014-E019 |
| AC-3 | DS-146–DS-147 separate the locker OTP from the order code. | Source-derived: the courier presents one credential, an SMS code sent to the booking's phone. The owner's order security code is never asked for or checked (DF-014-F003). The reservation access code is used only by the server as the board credential. Not met as designed. | Partially Collected | DF-014-E010, DF-014-E011, DF-014-E013 |
| AC-4 | DS-148 shows the pictured completion and its notification note. | Source-derived: *Finish* shows *Delivery completed* and *The parcel is in the locker and the customer has been told.* The owner's push is sent at the door opening, not at completion (DF-014-F006). Whether completion is a screen is CF-015. | Partially Collected | DF-014-E010, DF-014-E011 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). The owner opens *My Orders And Lockers* and taps *Receive New Order*. The form lists the order types and sizes, and the locations where the owner holds or shares an active subscription. The owner picks a description, a size, a location, a date (today to 365 days ahead) and a time, and enters the courier's mobile number. *Check availability* asks the shared best-match service for a door for a two-hour window and preselects it. A disclaimer dialog follows and cannot be dismissed by tapping outside it. *Continue* sends the booking. The server binds the request to the session user and checks the disclaimer, self-delivery, the door's status, the subscription and conflicts. It creates the hold, the access code, the courier link and a LOCKER_QR order, then sends the courier an SMS with the link. The app replaces the form with the QR view: QR, access code with *Copy*, details and *Share*. The courier opens the link in a browser and taps *Send verification code*. The server sends an SMS code to the booking's phone. The courier enters and verifies it, then taps *Open locker*, which opens the door once. At that moment the order becomes DELIVERED and the owner receives *Order delivered*. The page then asks the courier to put the parcel in, close the door and tap *Finish*, which ends the link. The owner's dashboard shows *Open locker to collect* for a DELIVERED order. A successful open completes the hold and the order.

```mermaid
flowchart LR
  A["Locker dashboard: Receive New Order"] --> F["Form: type, size, location, date and time, courier phone"]
  F -- "Check availability (best-match)" --> D["Disclaimer"]
  D -- "Continue: reserve" --> S{"Server"}
  S -- "400, 409 or 500" --> F
  S -- "ACTIVE hold, access code, link, LOCKER_QR order CONFIRMED" --> Q["QR and access-code view; Share"]
  S -. "SMS with link" .-> P["Courier page: Verify stage"]
  Q -. "Share text: link, address, map pin, code" .-> P
  P -- "Send code (SMS)" --> V["Enter code; Verify"]
  V -- "Open locker (once)" --> O["Door opens"]
  O -. "Order DELIVERED; push to owner" .-> N["Owner notified"]
  O --> FI["Finish: Delivery completed"]
  N --> C["Owner: Open locker to collect; order COMPLETED"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-187 · Select receiving locker, order type and size

| Field | Value |
|---|---|
| Actor | Locker owner |
| User action | Select receiving locker, order type and size — Locker owner |
| Expected system response (Designed) | Receive New Order help, Receive New Order help → owner selects receiving locker, order type and size. Entry form for this written step is unverified. (Canvas annotation) |
| Observed in build 19 | Not observed. The entry is behind sign-in, a locker subscription and a backend. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-014 row). |
| Source-derived behaviour (Implemented) | Implemented: *Receive New Order* on the locker dashboard opens the QR Code Generator ([`qrCodeGeneratorScreen` locker_dashboard_screen.dart:903-915](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L903-L915)). The form loads the order types (RECEIVE is *Package*), the sizes, and the owner's owned and shared locations with an active subscription (DF-014-E002, DF-014-E006). The owner picks a location, not a door. The door is preselected by best-match at DS-229. A help button opens the receive help (UI-148). The server books whichever door the request names (DF-014-F001). |
| Source-derived reading | Partly consistent |
| Next state | DS-188 on the same form. |
| Alternative branches | No active subscription at any location: the form says *You need an active locker subscription to select a location and continue.* (DF-014-E001). |
| Error scenarios | A failure to load the form data shows an error state (DF-014-E002). A crafted door ID is accepted by the server (DF-014-F001). |
| Screens | UI-148 |
| Rules | DR-119 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E001, DF-014-E002, DF-014-E006, DF-014-E007, DF-014-E008 |
| Findings | DF-014-F001 |
| Outstanding questions | Q-005 (delegates and other roles). It does not change that the owner selects their own locker, type and size. |

### DS-188 · Choose date and time, then enter driver phone number

| Field | Value |
|---|---|
| Actor | Locker owner |
| User action | Choose date and time, then enter driver phone number — Reservation setup |
| Expected system response (Designed) | Receive New Order help, Receive New Order help → owner chooses date and time and enters the driver’s mobile. There is no verified form-to-form transition. (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the date picker allows today to 365 days ahead, followed by a time ([`_pickDate` qr_code_generator_screen.dart:452-466](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L452-L466)). The courier phone field is required and has a country code ([`QrDeliveryPhoneField` qr_code_generator_screen.dart:431-437](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L431-L437)). The app validates the number. The server requires a phone for an unregistered courier and checks its pattern (DF-014-E007). The app sends only the start time; the server sets the end two hours later (DF-014-E007). The courier's open does not respect the start of this window (DF-014-F004). |
| Source-derived reading | Consistent |
| Next state | *Check availability* (DS-229). |
| Alternative branches | The owner's own number is refused as self-delivery (409) before any hold, link or SMS is created (DF-014-E007). |
| Error scenarios | A malformed number shows a field error in the app; the server answers 400 (DF-014-E002, DF-014-E007). |
| Screens | UI-148 |
| Rules | DR-174 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E001, DF-014-E002, DF-014-E007, DF-014-E012 |
| Findings | DF-014-F004 |
| Outstanding questions | — |

### DS-136 · Owner completes the Receive New Order form

| Field | Value |
|---|---|
| Actor | Locker owner |
| User action | Owner completes the Receive New Order form — Owner has a smart locker • Before confirmation |
| Expected system response (Designed) | off-screen — form not drawn (described in Receive New Order help) → Receive QR and access code • Alternate evidence: off-screen or unverified → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* sends `POST /api/v1/qr-orders/reserve`. The controller replaces the user ID with the session user ([`reserveLocker` QrOrderController.kt:283-376](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L283-L376)). The service runs these checks in order: the disclaimer, the self-delivery guard, the door (status AVAILABLE only), an ACTIVE subscription at the request's location, the subscription period at the start time and the member door budget, and conflicts. It then takes an advisory lock and creates an ACTIVE INCOMING_DELIVERY hold, with a six-digit access code and, for a courier named by phone, an opaque link value ([`createEnhancedReservation` QrOrderService.kt:1142-1192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1142-L1192)). It also creates a LOCKER_QR order: CONFIRMED, zero amount, recorded as wallet and completed, with the access code copied ([`persistLockerQrOrder` QrOrderService.kt:1379-1417](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1379-L1417)). Finally it sends the SMS and returns the QR payload, the link, the access code and the window (DF-014-E009). The access code comes from a non-cryptographic generator and is written to the info log (DF-007-F002). |
| Source-derived reading | Partly consistent |
| Next state | DS-230: the QR and access-code view replaces the form. |
| Alternative branches | A registered courier through a direct call: no link is created and the notification is a TODO. Auto-assignment cannot be requested (NS-24). |
| Error scenarios | Validation gives 400; a business refusal gives 409 with a short message; anything else gives 500, including the loser of a booking race (NS-6). A door at another location or another subscriber's door is accepted (DF-014-F001). |
| Screens | UI-148, UI-115 |
| Rules | DR-107, DR-119, DR-174, DR-175, DR-176 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E001, DF-014-E002, DF-014-E006, DF-014-E007, DF-014-E008, DF-014-E009 |
| Findings | DF-014-F001 |
| Outstanding questions | Q-004: which credentials a booking issues. CF-010: which code the owner shares. |

### DS-229 · Check availability and review the disclaimer

| Field | Value |
|---|---|
| Actor | Locker owner |
| User action | Check availability and review the disclaimer — Receiving a parcel |
| Expected system response (Designed) | QR generator availability form → Reservation disclaimer (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Check availability* calls the best-match service for the location, the size and a two-hour window, passing the user's ID. The result preselects the door ([`_onCheckAvailability` qr_code_generator_bloc.dart:618-740](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart#L618-L740)). The QR-order availability endpoint is not called (DF-014-E006). The disclaimer dialog shows the disclaimer text with *Decline* and *Continue*, and tapping outside does not dismiss it ([`_showDisclaimerDialog` qr_code_generator_screen.dart:111-164](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L111-L164)). |
| Source-derived reading | Consistent |
| Next state | Disclaimer (UI-255), then DS-230. |
| Alternative branches | No suitable door: an unavailable state with the reason (DF-014-E002). |
| Error scenarios | Best-match acts for the user named in the request (DF-007-F001). It also accepts a subscription past its end date (DF-007-F006); reserve then refuses it (NS-2). |
| Screens | UI-249, UI-255 |
| Rules | DR-175 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E001, DF-014-E002, DF-014-E006, DF-014-E007, DF-014-E008 |
| Findings | — |
| Outstanding questions | — |

### DS-230 · Continue to the QR and access-code view

| Field | Value |
|---|---|
| Actor | Locker owner |
| User action | Continue to the QR and access-code view — Terms accepted |
| Expected system response (Designed) | Reservation disclaimer → Receive new order QR with hidden code (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* accepts the disclaimer and sends the booking, with the preselected door, no registered courier and `disclaimerAccepted` true ([`_onReserve` qr_code_generator_bloc.dart:769-882](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart#L769-L882)). On success the form is replaced by the QR view ([`unlockOrderWithQrScreen` qr_code_generator_screen.dart:54-82](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L54-L82)). The server side is as described at DS-136. |
| Source-derived reading | Consistent |
| Next state | QR and access-code view (UI-256). |
| Alternative branches | *Decline* closes the dialog without a request (DF-014-E001). |
| Error scenarios | A refusal or a network failure returns to the form with a message (DF-014-E002). |
| Screens | UI-255, UI-256 |
| Rules | DR-176 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E001, DF-014-E002, DF-014-E003, DF-014-E007 |
| Findings | — |
| Outstanding questions | — |

### DS-231 · Inspect code and pickup details

| Field | Value |
|---|---|
| Actor | Locker owner |
| User action | Inspect code and pickup details — Reservation created |
| Expected system response (Designed) | Receive new order QR with hidden code → Receive new order code and pickup details (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the view shows a header, the QR card with the server's English message, the access code in full with *Copy*, the security code card, the booking details and *Share* ([`_SecurityCodeCard` unlock_order_with_qr_screen.dart:38-133](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart#L38-L133)). The code is not hidden behind a reveal. Right after booking, the security code card tries the reservation ID where an order ID is needed and stays hidden. It appears only when the booking is reopened from the order detail ([`orderIdCandidates` unlock_order_with_qr_screen.dart:86-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart#L86-L98)). |
| Source-derived reading | Partly consistent |
| Next state | *Share* (DS-137). |
| Alternative branches | Reopened from the order detail: the security code card loads, and cancel and collect bars appear when they apply (DF-014-E003, DF-014-E005). |
| Error scenarios | Missing reservation data shows a no-reservation message (DF-014-E003). |
| Screens | UI-256, UI-257 |
| Rules | DR-107 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E003, DF-014-E013 |
| Findings | DF-014-F003 |
| Outstanding questions | CF-010: the label and which code is shown. Q-004. |

### DS-137 · Owner shares the QR code and security code

| Field | Value |
|---|---|
| Actor | Locker owner |
| User action | Owner shares the QR code and security code — "…EXTERNAL VENDOR WHICH IS NOT REGISTER ON 3LABABEE APP" • External fulfillment • Reservation confirmed |
| Expected system response (Designed) | Receive QR and access code → off-screen — external vendor or driver • Alternate evidence: off-screen or unverified → Scan the Order QR Code • Alternate evidence: off-screen or unverified → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Share* opens a sheet. Its text carries the courier link, the location name and address, the door, a map pin link, the window, the reservation reference and the access code ([`_shareText` locker_qr_share_sheet.dart:59-97](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/widgets/locker_qr_share_sheet.dart#L59-L97)). Separately, the server has already sent the courier an SMS with the link at booking (DF-014-E009). The security code is not in the share text and is hidden right after booking. When it is shown, *regenerate* says the previous driver can no longer use it, but nothing checks the code (DF-014-F003). |
| Source-derived reading | Partly consistent |
| Next state | The courier opens the link (DS-139, DS-140). |
| Alternative branches | The owner does not share: the courier has only the SMS, which gives no location (DF-014-F007). |
| Error scenarios | If the SMS fails at booking, the owner's share is the only channel (NS-8). |
| Screens | UI-115, UI-117, UI-148 |
| Rules | DR-107, DR-108, DR-109, DR-110, DR-170, DR-171 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E003, DF-014-E004, DF-014-E009, DF-014-E013 |
| Findings | DF-014-F003, DF-014-F007 |
| Outstanding questions | CF-010: who supplies the courier's code and what it is called. Q-004: issue and regeneration. |

### DS-138 · Driver scans the QR code

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Driver scans the QR code — Owner's order status changes to "ready for delivery" |
| Expected system response (Designed) | Receive QR and access code → Scan the Order QR Code (Canvas annotation) |
| Observed in build 19 | Not observed. No booking or backend exists in the isolated runtime ([RUNTIME.md](../RUNTIME.md), DF-014 row). |
| Source-derived behaviour (Implemented) | Implemented: the QR holds the courier link when the link matches the app's configured origin ([`pickupPassQr` locker_qr_share.dart:42-48](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locker_qr_share.dart#L42-L48)). Otherwise it holds a locker payload: Base64, not encrypted, addressed to a hard-coded external host name that differs from the configured public base URL (DF-014-E009). A phone camera, or the app's own scanner, opens the link in a browser ([`_openDeliveryUnlock` qr_scan_handler.dart:42-65](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/qr_scan_handler.dart#L42-L65)). Nothing reaches the server at scan time, and no status changes (DF-014-E020). |
| Source-derived reading | Partly consistent |
| Next state | The courier page (DS-140). |
| Alternative branches | The courier uses the SMS link instead of the QR. |
| Error scenarios | With the fallback payload, the scan leads to a host outside the configured base URL. What it serves is unverified. |
| Screens | UI-115, UI-117 |
| Rules | DR-111 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E003, DF-014-E004, DF-014-E020 |
| Findings | — |
| Outstanding questions | Q-020: the courier sequence and states. CF-010: link or QR. |

### DS-139 · System returns a secure URL

| Field | Value |
|---|---|
| Actor | System |
| User action | System returns a secure URL — Order QR scanned |
| Expected system response (Designed) | Scan the Order QR Code → Driver URL • Alternate evidence: Scan the Order QR Code → Enter Security Code (Canvas annotation) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: the link is the configured public base URL plus `/api/v1/public/delivery-unlock?t=` and a random 32-character value ([`of` DeliveryUnlockLink.kt:28-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockLink.kt#L28-L34)). It is created at booking, returned to the owner and sent by SMS ([`sendDeliveryNotification` QrOrderService.kt:1234-1293](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1234-L1293)). It is not returned after a scan. The page needs no session ([`delivery-unlock` SecurityConfig.kt:171-172](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L171-L172)). Its scheme follows the configured base URL (SYS-F001). |
| Source-derived reading | Partly consistent |
| Next state | The page in its Verify stage. |
| Alternative branches | A finished booking shows the completed page. An already opened door shows the *Finish* stage (DF-014-E010). |
| Error scenarios | An unknown, cancelled or expired link shows *This link is invalid or no longer active.* (DF-014-E010). |
| Screens | UI-117, UI-118, UI-119 |
| Rules | DR-108, DR-109, DR-112, DR-171 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E004, DF-014-E009, DF-014-E010 |
| Findings | DF-014-F007 |
| Outstanding questions | CF-010, Q-020 |

### DS-140 · Driver opens the URL

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Driver opens the URL — Order QR scanned |
| Expected system response (Designed) | Driver URL → Enter Security Code • Alternate evidence: Scan the Order QR Code → Enter Security Code (Canvas annotation) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: the page is rendered after the self-delivery check. The stage is chosen as invalid, completed, *Finish* or Verify ([`renderUnlockPage` DeliveryUnlockService.kt:86-105](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L86-L105)). The Verify stage asks the courier to have an SMS code sent to the phone on file. It does not ask for the owner's security code (DF-014-E010, DF-014-F003). |
| Source-derived reading | Partly consistent |
| Next state | DS-141 (verification). |
| Alternative branches | As at DS-139. |
| Error scenarios | A booking cancelled by anyone shows the invalid-link page (DF-014-F002). |
| Screens | UI-118, UI-119, UI-117 |
| Rules | DR-108, DR-109, DR-112, DR-113, DR-171, DR-172 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E013 |
| Findings | DF-014-F002, DF-014-F003 |
| Outstanding questions | CF-010, Q-004 |

### DS-141 · Verify Code

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Verify Code — "if failed show a message" |
| Expected system response (Designed) | Enter Security Code → Code verification failed (Canvas annotation) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: *Verify code* posts the SMS code. On success the server records the verification time and the page reveals *Open locker*. On failure the server answers 400 *Invalid or expired code*, and too many attempts give their own message ([`verifyTokenAndOtp` DeliveryUnlockService.kt:131-159](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L131-L159)). The owner's security code is never compared (DF-014-E013). |
| Source-derived reading | Partly consistent |
| Next state | Implemented: *Open locker* (DS-147). Designed: driver information (DS-142). |
| Alternative branches | An expired code: the courier requests a new one after the cooldown (NS-11). |
| Error scenarios | Codes are kept in memory, so a restart or a second server instance loses them (IL-19; NS-12). |
| Screens | UI-119, UI-120 |
| Rules | DR-113, DR-172 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E013 |
| Findings | DF-014-F003 |
| Outstanding questions | CF-010, Q-004 |

### DS-142 · Verify Code

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Verify Code — Code accepted • After scan |
| Expected system response (Designed) | Enter Security Code → Driver Information (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: after verification the page shows only Step 3, *Open locker*. It has no driver information screen and no name or phone entry ([`unlockPageHtml` DeliveryUnlockService.kt:365-559](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L365-L559); search record DF-014-E019). The courier's phone is the one the owner entered. |
| Source-derived reading | Not implemented |
| Next state | Implemented: the *Open locker* step. |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-119, UI-121 |
| Rules | DR-113, DR-114, DR-172 |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E019 |
| Findings | DF-014-F007 |
| Outstanding questions | Q-020: whether the step is kept. Q-005: whether the driver's name is needed as proof. |

### DS-143 · Continue

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Continue — Driver details supplied |
| Expected system response (Designed) | Driver Information → Order Information (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: no order information exists on the page: no order number, status, recipient, locations or package details (DF-014-E019). |
| Source-derived reading | Not implemented |
| Next state | — |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-121, UI-122 |
| Rules | DR-114, DR-115 |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E019 |
| Findings | DF-014-F007 |
| Outstanding questions | Q-020 |

### DS-144 · Start Navigation

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Start Navigation — Order selected |
| Expected system response (Designed) | Order Information → Arrival map (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: the page has no map, navigation link or address. The location reaches the courier only through the owner's share text, which holds the address and a map pin link (DF-014-E004, DF-014-E019). |
| Source-derived reading | Not implemented |
| Next state | — |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-122, UI-123 |
| Rules | DR-115 |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E019 |
| Findings | DF-014-F007 |
| Outstanding questions | Q-020 |

### DS-145 · I've Arrived to location

| Field | Value |
|---|---|
| Actor | External driver |
| User action | I've Arrived to location — At location |
| Expected system response (Designed) | Arrival map → Request OTP (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: there is no arrival action. The OTP request exists as Step 1, *Send verification code*, with the hint *We will SMS a code to the delivery number on file.* It is offered as soon as the page opens, not on arrival (DF-014-E010). A failed SMS is still reported as sent (DF-014-F008). |
| Source-derived reading | Partly consistent |
| Next state | Code entry (DS-146). |
| Alternative branches | — |
| Error scenarios | Within the cooldown, a second request is refused with a message (NS-11). |
| Screens | UI-123, UI-124 |
| Rules | DR-115, DR-116, DR-173, DR-190 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E019 |
| Findings | DF-014-F007, DF-014-F008 |
| Outstanding questions | Q-020 |

### DS-146 · Request OTP

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Request OTP — OTP requested |
| Expected system response (Designed) | Request OTP → Enter OTP (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: *Send verification code* posts `/init`. The server checks eligibility and that the door has not been opened, issues an OTP and sends an English SMS to the booking's phone ([`sendOtpForToken` DeliveryUnlockService.kt:107-129](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L107-L129)). The OTP is held in memory. The defaults are: six digits, 90-second expiry, five attempts, 90-second resend cooldown, six issues, and the same code resent within ten minutes. The configuration was not read (DF-014-E010). The page then reveals the code input. The request is accepted before the booked window (DF-014-F004). |
| Source-derived reading | Consistent |
| Next state | Code entry and *Verify code* (UI-125). |
| Alternative branches | Door already opened: 409 with the *Finish* stage (DF-014-E010). |
| Error scenarios | A request within the cooldown is refused. A failed SMS is reported as sent (DF-014-F008). |
| Screens | UI-124, UI-125 |
| Rules | DR-116, DR-173 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E012 |
| Findings | DF-014-F004, DF-014-F008 |
| Outstanding questions | Q-004: expiry, retry limits. Q-020. |

### DS-147 · Open Locker

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Open Locker — OTP accepted |
| Expected system response (Designed) | Enter OTP → Locker open • deposit (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. No locker, board or gateway may be operated. |
| Source-derived behaviour (Implemented) | Implemented: *Open locker* posts `/open-locker` ([`openLockerForVerifiedToken` DeliveryUnlockService.kt:178-239](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L178-L239)). The server checks eligibility, that the door has not been opened, and that verification happened within 30 minutes (default). It takes a conditional claim, then calls the board with the access code on the courier drop-off leg. The board client refuses a compartment that holds another delivery's recorded parcel ([`refuseCustodyMismatch` LockerServiceClientImpl.kt:140-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L140-L176)). A failure releases the claim. On success the order is recorded as DELIVERED and the owner is notified (DF-014-F006). The device path (gateway or legacy board) depends on configuration that was not read; the code default does not use the gateway for locker flows (DF-007-E025). The open is accepted before the booked window (DF-014-F004). |
| Source-derived reading | Partly consistent |
| Next state | *Finish* stage. |
| Alternative branches | A second open is refused: one open per delivery (NS-14). |
| Error scenarios | The board refuses (NS-15). The compartment is occupied (NS-16). Verification has expired (NS-13). |
| Screens | UI-125, UI-126 |
| Rules | DR-116, DR-117, DR-173 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E011, DF-014-E012 |
| Findings | DF-014-F004, DF-014-F006 |
| Outstanding questions | Q-005: who may open, and the deposit proof. Q-020. |

### DS-148 · Done

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Done — The note says this must be a notification, not a screen • Parcel placed |
| Expected system response (Designed) | Locker open • deposit → Delivery Completed (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (no booking or backend). |
| Source-derived behaviour (Implemented) | Implemented: *Finish* posts `/complete`. The server requires the door-open record, records completion and answers the same way on a repeat ([`completeDelivery` DeliveryUnlockService.kt:247-269](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L247-L269)). The page shows *Delivery completed* and *The parcel is in the locker and the customer has been told.* The owner's DELIVERED status and push were already set when the door opened (DF-014-E011). No closed-door read confirms the deposit. |
| Source-derived reading | Partly consistent |
| Next state | The link is spent; the owner collects (DS-189). |
| Alternative branches | The courier never taps *Finish*: the owner has already been notified, and the page reopens at *Finish* (NS-19). |
| Error scenarios | *Finish* before the open: 409 and back to Verify (DF-014-E010). |
| Screens | UI-126, UI-127 |
| Rules | DR-117, DR-118, DR-188 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E010, DF-014-E011 |
| Findings | DF-014-F006 |
| Outstanding questions | CF-015: screen or notification. Q-020. Q-005: deposit proof. |

### DS-189 · Collect after delivery notification

| Field | Value |
|---|---|
| Actor | Locker owner |
| User action | Collect after delivery notification — Parcel deposited |
| Expected system response (Designed) | Receive New Order help, Receive New Order help → owner receives arrival notice and collects the parcel. Physical collection is off-screen. (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). No door was operated. |
| Source-derived behaviour (Implemented) | Implemented: the owner receives *Order delivered* in English, routed to the order detail. It is sent only when push is enabled; the configuration was not read (DF-014-E011). The dashboard tile shows *Open locker to collect* for a DELIVERED order ([`canHardwarePickup` upcoming_order_tile.dart:200-210](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/widget/upcoming_order_tile.dart#L200-L210)). After a confirmation dialog the app posts `POST /api/v1/orders/{id}/customer/locker/open`. The server checks that the hold belongs to the caller, the order is DELIVERED, the hold is ACTIVE and the deadline has not passed ([`requireCollectableHold` OrderLockerPickupService.kt:123-159](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/OrderLockerPickupService.kt#L123-L159)). It opens on the collection leg, completes the hold and sets the order to COMPLETED. The mechanism is shared with DF-007 (DF-007-E025). |
| Source-derived reading | Consistent |
| Next state | Order COMPLETED; the collect button disappears on reload. |
| Alternative branches | After the deadline: PICKUP_WINDOW_EXPIRED, *Please contact support* (NS-23). Hold cancelled: PICKUP_ACCESS_CLOSED (DF-014-F002). |
| Error scenarios | A board failure shows a message (DF-014-E005). |
| Screens | UI-148 |
| Rules | DR-176 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-014-E005, DF-014-E011, DF-014-E014, DF-014-E015 |
| Findings | DF-014-F002, DF-014-F006 |
| Outstanding questions | Q-005: collection proof. Q-020: when the owner is notified. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-187 | UI-148 | Design 5338:1096, Design 5338:1097 | "Receive New Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-014-E001 | Implemented as the receive help behind the help button on the form. It has seven steps in English and Arabic; the design has ten. It says the courier gets a link by text message and does not mention a security code. Its wording on the courier's code is part of CF-010. Visual equivalence is not claimed. |
| DS-188 | UI-148 | Design 5338:1096, Design 5338:1097 | "Receive New Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-014-E001 | The help lists the courier's mobile number as required, as DS-188 describes. The code wording waits for CF-010. |
| DS-136 | UI-148 | Design 5338:1096, Design 5338:1097 | "Receive New Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-014-E001 | The help describes the form fields, *Check availability* and the disclaimer before booking. CF-010. |
| DS-136 | UI-115 | Design 4597:608, Sites 2404:1029 | "Receive New Order": QR code, "Access code 944911", Copy: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004 | Implemented as the QR card and the access-code card: a QR, *Access code* with the six-digit value, and *Copy*. The QR holds the courier link when it matches the app's configured origin; otherwise it holds a locker payload (configuration not read). The label is disputed by CF-010 (*Access code* against *One-Time Security Number*). |
| DS-229 | UI-249 | Sites 2872:927 | QR generator availability form: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E002 | The QR Code Generator form: order description, size with a size guide, location, date and time, required courier phone, and *Check availability*. Availability uses best-match for a two-hour window. It fits the designed role; no open Q or CF changes this form. |
| DS-229 | UI-255 | Sites 597:630 | Reservation disclaimer: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E007 | A dialog with the disclaimer text, *Decline* and *Continue*. Tapping outside does not dismiss it. The server refuses a booking without acceptance. |
| DS-230 | UI-255 | Sites 597:630 | Reservation disclaimer: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E007 | *Continue* sends the booking, as the step requires. |
| DS-230 | UI-256 | Sites 597:634 | Receive new order QR with hidden code: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-014-E003 | After booking the app replaces the form with the QR view. The access code is shown in full, not hidden behind a reveal. Which code appears, and its label, wait for CF-010 and Q-004. |
| DS-231 | UI-256 | Sites 597:634 | Receive new order QR with hidden code: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-014-E003 | As above; the code is visible from the start. |
| DS-231 | UI-257 | Sites 597:637 | Receive new order code and pickup details: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E013 | A details card with location, door, window and order type, and the access-code card. The security code card is hidden right after booking and appears when the booking is reopened from the order detail (DF-014-F003). CF-010. |
| DS-137 | UI-115 | Design 4597:608, Sites 2404:1029 | "Receive New Order": QR code, "Access code 944911", Copy: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004 | *Share* opens a sheet with the courier link, location and address, door, map pin, window, reservation reference and access code. The security code is not in the share text. CF-010. |
| DS-137 | UI-117 | Design 4590:1055 | "Scan the Order QR Code … Scanning...": Primary screen | Notes only | Unverified | Partially Collected | DF-014-E004 | No 3lababee scanning screen exists for an external courier; a phone camera opens the link. The app's own scanner opens a courier link in the browser. CF-010 and Q-020. |
| DS-137 | UI-148 | Design 5338:1096, Design 5338:1097 | "Receive New Order", 10 steps, Arabic and English: Help content | Notes only | Unverified | Partially Collected | DF-014-E001 | Help step 6: share the QR; the courier also gets a link by text message. CF-010. |
| DS-138 | UI-115 | Design 4597:608, Sites 2404:1029 | "Receive New Order": QR code, "Access code 944911", Copy: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004 | The QR content is as described at DS-136. |
| DS-138 | UI-117 | Design 4590:1055 | "Scan the Order QR Code … Scanning...": Primary screen | Notes only | Unverified | Partially Collected | DF-014-E004, DF-014-E020 | A scan only opens a browser. No server event and no status change follow (DR-111). |
| DS-139 | UI-117 | Design 4590:1055 | "Scan the Order QR Code … Scanning...": Primary screen | Notes only | Unverified | Partially Collected | DF-014-E004 | As at DS-137. |
| DS-139 | UI-118 | Design 4557:561 | URL chip "https://3lababee.com/d/ABCD1234EFGH" with a copy icon: Fragment (example) | Notes only | Unverified | Partially Collected | DF-014-E004, DF-014-E009 | The courier link is `/api/v1/public/delivery-unlock?t=` plus an opaque value on the configured public base URL. It is sent by SMS at booking, not returned after a scan. The courier side has no copy chip. CF-010. |
| DS-139 | UI-119 | Design 4596:607 | "Enter Security Code … This code is valid for one time use only" — Verify Code: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | The page has no security-code entry. It asks the courier to request an SMS code sent to the booking's phone and enter it (an input of up to eight characters). The owner's code is never checked (DF-014-F003). Which credential is right is CF-010 and Q-004. |
| DS-140 | UI-118 | Design 4557:561 | URL chip "https://3lababee.com/d/ABCD1234EFGH" with a copy icon: Fragment (example) | Notes only | Unverified | Partially Collected | DF-014-E004, DF-014-E009 | As at DS-139. |
| DS-140 | UI-119 | Design 4596:607 | "Enter Security Code … This code is valid for one time use only" — Verify Code: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | As at DS-139: an SMS code entry instead of the security code. |
| DS-140 | UI-117 | Design 4590:1055 | "Scan the Order QR Code … Scanning...": Primary screen | Notes only | Unverified | Partially Collected | DF-014-E004 | As at DS-137. |
| DS-141 | UI-119 | Design 4596:607 | "Enter Security Code … This code is valid for one time use only" — Verify Code: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | As at DS-139. |
| DS-141 | UI-120 | Design 4607:1152 | "Failed to Verify please try again": Message state (error) | Notes only | Unverified | Partially Collected | DF-014-E010 | A wrong SMS code shows *Invalid or expired code* in the page's message area; after the configured attempts, a too-many-attempts message. There is no separate failure screen. CF-010 decides which code fails. |
| DS-142 | UI-119 | Design 4596:607 | "Enter Security Code … This code is valid for one time use only" — Verify Code: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | As at DS-139. |
| DS-142 | UI-121 | Design 4602:677 | "Driver Information": Driver Name, Phone Number — Continue: Primary screen | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | The page has no driver name or phone entry (search record). Q-020 and Q-005 decide whether it is needed. DF-014-F007. |
| DS-143 | UI-121 | Design 4602:677 | "Driver Information": Driver Name, Phone Number — Continue: Primary screen | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | As above. |
| DS-143 | UI-122 | Design 4607:821 | "Order Information": order, recipient, pickup and delivery location, package — Start Navigation: Primary screen | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No order information on the page: no order, recipient, locations or package. DF-014-F007. |
| DS-144 | UI-122 | Design 4607:821 | "Order Information": order, recipient, pickup and delivery location, package — Start Navigation: Primary screen | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | As above. |
| DS-144 | UI-123 | Design 4607:989 | Map view "Order Information" — "I've Arrived to location": Primary screen | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No map, navigation or arrival action on the page. DF-014-F007. |
| DS-145 | UI-123 | Design 4607:989 | Map view "Order Information" — "I've Arrived to location": Primary screen | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | As above. |
| DS-145 | UI-124 | Design 4621:814 | "To open the locker, we'll send you a one-time password (OTP)." — Request OTP: Primary screen | Notes only | Unverified | Partially Collected | DF-014-E010 | Step 1: *Send verification code*, with *We will SMS a code to the delivery number on file.* It is offered at any time, not after arrival. Success is reported even when the SMS fails (DF-014-F008). |
| DS-146 | UI-124 | Design 4621:814 | "To open the locker, we'll send you a one-time password (OTP)." — Request OTP: Primary screen | Notes only | Unverified | Partially Collected | DF-014-E010 | As above. |
| DS-146 | UI-125 | Design 4638:729 | "Enter OTP — Enter the 6-digit OTP sent to your phone" — Open Locker: Primary screen | Notes only | Unverified | Partially Collected | DF-014-E010 | Step 2: a code input (up to eight characters; the default code length is six, configuration not read) and *Verify code*. Step 3, *Open locker*, is a separate button. There is no resend countdown (DR-173). |
| DS-147 | UI-125 | Design 4638:729 | "Enter OTP — Enter the 6-digit OTP sent to your phone" — Open Locker: Primary screen | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E012 | *Verify code*, then *Open locker*. Accepted before the booked window (DF-014-F004). |
| DS-147 | UI-126 | Design 4773:1960, Design 4773:2031 | "Locker is open — Please place the package inside the locker." — Done: Primary screen | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | After the open the page says *Put the package inside and close the door, then tap Finish*. The deposit proof is Q-005. |
| DS-148 | UI-126 | Design 4773:1960, Design 4773:2031 | "Locker is open — Please place the package inside the locker." — Done: Primary screen | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | As above. |
| DS-148 | UI-127 | Design 4646:980 | "Delivery Completed! … Recipient has been notified." — Finish: Primary screen (disputed by a note) | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | After *Finish* the page shows *Delivery completed* and *The parcel is in the locker and the customer has been told.* The owner's push was sent when the door opened (DF-014-F006). CF-015 disputes whether this is a screen. |
| DS-189 | UI-148 | Design 5338:1096, Design 5338:1097 | "Receive New Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-014-E001 | Help step 7: find the order in *My Orders And Lockers* and tap *Open locker*. CF-010. |
| — | UI-116 | Design 4523:418 | "Your order QR code is ready … One-Time Security Number … Share this number only with the authorized vendor.": Reference image (example mock) | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E013 | The security code card: *One-Time Security Number*, *Share this number only with the authorized vendor.*, copy and regenerate. It is hidden right after booking, and the number is never checked (DF-014-F003). CF-010 and Q-004. |
| — | UI-185 | Sites 584:2491 | Parcel recipient lookup: Screen | Notes only | Unverified | Partially Collected | DF-014-E021 | A dispatch screen. The screen index links it to DF-015 (DS-232). It is implemented in the dispatch wizard, and no DF-014 step uses it. To be assessed in DF-015. |
| — | UI-186 | Sites 584:2687 | Verified parcel recipient: State / layout variant | Notes only | Unverified | Partially Collected | DF-014-E021 | A dispatch screen (DF-015, DS-232 and DS-233). No DF-014 step uses it. |
| — | UI-258 | Sites 597:657 | Parcel type, size and description: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-014-E021 | A dispatch screen (DF-015, DS-233 and DS-234). No DF-014 step uses it. |
| — | UI-132 | Design 4770:1078, Sites 597:663 | Step 3 Lockers: sender and recipient locker, deposit time, locker size, "Check locker availability": Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-014-E021 | A dispatch wizard step (DF-015). No DF-014 step uses it. |
| — | UI-259 | Sites 597:666 | Both dispatch lockers available: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-014-E021 | A dispatch state (DF-015, DS-235 and DS-236). No DF-014 step uses it. |
| — | UI-133 | Design 4770:1080, Sites 597:669 | Step 4 Review: terms and conditions — Create dispatch: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-014-E021 | A dispatch wizard step (DF-015). No DF-014 step uses it. |
| — | UI-134 | Design 4770:1082, Sites 597:672 | "Deposit in locker": Open sender locker / Take photo inside locker / Locker closed with parcel inside: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-014-E021 | The dispatch deposit screen (DF-015). The receive courier page has no photo step; deposit proof for this flow is Q-005. |
| — | UI-260 | Sites 597:675 | Deposit error when hardware mapping is missing: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-014-E021 | A dispatch deposit error (DF-015, DS-238). No DF-014 step uses it. |
| — | UI-254 | Sites 597:623 | My Order Receive empty state: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-014-E001 | No receive-specific empty state was found. The dashboard shows a generic *No upcoming orders yet* when nothing is scheduled. The handoff maps the screen to no step and gives no endpoint. |

### Screen observations

No screenshot exists for this flow. The notes below are source-derived (Implemented) and unverified at runtime.

- **Language.** The owner's screens use translation keys present in English and Arabic (DF-014-E001, DF-014-E003). The server's message on the QR card and the push text are English only. The courier page declares `lang="en"` and is English only, and so are both SMS messages (DF-014-E009, DF-014-E010, DF-014-E019).
- **Codes on screen.** The access code is shown in full with *Copy* from the first view. The security code card stays hidden right after booking because the app passes the reservation ID where an order ID is needed (DF-014-E003).
- **QR content.** The QR holds the courier link only if the server's configured public base URL matches the app's configured origin. Otherwise it holds a Base64 locker payload addressed to a hard-coded external host name (DF-014-E004, DF-014-E009). Configuration was not read.
- **Courier page.** A mobile viewport is declared. The page has no logo or brand image, no location and no resend countdown. Results appear in one message line (DF-014-E019).
- **Feedback.** The owner's form shows refusals on the form, and a lost booking race gives a generic error (NS-6). The courier page reports *Verification code sent by SMS* even when the SMS failed (DF-014-F008).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-107 · A Receive New Order reservation produces a QR code and a code the owner can copy and share.

| Field | Value |
|---|---|
| Requirement | A Receive New Order reservation produces a QR code and a code the owner can copy and share. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Locker owner; when Reservation confirmed |
| Enforced at | Server (the booking creates the access code and the QR payload); client (QR view, *Copy*, *Share*). |
| Implementation behaviour | Implemented: each booking gets a six-digit access code and a QR payload. The view shows the QR, the code with *Copy*, and *Share* (DF-014-E003, DF-014-E004, DF-014-E007). The code comes from a non-cryptographic generator and also reaches the order list and the logs (DF-007-F002). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | The QR falls back to a locker payload when the courier link does not match the app's configured origin. |
| Consistency | The owner's screen calls it *Access code*. The courier never enters it; the server uses it as the board credential. The design's security code is a second code (DR-108). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E003, DF-014-E004, DF-014-E007 |
| Rationale | The rule fits the flow. CF-010 decides which code the owner shares and Q-004 its lifecycle, so no verdict is possible yet. The source is consistent with the rule; a build 19 observation is needed. |
| Findings | — (DF-007-F002 applies to the access code) |

### DR-108 · The written design calls for generating an order-linked security code when its QR is created and showing it below the QR.

| Field | Value |
|---|---|
| Requirement | The written design calls for generating an order-linked security code when its QR is created and showing it below the QR. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Locker owner; when QR code created / Order QR generated |
| Enforced at | Server (security code service); client (security code card). |
| Implementation behaviour | Implemented: the code is created on the first read, not when the QR is created. It has six digits from a secure generator and is linked to the order (DF-014-E013). The card sits below the QR but loads only when the order ID resolves, which does not happen right after booking (DF-014-E003). |
| User-facing behaviour | Unverified. |
| Exceptions | Opened from the order detail, the card appears. |
| Consistency | The code is generated and shown, but nothing checks it (DF-014-F003). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E003, DF-014-E013 |
| Rationale | Whether a security code exists at all depends on Q-004 and CF-010. |
| Findings | DF-014-F003 |

### DR-109 · The code-management note calls for the owner to generate a replacement security code at the vendor’s request when a driver cannot finish a delivery.

| Field | Value |
|---|---|
| Requirement | The code-management note calls for the owner to generate a replacement security code at the vendor’s request when a driver cannot finish a delivery. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Locker owner; when Vendor requests a new code because the assigned driver cannot complete the delivery |
| Enforced at | Server (regenerate for the owner or an administrator); client (regenerate dialog). |
| Implementation behaviour | Implemented: *regenerate* cancels the active code and creates a new one. The dialog says the previous driver will no longer be able to use it (DF-014-E003, DF-014-E013). The courier link and the phone that receives the SMS code do not change, and no route replaces the courier (DF-014-E013). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | The replacement code is checked nowhere, so the previous courier keeps access. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E003, DF-014-E013 |
| Rationale | Q-004 decides who may regenerate and how a courier is replaced. The implementation's effect is the subject of DF-014-F003. |
| Findings | DF-014-F003 |

### DR-110 · The owner shares the QR code and the security code with an external vendor that is not registered on the 3lababee app.

| Field | Value |
|---|---|
| Requirement | The owner shares the QR code and the security code with an external vendor that is not registered on the 3lababee app. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Locker owner and external vendor; when Owner shares a confirmed reservation with an external vendor |
| Enforced at | Client (share sheet); server (automatic SMS to the courier). |
| Implementation behaviour | Implemented: the share text carries the courier link, the location and address, a map pin, the window, the reference and the access code (DF-014-E004). The server sends the link to the courier's phone at booking anyway (DF-014-E009). The security code is not in the share text. |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | The owner shares the QR and the access code, not the security code. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E004, DF-014-E009 |
| Rationale | CF-010 decides who supplies the courier's code. |
| Findings | — |

### DR-111 · When the driver scans the QR code, the order status on the owner's screen changes to ready for delivery.

| Field | Value |
|---|---|
| Requirement | When the driver scans the QR code, the order status on the owner's screen changes to ready for delivery. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor External driver and locker owner; when QR scanned |
| Enforced at | Not enforced. |
| Implementation behaviour | Implemented: a scan opens the link in a browser. Loading the page writes nothing. The LOCKER_QR order stays CONFIRMED until the door opens and then becomes DELIVERED (DF-014-E011, DF-014-E020). The completed search is recorded in DF-014-E020. |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | No READY_FOR_DELIVERY state is set anywhere in the receive code. |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-014-E011, DF-014-E020 |
| Rationale | The rule is clear, but Q-020 decides the approved courier states, including whether a scan or a verification marks the order. |
| Findings | — |

### DR-112 · After scanning, the system returns a secure URL the driver can open or copy. It leads to a mobile-responsive web page carrying the 3lababee logo and visual identity.

| Field | Value |
|---|---|
| Requirement | After scanning, the system returns a secure URL the driver can open or copy. It leads to a mobile-responsive web page carrying the 3lababee logo and visual identity. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor External driver; when QR scanned / Order QR scanned |
| Enforced at | Server (link creation and page). |
| Implementation behaviour | Implemented: the link holds a random 32-character value on the configured base URL and is sent at booking (DF-014-E009). The page declares a mobile viewport and uses the brand colours in its styles. It has no logo or brand image and is English only (DF-014-E010, DF-014-E019). Whether the link uses HTTPS depends on configuration (SYS-F001). |
| User-facing behaviour | Unverified: no visual equivalence claimed. |
| Exceptions | — |
| Consistency | The link is unguessable but long-lived until the booking ends (Q-004). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E009, DF-014-E010, DF-014-E019 |
| Rationale | CF-010 and Q-020 decide whether the link follows a scan or is sent directly. Branding is a page change (DF-014-R02). |
| Findings | — |

### DR-113 · The driver entry mock requests a six-digit, one-use security code.

| Field | Value |
|---|---|
| Requirement | The driver entry mock requests a six-digit, one-use security code. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver opens the page / After scan |
| Enforced at | Not enforced for the security code. The page enforces an SMS code. |
| Implementation behaviour | Implemented: the page asks for an SMS code sent to the booking's phone (input of up to eight characters; default code length six). The owner's one-use security code is never requested; `consume` has no caller (DF-014-E010, DF-014-E013). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Contradicts the regenerate copy shown to the owner. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-014-E010, DF-014-E013 |
| Rationale | The mismatch with the depicted entry is established in the source (basis: source-derived; build 19 equivalence unproven). Which credential the courier should present is CF-010 and Q-004. |
| Findings | DF-014-F003 |

### DR-114 · The driver gives a name and phone number before continuing.

| Field | Value |
|---|---|
| Requirement | The driver gives a name and phone number before continuing. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Code accepted |
| Enforced at | Not enforced. |
| Implementation behaviour | Implemented: the page has no name or phone entry. The phone is the one the owner entered at booking (DF-014-E010, DF-014-E019). The security code table has driver name and phone columns, written only by the uncalled `consume` (DF-014-E013). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | — |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-014-E010, DF-014-E019 |
| Rationale | Q-020 (sequence) and Q-005 (proof) decide whether the driver's identity is collected. |
| Findings | DF-014-F007 |

### DR-115 · The driver sees the order number, status, recipient, pickup and delivery locations and package details, can start navigation, and declares arrival with "I've Arrived to location".

| Field | Value |
|---|---|
| Requirement | The driver sees the order number, status, recipient, pickup and delivery locations and package details, can start navigation, and declares arrival with "I've Arrived to location". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver finishes entering contact details |
| Enforced at | Not enforced. |
| Implementation behaviour | Implemented: none of these elements is on the page or in the SMS (DF-014-E010, DF-014-E019). The owner's share text holds the address and a map pin (DF-014-E004). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | — |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-014-E010, DF-014-E019 |
| Rationale | Q-020 decides which designed courier steps are kept. |
| Findings | DF-014-F007 |

### DR-116 · The driver requests a locker OTP and enters six digits sent to a phone to select Open Locker.

| Field | Value |
|---|---|
| Requirement | The driver requests a locker OTP and enters six digits sent to a phone to select Open Locker. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver at the locker / OTP requested |
| Enforced at | Server (OTP issue, verification, verified window, one open). |
| Implementation behaviour | Implemented: *Send verification code*, the SMS code (six digits by default), *Verify code*, then *Open locker*. Defaults: 90-second expiry, five attempts, verification valid for 30 minutes, one open per delivery (DF-014-E010). Accepted before the booked window (DF-014-F004). |
| User-facing behaviour | Unverified. |
| Exceptions | A failed SMS is reported as sent (DF-014-F008). |
| Consistency | The OTP is the courier's only credential, not a second factor after an order code (AC-3). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E010, DF-014-E012 |
| Rationale | Q-004 decides the OTP's expiry and retry limits, and Q-020 decides when in the sequence it is requested. |
| Findings | DF-014-F004, DF-014-F008 |

### DR-117 · With the locker open the driver is told to place the package inside and presses Done.

| Field | Value |
|---|---|
| Requirement | With the locker open the driver is told to place the package inside and presses Done. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Locker opened |
| Enforced at | Client text; server records completion. |
| Implementation behaviour | Implemented: *Put the package inside and close the door, then tap Finish*, then *Finish* records completion (DF-014-E010). No closed-door or contents read is required (DF-014-E011). |
| User-facing behaviour | Unverified. |
| Exceptions | Abandoned page: completion is never recorded, but the order is already DELIVERED (DF-014-F006). |
| Consistency | Consistent with the depicted step. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E010, DF-014-E011 |
| Rationale | Q-005 decides what proves the deposit; *Done* alone proves nothing. |
| Findings | DF-014-F006 |

### DR-118 · The completion mock displays a screen. The adjacent note calls for owner notification and a status update at completion.

| Field | Value |
|---|---|
| Requirement | The completion mock displays a screen. The adjacent note calls for owner notification and a status update at completion. |
| Supporting evidence | Handoff: Uncertain interpretation · Business policy · operational notification · Approval pending; actor External driver and locker owner; when Package placed |
| Enforced at | Server (status and push at the door opening). |
| Implementation behaviour | Implemented: the order becomes DELIVERED and *Order delivered* is pushed when the door opens, before *Finish* (DF-014-E011). The courier page shows a completion state after *Finish* (DF-014-E010). |
| User-facing behaviour | Unverified. |
| Exceptions | The push is skipped when push is disabled; configuration not read. |
| Consistency | The notification and the status update exist, at a different moment. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E010, DF-014-E011 |
| Rationale | CF-015 (screen or notification) and Q-020 (when the owner is told) are open. |
| Findings | DF-014-F006 |

### DR-119 · The Receive New Order help limits this feature to smart-locker owners.

| Field | Value |
|---|---|
| Requirement | The Receive New Order help limits this feature to smart-locker owners. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Locker owner; when Customer starts a Receive New Order reservation |
| Enforced at | Client (locations limited to owned or shared ones with an active subscription); server (ACTIVE subscription at the request's location, owned, linked or shared). |
| Implementation behaviour | Implemented: the form offers only owned and shared locations and blocks without a subscription. The server refuses a booking with no ACTIVE subscription at the location (DF-014-E001, DF-014-E006, DF-014-E007). |
| User-facing behaviour | Unverified. |
| Exceptions | Any signed-in user can create a locker subscription directly (DF-027-F005). That widens who counts as an owner, outside this flow. |
| Consistency | Consistent in client and server. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E001, DF-014-E006, DF-014-E007 |
| Rationale | The rule is clear. Q-005 adds delegates and other roles but does not change that the feature is for locker owners. The source is consistent with the rule; a build 19 observation is needed. |
| Findings | — |

### DR-125 · The deposit instructions ask the sender to open the locker, photograph the parcel inside, close the door and confirm.

| Field | Value |
|---|---|
| Requirement | The deposit instructions ask the sender to open the locker, photograph the parcel inside, close the door and confirm. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Sender; when Dispatch created |
| Enforced at | Not applicable in this flow: a dispatch rule (DF-015). |
| Implementation behaviour | Implemented: the receive courier page asks for no photo and no closed-door confirmation (DF-014-E010). The dispatch deposit screen is in the dispatch wizard (DF-014-E021). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | — |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E010, DF-014-E021 |
| Rationale | The rule's actor is the dispatch sender, and it is assessed in DF-015. Whether the receive courier should give the same proof is Q-005. Source-derived reading: Not applicable. |
| Findings | — |

### DR-170 · The code-management note describes a single-use order security code that moves to Used after successful use.

| Field | Value |
|---|---|
| Requirement | The code-management note describes a single-use order security code that moves to Used after successful use. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Locker owner and external driver; when QR code created |
| Enforced at | Not enforced. |
| Implementation behaviour | Implemented: USED is set only in `consume`, which has no caller, so a code never moves to Used (DF-014-E013). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | — |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-014-E013 |
| Rationale | Established in the source (basis: source-derived; build 19 equivalence unproven). Q-004 decides whether the code is kept. |
| Findings | DF-014-F003 |

### DR-171 · The code-management note associates the order security code with order ID, QR ID, assigned driver ID, creation time and state. It names Active, Used, Expired and Cancelled.

| Field | Value |
|---|---|
| Requirement | The code-management note associates the order security code with order ID, QR ID, assigned driver ID, creation time and state. It names Active, Used, Expired and Cancelled. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor Locker owner and external driver; when QR code created / Order security code lifecycle |
| Enforced at | Database and entity. |
| Implementation behaviour | Implemented: the table stores the order ID, the reservation ID, the code, the status (ACTIVE, USED, EXPIRED, CANCELLED), the driver's name and phone (not a driver ID), and the creation, use and arrival times. One active code per order is enforced by a unique index (DF-014-E013, DF-014-E017). Only ACTIVE and CANCELLED are ever set; EXPIRED is set nowhere. |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | The data model fits; the lifecycle does not run. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E013, DF-014-E017 |
| Rationale | Q-004. |
| Findings | DF-014-F003 |

### DR-172 · An incorrect security code is associated with the retry message.

| Field | Value |
|---|---|
| Requirement | An incorrect security code is associated with the retry message. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver opens the page |
| Enforced at | Server (SMS code verification). |
| Implementation behaviour | Implemented: an incorrect SMS code gives *Invalid or expired code*; after the configured attempts, a too-many-attempts message (DF-014-E010). A security code is never entered. |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | A retry message exists, for a different code. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E010 |
| Rationale | CF-010 decides which code is entered. |
| Findings | DF-014-F003 |

### DR-173 · The OTP entry includes a resend timer. One example reads 00:45.

| Field | Value |
|---|---|
| Requirement | The OTP entry includes a resend timer. One example reads 00:45. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver at the locker / Waiting for a locker OTP |
| Enforced at | Server cooldown only. |
| Implementation behaviour | Implemented: the server refuses a resend within a cooldown (90 seconds by default) and answers with a message. The page shows no timer (DF-014-E010, DF-014-E019). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | The design example (45 seconds) and the server default (90 seconds) differ. |
| Design decision | Approve |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-014-E010, DF-014-E019 |
| Rationale | Q-004 sets the retry limits that the timer would show. The absence of a timer is established in the page source. |
| Findings | — (DF-014-R02) |

### DR-174 · The owner chooses locker, order type, size and time and enters the driver's phone.

| Field | Value |
|---|---|
| Requirement | The owner chooses locker, order type, size and time and enters the driver's phone. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Locker owner; when Owner starts an inbound reservation |
| Enforced at | Client form; server validation. |
| Implementation behaviour | Implemented: the owner chooses the location (the door is preselected), type, size, date and time, and enters the courier's phone (DF-014-E001, DF-014-E002, DF-014-E007). The server does not confirm that a named door belongs to the owner's location or subscription (DF-014-F001). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Consistent in the app. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E001, DF-014-E002, DF-014-E007, DF-014-E008 |
| Rationale | The rule is clear and suits the step. No linked Q or CF changes the owner's inputs. The server gap is an implementation finding. |
| Findings | DF-014-F001 |

### DR-175 · The written instructions require accepting terms before confirming the reservation.

| Field | Value |
|---|---|
| Requirement | The written instructions require accepting terms before confirming the reservation. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Locker owner; when Owner reviews an incoming delivery reservation |
| Enforced at | Client (dialog) and server (`disclaimerAccepted` required and checked). |
| Implementation behaviour | Implemented: the booking is sent only from *Continue* in the disclaimer dialog. The server refuses a request without acceptance (DF-014-E001, DF-014-E002, DF-014-E007). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | The client keeps a copy of the server's disclaimer text (DF-014-E002). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E001, DF-014-E002, DF-014-E007 |
| Rationale | Clear and enforced in both layers. No linked Q or CF affects it. |
| Findings | — |

### DR-176 · After confirmation the owner can share the reservation QR. The copy promises notification after deposit.

| Field | Value |
|---|---|
| Requirement | After confirmation the owner can share the reservation QR. The copy promises notification after deposit. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Locker owner; when Owner confirms an incoming delivery reservation |
| Enforced at | Client (share); server (push). |
| Implementation behaviour | Implemented: *Share* is available after booking (DF-014-E003, DF-014-E004). The notice is sent when the door opens, before the deposit (DF-014-E011). |
| User-facing behaviour | Unverified. |
| Exceptions | Push disabled; configuration not read. |
| Consistency | Sharing matches; the notification timing does not. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E003, DF-014-E004, DF-014-E011 |
| Rationale | Q-020 and CF-015 decide when and how the owner is told. |
| Findings | DF-014-F006 |

### DR-188 · The completion state says that the recipient has been notified.

| Field | Value |
|---|---|
| Requirement | The completion state says that the recipient has been notified. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor External driver and recipient; when Parcel placed |
| Enforced at | Courier page text. |
| Implementation behaviour | Implemented: *The parcel is in the locker and the customer has been told.* (DF-014-E010). The push was sent at the door opening and is skipped when push is disabled (DF-014-E011). |
| User-facing behaviour | Unverified. |
| Exceptions | The statement is made even when no push was sent. |
| Consistency | Partly. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E010, DF-014-E011 |
| Rationale | CF-015. |
| Findings | DF-014-F006 |

### DR-190 · In the Receive section, the Arabic instructions describe sending the external driver a link containing a verification code.

| Field | Value |
|---|---|
| Requirement | In the Receive section, the Arabic instructions describe sending the external driver a link containing a verification code. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Locker owner and external driver; when External delivery |
| Enforced at | Server (SMS). |
| Implementation behaviour | Implemented: the first SMS carries a link with an opaque value. The verification code comes in a second SMS when the courier asks for it (DF-014-E009, DF-014-E010). |
| User-facing behaviour | Unverified. |
| Exceptions | — |
| Consistency | Partly: a link, then a code. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-014-E009, DF-014-E010 |
| Rationale | CF-010. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Receiving parcels from outside the platform is a core use of a subscribed locker, and the owner path is built. Trust is at risk where physical access is not bound: foreign doors can be booked, a booking can be cancelled by others, regenerating a code does not revoke, and the window is not enforced. The owner is told of a delivery before the deposit. The driver list exposes personal data to any account, which carries legal exposure. The companion order is recorded with zero amount and a completed wallet payment; whether finance or vendor reports count it was not verified. | DF-014-E007, DF-014-E008, DF-014-E013, DF-014-E014, DF-014-E016 | DF-014-F001, DF-014-F002, DF-014-F003, DF-014-F005 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The owner steps are complete. The courier side departs from the design: a different credential (CF-010, Q-004), three steps instead of the designed sequence (Q-020), and an owner notice at the door opening (CF-015). The registered-courier and auto-assign branches are TODO, and the owner cannot replace a courier. The help has seven steps against ten in the design. | DF-014-E001, DF-014-E009, DF-014-E010, DF-014-E013 | DF-014-F003, DF-014-F007, DF-014-R01, DF-014-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Owner: a short bilingual form with a clear disclaimer, though the QR card shows an English server message and the security code is hidden right after booking. Courier: an English-only page with no location, no order summary, no resend countdown and no brand mark. It reports a failed SMS as sent. A courier who gets only the SMS cannot tell where to go. Accessibility was not exercised. | DF-014-E003, DF-014-E004, DF-014-E010, DF-014-E019 | DF-014-F007, DF-014-F008, DF-014-R02 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strengths: reserve and QR reads are bound to the session; an advisory lock and conflict checks guard bookings; a conditional claim gives one open per delivery; the custody check refuses an occupied compartment; collection is bound to the caller and the hold. Weaknesses: the manual-door branch trusts the client; the cancel routes are unbound; the courier eligibility test omits the window start; the security code is never consumed; OTPs are kept in memory (IL-19); the push is sent inside the open transaction; a lost booking race gives 500; the availability summary returns fixed counts and takes a user ID; the QR fallback payload is Base64, not encrypted, addressed to a hard-coded host. Transport follows SYS-F001 and SYS-F002, and `locker_reservations` is outside Flyway (SYS-F003). | DF-014-E006, DF-014-E007, DF-014-E008, DF-014-E010, DF-014-E011, DF-014-E012, DF-014-E014, DF-014-E017 | DF-014-F001, DF-014-F002, DF-014-F004, SYS-F001, SYS-F002, SYS-F003 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The CMS has no view of receive bookings, link state, SMS failures or stranded parcels (SYS-F004). It does show active reservations with their access codes to operators. A parcel not collected by the deadline becomes, in the code's own words, an operations matter, with no tool to resolve it. SMS failures are only logged. A courier who never comes leaves the order CONFIRMED after the hold expires. | DF-014-E015, DF-014-E018 | SYS-F004, DF-014-R03 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One credential model with real owner controls (replace courier, revoke, window), a courier page that tells the courier where and when to go, and an operations view of receive bookings. | DF-014-E010, DF-014-E013, DF-014-E018 | DF-014-R01, DF-014-R02, DF-014-R03 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The owner side needs sign-in with a locker owner account, a subscription and a backend; the isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-014). The courier page is served by the backend and needs a booking. No locker, board or gateway was contacted. No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Locker dashboard (*My Orders And Lockers*), *Receive New Order*, for a locker owner. The courier enters through the SMS link or the shared QR. |
| Evidence still needed | On the approved non-production backend, with a fictional locker owner, a fictional courier phone on an SMS stub and a locker simulator or approved test locker: the form, the disclaimer and the QR view in English and Arabic; the share text; the courier page on a phone through Verify, Open and Finish; a wrong code, expiry and cooldown; an open before the window; a regenerate followed by an old-courier attempt; a cancel by another account; the owner's push and collection; the QR content under the deployed base URL; and the deployed configuration values (read by an authorized person). |

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06). Nodes kept in section 4: Design 5338:1096, 5338:1097, 4597:608, 4590:1055, 4557:561, 4596:607, 4607:1152, 4602:677, 4607:821, 4607:989, 4621:814, 4638:729, 4773:1960, 4773:2031, 4646:980, 4523:418; Sites 2404:1029, 2872:927, 597:630, 597:634, 597:637 and the dispatch nodes | — | — | Designed transitions are canvas annotations or inferred | — |
| All | APK | Unverified: not reachable without sign-in, a locker subscription and a backend; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-187 | Flutter | [`qrCodeGeneratorScreen` locker_dashboard_screen.dart:903-915](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L903-L915) | `qrCodeGeneratorScreen` | 903-915 | *Receive New Order* opens the QR Code Generator | DF-014-E001 |
| DS-187, DS-189 | Flutter | [`FeatureHelpButton` qr_code_generator_screen.dart:51](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L51) | `FeatureHelpButton` | 51 | Help entry on the form (UI-148) | DF-014-E001 |
| DS-187, DS-189 | Flutter | [`feature_help_receive_steps` en.json:1209-1212](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1209-L1212) | `feature_help_receive_steps` | 1209-1212 | Seven help steps; the courier gets a link by text message | DF-014-E001 |
| DS-187 | Flutter | [`qr_subscription_required_to_proceed` en.json:2187](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2187) | `qr_subscription_required_to_proceed` | 2187 | Message without an active subscription | DF-014-E001 |
| DS-187, DS-136 | Flutter | [`_onLoadMeta` qr_code_generator_bloc.dart:515-571](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart#L515-L571) | `_onLoadMeta` | 515-571 | Loads types, sizes and owned or shared locations | DF-014-E002 |
| DS-187 | Backend | [`getOrderTypes` QrOrderController.kt:54-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L54-L65) | `getOrderTypes` | 54-65 | RECEIVE *Package*, SEND, FOOD | DF-014-E006 |
| DS-187 | Backend | [`getOrderSizes` QrOrderController.kt:67-95](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L67-L95) | `getOrderSizes` | 67-95 | Order sizes | DF-014-E006 |
| DS-188 | Flutter | [`_pickDate` qr_code_generator_screen.dart:452-466](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L452-L466) | `_pickDate` | 452-466 | Today to 365 days ahead | DF-014-E001 |
| DS-188 | Flutter | [`QrDeliveryPhoneField` qr_code_generator_screen.dart:431-437](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L431-L437) | `QrDeliveryPhoneField` | 431-437 | Required courier phone | DF-014-E001 |
| DS-188 | Flutter | [`delivery_phone_unregistered_hint` en.json:559](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L559) | `delivery_phone_unregistered_hint` | 559 | The courier gets the link by SMS or WhatsApp (WhatsApp only through the owner's share) | DF-014-E004 |
| DS-188, DS-136 | Backend | [`validate` QrOrderAvailabilityRequest.kt:240-263](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/dto/QrOrderAvailabilityRequest.kt#L240-L263) | `validate` | 240-263 | A phone is required for an unregistered courier | DF-014-E007 |
| DS-188 | Backend | [`DEFAULT_PICKUP_DURATION_HOURS` QrOrderService.kt:95](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L95) | `DEFAULT_PICKUP_DURATION_HOURS` | 95 | Two-hour window when no end is sent | DF-014-E007 |
| DS-229 | Flutter | [`_onCheckAvailability` qr_code_generator_bloc.dart:618-740](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart#L618-L740) | `_onCheckAvailability` | 618-740 | Best-match for two hours with the user's ID | DF-014-E002 |
| DS-229 | Flutter | [`preselectedLockerId` qr_code_generator_bloc.dart:709-728](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart#L709-L728) | `preselectedLockerId` | 709-728 | The door is preselected from best-match | DF-014-E002 |
| DS-229 | Backend | [`findBestMatchLocker` LockerController.kt:64-111](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L64-L111) | `findBestMatchLocker` | 64-111 | The user ID comes from the request (DF-007-F001) | DF-014-E008 |
| DS-229 | Backend | [`findBestMatchLocker` AdminLockerServiceImpl.kt:71-145](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/AdminLockerServiceImpl.kt#L71-L145) | `findBestMatchLocker` | 71-145 | Status-based subscription resolution (DF-007-F006) | DF-014-E008 |
| DS-229 | Backend | [`checkAvailability` QrOrderController.kt:171-218](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L171-L218) | `checkAvailability` | 171-218 | The QR availability endpoint; not called by the app | DF-014-E006 |
| DS-229 | API | [`checkQrOrderAvailability` alababee_api.dart:998-999](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L998-L999) | `checkQrOrderAvailability` | 998-999 | Declared client method without a caller | DF-014-E005 |
| DS-229, DS-230 | Flutter | [`_showDisclaimerDialog` qr_code_generator_screen.dart:111-164](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L111-L164) | `_showDisclaimerDialog` | 111-164 | Non-dismissible dialog with *Decline* and *Continue* | DF-014-E001 |
| DS-229 | Flutter | [`kQrReservationDisclaimer` qr_code_generator_bloc.dart:87-93](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart#L87-L93) | `kQrReservationDisclaimer` | 87-93 | Client copy of the server disclaimer | DF-014-E002 |
| DS-230 | Flutter | [`_onAcceptDisclaimer` qr_code_generator_bloc.dart:762-767](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart#L762-L767) | `_onAcceptDisclaimer` | 762-767 | Acceptance triggers the booking | DF-014-E002 |
| DS-230 | Flutter | [`deliveryPersonId` qr_code_generator_bloc.dart:835-849](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart#L835-L849) | `deliveryPersonId` | 835-849 | Preselected door, no registered courier, disclaimer true | DF-014-E002 |
| DS-230 | Flutter | [`unlockOrderWithQrScreen` qr_code_generator_screen.dart:54-82](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart#L54-L82) | `unlockOrderWithQrScreen` | 54-82 | The QR view replaces the form | DF-014-E001 |
| DS-136, DS-230 | Backend | [`reserveLocker` QrOrderController.kt:283-376](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L283-L376) | `reserveLocker` | 283-376 | Bound to the session user; 400, 409 and 500 mapping | DF-014-E006 |
| DS-136 | Backend | [`requireAuthenticatedOwner` QrOrderController.kt:543-547](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L543-L547) | `requireAuthenticatedOwner` | 543-547 | Owner from the session | DF-014-E006 |
| DS-136 | Backend | [`accessCode` QrOrderController.kt:297-298](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L297-L298) | `accessCode` | 297-298 | The access code is written to the info log (DF-007-F002) | DF-014-E006 |
| DS-136 | Backend | [`disclaimerAccepted` QrOrderService.kt:112-116](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L112-L116) | `disclaimerAccepted` | 112-116 | Disclaimer required | DF-014-E007 |
| DS-136, DS-188 | Backend | [`ReceiveSelfDeliveryGuard` ReceiveSelfDeliveryGuard.kt:22-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/security/ReceiveSelfDeliveryGuard.kt#L22-L104) | `ReceiveSelfDeliveryGuard` | 22-104 | Refuses the owner's own ID or phone | DF-014-E007 |
| DS-136, DS-187 | Backend | [`shouldAutoAssignLocker` QrOrderService.kt:131-147](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L131-L147) | `shouldAutoAssignLocker` | 131-147 | A named door is taken as given | DF-014-E008 |
| DS-136, DS-187 | Backend | [`findById` QrOrderService.kt:152-157](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L152-L157) | `findById` | 152-157 | Only status AVAILABLE is checked | DF-014-E008 |
| DS-136 | Backend | [`validateReservation` QrOrderService.kt:170-178](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L170-L178) | `validateReservation` | 170-178 | Subscription looked up for the request's location | DF-014-E007 |
| DS-136, DS-188 | Backend | [`validateReservation` LockerSubscriptionValidator.kt:21-51](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerSubscriptionValidator.kt#L21-L51) | `validateReservation` | 21-51 | ACTIVE; start time inside the period; door budget | DF-014-E007 |
| DS-136 | Backend | [`findConflictingReservations` QrOrderService.kt:183-191](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L183-L191) | `findConflictingReservations` | 183-191 | Conflicts within the booked window only | DF-014-E007 |
| DS-136, DS-187 | Backend | [`findSuitableLockers` QrOrderService.kt:607-615](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L607-L615) | `findSuitableLockers` | 607-615 | Declared pipeline: this location only, assignable, eligible, free | DF-014-E008 |
| DS-136, DS-187 | Backend | [`isAssignableToSubscription` LockerEligibilitySupport.kt:53-54](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/domain/support/LockerEligibilitySupport.kt#L53-L54) | `isAssignableToSubscription` | 53-54 | Assignability rule, not applied to a named door | DF-014-E008 |
| DS-136, DS-187 | Backend | [`isAssignableToSubscription` PersonalLockerDoorControlService.kt:87-95](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L87-L95) | `isAssignableToSubscription` | 87-95 | Declared: a stranger who guesses a locker ID gets 403 | DF-014-E008 |
| DS-136 | Backend | [`getLockersByLocation` LockerController.kt:252-274](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L252-L274) | `getLockersByLocation` | 252-274 | AVAILABLE doors with IDs at any location | DF-014-E008 |
| DS-136 | Backend | [`createEnhancedReservation` QrOrderService.kt:1142-1192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1142-L1192) | `createEnhancedReservation` | 1142-1192 | Advisory lock, re-check, ACTIVE hold, access code, link value | DF-014-E007 |
| DS-136 | Backend | [`generateAccessCode` QrOrderService.kt:1422-1424](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1422-L1424) | `generateAccessCode` | 1422-1424 | Non-cryptographic six digits (DF-007-F002) | DF-014-E007 |
| DS-136 | Backend | [`persistLockerQrOrder` QrOrderService.kt:1379-1417](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1379-L1417) | `persistLockerQrOrder` | 1379-1417 | LOCKER_QR order: CONFIRMED, zero, wallet completed, access code copied | DF-014-E007 |
| DS-137, DS-139 | Backend | [`sendDeliveryNotification` QrOrderService.kt:1234-1293](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1234-L1293) | `sendDeliveryNotification` | 1234-1293 | SMS with the link for an unregistered courier; TODO for other branches | DF-014-E009 |
| DS-137 | Backend | [`buildSuccessMessage` QrOrderService.kt:1353-1374](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1353-L1374) | `buildSuccessMessage` | 1353-1374 | Owner message; the auto-assign wording of CF-010 | DF-014-E009 |
| DS-138 | Backend | [`generateQrCodeUrl` QrOrderService.kt:1208-1229](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1208-L1229) | `generateQrCodeUrl` | 1208-1229 | Base64 payload addressed to a hard-coded external host | DF-014-E009 |
| DS-139 | Backend | [`deliveryUnlockUrl` QrOrderService.kt:1202-1203](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1202-L1203) | `deliveryUnlockUrl` | 1202-1203 | Link from the configured base URL | DF-014-E009 |
| DS-139 | Backend | [`of` DeliveryUnlockLink.kt:28-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockLink.kt#L28-L34) | `of` | 28-34 | Path and query form of the courier link | DF-014-E009 |
| DS-137, DS-146 | External | [`sendSms` SmsService.kt:13](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/SmsService.kt#L13) | `sendSms` | 13 | Returns whether the SMS was sent | DF-014-E009 |
| DS-230, DS-231 | Flutter | [`_SecurityCodeCard` unlock_order_with_qr_screen.dart:38-133](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart#L38-L133) | `_SecurityCodeCard` | 38-133 | QR view layout | DF-014-E003 |
| DS-231 | Flutter | [`ReceiveOrderQrCard` unlock_order_with_qr_screen.dart:270-351](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart#L270-L351) | `ReceiveOrderQrCard` | 270-351 | QR and the server's English message | DF-014-E003 |
| DS-231 | Flutter | [`_AccessCodeCard` unlock_order_with_qr_screen.dart:401-470](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart#L401-L470) | `_AccessCodeCard` | 401-470 | Access code in full with *Copy* | DF-014-E003 |
| DS-231, DS-137 | Flutter | [`orderIdCandidates` unlock_order_with_qr_screen.dart:86-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart#L86-L98) | `orderIdCandidates` | 86-98 | Order ID, else the reservation ID | DF-014-E003 |
| DS-231 | Flutter | [`_load` unlock_order_with_qr_screen.dart:507-525](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart#L507-L525) | `_load` | 507-525 | The card stays hidden when no candidate resolves | DF-014-E003 |
| DS-137 | Flutter | [`_regenerate` unlock_order_with_qr_screen.dart:527-560](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart#L527-L560) | `_regenerate` | 527-560 | Regenerate dialog and call | DF-014-E003 |
| DS-137 | Flutter | [`df_regenerate_code_sub` en.json:758](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L758) | `df_regenerate_code_sub` | 758 | *The previous driver will no longer be able to use it.* | DF-014-E003 |
| DS-137 | Flutter | [`df_security_code` en.json:775-776](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L775-L776) | `df_security_code` | 775-776 | *One-Time Security Number*; share only with the authorized vendor | DF-014-E003 |
| DS-137 | Flutter | [`_shareText` locker_qr_share_sheet.dart:59-97](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/widgets/locker_qr_share_sheet.dart#L59-L97) | `_shareText` | 59-97 | Link, location, address, door, map pin, window, reference, access code | DF-014-E004 |
| DS-137, DS-138 | Flutter | [`pickupPassQr` locker_qr_share.dart:42-48](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locker_qr_share.dart#L42-L48) | `pickupPassQr` | 42-48 | Courier link if trusted, else the locker payload | DF-014-E004 |
| DS-138 | Flutter | [`trustedDeliveryUnlockUri` receive_delivery_link.dart:7-77](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/receive_delivery_link.dart#L7-L77) | `trustedDeliveryUnlockUri` | 7-77 | Only the app's configured origin; http or https | DF-014-E004 |
| DS-138 | Flutter | [`_openDeliveryUnlock` qr_scan_handler.dart:42-65](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/qr_scan_handler.dart#L42-L65) | `_openDeliveryUnlock` | 42-65 | The in-app scanner opens the link in a browser | DF-014-E004 |
| DS-139 | Flutter | [`share_qr_scan_hint_courier` en.json:2388](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2388) | `share_qr_scan_hint_courier` | 2388 | *We'll text a code to the delivery person's number.* | DF-014-E004 |
| DS-137 | Backend | [`securityCode` OrderDeliveryFlowControllers.kt:243-250](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L243-L250) | `securityCode` | 243-250 | Read the security code | DF-014-E013 |
| DS-137 | Backend | [`regenerateSecurityCode` OrderDeliveryFlowControllers.kt:252-259](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L252-L259) | `regenerateSecurityCode` | 252-259 | Regenerate the security code | DF-014-E013 |
| DS-137 | Backend | [`currentOrCreate` DeliverySecurityCodeService.kt:32-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/DeliverySecurityCodeService.kt#L32-L37) | `currentOrCreate` | 32-37 | Created on the first read | DF-014-E013 |
| DS-137 | Backend | [`regenerate` DeliverySecurityCodeService.kt:40-49](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/DeliverySecurityCodeService.kt#L40-L49) | `regenerate` | 40-49 | Cancels the previous code | DF-014-E013 |
| DS-140, DS-141 | Backend | [`consume` DeliverySecurityCodeService.kt:55-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/DeliverySecurityCodeService.kt#L55-L66) | `consume` | 55-66 | The only check-and-use method; no caller | DF-014-E013 |
| DS-137 | Backend | [`createFor` DeliverySecurityCodeService.kt:68-75](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/DeliverySecurityCodeService.kt#L68-L75) | `createFor` | 68-75 | Six digits from a secure generator | DF-014-E013 |
| — | Backend | [`REGENERATE_SECURITY_CODE` DeliveryAdminActionService.kt:154](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt#L154) | `REGENERATE_SECURITY_CODE` | 154 | Administrator regenerate action | DF-014-E013 |
| DS-137 | DB | [`DeliverySecurityCode` DeliveryFlowEntities.kt:424-450](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L424-L450) | `DeliverySecurityCode` | 424-450 | Declared for the courier web flow; four statuses | DF-014-E013 |
| DS-139, DS-140 | Backend | [`delivery-unlock` SecurityConfig.kt:171-172](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L171-L172) | `delivery-unlock` | 171-172 | The courier page and API need no session | DF-014-E006 |
| DS-140 | Backend | [`unlockPage` DeliveryUnlockPublicController.kt:55-58](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/web/DeliveryUnlockPublicController.kt#L55-L58) | `unlockPage` | 55-58 | Serves the HTML page | DF-014-E010 |
| DS-140 | Backend | [`renderUnlockPage` DeliveryUnlockService.kt:86-105](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L86-L105) | `renderUnlockPage` | 86-105 | Stage choice; writes nothing | DF-014-E010 |
| DS-140 to DS-148 | Backend | [`unlockPageHtml` DeliveryUnlockService.kt:365-559](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L365-L559) | `unlockPageHtml` | 365-559 | The whole courier page: three steps, *Finish*, done state | DF-014-E010 |
| DS-140 | Backend | [`DeliveryUnlockStage` DeliveryUnlockService.kt:36-45](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L36-L45) | `DeliveryUnlockStage` | 36-45 | VERIFY, FINISH, COMPLETED | DF-014-E010 |
| DS-145, DS-146 | Backend | [`init` DeliveryUnlockPublicController.kt:60-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/web/DeliveryUnlockPublicController.kt#L60-L91) | `init` | 60-91 | Always answers *Verification code sent by SMS* | DF-014-E010 |
| DS-146 | Backend | [`sendOtpForToken` DeliveryUnlockService.kt:107-129](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L107-L129) | `sendOtpForToken` | 107-129 | Eligibility, OTP, SMS; a failure is only logged | DF-014-E010 |
| DS-146 | Backend | [`DELIVERY_LOCKER_ACCESS` OtpService.kt:69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L69) | `DELIVERY_LOCKER_ACCESS` | 69 | OTP type for the courier | DF-014-E010 |
| DS-141, DS-146 | Backend | [`ConcurrentHashMap` OtpService.kt:102](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L102) | `ConcurrentHashMap` | 102 | Codes held in memory (IL-19) | DF-014-E010 |
| DS-146 | Backend | [`otpExpirySeconds` OtpService.kt:107-108](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L107-L108) | `otpExpirySeconds` | 107-108 | Default expiry of 90 seconds | DF-014-E010 |
| DS-146 | Backend | [`resendCooldownSeconds` OtpService.kt:120-128](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L120-L128) | `resendCooldownSeconds` | 120-128 | Five attempts, 90-second cooldown, six issues by default | DF-014-E010 |
| DS-141 | Backend | [`verify` DeliveryUnlockPublicController.kt:93-114](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/web/DeliveryUnlockPublicController.kt#L93-L114) | `verify` | 93-114 | 400 with the server message on failure | DF-014-E010 |
| DS-141 | Backend | [`verifyTokenAndOtp` DeliveryUnlockService.kt:131-159](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L131-L159) | `verifyTokenAndOtp` | 131-159 | Records the verification time; *Invalid or expired code* | DF-014-E010 |
| DS-146, DS-147 | Backend | [`isEligibleForOtp` DeliveryUnlockService.kt:327-333](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L327-L333) | `isEligibleForOtp` | 327-333 | Checks the end of the window, not the start | DF-014-E012 |
| DS-147 | Backend | [`LockerReservationAccessWindowPolicy` LockerReservationAccessWindowPolicy.kt:21-52](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerReservationAccessWindowPolicy.kt#L21-L52) | `LockerReservationAccessWindowPolicy` | 21-52 | Declared single window rule; not applied here | DF-014-E012 |
| DS-147 | Backend | [`buildEnhancedDeliveryInstructions` QrOrderService.kt:1298-1348](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1298-L1348) | `buildEnhancedDeliveryInstructions` | 1298-1348 | *The access code is only valid during the specified time window* | DF-014-E012 |
| DS-147 | Device | [`validateStrictCollectionGrant` LockerServiceClientImpl.kt:179-224](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L179-L224) | `validateStrictCollectionGrant` | 179-224 | Window policy applied to collection legs only | DF-014-E012 |
| DS-147 | Backend | [`openLockerForVerifiedToken` DeliveryUnlockService.kt:178-239](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L178-L239) | `openLockerForVerifiedToken` | 178-239 | Verified window, claim, board call, release on failure | DF-014-E011 |
| DS-147 | Backend | [`claimDeliveryUnlockOpen` DeliveryUnlockService.kt:201](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L201) | `claimDeliveryUnlockOpen` | 201 | Conditional claim before the board call | DF-014-E011 |
| DS-147 | Backend | [`verifiedWindowMinutes` DeliveryUnlockService.kt:73-74](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L73-L74) | `verifiedWindowMinutes` | 73-74 | 30 minutes by default | DF-014-E010 |
| DS-147, DS-148 | Backend | [`requireNotOpenedYet` DeliveryUnlockService.kt:313-320](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L313-L320) | `requireNotOpenedYet` | 313-320 | One open, then *Finish* only | DF-014-E010 |
| DS-147 | Device | [`openLocker` LockerServiceClientImpl.kt:87-127](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L87-L127) | `openLocker` | 87-127 | Board call; strict checks only for collection legs | DF-014-E011 |
| DS-147 | Device | [`refuseCustodyMismatch` LockerServiceClientImpl.kt:140-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L140-L176) | `refuseCustodyMismatch` | 140-176 | Refuses a deposit into an occupied compartment | DF-014-E011 |
| DS-147 | Backend | [`holdsParcelOfAnotherDelivery` LockerOccupancyService.kt:73-78](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/occupancy/LockerOccupancyService.kt#L73-L78) | `holdsParcelOfAnotherDelivery` | 73-78 | Any recorded contents block the door | DF-014-E011 |
| DS-147 | Device | [`useForLockerFlows` DeviceGatewayProperties.kt:16](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/hardware/devicegateway/DeviceGatewayProperties.kt#L16) | `useForLockerFlows` | 16 | Code default false; deployed value not read (DF-007-E025) | DF-014-E011 |
| DS-147, DS-148 | Backend | [`recordDeposit` DeliveryUnlockService.kt:283-311](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L283-L311) | `recordDeposit` | 283-311 | DELIVERED and push at the door opening | DF-014-E011 |
| DS-148, DS-189 | External | [`notifyOrderDeliveryFlowEvent` AppPushNotificationService.kt:743-761](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L743-L761) | `notifyOrderDeliveryFlowEvent` | 743-761 | Skipped when push is disabled | DF-014-E011 |
| DS-148, DS-189 | External | [`ORDER_DELIVERED` AppPushEventType.kt:98](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L98) | `ORDER_DELIVERED` | 98 | *Order delivered*, English, order detail route | DF-014-E011 |
| DS-148 | Backend | [`complete` DeliveryUnlockPublicController.kt:136-154](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/web/DeliveryUnlockPublicController.kt#L136-L154) | `complete` | 136-154 | *Finish* endpoint | DF-014-E010 |
| DS-148 | Backend | [`completeDelivery` DeliveryUnlockService.kt:247-269](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L247-L269) | `completeDelivery` | 247-269 | Needs the open; records completion; idempotent | DF-014-E010 |
| DS-148 | Backend | [`closedHtmlPage` DeliveryUnlockService.kt:342-363](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L342-L363) | `closedHtmlPage` | 342-363 | Closed and completed pages | DF-014-E010 |
| DS-189 | Flutter | [`canHardwarePickup` upcoming_order_tile.dart:200-210](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/widget/upcoming_order_tile.dart#L200-L210) | `canHardwarePickup` | 200-210 | Collect button only for DELIVERED | DF-014-E005 |
| DS-189 | Flutter | [`_collectFromLocker` upcoming_order_tile.dart:103-125](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/widget/upcoming_order_tile.dart#L103-L125) | `_collectFromLocker` | 103-125 | Confirmation, then open | DF-014-E005 |
| DS-189 | Flutter | [`openOrderPickupLocker` order_pickup_locker.dart:15-53](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/order_pickup_locker.dart#L15-L53) | `openOrderPickupLocker` | 15-53 | Order-scoped collection call | DF-014-E005 |
| DS-189 | Flutter | [`openCustomerOrderDetail` customer_order_flow.dart:125-186](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/customer_order_flow.dart#L125-L186) | `openCustomerOrderDetail` | 125-186 | A LOCKER_QR order reopens the QR view | DF-014-E005 |
| DS-189 | Flutter | [`submitCustomerPickupCancel` customer_order_flow.dart:266-317](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/customer_order_flow.dart#L266-L317) | `submitCustomerPickupCancel` | 266-317 | The app cancels with the user ID as a parameter | DF-014-E005 |
| DS-189 | API | [`cancelUserLockerReservation` alababee_api.dart:1017-1021](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1017-L1021) | `cancelUserLockerReservation` | 1017-1021 | `PUT .../cancel?userId=` | DF-014-E005 |
| DS-189 | API | [`openOrderLockerForCollection` alababee_api.dart:1035-1038](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1035-L1038) | `openOrderLockerForCollection` | 1035-1038 | Collection endpoint | DF-014-E005 |
| DS-189 | Backend | [`openLockerForCollection` OrderController.kt:144-155](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L144-L155) | `openLockerForCollection` | 144-155 | Caller from the session | DF-014-E015 |
| DS-189 | Backend | [`requireCollectableHold` OrderLockerPickupService.kt:123-159](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/OrderLockerPickupService.kt#L123-L159) | `requireCollectableHold` | 123-159 | 403 unless the hold is the caller's | DF-014-E015 |
| DS-189 | Backend | [`recordCollection` OrderLockerPickupService.kt:166-186](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/OrderLockerPickupService.kt#L166-L186) | `recordCollection` | 166-186 | Completes the hold; order COMPLETED | DF-014-E015 |
| DS-189 | Backend | [`evaluate` LockerCollectionRules.kt:54-126](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/LockerCollectionRules.kt#L54-L126) | `evaluate` | 54-126 | DELIVERED, ACTIVE, deadline; PICKUP_ACCESS_CLOSED | DF-014-E015 |
| DS-189 | Backend | [`collectionDeadline` LockerCollectionRules.kt:133-140](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/LockerCollectionRules.kt#L133-L140) | `collectionDeadline` | 133-140 | Later of window end and delivery, plus grace | DF-014-E015 |
| DS-189 | Backend | [`EXPIRED` LockerReservationExpiryJob.kt:31-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerReservationExpiryJob.kt#L31-L66) | `EXPIRED` | 31-66 | Expires holds every 15 minutes; the order is untouched | DF-014-E015 |
| DS-189, DS-140 | Backend | [`deleteReservation` LockerController.kt:200-227](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L200-L227) | `deleteReservation` | 200-227 | Cancels by ID with no identity | DF-014-E014 |
| DS-189 | Backend | [`cancelReservation` LockerService.kt:413-432](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L413-L432) | `cancelReservation` | 413-432 | No owner check; no order or contents update | DF-014-E014 |
| DS-189 | Backend | [`cancelReservation` LockerController.kt:353-379](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L353-L379) | `cancelReservation` | 353-379 | User ID from the request | DF-014-E014 |
| DS-189 | Backend | [`cancelReservation` LockerService.kt:861-884](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L861-L884) | `cancelReservation` | 861-884 | Compares the hold with the request's user ID | DF-014-E014 |
| DS-189 | Backend | [`getUserReservations` LockerController.kt:300-325](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L300-L325) | `getUserReservations` | 300-325 | Any user's reservations by path ID | DF-014-E014 |
| DS-189 | Backend | [`accessCode` LockerDto.kt:344-356](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/dto/LockerDto.kt#L344-L356) | `accessCode` | 344-356 | Reservation reads include the access code | DF-014-E014 |
| — | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | Guest sessions get 401 | DF-014-E006 |
| — | Backend | [`getDeliveryMen` QrOrderController.kt:97-119](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L97-L119) | `getDeliveryMen` | 97-119 | Every active driver's ID, name and phone | DF-014-E016 |
| — | Backend | [`findActiveDrivers` ConnectRepo.kt:34-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/connect/persistence/repo/ConnectRepo.kt#L34-L44) | `findActiveDrivers` | 34-44 | All drivers with `isActive` true, no filter | DF-014-E016 |
| — | API | [`getQrDeliveryMen` alababee_api.dart:990-991](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L990-L991) | `getQrDeliveryMen` | 990-991 | Declared; no caller in the app | DF-014-E016 |
| — | Backend | [`getAvailabilitySummary` QrOrderController.kt:520-541](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L520-L541) | `getAvailabilitySummary` | 520-541 | Fixed counts; takes a user ID; unused by the app | DF-014-E006 |
| DS-136 | DB | [`delivery_access_token` V43__locker_reservations_delivery_access_token.sql, lines 1-8](../../local/source/3lababee-new/src/main/resources/db/migration/V43__locker_reservations_delivery_access_token.sql#L1-L8) | `delivery_access_token` | 1-8 | Link column with a unique index | DF-014-E017 |
| DS-141 | DB | [`delivery_unlock_verified_at` V45__delivery_unlock_verified_at.sql:1-2](../../local/source/3lababee-new/src/main/resources/db/migration/V45__delivery_unlock_verified_at.sql#L1-L2) | `delivery_unlock_verified_at` | 1-2 | Verification time | DF-014-E017 |
| DS-147, DS-148 | DB | [`delivery_unlock_opened_at` V136__delivery_unlock_single_open.sql:15-17](../../local/source/3lababee-new/src/main/resources/db/migration/V136__delivery_unlock_single_open.sql#L15-L17) | `delivery_unlock_opened_at` | 15-17 | Open and completion times | DF-014-E017 |
| DS-137 | DB | [`delivery_security_codes` V97__captain_execution_phase2.sql:34-48](../../local/source/3lababee-new/src/main/resources/db/migration/V97__captain_execution_phase2.sql#L34-L48) | `delivery_security_codes` | 34-48 | Security code table; one active code per order | DF-014-E017 |
| DS-147 | DB | [`locker_door_openings` V138__locker_door_openings.sql:35](../../local/source/3lababee-new/src/main/resources/db/migration/V138__locker_door_openings.sql#L35) | `locker_door_openings` | 35 | Door-opening records | DF-014-E017 |
| DS-136 | DB | [`LockerReservation` UserSubscription.kt:75](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/userSubscriptions/UserSubscription.kt#L75) | `LockerReservation` | 75 | Entity of `locker_reservations`, a table outside Flyway (SYS-F003) | DF-014-E017 |
| DS-136 | DB | [`lockerAccessCode` OrdersEntity.kt:59](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L59) | `lockerAccessCode` | 59 | The order stores the access code | DF-014-E017 |
| All | CMS | Searched cms `src`: no page, service or route for `delivery-unlock`, `qr-orders`, `LOCKER_QR`, `security-code` or `deliveryAccessToken`. Confirms the recorded search; cited as SYS-F004 | — | — | Recorded search, re-run | DF-014-E018 |
| DS-189 | CMS | [`adminLocationsBasePath` locker-operations.service.ts:138](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/locker-operations.service.ts#L138) | `adminLocationsBasePath` | 138 | Operators load active reservations per location | DF-014-E018 |
| DS-189 | CMS | [`accessCode` LockerDetailOverview.tsx:269-271](../../local/source/3lababee-cms-portal-only/src/presentation/components/lockers/LockerDetailOverview.tsx#L269-L271) | `accessCode` | 269-271 | The reservation's access code is shown to operators | DF-014-E018 |
| — | Flutter | [`ScheduleOrderDispatchScreen` schedule_order_dispatch_screen.dart:34](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L34) | `ScheduleOrderDispatchScreen` | 34 | Dispatch wizard (DF-015) holding the linked dispatch screens | DF-014-E021 |
| — | Flutter | [`ScheduleDispatchDepositScreen` schedule_dispatch_deposit_screen.dart:18](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L18) | `ScheduleDispatchDepositScreen` | 18 | Dispatch deposit screen (DF-015) | DF-014-E021 |
| — | Flutter | [`no_upcoming_orders_title` locker_dashboard_screen.dart:1077-1087](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L1077-L1087) | `no_upcoming_orders_title` | 1077-1087 | Generic empty state (UI-254) | DF-014-E001 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 No active subscription at the chosen location | DS-187 | Permission | Source-derived | Refused before booking with a clear message | The form offers owned and shared locations and shows *You need an active locker subscription...*. The server answers 409 *No active subscription found at this location* | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E007 | — |
| NS-2 Subscription past its end date | DS-229, DS-136 | State | Source-derived | Refused at availability | Best-match uses the status-only resolver and may offer a door (DF-007-F006). Reserve refuses it as outside the subscription period (409), and the app shows the message on the form | Partially Collected | DF-014-E002, DF-014-E007, DF-014-E008 | — |
| NS-3 Owner enters their own phone number | DS-188 | Validation | Source-derived | Refused | 409 with the self-delivery code before any hold, link or SMS. The app restores the form with the refusal | Partially Collected | DF-014-E002, DF-014-E007 | — |
| NS-4 Malformed phone number | DS-188 | Validation | Source-derived | Field error | App-side error key. The server pattern gives 400 | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E007 | — |
| NS-5 Disclaimer declined | DS-229 | Validation | Source-derived | No booking | *Decline* closes the dialog without a request. The server refuses a request without acceptance | Partially Collected | DF-014-E001, DF-014-E007 | — |
| NS-6 Two bookings race for the same door | DS-230 | Concurrency | Source-derived | One booking; the other told clearly | An advisory lock and a re-check make one insert win. The loser's exception reaches the generic branch and gets 500 *Failed to create reservation*, not the 409 of the first check | Partially Collected | DF-014-E006, DF-014-E007 | — |
| NS-7 Crafted door ID at another site, or another subscriber's door | DS-136 | Permission | Source-derived | Refused | Accepted if the door is AVAILABLE and free | Verified | DF-014-E008 | DF-014-F001 |
| NS-8 SMS fails at booking | DS-137 | External | Source-derived | Owner told; can share manually | The booking succeeds with `notificationSent` false. Whether the app shows this was not traced. *Share* carries the link | Partially Collected | DF-014-E003, DF-014-E009 | — |
| NS-9 Courier requests a code and the SMS fails | DS-146 | External | Source-derived | Courier told that sending failed | The page says the code was sent | Verified | DF-014-E009, DF-014-E010 | DF-014-F008 |
| NS-10 Wrong SMS code; repeated wrong codes | DS-141 | Validation | Source-derived | Retry message, then lock-out | *Invalid or expired code*; after the configured attempts (five by default), a too-many-attempts message | Partially Collected | DF-014-E010 | — |
| NS-11 Code expired, or resend within the cooldown | DS-146 | Timeout | Source-derived | Clear message and a resend countdown | Expiry is 90 seconds by default. A resend within the 90-second cooldown is refused with a message. There is no countdown on the page (DR-173) | Partially Collected | DF-014-E010 | — |
| NS-12 Server restart or a second instance between send and verify | DS-141 | Availability | Source-derived | The code stays valid | Codes are held in memory (IL-19). After a restart or on another instance the answer is *Invalid or expired code*, and the courier must request again | Partially Collected | DF-014-E010 | — |
| NS-13 Verified, but *Open locker* tapped after 30 minutes | DS-147 | Timeout | Source-derived | Re-verify | *Verification expired...* (30 minutes by default; configuration not read) | Partially Collected | DF-014-E010, DF-014-E011 | — |
| NS-14 Double tap on *Open locker*, or reopening the link after the open | DS-147 | Concurrency | Source-derived | One open | A conditional claim is taken before the board call. A second attempt gets 409 with stage FINISH, and the page opens at *Finish* | Partially Collected | DF-014-E010, DF-014-E011 | — |
| NS-15 Board refuses or does not answer | DS-147 | Hardware | Source-derived | No state change; retry possible | The claim is released and a message shown. The device path depends on configuration not read (DF-007-E025) | Partially Collected | DF-014-E011 | — |
| NS-16 Door already holds another delivery's parcel | DS-147 | Hardware | Source-derived | Refused | LOCKER_COMPARTMENT_OCCUPIED | Partially Collected | DF-014-E011 | — |
| NS-17 Courier opens before the booked window | DS-147 | Permission | Source-derived | Refused until the window opens | Allowed | Verified | DF-014-E012 | DF-014-F004 |
| NS-18 Link used after the window or after *Finish* | DS-140 | State | Source-derived | Closed message | After the window end: *This link is invalid or no longer active.* After *Finish*: the completed page | Partially Collected | DF-014-E010 | — |
| NS-19 Courier opens and leaves without depositing | DS-148 | State | Source-derived | Not marked delivered; operations alerted | The order is already DELIVERED and the owner notified | Verified | DF-014-E011 | DF-014-F006 |
| NS-20 Owner regenerates the security code to replace the courier | DS-137 | Permission | Source-derived | The old courier is refused | The old courier can still open the door once | Verified | DF-014-E013 | DF-014-F003 |
| NS-21 Another account cancels the booking | DS-189 | Permission | Source-derived | Refused | Cancelled. Before the deposit the link stops working; after it, collection is refused | Verified | DF-014-E014, DF-014-E015 | DF-014-F002 |
| NS-22 Courier never comes | DS-189 | State | Source-derived | Booking closes; owner told | The hold expires after the window end plus the grace (15-minute job). The job does not touch the LOCKER_QR order, which stays CONFIRMED. Other order jobs were not traced (DF-007-F004 covers expiry clean-up) | Partially Collected | DF-014-E015 | — |
| NS-23 Owner never collects | DS-189 | State | Source-derived | Defined handling and an operator tool | After the later of the window end and the delivery, plus the grace: PICKUP_WINDOW_EXPIRED, *Please contact support*. The hold becomes EXPIRED while the door stays recorded as occupied. No CMS view (SYS-F004) | Partially Collected | DF-014-E015, DF-014-E018 | — |
| NS-24 Registered or auto-assign branch through a direct call | DS-136 | Contract | Source-derived | Courier informed, or request refused | REGISTERED: no link, the notification is a TODO, and `notificationSent` is true. Auto-assignment cannot be requested (inert field) | Partially Collected | DF-014-E007, DF-014-E009 | — |
| NS-25 Driver list requested by a guest or a regular account | — | Permission | Source-derived | Refused | A guest gets 401. Any registered account gets every driver's name and phone | Verified | DF-014-E016 | DF-014-F005 |
| NS-26 Owner's app offline during booking | DS-230 | Offline | Source-derived | Message; form kept | The bloc restores the form with an error message. Not observed | Partially Collected | DF-014-E002 | — |
| NS-27 Arabic-speaking courier; screen reader on the courier page | DS-140 | Accessibility | Source-derived | Readable in the courier's language | The page declares `lang="en"` and is English only, as are both SMS messages. Accessibility was not exercised | Partially Collected | DF-014-E010, DF-014-E019 | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-014-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart:903-915, 1077-1087`; `lib/presentation/screens/lockers_flow/qr_code_generator/qr_code_generator_screen.dart:51-164, 431-466`; `assets/translations/en.json:1209-1212, 1779, 2182, 2187, 2195` | 2026-12-24 | Yes | DS-187, DS-188, DS-136, DS-229, DS-230, DS-137, DS-189, UI-148, UI-249, UI-255, UI-254, DR-119, DR-174, DR-175 |
| DF-014-E002 | Source citation | Flutter | mobile: `lib/presentation/screens/lockers_flow/qr_code_generator/bloc/qr_code_generator_bloc.dart:87-93, 440-487, 515-571, 618-740, 762-948` | 2026-12-24 | Yes | DS-187, DS-188, DS-136, DS-229, DS-230, UI-249, DR-174, DR-175, DF-014-F001 |
| DF-014-E003 | Source citation | Flutter | mobile: `lib/presentation/screens/lockers_flow/unlock_order_with_qr/unlock_order_with_qr_screen.dart:38-133, 270-351, 401-680, 903-1160`; `assets/translations/en.json:24, 757-758, 775-776, 1852, 2196, 2260` | 2026-12-24 | Yes | DS-230, DS-231, DS-137, DS-138, UI-115, UI-116, UI-256, UI-257, DR-107, DR-108, DR-109, DR-176, AC-1, DF-014-F003 |
| DF-014-E004 | Source citation | Flutter | mobile: `lib/presentation/screens/lockers_flow/unlock_order_with_qr/widgets/locker_qr_share_sheet.dart:59-97`; `lib/utils/locker_qr_share.dart:42-48`; `lib/utils/receive_delivery_link.dart:7-77`; `lib/utils/qr_scan_handler.dart:42-65`; `assets/translations/en.json:559, 2379, 2387-2388` | 2026-12-24 | Yes | DS-137, DS-138, DS-139, DS-140, DS-144, UI-115, UI-117, UI-118, DR-107, DR-110, DR-115, DR-176, AC-1, DF-014-F007 |
| DF-014-E005 | Source citation | Flutter | mobile: `lib/utils/customer_order_flow.dart:125-336`; `lib/utils/order_pickup_locker.dart:15-53`; `lib/presentation/screens/lockers_flow/locker_dashboard/widget/upcoming_order_tile.dart:103-125, 195-210`; `lib/data/api_services/alababee_api.dart:981-1038` | 2026-12-24 | Yes | DS-229, DS-189, DF-014-F002, DF-014-F006 |
| DF-014-E006 | Source citation | Backend | backend: `main/order/recieveOrder/QrOrderController.kt:54-95, 171-218, 283-376, 430-503, 520-547`; `main/config/SecurityConfig.kt:171-172`; `main/config/CurrentUserIdArgumentResolver.kt:28-37` | 2026-12-24 | Yes | DS-187, DS-136, DS-229, DS-139, DR-119 |
| DF-014-E007 | Source citation | Backend | backend: `main/order/recieveOrder/service/QrOrderService.kt:95-317, 943-1013, 1142-1192, 1298-1424`; `main/order/recieveOrder/dto/QrOrderAvailabilityRequest.kt:131-300`; `main/locker/service/LockerSubscriptionValidator.kt:21-51`; `main/order/recieveOrder/security/ReceiveSelfDeliveryGuard.kt:22-104` | 2026-12-24 | Yes | DS-187, DS-188, DS-136, DS-229, DS-230, UI-255, DR-107, DR-119, DR-174, DR-175 |
| DF-014-E008 | Source citation | Backend | backend: `main/order/recieveOrder/service/QrOrderService.kt:131-191, 511-712`; `main/locker/domain/support/LockerEligibilitySupport.kt:40-74`; `main/locker/access/PersonalLockerDoorControlService.kt:84-124, 265-332`; `main/shops/controller/other/LockerController.kt:64-111, 252-274`; `main/locker/service/AdminLockerServiceImpl.kt:71-145` | 2026-12-24 | Yes | DS-187, DS-136, DS-229, DR-174, DF-014-F001 |
| DF-014-E009 | Source citation | Backend, External | backend: `main/order/recieveOrder/service/QrOrderService.kt:84-86, 1094-1102, 1202-1293, 1353-1374`; `main/order/recieveOrder/service/DeliveryUnlockLink.kt:19-34`; `main/auth/service/SmsService.kt:13` | 2026-12-24 | Yes | DS-136, DS-137, DS-138, DS-139, UI-118, DR-110, DR-112, DR-190, DF-014-F007, DF-014-F008 |
| DF-014-E010 | Source citation | Backend | backend: `main/order/recieveOrder/web/DeliveryUnlockPublicController.kt:49-176`; `main/order/recieveOrder/service/DeliveryUnlockService.kt:36-159, 247-269, 313-559`; `main/auth/verficationService/OtpService.kt:69-138` | 2026-12-24 | Yes | DS-139 to DS-148, UI-118 to UI-127, DR-112 to DR-118, DR-125, DR-172, DR-173, DR-188, DR-190, AC-2, AC-3, AC-4, DF-014-F002, DF-014-F003, DF-014-F004, DF-014-F006, DF-014-F007, DF-014-F008 |
| DF-014-E011 | Source citation | Backend, Device, External | backend: `main/order/recieveOrder/service/DeliveryUnlockService.kt:161-311`; `main/order/client/LockerServiceClientImpl.kt:87-176`; `main/locker/occupancy/LockerOccupancyService.kt:73-78`; `main/order/client/hardware/devicegateway/DeviceGatewayProperties.kt:16`; `main/notifications/AppPushNotificationService.kt:743-761`; `main/notifications/AppPushEventType.kt:98` | 2026-12-24 | Yes | DS-147, DS-148, DS-189, UI-126, UI-127, DR-111, DR-117, DR-118, DR-176, DR-188, AC-3, AC-4, DF-014-F001, DF-014-F004, DF-014-F006 |
| DF-014-E012 | Source citation | Backend, Device | backend: `main/order/recieveOrder/service/DeliveryUnlockService.kt:327-333`; `main/locker/access/LockerReservationAccessWindowPolicy.kt:21-52`; `main/order/recieveOrder/service/QrOrderService.kt:1298-1348`; `main/order/client/LockerServiceClientImpl.kt:179-224` | 2026-12-24 | Yes | DS-188, DS-146, DS-147, UI-125, DR-116, DF-014-F004 |
| DF-014-E013 | Source citation and search | Backend | backend: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:243-259`; `main/order/deliveryflow/service/DeliverySecurityCodeService.kt:18-83`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:424-450`; `main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt:154`. Search of backend `main/` and `connect/`: `consume(` on the security code service has no caller; `DeliverySecurityCodeService` is used only by the controller and the administrator regenerate action; `SecurityCodeStatus.EXPIRED` is set nowhere and `SecurityCodeStatus.USED` only in `consume`; `deliveryAccessToken` is assigned only in `QrOrderService.createEnhancedReservation`; no route changes a QR reservation's courier phone | 2026-12-24 | Yes | DS-231, DS-137, DS-140, DS-141, UI-116, UI-119, UI-257, DR-108, DR-109, DR-113, DR-170, DR-171, AC-3, DF-014-F003 |
| DF-014-E014 | Source citation | Backend | backend: `main/shops/controller/other/LockerController.kt:200-227, 276-379, 415-443`; `main/locker/service/LockerService.kt:413-432, 785-813, 861-919`; `main/locker/dto/LockerDto.kt:344-390` | 2026-12-24 | Yes | DS-189, DF-014-F002 |
| DF-014-E015 | Source citation | Backend | backend: `main/order/controller/OrderController.kt:144-155`; `main/order/pickup/OrderLockerPickupService.kt:62-186`; `main/order/pickup/LockerCollectionRules.kt:42-140`; `main/locker/service/LockerReservationExpiryJob.kt:20-66` | 2026-12-24 | Yes | DS-189, DF-014-F002 |
| DF-014-E016 | Source citation and search | Backend, Flutter | backend: `main/order/recieveOrder/QrOrderController.kt:97-119`; `connect/persistence/repo/ConnectRepo.kt:34-44`; mobile: `lib/data/api_services/alababee_api.dart:990-991`. Search: `getQrDeliveryMen` has no caller in mobile `lib` outside the API client | 2026-12-24 | Yes | DF-014-F005 |
| DF-014-E017 | Source citation | DB, Backend | resources: `db/migration/V43__locker_reservations_delivery_access_token.sql:1-8`, `db/migration/V45__delivery_unlock_verified_at.sql:1-2`, `db/migration/V136__delivery_unlock_single_open.sql:1-20`, `db/migration/V97__captain_execution_phase2.sql:34-48`, `db/migration/V138__locker_door_openings.sql:35`; backend: `main/locker/userSubscriptions/UserSubscription.kt:75, 172-191`; `main/order/domain/OrdersEntity.kt:59` | 2026-12-24 | Yes | DS-136, DS-141, DS-147, DS-148, DR-171 |
| DF-014-E018 | Recorded CMS search (re-run) | CMS | `review_matrix.csv` rows DF-014, layer `cms`. Re-run on cms `src`, case-insensitive: `delivery-unlock`, `qr-orders`, `LOCKER_QR`, `security-code`, `deliveryAccessToken`: no hit. Reservation hits: `src/infrastructure/services/locker-operations.service.ts:138` (active reservations per location) and `src/presentation/components/lockers/LockerDetailOverview.tsx:269-271` (access code shown) | 2026-12-24 | Yes | DS-189, SYS-F004 |
| DF-014-E019 | Search record (courier page content) | Backend, Flutter | The whole courier page, backend `main/order/recieveOrder/service/DeliveryUnlockService.kt:342-559`, was read. Terms searched in it: `img`, `logo`, `lang=`, `viewport`, `address`, `map`, `navigat`, `driver`, `name=`, `order`, `location`, `timer`, `countdown`, `resend`, `brand`. Hits: `lang="en"`, a viewport declaration and a stage map in the script only. The SMS template (`QrOrderService.kt:1252-1268`) carries the link only. The mobile app hosts no courier screen: its scanner opens the link in a browser (`lib/utils/qr_scan_handler.dart:42-65`). Confirms the matrix row DF-014 screen *missing* (UI-121 to UI-123) | 2026-12-24 | Yes | DS-142 to DS-145, UI-121 to UI-123, DR-112, DR-114, DR-115, DR-173, AC-2, NS-27, DF-014-F007 |
| DF-014-E020 | Search record (scan event) | Backend, Flutter | Terms `READY_FOR_DELIVERY`, `ready for delivery`, `scanned` in backend `main/order/recieveOrder/`: no hit. `renderUnlockPage` (`DeliveryUnlockService.kt:86-105`) writes nothing; the order status changes only in `recordDeposit` (`DeliveryUnlockService.kt:283-311`). The QR is a browser link (`lib/utils/qr_scan_handler.dart:42-65`); no scan call reaches the server | 2026-12-24 | Yes | DS-138, UI-117, DR-111 |
| DF-014-E021 | Source citation and handoff reference | Flutter | mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:34, 2390`; `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart:18`. Handoff `local/handoff/SCREEN_INDEX.md`: UI-185, UI-186, UI-258, UI-132, UI-259, UI-133, UI-134 and UI-260 list DF-015 among their flows; the mapped steps are DF-015 steps (DS-232 to DS-238) | 2026-12-24 | Yes | UI-185, UI-186, UI-258, UI-132, UI-259, UI-133, UI-134, UI-260, DR-125 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and its baseline log, and is cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-004 | DS-136, DS-137, DS-139 to DS-141, DS-146, DS-231 (the courier's credentials, regeneration, replacing a courier); UI-115, UI-116, UI-119, UI-120, UI-256, UI-257; DR-107 to DR-109, DR-113, DR-116, DR-170 to DR-173 | The flow's blocking decision. These items stay *Notes only* until it is decided. The DF-014 context (access code, courier link, SMS code, security code) is proposed as an addition to the record drafted in DF-012. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-004) | Drafted |
| Q-005 | DS-187, DS-136, DS-147, DS-148, DS-189; UI-126, UI-134; DR-114, DR-117, DR-119, DR-125, DR-174 (who may reserve and open which doors; deposit and collection proof) | DS-147, DS-148, DS-189, DR-117 and DR-125 stay *Notes only*. DS-187, DR-119 and DR-174 are proposed for approval because the owner's own booking is not in question. Implementation evidence for the record: DF-014-F001, F002, F004 and F006. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-005) | Drafted |
| Q-020 | DS-138 to DS-148; UI-117 to UI-127; DR-111, DR-112, DR-114 to DR-118, DR-173, DR-176, DR-188 (courier sequence, states and failures, completion notice) | The courier sequence stays *Notes only*. The record should settle which designed steps are kept and when the owner is told. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-020) | Drafted |
| CF-010 | DS-137 to DS-141, DS-231; UI-115, UI-116, UI-118, UI-119, UI-148, UI-256, UI-257; DR-107, DR-110, DR-113, DR-172, DR-190 (who supplies the courier's code; *Access code* against *One-Time Security Number*; auto-assign wording) | Code labels, the help copy and the courier's entry stay *Notes only*. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-010) | Drafted |
| CF-015 | DS-148; UI-127; DR-118, DR-176, DR-188 (*Delivery Completed!* drawn as a screen, while the note says it must not be one) | DS-148, UI-127 and the notification rules stay *Notes only*. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-015) | Drafted |

## 12. Findings

### DF-014-F001 · The reserve endpoint books any door the caller names, including doors at other locations and doors dedicated to other subscribers

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-014 · DS-187, DS-136 · UI-249 · DR-174, DR-119 |
| Affected actor | The acting locker owner; other subscribers whose doors are taken; location operators |
| Preconditions | The caller holds a session and an ACTIVE subscription at some location (the `locationId` sent). The caller knows another door's ID, which `GET /api/v1/lockers/locations/{locationId}/lockers` lists for any location. |
| Reproduction steps | Not reproducible at runtime: no backend, no test accounts and no approved test locker, and no door may be operated. Source-derived path: send `POST /api/v1/qr-orders/reserve` with the caller's own `locationId` and a `lockerId` from another location, or a door dedicated to another subscription, whose status is AVAILABLE and which has no overlapping hold. The server creates an ACTIVE hold on that door, a courier link and an SMS. The courier can then open that door once. |
| Expected behaviour | Implemented (declared in the code): the availability pipeline offers "active rows at **this** locationId only (never other sites)" that are assignable to the subscription, physically eligible and free ([`findSuitableLockers` QrOrderService.kt:607-615](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L607-L615)). Door control declares that "a stranger who guesses a locker id" gets 403 ([`isAssignableToSubscription` PersonalLockerDoorControlService.kt:87-95](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L87-L95)). Designed: the owner books a door in their own smart locker (DR-119, DR-174). Proposed (security baseline): the server re-checks every client-chosen resource against the caller's entitlement. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: when `lockerId` is present the service takes it as given ([`shouldAutoAssignLocker` QrOrderService.kt:131-147](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L131-L147)). It checks only that the door exists and is AVAILABLE ([`findById` QrOrderService.kt:152-157](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L152-L157)). The subscription is looked up for the request's location, not the door's (DF-014-E007). Location match, assignability, active flag, maintenance state, size and recorded contents are applied only in the auto-assign and best-match searches (DF-014-E008). The app always sends the best-match door, so normal use is unaffected (DF-014-E002). |
| Evidence IDs | DF-014-E002, DF-014-E007, DF-014-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The manual-door branch of the reserve service trusts the client's door choice and does not re-run the eligibility rule that the searches apply. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Another subscriber's dedicated door, or a pool door at a site the caller does not subscribe to, can be held and opened for the caller's courier. While the hold lasts, the rightful subscriber's door control refuses the door (active reservation, then occupied). |
| Business impact | Physical-access domain: a door opens for a party with no entitlement to it. Rated High rather than Critical because preventive controls stop harm before goods are affected. The door must be AVAILABLE with no overlapping hold, and the custody check refuses a deposit into a compartment holding another delivery's recorded parcel (DF-014-E011). The attack needs a crafted call by an authenticated subscriber. Never below High under D02. Capacity at other sites can be used without a subscription there. |
| Operational impact | Operators must find and clear foreign holds without a CMS view of receive bookings (SYS-F004). |
| Recommendation type | Correct |
| Recommended correction | In the manual branch, refuse a door that is not at the request's location, not assignable to the resolved subscription, inactive, in maintenance, too small or recorded as occupied, reusing `LockerEligibilitySupport` and the occupancy service. Alternatively, drop `lockerId` from the request and always auto-assign. |
| Alternatives | Re-run `findSuitableLockers` for the requested window and accept the named door only if it is in the result. |
| Acceptance criteria | A booking naming a door at another location, or a door dedicated to another subscription, is refused with a stable error. The app's normal path still books the best-match door. |
| Retest requirements | On the non-production backend, with fictional owners at two locations and a locker simulator: book the owner's best-match door (accepted). Through direct calls, book another location's door and another subscriber's dedicated door (both refused). |
| Shared reference | SYS-F013 |
| Status | Draft |

### DF-014-F002 · Any signed-in caller can cancel a receive booking, before or after the parcel is deposited

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-014 · DS-136, DS-140, DS-189 · UI-257 · DR-176 |
| Affected actor | Locker owner; external courier; any signed-in account, including a guest session (SYS-F012) |
| Preconditions | The caller holds any session and knows the reservation ID. `GET /api/v1/lockers/users/{userId}/reservations` returns it, with the access code, for any user ID (SYS-F013 census). |
| Reproduction steps | Not reproducible at runtime. Source-derived path: `DELETE /api/v1/lockers/reservations/{reservationId}` with any session sets an ACTIVE hold to CANCELLED. `PUT /api/v1/lockers/reservations/{reservationId}/cancel?userId=` does the same when the caller passes the owner's user ID. |
| Expected behaviour | Proposed (security baseline): only the booking's owner, or an operator, can cancel it, with identity taken from the session. Implemented (declared in the code): completing a reservation is bound to the session user ([`completeReservation` LockerController.kt:327-351](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L327-L351)), and collection is refused unless the hold belongs to the caller (DF-014-E015). No design statement covers cancelling a receive booking. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `deleteReservation` passes only the ID ([`deleteReservation` LockerController.kt:200-227](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L200-L227)). The service checks only that the hold is ACTIVE, with no owner check and no order or contents update ([`cancelReservation` LockerService.kt:413-432](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L413-L432)). The `PUT .../cancel` route compares the hold with the `userId` parameter ([`cancelReservation` LockerController.kt:353-379](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L353-L379)); the app uses this route (DF-014-E005). Before the deposit, the courier page answers *This link is invalid or no longer active*. After the deposit, the order is DELIVERED but collection is refused with PICKUP_ACCESS_CLOSED and the owner is told to contact support (DF-014-E015). The compartment stays recorded as occupied. |
| Evidence IDs | DF-014-E005, DF-014-E010, DF-014-E014, DF-014-E015 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | SYS-F013: the reservation cancel routes take no identity, or one supplied by the client. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The owner's delivery fails, or the owner cannot open the door to a parcel that is inside. |
| Business impact | Physical-access domain: the door fails to open for the right party. Goods are not exposed, since the door does not open for the attacker, but every occurrence after a deposit needs support or operator intervention (High (c)). If repairing a hold cancelled after a deposit needs engineering, Critical (d) applies, in line with DF-007-F003. Never below High under D02. |
| Operational impact | Each case needs a manual door opening and data repair, without a CMS view (SYS-F004). |
| Recommendation type | Correct |
| Recommended correction | Bind both cancel routes to `@CurrentUserId` and the hold's owner, or an administrator role. Refuse cancellation once the courier has opened the door. On cancellation, update the LOCKER_QR order consistently. |
| Alternatives | Remove the unbound `DELETE` route if no client uses it. |
| Acceptance criteria | Another account and a guest cannot cancel. The owner can cancel before the deposit. A hold with a deposited parcel cannot be cancelled without operator action. |
| Retest requirements | Non-production backend: cancel through each route as the owner, another user and a guest, before and after a simulated deposit. |
| Shared reference | SYS-F013, SYS-F012 |
| Status | Draft |

### DF-014-F003 · The owner's One-Time Security Number is never checked, so regenerating it does not lock out the previous courier

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-014 · DS-137, DS-140, DS-141 · UI-116, UI-119, UI-120 · DR-108, DR-109, DR-113, DR-170, DR-171, DR-172 |
| Affected actor | Locker owner; external courier; a replacement courier |
| Preconditions | A receive booking for an unregistered courier. The owner reopens it from the order detail, where the security code card loads. |
| Reproduction steps | Not reproducible at runtime. Source-derived: the owner taps *regenerate* on the security code card and confirms. The previous code is cancelled and a new one is shown. The courier link and the phone that receives the SMS code do not change, and the courier page never asks for the security code. The first courier can still verify by SMS and open the door. |
| Expected behaviour | Designed: the owner generates a replacement security code when a driver cannot complete the delivery (DR-109). The code is single-use and moves to Used (DR-170). The driver enters it on the courier page, with a retry message when it is wrong (DR-113, DR-172, UI-119, UI-120). Implemented (declared in the code): the regenerate dialog says *Generating a new security code will cancel the previous code. The previous driver will no longer be able to use it.* ([`df_regenerate_code_sub` en.json:758](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L758)). The entity is declared as the one-time security code for the external courier web flow. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the code is created on the first read and regenerated by the owner or an administrator ([`regenerate` DeliverySecurityCodeService.kt:40-49](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/DeliverySecurityCodeService.kt#L40-L49)). `consume`, the only method that checks a code and marks it USED, has no caller ([`consume` DeliverySecurityCodeService.kt:55-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/DeliverySecurityCodeService.kt#L55-L66); search DF-014-E013). The courier page asks only for an SMS code sent to the booking's phone ([`unlockPageHtml` DeliveryUnlockService.kt:365-559](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L365-L559)). No route rotates the link or changes the courier phone (DF-014-E013). Right after booking the card stays hidden, because the app passes the reservation ID where an order ID is needed (DF-014-E003). |
| Evidence IDs | DF-014-E003, DF-014-E010, DF-014-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The security-code service was built but never wired into the courier web flow, which verifies the phone by SMS instead. The owner-facing copy describes the unwired design. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | An owner who replaces a courier believes the previous courier is locked out, but that courier can still open the door once. If the previous courier opens first, the replacement is refused (one open per delivery), and the owner has no way to issue new access. |
| Business impact | Physical-access domain: the owner's revocation does not take effect. The single open per delivery and the custody check prevent exposure of goods already in a door (High (b)). Recovery after a wrong open needs a new booking or support (High (c)). Never below High under D02. |
| Operational impact | Vendors and support may rely on *regenerate* to resolve a failed handover, and it does not. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide under Q-004 and CF-010 which credential the courier presents. Either wire the security code into the courier page (consume on success, mark Used, limit retries) and make *regenerate* rotate the link and void pending SMS codes; or remove the card, the regenerate action and its copy, and add an owner action that replaces the courier phone and rotates the link. |
| Alternatives | Keep the card as a vendor reference and change the copy so it no longer promises revocation. This is the smallest change but provides no revocation. |
| Acceptance criteria | After the owner replaces the courier or regenerates the code, the previous courier's link or code is refused, the new courier can open once, and the owner's copy matches the behaviour. |
| Retest requirements | Non-production backend with a locker simulator: book, regenerate, try the old link and code (refused), and complete with the new credential. |
| Shared reference | None |
| Status | Draft |

### DF-014-F004 · The courier can verify and open the door at any time before the booked window ends, including before it starts

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-014 · DS-188, DS-146, DS-147 · UI-124, UI-125 · DR-116 |
| Affected actor | External courier; other owners booked on the same door; locker owner |
| Preconditions | An ACTIVE receive booking for an unregistered courier. The SMS with the link is sent at booking, which can be up to 365 days before the slot. |
| Reproduction steps | Not reproducible at runtime. Source-derived: before the booked start, the courier opens the link, requests the SMS code, verifies it and taps *Open locker*. Every check passes because eligibility tests only that the window end is in the future. |
| Expected behaviour | Implemented (declared in the code): the instructions returned to the owner say *The access code is only valid during the specified time window* ([`buildEnhancedDeliveryInstructions` QrOrderService.kt:1298-1348](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1298-L1348)). `LockerReservationAccessWindowPolicy` is declared the single time-window rule for opening an order reservation; it opens from the window start minus a configured early-access margin ([`LockerReservationAccessWindowPolicy` LockerReservationAccessWindowPolicy.kt:21-52](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerReservationAccessWindowPolicy.kt#L21-L52)). Designed: the owner chooses the date and time of the delivery (DR-174, DS-188). No design statement gives an early-access margin. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`isEligibleForOtp` DeliveryUnlockService.kt:327-333](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L327-L333) checks the assignment type, the ACTIVE status, the link value, the phone and the window end, with no start check. Send, verify and open all rely on it (DF-014-E010). The deposit leg is not a strict collection leg, so the board client does not apply the window policy (DF-014-E012). The booking conflict check protects only the booked window (DF-014-E007). |
| Evidence IDs | DF-014-E010, DF-014-E011, DF-014-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The courier path has its own eligibility test, which omits the start of the window; the shared window policy is applied only to collection legs. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A parcel can be placed outside the slot the owner booked. If another booking holds the same door earlier, its courier is refused because the door now holds a recorded parcel (LOCKER_COMPARTMENT_OCCUPIED), and that owner's delivery fails. |
| Business impact | Physical-access domain: outside the booked window the courier is not the party the door is held for, yet the door opens for them. The single open and the custody check contain it (High (b)). Never below High under D02. |
| Operational impact | Support handles the displaced booking's failed delivery, and real occupancy diverges from the booking calendar. |
| Recommendation type | Correct |
| Recommended correction | Apply `LockerReservationAccessWindowPolicy`, or an equivalent start check, in `isEligibleForOtp`, and tell the courier on the page when the window opens. |
| Alternatives | Send the SMS link only shortly before the window opens, and keep the check as a second barrier. |
| Acceptance criteria | Before the window start minus the configured margin, the page says when the window opens and refuses send, verify and open. Inside the window the flow works. |
| Retest requirements | Non-production backend with a simulator and a controllable clock: attempt before, at and after the window start. |
| Shared reference | None |
| Status | Draft |

### DF-014-F005 · Any registered account can list every active driver's name and phone number

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-014 · receive API `GET /api/v1/qr-orders/delivery-men` (no designed step; it supports the registered-driver branch of DS-136, which the app does not use) |
| Affected actor | Drivers (the data subjects); any registered or unverified account (SYS-F012) |
| Preconditions | A non-guest session. Guest sessions get 401 because the current-user resolver refuses them. |
| Reproduction steps | Not reproducible at runtime. Source-derived: `GET /api/v1/qr-orders/delivery-men` returns the ID, name and phone number of every driver whose active flag is true, except the caller. |
| Expected behaviour | Proposed (security baseline): drivers' personal data is shown only to parties with a need, such as the owner of an order the driver is assigned to, or operators. No design statement covers choosing a registered driver in this flow; the receive design names the courier by phone (DR-174). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`getDeliveryMen` QrOrderController.kt:97-119](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/QrOrderController.kt#L97-L119) calls [`findActiveDrivers` ConnectRepo.kt:34-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/connect/persistence/repo/ConnectRepo.kt#L34-L44) with no paging, no role check and no relation to the caller; it removes only the caller's own driver record. The app declares the client method but never calls it (DF-014-E016). |
| Evidence IDs | DF-014-E016 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | SYS-F012: the endpoint accepts any authenticated account and applies no relationship filter. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Drivers' names and phone numbers are disclosed to any registered user. |
| Business impact | Personal data is exposed to another account with no relationship (Critical (c)), and no preventive control applies. If the numbers are company-issued business contacts, High is defensible. The precedent DF-009-F001 was lowered only because the caller needed a ready order, which does not apply here. |
| Operational impact | Possible harassment or poaching of drivers, and privacy complaints. |
| Recommendation type | Remove |
| Recommended correction | Remove the endpoint, which the app does not use, or restrict it to operators. If registered-driver selection is ever built, return only drivers linked to the caller's vendor or order, without phone numbers. |
| Alternatives | Return names only, behind an operator role. |
| Acceptance criteria | A regular account receives 403 (or 404 if the endpoint is removed); operators see the list. |
| Retest requirements | Non-production backend: call as a customer, an unverified account, a guest and an operator. |
| Shared reference | SYS-F012 |
| Status | Draft |

### DF-014-F006 · The owner is told the parcel was delivered when the door opens, before the courier places it

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-014 · DS-147, DS-148, DS-189 · UI-126, UI-127 · DR-118, DR-176, DR-188 |
| Affected actor | Locker owner; external courier |
| Preconditions | The courier has verified, and the board reports the door open. |
| Reproduction steps | Not reproducible at runtime. Source-derived: on a successful open the server records DELIVERED and pushes *Order delivered* before the courier has placed the parcel or pressed *Finish*. |
| Expected behaviour | Designed: the copy promises notification after deposit (DR-176), and the note on the completion mock asks for owner notification and a status update at completion (DR-118). Implemented (declared in the code): the door opening is chosen deliberately, because *Finish only ends the courier's access, so waiting for it would leave an abandoned page's order undelivered for ever* ([`recordDeposit` DeliveryUnlockService.kt:283-311](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L283-L311)). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: right after the board reports the door open, the open handler records the delivery time, adds DELIVERED to the status history with the note *Delivery person placed the package in the locker*, and pushes ORDER_DELIVERED (*Your order was delivered.*) to the owner (DF-014-E011). The push is sent inside the open transaction. *Finish* only records completion (DF-014-E010). No closed-door or contents read confirms the deposit. The collect button appears as soon as the order is DELIVERED (DF-014-E005). |
| Evidence IDs | DF-014-E005, DF-014-E010, DF-014-E011 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The flow has no deposit evidence beyond the door opening, so the opening is treated as the deposit. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | If the courier opens the door and leaves without depositing, the owner is told the parcel arrived, goes to the locker and finds it empty, while the order already says Delivered. |
| Business impact | Delivery disputes have no deposit proof (Q-005). Rated Medium: no door opens for a wrong party and no money moves; a real deposit can still be collected; reach is limited to abandoned or failed deposits. |
| Operational impact | Support cannot tell a deposited parcel from an abandoned open. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Record DELIVERED and notify when the courier presses *Finish*, or when the board reports the door closed with contents. If neither happens within a set time, record a "door opened, deposit unconfirmed" state and alert operations (Q-005, Q-020). |
| Alternatives | Keep the opening as the trigger but word the push as "the courier opened your locker", and send the delivered notice at *Finish*. |
| Acceptance criteria | The owner's delivered notice follows *Finish* or a closed-door read; an abandoned open produces a distinct state. |
| Retest requirements | Simulator: open then *Finish*; open then abandon; open with a closed-door read from the board. |
| Shared reference | None |
| Status | Draft |

### DF-014-F007 · The courier page omits the designed driver, order and navigation steps, and the courier learns where the locker is only if the owner shares it

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-014 · DS-139, DS-142, DS-143, DS-144, DS-145 · UI-121, UI-122, UI-123 · DR-114, DR-115 |
| Affected actor | External courier; locker owner |
| Preconditions | The courier receives only the system SMS; the owner does not use *Share*. |
| Reproduction steps | Not reproducible at runtime. Source-derived: the SMS says *3lababee: You have a locker delivery. Open this link to verify your phone and continue:* followed by the link. The page shows *Delivery verification* with send, verify and open steps. Neither carries the location, address, map link, order reference, size or window. |
| Expected behaviour | Designed: after the code is accepted, the driver gives a name and phone number (DR-114, UI-121). The driver then sees the order number, status, recipient, pickup and delivery locations and package details, can start navigation, and declares arrival (DR-115, UI-122, UI-123). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the whole courier page is [`unlockPageHtml` DeliveryUnlockService.kt:365-559](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L365-L559). It has three steps and no driver, order, location or map element (search record DF-014-E019). The SMS text is in [`sendDeliveryNotification` QrOrderService.kt:1234-1293](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L1234-L1293). The owner's share text does carry the location name, address, door, a map pin link, the window and the access code ([`_shareText` locker_qr_share_sheet.dart:59-97](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/unlock_order_with_qr/widgets/locker_qr_share_sheet.dart#L59-L97)). |
| Evidence IDs | DF-014-E004, DF-014-E009, DF-014-E010, DF-014-E019 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The courier page was built as a minimal verify-and-open page; the design's information steps were not built, and the SMS template carries no location. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A courier with only the SMS does not know which site, door or time the booking is for, so the delivery fails unless the owner shares the details or calls. |
| Business impact | Failed first attempts for external deliveries. Rated Medium: the owner has a known workaround (*Share*), and no access, money or personal data is affected. |
| Operational impact | Couriers and owners contact support or each other to find the site. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide under Q-020 which designed steps are kept. At minimum, show the location name and address, a map link, the door label, the window and an order reference on the page and in the SMS. Collect the driver's name if Q-005 requires it as proof. |
| Alternatives | Keep the page minimal and make sharing a required step after booking. |
| Acceptance criteria | A courier who has only the SMS can find the site and the door and knows the window. |
| Retest requirements | Non-production backend: book without sharing, open the SMS link on a phone, and check the page content in English and Arabic. |
| Shared reference | None |
| Status | Draft |

### DF-014-F008 · The courier page says the code was sent even when the SMS gateway reports a failure

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-014 · DS-145, DS-146 · UI-124 · DR-116 |
| Affected actor | External courier |
| Preconditions | The SMS gateway reports failure for the courier's number. |
| Reproduction steps | Not reproducible at runtime. Source-derived: the courier taps *Send verification code*; the SMS service returns false; the server logs a warning and answers 200 *Verification code sent by SMS*; the page reveals the code entry. |
| Expected behaviour | Implemented (declared in the code): the SMS service returns true only if the message was sent ([`sendSms` SmsService.kt:13](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/SmsService.kt#L13)). Proposed (platform practice): the courier is told when a code could not be sent and how to retry. No design statement covers an SMS failure. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`sendOtpForToken` DeliveryUnlockService.kt:107-129](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/DeliveryUnlockService.kt#L107-L129) only logs a failed send, and [`init` DeliveryUnlockPublicController.kt:60-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/web/DeliveryUnlockPublicController.kt#L60-L91) always returns the success message. A retry within the cooldown (90 seconds by default) is refused, and a retry within the reuse window resends the same code (DF-014-E010). |
| Evidence IDs | DF-014-E009, DF-014-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The send result is not passed to the response. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The courier waits for a code that will not arrive. |
| Business impact | A feedback issue on a failure path: the outcome, no code, is the same with or without the correct message, so Low. |
| Operational impact | The courier calls the owner or support. |
| Recommendation type | Correct |
| Recommended correction | Return a failure with a retry message when the SMS service reports that sending failed. |
| Alternatives | Keep 200 but return a flag the page shows as "could not send, try again in a minute". |
| Acceptance criteria | With the gateway failing, the page says the code could not be sent. |
| Retest requirements | Non-production backend with an SMS stub that fails. |
| Shared reference | None |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-014-R01 | D. Technical | Requires Product Decision | Adopt one courier credential model with real owner controls: one credential bound to the owner-named phone and the booked window, an owner action to replace the courier (rotating the link and voiding pending codes), and server-side binding of the door and of cancellation | Credentials are inconsistent and the owner's controls do not take effect (DF-014-E008, DF-014-E010, DF-014-E012, DF-014-E013, DF-014-E014) | Yes: Q-004, CF-010, Q-005 |
| DF-014-R02 | C. UI/UX | Requires Product Decision | Give the courier page the minimum information to act: location and address, map link, door label, window, order reference, a resend countdown and a brand header, in Arabic and English, with the same details in the SMS | A courier with only the SMS cannot find the locker; the page is English only (DF-014-E009, DF-014-E010, DF-014-E019) | Yes: Q-020 |
| DF-014-R03 | E. Operational | Implement | Add a CMS view of receive bookings: link state (sent, verified, opened, completed), SMS failures, uncollected parcels past the deadline, and an operator action to resolve them | Operators cannot see or recover the flow (DF-014-E015, DF-014-E018; SYS-F004) | No |

### DF-014-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: a booking issues an access code (used by the server at the board), an opaque courier link sent by SMS, an SMS verification code requested on the page, and an owner-side security code that nothing checks. The server books whichever door the request names, accepts the courier's open from booking until the window end, and lets any caller cancel. The owner cannot replace the courier; *regenerate* changes only the unchecked code. |
| Intended behaviour | Designed: the owner shares a QR and a security code with the external courier; the courier enters the one-use security code, later requests a locker OTP and opens the locker; the owner can issue a replacement code when a driver cannot finish (DR-108, DR-109, DR-113, DR-116, DR-170). No business statement defines the window or cancellation rights. |
| Identified problem | The owner's controls (choice of door, revocation, window, cancellation) are not enforced on the server, and the credential the owner manages is not the one the courier uses. |
| Supporting evidence (IDs) | DF-014-E008, DF-014-E010, DF-014-E012, DF-014-E013, DF-014-E014 |
| Root cause | Unverified: the courier web flow was built after the security-code design, and the older reservation routes predate session binding (SYS-F013). |
| User impact | Owners may believe a courier is locked out, or a booking safe, when it is not. |
| Business impact | Hypothesis: physical-access incidents and failed deliveries generate support cases and erode trust. Not measured. |
| Operational impact | Each incident needs manual door handling without a CMS view. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the courier credential is an SMS code to the owner-named phone, valid only inside the booked window (with the configured early margin) and for one open. The owner can replace the courier, which rotates the link, changes the phone and voids pending codes. The security code is either wired in as a first factor or removed with its copy, per Q-004 and CF-010. The server binds the door to the owner's location and subscription, and binds cancellation to the owner or an operator; cancellation is refused after the door has opened. |
| Alternatives, with advantages and disadvantages | (a) Correct only the server checks (F001, F002, F004) and change the regenerate copy: smallest change, but no revocation. (b) As proposed: closes all gaps with one model; needs a product decision and work in two layers. (c) Two factors (security code plus SMS code): strongest proof that the courier was given the job, but more friction for the courier and the vendor. |
| Dependencies and implementation considerations | Q-004, CF-010, Q-005; SYS-F013 (reservation routes); the shared window policy; the in-memory OTP store (IL-19) if several server instances run. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer failed or disputed receive deliveries. Measure, from the reservation and order tables, the share of bookings that end with a deposit, the share opened outside the window (expected zero) and the number of support-handled stranded parcels. |
| Acceptance and retest criteria | A foreign door is refused; another account cannot cancel; an open before the window is refused; after a courier replacement the old link is refused and the new courier opens once. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: which credential, replacement rules, window margin) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Owner books; client names the door"] --> a2["Access code, link, SMS; security code unchecked"]
    a2 --> a3["Courier opens any time before window end"]
    a4["Any caller can cancel"] -.-> a3
    a5["Regenerate changes an unchecked code"] -.-> a3
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Owner books; server binds the door"] --> b2["Link and SMS code to owner-named phone"]
    b2 --> b3["Courier opens once inside the window"]
    b4["Owner replaces courier: link rotated, codes voided"] -.-> b2
    b5["Only owner or operator cancels; not after open"] -.-> b3
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-014 (whole flow) | Notes only | Unverified | Partially Collected | DF-014-E001, DF-014-E003, DF-014-E007, DF-014-E008, DF-014-E010, DF-014-E011, DF-014-E013, DF-014-E014, DF-014-E016 | In the source, the owner's booking form, disclaimer and QR view are built. The courier uses a three-step web page (SMS code, open, finish). Not yet observed in build 19. Server-side door binding, cancellation rights, the courier's window and the security code need correction. The credential model, courier steps and completion notice wait for Q-004, Q-005, Q-020, CF-010 and CF-015. |
| `DF-014/DS-187` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E006, DF-014-E007, DF-014-E008 | The owner picks type, size and location; the door is preselected. The server must check that a named door belongs to the owner's location. |
| `DF-014/DS-187/UI-148` | Approve | Unverified | Partially Collected | DF-014-E001 | Receive help with seven steps in both languages. Wording on the courier's code waits for CF-010. |
| `DF-014/DS-188` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E007, DF-014-E012 | Date, time and a required courier phone, as designed. The courier's open does not yet respect the window start. |
| `DF-014/DS-188/UI-148` | Approve | Unverified | Partially Collected | DF-014-E001 | The help lists the courier's number as required. CF-010 decides the code wording. |
| `DF-014/DS-136` | Notes only | Unverified | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E006, DF-014-E007, DF-014-E008, DF-014-E009 | The booking creates the hold, access code, link and SMS. Which credentials a booking issues waits for Q-004 and CF-010. |
| `DF-014/DS-136/UI-148` | Approve | Unverified | Partially Collected | DF-014-E001 | The help describes the form and disclaimer. CF-010. |
| `DF-014/DS-136/UI-115` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004 | QR and *Access code* with *Copy*. The label is disputed by CF-010. |
| `DF-014/DS-229` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E006, DF-014-E007, DF-014-E008 | *Check availability* preselects a door, then the disclaimer is shown, as designed. |
| `DF-014/DS-229/UI-249` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E002 | The availability form matches the designed role. Not yet observed in build 19. |
| `DF-014/DS-229/UI-255` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E007 | A non-dismissible disclaimer; the server refuses a booking without acceptance. |
| `DF-014/DS-230` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E003, DF-014-E007 | *Continue* books and opens the QR view, as designed. |
| `DF-014/DS-230/UI-255` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E007 | *Continue* sends the booking. |
| `DF-014/DS-230/UI-256` | Notes only | Unverified | Partially Collected | DF-014-E003 | The QR view shows the code in full, not hidden. Which code and label wait for CF-010. |
| `DF-014/DS-231` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E013 | Code and details are shown; the security code is hidden right after booking. CF-010 and Q-004. |
| `DF-014/DS-231/UI-256` | Notes only | Unverified | Partially Collected | DF-014-E003 | As above; CF-010. |
| `DF-014/DS-231/UI-257` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E013 | Details and access code; the security code card appears only when reopened. CF-010. |
| `DF-014/DS-137` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004, DF-014-E009, DF-014-E013 | *Share* sends the link, address, map pin and access code; the server also texts the link. The security code is not shared and is never checked. CF-010, Q-004. |
| `DF-014/DS-137/UI-115` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004 | The share text carries the link and access code. CF-010. |
| `DF-014/DS-137/UI-117` | Notes only | Unverified | Partially Collected | DF-014-E004 | No scanning screen for the courier; a phone camera opens the link. CF-010, Q-020. |
| `DF-014/DS-137/UI-148` | Notes only | Unverified | Partially Collected | DF-014-E001 | Help step 6: share the QR; the courier also gets a text link. CF-010. |
| `DF-014/DS-138` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004, DF-014-E020 | A scan opens the courier page in a browser; no status changes. Q-020 decides the courier states. |
| `DF-014/DS-138/UI-115` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004 | The QR holds the courier link when the configuration matches. CF-010. |
| `DF-014/DS-138/UI-117` | Notes only | Unverified | Partially Collected | DF-014-E004, DF-014-E020 | Scanning is a browser open with no server event. Q-020. |
| `DF-014/DS-139` | Notes only | Unverified | Partially Collected | DF-014-E004, DF-014-E009, DF-014-E010 | The secure link is sent by SMS at booking rather than returned after a scan. CF-010, Q-020. |
| `DF-014/DS-139/UI-117` | Notes only | Unverified | Partially Collected | DF-014-E004 | As at DS-137. |
| `DF-014/DS-139/UI-118` | Notes only | Unverified | Partially Collected | DF-014-E004, DF-014-E009 | The link is opaque and sent by SMS; no copy chip for the courier. CF-010. |
| `DF-014/DS-139/UI-119` | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | The page asks for an SMS code, not the security code. Which credential is right is CF-010 and Q-004. |
| `DF-014/DS-140` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E013 | The link opens a page that verifies the courier's phone by SMS. CF-010, Q-004. |
| `DF-014/DS-140/UI-118` | Notes only | Unverified | Partially Collected | DF-014-E004, DF-014-E009 | As at DS-139. |
| `DF-014/DS-140/UI-119` | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | An SMS code entry instead of the security code. CF-010, Q-004. |
| `DF-014/DS-140/UI-117` | Notes only | Unverified | Partially Collected | DF-014-E004 | As at DS-137. |
| `DF-014/DS-141` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E013 | A wrong SMS code shows a retry message; the security code is never checked. CF-010. |
| `DF-014/DS-141/UI-119` | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | As at DS-139. |
| `DF-014/DS-141/UI-120` | Notes only | Unverified | Partially Collected | DF-014-E010 | *Invalid or expired code* in the page's message area; no separate screen. CF-010. |
| `DF-014/DS-142` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No driver information step after verification. Q-020 and Q-005 decide whether it is needed. |
| `DF-014/DS-142/UI-119` | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | As at DS-139. |
| `DF-014/DS-142/UI-121` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No driver name or phone entry. Q-020, Q-005. |
| `DF-014/DS-143` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No order information step. Q-020. |
| `DF-014/DS-143/UI-121` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No driver information screen. Q-020. |
| `DF-014/DS-143/UI-122` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No order information screen. Q-020. |
| `DF-014/DS-144` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No navigation step; the location reaches the courier only if the owner shares it. Q-020. |
| `DF-014/DS-144/UI-122` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No order information screen. Q-020. |
| `DF-014/DS-144/UI-123` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No map or arrival action. Q-020. |
| `DF-014/DS-145` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E019 | No arrival action; the OTP request is offered at any time. Q-020. |
| `DF-014/DS-145/UI-123` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No map or arrival action. Q-020. |
| `DF-014/DS-145/UI-124` | Notes only | Unverified | Partially Collected | DF-014-E010 | *Send verification code* to the phone on file. Q-020. |
| `DF-014/DS-146` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E012 | An SMS code with expiry, attempt and cooldown limits; accepted before the window. Q-004, Q-020. |
| `DF-014/DS-146/UI-124` | Notes only | Unverified | Partially Collected | DF-014-E010 | As above. |
| `DF-014/DS-146/UI-125` | Notes only | Unverified | Partially Collected | DF-014-E010 | Code entry and *Verify code*; no resend countdown. Q-004. |
| `DF-014/DS-147` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011, DF-014-E012 | One open per delivery, refused for an occupied door; allowed before the booked window. Q-005, Q-020. |
| `DF-014/DS-147/UI-125` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E012 | *Verify code*, then *Open locker*. Q-020. |
| `DF-014/DS-147/UI-126` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | After the open: put the package in, close the door, tap *Finish*. Deposit proof is Q-005. |
| `DF-014/DS-148` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | *Finish* ends the link; the owner was already notified at the door opening. CF-015, Q-020. |
| `DF-014/DS-148/UI-126` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | As at DS-147. |
| `DF-014/DS-148/UI-127` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | A *Delivery completed* state on the page. Whether it is a screen is CF-015. |
| `DF-014/DS-189` | Notes only | Unverified | Partially Collected | DF-014-E005, DF-014-E011, DF-014-E014, DF-014-E015 | Collection is bound to the owner and completes the order. The notice arrives at the door opening. Q-005, Q-020. |
| `DF-014/DS-189/UI-148` | Approve | Unverified | Partially Collected | DF-014-E001 | Help step 7: tap *Open locker* to collect. CF-010. |
| `DF-014/UI-116` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E013 | *One-Time Security Number* card with copy and regenerate; hidden right after booking and never checked. CF-010, Q-004. |
| `DF-014/UI-185` | Notes only | Unverified | Partially Collected | DF-014-E021 | Dispatch screen (DF-015); no DF-014 step uses it. Assessed in DF-015. |
| `DF-014/UI-186` | Notes only | Unverified | Partially Collected | DF-014-E021 | Dispatch screen (DF-015); no DF-014 step uses it. |
| `DF-014/UI-258` | Notes only | Unverified | Partially Collected | DF-014-E021 | Dispatch screen (DF-015); no DF-014 step uses it. |
| `DF-014/UI-132` | Notes only | Unverified | Partially Collected | DF-014-E021 | Dispatch wizard step (DF-015); no DF-014 step uses it. |
| `DF-014/UI-259` | Notes only | Unverified | Partially Collected | DF-014-E021 | Dispatch state (DF-015); no DF-014 step uses it. |
| `DF-014/UI-133` | Notes only | Unverified | Partially Collected | DF-014-E021 | Dispatch wizard step (DF-015); no DF-014 step uses it. |
| `DF-014/UI-134` | Notes only | Unverified | Partially Collected | DF-014-E021 | Dispatch deposit screen (DF-015). Receive deposit proof is Q-005. |
| `DF-014/UI-260` | Notes only | Unverified | Partially Collected | DF-014-E021 | Dispatch deposit error (DF-015); no DF-014 step uses it. |
| `DF-014/UI-254` | Notes only | Unverified | Partially Collected | DF-014-E001 | No receive-specific empty state; the dashboard shows a generic *No upcoming orders yet*. No step or endpoint is defined. |
| `DF-014/DR-107` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004, DF-014-E007 | The booking produces a QR and a copyable access code. Which code the owner shares waits for CF-010 and Q-004. |
| `DF-014/DR-108` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E013 | The security code is created on first view and shown below the QR when reopened. Q-004. |
| `DF-014/DR-109` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E013 | *Regenerate* exists, but the replacement is not checked and the old courier keeps access. Q-004. |
| `DF-014/DR-110` | Notes only | Unverified | Partially Collected | DF-014-E004, DF-014-E009 | The owner shares the QR, link and access code; the security code is not shared. CF-010. |
| `DF-014/DR-111` | Notes only | Missing | Verified | DF-014-E011, DF-014-E020 | No status change when the courier scans. Q-020 decides the courier states. |
| `DF-014/DR-112` | Notes only | Unverified | Partially Collected | DF-014-E009, DF-014-E010, DF-014-E019 | An unguessable link to a mobile page with no logo, in English only. CF-010, Q-020. |
| `DF-014/DR-113` | Notes only | Confirmed Mismatch | Verified | DF-014-E010, DF-014-E013 | The courier enters an SMS code, not the one-use security code. CF-010, Q-004. |
| `DF-014/DR-114` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | The courier gives no name or phone. Q-020, Q-005. |
| `DF-014/DR-115` | Notes only | Missing | Verified | DF-014-E010, DF-014-E019 | No order details, navigation or arrival on the courier page. Q-020. |
| `DF-014/DR-116` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E012 | The courier requests an SMS code and opens the locker; the window start is not checked. Q-004, Q-020. |
| `DF-014/DR-117` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | The page asks the courier to place the parcel and tap *Finish*. Deposit proof is Q-005. |
| `DF-014/DR-118` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | The owner is notified and the status updated at the door opening, not at completion. CF-015, Q-020. |
| `DF-014/DR-119` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E006, DF-014-E007 | Only owners with an active subscription at the location can book, in client and server. |
| `DF-014/DR-125` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E021 | A dispatch rule (DF-015). The receive courier gives no photo; deposit proof is Q-005. |
| `DF-014/DR-170` | Notes only | Confirmed Mismatch | Verified | DF-014-E013 | The security code never moves to Used because it is never checked. Q-004. |
| `DF-014/DR-171` | Notes only | Unverified | Partially Collected | DF-014-E013, DF-014-E017 | The data model holds the order, reservation, driver, time and four states; the lifecycle does not run. Q-004. |
| `DF-014/DR-172` | Approve | Unverified | Partially Collected | DF-014-E010 | A wrong SMS code gives a retry message. CF-010. |
| `DF-014/DR-173` | Approve | Missing | Verified | DF-014-E010, DF-014-E019 | No resend timer; the server enforces a 90-second cooldown by default. Q-004. |
| `DF-014/DR-174` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E007, DF-014-E008 | The owner chooses location, type, size and time and enters the courier's phone. |
| `DF-014/DR-175` | Approve | Unverified | Partially Collected | DF-014-E001, DF-014-E002, DF-014-E007 | The disclaimer must be accepted before booking, in client and server. |
| `DF-014/DR-176` | Notes only | Unverified | Partially Collected | DF-014-E003, DF-014-E004, DF-014-E011 | Sharing is available; the notice is sent at the door opening, not after the deposit. Q-020, CF-015. |
| `DF-014/DR-188` | Notes only | Unverified | Partially Collected | DF-014-E010, DF-014-E011 | The completion text says the customer was told, even when no push was sent. CF-015. |
| `DF-014/DR-190` | Notes only | Unverified | Partially Collected | DF-014-E009, DF-014-E010 | A link by SMS, then a code by SMS on request. CF-010. |

## 15. Remaining limitations

- No runtime evidence. The owner side needs sign-in, a locker owner account, a subscription and a backend; runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. The courier page needs a backend and a booking. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19; equivalence is not assumed (D07). The deployed backend version is also unknown. Findings rest on exact citations, with build 19 equivalence unproven.
- Figma is unavailable (D06). Node content is known only from the handoff titles; no visual equivalence is claimed.
- Configuration was not read, because the files may hold sensitive values. Unread settings include the public base URL (QR content and link scheme), OTP length, expiry, attempts and cooldown, the verified window, push enablement, the device gateway flag, the collection grace and the early-access margin. Code defaults are quoted as defaults.
- The device path from the board client to a real board or gateway was not traced beyond the client. No locker, board or gateway was contacted.
- Not traced: whether the app shows `notificationSent` false; when the app offers the cancel bar; whether order jobs other than the reservation expiry job touch a LOCKER_QR order; and whether the older courier door-open endpoint (DF-007-F002) accepts a receive booking's access code.
- What the hard-coded external host in the QR fallback payload serves is unknown.
- The CMS in use today may differ from the snapshot (D08).
- Arabic copy was not reviewed by a native editor, and accessibility (TalkBack, large text) was not exercised.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 91 of 91 flow items and 5 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-014 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:46.973Z) |
| Native submission status | Submitted in the explorer and exported natively; 96 records in the flow export |
| Expected scoped decision items | 91 |
| Submitted scoped decision items | 91 |
| Approved count | 16 |
| Rejected count | 0 |
| Notes-only count | 75 |
| Linked questions answered | 3 (Q-004, Q-005, Q-020) |
| Linked conflicts answered | 2 (CF-010, CF-015) |
| Missing review items | 0 |
| Pending management decisions | CF-010, CF-015, Q-004, Q-005, Q-020 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `5fb9d56ef6038c1392762bb9f04058d97f4ff1eade4d304465f8adee5c321572`) |

### Submission summary

- **Overall engineering assessment.** The owner's booking half of the receive-an-external-delivery design is coherent and implementable, but the courier half cannot be approved until the company decides who issues the courier credential, who may open the door and what the courier page must show. In the build 16 source the booking form, availability check, disclaimer and QR view are built, and the courier uses a three-step web page (SMS code, open, finish) instead of the designed eight-step sequence. Nothing was observed in build 19, because runtime inspection stopped at the sign-in boundary.
- **Main strengths.** The booking form, availability check, non-dismissible disclaimer and smart-locker eligibility rule are clear and enforced by both the app and the server. The courier link is unguessable, time-bound and limited to one door opening, and the locker code has expiry, attempt and cooldown limits.
- **Main concerns.** The server books any door the request names (DF-014-F001); any signed-in caller can cancel a booking, even after deposit (DF-014-F002); the owner's "One-Time Security Number" is never checked, so regenerating it does not lock out the previous courier (DF-014-F003); the courier can open the door before the booked window starts (DF-014-F004); and any registered account can list every active driver's name and phone number (DF-014-F005, Critical). The owner is told the parcel was delivered when the door opens (DF-014-F006), and the courier page omits the designed driver, order and navigation steps (DF-014-F007).
- **Remaining implementation risks.** Build 19 equivalence with the build 16 source is unproven. SMS delivery, the locker board's open and closed readings and the owner's push notification were not exercised. The driver-list exposure affects every registered account until it is removed.
- **Remaining business decisions.** Q-004 (credential issuer and the phone that receives the locker code), Q-005 (door authority and proof of deposit and collection), Q-020 (courier steps and the owner's notice), CF-010 (one owner-facing code and label) and CF-015 (completion screen against notification).
- **Recommended improvements.** Keep the owner's booking steps as designed and treat the door binding, cancellation ownership, window start, driver-list exposure and false SMS confirmation as engineering corrections. The product owner must decide Q-004, Q-005, Q-020, CF-010 and CF-015 before the courier sequence can be approved; the flow should then be re-reviewed in an isolated build 19 test environment.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 6 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-014/DS-187/UI-148` | Notes only | Approve | This help step covers choosing the locker, order type and size, which CF-010 does not touch; CF-010 concerns only the courier-code wording assessed at the sharing step. |
| `DF-014/DS-188/UI-148` | Notes only | Approve | Every option considered under Q-004 and CF-010 keeps the owner-entered phone as the courier's destination, so the help's statement that the number is required is not affected by those decisions. |
| `DF-014/DS-136/UI-148` | Notes only | Approve | This help step describes the form fields, the availability check and the disclaimer, none of which CF-010 or Q-004 changes; the courier-code wording is assessed at the sharing step. |
| `DF-014/DS-189/UI-148` | Notes only | Approve | The collection guidance is unaffected by CF-010, which concerns only the courier's code, and it is consistent with every option considered under Q-005. |
| `DF-014/DR-172` | Notes only | Approve | Aligned with DF-016 at revalidation: the retry behaviour is clear whichever credential CF-010 settles; the open decisions set only the code and its attempt limits. |
| `DF-014/DR-173` | Notes only | Approve | The resend timer is depicted on both code entry screens and its presence does not depend on any open decision; Q-004 affects only its duration, which can follow the server cooldown. |
