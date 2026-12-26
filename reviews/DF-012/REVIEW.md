# DF-012 · Pick up and deliver an order: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Intended (ticket): pick up and deliver an order. A vendor's captain collects an assigned order, takes it to the customer's address or locker, proves the hand-over, and records a reason when delivery fails. Designed (DR-096): with shared delivery on, one captain also carries a matching order from another vendor on the same trip. |
| Main users | Captains, meaning members of a vendor's delivery team with an active captain profile. Vendors assign orders. A system job adds shared orders. Customers give the delivery PIN. |
| Current implementation | Flutter captain shell: dashboard, order lists by status, Verify Pickup scanner, order details, delivery verification and the failure form. The API under `/api/v1/captain/**` takes the captain from the token and serves only the caller's assignments. `CaptainOrderService` runs the transitions: verify pickup (package code), out for delivery (order IN_TRANSIT), deliver (home: four-digit PIN; locker: scan the locker's QR, open the door, door check) and fail (reason, notes, keep custody), followed by a resolution step. Pickup and delivery photos are required by default. A job every 30 seconds by default matches shared orders. Door openings go through `LockerServiceClientImpl` to the device gateway or the legacy board. There is no CMS page. |
| Main observations | Source-derived only; nothing was observed in build 19. The captain path is well bound to the authenticated captain. In the source, AC-1, AC-3 and AC-4 are met. AC-2 is met for the PIN entry, but home delivery has no QR option (DR-099). Nine findings. The customer's delivery PIN is returned by an order read that any token holder can call. Older delivery-person endpoints take the captain's ID from the request and skip the PIN, door and assignment checks. The pickup code is sent to the captain's app and is predictable. The server has no attempt limit on the PIN. A locker delivery needs no record that the door was opened. Cash on delivery becomes paid on confirmation, with no collection step. A cancellation during delivery strands the captain's job. Captain transitions are not serialized with other actors' changes. |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). The source declares build 16; equivalence with build 19 is not assumed (D07). Configuration values were not read: the photo-proof policy, the device-gateway switch, the default captain fee, the matching interval. No locker, board or device gateway was contacted. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 23 Approve, 1 Reject, 48 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for every item except three *Confirmed Mismatch* items for the missing home-delivery QR option (DR-099; UI-104 at DS-123 and DS-124). The source reading is consistent for the dashboard, the lists, order details and status actions. It is partly consistent for shared matching, delivery verification, the failure form and cash. Design: *Notes only* for most items until Q-004, Q-013, CF-008 and CF-023, and the per-rule questions (Q-002, Q-007, Q-012), are decided. 21 presentational items are approved. Nine findings: one Critical, six High, one Medium, one Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 18/18 · screen-at-step items 38/38 · rules 16/16 · acceptance criteria 4/4 · linked Q 2 · linked CF 2 · findings 9 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-012 · Pick up and deliver an order |
| Domain | Delivery operations |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-012 · `local/workbooks/DF-012.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-012) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Pick up and deliver an order. |
| Business area | Delivery operations |
| Actors | Primary: Captain · others: Vendor, System, Customer |
| Trigger | Receive a vendor assignment on the captain dashboard. |
| Preconditions | An order is assigned and the applicable pickup credential is available. |
| Inputs | Not stated in the ticket. Implemented: the inputs are as follows. (1) The vendor's captain assignment (DF-009) or a shared match by the system. (2) The captain's taps on *Scan to Pick Up*, *Out For Delivery*, *Deliver Order* and *Failed to Deliver*. (3) A pickup photo and a delivery photo. (4) The scanned label QR or the typed package code. (5) The customer's four-digit PIN for home delivery, or the locker screen's QR for locker delivery. (6) For a failure: a reason, notes and the acknowledgement. (7) The captain's online or offline choice. |
| Outputs | Not stated in the ticket. Implemented: the outputs are as follows. (1) Assignment states ASSIGNED → PICKED_UP → COMPLETED, or CANCELLED. (2) Order states ASSIGNED_TO_DELIVERY → IN_TRANSIT → DELIVERED (a home order then COMPLETED), or DELIVERY_FAILED, with a status-history row for each order transition. (3) A cash order set to PAYMENT_CONFIRMED_EXTERNALLY. (4) The captain's fee on the assignment. (5) Pickup and delivery photos. (6) Pushes to the customer (out for delivery, delivered, delivery failed) and to the captain (assigned, shared order added). (7) A door opening for a locker order. (8) The delivered banner on the dashboard. |
| Completion condition | The delivered dashboard is shown on success. The alternative records the failure reason and acknowledgement in the revised layout. Source-derived: the success branch is met, with an intermediate *Delivery Completed!* screen. The failure branch records the reason and notes. The acknowledgement is required in the app but is not recorded on the server (DS-361). |
| Upstream dependencies | DF-009 (linking steps DS-099, DS-115) |
| Downstream handoffs | DF-013 (linking steps DS-125, DS-130) |
| Blocking decision | Branch · Q-004 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-118 offers pickup scanning or package PIN. | Source-derived: the Assigned card and the order details open Verify Pickup. That screen offers the camera scanner and *Enter package PIN*, after a pickup photo. The server checks the code. Not observed at runtime (sign-in boundary). To verify: a fictional assigned order with a printed label on the non-production backend. | Partially Collected | DF-012-E001, DF-012-E004 |
| AC-2 | DS-124 presents the four-digit customer PIN on delivery. | Source-derived: a home order opens *Enter Customer PIN*, with four boxes and a keypad. The server compares the PIN exactly. There is no QR alternative (DF-012-F004). To verify: deliver a fictional home order with the customer's PIN. | Partially Collected | DF-012-E006 |
| AC-3 | DS-125 shows Order successfully delivered. | Source-derived: after the server accepts the delivery, a full-screen *Delivery Completed!* appears. *Finish* returns to the dashboard with the banner *Order successfully delivered* when the order was opened from the captain shell. To verify: the same run, also starting from a push. | Partially Collected | DF-012-E001, DF-012-E006 |
| AC-4 | DS-360–DS-361 expose the revised reason and acknowledgement controls. | Source-derived: the failure screen lists seven reasons, a notes field, the *Before proceeding* checklist and one acknowledgement. Submit is disabled until a reason and the acknowledgement are given. To verify: report a fictional failure in English and Arabic. | Partially Collected | DF-012-E010 |

### Current journey (As-Is)

Implemented (source snapshot). Nothing was observed in build 19 beyond sign-in.

1. A vendor assigns an order to one of its active captains. If the vendor has shared delivery on, the captain waits for shared orders until a countdown ends. Otherwise the captain goes straight to busy.
2. During the window, a system job may add one order from another nearby shared-delivery vendor, and pushes *New shared order added!*.
3. The captain opens the assigned job and taps *Scan to Pick Up*, takes a pickup photo, and scans the label or types the package code.
4. The captain taps *Out For Delivery*. The order goes in transit and the customer is told.
5. *Deliver Order* opens the PIN entry for a home order, or the locker scan for a locker order. A delivery photo and the server check follow. Success shows *Delivery Completed!*, then the dashboard banner.
6. *Failed to Deliver* opens the reason and checklist form. The job then waits in *Delivery issue* until the captain hands the parcel over in person, returns it to the store, or contacts support.

```mermaid
flowchart TD
  V["Vendor assigns a captain (DF-009)"] --> W{"Shared delivery on for the vendor?"}
  W -- Yes --> WS["Waiting for shared order UI-095 (countdown)"]
  W -- No --> A["Assigned list UI-097"]
  WS -- "Match found by the job" --> P["Push: New shared order added! (UI-096)"]
  WS -- "Window ends" --> A
  P --> A
  A -- "Scan to Pick Up" --> VP["Verify Pickup UI-098: photo, then QR or package code"]
  VP -- "Code accepted" --> PU["Picked Up list UI-100, details UI-101"]
  VP -- "Code refused" --> E1["Inline: Failed to Verify please try again"]
  PU -- "Out For Delivery" --> OD["Out for Delivery UI-102, details UI-103"]
  OD -- "Deliver Order, home" --> PIN["Enter Customer PIN UI-105, then delivery photo"]
  OD -- "Deliver Order, locker" --> LK["Scan locker QR, door opens, photo, close, confirm"]
  PIN -- "PIN correct" --> DC["Delivery Completed!, then dashboard banner UI-107"]
  PIN -- "PIN wrong" --> E2["Inline: Failed to verify please try again or contact Support (UI-106)"]
  LK --> DC
  OD -- "Failed to Deliver" --> FD["Failure form: 7 reasons, notes, checklist, acknowledgement"]
  FD --> RS["Delivery issue: hand over in person, return to store, or support"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-115 · Vendor assigns an order to the captain

| Field | Value |
|---|---|
| Actor | Vendor → captain (handoff). Implemented: the vendor, or a self-delivering shop owner, assigns an active captain of its own team. The captain is a team membership linked to a user account. |
| User action | Vendor assigns an order to the captain — System looks for matching orders from other contracted vendors • After vendor assignment |
| Expected system response (Designed) | Captain dashboard → Waiting for shared orders (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the assignment takes the order row lock. It refuses a captain of another vendor, an inactive captain, a captain who cannot take work, and an order that already has a captain. It creates an ASSIGNED assignment carrying the photo-proof flag. If the vendor has shared delivery on, the captain becomes WAITING_SHARED until now plus the vendor's matching window; otherwise BUSY. The order's courier ID becomes the captain's user ID. A package code is created if missing. The history records ASSIGNED_TO_DELIVERY, and the captain gets a CAPTAIN_ORDER_ASSIGNED push (DF-012-E002). The dashboard reads `GET /api/v1/captain/me`, which settles an elapsed window, and shows the availability pill. The *Waiting for shared order* pill opens the countdown (DF-012-E001, DF-012-E003). Every captain endpoint takes the identity from the token. An order is served only through an assignment held by one of the caller's active memberships (DF-012-E002). |
| Source-derived reading | Consistent |
| Next state | Dashboard with the *Waiting for shared order* pill (UI-095 on tap), or the order in the Assigned list when shared delivery is off |
| Alternative branches | Shared delivery off: BUSY and no countdown. An order already IN_TRANSIT (reassignment, DF-018): BUSY. A captain already waiting keeps the first deadline, so a vendor cannot extend the window by assigning again (DF-012-E002). |
| Error scenarios | Implemented: each refusal is a conflict with a server message to the vendor (DF-012-E002). Unverified: if the push fails, the order still appears at the captain's next refresh. |
| Screens | UI-094, UI-095 |
| Rules | DR-095, DR-096 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E001, DF-012-E002, DF-012-E003 |
| Findings | DF-012-F009 |
| Outstanding questions | DR-096: which vendors count as "contracted", and whether the captain may decline a shared order (Q-012, handoff question) |

### DS-116 · System adds a shared order

| Field | Value |
|---|---|
| Actor | System. Implemented: a scheduled job. |
| User action | System adds a shared order — A matching order exists |
| Expected system response (Designed) | Waiting for shared orders → New shared order notice (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: every 30 seconds by default, a job takes each WAITING_SHARED captain. It looks for READY_FOR_DELIVERY orders of other vendors that have shared delivery on and whose shop lies within the smaller of the two vendors' shared radii from the captain's home shop. It skips orders with a live assignment and orders the captain receives himself. The first match creates a shared assignment marked as system-assigned, records ASSIGNED_TO_DELIVERY by the matcher, sets the courier ID and pushes CAPTAIN_SHARED_ORDER_ADDED ("New shared order added!" / "An order has been added to your trip."). It then closes the window to BUSY. One match is made per window (DF-012-E003). The delivery-flow code has no "contracted vendor" relation, and the partner vendor is not asked per order (DF-012-E003). The waiting screen does not watch for a match. A tap on the push opens the captain shell and the order details (DF-012-E003). |
| Source-derived reading | Partly consistent |
| Next state | The order is added to the captain's Assigned list, and the captain is BUSY |
| Alternative branches | No match before the window ends (DS-117). |
| Error scenarios | Implemented: an advisory lock keeps the job to one instance. The job does not lock the order row, so a partner vendor assigning its own captain at the same moment can produce two live assignments (DF-012-F009). Unverified: if the push fails, the captain learns of the order at the next refresh. |
| Screens | UI-095, UI-096 |
| Rules | DR-096 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E003 |
| Findings | DF-012-F009 |
| Outstanding questions | DR-096: the meaning of "contracted vendors" and the decline option (Q-012, handoff question) |

### DS-117 · Waiting ends

| Field | Value |
|---|---|
| Actor | System |
| User action | Waiting ends — Countdown reaches zero (inferred) |
| Expected system response (Designed) | Waiting for shared orders → Assigned orders (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the waiting screen reads the window end once and counts down every second. At zero it reads the status again, which settles the window on the server, and returns to the dashboard. The server also settles an elapsed window on each status read, at assignment and in the job: BUSY while a parcel is on board, otherwise AVAILABLE (DF-012-E003). The Orders tab has the chips Assigned, Picked Up, Out for Delivery and Order History. Each list is built from the captain's job status on the server (DF-012-E001). |
| Source-derived reading | Consistent |
| Next state | Assigned orders (UI-097) |
| Alternative branches | A match during the window closes it on the server, but the screen keeps counting to the original end (DF-012-E003). If the status read fails at zero, the screen still returns. |
| Error scenarios | Unverified: a device clock that differs from the server's shifts the local countdown; the server's settlement is authoritative. |
| Screens | UI-095, UI-097 |
| Rules | DR-096, DR-098 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E001, DF-012-E003 |
| Findings | — |
| Outstanding questions | DR-096 (Q-012, handoff question) |

### DS-118 · Scan to Pick Up

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Scan to Pick Up — Assigned order |
| Expected system response (Designed) | Assigned orders → Verify Pickup (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the Assigned card and the order details both offer *Scan to Pick Up*. It opens Verify Pickup with the order ID and the order's package code. The screen asks for a pickup photo first. It then scans with the camera, which has torch and gallery buttons, or offers *Enter package PIN*. That sheet is prefilled from the package code, so the captain types only the order digits (DF-012-E004, DF-012-E011). When the assignment requires photos (code default true; configured value not read), the server refuses out for delivery until the pickup photo exists (DF-012-E011). |
| Source-derived reading | Consistent |
| Next state | Verify Pickup (UI-098) |
| Alternative branches | If the vendor starts the delivery first, the assignment is marked picked up without a scan (DF-012-E005). After a reassignment, the new captain collects the parcel from the previous captain (DF-018). |
| Error scenarios | Unverified: if the camera is denied or unavailable, manual entry remains. Implemented: a failed photo upload can be retried with the same idempotency key (DF-012-E011). |
| Screens | UI-097, UI-098, UI-099 |
| Rules | DR-097, DR-098 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E001, DF-012-E004, DF-012-E011 |
| Findings | DF-012-F001 |
| Outstanding questions | Q-004: what the package PIN is and who holds it |

### DS-119 · Scan the package QR or enter the package PIN

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Scan the package QR or enter the package PIN — Verified • QR or package PIN accepted |
| Expected system response (Designed) | Verify Pickup → Picked Up list (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the app posts the scanned payload or the typed code to `POST /api/v1/captain/orders/{id}/verify-pickup`. The server requires an ASSIGNED assignment. It accepts a code that equals the order's package code or contains it, ignoring case. It sets the assignment to PICKED_UP and returns the job; a repeat returns the same result. The order status does not change, no status-history row is written, and there is no attempt counter (DF-012-E004, DF-012-E014). The package code is `PKG-{order number}-{MMdd}`. It is part of the captain's job data, and the app's manual entry submits it exactly (DF-012-E004; DF-012-F001). On success the app shows *Pickup verified*, and the job moves to the Picked Up list (DF-012-E001). |
| Source-derived reading | Consistent |
| Next state | Picked Up list (UI-100) |
| Alternative branches | The older endpoint `POST /api/v1/orders/{id}/delivery/pickup?deliveryPersonId=` moves the order to IN_TRANSIT without the captain's scan. The app does not call it (DF-012-E009; DF-012-F005). |
| Error scenarios | Implemented: a wrong code gives the inline message (DS-183). An order cancelled before pickup can still be verified, because the order status is not checked; out for delivery is then refused (DF-012-F008). |
| Screens | UI-098, UI-100 |
| Rules | DR-097, DR-098 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E004, DF-012-E009, DF-012-E014 |
| Findings | DF-012-F001, DF-012-F005, DF-012-F008 |
| Outstanding questions | Q-004 |

### DS-183 · Display failure on the current screen

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Display failure on the current screen — Verification fails |
| Expected system response (Designed) | Inline verification failure is the inline error. Verify Pickup and Enter Customer PIN are candidate triggers (CF-023). (Pictured error, disputed trigger) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: both triggers show an inline error on the current screen and keep the screen open. Pickup: the server says "Failed to verify please try again", and the app's fallback is *Failed to Verify please try again*. Delivery PIN: the server says "Failed to verify please try again or contact Support", and the app's fallback is the same sentence. After two PIN failures, the PIN screen also offers *Contact support* and *Report failure* (DF-012-E004, DF-012-E006). |
| Source-derived reading | Consistent |
| Next state | The same screen, ready for another attempt |
| Alternative branches | After two PIN failures: *Contact support*, or *Report failure* with WRONG_PIN preselected (DF-012-E006). |
| Error scenarios | Implemented: a network error or timeout on delivery is counted as a PIN failure and returns to the PIN stage (DF-012-E006). Unverified: in an Arabic session, the server's English sentence is shown when the server sends one. |
| Screens | UI-098, UI-106, UI-105 |
| Rules | DR-092, DR-100 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E004, DF-012-E006 |
| Findings | DF-012-F003 |
| Outstanding questions | CF-023: which trigger or triggers show the message |

### DS-120 · Open the order

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Open the order |
| Expected system response (Designed) | Picked Up list → Picked-up details (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: a tap on a card opens order details, which read `GET /api/v1/captain/orders/{id}`. The server serves the caller's current and past assignments only (DF-012-E001, DF-012-E005). The details show the customer, the delivery location with a maps action, the items, the total in JOD, the payment method and *Paid* or *Not Paid* (DF-012-E005). |
| Source-derived reading | Consistent |
| Next state | Picked-up details (UI-101) with *Out For Delivery* |
| Alternative branches | From a push, the shell opens first and then the details (DF-012-E003). |
| Error scenarios | Implemented: a load failure shows an error with a retry (exact copy unverified). |
| Screens | UI-100, UI-101 |
| Rules | DR-098 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E001, DF-012-E005 |
| Findings | — |
| Outstanding questions | — |

### DS-121 · Out For Delivery

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Out For Delivery — Picked-up status |
| Expected system response (Designed) | Picked-up details → Out for Delivery list • Alternate evidence: Picked-up details → Out-for-delivery details (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Out For Delivery* calls `POST /api/v1/captain/orders/{id}/out-for-delivery`. The server: (1) requires the pickup photo when photos are required, and a PICKED_UP assignment; (2) refuses while other shared parcels assigned to the captain still await pickup; (3) moves the order to IN_TRANSIT, with a history row naming the captain; (4) sets the courier ID and ends the shared window; (5) pushes ORDER_OUT_FOR_DELIVERY to the customer. If the vendor has already started the delivery, it only updates the assignment (DF-012-E005, DF-012-E011). The details reload in the out-for-delivery state. A cash order stays *Not Paid* (DF-012-E005). |
| Source-derived reading | Consistent |
| Next state | Out-for-delivery details (UI-103); the job is in the Out for Delivery list (UI-102) |
| Alternative branches | The vendor's start-delivery owns the same transition and marks the captain's assignment picked up (DF-012-E005). |
| Error scenarios | Implemented: a refusal is shown in a snackbar with the server message. Offline, the app shows its network message (DF-012-E005). |
| Screens | UI-101, UI-102, UI-103 |
| Rules | DR-078, DR-098 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E005, DF-012-E011 |
| Findings | DF-012-F009 |
| Outstanding questions | — (DR-078 is open under Q-002) |

### DS-122 · Open the order

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Open the order — Picked-up status |
| Expected system response (Designed) | Out for Delivery list → Out-for-delivery details • Alternate evidence: Picked-up details → Out-for-delivery details (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the Out for Delivery chip lists jobs whose order is IN_TRANSIT, and failed jobs still awaiting resolution. Opening one shows the details with *Deliver Order* and *Failed to Deliver* (DF-012-E001, DF-012-E005). The captain's job data carries the customer's phone and address but not the delivery PIN (DF-012-E005). |
| Source-derived reading | Consistent |
| Next state | Out-for-delivery details (UI-103) |
| Alternative branches | A job awaiting resolution shows the resolution panel instead (DS-129). |
| Error scenarios | As DS-120. |
| Screens | UI-102, UI-103, UI-101 |
| Rules | DR-078, DR-098 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E001, DF-012-E005 |
| Findings | — |
| Outstanding questions | — |

### DS-123 · Deliver Order

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Deliver Order — Delivery attempted |
| Expected system response (Designed) | Out-for-delivery details → Delivery verification method (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Deliver Order* opens delivery verification, which reads the job. A home-address order goes straight to *Enter Customer PIN*. A locker order goes to the locker step: scan the locker screen's QR, the door opens, photograph the parcel inside, close the door, confirm. There is no method choice. The screen's own documentation says that no QR is ever given to a home-delivery customer, so no scanner is offered (DF-012-E006, DF-012-E008). |
| Source-derived reading | Partly consistent |
| Next state | *Enter Customer PIN* (home) or the locker step (locker) |
| Alternative branches | An in-person hand-over after a failure uses the PIN screen for both delivery methods (DF-012-E006). |
| Error scenarios | Implemented: a load failure shows an error with a retry (DF-012-E006). |
| Screens | UI-103, UI-104 |
| Rules | DR-098, DR-099, DR-167 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E005, DF-012-E006, DF-012-E008 |
| Findings | DF-012-F004 |
| Outstanding questions | Q-004: QR, PIN or both for home delivery |

### DS-124 · Enter delivery Verification PIN

| Field | Value |
|---|---|
| Actor | Customer → captain (handoff). Implemented: the buyer sees the PIN in Order Details only while a home order is in transit; the captain types it. |
| User action | Enter delivery Verification PIN — PIN chosen instead of QR • Customer PIN branch |
| Expected system response (Designed) | Delivery verification method → Enter Customer PIN (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the PIN is a four-digit number from a secure random generator, created at checkout for home-address orders. It has no expiry and is not rotated. The customer's details endpoint shows it only to the buyer, and only for a home order in transit or at the hand-over step (DF-012-E006, DF-012-E007). The captain's screen has four boxes and a keypad. *Confirm* becomes active at four digits and leads to the delivery photo, then to the server check (DF-012-E006). The general order read `GET /api/v1/orders/{id}` returns the PIN to any token holder (DF-012-E007; DF-012-F002). |
| Source-derived reading | Partly consistent |
| Next state | Delivery photo, then confirmation (DS-125) or the inline failure (DS-126) |
| Alternative branches | None: there is no QR branch (DF-012-F004). |
| Error scenarios | Implemented: an order with no PIN is refused with "This order has no delivery PIN" (DF-012-E006). |
| Screens | UI-104, UI-105 |
| Rules | DR-099, DR-167, DR-069 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E006, DF-012-E007 |
| Findings | DF-012-F002, DF-012-F004 |
| Outstanding questions | Q-004: who may see the PIN, its expiry and its retry limits |

### DS-125 · Confirm

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Confirm — PIN correct. For cash orders the captain must already hold the cash • Cash requires collection first |
| Expected system response (Designed) | Enter Customer PIN → Order successfully delivered (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: after the photo upload, the app calls `POST /api/v1/captain/orders/{id}/deliver` with the PIN. The server requires the order to be IN_TRANSIT and the delivery photo to exist, and compares the PIN exactly. It then: (1) records DELIVERED with "Delivered to customer (PIN verified)"; (2) completes a home order at hand-over; (3) sets a cash-on-delivery order to PAYMENT_CONFIRMED_EXTERNALLY; (4) closes the assignment with the captain's fee (the shipping fee, else the delivery fee, else the configured default); (5) releases the captain if idle; (6) pushes ORDER_DELIVERED (DF-012-E006, DF-012-E015). For a locker order the server checks the door instead of a PIN (DF-012-E008). The app shows a full-screen *Delivery Completed!* with *Package successfully delivered.*. *Finish* returns to the order details, which close to the dashboard with the banner *Order successfully delivered* (DF-012-E006, DF-012-E001). No step asks the captain to collect cash (DF-012-E015). |
| Source-derived reading | Partly consistent |
| Next state | Dashboard with the banner (UI-107) |
| Alternative branches | Locker: the door must report closed and occupied. When the board cannot report, the captain states that the door is closed (DF-012-F006). Hand-over after a failure: the PIN is checked against the delivery or hand-over code (DF-012-E006). |
| Error scenarios | Implemented: a wrong PIN leads to DS-126. An open door or an empty compartment is refused (DF-012-E008). If the request times out after the server delivered, the app returns to the PIN stage, and a retry is refused as "not assigned to you"; the details then show the job as delivered (DF-012-E006). |
| Screens | UI-105, UI-107 |
| Rules | DR-099, DR-101, DR-102, DR-167 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E006, DF-012-E007, DF-012-E008, DF-012-E015 |
| Findings | DF-012-F002, DF-012-F003, DF-012-F005, DF-012-F006, DF-012-F007 |
| Outstanding questions | Q-004 (PIN rules). DR-102 is open under Q-002. |

### DS-126 · Confirm

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Confirm — "في حال فشل التأكد" ("if verification fails") |
| Expected system response (Designed) | Enter Customer PIN → Inline verification failure (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: a wrong PIN leaves the order IN_TRANSIT, and the server returns an error. The app shows the error inline on the PIN screen. After two failures it also offers *Contact support* and *Report failure* (WRONG_PIN). The server keeps no attempt count. The delivery photo, uploaded before the check, stays on the assignment (DF-012-E006, DF-012-E014). |
| Source-derived reading | Consistent |
| Next state | The PIN screen with the inline message |
| Alternative branches | *Report failure* opens the failure form with WRONG_PIN preselected (DS-127). |
| Error scenarios | Implemented: the number of attempts is unlimited (DF-012-F003). |
| Screens | UI-105, UI-106 |
| Rules | DR-100 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E006, DF-012-E014 |
| Findings | DF-012-F003 |
| Outstanding questions | CF-023 (message trigger); Q-004 (retry limits) |

### DS-127 · Failed to Deliver

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Failed to Deliver — Unable to deliver |
| Expected system response (Designed) | Out-for-delivery details → Original failure form (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Failed to Deliver* on the out-for-delivery details opens the failure screen. It holds seven reasons (Customer unavailable, Customer refused, Wrong address, Wrong PIN, Locker not working, Package damaged, Other), a notes field (required for Other), the *Before proceeding* checklist with call shortcuts, and one acknowledgement. Submit is active only with a reason and the acknowledgement (DF-012-E010). The layout follows the revised design (UI-109, UI-110), not the original five-reason form (UI-108). |
| Source-derived reading | Partly consistent |
| Next state | The failure screen |
| Alternative branches | Also reached from the PIN screen after two failures and from the locker step, with a reason preselected (DF-012-E006). |
| Error scenarios | Implemented: if the contact numbers fail to load, the call shortcuts are unavailable; submission is not blocked (DF-012-E010). |
| Screens | UI-103, UI-108 |
| Rules | DR-098, DR-103, DR-168, DR-169 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E005, DF-012-E010 |
| Findings | — |
| Outstanding questions | CF-008 (which form and reasons); Q-013 (steps before failure) |

### DS-129 · Submit / Confirm Delivery Failure

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Submit / Confirm Delivery Failure — Order presumably listed as "Failed" in UI-111 • Failure branch |
| Expected system response (Designed) | Original failure form → unverified destination • Alternate evidence: Original failure form → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: submit posts the reason, the notes and `keepCustody: true`. The server records DELIVERY_FAILED in the history as "reason: notes", stores the reason, and pushes "Delivery failed: <reason>" to the customer. A captain holding the parcel keeps the job as *Delivery issue* in the Out for Delivery list. The captain then chooses: hand over in person, return to the store, or support. Return to the store ends the job, which then appears as Failed in Order History. A captain who had not picked up the parcel loses the job at once (DF-012-E010). The acknowledgement is neither sent nor stored (DF-012-E010). |
| Source-derived reading | Partly consistent |
| Next state | Order details with the resolution panel; Failed in Order History after resolution (DF-012-E001) |
| Alternative branches | A failure reported before pickup moves the order to DELIVERY_FAILED, closes the job and releases the captain. The case appears as an administrator delivery exception (DF-012-E010). |
| Error scenarios | Implemented: a repeated submission is ignored. An order that is not ASSIGNED_TO_DELIVERY or IN_TRANSIT is refused, for example a cancelled one (DF-012-F008). |
| Screens | UI-108 |
| Rules | DR-103, DR-104, DR-168, DR-169 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E001, DF-012-E010 |
| Findings | DF-012-F008 |
| Outstanding questions | Q-013: what follows a failure and where the order is listed |

### DS-128 · Compare delivery failure forms

| Field | Value |
|---|---|
| Actor | Design reference |
| User action | Compare delivery failure forms — Arrows point from the original to the revised English and Arabic (UI-110) versions |
| Expected system response (Designed) | Original failure form, English failure checklist and فشل التسليم (English translation: "Delivery failure") • Arabic checklist are alternative failure layouts. This record compares the forms. (Design variants) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: one failure screen serves both languages. It combines the seven reasons of the Arabic revision with the checklist and acknowledgement of the English revision, plus a notes field. The original form's five-reason layout is not used (DF-012-E010). |
| Source-derived reading | Partly consistent |
| Next state | Not applicable (design comparison) |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-108, UI-109, UI-110 |
| Rules | DR-103, DR-168, DR-169 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E010 |
| Findings | — |
| Outstanding questions | CF-008 |

### DS-360 · Select a reason for failure

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Select a reason for failure — Delivery could not be completed |
| Expected system response (Designed) | English failure checklist → English failure checklist (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the reasons are a single choice of seven codes, and the server's enumeration holds the same seven. Notes are required for Other in both the app and the server (DF-012-E010). The English design lists five reasons; the build shows seven in both languages. |
| Source-derived reading | Partly consistent |
| Next state | The same screen, with a reason selected |
| Alternative branches | A reason preselected when the form is opened from the PIN or locker step. |
| Error scenarios | Implemented: submitting Other without notes marks the notes field (DF-012-E010). |
| Screens | UI-109 |
| Rules | DR-168 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E010 |
| Findings | — |
| Outstanding questions | CF-008 |

### DS-361 · Acknowledge troubleshooting steps and confirm delivery failure

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Acknowledge troubleshooting steps and confirm delivery failure — Before confirming |
| Expected system response (Designed) | English failure checklist → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the checklist lists three steps with call shortcuts: contact the recipient and hand over in person; contact the source and return the parcel; contact app support. One box, *Yes, I have completed these steps.*, must be ticked before Submit is active. The tick exists in the app only; the request carries no acknowledgement, so the server does not record it (DF-012-E010). |
| Source-derived reading | Consistent |
| Next state | Confirm the failure (DS-129) |
| Alternative branches | — |
| Error scenarios | Implemented: without a recipient or source phone, the shortcut shows that the phone is unavailable (DF-012-E010). |
| Screens | UI-109 |
| Rules | DR-169 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-012-E010 |
| Findings | — |
| Outstanding questions | Q-013: required steps, and whether the acknowledgement must be recorded |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-115 | UI-094 | Design 4505:916 | Dashboard: Online, Today Overview, Today's Orders, "Scan to Pick Up". tabs Dashboard / Orders / Earnings / Profile: Primary screen | Approve | Unverified | Partially Collected | DF-012-E001 | Source-derived: the availability pill; Today Overview with Assigned, Picked Up, Out for Delivery and earnings in JOD; today's orders with *Scan to Pick Up*; tabs Dashboard, Orders, Earnings, Profile. The dashboard also shows dispatch-request and service-job cards that the design does not depict. The approval covers the designed content. |
| DS-115 | UI-095 | Design 4505:837 | "Waiting for shared orders" with countdown: Loading state | Notes only | Unverified | Partially Collected | DF-012-E003 | Source-derived: a countdown ring, opened from the *Waiting for shared order* pill. What "contracted vendors" means is open (DR-096). |
| DS-116 | UI-095 | Design 4505:837 | "Waiting for shared orders" with countdown: Loading state | Notes only | Unverified | Partially Collected | DF-012-E003 | Source-derived: the screen does not react to a match and keeps counting to the original end. The push is the only signal. |
| DS-116 | UI-096 | Design 4455:256 | Lock-screen push "New shared order added! Order #… has been added to your trip.": Reference image (mock) | Notes only | Unverified | Partially Collected | DF-012-E003 | Source-derived: the push reads "New shared order added!" / "An order has been added to your trip.". The default text has no order number, unlike the mock; whether a server template adds it is unverified. The decline option is open (Q-012). |
| DS-117 | UI-095 | Design 4505:837 | "Waiting for shared orders" with countdown: Loading state | Approve | Unverified | Partially Collected | DF-012-E003 | Source-derived: at zero the screen reads the status again and returns to the dashboard. |
| DS-117 | UI-097 | Design 4505:1807 | Orders list "Assigned". cards "Delivery Assigned" with "Scan to Pick Up": Primary screen | Approve | Unverified | Partially Collected | DF-012-E001 | Source-derived: the Assigned chip lists Delivery Assigned jobs, each with *Scan to Pick Up*. |
| DS-118 | UI-097 | Design 4505:1807 | Orders list "Assigned". cards "Delivery Assigned" with "Scan to Pick Up": Primary screen | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E004 | Source-derived: the card's *Scan to Pick Up* opens Verify Pickup and passes the package code. |
| DS-118 | UI-098 | Design 4505:1499 | "Verify Pickup — Scan the package QR code or enter the package PIN": Primary screen | Notes only | Unverified | Partially Collected | DF-012-E004 | Source-derived: title, subtitle, pickup photo card, scanner and *Enter package PIN*. What the package PIN is remains open (Q-004; DF-012-F001). |
| DS-118 | UI-099 | Design 5306:1103 | Verify Pickup as a running-build screenshot (adds info icon, flash, gallery buttons): Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-012-E004 | Source-derived: the scanner has torch and gallery buttons, which matches the handoff's description of this reference; the info icon was not traced. Reference image only; no visual claim. |
| DS-119 | UI-098 | Design 4505:1499 | "Verify Pickup — Scan the package QR code or enter the package PIN": Primary screen | Notes only | Unverified | Partially Collected | DF-012-E004 | Source-derived: a code that equals or contains the package code is accepted, and *Pickup verified* is shown (DF-012-F001). |
| DS-119 | UI-100 | Design 4505:1958 | Orders list "Picked Up": State variant | Approve | Unverified | Partially Collected | DF-012-E001 | Source-derived: the job moves to the Picked Up chip. |
| DS-183 | UI-098 | Design 4505:1499 | "Verify Pickup — Scan the package QR code or enter the package PIN": Primary screen | Notes only | Unverified | Partially Collected | DF-012-E004 | Source-derived: an inline error with the server's text, or the fallback *Failed to Verify please try again*. The screen stays open (CF-023). |
| DS-183 | UI-106 | Design 4505:2743, Design 4505:1808 | "Failed to verify please try again or contact Support": Message state (error) | Notes only | Unverified | Partially Collected | DF-012-E004, DF-012-E006 | Source-derived: the pictured sentence is the delivery-PIN failure text. The pickup failure uses a shorter sentence without "contact Support" (CF-023). |
| DS-183 | UI-105 | Design 4505:2272 | "Enter Customer PIN — Enter the 4-digit PIN provided by the customer" — Confirm: Primary screen | Notes only | Unverified | Partially Collected | DF-012-E006 | Source-derived: the error appears under the PIN boxes; escalation actions follow after two failures. |
| DS-120 | UI-100 | Design 4505:1958 | Orders list "Picked Up": State variant | Approve | Unverified | Partially Collected | DF-012-E001 | Source-derived: a tap on a card opens the details. |
| DS-120 | UI-101 | Design 4505:2065 | "Order Details" — Picked Up. button "Out For Delivery": Primary screen | Approve | Unverified | Partially Collected | DF-012-E005 | Source-derived: customer, location with maps, items, total in JOD, payment method, *Paid* or *Not Paid*, and *Out For Delivery*. |
| DS-121 | UI-101 | Design 4505:2065 | "Order Details" — Picked Up. button "Out For Delivery": Primary screen | Approve | Unverified | Partially Collected | DF-012-E005 | Source-derived: *Out For Delivery* calls the server. It is refused until the pickup photo exists and the other shared parcels are picked up. |
| DS-121 | UI-102 | Design 4505:1809, Design 4505:1891, Design 4505:1833 | Orders list "Out for Delivery": State variant | Approve | Unverified | Partially Collected | DF-012-E001 | Source-derived: the job moves to the Out for Delivery chip. |
| DS-121 | UI-103 | Design 4505:1938 | "Order Details" — Out for Delivery. buttons "Deliver Order" / "Failed to Deliver": State variant | Approve | Unverified | Partially Collected | DF-012-E005 | Source-derived: the details reload with *Deliver Order* and *Failed to Deliver*. |
| DS-122 | UI-102 | Design 4505:1809, Design 4505:1891, Design 4505:1833 | Orders list "Out for Delivery": State variant | Approve | Unverified | Partially Collected | DF-012-E001 | Source-derived: the list also holds failed jobs that await resolution. |
| DS-122 | UI-103 | Design 4505:1938 | "Order Details" — Out for Delivery. buttons "Deliver Order" / "Failed to Deliver": State variant | Approve | Unverified | Partially Collected | DF-012-E005 | Source-derived: as at DS-121. |
| DS-122 | UI-101 | Design 4505:2065 | "Order Details" — Picked Up. button "Out For Delivery": Primary screen | Approve | Unverified | Partially Collected | DF-012-E005 | Source-derived: alternate evidence; the picked-up details before the trip starts. |
| DS-123 | UI-103 | Design 4505:1938 | "Order Details" — Out for Delivery. buttons "Deliver Order" / "Failed to Deliver": State variant | Approve | Unverified | Partially Collected | DF-012-E005 | Source-derived: *Deliver Order* opens delivery verification. |
| DS-123 | UI-104 | Design 4505:2151 | "Choose a delivery verification method — Scan the QR code or enter the Verification PIN": Primary screen | Notes only | Confirmed Mismatch | Verified | DF-012-E006 | Source-derived: there is no method-choice screen. A home order goes straight to the PIN; a locker order goes to the locker scan. Basis: source-derived; build 19 equivalence unproven (DF-012-F004). |
| DS-124 | UI-104 | Design 4505:2151 | "Choose a delivery verification method — Scan the QR code or enter the Verification PIN": Primary screen | Notes only | Confirmed Mismatch | Verified | DF-012-E006 | Source-derived: same root cause; the PIN is imposed, not chosen (DF-012-F004). |
| DS-124 | UI-105 | Design 4505:2272 | "Enter Customer PIN — Enter the 4-digit PIN provided by the customer" — Confirm: Primary screen | Notes only | Unverified | Partially Collected | DF-012-E006 | Source-derived: four boxes, a keypad and *Confirm*, active at four digits. Who may see the PIN, and the retry limits, are open (Q-004). |
| DS-125 | UI-105 | Design 4505:2272 | "Enter Customer PIN — Enter the 4-digit PIN provided by the customer" — Confirm: Primary screen | Notes only | Unverified | Partially Collected | DF-012-E006 | Source-derived: *Confirm* leads to the delivery photo, then the server check. There is no cash prompt (DF-012-F007). |
| DS-125 | UI-107 | Design 4505:2547 | Dashboard with "Order successfully delivered": State variant | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E006 | Source-derived: an intermediate *Delivery Completed!* screen, then the dashboard with the banner *Order successfully delivered*, when the order was opened from the captain shell. |
| DS-126 | UI-105 | Design 4505:2272 | "Enter Customer PIN — Enter the 4-digit PIN provided by the customer" — Confirm: Primary screen | Notes only | Unverified | Partially Collected | DF-012-E006, DF-012-E014 | Source-derived: an inline error after a wrong PIN; attempts are unlimited (DF-012-F003). |
| DS-126 | UI-106 | Design 4505:2743, Design 4505:1808 | "Failed to verify please try again or contact Support": Message state (error) | Notes only | Unverified | Partially Collected | DF-012-E006 | Source-derived: the server text equals the pictured sentence. Trigger scope is open (CF-023). |
| DS-127 | UI-103 | Design 4505:1938 | "Order Details" — Out for Delivery. buttons "Deliver Order" / "Failed to Deliver": State variant | Approve | Unverified | Partially Collected | DF-012-E005 | Source-derived: *Failed to Deliver* opens the failure screen. |
| DS-127 | UI-108 | Design 4560:746 | "Faild to Deliver — What went wrong?" five reasons, Add notes, Submit: Primary screen | Notes only | Unverified | Partially Collected | DF-012-E010 | Source-derived: the build follows the revised form, with seven reasons, notes, the checklist and the acknowledgement (CF-008). |
| DS-129 | UI-108 | Design 4560:746 | "Faild to Deliver — What went wrong?" five reasons, Add notes, Submit: Primary screen | Notes only | Unverified | Partially Collected | DF-012-E010 | Source-derived: submit records the failure, and the job waits as *Delivery issue* until it is resolved. |
| DS-128 | UI-108 | Design 4560:746 | "Faild to Deliver — What went wrong?" five reasons, Add notes, Submit: Primary screen | Notes only | Unverified | Partially Collected | DF-012-E010 | Source-derived: the original form is not used in the build (CF-008). |
| DS-128 | UI-109 | Design 5181:1132 | "Failed to Deliver" revised: reasons, "Before proceeding" checklist, confirmation tick, "Confirm Delivery Failure": Reference image (revised mock, EN) | Notes only | Unverified | Partially Collected | DF-012-E010 | Source-derived: the checklist and the acknowledgement are implemented; the reasons follow the Arabic seven. |
| DS-128 | UI-110 | Design 5181:1131 | "فشل التسليم" (English translation: "Delivery failure") revised Arabic version with seven reasons: Reference image (revised mock, AR) | Notes only | Unverified | Partially Collected | DF-012-E010 | Source-derived: Arabic strings exist for the seven reasons. Generated mock; no visual claim. |
| DS-360 | UI-109 | Design 5181:1132 | "Failed to Deliver" revised: reasons, "Before proceeding" checklist, confirmation tick, "Confirm Delivery Failure": Reference image (revised mock, EN) | Notes only | Unverified | Partially Collected | DF-012-E010 | Source-derived: a single choice of seven reasons; Other requires notes. |
| DS-361 | UI-109 | Design 5181:1132 | "Failed to Deliver" revised: reasons, "Before proceeding" checklist, confirmation tick, "Confirm Delivery Failure": Reference image (revised mock, EN) | Notes only | Unverified | Partially Collected | DF-012-E010 | Source-derived: three steps with call shortcuts and one acknowledgement. The acknowledgement exists in the app only. |

### Screen observations

No DF-012 screen was observed in build 19, so this review makes no visual or runtime claim. Source-derived points for the runtime pass:

- **Language.** Every captain string exists in English and Arabic. The inline verification errors prefer the server's message, which is in English. Unverified: in an Arabic session, the English sentence would appear. DF-008-F005 records the same pattern on the order confirmation.
- **Feedback.** The app treats a network error or timeout during delivery as a PIN failure: it counts it towards escalation and returns to the PIN stage. A captain may then read a connection problem as a wrong PIN (DF-012-E006).
- **Waiting screen.** After a match, the countdown keeps running until its original end. The captain learns of the new order only from the push or after the countdown (DF-012-E003).
- **Delivered banner.** The banner appears only when the details were opened from the captain shell. From a push, the shell is rebuilt underneath, and the result of the details screen is not awaited (DF-012-E001, DF-012-E003).
- **Contact data.** After delivery or failure, the captain keeps the customer's phone number in the job history. Only a job taken away from the captain hides it (DF-012-E005). The retention period is a policy question; it is noted in section 15 and recorded as DF-013-F004, where the history screens belong.
- **Accessibility.** Not traced. The PIN keypad and the scanner buttons need a screen-reader check in the runtime pass.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-078 · The cash-order note keeps the payment status at “Not Paid” until the captain confirms delivery.

| Field | Value |
|---|---|
| Requirement | The cash-order note keeps the payment status at “Not Paid” until the captain confirms delivery. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor and captain; when The order uses cash on delivery |
| Enforced at | Server (payment status on the order); client (the *Paid* or *Not Paid* chip in the captain's order details) |
| Implementation behaviour | Implemented: a cash order stays unpaid until the captain's delivery confirmation sets PAYMENT_CONFIRMED_EXTERNALLY. The job's paid flag and the details chip show *Not Paid* until then (DF-012-E005, DF-012-E015). |
| User-facing behaviour | Unverified at runtime. Implemented: the total in JOD, the method *Cash on delivery* and the *Not Paid* chip. |
| Exceptions | The older delivered endpoint completes an order without setting the payment (DF-012-F005). An administrator delivery action sets cash orders paid on its own path (DF-012-E015). |
| Consistency | Consistent with the second sentence of DR-102. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E005, DF-012-E015 |
| Rationale | The rule is clear. When a cash order counts as paid is a commercial decision under [Q-002](../QUESTIONS_AND_CONFLICTS.md#q-002), which is drafted but not decided; its draft answer is "when the captain records collection". |
| Findings | DF-012-F007 |

### DR-092 · A verification annotation describes an inline failure message. The applicable transaction remains open.

| Field | Value |
|---|---|
| Requirement | A verification annotation describes an inline failure message. The applicable transaction remains open. |
| Supporting evidence | Handoff: Uncertain interpretation · UI presentation · Approval pending; actor Captain; when Verification result / Verification fails |
| Enforced at | Client (inline error); server (a refusal leaves the assignment and order unchanged) |
| Implementation behaviour | Implemented: a refused pickup code or PIN changes no state. The app shows the error inline and keeps the screen open for another attempt (DF-012-E004, DF-012-E006). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | A network error during delivery is shown and counted as a PIN failure (DF-012-E006). |
| Consistency | Matches DR-100 for the PIN screen. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E004, DF-012-E006 |
| Rationale | Which verifications show the message is CF-023. The retry limit that should end an open transaction is Q-004. Neither is decided. |
| Findings | DF-012-F003 |

### DR-095 · The captain dashboard shows online status, today's counts (Assigned, Picked Up, Out for Delivery), earnings in JOD, today's orders and "Scan to Pick Up". The tab bar is Dashboard / Orders / Earnings / Profile.

| Field | Value |
|---|---|
| Requirement | The captain dashboard shows online status, today's counts (Assigned, Picked Up, Out for Delivery), earnings in JOD, today's orders and "Scan to Pick Up". The tab bar is Dashboard / Orders / Earnings / Profile. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain opens the dashboard |
| Enforced at | Client; the counts and earnings come from `GET /api/v1/captain/me` |
| Implementation behaviour | Implemented: every designed element is present. The server counts today's assignments across all of the captain's teams (DF-012-E001). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | The dashboard adds dispatch-request and service-job cards that are not in the design (DF-012-E001). |
| Consistency | Consistent with UI-094. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E001 |
| Rationale | The handoff anchor (UI-094 description) was examined. No linked Q or CF affects the designed content. Q-018 (which extra features are in scope) concerns the two extra cards, not the designed elements. |
| Findings | — |

### DR-096 · The waiting screen and note describe a countdown while checking other contracted vendors for a matching order. A match is assigned to the same captain and triggers a notification.

| Field | Value |
|---|---|
| Requirement | The waiting screen and note describe a countdown while checking other contracted vendors for a matching order. A match is assigned to the same captain and triggers a notification. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor Vendor and captain; when A contracted vendor assigns an order while shared delivery is enabled |
| Enforced at | Server (vendor delivery settings, scheduled matcher); client (countdown) |
| Implementation behaviour | Implemented: the window length is set per vendor. The matcher considers any other vendor with shared delivery on whose shop lies within the smaller of the two radii. It assigns one order to the same captain and sends a push (DF-012-E003). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | The code has no contract relation between vendors, and the partner vendor is not asked per order. The destination is not considered. The waiting screen does not reflect a match. There is no decline (DF-012-E003). |
| Consistency | The shared order's cash and customer contact pass to another vendor's captain (DF-012-F007). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E003 |
| Rationale | "Contracted vendors" is not defined, and the rule's product decision (Q-012, whether the captain may decline) has no shared record yet. |
| Findings | DF-012-F009 |

### DR-097 · Pickup is verified by scanning the package QR code or entering the package PIN.

| Field | Value |
|---|---|
| Requirement | Pickup is verified by scanning the package QR code or entering the package PIN. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain starts pickup verification |
| Enforced at | Server (`verifyPickup`); client (scanner and manual entry) |
| Implementation behaviour | Implemented: a scan of the label QR or a typed package code; the server checks it (DF-012-E004). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | The package code is the label's tracking number. It is sent to the captain's app and is predictable (DF-012-F001). |
| Consistency | The rule as stated is implemented. What the "package PIN" must prove is undefined. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E004 |
| Rationale | What the package PIN is, who issues it and who may know it is Q-004. |
| Findings | DF-012-F001 |

### DR-098 · The captain screens depict Delivery Assigned, Picked Up and Out for Delivery. A picked-up order offers Out For Delivery. An out-for-delivery order offers Deliver Order and Failed to Deliver.

| Field | Value |
|---|---|
| Requirement | The captain screens depict Delivery Assigned, Picked Up and Out for Delivery. A picked-up order offers Out For Delivery. An out-for-delivery order offers Deliver Order and Failed to Deliver. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain views a delivery assignment or changes its status |
| Enforced at | Server (the captain status is derived from the assignment and the order; each transition checks its own preconditions); client (actions by status) |
| Implementation behaviour | Implemented: the three designed statuses and their actions are present. The build adds *Delivery issue*, *Delivered*, *Failed* and *Unassigned* (DF-012-E001, DF-012-E005). The vendor can also start the delivery. A captain can report a failure before pickup. The order transition table is not applied to captain transitions or to cancellation (DF-012-E012). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | A cancelled order keeps showing as picked up or assigned to the captain (DF-012-F008). |
| Consistency | Consistent for the designed states. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E001, DF-012-E005, DF-012-E012 |
| Rationale | The rule's product decision is Q-007: the canonical state machine and the authorized actor for each change. It has no shared record and is undecided. It decides whether the vendor's start, the failure before pickup and cancellation in transit are allowed. |
| Findings | DF-012-F008, DF-012-F009 |

### DR-099 · Delivery verification offers a QR scan or the customer PIN.

| Field | Value |
|---|---|
| Requirement | Delivery verification offers a QR scan or the customer PIN. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Deliver Order pressed |
| Enforced at | Client (delivery screen stages) and server (`deliver` accepts only the exact PIN for home orders) |
| Implementation behaviour | Implemented: home orders offer the PIN only. Locker orders offer a scan of the locker screen's QR, not a customer QR (DF-012-E006, DF-012-E008). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | — |
| Consistency | Contradicts UI-104 for home delivery. The code declares that the product gives home customers no QR. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-012-E006 |
| Rationale | Basis: source-derived; build 19 equivalence unproven; confidence Medium. Whether the design should keep the QR is Q-004. |
| Findings | DF-012-F004 |

### DR-100 · The pictured inline message reads “Failed to verify please try again or contact Support”. Its trigger is disputed.

| Field | Value |
|---|---|
| Requirement | The pictured inline message reads “Failed to verify please try again or contact Support”. Its trigger is disputed. |
| Supporting evidence | Handoff: Uncertain interpretation · UI presentation · Approval pending; actor Captain; when Verification fails |
| Enforced at | Server message, with an app fallback |
| Implementation behaviour | Implemented: the delivery-PIN refusal uses exactly the pictured sentence. The pickup refusal uses "Failed to verify please try again" (DF-012-E004, DF-012-E006). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | — |
| Consistency | Both candidate triggers are implemented, with two wordings. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E004, DF-012-E006 |
| Rationale | The trigger is CF-023, which is undecided. |
| Findings | — |

### DR-101 · A successful delivery returns the captain to the dashboard with "Order successfully delivered".

| Field | Value |
|---|---|
| Requirement | A successful delivery returns the captain to the dashboard with "Order successfully delivered". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Verification succeeds |
| Enforced at | Client |
| Implementation behaviour | Implemented: an intermediate *Delivery Completed!* screen, then the dashboard with the banner *Order successfully delivered* (DF-012-E001, DF-012-E006). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | No banner when the order was opened from a push (section 4, Screen observations). |
| Consistency | Partly consistent, because of the extra screen. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E001, DF-012-E006 |
| Rationale | The handoff anchor (UI-107) was examined. Q-007 (the state machine) does not affect the confirmation message, and no linked Q or CF does. |
| Findings | — |

### DR-102 · The cash-delivery annotation instructs the captain to collect the money before confirming. It says confirmation changes the payment status to paid.

| Field | Value |
|---|---|
| Requirement | The cash-delivery annotation instructs the captain to collect the money before confirming. It says confirmation changes the payment status to paid. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Captain; when Payment method cash / Cash requires collection first |
| Enforced at | Server (the payment status is set at delivery) |
| Implementation behaviour | Implemented: confirmation sets a cash order to PAYMENT_CONFIRMED_EXTERNALLY. No step asks for or records the collection, and no amount or collector is stored (DF-012-E006, DF-012-E015). |
| User-facing behaviour | Unverified at runtime. The details show the total and *Not Paid* before delivery. |
| Exceptions | The older delivered endpoint does not set the payment (DF-012-F005). |
| Consistency | Partly consistent: the second sentence is implemented, the first is not. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E006, DF-012-E015 |
| Rationale | What makes a cash order paid, and how captain cash is reconciled, is [Q-002](../QUESTIONS_AND_CONFLICTS.md#q-002), which is undecided. |
| Findings | DF-012-F007 |

### DR-103 · The delivery-failure form requests a reason and includes a notes field in one layout.

| Field | Value |
|---|---|
| Requirement | The delivery-failure form requests a reason and includes a notes field in one layout. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain opens the delivery-failure form |
| Enforced at | Client and server (a reason is required; notes are required for Other) |
| Implementation behaviour | Implemented: a reason is required and notes are optional, except for Other, on both sides (DF-012-E010). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | — |
| Consistency | Consistent; the layout also carries the revised checklist. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E010 |
| Rationale | Which form ships is CF-008, and the required steps are Q-013. Both are undecided. |
| Findings | — |

### DR-104 · Order history can be filtered by All, Delivered and Failed.

| Field | Value |
|---|---|
| Requirement | Order history can be filtered by All, Delivered and Failed. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain opens Order History |
| Enforced at | Client (filters on the history list returned by the server) |
| Implementation behaviour | Implemented: the Order History chip has All, Delivered and Failed filters (DF-012-E001). |
| User-facing behaviour | Unverified at runtime. UI-111 itself is assessed in DF-013. |
| Exceptions | A failed job that the captain still holds appears in Out for Delivery, not History, until it is resolved (DS-129). |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E001 |
| Rationale | The rule is clear. Q-018 (navigation scope) does not affect the filter set, and no linked Q or CF does. |
| Findings | — |

### DR-167 · The customer PIN input specifies four digits.

| Field | Value |
|---|---|
| Requirement | The customer PIN input specifies four digits. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Captain; when Captain chooses PIN verification on delivery |
| Enforced at | Server (four-digit PIN at checkout, exact comparison); client (four boxes) |
| Implementation behaviour | Implemented: four digits from a secure random generator, compared exactly, with no server attempt limit (DF-012-E006, DF-012-E014). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | The hand-over PIN after a failure is also four digits (DF-012-E006). |
| Consistency | Consistent with UI-105. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E006, DF-012-E014 |
| Rationale | A four-digit code is safe only with attempt limits and limited exposure. Both are Q-004 matters (DF-012-F002, DF-012-F003). |
| Findings | DF-012-F002, DF-012-F003 |

### DR-168 · The English mock lists customer refusal, wrong address, nonworking locker, damaged package and Other. Arabic adds absent customer and invalid verification code.

| Field | Value |
|---|---|
| Requirement | The English mock lists customer refusal, wrong address, nonworking locker, damaged package and Other. Arabic adds absent customer and invalid verification code. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Captain; when Captain opens the reason list after a failed delivery |
| Enforced at | Client list and server enumeration |
| Implementation behaviour | Implemented: the seven reasons of the Arabic mock in both languages (DF-012-E010). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | — |
| Consistency | Matches the Arabic revision; differs from the English mock. |
| Design decision | Reject |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E010 |
| Rationale | The design versions conflict (CF-008); no mismatch can be judged until it is decided. |
| Findings | — |

### DR-169 · The revised checklist asks the captain to contact the recipient, coordinate with the sender/vendor and contact support if unresolved, then acknowledge completion before confirming failure.

| Field | Value |
|---|---|
| Requirement | The revised checklist asks the captain to contact the recipient, coordinate with the sender/vendor and contact support if unresolved, then acknowledge completion before confirming failure. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Captain; when Captain prepares to submit the revised failure checklist |
| Enforced at | Client only |
| Implementation behaviour | Implemented: three steps with call shortcuts and one acknowledgement that gates Submit. The acknowledgement is not sent to or stored by the server (DF-012-E010). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | — |
| Consistency | Consistent with UI-109 in the app. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E010 |
| Rationale | Whether the acknowledgement must be recorded, and the exact steps, are Q-013. |
| Findings | — |

### DR-069 · The shop instructions direct an address-delivery customer to give the PIN from Order Details to the captain.

| Field | Value |
|---|---|
| Requirement | The shop instructions direct an address-delivery customer to give the PIN from Order Details to the captain. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer and captain; when Captain is delivering an order to an address |
| Enforced at | Server (the details endpoint gates the PIN to the buyer in transit); client (captain PIN entry) |
| Implementation behaviour | Implemented: the buyer sees the PIN in Order Details for a home order in transit, and the captain enters it. The general order read also returns it to any token holder (DF-012-E006, DF-012-E007). |
| User-facing behaviour | Unverified at runtime. The customer side is assessed in DF-008 and DF-013. |
| Exceptions | Gift orders: the hand-over code belongs to the recipient (DF-012-E007). |
| Consistency | Partly consistent: the PIN is not confined to Order Details (DF-012-F002). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-012-E006, DF-012-E007 |
| Rationale | The rule's product decisions are Q-002 (drafted) and Q-019 (no shared record). Who may see the PIN is Q-004. |
| Findings | DF-012-F002 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | In the source, captains can complete pickup, delivery and failure, with photo proofs and a resolution path. Three exposures protect revenue and trust poorly. The home-delivery PIN can be read through an open order read, so the hand-over proof is void. Cash orders become paid on the captain's confirmation, with no collection record. A cancellation in transit leaves the parcel with the captain and no recorded return. Shared delivery puts a partner vendor's order, customer contact and cash with another vendor's captain, without a per-order agreement or settlement. | DF-012-E003, DF-012-E007, DF-012-E012, DF-012-E015 | DF-012-F002, DF-012-F007, DF-012-F008, DF-012-R03 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The flow joins DF-009 upstream and DF-013 downstream. It adds a resolution step and a locker delivery path that the DF-012 design does not show. Gaps against the design: no home-delivery QR (DR-099); the failure form follows the revised design (CF-008); "contracted vendors" is undefined; there is no decline (Q-012); the actor for each transition is open (Q-007). | DF-012-E003, DF-012-E006, DF-012-E010 | DF-012-F004, DF-012-R05 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Actions follow the job status. The scanner has a manual entry; errors are inline; escalation is offered after two PIN failures; a delivered banner closes the loop. Friction: the waiting screen ignores a match; network errors count as PIN failures; server English text may appear in Arabic sessions (Unverified); an extra completion screen precedes the dashboard. | DF-012-E001, DF-012-E003, DF-012-E006 | DF-012-R06 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | The captain endpoints take identity from the token and the assignment. Proof photos are scoped to the assigned captain, the store owner and administrators, and are stored outside the public uploads, so SYS-F014 does not apply here. Weaknesses: the PIN is disclosed; the pickup code is known to the captain; there are no attempt limits; older endpoints trust the request; the locker gate accepts a missing statement; cancellation does not reach the delivery flow; transitions are not serialized. All traffic is exposed to SYS-F001 and SYS-F002. A shared device keeps the server session after sign-out (DF-031-F005). | DF-012-E002, DF-012-E004, DF-012-E007, DF-012-E008, DF-012-E009, DF-012-E011, DF-012-E013 | DF-012-F001, DF-012-F002, DF-012-F003, DF-012-F005, DF-012-F006, DF-012-F009, SYS-F001, SYS-F002 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Failed orders appear as administrator delivery exceptions. Vendors can replace or unassign a captain until delivery. Cash held by captains is not reconciled in the system. A cancelled-in-transit job needs administrator or engineering repair. A door spent by another party needs support. The matrix records no CMS page for captain jobs. The configuration values that govern photos, the board and fees are unknown. | DF-012-E010, DF-012-E012, DF-012-E015 | DF-012-F007, DF-012-F008, DF-012-R04 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One hand-over credential design: server-held, attempt-limited codes that only the right party sees, for pickup (label secret), home delivery (customer PIN or QR) and the locker leg (server-side code). | DF-012-E004, DF-012-E006, DF-012-E007, DF-012-E014 | DF-012-R01 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry, so runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-012). No captain screen was reached. |
| Entry point | The captain shell (account switched to the captain view) → Dashboard tab and Orders tab. A push for an assignment or a shared order opens the order details. |
| Evidence still needed | (1) An approved non-production backend. (2) A fictional vendor with shared delivery on, and a partner vendor within its radius. (3) A fictional active captain. (4) Fictional home and locker orders, for cash and transfer, with printed labels. (5) A simulated locker board; no live board may be used. (6) A fictional customer account to read the PIN. (7) Runs in English and Arabic, and offline and timeout cases. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-115 | Figma | Unverified: Figma unavailable (D06); nodes Design 4505:916 and 4505:837 kept | — | — | — | — |
| DS-115 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-115 | Backend | [`assignCaptain` OrderDeliveryFlowService.kt:113-208](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L113-L208) | `assignCaptain` | 113-208 | Row lock; vendor, status and availability checks; shared window or BUSY; push; history row | DF-012-E002 |
| DS-115 | Backend | [`requireUserId` CaptainControllers.kt:52-53](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L52-L53) | `requireUserId` | 52-53 | Every captain endpoint takes the identity from the token | DF-012-E002 |
| DS-115 | Backend | [`activeMemberships` CaptainOrderService.kt:965-979](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L965-L979) | `activeMemberships` | 965-979 | No captain profile, or none active: unauthorized | DF-012-E002 |
| DS-115 | Backend | [`findAssignment` CaptainOrderService.kt:1031-1045](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1031-L1045) | `findAssignment` | 1031-1045 | The assignment must belong to one of the caller's memberships | DF-012-E002 |
| DS-115 | DB | [`order_captain_assignments` V96__delivery_flow_enhancement.sql:97-107](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L97-L107) | `order_captain_assignments` | 97-107 | Assignment table; non-unique indexes | DF-012-E002 |
| DS-115 | Flutter | [`_buildDashboardTab` captain_home_screen.dart:486-515](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L486-L515) | `_buildDashboardTab` | 486-515 | Banner, header, overview, extra cards, today's orders | DF-012-E001 |
| DS-115 | Flutter | [`_todayOverviewCard` captain_home_screen.dart:913-960](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L913-L960) | `_todayOverviewCard` | 913-960 | Assigned, Picked Up, Out for Delivery, earnings in JOD | DF-012-E001 |
| DS-115 | Flutter | [`_availabilityPill` captain_home_screen.dart:777-800](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L777-L800) | `_availabilityPill` | 777-800 | Busy; *Waiting for shared order* opens the countdown | DF-012-E001 |
| DS-115 | API | [`getCaptainMe` alababee_api.dart:649-650](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L649-L650) | `getCaptainMe` | 649-650 | `GET /api/v1/captain/me` | DF-012-E001 |
| DS-115 | Backend | [`me` CaptainOrderService.kt:101-133](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L101-L133) | `me` | 101-133 | Settles windows; today's counts and earnings | DF-012-E001 |
| DS-116 | Figma | Unverified: Figma unavailable (D06); nodes Design 4505:837 and 4455:256 kept | — | — | — | — |
| DS-116 | Backend | [`run` SharedDeliveryMatchingJob.kt:50-71](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/SharedDeliveryMatchingJob.kt#L50-L71) | `run` | 50-71 | Scheduled every 30 s by default (property) | DF-012-E003 |
| DS-116 | Backend | [`matchOne` SharedDeliveryMatchingJob.kt:89-158](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/SharedDeliveryMatchingJob.kt#L89-L158) | `matchOne` | 89-158 | Candidates by shared flag and radius; one match; no order lock | DF-012-E003 |
| DS-116 | Backend | [`CAPTAIN_SHARED_ORDER_ADDED` AppPushEventType.kt:113](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L113) | `CAPTAIN_SHARED_ORDER_ADDED` | 113 | Push title and default body | DF-012-E003 |
| DS-116 | Backend | [`notifyOrderDeliveryFlowEvent` AppPushNotificationService.kt:743-761](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L743-L761) | `notifyOrderDeliveryFlowEvent` | 743-761 | Default copy; order reference variable | DF-012-E003 |
| DS-116 | Flutter | [`_openCaptainOrder` notification_navigation.dart:414-432](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L414-L432) | `_openCaptainOrder` | 414-432 | A push tap rebuilds the captain shell, then opens the details | DF-012-E003 |
| DS-116 | Flutter | [`_load` captain_waiting_shared_screen.dart:50-76](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_waiting_shared_screen.dart#L50-L76) | `_load` | 50-76 | Reads the window end once; returns if not waiting | DF-012-E003 |
| DS-117 | Flutter | [`_startTicker` captain_waiting_shared_screen.dart:80-93](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_waiting_shared_screen.dart#L80-L93) | `_startTicker` | 80-93 | One-second countdown | DF-012-E003 |
| DS-117 | Flutter | [`_closeExpiredWindow` captain_waiting_shared_screen.dart:95-104](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_waiting_shared_screen.dart#L95-L104) | `_closeExpiredWindow` | 95-104 | Reads the status again, then returns | DF-012-E003 |
| DS-117 | Backend | [`settle` CaptainWaitingWindowService.kt:70-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainWaitingWindowService.kt#L70-L80) | `settle` | 70-80 | Elapsed window → BUSY or AVAILABLE | DF-012-E003 |
| DS-117 | Backend | [`expireWindow` SharedDeliveryMatchingJob.kt:164-167](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/SharedDeliveryMatchingJob.kt#L164-L167) | `expireWindow` | 164-167 | Job-side expiry | DF-012-E003 |
| DS-117 | Flutter | [`_buildOrdersTab` captain_home_screen.dart:1082-1098](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1082-L1098) | `_buildOrdersTab` | 1082-1098 | Assigned, Picked Up, Out for Delivery, Order History chips | DF-012-E001 |
| DS-117 | Backend | [`orders` CaptainOrderService.kt:171-187](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L171-L187) | `orders` | 171-187 | Lists built from the captain's job status | DF-012-E001 |
| DS-118 | Figma | Unverified: Figma unavailable (D06); nodes Design 4505:1807, 4505:1499 and 5306:1103 kept | — | — | — | — |
| DS-118 | Flutter | [`cap_scan_to_pick_up` captain_order_row.dart:198](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/widgets/captain_order_row.dart#L198) | `cap_scan_to_pick_up` | 198 | Card action | DF-012-E001 |
| DS-118 | Flutter | [`_openVerifyPickup` captain_home_screen.dart:388-399](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L388-L399) | `_openVerifyPickup` | 388-399 | Passes the order ID and the package code | DF-012-E004 |
| DS-118 | Flutter | [`CaptainVerifyPickupScreen` captain_verify_pickup_screen.dart:22-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_verify_pickup_screen.dart#L22-L37) | `CaptainVerifyPickupScreen` | 22-37 | Takes the server-issued package code | DF-012-E004 |
| DS-118 | Flutter | [`_capturePickupPhoto` captain_verify_pickup_screen.dart:56-122](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_verify_pickup_screen.dart#L56-L122) | `_capturePickupPhoto` | 56-122 | Pickup photo first | DF-012-E011 |
| DS-118 | Flutter | [`toggleTorch` captain_code_scanner_view.dart:218-223](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/widgets/captain_code_scanner_view.dart#L218-L223) | `toggleTorch` | 218-223 | Torch and gallery buttons | DF-012-E004 |
| DS-119 | Flutter | [`_verify` captain_verify_pickup_screen.dart:124-151](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_verify_pickup_screen.dart#L124-L151) | `_verify` | 124-151 | Photo required; inline error | DF-012-E004 |
| DS-119 | Flutter | [`_openPinSheet` captain_verify_pickup_screen.dart:153-168](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_verify_pickup_screen.dart#L153-L168) | `_openPinSheet` | 153-168 | Manual entry built from the package code | DF-012-E004 |
| DS-119 | Flutter | [`PackageCodeTemplate` package_code_entry.dart:3-37](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/package_code_entry.dart#L3-L37) | `PackageCodeTemplate` | 3-37 | Declares that the app knows the code; server accepts equals or contains | DF-012-E004 |
| DS-119 | API | [`captainVerifyPickup` alababee_api.dart:689-690](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L689-L690) | `captainVerifyPickup` | 689-690 | `POST /api/v1/captain/orders/{id}/verify-pickup` | DF-012-E004 |
| DS-119 | Backend | [`verifyPickup` CaptainControllers.kt:239-251](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L239-L251) | `verifyPickup` | 239-251 | Token identity; code in the body | DF-012-E004 |
| DS-119 | Backend | [`verifyPickup` CaptainOrderService.kt:199-234](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L199-L234) | `verifyPickup` | 199-234 | ASSIGNED required; equals or contains; no history; no counter | DF-012-E004 |
| DS-119 | Backend | [`packageCode` CaptainOrderService.kt:1208](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1208) | `packageCode` | 1208 | The captain's job data carries the code | DF-012-E004 |
| DS-119 | Backend | [`buildPackageCode` OrderDeliveryFlowService.kt:642-648](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L642-L648) | `buildPackageCode` | 642-648 | `PKG-{order number}-{MMdd}` | DF-012-E004 |
| DS-119 | Backend | [`replaceCaptain` OrderDeliveryFlowService.kt:393-414](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L393-L414) | `replaceCaptain` | 393-414 | Declared: custody is proven by scanning the label | DF-012-E004 |
| DS-119 | DB | [`package_code` V96__delivery_flow_enhancement.sql:18-22](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L18-L22) | `package_code` | 18-22 | Column and unique index | DF-012-E004 |
| DS-119 | Backend | [`confirmPickup` OrderController.kt:111-124](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L111-L124) | `confirmPickup` | 111-124 | Older pickup with `deliveryPersonId` from the request | DF-012-E009 |
| DS-183 | Flutter | [`cap_failed_verify` en.json:240](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L240) | `cap_failed_verify` | 240 | Pickup fallback text | DF-012-E004 |
| DS-183 | Flutter | [`cap_verify_failed_support` en.json:374](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L374) | `cap_verify_failed_support` | 374 | PIN fallback text | DF-012-E006 |
| DS-183 | Backend | [`normalized` CaptainOrderService.kt:220-227](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L220-L227) | `normalized` | 220-227 | "Failed to verify please try again" | DF-012-E004 |
| DS-183 | Backend | [`expected` CaptainOrderService.kt:628-634](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L628-L634) | `expected` | 628-634 | "...or contact Support"; exact comparison | DF-012-E006 |
| DS-120 | Flutter | [`_openOrderDetails` captain_home_screen.dart:372-386](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L372-L386) | `_openOrderDetails` | 372-386 | Opens details; a delivered result shows the banner | DF-012-E001 |
| DS-120 | Flutter | [`_load` captain_order_details_screen.dart:73-94](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L73-L94) | `_load` | 73-94 | Loads the job | DF-012-E005 |
| DS-120 | API | [`getCaptainOrder` alababee_api.dart:662-663](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L662-L663) | `getCaptainOrder` | 662-663 | `GET /api/v1/captain/orders/{id}` | DF-012-E005 |
| DS-120 | Backend | [`order` CaptainOrderService.kt:190-194](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L190-L194) | `order` | 190-194 | Current or past assignment of the caller | DF-012-E005 |
| DS-121 | Flutter | [`_bottomActions` captain_order_details_screen.dart:666-730](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L666-L730) | `_bottomActions` | 666-730 | Actions by status | DF-012-E005 |
| DS-121 | Flutter | [`_startOutForDelivery` captain_order_details_screen.dart:100-113](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L100-L113) | `_startOutForDelivery` | 100-113 | Calls the server; snackbar on refusal | DF-012-E005 |
| DS-121 | API | [`captainOutForDelivery` alababee_api.dart:695-696](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L695-L696) | `captainOutForDelivery` | 695-696 | `POST .../out-for-delivery` | DF-012-E005 |
| DS-121 | Backend | [`outForDelivery` CaptainControllers.kt:253-262](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L253-L262) | `outForDelivery` | 253-262 | Token identity | DF-012-E005 |
| DS-121 | Backend | [`outForDelivery` CaptainOrderService.kt:246-307](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L246-L307) | `outForDelivery` | 246-307 | Photo, PICKED_UP, shared parcels, IN_TRANSIT, push | DF-012-E005 |
| DS-121 | Backend | [`startDelivery` OrderDeliveryFlowService.kt:213-244](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L213-L244) | `startDelivery` | 213-244 | Vendor alternative; no row lock | DF-012-E005 |
| DS-121 | Backend | [`CaptainParcelProofRules` CaptainParcelProofService.kt:190-224](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainParcelProofService.kt#L190-L224) | `CaptainParcelProofRules` | 190-224 | Pickup and delivery photo gates | DF-012-E011 |
| DS-122 | Flutter | [`_paymentMethodLabel` captain_order_details_screen.dart:617-640](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L617-L640) | `_paymentMethodLabel` | 617-640 | Method label and *Paid* or *Not Paid* | DF-012-E005 |
| DS-122 | Backend | [`toDto` CaptainOrderService.kt:1166-1222](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1166-L1222) | `toDto` | 1166-1222 | Captain job fields; no PIN; phone kept after completion | DF-012-E005 |
| DS-123 | Flutter | [`_openDeliverVerify` captain_order_details_screen.dart:132-147](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L132-L147) | `_openDeliverVerify` | 132-147 | Opens delivery verification; a success result closes to the dashboard | DF-012-E006 |
| DS-123 | Flutter | [`CaptainDeliverVerifyScreen` captain_deliver_verify_screen.dart:29-45](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L29-L45) | `CaptainDeliverVerifyScreen` | 29-45 | Declared: home is PIN only; locker is scan, photo, door | DF-012-E006 |
| DS-123 | Flutter | [`_DeliverStage` captain_deliver_verify_screen.dart:65-74](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L65-L74) | `_DeliverStage` | 65-74 | No method-choice stage | DF-012-E006 |
| DS-123 | Flutter | [`_load` captain_deliver_verify_screen.dart:163-186](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L163-L186) | `_load` | 163-186 | Home → PIN; locker → locker step | DF-012-E006 |
| DS-124 | Flutter | [`cap_enter_customer_pin` captain_deliver_verify_screen.dart:630-705](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L630-L705) | `cap_enter_customer_pin` | 630-705 | Four boxes, keypad, Confirm, escalation | DF-012-E006 |
| DS-124 | Flutter | [`_continueToProof` captain_deliver_verify_screen.dart:190-202](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L190-L202) | `_continueToProof` | 190-202 | PIN, then photo, then the server check | DF-012-E006 |
| DS-124 | Backend | [`deliveryPin` CheckoutService.kt:298-306](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L298-L306) | `deliveryPin` | 298-306 | Four-digit PIN at checkout for home orders | DF-012-E006 |
| DS-124 | DB | [`delivery_pin` V97__captain_execution_phase2.sql:16](../../local/source/3lababee-new/src/main/resources/db/migration/V97__captain_execution_phase2.sql#L16) | `delivery_pin` | 16 | PIN column | DF-012-E006 |
| DS-124 | Backend | [`getOrder` OrderController.kt:222-246](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L222-L246) | `getOrder` | 222-246 | Order read by ID or number; no caller identity | DF-012-E007 |
| DS-124 | Backend | [`getOrderById` OrderService.kt:1189-1192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1189-L1192) | `getOrderById` | 1189-1192 | No viewer check; full DTO | DF-012-E007 |
| DS-124 | Backend | [`toDto` OrdersEntity.kt:411-471](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L411-L471) | `toDto` | 411-471 | Includes courier ID, package code and delivery PIN | DF-012-E007 |
| DS-124 | Backend | [`mayViewDeliveryPin` OrderService.kt:1232-1246](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1232-L1246) | `mayViewDeliveryPin` | 1232-1246 | Details gate: buyer only, home order in transit or hand-over | DF-012-E007 |
| DS-124 | API | [`getOrderById` alababee_api.dart:931-933](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L931-L933) | `getOrderById` | 931-933 | The app reads the gated `/details` endpoint | DF-012-E007 |
| DS-125 | Flutter | [`_deliver` captain_deliver_verify_screen.dart:275-330](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L275-L330) | `_deliver` | 275-330 | Photo required; any non-door error counted as a PIN failure | DF-012-E006 |
| DS-125 | API | [`captainDeliverOrder` alababee_api.dart:720-721](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L720-L721) | `captainDeliverOrder` | 720-721 | `POST .../deliver` | DF-012-E006 |
| DS-125 | Backend | [`deliver` CaptainControllers.kt:308-324](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L308-L324) | `deliver` | 308-324 | PIN and door statement in an optional body | DF-012-E006 |
| DS-125 | Backend | [`deliver` CaptainOrderService.kt:585-677](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L585-L677) | `deliver` | 585-677 | Checks, DELIVERED, completion, fee, push | DF-012-E006 |
| DS-125 | Backend | [`CASH_ON_DELIVERY` CaptainOrderService.kt:647-650](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L647-L650) | `CASH_ON_DELIVERY` | 647-650 | Cash set paid at delivery | DF-012-E015 |
| DS-125 | Backend | [`captainFeeFor` CaptainOrderService.kt:1140-1143](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1140-L1143) | `captainFeeFor` | 1140-1143 | Fee rule | DF-012-E006 |
| DS-125 | Flutter | [`_completedView` captain_deliver_verify_screen.dart:1212-1290](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L1212-L1290) | `_completedView` | 1212-1290 | *Delivery Completed!* and *Finish* | DF-012-E006 |
| DS-125 | Flutter | [`_deliveredBanner` captain_home_screen.dart:675-712](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L675-L712) | `_deliveredBanner` | 675-712 | *Order successfully delivered* | DF-012-E001 |
| DS-125 | Backend | [`openLockerByScan` CaptainOrderService.kt:439-481](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L439-L481) | `openLockerByScan` | 439-481 | Locker QR as a locator among the captain's jobs | DF-012-E008 |
| DS-125 | Backend | [`openLocker` CaptainOrderService.kt:310-321](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L310-L321) | `openLocker` | 310-321 | Server uses the order's access code on the captain's behalf | DF-012-E008 |
| DS-125 | Backend | [`requireParcelSecuredInLocker` CaptainOrderService.kt:380-422](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L380-L422) | `requireParcelSecuredInLocker` | 380-422 | Door gate; a missing statement passes on an unknown door | DF-012-E008 |
| DS-125 | Backend | [`deliveryPersonOpenLocker` OrderService.kt:894-950](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L894-L950) | `deliveryPersonOpenLocker` | 894-950 | Courier drop-off leg; records the opening time | DF-012-E008 |
| DS-125 | Device | [`openLocker` LockerServiceClientImpl.kt:88-129](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L88-L129) | `openLocker` | 88-129 | Compartment lock, custody check, one opening per leg, unlock | DF-012-E008 |
| DS-125 | Device | [`getLockerDoorStatus` LockerServiceClientImpl.kt:380-393](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L380-L393) | `getLockerDoorStatus` | 380-393 | Legacy board: door state always unknown | DF-012-E008 |
| DS-125 | Device | [`mayOpenAgain` LockerDoorOpenOnceRules.kt:46-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpenOnceRules.kt#L46-L55) | `mayOpenAgain` | 46-55 | A drop-off re-opens only when the board reports empty | DF-012-E008 |
| DS-125 | Backend | [`markAsDelivered` OrderController.kt:463-491](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L463-L491) | `markAsDelivered` | 463-491 | Older delivered endpoint; `deliveryPersonId` from the request | DF-012-E009 |
| DS-125 | Backend | [`markAsDelivered` OrderService.kt:1428-1466](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1428-L1466) | `markAsDelivered` | 1428-1466 | No PIN, no door check, no assignment closure | DF-012-E009 |
| DS-126 | Flutter | [`_pinFailuresBeforeEscalation` captain_deliver_verify_screen.dart:80-85](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L80-L85) | `_pinFailuresBeforeEscalation` | 80-85 | Escalation after two failures, in the app only | DF-012-E014 |
| DS-126 | Flutter | [`_escalationActions` captain_deliver_verify_screen.dart:701-702](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L701-L702) | `_escalationActions` | 701-702 | WRONG_PIN escalation | DF-012-E006 |
| DS-126 | Flutter | [`_reportFailure` captain_deliver_verify_screen.dart:136-157](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L136-L157) | `_reportFailure` | 136-157 | Opens the failure form with a reason | DF-012-E006 |
| DS-127 | Flutter | [`_openFailDelivery` captain_order_details_screen.dart:258-266](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L258-L266) | `_openFailDelivery` | 258-266 | Opens the failure screen | DF-012-E010 |
| DS-127 | Flutter | [`_reasons` captain_fail_delivery_screen.dart:46-54](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_fail_delivery_screen.dart#L46-L54) | `_reasons` | 46-54 | Seven reasons | DF-012-E010 |
| DS-127 | Backend | [`DeliveryFailureReason` DeliveryFlowEntities.kt:414-422](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L414-L422) | `DeliveryFailureReason` | 414-422 | Same seven on the server | DF-012-E010 |
| DS-129 | Flutter | [`_submit` captain_fail_delivery_screen.dart:103-134](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_fail_delivery_screen.dart#L103-L134) | `_submit` | 103-134 | Reason, notes, `keepCustody: true` | DF-012-E010 |
| DS-129 | API | [`captainFailDelivery` alababee_api.dart:726-727](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L726-L727) | `captainFailDelivery` | 726-727 | `POST .../fail` | DF-012-E010 |
| DS-129 | Backend | [`fail` CaptainControllers.kt:377-394](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L377-L394) | `fail` | 377-394 | Token identity | DF-012-E010 |
| DS-129 | Backend | [`fail` CaptainOrderService.kt:680-743](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L680-L743) | `fail` | 680-743 | DELIVERY_FAILED, custody kept or job closed, push | DF-012-E010 |
| DS-129 | Backend | [`FailDeliveryRequest` CaptainDtos.kt:388-404](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/CaptainDtos.kt#L388-L404) | `FailDeliveryRequest` | 388-404 | No acknowledgement field | DF-012-E010 |
| DS-129 | Backend | [`confirmReturnedToStore` CaptainOrderService.kt:777-812](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L777-L812) | `confirmReturnedToStore` | 777-812 | Return to store ends the job | DF-012-E010 |
| DS-129 | Flutter | [`_historyFilterTabs` captain_home_screen.dart:1139-1196](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1139-L1196) | `_historyFilterTabs` | 1139-1196 | All, Delivered, Failed | DF-012-E001 |
| DS-128 | Flutter | [`cap_reason_customer_refused` en.json:295-301](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L295-L301) | `cap_reason_customer_refused` | 295-301 | English reason labels | DF-012-E010 |
| DS-128 | Flutter | [`cap_reason_customer_refused` ar.json:295-301](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L295-L301) | `cap_reason_customer_refused` | 295-301 | Arabic reason labels | DF-012-E010 |
| DS-360 | Flutter | [`deliveryFailureReasonCodes` delivery_failure_remediation.dart:12-20](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/delivery_failure_remediation.dart#L12-L20) | `deliveryFailureReasonCodes` | 12-20 | Shared reason codes | DF-012-E010 |
| DS-361 | Flutter | [`DeliveryFailureStepsConfirmation` delivery_failure_steps_confirmation.dart:9-18](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/widgets/delivery_failure_steps_confirmation.dart#L9-L18) | `DeliveryFailureStepsConfirmation` | 9-18 | Declared: steps are instructions; one tick confirms all | DF-012-E010 |
| DS-361 | Flutter | [`DeliveryRemediationCodes` delivery_failure_remediation.dart:1-10](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/delivery_failure_remediation.dart#L1-L10) | `DeliveryRemediationCodes` | 1-10 | The three steps | DF-012-E010 |
| DS-361 | Flutter | [`_canSubmit` captain_fail_delivery_screen.dart:79-80](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_fail_delivery_screen.dart#L79-L80) | `_canSubmit` | 79-80 | Reason and acknowledgement required | DF-012-E010 |
| DS-361 | Flutter | [`cap_failure_steps_confirm` en.json:241-243](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L241-L243) | `cap_failure_steps_confirm` | 241-243 | Checklist copy | DF-012-E010 |
| DS-121–DS-129 | Backend | [`cancelOrder` OrderService.kt:1113-1144](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1113-L1144) | `cancelOrder` | 1113-1144 | Cancel releases holds and stock; captain job untouched | DF-012-E012 |
| DS-121–DS-129 | Backend | [`canCancel` OrderStateValidator.kt:78-86](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderStateValidator.kt#L78-L86) | `canCancel` | 78-86 | Allows ASSIGNED_TO_DELIVERY and IN_TRANSIT | DF-012-E012 |
| DS-121–DS-129 | Backend | [`IN_TRANSIT` OrderStateValidator.kt:51-58](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderStateValidator.kt#L51-L58) | `IN_TRANSIT` | 51-58 | Transition table: IN_TRANSIT → DELIVERED or DELIVERY_FAILED only | DF-012-E012 |
| DS-121–DS-129 | Flutter | [`_customerCanCancel` action_widget.dart:394-419](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L394-L419) | `_customerCanCancel` | 394-419 | App hides cancel once a courier is assigned | DF-012-E012 |
| DS-121–DS-129 | Backend | [`captainStatusOf` CaptainOrderService.kt:1118-1138](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1118-L1138) | `captainStatusOf` | 1118-1138 | A cancelled order with a live job reads as assigned or picked up | DF-012-E012 |
| DS-121–DS-129 | Backend | [`REASSIGNABLE_ORDER_STATUSES` CaptainHandoverRules.kt:26-29](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainHandoverRules.kt#L26-L29) | `REASSIGNABLE_ORDER_STATUSES` | 26-29 | A cancelled order cannot be unassigned | DF-012-E012 |
| All | Backend | [`addStatusHistory` OrdersEntity.kt:325-352](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L325-L352) | `addStatusHistory` | 325-352 | History row; in-memory terminal guard | DF-012-E013 |
| All | Backend | [`statusVersion` OrdersEntity.kt:300-309](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L300-L309) | `statusVersion` | 300-309 | Declared: not a JPA version | DF-012-E013 |
| All | Backend | [`findByOrderIdForUpdate` OrdersRepo.kt:192-196](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/repository/OrdersRepo.kt#L192-L196) | `findByOrderIdForUpdate` | 192-196 | Row lock; not used by captain transitions or cancellation | DF-012-E013 |
| All | Backend | [`upload` CaptainParcelProofService.kt:46-63](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainParcelProofService.kt#L46-L63) | `upload` | 46-63 | Upload only by the assigned captain, under a row lock | DF-012-E011 |
| All | Backend | [`content` CaptainParcelProofService.kt:148-170](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainParcelProofService.kt#L148-L170) | `content` | 148-170 | Photo served to the captain, the store owner or an administrator | DF-012-E011 |
| All | Backend | [`CaptainParcelProofPolicy` CaptainParcelProofPolicy.kt:19-23](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainParcelProofPolicy.kt#L19-L23) | `CaptainParcelProofPolicy` | 19-23 | Photo requirement from a property, code default true | DF-012-E011 |
| All | External | [`getLiveLocation` OrderTrackingController.kt:81-92](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderTrackingController.kt#L81-L92) | `getLiveLocation` | 81-92 | Live location endpoint; no viewer check | DF-012-E016 |
| All | External | [`getDeliveryTracking` DeliveryServiceClient.kt:46](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/DeliveryServiceClient.kt#L46) | `getDeliveryTracking` | 46 | Location comes from an external delivery service | DF-012-E016 |
| All | CMS | Missing in `review_matrix.csv` (DF-012 `cms` row, search recorded there); not repeated | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Vendor assigns another vendor's captain, an inactive captain or a busy one | DS-115 | Permission | Source-derived | Proposed: refused | Refused with a conflict or an unauthorized error | Partially Collected | DF-012-E002 | — |
| NS-2 Captain opens or acts on an order not assigned to them | DS-118–DS-129 | Permission | Source-derived | Proposed: refused | "Order ... is not assigned to you" | Partially Collected | DF-012-E002 | — |
| NS-3 Guest token or non-captain account on a captain endpoint | All | Permission | Source-derived | Proposed: refused | No captain profile: unauthorized. SYS-F012 is contained on these endpoints | Partially Collected | DF-012-E002 | — |
| NS-4 Shared match arrives while the waiting screen is open | DS-116 | State | Source-derived | Designed: a notice of the new order | Push only; the screen keeps counting to the original end | Partially Collected | DF-012-E003 | — |
| NS-5 Matcher and partner vendor assign the same order at once | DS-116 | Concurrency | Source-derived | Proposed: one live assignment | No order lock and no unique index; two live assignments possible | Verified | DF-012-E013 | DF-012-F009 |
| NS-6 Pickup recorded without the parcel | DS-119 | Security | Source-derived | Proposed: proof of possession | Code typed from data the app holds, or a QR read from a gallery image, is accepted | Verified | DF-012-E004 | DF-012-F001 |
| NS-7 Wrong package code, repeated | DS-119, DS-183 | Validation | Source-derived | Designed: inline failure | Inline "Failed to verify please try again"; no attempt limit | Partially Collected | DF-012-E004, DF-012-E014 | — |
| NS-8 Out for delivery while other shared parcels are not picked up | DS-121 | Validation | Source-derived | Proposed: refused | Refused with the number of parcels left | Partially Collected | DF-012-E005 | — |
| NS-9 Vendor starts the delivery before the captain | DS-121 | Concurrency | Source-derived | Proposed: no dead end | The captain's step updates the assignment and succeeds | Partially Collected | DF-012-E005 | — |
| NS-10 Wrong delivery PIN, repeated | DS-126 | Security | Source-derived | Q-004: retry limits open | Inline message each time; escalation offered after two; the server never locks | Verified | DF-012-E006, DF-012-E014 | DF-012-F003 |
| NS-11 PIN read from the order endpoint instead of from the customer | DS-124, DS-125 | Security | Source-derived | Designed: the customer gives the PIN | Any token holder can read it; the captain can deliver without the customer | Verified | DF-012-E007 | DF-012-F002 |
| NS-12 Network error or timeout on delivery | DS-125 | Timeout | Source-derived | Proposed: the outcome is clear | Counted as a PIN failure. If the server delivered, a retry is refused as "not assigned to you"; the details then show delivered | Partially Collected | DF-012-E006 | — |
| NS-13 Locker door does not open | DS-125 | Hardware | Source-derived | Proposed: retry or report | A failed unlock releases the claim and shows the error. After a successful open, a second open is refused unless the board reports empty | Partially Collected | DF-012-E008 | — |
| NS-14 Locker offline or board cannot report the door | DS-125 | Hardware | Source-derived | Proposed: delivery only with door evidence | Door state unknown; the captain's statement is accepted, and a missing statement passes | Verified | DF-012-E008 | DF-012-F006 |
| NS-15 Door left open after placing the parcel | DS-125 | Hardware | Source-derived | Proposed: refused | Refused when the device gateway reports the door open; not detectable on the legacy board | Partially Collected | DF-012-E008 | — |
| NS-16 Another party opens the door first through the older endpoint | DS-125 | Security | Source-derived | Proposed: only the assigned captain opens | The single drop-off opening is spent; the captain's own open is refused | Verified | DF-012-E008, DF-012-E009 | DF-012-F005 |
| NS-17 Home order marked delivered through the older endpoint | DS-125 | Security | Source-derived | Designed: PIN required | DELIVERED and COMPLETED without a PIN; captain job left open with no fee; cash not set paid | Verified | DF-012-E009 | DF-012-F005 |
| NS-18 Customer unreachable | DS-127, DS-129 | Failure | Source-derived | Designed: reason, checklist, confirm | CUSTOMER_UNAVAILABLE with the checklist; the captain keeps custody and resolves | Partially Collected | DF-012-E010 | — |
| NS-19 Failure reported before pickup | DS-129 | State | Source-derived | Q-007: actors and transitions open | Order DELIVERY_FAILED; job closed; captain released; an administrator exception | Partially Collected | DF-012-E010 | — |
| NS-20 Order cancelled while in transit | DS-121–DS-129 | Cancellation | Source-derived | Proposed: the captain is told and returns the parcel | Job stays open; deliver and fail refused; vendor cannot unassign | Verified | DF-012-E012 | DF-012-F008 |
| NS-21 Captain replaced mid-delivery (DF-018) | DS-121–DS-125 | Reassignment | Source-derived | Proposed: custody moves only on proof | The old job reads *Unassigned* and hides the phone. The new captain must scan the label, which the new captain's data already holds. A race with delivery is possible | Verified | DF-012-E004, DF-012-E013 | DF-012-F001, DF-012-F009 |
| NS-22 Delivery and cancellation at the same moment | DS-125 | Concurrency | Source-derived | Proposed: one consistent outcome | Last write wins on the order row; fee and payment can disagree with the status | Verified | DF-012-E013 | DF-012-F009 |
| NS-23 Cash order delivered | DS-125 | Payment | Source-derived | Designed: collect before confirming | No collection step; the order is set paid at confirmation; no amount recorded | Verified | DF-012-E015 | DF-012-F007 |
| NS-24 Device offline at any step | All | Offline | Source-derived | Proposed: clear message, no false state | Each action fails with the app's network message; nothing is queued; the presence update is fire-and-forget | Partially Collected | DF-012-E001, DF-012-E005 | — |
| NS-25 Delivery photo upload fails | DS-118, DS-125 | Failure | Source-derived | Proposed: retry without duplicates | Retry with the same idempotency key; the next step is blocked until a photo exists | Partially Collected | DF-012-E011 | — |
| NS-26 Customer asks for the captain's live location | DS-121–DS-125 | External | Source-derived | Not designed in DF-012 | Location only from an external delivery service; the captain app sends none (completed search) | Verified | DF-012-E016 | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-012-E001 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/captain_flow/captain_home_screen.dart:105-162, 166-205, 216-247, 325-339, 367-399, 486-515, 675-712, 777-800, 913-960, 1082-1098, 1139-1196`; `.../captain_flow/widgets/captain_order_row.dart:198`; `lib/data/api_services/alababee_api.dart:649-658`. Backend: `main/order/deliveryflow/api/CaptainControllers.kt:201-223`; `main/order/deliveryflow/service/CaptainOrderService.kt:101-158, 171-187, 1118-1138` | 2026-12-24 | Yes | DS-115, DS-117 to DS-122, DS-125, DS-129; UI-094, UI-097, UI-100, UI-102, UI-107; DR-095, DR-098, DR-101, DR-104 |
| DF-012-E002 | Source citation | Backend, DB | Backend: `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:113-208, 544-545`; `main/order/deliveryflow/api/CaptainControllers.kt:52-53`; `main/order/deliveryflow/service/CaptainOrderService.kt:965-979, 1012-1045`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:321`. Resources: `db/migration/V96__delivery_flow_enhancement.sql:97-107`; `V97__captain_execution_phase2.sql:21-24` | 2026-12-24 | Yes | DS-115, DS-118 to DS-129 (binding to the authenticated captain) |
| DF-012-E003 | Source citation and search | Backend, Flutter | Backend: `main/order/deliveryflow/jobs/SharedDeliveryMatchingJob.kt:50-71, 89-167`; `main/order/deliveryflow/service/CaptainWaitingWindowService.kt:58, 70-90, 136-137`; `main/notifications/AppPushEventType.kt:112-113`; `main/notifications/AppPushNotificationService.kt:743-761`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:196-202`. Mobile: `lib/presentation/screens/captain_flow/captain_waiting_shared_screen.dart:14-104`; `lib/application/notification_navigation.dart:176-178, 414-432`; `lib/application/fcm_push_navigation.dart:35-50`. Search: no `contracted`, `partnerVendor`, `shared_partner` or `partner_vendor` in the delivery-flow code | 2026-12-24 | Yes | DS-115 to DS-117, UI-095, UI-096, DR-096, DF-012-F007, DF-012-F008 |
| DF-012-E004 | Source citation | Flutter, API, Backend, DB | Mobile: `lib/presentation/screens/captain_flow/captain_verify_pickup_screen.dart:22-37, 124-198`; `lib/utils/package_code_entry.dart:3-37`; `.../captain_flow/widgets/captain_code_scanner_view.dart:15-20, 105-107, 218-223`; `.../captain_flow/captain_order_details_screen.dart:115-130`; `alababee_api.dart:689-690`; `assets/translations/en.json:240, 291`. Backend: `CaptainControllers.kt:239-251`; `CaptainOrderService.kt:199-234, 1208`; `OrderDeliveryFlowService.kt:84-98, 393-414, 623-656`. Resources: `V96__delivery_flow_enhancement.sql:18-22` | 2026-12-24 | Yes | DS-118, DS-119, DS-183; UI-097 to UI-100, UI-106; DR-092, DR-097, DR-100; DF-012-F001 |
| DF-012-E005 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/captain_flow/captain_order_details_screen.dart:73-113, 132-147, 258-266, 545-575, 617-640, 666-730`; `alababee_api.dart:662-663, 695-696`. Backend: `CaptainControllers.kt:228-234, 253-262`; `CaptainOrderService.kt:190-194, 246-307, 1166-1222`; `OrderDeliveryFlowService.kt:213-244, 623-640` | 2026-12-24 | Yes | DS-120 to DS-123, DS-127; UI-101 to UI-103; DR-078, DR-098 |
| DF-012-E006 | Source citation | Flutter, API, Backend, DB | Mobile: `lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart:29-45, 65-97, 136-202, 275-330, 630-705, 1212-1290`; `alababee_api.dart:682-683, 720-721`; `assets/translations/en.json:158-159, 266, 374`. Backend: `CaptainControllers.kt:308-324`; `CaptainOrderService.kt:585-677, 822-884, 1140-1143`; `main/order/deliveryflow/dto/CaptainDtos.kt:246-256`; `main/order/service/CheckoutService.kt:298-306`. Resources: `V97__captain_execution_phase2.sql:16` | 2026-12-24 | Yes | DS-123 to DS-126, DS-183; UI-104 to UI-107; DR-069, DR-092, DR-099 to DR-102, DR-167; DF-012-F003, DF-012-F004 |
| DF-012-E007 | Source citation | Backend, API | Backend: `main/order/controller/OrderController.kt:222-246`; `main/order/service/OrderService.kt:1189-1192, 1232-1246`; `main/order/domain/OrdersEntity.kt:411-471`; `main/order/dto/OrdersDto.kt:232`; `CaptainOrderService.kt:1166-1222` (the captain's job data has no PIN). Mobile: `alababee_api.dart:931-933`. Census: SYS-E024 row for `GET /api/v1/orders/{id}` | 2026-12-24 | Yes: no PIN value recorded | DS-124, DS-125, DR-069, DR-167, DF-012-F002 |
| DF-012-E008 | Source citation | Flutter, API, Backend, Device | Mobile: `captain_deliver_verify_screen.dart:29-45, 386-400, 438-498`; `alababee_api.dart:700-716`. Backend: `CaptainControllers.kt:264-303`; `CaptainOrderService.kt:310-353, 358-422, 439-529`; `main/order/deliveryflow/service/LockerDeliveryProofRules.kt:55-71`; `OrderService.kt:894-950, 1660-1674`. Device: `main/order/client/LockerServiceClientImpl.kt:51, 88-182, 380-393`; `main/locker/access/LockerDoorOpenOnceRules.kt:46-71`; `main/locker/access/LockerDoorOpenGuard.kt:79`; `main/order/deliveryflow/service/LockerDeviceQr.kt:31`. The device-gateway switch value was not read; no board was contacted | 2026-12-24 | Yes | DS-123, DS-125 (locker branch), DR-099, DF-012-F004, DF-012-F005, DF-012-F006 |
| DF-012-E009 | Source citation and search | Backend | Backend: `OrderController.kt:111-141, 463-491`; `OrderService.kt:855-889, 894-950, 1428-1466`; `OrderDeliveryFlowService.kt:619-621`. Search: no caller of `delivery/pickup`, `delivery/locker/open` or `/delivered` anywhere in the app's `lib/` | 2026-12-24 | Yes | DS-119, DS-125, DF-012-F005 |
| DF-012-E010 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/captain_flow/captain_fail_delivery_screen.dart:46-134`; `.../captain_flow/widgets/delivery_failure_steps_confirmation.dart:9-75`; `lib/utils/delivery_failure_remediation.dart:1-37`; `assets/translations/en.json:239-243, 295-313, 387`; `assets/translations/ar.json:295-301`; `alababee_api.dart:726-741`. Backend: `CaptainControllers.kt:377-425`; `CaptainOrderService.kt:680-812`; `CaptainDtos.kt:388-404`; `DeliveryFlowEntities.kt:414-422` | 2026-12-24 | Yes | DS-127 to DS-129, DS-360, DS-361; UI-108 to UI-110; DR-103, DR-168, DR-169 |
| DF-012-E011 | Source citation | Backend, Flutter | Backend: `CaptainControllers.kt:329-372`; `main/order/deliveryflow/service/CaptainParcelProofService.kt:46-110, 148-170, 190-224`; `main/order/deliveryflow/service/CaptainParcelProofPolicy.kt:19-23` (property value not read). Mobile: `captain_verify_pickup_screen.dart:56-122`. Photos are stored under `captain-proofs/`, which is denied on the public uploads path (SYS-F014) | 2026-12-24 | Yes | DS-118, DS-121, DS-125, DF-012-F001 |
| DF-012-E012 | Source citation and search | Backend, Flutter | Backend: `OrderController.kt:404-432`; `OrderService.kt:1073-1144`; `main/order/service/OrderStateValidator.kt:51-58, 78-86`; `CaptainOrderService.kt:246-307, 1118-1138`; `main/order/deliveryflow/service/CaptainHandoverRules.kt:26-38`; `OrderDeliveryFlowService.kt:349-372`. Mobile: `lib/presentation/screens/order_details/widgets/action_widget.dart:394-419`. Search: assignments are closed only at `OrderDeliveryFlowService.kt:372, 424` and `CaptainOrderService.kt:729, 799`; no cancel path closes them; `customerCanCancelVendorOrder` does not exist in the backend | 2026-12-24 | Yes | DS-119 to DS-129, DR-098, DF-012-F008 |
| DF-012-E013 | Source citation and search | Backend, DB | Backend: `OrdersEntity.kt:28-33, 300-352`; `main/order/repository/OrdersRepo.kt:192-196`; `OrderDeliveryFlowService.kt:544-545`; `SharedDeliveryMatchingJob.kt:89-158`. Resources: `V96__delivery_flow_enhancement.sql:106-107`. Search: no `@Version`, `@DynamicUpdate` or `@OptimisticLock` on `Order` or `OrderCaptainAssignment`; callers of `findByOrderIdForUpdate` are the gift services, `LockerServiceClientImpl`, delivery administration, the delivery scheduled jobs, `OrderDeliveryFlowService` and `DispatchCourierService`, and none of the captain transitions, the cancel paths or the matcher | 2026-12-24 | Yes | DS-115 to DS-129, DR-098, DF-012-F009 |
| DF-012-E014 | Source search and citation | Backend, Flutter | Search of the backend for `attemptLimiter`, `RateLimiter`, `Bucket4j`, `maxAttempts`, `failedAttempts`, `pinAttempt`, `wrongPin`: matches only in captain activation (`CaptainPasswordAttemptLimiter`), authentication and OTP, and a locker-location code generator; none in the delivery flow. Mobile: `captain_deliver_verify_screen.dart:80-85, 308, 701-702` (escalation in the app only) | 2026-12-24 | Yes | DS-119, DS-126, DR-167, DF-012-F003 |
| DF-012-E015 | Source search and citation | Flutter, Backend | Search of `lib/presentation/screens/captain_flow/` (screens and widgets) and `assets/translations/en.json` for cash and collection terms: only the payment-method label (`captain_order_details_screen.dart:617-626`). Backend: `CaptainOrderService.kt:647-650`; search of the delivery-flow code for a collected amount or a cash ledger: none; `main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt:348-349` (administrator path also sets cash paid) | 2026-12-24 | Yes | DS-125, DR-078, DR-102, DF-012-F007 |
| DF-012-E016 | Source search and citation | Flutter, Backend, External | `review_matrix.csv` DF-012 external row for live captain location (missing, search recorded). Repeat search of the app: `lib/utils/device_location_service.dart` and the location users are outside `captain_flow`; `captain_flow` has no position call; `CaptainControllers.kt` has no location endpoint. Backend: `main/order/controller/OrderTrackingController.kt:81-92`; `main/order/service/OrderTrackingService.kt:77-114`; `main/order/client/DeliveryServiceClient.kt:46, 93` | 2026-12-24 | Yes | NS-26, section 15 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-004 | DS-118 and DS-119 (UI-098, UI-099; DR-097): what the package PIN is and who holds it. DS-123 to DS-126 (UI-104, UI-105, UI-106; DR-099, DR-167, DR-069, DR-092): QR or PIN for home delivery; who may see the PIN; expiry and retry limits. The locker leg's access code, the door-opening-once rule and reassignment (DF-018). | DS-118, DS-119, DS-123 to DS-126, their screens and DR-092, DR-097, DR-099, DR-167 stay *Notes only*. The build uses the package code (known to the captain), a four-digit PIN with no server attempt limit that is readable through an open order read, and no home QR (DF-012-F001 to DF-012-F004). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-004) | Drafted |
| Q-013 | DS-127, DS-129 and DS-361 (UI-108, UI-109; DR-103, DR-168, DR-169): steps before declaring failure, reason codes per language, what follows a failure, and whether the acknowledgement is recorded. | DS-127, DS-129, DS-361, UI-108 and UI-109 at those steps, DR-103 and DR-169 stay *Notes only*. The build has three steps, a client-only acknowledgement and a resolution step after the failure. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-013) | Drafted |
| CF-008 | DS-127, DS-128 and DS-360 (UI-108, UI-109, UI-110; DR-168, DR-103): three failure forms; Arabic lists seven reasons, English five. | DS-128, DS-360, UI-108 to UI-110 and DR-168 stay *Notes only*. The build ships the seven reasons in both languages with the revised checklist. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-008) | Drafted |
| CF-023 | DS-183 and DS-126 (UI-098, UI-105, UI-106; DR-092, DR-100): whether the inline message follows a failed pickup scan, a failed delivery PIN, or both. | DS-183, DS-126, their screens, DR-092 and DR-100 stay *Notes only*. The build shows an inline message for both, with two wordings. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-023) | Drafted |

## 12. Findings

### DF-012-F001 · Pickup verification checks a code the captain's app already holds

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-012 · DS-118, DS-119 · UI-098, UI-099 · DR-097 |
| Affected actor | Captain; vendor (custody record); a replacement captain after reassignment (DF-018) |
| Preconditions | An assigned order with a package code, generated with the label or at assignment |
| Reproduction steps | Not reproducible at runtime: the flow is behind sign-in (RTB-E014). Source path: 1. Open the assigned job and tap *Scan to Pick Up*. 2. Take any pickup photo. 3. Tap *Enter package PIN* and type the order digits shown on the card; the sheet is prefilled from the job's package code. Alternatively, pick an image of the label from the gallery. Result (source-derived): the server accepts the code and records PICKED_UP. |
| Expected behaviour | Designed: "Pickup is verified by scanning the package QR code or entering the package PIN" (DR-097). What the package PIN is and who holds it is open (Q-004). Implemented (declared in the code): "custody is proven by the new captain scanning the parcel label, never granted on paper" (DF-012-E004). Proposed (security baseline): a pickup credential can only be read off the physical parcel. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the captain's job data includes the package code, and the manual entry is built from it. The entry's header comment states that "the app already knows the code". The code is `PKG-` plus the order number plus the label's month and day. The server accepts a submitted string that equals or contains the code. The scanner also reads a QR from a gallery image. The only other pickup control is a photo, which the server stores but does not examine (DF-012-E004, DF-012-E011). |
| Evidence IDs | DF-012-E004, DF-012-E011 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The label's tracking number doubles as the pickup secret, and it is sent to the party being verified. *Not Applicable*: no design defines what the package PIN must prove (Q-004). Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Indirect. The customer may be told the order is on its way while the parcel is still at the shop. |
| Business impact | The pickup record does not prove custody. Disputes between vendor and captain, and the custody chain after a reassignment, rest on the captain's word and an unchecked photo. |
| Operational impact | Support cannot rely on the pickup scan when a parcel goes missing. |
| Recommendation type | Correct |
| Recommended correction | Stop sending the package code in the captain's job data. Print a random per-label secret in the label QR, and as a short manual code, and verify it on the server with an attempt limit. Keep the order number as a display reference only, as Q-004 decides. |
| Alternatives | Scan only, without manual entry, with an operations override for damaged labels. |
| Acceptance criteria | The captain's job response carries no pickup secret. A code composed from data the app holds is refused. A scan of the physical label succeeds. |
| Retest requirements | Non-production backend: a fictional order with a printed label. Attempt pickup by typing the order number, by a photograph of the label taken on another device, and by scanning the real label. |
| Shared reference | None. DF-018 (reassignment) relies on the same check. |
| Status | Draft |

### DF-012-F002 · The customer's delivery PIN is returned by an order read that any token holder can call

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-012 · DS-124, DS-125 · UI-105 · DR-069, DR-099, DR-167 |
| Affected actor | Home-delivery customers; the assigned captain; any token holder |
| Preconditions | A home-address order with a PIN. Any authenticated token, including a guest token (SYS-F012). The order number or ID; the captain sees the order number on the job. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: 1. Call `GET /api/v1/orders/{orderNumber}` with any token. 2. Result (source-derived): the response includes `deliveryPin`, the delivery address and the courier's user ID. 3. The assigned captain enters the PIN without meeting the customer, and the delivery is accepted. |
| Expected behaviour | Designed: the customer gives the PIN from Order Details to the captain (DR-069), and the captain enters "the 4-digit PIN provided by the customer" (UI-105, DR-167). Implemented (declared in the code): the details endpoint shows the PIN only to the buyer, only while a home order is in transit or at the hand-over step, because the code "is for the moment a captain is at the customer". The captain's own job data omits the PIN (DF-012-E007). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the general order read resolves the order by ID or number with no viewer check and returns the full order DTO, which includes `deliveryPin` (DF-012-E007). The PIN never expires and is not rotated (DF-012-E006). The captain's delivery endpoint accepts the PIN, completes the home order and marks a cash order paid (DF-012-E006). |
| Evidence IDs | DF-012-E006, DF-012-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | SYS-F013: no viewer check on `GET /api/v1/orders/{id}` (census SYS-E024). The flow-specific cause is that the general order DTO serializes the PIN. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The PIN no longer shows that the captain met the customer. A delivery can be recorded as handed over, and a cash order as paid, without the customer. |
| Business impact | Rating basis: README 29.2 Critical (c), a credential exposed to any token holder, including an anonymous guest. In this flow the harm is realised through the assigned captain; without the exposure, it would be contained (High (b)). |
| Operational impact | "Delivered but not received" disputes cannot rely on the PIN record. |
| Recommendation type | Correct |
| Recommended correction | Remove `deliveryPin` from the general order DTO and from every response except the buyer's gated details. Bind the order read to the buyer, the store owner, the assigned captain or an administrator (SYS-F013 correction). Add the attempt limit in DF-012-F003. |
| Alternatives | Create the PIN only when the order goes out for delivery, and expire it at delivery or failure. |
| Acceptance criteria | The order read returns no PIN to any caller. Another account and a guest get 403 or 404. The buyer still sees the PIN while the order is in transit. |
| Retest requirements | Non-production backend: a fictional home order in transit. Read it as the buyer, another customer, a guest, the vendor and the captain. |
| Shared reference | SYS-F013, SYS-F012 |
| Status | Draft |

### DF-012-F003 · The server has no attempt limit on the four-digit delivery and hand-over PIN

| Field | Value |
|---|---|
| Category | Missing Requirement |
| Affected flow, steps, screens and rules | DF-012 · DS-125, DS-126 · UI-105, UI-106 · DR-167, DR-092 |
| Affected actor | Home-delivery customers; the assigned captain |
| Preconditions | An assigned captain with a home order in transit, or a hand-over after a failure |
| Reproduction steps | Not reproducible here. Static path: call the delivery endpoint repeatedly with different four-digit values. Result (source-derived): each wrong value returns the same refusal, nothing is counted or locked, and 10,000 values cover the whole space. |
| Expected behaviour | Designed: retry limits are open; Q-004 asks for them. Proposed (security baseline): attempts at a short numeric hand-over code are limited per assignment, followed by lock-out and escalation. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the delivery path compares the PIN and refuses a mismatch without counting it. The app offers escalation after two failures but does not stop further attempts, and the API can be called directly. The search found attempt limiters only for captain activation passwords, sign-in and OTP (DF-012-E014). The hand-over PIN after a failure is also four digits from a secure generator, with the same check (DF-012-E006). |
| Evidence IDs | DF-012-E006, DF-012-E014 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | No attempt state is kept on the assignment or the order. *Missing* rests on the completed search in DF-012-E014. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The person holding the parcel can guess the PIN. |
| Business impact | Rating basis: README 29.2 High (b): contained because only the assigned, authenticated captain can submit PINs. Floor D02, because the code controls the hand-over of goods and the cash payment record. |
| Operational impact | None until a dispute. |
| Recommendation type | Correct |
| Recommended correction | After Q-004 sets the number: store failed attempts per assignment; after the limit, refuse further attempts and route the captain to support or the resolution step; record the attempts in the order history. |
| Alternatives | A rate limit per captain and order at the gateway. |
| Acceptance criteria | After the agreed number of wrong PINs, the next attempt is refused even with the right PIN until support acts. The attempts are recorded. |
| Retest requirements | Non-production backend: wrong PINs up to the limit, then the correct PIN after lock-out. |
| Shared reference | None. Related to the held security lead on codes and lock-outs held in process memory (reviews README). |
| Status | Draft |

### DF-012-F004 · Home delivery offers the PIN only; the designed QR option is not implemented

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-012 · DS-123, DS-124 · UI-104 · DR-099 |
| Affected actor | Captain; customer |
| Preconditions | A home order out for delivery |
| Reproduction steps | Not reproducible at runtime. Static path: *Deliver Order* on a home order opens *Enter Customer PIN* directly. There is no method choice and no scanner. |
| Expected behaviour | Designed: "Choose a delivery verification method — Scan the QR code or enter the Verification PIN" (UI-104, DR-099). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the delivery screen routes home orders straight to the PIN and has no method-choice stage. Its documentation says that the customer is never given a QR for a home delivery, so a scanner would point at a code that does not exist. The server's delivery documentation says the same and accepts only the exact PIN (DF-012-E006). For locker orders, the scan reads the locker screen's QR, not a customer QR (DF-012-E008). |
| Evidence IDs | DF-012-E006, DF-012-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A deliberate simplification declared in the code, because no customer QR exists in the product. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None; the customer gives the PIN. |
| Business impact | The design and the build disagree on the verification methods. |
| Operational impact | Support guidance must follow the PIN-only path. |
| Recommendation type | Requires Product Decision |
| Recommended correction | If Q-004 keeps PIN only, update UI-104 and DR-099. If a QR is wanted, add a short-lived signed QR to the customer's tracking screen and verify it on the server under the same attempt limit (DF-012-F003). |
| Alternatives | As above. |
| Acceptance criteria | The design and the build offer the same methods. |
| Retest requirements | Deliver a fictional home order by each method offered. |
| Shared reference | None |
| Status | Draft |

### DF-012-F005 · Older delivery-person endpoints take the captain's ID from the request and skip the PIN, door and assignment checks

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-012 · DS-119, DS-125 · UI-105 · DR-097, DR-099, DR-102 |
| Affected actor | Customers; the assigned captain; any token holder |
| Preconditions | An order assigned to a captain, whose user ID is then the order's courier ID. Any token and the order number. For the delivered call: a delivery photo already on the assignment, or an assignment that does not require photos. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: 1. Read the order (DF-012-F002) to obtain the courier ID. 2. Call `POST /api/v1/orders/{orderNumber}/delivered?deliveryPersonId=<id>` while the order is IN_TRANSIT. Result (source-derived): DELIVERED, and COMPLETED for a home order, with no PIN. 3. `POST /api/v1/orders/{orderNumber}/delivery/pickup?deliveryPersonId=<id>` on an ASSIGNED_TO_DELIVERY order moves it to IN_TRANSIT without the captain's scan. 4. The locker open with the access code (DF-007-F002) spends the courier drop-off opening. |
| Expected behaviour | Designed: delivery completes after the customer PIN (DR-099, DR-167), and pickup after the package scan (DR-097). Implemented (declared in the code): the captain API binds each action to the token and the assignment. A comment in the older open endpoint states "Opening the door is NOT delivering" (DF-012-E009). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the three endpoints check only that the request parameter equals the stored courier ID (DF-012-E009). The delivered endpoint requires IN_TRANSIT, and the delivery photo when the assignment requires one. It then records DELIVERED and completes a home order. It checks no PIN and no door, does not close the captain's assignment or set the fee, does not mark a cash order paid, and sends no push (DF-012-E009). In the captain app the delivery photo is uploaded before the server checks the PIN, so a failed PIN attempt leaves the photo in place (DF-012-E006). A first opening through the older locker endpoint uses the single drop-off opening. The captain's own open is then refused unless the board reports the compartment empty, which the legacy board never does (DF-012-E008). The app does not call these endpoints (search, DF-012-E009). |
| Evidence IDs | DF-012-E006, DF-012-E008, DF-012-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | SYS-F013: the older endpoints take the courier ID from the request. They predate the captain API and were not retired. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A home order can be marked delivered and completed without the PIN: by the captain at any time, or by another party once the delivery photo exists. A locker delivery can be blocked because its one opening was spent. |
| Business impact | Rating basis: README 29.2 High (b) for the assigned captain's own use; floor D02 (goods and payment records). If the deployment does not require delivery photos (configuration not read), any token holder can complete deliveries, and the rating rises to Critical (a). The door opening by a third party is rated in DF-007-F002. |
| Operational impact | Records disagree: the order reads DELIVERED or COMPLETED while the captain's assignment stays open with no fee, and a cash order stays unpaid. |
| Recommendation type | Remove |
| Recommended correction | Retire the three endpoints. Otherwise, restrict them to administrators and route them through the captain service, with the token's identity and the same checks. |
| Alternatives | Keep them only for an external courier integration, behind a separate authenticated client. |
| Acceptance criteria | Calls with a courier ID taken from the request are refused. Deliveries complete only through the captain API, with PIN or door evidence. |
| Retest requirements | Non-production backend: a guest, another captain and the assigned captain call each endpoint. No hardware operation. |
| Shared reference | SYS-F013, SYS-F012, DF-007-F002 |
| Status | Draft |

### DF-012-F006 · A locker delivery is accepted without any record that the door was opened, and a request without the door statement passes

| Field | Value |
|---|---|
| Category | Hardware Integration Gap |
| Affected flow, steps, screens and rules | DF-012 · DS-125 (locker branch) · UI-107 · no DF-012 rule covers locker delivery |
| Affected actor | Customers collecting from a locker; the assigned captain |
| Preconditions | A locker order in transit. A board that cannot report the door: the legacy board always; the device gateway when the compartment or the board does not answer. |
| Reproduction steps | Not reproducible here, and no board may be contacted. Static path: call the delivery endpoint for the locker order without opening the door and without `lockerDoorClosedConfirmed`. Result (source-derived): the door state is unknown, the missing statement is let through, the order becomes DELIVERED, and the customer is pushed ORDER_DELIVERED. |
| Expected behaviour | Implemented (declared in the code): "an open door is not a delivery, and neither is an empty compartment". The gate was added after a courier confirmed a door that never opened (DF-012-E008). Proposed (security baseline): a locker delivery requires a successful door opening for this delivery's drop-off leg, and an explicit statement where the board cannot report. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the delivery path reads the door state; with the legacy board every reading is unknown. On an unknown reading, `true` passes, `false` is refused, and `null`, described as a client that predates the gate, passes without an attestation. The delivery path does not check the recorded opening time or the door-open guard's success marker (DF-012-E008). The current app sends the statement when the board cannot report (DF-012-E006). |
| Evidence IDs | DF-012-E006, DF-012-E008 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | Backward compatibility for older app builds, and a door gate that reads only the current state, not the opening event. *Not Applicable*: the DF-012 design does not cover locker delivery. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer can be told the parcel is in the locker and find the compartment empty. |
| Business impact | Rating basis: README 29.2 High (b): goods can be reported in a locker they are not in; contained because only the assigned, authenticated captain can call the delivery endpoint. |
| Operational impact | Support must reconstruct custody from photos and history. |
| Recommendation type | Correct |
| Recommended correction | Require a successful opening of the order's drop-off leg before a locker delivery is accepted. Treat a missing statement as `false` once old builds are retired, with a minimum supported app version. |
| Alternatives | Keep `null` for a fixed transition period, with an alert for each occurrence. |
| Acceptance criteria | A delivery without a recorded opening is refused. A missing statement on an unknown door is refused. |
| Retest requirements | Non-production backend with a simulated board: deliver without opening; with an opening and an unknown state; with an explicit statement. |
| Shared reference | SYS-F018. Flow-specific impact: captain locker deliveries of shop orders (door boundary IL-10) |
| Status | Draft |

### DF-012-F007 · Cash on delivery becomes paid on the captain's confirmation, with no collection step, amount or cash record

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-012 · DS-125 · UI-103, UI-105 · DR-078, DR-102 |
| Affected actor | Captain; vendor, and a partner vendor for shared orders; customer; operations |
| Preconditions | A cash-on-delivery home order in transit |
| Reproduction steps | Not reproducible at runtime. Static path: deliver with the correct PIN. Nothing asks about cash, and the order becomes PAYMENT_CONFIRMED_EXTERNALLY. |
| Expected behaviour | Designed: the captain collects the money before confirming, and confirmation changes the status to paid (DR-102). The status stays *Not Paid* until then (DR-078). The draft answer to Q-002 proposes that a cash order counts as paid when the captain records collection. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: order details show the total in JOD, the method and *Paid* or *Not Paid*. The delivery screen has no cash step. The server sets the cash order paid in the same transaction as DELIVERED. No collected amount, collector or settlement is stored, and the delivery-flow code has no cash ledger (search, DF-012-E015). For a shared delivery, the cash for a partner vendor's order is collected by another vendor's captain (DF-012-E003). The older delivered endpoint does not set the payment at all (DF-012-F005). |
| Evidence IDs | DF-012-E003, DF-012-E005, DF-012-E015 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | Payment is inferred from delivery; cash custody and settlement are not modelled. *Missing* applies to the collection step of DR-102 only and rests on the completed search in DF-012-E015; the rule's second sentence (confirmation sets the order paid) is implemented. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | None directly. A customer who did not pay would be shown as paid. |
| Business impact | Rating basis: D02, a confirmed money-recording gap is never below High; contained because only the assigned captain confirms. Vendors cannot reconcile the cash their captains hold, and shared deliveries move cash between vendors with no record. |
| Operational impact | Cash reconciliation is manual and outside the system. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Under Q-002: for cash orders, show the amount due and require a *collected* confirmation; store the amount and the collector; give vendors a summary of outstanding cash per captain; decide settlement for shared deliveries. |
| Alternatives | Exclude cash orders from shared matching until settlement is defined. |
| Acceptance criteria | A cash order cannot complete without the collection confirmation. The amount and the captain are recorded. The vendor sees outstanding cash per captain. |
| Retest requirements | Non-production backend: a fictional cash order delivered with and without the confirmation, and a shared cash order. |
| Shared reference | None (Q-002) |
| Status | Draft |

### DF-012-F008 · Cancelling an order during delivery leaves the captain's job open, with no way for the captain to close it

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-012 · DS-119 to DS-129 · UI-100 to UI-103 · DR-098 |
| Affected actor | Captain; vendor; operations |
| Preconditions | An order assigned or in transit, cancelled through `POST /api/v1/orders/{id}/cancel` (any token holder, DF-007-F003) or through the owner path |
| Reproduction steps | Not reproducible here. Static path: cancel an IN_TRANSIT order. Result (source-derived): (1) the order is CANCELLED, and locker holds and stock are released; (2) the captain's assignment stays live and the captain is not told; (3) the job then appears to the captain as Picked Up, or Delivery Assigned if not yet collected; (4) *Out For Delivery* returns success without change; (5) delivery is refused ("Order must be out for delivery first"); (6) *Failed to Deliver* is refused ("Order is CANCELLED and cannot be marked failed"); (7) the vendor cannot unassign, because a cancelled order cannot be reassigned. |
| Expected behaviour | Proposed (operational baseline). The handoff has no statement on cancellation during delivery; Q-007 asks for the canonical state machine, including cancellation. Implemented (declared in the code): the order transition table does not allow IN_TRANSIT → CANCELLED; the app hides cancel once a courier is assigned; the out-for-delivery code notes that orders "delivered, cancelled or completed through a path that never closed the captain's side" left stale rows (DF-012-E012). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `canCancel` allows every status except DELIVERED, COMPLETED, CANCELLED, REJECTED and TIMED_OUT, and the cancel paths use it, not the transition table. Neither cancel path closes the captain's assignment or notifies the captain. Assignments are closed only by unassign, replace, failure and return to store (search, DF-012-E012). The captain status mapping then shows the job as picked up or assigned (DF-012-E012). The captain's availability is released, because a cancelled order counts as finished (DF-012-E003). |
| Evidence IDs | DF-012-E003, DF-012-E012 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | Cancellation does not notify the delivery flow, and the server's cancel rule is wider than the app's. *Not Applicable*: no design covers cancellation during delivery. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None directly. The cancelled parcel may still be with the captain. |
| Business impact | Rating basis: README 29.2 High (c): each occurrence needs support or engineering, and the goods stay with the captain with no recorded return. |
| Operational impact | Support must locate the parcel, arrange its return outside the app, and repair the assignment. |
| Recommendation type | Correct |
| Recommended correction | Refuse customer cancellation once a captain is assigned, or route it to the vendor and operations. When an order is cancelled, close the live assignment, notify the captain and open a return-to-store task. |
| Alternatives | Allow cancellation in transit only through operations, with the captain's return confirmed. |
| Acceptance criteria | The customer cannot cancel an IN_TRANSIT order. An operations cancellation closes the job, notifies the captain and records the parcel's return. |
| Retest requirements | Non-production backend: cancel at ASSIGNED_TO_DELIVERY and at IN_TRANSIT as customer, vendor and operations; check the captain's lists and actions. |
| Shared reference | DF-007-F003, SYS-F013 |
| Status | Draft |

### DF-012-F009 · Captain status changes are not serialized with vendor, customer, administrator and matcher changes

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-012 · DS-115 to DS-129 · UI-097 to UI-103 · DR-098 |
| Affected actor | Captain; vendor; customer; operations |
| Preconditions | Two actions on the same order at nearly the same time: delivery and cancellation; delivery and a captain replacement (DF-018); a vendor assignment and the shared matcher |
| Reproduction steps | Static evidence only; races are not reproducible by reading. |
| Expected behaviour | Proposed (platform practice): one order transition at a time, with stale writes refused by a row lock or an optimistic version, and at most one live assignment per order. Implemented (declared in the code): assignment changes take the order row lock so that the vendor and administrator paths "can never disagree" (DF-012-E013). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the captain's transitions and the customer cancellation load the order without a lock and save the whole row. The order has no JPA version (`statusVersion` is explicitly not one) and no dynamic update, and the assignment has no version (DF-012-E013). The row lock is taken only by assignment changes, administrator actions, the locker client and a few other services. The shared matcher creates assignments without the lock, and no unique index limits live assignments per order (DF-012-E013). The terminal-state guard in `addStatusHistory` checks only the in-memory status. Possible outcomes (source-derived): (1) a delivery racing a cancellation can end as CANCELLED with a completed job and fee, or as DELIVERED with the locker hold and stock already released; (2) a delivery racing a replacement can restore the old courier ID; (3) a vendor assignment racing the matcher can create two live assignments. |
| Evidence IDs | DF-012-E002, DF-012-E003, DF-012-E012, DF-012-E013 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | There is no common locking discipline for order transitions. *Not Applicable*: no design states a concurrency rule. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Rare. The customer can get contradictory statuses and pushes. |
| Business impact | Rating basis: floor D02, because payment and fee records can be wrong; the narrow race window keeps it below Critical. |
| Operational impact | Each occurrence needs data repair by engineering. |
| Recommendation type | Correct |
| Recommended correction | Load the order with the row lock in every captain transition, in the cancel paths, in the vendor's start-delivery and in the matcher, or add a JPA version and retry. Add a partial unique index for live assignments per order. |
| Alternatives | Optimistic locking with a version column and a conflict message to the slower actor. |
| Acceptance criteria | A concurrent delivery and cancellation produce one consistent outcome. The database refuses a second live assignment. |
| Retest requirements | Non-production backend: a concurrency test with two clients for each pair of actions. |
| Shared reference | [SYS-F015](../SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised) (the same root cause in DF-009-F003, DF-018-F002 and DF-027-F004); this record keeps the delivery, cancellation and matcher impact, and the race between a captain step and a captain replacement is recorded with its custody impact in DF-018-F002 |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-012-R01 | F. Improvement | Requires Product Decision | One hand-over credential design. The pickup secret is printed on the label only. The customer PIN is seen only by the buyer. The locker leg's code stays on the server. Every code is attempt-limited. | Addresses DF-012-F001 to DF-012-F004 together (DF-012-E004, DF-012-E006, DF-012-E007, DF-012-E014) | Yes: Q-004 |
| DF-012-R02 | D. Technical | Remove | Retire the older delivery-person endpoints, or restrict them to administrators through the captain service. | DF-012-F005 (DF-012-E009) | No |
| DF-012-R03 | A. Business | Requires Product Decision | Record cash collection (amount and collector) and give vendors a captain cash summary. Decide settlement for shared deliveries. | DF-012-F007 (DF-012-E015, DF-012-E003) | Yes: Q-002 |
| DF-012-R04 | E. Operational | Correct | Close and notify the captain's job when an order is cancelled, and serialize every order transition. | DF-012-F008, DF-012-F009 (DF-012-E012, DF-012-E013) | Partly: Q-007 for who may cancel in transit |
| DF-012-R05 | B. Product | Requires Product Decision | Settle the failure form and reasons (CF-008, Q-013) and the inline message triggers (CF-023). Record the acknowledgement and the steps tried on the server. | DS-127 to DS-129, DS-360, DS-361 (DF-012-E010) | Yes |
| DF-012-R06 | C. UI/UX | Implement | Let the waiting screen follow a match. Tell network errors apart from PIN failures. Use localized texts for server refusals. | Section 4 screen observations (DF-012-E003, DF-012-E006) | No |

### DF-012-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the pickup is verified with the package code, which the captain's app already holds and which is predictable from the order number. The delivery PIN is four digits, never expires, has no server attempt limit, and is readable through an open order read. Home delivery offers the PIN only. The locker leg's code stays on the server for the captain API, but an older endpoint accepts it from anyone holding it. |
| Intended behaviour | Designed: pickup by package QR or package PIN (DR-097); delivery by QR or customer PIN (DR-099); a four-digit PIN given by the customer from Order Details (DR-069, DR-167). Who issues, shares, regenerates or invalidates each code, and with what expiry and retry limits, is open (Q-004). |
| Identified problem | None of the codes proves what it is meant to prove. The pickup code is known to the verifier, the PIN is readable by others and can be guessed, and the older endpoints bypass them. |
| Supporting evidence (IDs) | DF-012-E004, DF-012-E006, DF-012-E007, DF-012-E009, DF-012-E014 |
| Root cause | See DF-012-F001 to DF-012-F005 |
| User impact | Customers can rely on the PIN as proof of hand-over. Captains get a clear lock-out and escalation path. |
| Business impact | Hypothesis: fewer "delivered but not received" disputes, and defensible custody records. Not measured. |
| Operational impact | Support can rely on the pickup and hand-over records when a parcel goes missing. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: (1) Each label carries a random secret in its QR and as a short printed code; the server verifies it and never sends it to the app. (2) The customer PIN is shown only to the buyer while the order is in transit, is never serialized elsewhere, and is limited to a number of attempts set by product, after which support or the resolution step takes over. (3) Optionally, a short-lived signed QR on the customer's tracking screen, if Q-004 keeps the QR. (4) Locker codes are used only by the server, and the older endpoints are retired (DF-012-R02). |
| Alternatives, with advantages and disadvantages | (a) Keep the codes and add attempt limits only: the smallest change, but the PIN stays exposed and the pickup code stays known. (b) Remove manual pickup entry and require a scan: simple, but damaged labels need an operations override. (c) Use a one-time code sent to the customer by SMS at delivery: strong, but it adds cost and relies on the customer's phone. (d) The proposal above: complete, but it needs label, app and server changes together. |
| Dependencies and implementation considerations | Q-004 (limits and methods); DF-009 (label printing); DF-013 (customer tracking screen); DF-018 (reassignment custody); SYS-F013 correction for the order read; translations. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: disputes over pickup and delivery fall. Measure delivery disputes and PIN lock-outs per 1,000 deliveries before and after the change. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-012-F001 to DF-012-F005 |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (code methods, limits and customer experience, Q-004) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Package code sent to the captain app, predictable"] --> a2["Pickup accepted on equals or contains"]
    a3["Delivery PIN in the open order read"] --> a4["PIN accepted, no attempt limit"]
    a5["Older endpoints with courier ID from the request"] -.-> a4
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Random secret printed on the label only"] --> b2["Server verifies the scan, attempt-limited"]
    b3["PIN shown only to the buyer in transit"] --> b4["PIN attempts limited, then support or resolution"]
    b5["Older endpoints retired"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-012 (whole flow) | Notes only | Unverified | Partially Collected | DF-012-E001, DF-012-E004, DF-012-E006, DF-012-E007, DF-012-E010 | The source implements pickup, out for delivery, PIN or locker delivery, and failure with a resolution step, all bound to the signed-in captain. Build 19 was not observed past sign-in. Open: the hand-over codes (Q-004), the failure form and steps (Q-013, CF-008) and the inline message (CF-023). Security and state defects are recorded as findings. |
| `DF-012/DS-115` | Notes only | Unverified | Partially Collected | DF-012-E001, DF-012-E002, DF-012-E003 | In the source, the assignment opens the shared-order window or makes the captain busy. "Contracted vendors" and the decline option are open (DR-096, Q-012). |
| `DF-012/DS-115/UI-094` | Approve | Unverified | Partially Collected | DF-012-E001 | Clear dashboard; the designed elements are present in the source. Not observed in build 19. |
| `DF-012/DS-115/UI-095` | Notes only | Unverified | Partially Collected | DF-012-E003 | Countdown screen in the source. Matching scope is open (DR-096). |
| `DF-012/DS-116` | Notes only | Unverified | Partially Collected | DF-012-E003 | A job matches one order from any nearby shared-delivery vendor and pushes the captain. Matching scope is open. |
| `DF-012/DS-116/UI-095` | Notes only | Unverified | Partially Collected | DF-012-E003 | In the source, the waiting screen does not react to a match. |
| `DF-012/DS-116/UI-096` | Notes only | Unverified | Partially Collected | DF-012-E003 | A push exists in the source. Its default text has no order number. |
| `DF-012/DS-117` | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E003 | At zero the screen re-reads the status and returns to the dashboard. Depends on DR-096. |
| `DF-012/DS-117/UI-095` | Approve | Unverified | Partially Collected | DF-012-E003 | The countdown ends and the screen returns, in the source. |
| `DF-012/DS-117/UI-097` | Approve | Unverified | Partially Collected | DF-012-E001 | Clear Assigned list. Not observed in build 19. |
| `DF-012/DS-118` | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E004, DF-012-E011 | Scan or package code, after a pickup photo, in the source. What the package PIN is remains open (Q-004). |
| `DF-012/DS-118/UI-097` | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E004 | The card action opens Verify Pickup. Not observed in build 19. |
| `DF-012/DS-118/UI-098` | Notes only | Unverified | Partially Collected | DF-012-E004 | Scanner and manual entry in the source. Package PIN definition open (Q-004). |
| `DF-012/DS-118/UI-099` | Notes only | Unverified | Partially Collected | DF-012-E004 | Torch and gallery buttons exist in the source. Reference image only. |
| `DF-012/DS-119` | Notes only | Unverified | Partially Collected | DF-012-E004, DF-012-E009, DF-012-E014 | The server accepts a code that equals or contains the package code, which the captain's app already holds. Open under Q-004. |
| `DF-012/DS-119/UI-098` | Notes only | Unverified | Partially Collected | DF-012-E004 | Accepted codes give *Pickup verified* in the source. |
| `DF-012/DS-119/UI-100` | Approve | Unverified | Partially Collected | DF-012-E001 | Clear Picked Up list. Not observed in build 19. |
| `DF-012/DS-183` | Notes only | Unverified | Partially Collected | DF-012-E004, DF-012-E006 | Inline errors for both pickup and PIN, with two wordings, in the source. Trigger open (CF-023). |
| `DF-012/DS-183/UI-098` | Notes only | Unverified | Partially Collected | DF-012-E004 | Inline pickup error in the source. Open under CF-023. |
| `DF-012/DS-183/UI-106` | Notes only | Unverified | Partially Collected | DF-012-E004, DF-012-E006 | The pictured sentence is the PIN failure text in the source. Open under CF-023. |
| `DF-012/DS-183/UI-105` | Notes only | Unverified | Partially Collected | DF-012-E006 | Inline PIN error and escalation in the source. Open under CF-023. |
| `DF-012/DS-120` | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E005 | Clear step; the details load the caller's job. Not observed in build 19. |
| `DF-012/DS-120/UI-100` | Approve | Unverified | Partially Collected | DF-012-E001 | Card opens the details. Not observed in build 19. |
| `DF-012/DS-120/UI-101` | Approve | Unverified | Partially Collected | DF-012-E005 | Clear picked-up details. Not observed in build 19. |
| `DF-012/DS-121` | Approve | Unverified | Partially Collected | DF-012-E005, DF-012-E011 | Clear step; the server checks the photo and the shared parcels. Not observed in build 19. |
| `DF-012/DS-121/UI-101` | Approve | Unverified | Partially Collected | DF-012-E005 | *Out For Delivery* action. Not observed in build 19. |
| `DF-012/DS-121/UI-102` | Approve | Unverified | Partially Collected | DF-012-E001 | Clear Out for Delivery list. Not observed in build 19. |
| `DF-012/DS-121/UI-103` | Approve | Unverified | Partially Collected | DF-012-E005 | Clear out-for-delivery details. Not observed in build 19. |
| `DF-012/DS-122` | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E005 | Clear step. Not observed in build 19. |
| `DF-012/DS-122/UI-102` | Approve | Unverified | Partially Collected | DF-012-E001 | The list also holds failed jobs awaiting resolution. |
| `DF-012/DS-122/UI-103` | Approve | Unverified | Partially Collected | DF-012-E005 | Clear details with both actions. |
| `DF-012/DS-122/UI-101` | Approve | Unverified | Partially Collected | DF-012-E005 | Alternate evidence; clear. |
| `DF-012/DS-123` | Notes only | Unverified | Partially Collected | DF-012-E005, DF-012-E006, DF-012-E008 | Home orders go straight to the PIN and locker orders to the locker scan. QR or PIN is open (Q-004). |
| `DF-012/DS-123/UI-103` | Approve | Unverified | Partially Collected | DF-012-E005 | *Deliver Order* opens verification. Not observed in build 19. |
| `DF-012/DS-123/UI-104` | Notes only | Confirmed Mismatch | Verified | DF-012-E006 | No method-choice screen in the source; home delivery is PIN only. Basis: source-derived. Open under Q-004. |
| `DF-012/DS-124` | Notes only | Unverified | Partially Collected | DF-012-E006, DF-012-E007 | Four-digit PIN entry in the source. The PIN is also returned by an open order read. Open under Q-004. |
| `DF-012/DS-124/UI-104` | Notes only | Confirmed Mismatch | Verified | DF-012-E006 | The PIN is imposed, not chosen, in the source. Basis: source-derived. |
| `DF-012/DS-124/UI-105` | Notes only | Unverified | Partially Collected | DF-012-E006 | Four boxes and a keypad in the source. PIN rules open (Q-004). |
| `DF-012/DS-125` | Notes only | Unverified | Partially Collected | DF-012-E006, DF-012-E007, DF-012-E008, DF-012-E015 | Delivery completes after the PIN or the door check, and cash becomes paid with no collection step. Open under Q-004 and Q-002. |
| `DF-012/DS-125/UI-105` | Notes only | Unverified | Partially Collected | DF-012-E006 | Confirm leads to the photo and the server check; no cash prompt. |
| `DF-012/DS-125/UI-107` | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E006 | Clear confirmation; the source adds an intermediate completion screen. Not observed in build 19. |
| `DF-012/DS-126` | Notes only | Unverified | Partially Collected | DF-012-E006, DF-012-E014 | Inline failure with no server attempt limit. Open under CF-023 and Q-004. |
| `DF-012/DS-126/UI-105` | Notes only | Unverified | Partially Collected | DF-012-E006, DF-012-E014 | Unlimited PIN attempts in the source. |
| `DF-012/DS-126/UI-106` | Notes only | Unverified | Partially Collected | DF-012-E006 | The server text equals the pictured sentence. Open under CF-023. |
| `DF-012/DS-127` | Notes only | Unverified | Partially Collected | DF-012-E005, DF-012-E010 | The source uses the revised failure form with seven reasons. Open under CF-008 and Q-013. |
| `DF-012/DS-127/UI-103` | Approve | Unverified | Partially Collected | DF-012-E005 | *Failed to Deliver* opens the form. Not observed in build 19. |
| `DF-012/DS-127/UI-108` | Notes only | Unverified | Partially Collected | DF-012-E010 | The source does not use the original five-reason form. Open under CF-008. |
| `DF-012/DS-129` | Notes only | Unverified | Partially Collected | DF-012-E001, DF-012-E010 | The failure is recorded; the captain keeps the job until hand-over, return or support. Open under Q-013. |
| `DF-012/DS-129/UI-108` | Notes only | Unverified | Partially Collected | DF-012-E010 | Submit records the failure in the source. Open under Q-013. |
| `DF-012/DS-128` | Notes only | Unverified | Partially Collected | DF-012-E010 | The source combines the Arabic reasons and the English checklist. Open under CF-008. |
| `DF-012/DS-128/UI-108` | Notes only | Unverified | Partially Collected | DF-012-E010 | Original form superseded in the source. Open under CF-008. |
| `DF-012/DS-128/UI-109` | Notes only | Unverified | Partially Collected | DF-012-E010 | Checklist and acknowledgement in the source. Open under CF-008. |
| `DF-012/DS-128/UI-110` | Notes only | Unverified | Partially Collected | DF-012-E010 | Arabic strings for the seven reasons exist. Open under CF-008. |
| `DF-012/DS-360` | Notes only | Unverified | Partially Collected | DF-012-E010 | Seven reasons in both languages in the source. Open under CF-008. |
| `DF-012/DS-360/UI-109` | Notes only | Unverified | Partially Collected | DF-012-E010 | Single choice; Other requires notes. Open under CF-008. |
| `DF-012/DS-361` | Notes only | Unverified | Partially Collected | DF-012-E010 | Checklist and acknowledgement gate Submit; the server does not record the acknowledgement. Open under Q-013. |
| `DF-012/DS-361/UI-109` | Notes only | Unverified | Partially Collected | DF-012-E010 | Three steps with call shortcuts in the source. Open under Q-013. |
| `DF-012/DR-078` | Notes only | Unverified | Partially Collected | DF-012-E005, DF-012-E015 | Cash stays *Not Paid* until delivery in the source. Open under Q-002. |
| `DF-012/DR-092` | Notes only | Unverified | Partially Collected | DF-012-E004, DF-012-E006 | Refusals leave the step open in the source. Open under CF-023 and Q-004. |
| `DF-012/DR-095` | Notes only | Unverified | Partially Collected | DF-012-E001 | Clear rule; implemented in the source, with two extra cards. Not observed in build 19. |
| `DF-012/DR-096` | Notes only | Unverified | Partially Collected | DF-012-E003 | Matches any nearby shared-delivery vendor in the source; "contracted" is undefined. Open under Q-012. |
| `DF-012/DR-097` | Notes only | Unverified | Partially Collected | DF-012-E004 | Implemented in the source, but the code is known to the captain. Open under Q-004. |
| `DF-012/DR-098` | Notes only | Unverified | Partially Collected | DF-012-E001, DF-012-E005, DF-012-E012 | The designed statuses and actions exist in the source. Actors per transition are open (Q-007). |
| `DF-012/DR-099` | Notes only | Confirmed Mismatch | Verified | DF-012-E006 | Home delivery offers the PIN only in the source. Basis: source-derived. Open under Q-004. |
| `DF-012/DR-100` | Notes only | Unverified | Partially Collected | DF-012-E004, DF-012-E006 | The sentence is used for the PIN failure in the source. Open under CF-023. |
| `DF-012/DR-101` | Approve | Unverified | Partially Collected | DF-012-E001, DF-012-E006 | Clear rule; the source adds an intermediate completion screen. Not observed in build 19. |
| `DF-012/DR-102` | Notes only | Unverified | Partially Collected | DF-012-E006, DF-012-E015 | Confirmation sets cash paid in the source; there is no collection step. Open under Q-002. |
| `DF-012/DR-103` | Notes only | Unverified | Partially Collected | DF-012-E010 | Reason and notes in the source. Open under Q-013 and CF-008. |
| `DF-012/DR-104` | Approve | Unverified | Partially Collected | DF-012-E001 | Clear rule; All, Delivered and Failed filters in the source. Not observed in build 19. |
| `DF-012/DR-167` | Notes only | Unverified | Partially Collected | DF-012-E006, DF-012-E014 | Four digits in the source, with no server attempt limit. Open under Q-004. |
| `DF-012/DR-168` | Reject | Unverified | Partially Collected | DF-012-E010 | Seven reasons in both languages in the source. Open under CF-008. |
| `DF-012/DR-169` | Notes only | Unverified | Partially Collected | DF-012-E010 | Checklist and acknowledgement in the app only. Open under Q-013. |
| `DF-012/DR-069` | Notes only | Unverified | Partially Collected | DF-012-E006, DF-012-E007 | The buyer sees the PIN in transit, but an open order read also returns it. Open under Q-002 and Q-004. |

## 15. Remaining limitations

- No DF-012 screen was reached in build 19. The app has no guest entry, and the emulator has no backend or test account, so runtime stopped at sign-in (RTB-E014). Every assessment is source-derived. Every item stays *Unverified*, except the three source-based *Confirmed Mismatch* items, until a non-production backend and fictional accounts exist.
- Figma is unavailable (D06). UI-096, UI-109 and UI-110 are generated mocks, and UI-099 is a pasted screenshot; none was viewed, and no visual equivalence is claimed.
- The source declares build 16. Equivalence with build 19 is not proven (D07). In particular, whether build 19's backend still returns the PIN in the order read is unverified.
- These configuration values live in files that were not opened, and their values are unknown: the photo-proof requirement (code default true), the device-gateway switch for locker flows (code default false, which means the legacy board), the default captain fee, the matching interval, and each vendor's matching window and radius. The ratings of DF-012-F005 and DF-012-F006 depend on the first two.
- No locker, board or device gateway was contacted. Door behaviour is described from source only.
- Live captain location: the captain app sends none (completed search, DF-012-E016). Customer-side tracking belongs to DF-013. The live-location endpoint has no viewer check but returns data only from an external delivery service that this snapshot does not feed.
- The CMS has no captain-delivery page, according to `review_matrix.csv` (search recorded there). The CMS snapshot dates from April 2026 (D08).
- Retention of customer contact data in the captain's job history is a policy question that no handoff statement covers.
- DF-007, DF-008 and DF-009 share the order, checkout and assignment code. DF-009 and DF-018 were not integrated when this draft was written, so possible duplicates are listed for the primary review.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 73 of 73 flow items and 4 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-012 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:44.222Z) |
| Native submission status | Submitted in the explorer and exported natively; 77 records in the flow export |
| Expected scoped decision items | 73 |
| Submitted scoped decision items | 73 |
| Approved count | 23 |
| Rejected count | 1 |
| Notes-only count | 49 |
| Linked questions answered | 2 (Q-004, Q-013) |
| Linked conflicts answered | 2 (CF-008, CF-023) |
| Missing review items | 0 |
| Pending management decisions | CF-008, CF-023, Q-004, Q-013 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `d5fa232314a62189ddea137cd54d3d6989e589628163335bac15894e8a45105a`) |

### Submission summary

- **Overall engineering assessment.** the designed captain journey, from assignment through pickup verification, transit, PIN or locker delivery and failure reporting, is clear in most steps and is built in the source, with each step bound to the signed-in captain. The flow as a whole stays at Notes only because the hand-over credentials (Q-004), the failure reasons and pre-submission checks (Q-013, CF-008), the inline verification message (CF-023), cash handling (Q-002) and the shared-matching scope (Q-012) remain open. Nothing was observed in build 19.
- **Main strengths.** the order lists and details follow the designed Assigned, Picked Up and Out for Delivery states; transit is refused until the pickup photo exists and all shared parcels are collected; delivery leads to a completion screen and the designed "Order successfully delivered" banner; the revised failure form with checklist and acknowledgement is built in both languages.
- **Main concerns.** the customer's delivery PIN is returned by an order read that any token holder can call (DF-012-F002, Critical); the server has no attempt limit on the four-digit PIN (DF-012-F003); older delivery endpoints take the captain's identity from the request and skip the PIN, door and assignment checks (DF-012-F005); a locker delivery is accepted without a door-opening record (DF-012-F006); cancelling during delivery leaves the captain's job open (DF-012-F008); captain steps are not serialized with other changes (DF-012-F009).
- **Remaining implementation risks.** the pickup code is held by the captain's app (DF-012-F001); cash becomes paid with no collection record (DF-012-F007); home delivery has no QR option (DF-012-F004); the waiting screen does not react to a match.
- **Remaining business decisions.** Q-004 (package and delivery credentials, retry limits, QR option), Q-013 and CF-008 (one reason set in both languages and whether the acknowledgement is recorded), CF-023 (where the inline message appears), Q-002 (cash collection record), Q-007 (actor per transition) and Q-012 (matching scope and decline).
- **Recommended improvements.** the PIN exposure, attempt limit, older endpoints, door-record gap and cancellation handling should be corrected before release regardless of the open decisions. The product owner should decide Q-004, Q-013, CF-008, CF-023 and Q-002; the team should then align the affected screens and retest the full journey with test captain and customer accounts in a non-production environment.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 5 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-012/DS-117` | Notes only | Approve | The end of the waiting window and the return to the assigned orders are clear under any matching scope; DR-096 governs which orders are matched during the wait, not how the wait ends. |
| `DF-012/DS-117/UI-095` | Notes only | Approve | The countdown ending and closing the waiting screen is clear and independent of the open matching scope. |
| `DF-012/DS-118` | Notes only | Approve | Opening Verify Pickup from an assigned order is clear; the credential question under Q-004 is decided at DS-119 and on the Verify Pickup screen, not at this navigation step. |
| `DF-012/DR-095` | Approve | Notes only | The rule's own product decision, how a captain changes online status, is open under Q-018, and in this flow availability determines whether the triggering assignment can be received; this aligns the decision with DF-013. |
| `DF-012/DR-168` | Notes only | Reject | The rule states two different reason sets for one failure form, five in English and seven in Arabic, so it cannot be built consistently as drawn; a Reject that names the deciding conflict follows the decision policy better than Notes only. |
