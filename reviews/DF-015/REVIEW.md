# DF-015 · Schedule a locker-to-locker dispatch: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Intended (ticket): schedule a locker-to-locker dispatch. A sender with a locker subscription sends a parcel from their own compartment to another person's locker. A delivery person carries it, and a photo and a door-closed confirmation record the deposit. |
| Main users | Signed-in senders with a live locker subscription (customer app, user mode). Recipients take part through DF-016 and DF-017: registered with a locker, registered without one, or unregistered. So does the invited delivery person, registered or guest. |
| Current implementation | Source-derived only. The locker dashboard opens an intro with *Start Now*. A five-step wizard follows. (1) *Receiver*: a phone lookup with a verified-name card. (2) *Package*: type, size, title and an optional description. (3) *Lockers*: the sender location, the recipient's locker or address, a time and an availability check. (4) *Delivery person*: optional phone lookup and a fee acknowledgement. (5) *Review*: the server's terms and an accept box. *Create order* re-checks both lockers on the server. When the recipient is registered and has a location, it holds a recipient door. It always holds a sender door with a six-digit access code. It creates a USER_LOCKER_DISPATCH order: CONFIRMED, cash on delivery, payment pending, zero price. It then invites the courier by push and SMS. The deposit screen opens the sender door once, uploads a photo and confirms the deposit. No QR code or access code is shown; the courier works from an SMS link. |
| Main observations | Source-derived. Strong points: the caller comes from the token, and guest tokens are refused. The server re-checks both lockers at create and chooses the doors by size. Each door leg opens once, with an exception based on the board's own reading. A deposit leg cannot open a compartment that holds another delivery's parcel. The sender's subscription must cover the slot, and the end date is checked. Defects: (1) The recipient and courier lookups return any account's name, stored phone number, user ID and locker sites. They also accept a user ID, e-mail or name in place of a phone (DF-015-F001). (2) Every dispatch hold is auto-assigned a platform captain. That captain can open the compartment and use up the invited courier's single opening (DF-015-F002). (3) Locker delivery trusts the recipient account ID sent by the app (DF-015-F003). (4) A deposit can be confirmed without opening the door, and any URL is accepted as proof (DF-015-F004). (5) A dispatch has no deadline before deposit, and the sender cannot retrieve a deposited parcel (DF-015-F005). (6) Creation is not idempotent and leaves a recipient hold behind on failure (DF-015-F006). (7) Cancellation leaves the courier invitation live (DF-015-F007). (8) No QR code or access code follows the deposit, unlike the design (DF-015-F008). (9) The mapping error is English only and suggests an action the screen does not offer (DF-015-F009). The delivery fee is agreed outside the app. Server texts are English only (DF-031-F007). |
| Evidence limitations | Not observed in build 19. The flow needs sign-in, a backend, fictional sender and recipient accounts with subscriptions, a fictional courier and locker hardware. Runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). The source declares build 16 (D07). Configuration was not read, so these are unknown: the push and SMS switches, the invitation lifetime, the collection grace period, the public link host and which hardware path is live. No hardware was contacted. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 30 Approve, 0 Reject, 31 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Confirmed Mismatch* for the flow, on exact source citations. DS-155 issues no QR code or access code (UI-115, UI-256, UI-257, DR-107). An unregistered recipient gets no stop message (DR-181). All other items are *Unverified*, and their source readings are mostly consistent. Design: 31 items are proposed for approval. 31 items, including the whole flow, stay *Notes only*. They wait for decisions on Q-006, Q-005, CF-009 and CF-024, and for an owner of the terms wording (DR-177). Nine findings: one Critical, two High, five Medium, one Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 14/14 · screen-at-step items 32/32 · rules 15/15 · acceptance criteria 4/4 · linked Q 2 · linked CF 2 · findings 9 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-015 · Schedule a locker-to-locker dispatch |
| Domain | Lockers and parcels |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-015 · `local/workbooks/DF-015.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-015) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Schedule a locker-to-locker dispatch. |
| Business area | Lockers and parcels |
| Actors | Primary: Sender · others: none |
| Trigger | Select Start Now and look up the recipient by mobile. |
| Preconditions | The pictured four-step route uses a registered recipient with a locker. |
| Inputs | Not stated in the ticket. Implemented: the recipient's phone, and the parcel type, size, title and optional description. Then the sender location, the recipient's locker location or an address (address line, building, apartment, driver note, map point) and a date and time. Optionally, the courier's phone with a fee acknowledgement. Then the terms acceptance. On the deposit screen: the door open, a camera photo and the closed confirmation. |
| Outputs | Not stated in the ticket. Implemented: a USER_LOCKER_DISPATCH order. It is CONFIRMED, cash on delivery, payment pending, with one zero-priced item. A sender hold (OUTGOING_PICKUP, two hours from the chosen time) carries a six-digit access code. When the recipient is registered and has a location, a recipient hold is created (INCOMING_DELIVERY, two hours starting four hours after the chosen time by default). When a courier is named, a courier invitation is created with a link token. A push goes to a registered recipient. After the deposit come a proof URL, door-open and deposit timestamps, and the status READY_FOR_DELIVERY (or ASSIGNED_TO_DELIVERY once a courier has accepted). |
| Completion condition | Sender confirms placement in the sender locker. A missing hardware mapping has its own error state. |
| Upstream dependencies | None |
| Downstream handoffs | DF-016 (linking steps DS-155, DS-156) |
| Blocking decision | Branch · Q-006 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-150 shows a verified recipient. | Source-derived: met. A registered match shows the *Verified receiver* card with the account name, and *Continue* needs an up-to-date lookup. The server returns more data than the card needs (DF-015-F001). Not observed in build 19. | Partially Collected | DF-015-E002 |
| AC-2 | DS-153 checks locker availability before review. | Source-derived: met. *Continue* on the Lockers step needs a successful check that returns `dispatchReady`, and the server re-checks both legs at create. A time change after the check is not caught until create. Not observed in build 19. | Partially Collected | DF-015-E004 |
| AC-3 | DS-155 includes a photo and door-closed confirmation. | Source-derived: partly met. The deposit screen asks for a camera photo and a *Locker closed with package inside* confirmation. Neither needs the door to have been opened. The closed state is the sender's own statement; no door status is read (DF-015-F004). Not observed in build 19. | Partially Collected | DF-015-E009 |
| AC-4 | DS-238 shows the mapping error. | Source-derived: partly met. A missing hardware mapping produces an error banner on the deposit screen. It is in English only and advises trying another locker, which this screen cannot offer (DF-015-F009). Not observed in build 19. | Partially Collected | DF-015-E012 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). On the locker dashboard, the sender taps *Schedule order dispatch*. The intro screen shows three benefits and *Start Now*. *Receiver* takes a phone number with a country code; *Look up* asks the server. A registered account shows the *Verified receiver* card with the name. An unregistered number shows an information banner (*Not on 3lababee yet — you can still send.*), and the sender may continue. *Package* asks for a type (shown under the label *Order Description*), a size, *What are you sending?* and an optional description. *Lockers* asks for the sender's location (live subscriptions only). For a registered recipient it offers a choice between their locker locations and an address; without locker locations, only the address is offered. It also asks for a date and time, and *Check locker availability* runs the check. When both legs pass, or the recipient leg is skipped, a card shows the assigned doors. *Delivery person* is optional: a phone lookup plus a fee acknowledgement. *Review* shows the server's terms text and *I understand — continue*. *Create order* creates the order and both holds and sends the invitation, then opens the deposit screen. There the sender taps *Open your locker*, takes a photo and taps *Locker closed with package inside*. The app requires a delivery person before this last step. A *Done* message follows, and the app returns to the previous screen. While the order is CONFIRMED, it reopens the deposit screen from the order list and the dashboard can cancel it. The courier then works from the SMS link (DF-016).

```mermaid
flowchart LR
  A["Locker dashboard: Schedule order dispatch"] --> B["Intro: Start Now"]
  B --> C["Receiver: phone lookup"]
  C -- "registered" --> V["Verified receiver card"]
  C -- "not registered" --> N["Info banner: you can still send"]
  V --> P["Package: type, size, title, description"]
  N --> P
  P --> L{"Lockers: sender location, locker or address, time"}
  L -- "check refused" --> L
  L -- "dispatchReady" --> K["Delivery person (optional): phone, fee acknowledgement"]
  K --> R["Review: server terms, accept"]
  R -- "Create order" --> O["CONFIRMED order, sender hold, recipient hold if verified, courier invited"]
  O --> D["Deposit: open door, photo, confirm"]
  D -- "mapping missing" --> E["Error banner (English)"]
  D -- "confirmed" --> Y["READY_FOR_DELIVERY, Done, courier works from SMS link (DF-016)"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-149 · Start Now

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Start Now |
| Expected system response (Designed) | Schedule Order Dispatch → Recipient lookup (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow needs sign-in, a backend and fictional accounts with locker subscriptions. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-015 row). |
| Source-derived behaviour (Implemented) | Implemented: the dashboard tile *Schedule order dispatch* is enabled when the user ID is known and pushes the intro screen. The intro shows *Send a Package From One Locker to Another*, three benefits (*Secure*, *Fast*, *Flexible*) and *Start Now*, in English and Arabic. *Start Now* replaces the intro with the wizard in user mode (no provider ID). The wizard has five steps: Receiver, Package, Lockers, Delivery person, Review. The first step is the phone lookup (DF-015-E001). |
| Source-derived reading | Consistent |
| Next state | Receiver step (UI-129). |
| Alternative branches | The same screen has a vendor variant (provider ID set). It has four steps and uses the vendor dispatch API, and its named route has no caller in the source. It is outside this flow (DF-015-E001). |
| Error scenarios | The tile is disabled while the user ID is unknown. No network call is made at this step. |
| Screens | UI-128, UI-129 |
| Rules | DR-120 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E001 |
| Findings | — |
| Outstanding questions | None for this step: CF-009 concerns the later steps, and every design variant starts with the recipient lookup. |

### DS-150 · Look up

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Look up — Recipient uses smart lockers on 3lababee • Registered with a locker |
| Expected system response (Designed) | Recipient lookup → Verified recipient (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the app needs a valid national number, composes it in international form and calls `GET /api/v1/user/dispatch/lookup-recipient`. The server takes the caller from the token, so guest tokens are refused and unverified accounts are accepted (SYS-F012). It resolves the input through the shared gift resolver: first as a user ID, then as an e-mail or exact name, then as phone candidates. For an active account it returns `registered`, the user ID, the display name, the account's stored phone and the recipient's subscription locations: name, address, coordinates and mapping ID. The app keeps the user ID and the name and shows the *Verified receiver* card. It preselects the first location and sets the destination to locker (DF-015-E002). |
| Source-derived reading | Consistent |
| Next state | Verified card; *Continue* enabled (DS-151). |
| Alternative branches | Registered without locker locations: the destination becomes address, in user mode only (DR-180). Unregistered: an information banner, and the sender may continue (DR-181; Q-006). |
| Error scenarios | A lookup failure resets the recipient and shows the *lookup failed* banner. Inputs shorter than eight characters are refused by the server, and invalid numbers by the app. |
| Screens | UI-129, UI-130 |
| Rules | DR-121, DR-127, DR-128 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E002 |
| Findings | DF-015-F001 |
| Outstanding questions | Q-006 governs the other lookup outcomes (DR-127), not the depicted registered-with-locker branch. Q-005 governs door access, not recipient identification. |

### DS-151 · Continue

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Continue |
| Expected system response (Designed) | Verified recipient → Parcel details (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* is enabled after a valid number and an up-to-date lookup, and it opens *Package*. That step shows a type selector under the label *Order Description*: Electronics, Documents, Clothes, Food, General. It also shows a size choice, *What are you sending?* and *Description (optional)* (DF-015-E001, DF-015-E003). |
| Source-derived reading | Consistent |
| Next state | Package step (UI-131). |
| Alternative branches | *Back* returns to Receiver; editing the phone makes the lookup stale and disables *Continue*. |
| Error scenarios | None at this step; no network call. |
| Screens | UI-130, UI-131 |
| Rules | DR-121, DR-122 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E001, DF-015-E003 |
| Findings | — |
| Outstanding questions | CF-009 (whether a destination choice comes before parcel details, and the step-2 field) and CF-024 (whether the address comes before parcel details for a registered recipient without a locker). |

### DS-152 · Continue

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Continue |
| Expected system response (Designed) | Parcel details → Select lockers (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* needs a type and a non-empty title, and it opens *Lockers*. Lockers lists the sender's live subscription locations, loaded from the accessible-locations endpoint for the user ID. It shows the recipient's locations or, for a registered recipient, a choice between locker and address. It also shows a date and time field and *Check locker availability*. The size was chosen on the Package step (DF-015-E003, DF-015-E004). |
| Source-derived reading | Consistent |
| Next state | Lockers step (UI-132). |
| Alternative branches | Registered recipient without locker locations: the address form replaces the recipient locker (DR-180, CF-024). Unregistered recipient: no recipient locker to choose (*The receiver isn't on 3lababee, so there's no locker to choose.*). |
| Error scenarios | A failure to load the sender's locations is ignored, so the list looks empty, as if the sender had no subscription (the pattern of DF-026-F005). |
| Screens | UI-131, UI-132 |
| Rules | DR-122, DR-123 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E003, DF-015-E004 |
| Findings | — |
| Outstanding questions | CF-009 (wizard shape and step-2 field) and CF-024 (address placement). |

### DS-153 · Check locker availability, then Continue

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Check locker availability, then Continue — Availability confirmed (inferred) |
| Expected system response (Designed) | Select lockers → Dispatch review (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the app posts the recipient phone and user ID, the sender location, the recipient location or the address route, the time and the size to `POST /api/v1/user/dispatch/check-lockers`. The server runs the shared QR-order availability check twice: the sender leg as SEND with the sender's subscription, and the recipient leg as RECEIVE with the recipient's subscription, four hours later by default. It skips the recipient leg for an address route, an unregistered recipient or a registered recipient without locations. It also skips the leg when that check fails internally. The response carries `dispatchReady`, the doors picked by size and the terms text. The app shows the assigned doors. *Continue* needs `dispatchReady` and a sender door. In the user flow it leads to *Delivery person*, then *Review* (DF-015-E004, DF-015-E005). |
| Source-derived reading | Consistent |
| Next state | Delivery person (an extra step), then Review (UI-133). |
| Alternative branches | Recipient leg skipped: the sender continues with an extra sentence in the terms text. Larger door assigned: the card says so. |
| Error scenarios | Sender or recipient unavailable: the reason and suggested actions are shown in English, and *Continue* stays disabled. A request failure appears in a snackbar. A later change of size or location clears the check; a change of time does not. |
| Screens | UI-132, UI-133 |
| Rules | DR-123, DR-124, DR-177, DR-178 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E004, DF-015-E005 |
| Findings | — |
| Outstanding questions | None for this step: checking before review is designed and is not contested by Q-006, Q-005, CF-009 or CF-024. The terms wording (DR-177) is assessed separately. |

### DS-154 · Create dispatch

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Create dispatch |
| Expected system response (Designed) | Dispatch review → Deposit in locker (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Create order* is enabled once the terms box is ticked. The app posts the recipient phone, user ID and name, the route, the time, the size, the sender door, the title and description, the acceptance flag and any courier phone with the fee acknowledgement. The server performs these steps in order. It checks acceptance and the route rules, and validates any courier. It re-runs the check for both legs and picks the sender door by size. When the recipient is registered and has a location, it holds a recipient door (INCOMING_DELIVERY, two hours). It holds the sender door (OUTGOING_PICKUP, two hours from the chosen time) with a six-digit access code. It then saves the order: USER_LOCKER_DISPATCH, CONFIRMED, cash on delivery, payment pending, one item priced zero (DF-015-E007). Each hold is auto-assigned a platform captain (DF-015-E008). A push goes to the recipient account named in the request (English, asynchronous). When a courier was named, the invitation is created in the same transaction, and its push and SMS go out after commit (DF-015-E006, DF-015-E010). The app replaces the wizard with the deposit screen, showing the door code and size from the response. |
| Source-derived reading | Consistent |
| Next state | Deposit in locker (UI-134). |
| Alternative branches | No courier named: the deposit screen offers a courier card. Address route: no recipient hold; the address is stored on the order, and the server requires the registered account linked to the phone. Unregistered recipient: no recipient hold; display name *Not on Alababee*. |
| Error scenarios | Refusals appear in an English snackbar: the sender door taken since the check, the recipient door no longer available, an ineligible courier. A failure after the recipient hold leaves that hold in place, and a retry creates a second dispatch (DF-015-F006). |
| Screens | UI-133, UI-134 |
| Rules | DR-124, DR-125, DR-177, DR-178, DR-182, DR-128 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E006, DF-015-E007, DF-015-E008, DF-015-E010 |
| Findings | DF-015-F002, DF-015-F003, DF-015-F006 |
| Outstanding questions | Q-005: may the sender reserve a door on the recipient's subscription without the recipient's consent, and who may open each compartment? |

### DS-155 · Open sender locker, take photo, confirm closed

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Open sender locker, take photo, confirm closed — QR picture reused at the start of the next row (alias `4770:1084`) |
| Expected system response (Designed) | Deposit in locker → Receive QR and access code (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the deposit screen shows the instruction *Put the package in the locker, take a clear photo showing it inside, close the door, then confirm here.* It also shows the door code and size when known, *Open your locker*, *Take photo inside locker*, the courier card and *Locker closed with package inside*. On *Open your locker*, the server checks the owner and the order type. It opens the door with the order's access code on the sender-deposit leg, once per hold, and records the open time. On the photo, the app takes a camera image, uploads it through the generic upload, which serves files publicly (SYS-F014), and stores the URL as sent. On *Confirm*, the app first requires a delivery person locally. The server requires a proof URL and a delivery person (an accepted invitation, or a pending one that has not expired) and sets READY_FOR_DELIVERY. If the courier had already accepted, it moves to ASSIGNED_TO_DELIVERY. Otherwise it completes, and so releases, the sender hold, and an accepted courier is notified. The app shows *Done* and returns. No QR code or access code is shown (DF-015-E009, DF-015-E014). |
| Source-derived reading | Inconsistent |
| Next state | Previous screen, with the order in READY_FOR_DELIVERY. The courier works from the invitation link (DF-016). |
| Alternative branches | Opened from the order list while CONFIRMED: the same screen, without the door code. |
| Error scenarios | The door does not open: banner with the server's message; a retry is possible. Confirm without a delivery person: refused by the app and the server. A photo and confirm without opening the door are accepted (DF-015-F004). |
| Screens | UI-134, UI-115 |
| Rules | DR-107, DR-125 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E009, DF-015-E014 |
| Findings | DF-015-F004, DF-015-F005, DF-015-F008 |
| Outstanding questions | Q-005: which proof confirms the deposit, and which credential the courier receives. |

### DS-232 · Look up recipient

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Look up recipient — Registered recipient found |
| Expected system response (Designed) | Parcel recipient lookup → Verified parcel recipient (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the same lookup as DS-150. A registered account shows the *Verified receiver* card with the name (DF-015-E002). |
| Source-derived reading | Consistent |
| Next state | Verified card (UI-186). |
| Alternative branches | As DS-150. |
| Error scenarios | As DS-150. |
| Screens | UI-185, UI-186 |
| Rules | DR-121 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E002 |
| Findings | DF-015-F001 |
| Outstanding questions | None for the depicted registered branch (see DS-150). |

### DS-233 · Enter parcel details

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Enter parcel details — Dispatch |
| Expected system response (Designed) | Verified parcel recipient → Parcel type, size and description (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the Package step asks for a type, a size, a required title (*What are you sending?*) and an optional description. The type is added to the description text sent to the server. The server requires a non-blank title (DF-015-E003). |
| Source-derived reading | Consistent |
| Next state | Package step complete; *Continue* enabled. |
| Alternative branches | Changing the size clears an earlier availability check. |
| Error scenarios | Missing type or title keeps *Continue* disabled. |
| Screens | UI-186, UI-258 |
| Rules | DR-122 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E003 |
| Findings | — |
| Outstanding questions | CF-009 (step-2 fields) and CF-024 (address before parcel details). |

### DS-234 · Choose sender and recipient lockers and time

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Choose sender and recipient lockers and time — Parcel details complete |
| Expected system response (Designed) | Parcel type, size and description → Select lockers (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: Lockers takes the sender location, the recipient's locker location (the first one preselected) or an address, and a date and time from the gift-flow schedule picker (default: one hour from now). The time is sent without a separate recipient time (DF-015-E004). |
| Source-derived reading | Consistent |
| Next state | Ready to check (DS-235). |
| Alternative branches | Address route for a registered recipient. Unregistered recipient: sender location and time only. |
| Error scenarios | Missing sender location or required recipient location: an error banner before the check. |
| Screens | UI-258, UI-132 |
| Rules | DR-123 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E004 |
| Findings | — |
| Outstanding questions | None for the locker route: CF-024 concerns only the address route. |

### DS-235 · Check both lockers

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Check both lockers — Availability returned |
| Expected system response (Designed) | Select lockers → Both dispatch lockers available (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the server checks the sender leg and, for a verified recipient with a location, the recipient leg. Each leg checks the subscription, the start and end dates, capacity and free doors of the size, and returns the doors picked by size. The app shows a card with both assigned doors (DF-015-E004). |
| Source-derived reading | Consistent |
| Next state | Both lockers available (UI-259). |
| Alternative branches | Recipient leg skipped (address, unregistered, no locations, internal failure): only the sender door is shown. |
| Error scenarios | Recipient full at that time: the reason and suggestions are shown, and *Continue* stays disabled. |
| Screens | UI-132, UI-259 |
| Rules | DR-128 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E004 |
| Findings | — |
| Outstanding questions | None: the check reserves nothing, so Q-005 applies at create (DS-154). |

### DS-236 · Continue to review and create dispatch

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Continue to review and create dispatch — Both lockers available |
| Expected system response (Designed) | Both dispatch lockers available → Dispatch review (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* leads to *Delivery person* (optional), then *Review*. Review shows the address, if any, the server's terms text and *I understand — continue*. It does not summarise the recipient, lockers, time or courier (DF-015-E004, DF-015-E005). |
| Source-derived reading | Consistent |
| Next state | Review (UI-133). |
| Alternative branches | A half-entered courier phone blocks *Continue* until the lookup succeeds and the fee box is ticked. |
| Error scenarios | None at this step. |
| Screens | UI-259, UI-133 |
| Rules | DR-124, DR-178 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E004, DF-015-E005 |
| Findings | — |
| Outstanding questions | None for the transition. The extra courier step is a CF-009 matter, recorded at DR-120. |

### DS-237 · Deposit parcel and record its placement

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Deposit parcel and record its placement — Dispatch created |
| Expected system response (Designed) | Dispatch review → Deposit in locker (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: creation (DS-154) leads to the deposit screen (DS-155). The placement record consists of the proof URL, the door-open time and the deposit time on the order, plus the door-opening ledger row and the contents change written when the door opens. No board status is read at confirmation (DF-015-E007, DF-015-E009). |
| Source-derived reading | Partly consistent |
| Next state | READY_FOR_DELIVERY. |
| Alternative branches | Resume from the order list while CONFIRMED. |
| Error scenarios | As DS-155 and DS-238. |
| Screens | UI-133, UI-134 |
| Rules | DR-125 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E007, DF-015-E009 |
| Findings | DF-015-F004, DF-015-F005 |
| Outstanding questions | Q-005: which proof confirms the deposit. |

### DS-238 · Read the locker mapping error

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Read the locker mapping error — Hardware mapping unavailable |
| Expected system response (Designed) | Deposit in locker → Deposit error when hardware mapping is missing (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: on both hardware paths, a compartment without a location or locker mapping produces an internal error text. The client maps it to *This locker is not linked to the hardware yet. Try another locker or contact support.* and drops the stable code. The dispatch service returns HTTP 400 with that sentence. The deposit screen shows it in an error banner. The app's own localized text for this error, in English and Arabic, is matched only by the code or by the words *mapping* and *not configured*, so it is not used (DF-015-E012). |
| Source-derived reading | Partly consistent |
| Next state | The deposit screen stays open; the order stays CONFIRMED. |
| Alternative branches | The sender can cancel from the dashboard and create a new dispatch. |
| Error scenarios | The suggested *another locker* cannot be chosen on this screen (DF-015-F009). |
| Screens | UI-134, UI-260 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-015-E012 |
| Findings | DF-015-F009 |
| Outstanding questions | None: the error state is designed, and no linked Q or CF changes it. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-149 | UI-128 | Design 4767:925, Design 4767:926, Design 4767:1175 | "Schedule Order Dispatch — Send a Parcel From a Locker to Another". Secure / Fast / "Flixable". Start Now: Primary screen | Approve | Unverified | Partially Collected | DF-015-E001 | Implemented: headline *Send a Package From One Locker to Another*, *Secure*, *Fast*, *Flexible* and *Start Now*, in English and Arabic. "Flixable" in the design is read as a typo for *Flexible*. No visual equivalence is claimed. |
| DS-149 | UI-129 | Design 4768:880 | Step 1 Recipient: phone number — Look up: Primary screen | Approve | Unverified | Partially Collected | DF-015-E001, DF-015-E002 | Implemented: *Receiver* step with a country code, a phone field and *Look up*; the indicator shows five steps. |
| DS-150 | UI-129 | Design 4768:880 | Step 1 Recipient: phone number — Look up: Primary screen | Approve | Unverified | Partially Collected | DF-015-E002 | Lookup by phone. The app requires a valid national number; the server accepts other identifiers too (DF-015-F001). |
| DS-150 | UI-130 | Design 4770:880 | Step 1 with "Verified recipient … Smart lockers · secure handoff" — Continue: State variant | Approve | Unverified | Partially Collected | DF-015-E002 | Implemented: *Verified receiver* card with the name. Smart-locker use is not stated on the card; the locker choices appear in Lockers. |
| DS-151 | UI-130 | Design 4770:880 | Step 1 with "Verified recipient … Smart lockers · secure handoff" — Continue: State variant | Approve | Unverified | Partially Collected | DF-015-E002 | *Continue* from the card opens Package. |
| DS-151 | UI-131 | Design 5204:1115 | Step 2 Parcel: "Order Description", parcel size (locker), "What are you sending?", description: Reference image (edited screenshot) | Notes only | Unverified | Partially Collected | DF-015-E003 | Implemented: *Order Description* labels a type selector; then size, *What are you sending?* (required) and *Description (optional)*. The label is contested by CF-009. |
| DS-152 | UI-131 | Design 5204:1115 | Step 2 Parcel: "Order Description", parcel size (locker), "What are you sending?", description: Reference image (edited screenshot) | Notes only | Unverified | Partially Collected | DF-015-E003 | *Continue* needs a type and a title (CF-009). |
| DS-152 | UI-132 | Design 4770:1078, Sites 597:663 | Step 3 Lockers: sender and recipient locker, deposit time, locker size, "Check locker availability": Reference image (pasted screenshot) | Approve | Unverified | Partially Collected | DF-015-E004 | Implemented: sender location, recipient locker or address, date and time, *Check locker availability*. The size is chosen on Package, not here. |
| DS-153 | UI-132 | Design 4770:1078, Sites 597:663 | Step 3 Lockers: sender and recipient locker, deposit time, locker size, "Check locker availability": Reference image (pasted screenshot) | Approve | Unverified | Partially Collected | DF-015-E004 | The check calls the server; *Continue* needs `dispatchReady` and a sender door. A time change keeps the old result. |
| DS-153 | UI-133 | Design 4770:1080, Sites 597:669 | Step 4 Review: terms and conditions — Create dispatch: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-015-E005 | Implemented: server terms and *I understand — continue*; no summary of recipient, lockers or time. Wording ownership is open (DR-177). |
| DS-154 | UI-133 | Design 4770:1080, Sites 597:669 | Step 4 Review: terms and conditions — Create dispatch: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-015-E005, DF-015-E007 | The button reads *Create order*, not *Create dispatch*. It is enabled after acceptance (DR-177). |
| DS-154 | UI-134 | Design 4770:1082, Sites 597:672 | "Deposit in locker": Open sender locker / Take photo inside locker / Locker closed with parcel inside: Reference image (pasted screenshot) | Approve | Unverified | Partially Collected | DF-015-E007, DF-015-E009 | Creation opens the deposit screen with the door code and size from the response. |
| DS-155 | UI-134 | Design 4770:1082, Sites 597:672 | "Deposit in locker": Open sender locker / Take photo inside locker / Locker closed with parcel inside: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-015-E009 | Implemented: the three actions and the courier card. The photo and confirm buttons do not depend on the open (DF-015-F004). The deposit proof is Q-005. |
| DS-155 | UI-115 | Design 4597:608, Sites 2404:1029 | "Receive New Order": QR code, "Access code 944911", Copy: Reference image (pasted screenshot) | Notes only | Confirmed Mismatch | Verified | DF-015-E009, DF-015-E014 | No QR code or access-code screen follows the deposit; a *Done* message is shown and the app returns. The server returns the sender's access code in the create response, but the app does not show it (DF-015-F008). |
| DS-232 | UI-185 | Sites 584:2491 | Parcel recipient lookup: Screen | Approve | Unverified | Partially Collected | DF-015-E002 | Same Receiver step as UI-129. |
| DS-232 | UI-186 | Sites 584:2687 | Verified parcel recipient: State / layout variant | Approve | Unverified | Partially Collected | DF-015-E002 | Same verified card as UI-130. |
| DS-233 | UI-186 | Sites 584:2687 | Verified parcel recipient: State / layout variant | Approve | Unverified | Partially Collected | DF-015-E002 | *Continue* to Package. |
| DS-233 | UI-258 | Sites 597:657 | Parcel type, size and description: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-015-E003 | Same Package step: type, size, title and description. The step-2 label is CF-009. |
| DS-234 | UI-258 | Sites 597:657 | Parcel type, size and description: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-015-E003 | *Continue* needs a type and a title (CF-009). |
| DS-234 | UI-132 | Design 4770:1078, Sites 597:663 | Step 3 Lockers: sender and recipient locker, deposit time, locker size, "Check locker availability": Reference image (pasted screenshot) | Approve | Unverified | Partially Collected | DF-015-E004 | Lockers step; the time picker is shared with the gift flow. |
| DS-235 | UI-132 | Design 4770:1078, Sites 597:663 | Step 3 Lockers: sender and recipient locker, deposit time, locker size, "Check locker availability": Reference image (pasted screenshot) | Approve | Unverified | Partially Collected | DF-015-E004 | The check covers both legs. A full recipient locker blocks *Continue* with a reason. |
| DS-235 | UI-259 | Sites 597:666 | Both dispatch lockers available: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-015-E004 | Implemented: a card with the sender and recipient doors assigned, and a note when a larger door is used. No visual equivalence is claimed. |
| DS-236 | UI-259 | Sites 597:666 | Both dispatch lockers available: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-015-E004 | *Continue* leads to Delivery person, then Review. |
| DS-236 | UI-133 | Design 4770:1080, Sites 597:669 | Step 4 Review: terms and conditions — Create dispatch: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-015-E005 | Review as above. The terms text repeats when both legs pass (DR-177). |
| DS-237 | UI-133 | Design 4770:1080, Sites 597:669 | Step 4 Review: terms and conditions — Create dispatch: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-015-E005, DF-015-E007 | *Create order* creates the dispatch (DR-177). |
| DS-237 | UI-134 | Design 4770:1082, Sites 597:672 | "Deposit in locker": Open sender locker / Take photo inside locker / Locker closed with parcel inside: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-015-E009 | Deposit screen. It is also reached from the order list for a CONFIRMED dispatch, then without the door code. Deposit proof is Q-005. |
| DS-238 | UI-134 | Design 4770:1082, Sites 597:672 | "Deposit in locker": Open sender locker / Take photo inside locker / Locker closed with parcel inside: Reference image (pasted screenshot) | Approve | Unverified | Partially Collected | DF-015-E009, DF-015-E012 | *Open your locker* fails with the mapping error. |
| DS-238 | UI-260 | Sites 597:675 | Deposit error when hardware mapping is missing: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-015-E012 | Implemented: an error banner with the server's English sentence. The app's Arabic text for this error is not used (DF-015-F009). |
| — | UI-249 | Sites 2872:927 | QR generator availability form: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-015-E004 | The dispatch check reuses the server availability check of the QR receive form (DF-014), with SEND and RECEIVE types. The handoff does not say how this screen applies to DF-015. |
| — | UI-255 | Sites 597:630 | Reservation disclaimer: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-015-E005 | The dispatch review shows the same reservation disclaimer as the QR receive flow, plus dispatch sentences. Wording ownership is open (DR-177). |
| — | UI-256 | Sites 597:634 | Receive new order QR with hidden code: Embedded screenshot / state | Notes only | Confirmed Mismatch | Verified | DF-015-E014 | The dispatch shows no QR code (DF-015-F008; Q-005). |
| — | UI-257 | Sites 597:637 | Receive new order code and pickup details: Embedded screenshot / state | Notes only | Confirmed Mismatch | Verified | DF-015-E014 | The dispatch shows no code or pickup details screen (DF-015-F008; Q-005). |

### Screen observations

- **Language.** All 186 dispatch keys of the app exist in English and Arabic. Server texts are English only and are shown verbatim: the terms, the availability reasons, refusals, the mapping error, the recipient push and the courier push and SMS (DF-031-F007).
- **Review content.** Review shows only the terms and an accept box. The sender does not see the recipient, doors, time or courier again before *Create order*. When both legs pass, the terms text is repeated, because both legs return it.
- **Labels.** The final button reads *Create order*; the design says *Create dispatch*. After a successful open, the confirmation banner repeats the button label *Open your locker* instead of the server's instruction.
- **Resumed deposit.** When the deposit screen is reopened from the order list, the door code and size are not passed, so the sender sees no door number.
- **Location load failure.** A failed load of the sender's locations is ignored and looks like having no subscription (the pattern of DF-026-F005).
- **Not assessed.** Large text, right-to-left layout at runtime and TalkBack. Figma is unavailable, so no visual equivalence is claimed.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-107 · A Receive New Order reservation produces a QR code and a code the owner can copy and share.

| Field | Value |
|---|---|
| Requirement | A Receive New Order reservation produces a QR code and a code the owner can copy and share. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Locker owner; when Reservation confirmed |
| Enforced at | Not enforced in the dispatch path. The sender's access code is generated at create ([`generateAccessCode` ReservationService.kt:397-399](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L397-L399)) and stored on the order. The deposit confirmation ([`_confirm` schedule_dispatch_deposit_screen.dart:190-235](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L190-L235)) shows neither the code nor a QR code. |
| Implementation behaviour | Implemented: the dispatch replaces the QR code and access code with a courier invitation. That is an SMS link carrying a 12-character token, a push for registered couriers, and a one-time code sent to a guest courier's phone before a door opens (DF-015-E006). |
| User-facing behaviour | After *Locker closed with package inside*: a *Done* message and a return to the previous screen (DF-015-E009). |
| Exceptions | The code is present in the create response and in order reads (the DF-007-F002 class); the app ignores it (DF-015-E014). |
| Consistency | Inconsistent |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-015-E006, DF-015-E009, DF-015-E014 |
| Rationale | Q-005 must decide which credential the courier receives. DR-107 belongs to the DF-014 receive flow; in DF-015 it applies only through DS-155. Basis: source-derived, build 19 equivalence unproven. |
| Findings | DF-015-F008 |

### DR-120 · The four-step locker dispatch mock shows Recipient, Parcel, Lockers and Review. The revised recipient-routing board uses six stages.

| Field | Value |
|---|---|
| Requirement | The four-step locker dispatch mock shows Recipient, Parcel, Lockers and Review. The revised recipient-routing board uses six stages. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Sender; when Sender opens the four-step dispatch wizard |
| Enforced at | App: [`_stepKeys` schedule_order_dispatch_screen.dart:64-70](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L64-L70) and [`_canLeaveCurrentStep` schedule_order_dispatch_screen.dart:637-652](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L637-L652). |
| Implementation behaviour | Implemented: the user flow has five steps: Receiver, Package, Lockers, Delivery person, Review. The vendor variant has four (DF-015-E001). |
| User-facing behaviour | A five-label step indicator. |
| Exceptions | For a registered recipient, the destination choice (locker or address) sits inside Lockers rather than in its own stage. |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E001 |
| Rationale | The design has two variants (CF-009), and the build matches neither exactly. A verdict needs the CF-009 decision. |
| Findings | — |

### DR-121 · The recipient is found by mobile number and checked for smart-locker use. A found recipient is shown as verified by name.

| Field | Value |
|---|---|
| Requirement | The recipient is found by mobile number and checked for smart-locker use. A found recipient is shown as verified by name. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Sender; when Sender looks up a recipient phone number |
| Enforced at | App: [`_lookup` schedule_order_dispatch_screen.dart:327-400](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L327-L400). Backend: [`lookup` DispatchRecipientLookup.kt:17-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchRecipientLookup.kt#L17-L50) and [`findUserByIdentifier` GiftRecipientLookup.kt:28-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientLookup.kt#L28-L40). |
| Implementation behaviour | Implemented: lookup by phone. An active account returns `registered` with the name and the subscription locations (DF-015-E002). |
| User-facing behaviour | *Verified receiver* and the name. |
| Exceptions | Smart-locker use is reflected by the returned locations, not by a badge. The server also accepts a user ID, e-mail or name, and returns the stored phone, the user ID and mapping IDs (DF-015-F001). |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E002 |
| Rationale | The design is clear. Q-006 governs what happens after a negative lookup, not this rule. The over-disclosure is an implementation finding. |
| Findings | DF-015-F001 |

### DR-122 · The parcel step asks for a type, a parcel size matching a locker door, what is being sent, and an optional description.

| Field | Value |
|---|---|
| Requirement | The parcel step asks for a type, a parcel size matching a locker door, what is being sent, and an optional description. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Sender; when Sender enters parcel details |
| Enforced at | App: [`_buildParcelStep` schedule_order_dispatch_screen.dart:1298-1356](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1298-L1356). Backend: [`UserDispatchCreateRequest` UserDispatchDto.kt:27-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchDto.kt#L27-L60) (non-blank title). |
| Implementation behaviour | Implemented: five types, a size choice, a required title and an optional description. The type is folded into the description text (DF-015-E003). |
| User-facing behaviour | *Order Description* (type), *Choose a size*, *What are you sending?*, *Description (optional)*. |
| Exceptions | The type is not a separate server field. |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E003 |
| Rationale | The fields match the rule, but CF-009 contests the step-2 field (*Order Description* against *Parcel type*). |
| Findings | — |

### DR-123 · The lockers step takes the sender's and recipient's locker, a deposit time and a locker size, and offers "Check locker availability" before Continue.

| Field | Value |
|---|---|
| Requirement | The lockers step takes the sender's and recipient's locker, a deposit time and a locker size, and offers "Check locker availability" before Continue. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Sender; when Sender selects lockers for dispatch |
| Enforced at | App: [`_buildLockerStep` schedule_order_dispatch_screen.dart:1468-1564](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1468-L1564) and [`_checkLockers` schedule_order_dispatch_screen.dart:402-481](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L402-L481). Backend: [`check` DispatchLockerCheckSupport.kt:103-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L103-L249). |
| Implementation behaviour | Implemented: sender location, recipient location or address, time and a check before *Continue*. The server re-checks at create (DF-015-E004). |
| User-facing behaviour | *Check locker availability* and the assigned-doors card. |
| Exceptions | The size is chosen on Package. A time change does not clear the check ([`_pickSlot` schedule_order_dispatch_screen.dart:574-578](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L574-L578)); size and location changes do. |
| Consistency | Partly consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E004 |
| Rationale | The design is clear, and no linked Q or CF changes it for the locker route. The differences are implementation details. |
| Findings | — |

### DR-124 · The dispatch review displays a reservation/time-window condition.

| Field | Value |
|---|---|
| Requirement | The dispatch review displays a reservation/time-window condition. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Sender; when Sender reviews dispatch terms |
| Enforced at | Backend: [`DISCLAIMER_TEXT` QrOrderService.kt:96-103](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L96-L103) and [`disclaimerParts` DispatchLockerCheckSupport.kt:182-195](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L182-L195). App: [`_buildReviewStep` schedule_order_dispatch_screen.dart:1566-1610](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1566-L1610). |
| Implementation behaviour | Implemented: Review shows the server text, including *Time Limits: Each locker reservation has a specified time window. Items must be collected within this period.* Both the app and the server require acceptance (DF-015-E005). |
| User-facing behaviour | English text, repeated when both legs pass. |
| Exceptions | The text does not state the dispatch's own windows: two hours for the sender, and two hours for the recipient, four hours later. |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E005 |
| Rationale | The design asks for a time-window condition on the review, and the build shows one. The wording itself is a DR-177 matter. |
| Findings | — |

### DR-125 · The deposit instructions ask the sender to open the locker, photograph the parcel inside, close the door and confirm.

| Field | Value |
|---|---|
| Requirement | The deposit instructions ask the sender to open the locker, photograph the parcel inside, close the door and confirm. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Sender; when Dispatch created |
| Enforced at | App: [`dispatch_confirm_closed` schedule_dispatch_deposit_screen.dart:282-320](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L282-L320). Backend: [`confirmDeposit` UserDispatchService.kt:393-441](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L393-L441). |
| Implementation behaviour | Implemented: the instruction text and the three buttons. The server requires a proof URL and a delivery person; it does not require the door open or read the door's state (DF-015-E009). |
| User-facing behaviour | *Put the package in the locker, take a clear photo showing it inside, close the door, then confirm here.* |
| Exceptions | The photo and confirm can happen without the open (DF-015-F004). |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E009 |
| Rationale | Q-005 asks which proof confirms a deposit, and this rule is that proof. |
| Findings | DF-015-F004 |

### DR-127 · The recipient lookup branches on registration and smart-locker availability.

| Field | Value |
|---|---|
| Requirement | The recipient lookup branches on registration and smart-locker availability. |
| Supporting evidence | Handoff: Depicted example · Business policy · service behavior · Approval pending; actor Sender; when Lookup returns the recipient’s registration and locker status |
| Enforced at | App: [`_lookup` schedule_order_dispatch_screen.dart:327-400](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L327-L400) and [`_buildRecipientLocationSection` schedule_order_dispatch_screen.dart:1612-1670](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1612-L1670). Backend: [`check` DispatchLockerCheckSupport.kt:103-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L103-L249). |
| Implementation behaviour | Implemented: registered with locations: locker (the default) or address. Registered without locations: address only, in user mode. Unregistered: an information banner and the sender continues. A failed recipient check is treated like an unregistered recipient (DF-015-E002, DF-015-E004). |
| User-facing behaviour | A segmented locker or address choice; an information banner for unregistered numbers. |
| Exceptions | No stop message for unregistered recipients (DR-181). |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E002, DF-015-E004 |
| Rationale | Which branches apply is Q-006. |
| Findings | — |

### DR-128 · The dispatch help describes checking both lockers and reserving suitable doors.

| Field | Value |
|---|---|
| Requirement | The dispatch help describes checking both lockers and reserving suitable doors. |
| Supporting evidence | Handoff: Explicit design text · Policy described in design · Approval pending; actor Sender; when Locker-to-locker dispatch |
| Enforced at | App: help topic [`feature_help_send_steps` en.json:1213-1216](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1213-L1216). Backend: [`check` DispatchLockerCheckSupport.kt:103-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L103-L249) and [`createDispatch` UserDispatchService.kt:102-280](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L102-L280). |
| Implementation behaviour | Implemented: the server checks both legs and reserves both doors, by size, at create (DF-015-E004, DF-015-E007). |
| User-facing behaviour | The help (English and Arabic) says *The app checks which doors are free*; it does not mention the reservation. |
| Exceptions | The recipient door is reserved only for a registered recipient with a location. |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E004, DF-015-E007 |
| Rationale | The design statement is clear, and no linked Q or CF changes the help text. Who may reserve the recipient's door is assessed at DS-154 under Q-005. |
| Findings | — |

### DR-177 · The displayed terms include liability and compliance language. Ownership and approval of this wording remain open.

| Field | Value |
|---|---|
| Requirement | The displayed terms include liability and compliance language. Ownership and approval of this wording remain open. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Sender; when Sender reviews dispatch terms |
| Enforced at | Backend: [`DISCLAIMER_TEXT` QrOrderService.kt:96-103](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L96-L103). |
| Implementation behaviour | Implemented: clauses on reservation policy, time limits, liability (*not responsible for any loss, damage, or theft*) and compliance. The server checks the acceptance flag at create (DF-015-E005). |
| User-facing behaviour | English only; no owner or version is shown. |
| Exceptions | Whether the accepted text or its version is stored was not traced. |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E005 |
| Rationale | The design itself leaves ownership and approval of the wording open. A legal or product owner must approve the text. |
| Findings | — |

### DR-178 · The review offers Create dispatch. The sentence about photographing the locker is partially cropped.

| Field | Value |
|---|---|
| Requirement | The review offers Create dispatch. The sentence about photographing the locker is partially cropped. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Sender; when Sender reaches dispatch review |
| Enforced at | App: [`_primaryNav` schedule_order_dispatch_screen.dart:654-676](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L654-L676). Backend: [`disclaimerParts` DispatchLockerCheckSupport.kt:182-195](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L182-L195). |
| Implementation behaviour | Implemented: the last step's button creates the dispatch once the terms are accepted. The photo sentence is shown in full: *After opening the locker you must photograph the package inside before closing, then confirm drop-off in the app.* (DF-015-E005). |
| User-facing behaviour | The button reads *Create order*. |
| Exceptions | None. |
| Consistency | Partly consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E005 |
| Rationale | The design is clear. The cropped sentence is read as the full sentence the build shows. The button label differs. |
| Findings | — |

### DR-179 · A registered recipient with a locker may receive at a locker or at a location. The latter path requests an address.

| Field | Value |
|---|---|
| Requirement | A registered recipient with a locker may receive at a locker or at a location. The latter path requests an address. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Sender; when Recipient lookup result / Recipient has a locker |
| Enforced at | App: [`_buildRecipientLocationSection` schedule_order_dispatch_screen.dart:1612-1670](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1612-L1670). Backend: [`resolve` DispatchRecipientDestinationRules.kt:16-51](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchRecipientDestinationRules.kt#L16-L51). |
| Implementation behaviour | Implemented: a locker or address choice. The address needs a line of at least five characters and valid coordinates, and it cannot be combined with a locker (DF-015-E004). |
| User-facing behaviour | A segmented choice with address, building, apartment, driver note and map point. |
| Exceptions | User mode only; the vendor variant has no address route. |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E004 |
| Rationale | In DF-015 this rule is flow-level context, owned by DF-017. Which routes apply is Q-006. |
| Findings | — |

### DR-180 · A registered recipient without a locker follows an address path.

| Field | Value |
|---|---|
| Requirement | A registered recipient without a locker follows an address path. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Sender; when Lookup finds a registered recipient without a locker |
| Enforced at | App: [`_lookup` schedule_order_dispatch_screen.dart:327-400](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L327-L400) (address by default when no locations). Backend: [`requireRegisteredRecipientForAddress` UserDispatchService.kt:313-321](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L313-L321). |
| Implementation behaviour | Implemented: without locations, the locker segment is disabled and the address form is shown. For an address route, the server requires the registered account linked to the phone (DF-015-E004, DF-015-E007). |
| User-facing behaviour | Address form in the Lockers step, after parcel details. |
| Exceptions | None found. |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E004, DF-015-E007 |
| Rationale | Flow-level context, owned by DF-017. Q-006 (route) and CF-024 (address before or after parcel details) are open. |
| Findings | — |

### DR-181 · An unregistered recipient is shown a stop message.

| Field | Value |
|---|---|
| Requirement | An unregistered recipient is shown a stop message. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Sender; when Lookup finds an unregistered recipient |
| Enforced at | Not enforced. App: [`_lookup` schedule_order_dispatch_screen.dart:327-400](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L327-L400) (information banner, not an error). Backend: [`check` DispatchLockerCheckSupport.kt:103-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L103-L249) (recipient leg skipped). |
| Implementation behaviour | Implemented: the sender continues. There is no recipient hold, and the courier is told to hand the parcel over in person (DF-016) (DF-015-E002, DF-015-E004). |
| User-facing behaviour | [`dispatch_not_registered_hint` en.json:980](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L980): *Not on 3lababee yet — you can still send.* |
| Exceptions | None. |
| Consistency | Inconsistent |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-015-E002, DF-015-E004 |
| Rationale | Q-006 must decide whether unregistered recipients are allowed. Basis: source-derived, build 19 equivalence unproven. |
| Findings | — |

### DR-182 · The sender supplies the carrier phone and the text describes a link to the carrier.

| Field | Value |
|---|---|
| Requirement | The sender supplies the carrier phone and the text describes a link to the carrier. |
| Supporting evidence | Handoff: Explicit design text · Policy described in design · Approval pending; actor Sender; when Sender schedules a carrier for a dispatch |
| Enforced at | App: [`_buildCourierStep` schedule_order_dispatch_screen.dart:1119-1271](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1119-L1271). Backend: [`inviteCourier` DispatchCourierService.kt:188-263](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L188-L263) and [`invitationLink` DispatchCourierNotifier.kt:303-308](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierNotifier.kt#L303-L308). |
| Implementation behaviour | Implemented: the sender enters the courier phone. A lookup marks the number as a registered or guest courier, and the sender acknowledges that the fee is agreed outside the app. The invitation SMS carries a link (the configured public host plus a 12-character token) (DF-015-E006). |
| User-facing behaviour | The help says the courier does not need the app, and the fee is agreed directly. |
| Exceptions | The courier step is optional at create; a courier is required before the deposit is confirmed. |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-015-E006 |
| Rationale | The design statement is clear and implemented. The courier's door rights are a Q-005 matter outside this rule. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The flow earns nothing in the app. The order is recorded as cash on delivery, payment pending, with a zero total. The courier fee is settled between sender and courier, and both acknowledgements are stored on the invitation. Whether dispatch should earn revenue is a product decision, and the zero-total pending record may mislead order reports. Trust is at risk from the lookup exposure (DF-015-F001) and the captain's door access (DF-015-F002). The terms carry a liability waiver that no owner has approved, in English only. | DF-015-E002, DF-015-E005, DF-015-E006, DF-015-E007, DF-015-E008 | DF-015-F001, DF-015-F002, DF-015-R07 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The path is complete from lookup to deposit. The DF-016 handoff differs from the design: the courier receives an SMS link, not a QR code (DF-015-F008). DF-017's unregistered branch is built as *send anyway* (DR-181). No dispatch-level lifecycle exists: there is no deposit deadline and no retrieval (DF-015-F005; Q-007 owns the state machine). Open decisions: Q-006, Q-005, CF-009, CF-024. | DF-015-E002, DF-015-E004, DF-015-E011, DF-015-E014 | DF-015-F005, DF-015-F008, DF-015-R03, DF-015-R05 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The steps are clear and gated, and the app copy is in English and Arabic. Friction: server texts are English only (DF-031-F007). The review has no summary and repeats the terms. A time change keeps the old check. A resumed deposit shows no door number. A failed location load looks like *no subscription*. The mapping error advises an impossible action (DF-015-F009). | DF-015-E004, DF-015-E005, DF-015-E009, DF-015-E012 | DF-015-F009, DF-015-R06 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strong points: the caller comes from the token; both legs are re-checked at create; the server chooses doors by size; doors open once per leg with a board-based exception; a deposit cannot open into another delivery's parcel; the invitation token is cryptographically random. Gaps: lookup over-disclosure (DF-015-F001); auto-assigned captains (DF-015-F002); the recipient ID taken from the request (DF-015-F003); an unenforced deposit sequence (DF-015-F004); a non-idempotent create with orphan holds (DF-015-F006); the error code dropped (DF-015-F009). Shared: SYS-F003, SYS-F012, SYS-F013, SYS-F014. | DF-015-E002, DF-015-E006, DF-015-E007, DF-015-E008, DF-015-E009, DF-015-E012 | DF-015-F001, DF-015-F002, DF-015-F003, DF-015-F004, DF-015-F006, DF-015-R01, DF-015-R02, DF-015-R04 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The CMS snapshot has no dispatch view and no retrieval action (SYS-F004). A deposited parcel that the sender wants back needs operator help (DF-015-F005). Each dispatch removes up to two captains from the auto-assignment pool (DF-015-F002). Cancelled dispatches keep sending courier reminders (DF-015-F007). Positive: invitation delivery receipts (push and SMS timestamps, failure reason) are stored. | DF-015-E008, DF-015-E011, DF-015-E013 | DF-015-F005, DF-015-F007, DF-015-R03 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Give the dispatch one lifecycle that the sender can see. Show a review summary before create, set a deposit deadline that releases both holds and tells the courier, and offer *retrieve my parcel* while no courier has collected. Decide the courier credential once, for DF-015 and DF-016. | DF-015-E009, DF-015-E011, DF-015-E014 | DF-015-R03, DF-015-R05 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The flow needs sign-in, a backend, fictional sender and recipient accounts with locker subscriptions and a fictional courier. The isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-015). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Locker dashboard, *Schedule order dispatch* (signed in), then the intro and *Start Now*. Resume: the order list opens the deposit screen for a CONFIRMED dispatch. |
| Evidence still needed | Use an approved non-production backend and these fictional parties: a sender with subscriptions at two locations, three recipients (registered with a locker, registered without one, unregistered), a registered courier, a guest courier and a simulated board. Do not operate live lockers. Capture each step in English and Arabic: every lookup branch, check refusals (recipient full, degraded check), create with a forced timeout and retry, deposit (open, photo, confirm), the mapping error, and cancellation before deposit. Confirm the pushes and SMS in a sandbox. Retest DF-015-F001 to DF-015-F003 with a second account and a fictional captain. |

## 8. Source traceability

Roots: mobile `mobile-codex-release-feedback-20261025/`; backend `3lababee-new/src/main/kotlin/org/cyber/alababee/`; migrations `3lababee-new/src/main/resources/db/migration/`; cms `3lababee-cms-portal-only/`.

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06). Nodes kept: Design 4767:925, 4767:926, 4767:1175, 4768:880, 4770:880, 5204:1115, 4770:1076, 4770:1078, 4770:1080, 4770:1082, 4770:1084 (alias), 4597:608, 5338:1097, 5324:1106, 5319:1105, 5187:1142, 5334:1096, 5417:1096; Sites 597:663, 597:669, 597:672, 2404:1029, 584:2491, 584:2687, 597:657, 597:666, 597:675, 2872:927, 597:630, 597:634, 597:637, 779:637; notes 4767:1196, 5319:1105, 779:637 | — | — | The designed transitions rest on handoff text | — |
| All | APK | Unverified: not reachable without sign-in and a backend; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-149 | Flutter | [`onScheduleDispatch` locker_dashboard_screen.dart:419-430](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L419-L430) | `onScheduleDispatch` | 419-430 | Dashboard pushes the intro | DF-015-E001 |
| DS-149 | Flutter | [`schedule_order_dispatch` locker_dashboard_screen.dart:916-919](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L916-L919) | `schedule_order_dispatch` | 916-919 | Tile enabled when the user ID is known | DF-015-E001 |
| DS-149 | Flutter | [`_start` dispatch_intro_screen.dart:36-43](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_intro_screen.dart#L36-L43) | `_start` | 36-43 | *Start Now* opens the wizard in user mode | DF-015-E001 |
| DS-149 | Flutter | [`dispatch_intro_start` en.json:966-973](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L966-L973) | `dispatch_intro_start` | 966-973 | Intro copy | DF-015-E001 |
| DS-149, DS-151 | Flutter | [`_stepKeys` schedule_order_dispatch_screen.dart:64-70](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L64-L70) | `_stepKeys` | 64-70 | Five steps in user mode | DF-015-E001 |
| DS-151, DS-152 | Flutter | [`_canLeaveCurrentStep` schedule_order_dispatch_screen.dart:637-652](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L637-L652) | `_canLeaveCurrentStep` | 637-652 | Step gates | DF-015-E001 |
| DS-153, DS-236 | Flutter | [`_primaryNav` schedule_order_dispatch_screen.dart:654-676](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L654-L676) | `_primaryNav` | 654-676 | *Create order* after acceptance | DF-015-E005 |
| DS-149 | Flutter | [`scheduleOrderDispatchScreen` app_router.dart:721-729](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L721-L729) | `scheduleOrderDispatchScreen` | 721-729 | Vendor variant route (no caller found) | DF-015-E001 |
| DS-150, DS-232 | Flutter | [`_lookup` schedule_order_dispatch_screen.dart:327-400](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L327-L400) | `_lookup` | 327-400 | Lookup, branches, failure banner | DF-015-E002 |
| DS-150, DS-232 | Flutter | [`_buildPhoneStep` schedule_order_dispatch_screen.dart:678-860](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L678-L860) | `_buildPhoneStep` | 678-860 | Receiver step | DF-015-E002 |
| DS-150, DS-232 | Flutter | [`_RecipientFoundCard` schedule_order_dispatch_screen.dart:2390](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L2390) | `_RecipientFoundCard` | 2390 | Verified card | DF-015-E002 |
| DS-150, DS-232 | API | [`dispatchUserLookupRecipient` alababee_api.dart:1106-1110](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1106-L1110) | `dispatchUserLookupRecipient` | 1106-1110 | `GET v1/user/dispatch/lookup-recipient`; the X-User-Id header is ignored by the server | DF-015-E002 |
| DS-150, DS-232 | Backend | [`lookupRecipient` UserDispatchController.kt:41-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchController.kt#L41-L50) | `lookupRecipient` | 41-50 | Caller from the token | DF-015-E002 |
| DS-150, DS-232 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | Numeric principal only; guests get 401 | DF-015-E002 |
| DS-150, DS-232 | Backend | [`lookup` DispatchRecipientLookup.kt:17-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchRecipientLookup.kt#L17-L50) | `lookup` | 17-50 | Returns user ID, name, stored phone, locations | DF-015-E002 |
| DS-150, DS-232 | Backend | [`findUserByIdentifier` GiftRecipientLookup.kt:28-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientLookup.kt#L28-L40) | `findUserByIdentifier` | 28-40 | User ID, e-mail or name, then phone | DF-015-E002 |
| DS-150 | Backend | [`DispatchRecipientLookupResponse` VendorDispatchDto.kt:15-23](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/VendorDispatchDto.kt#L15-L23) | `DispatchRecipientLookupResponse` | 15-23 | Response fields | DF-015-E002 |
| DS-150 | Backend | [`mappingId` LockerDto.kt:104-126](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/dto/LockerDto.kt#L104-L126) | `mappingId` | 104-126 | Location address, coordinates, mapping ID | DF-015-E002 |
| DS-150, DS-152 | Backend | [`getUserAccessibleLocations` LockerController.kt:469-480](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L469-L480) | `getUserAccessibleLocations` | 469-480 | Locations for the path user, no owner check (SYS-E024 class B) | DF-015-E002 |
| DS-151, DS-233 | Flutter | [`_buildParcelStep` schedule_order_dispatch_screen.dart:1298-1356](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1298-L1356) | `_buildParcelStep` | 1298-1356 | Type, size, title, description | DF-015-E003 |
| DS-151, DS-233 | Flutter | [`_parcelTypeCodes` schedule_order_dispatch_screen.dart:862-868](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L862-L868) | `_parcelTypeCodes` | 862-868 | Five types | DF-015-E003 |
| DS-233 | Flutter | [`_composePackageDescription` schedule_order_dispatch_screen.dart:889-902](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L889-L902) | `_composePackageDescription` | 889-902 | Type folded into the description | DF-015-E003 |
| DS-151, DS-233 | Flutter | [`dispatch_parcel_type_label` en.json:982-992](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L982-L992) | `dispatch_parcel_type_label` | 982-992 | *Order Description* labels the type | DF-015-E003 |
| DS-152, DS-234 | Flutter | [`_buildLockerStep` schedule_order_dispatch_screen.dart:1468-1564](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1468-L1564) | `_buildLockerStep` | 1468-1564 | Lockers step | DF-015-E004 |
| DS-152, DS-234 | Flutter | [`_loadLocations` schedule_order_dispatch_screen.dart:151-185](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L151-L185) | `_loadLocations` | 151-185 | Load errors ignored | DF-015-E004 |
| DS-152, DS-234 | Flutter | [`_buildRecipientLocationSection` schedule_order_dispatch_screen.dart:1612-1670](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1612-L1670) | `_buildRecipientLocationSection` | 1612-1670 | Locker or address choice | DF-015-E004 |
| DS-234 | Flutter | [`_pickSlot` schedule_order_dispatch_screen.dart:574-578](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L574-L578) | `_pickSlot` | 574-578 | Time change keeps the check | DF-015-E004 |
| DS-153, DS-235 | Flutter | [`_checkLockers` schedule_order_dispatch_screen.dart:402-481](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L402-L481) | `_checkLockers` | 402-481 | Check request | DF-015-E004 |
| DS-153, DS-235 | Flutter | [`_invalidateLockerCheck` schedule_order_dispatch_screen.dart:904-910](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L904-L910) | `_invalidateLockerCheck` | 904-910 | Clears the check | DF-015-E004 |
| DS-235 | Flutter | [`_AutoLockerSummaryCard` schedule_order_dispatch_screen.dart:2081](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L2081) | `_AutoLockerSummaryCard` | 2081 | Assigned-doors card | DF-015-E004 |
| DS-153, DS-235 | API | [`dispatchUserCheckLockers` alababee_api.dart:1112-1116](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1112-L1116) | `dispatchUserCheckLockers` | 1112-1116 | `POST v1/user/dispatch/check-lockers` | DF-015-E004 |
| DS-152 | API | [`getUserAccessibleLockerLocations` alababee_api.dart:341-344](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L341-L344) | `getUserAccessibleLockerLocations` | 341-344 | Sender locations by path user ID | DF-015-E004 |
| DS-153, DS-235 | Backend | [`checkLockers` UserDispatchController.kt:52-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchController.kt#L52-L60) | `checkLockers` | 52-60 | Caller from the token | DF-015-E004 |
| DS-153, DS-235 | Backend | [`checkLockers` UserDispatchService.kt:66-89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L66-L89) | `checkLockers` | 66-89 | Recipient ID from the request | DF-015-E004 |
| DS-153, DS-235 | Backend | [`check` DispatchLockerCheckSupport.kt:103-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L103-L249) | `check` | 103-249 | Both legs, skips, readiness | DF-015-E004 |
| DS-153 | Backend | [`PICKUP_SLOT_HOURS` DispatchLockerCheckSupport.kt:33-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L33-L34) | `PICKUP_SLOT_HOURS` | 33-34 | Two-hour slot, four-hour transit default | DF-015-E004 |
| DS-153, DS-235 | Backend | [`checkAvailability` QrOrderService.kt:322-505](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L322-L505) | `checkAvailability` | 322-505 | Subscription, dates, capacity, doors | DF-015-E004 |
| DS-234 | Backend | [`resolve` DispatchRecipientDestinationRules.kt:16-51](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchRecipientDestinationRules.kt#L16-L51) | `resolve` | 16-51 | Address rules | DF-015-E004 |
| DS-153, DS-236 | Flutter | [`_buildReviewStep` schedule_order_dispatch_screen.dart:1566-1610](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1566-L1610) | `_buildReviewStep` | 1566-1610 | Terms and accept box only | DF-015-E005 |
| DS-153, DS-236 | Backend | [`DISCLAIMER_TEXT` QrOrderService.kt:96-103](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L96-L103) | `DISCLAIMER_TEXT` | 96-103 | Terms text | DF-015-E005 |
| DS-153, DS-236 | Backend | [`disclaimerParts` DispatchLockerCheckSupport.kt:182-195](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L182-L195) | `disclaimerParts` | 182-195 | Both legs' texts plus the photo sentence | DF-015-E005 |
| DS-154 | Flutter | [`_buildCourierStep` schedule_order_dispatch_screen.dart:1119-1271](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1119-L1271) | `_buildCourierStep` | 1119-1271 | Courier phone and fee acknowledgement | DF-015-E006 |
| DS-154 | Flutter | [`_lookupCourier` schedule_order_dispatch_screen.dart:1053-1117](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1053-L1117) | `_lookupCourier` | 1053-1117 | Courier lookup | DF-015-E006 |
| DS-155 | Flutter | [`DispatchCourierSenderCard` dispatch_courier_sender_card.dart:25](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_sender_card.dart#L25) | `DispatchCourierSenderCard` | 25 | Courier card on the deposit screen | DF-015-E006 |
| DS-154 | API | [`dispatchLookupCourier` alababee_api.dart:1146-1151](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1146-L1151) | `dispatchLookupCourier` | 1146-1151 | `GET v1/user/dispatch/lookup-courier` | DF-015-E006 |
| DS-154 | API | [`dispatchInviteCourier` alababee_api.dart:1159-1164](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1159-L1164) | `dispatchInviteCourier` | 1159-1164 | Later invitation | DF-015-E006 |
| DS-154 | Backend | [`lookupCourier` DispatchCourierService.kt:136-180](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L136-L180) | `lookupCourier` | 136-180 | Same resolver; returns user ID, name, stored phone | DF-015-E006 |
| DS-154 | Backend | [`inviteCourier` DispatchCourierService.kt:188-263](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L188-L263) | `inviteCourier` | 188-263 | One live invitation, expiry, token | DF-015-E006 |
| DS-154 | Backend | [`invitationTtlHours` DispatchCourierService.kt:74-76](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L74-L76) | `invitationTtlHours` | 74-76 | 12-hour default lifetime; 30-minute guest window | DF-015-E006 |
| DS-154 | Backend | [`INVITE_TOKEN_LENGTH` DispatchCourierService.kt:106-125](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L106-L125) | `INVITE_TOKEN_LENGTH` | 106-125 | 31-symbol alphabet, 12 characters, OTP attempts, invitable statuses | DF-015-E006 |
| DS-154 | Backend | [`newInviteToken` DispatchCourierService.kt:1706-1715](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1706-L1715) | `newInviteToken` | 1706-1715 | SecureRandom generator (stale doc comment) | DF-015-E006 |
| DS-154 | Backend | [`inviteLink` DispatchCourierService.kt:1718-1752](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1718-L1752) | `inviteLink` | 1718-1752 | Public landing data: status, sender name, courier name, title | DF-015-E006 |
| DS-154 | Backend | [`invitationLink` DispatchCourierNotifier.kt:303-308](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierNotifier.kt#L303-L308) | `invitationLink` | 303-308 | Configured public host plus `/d/` and the token | DF-015-E006 |
| DS-154 | External | [`sendInvitation` DispatchCourierNotifier.kt:57-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierNotifier.kt#L57-L120) | `sendInvitation` | 57-120 | Push and SMS, English | DF-015-E006, DF-015-E010 |
| DS-154 | DB | [`dispatch_delivery_invitations` V113__dispatch_delivery_invitations.sql:29-58](../../local/source/3lababee-new/src/main/resources/db/migration/V113__dispatch_delivery_invitations.sql#L29-L58) | `dispatch_delivery_invitations` | 29-58 | Invitation table, one PENDING per order | DF-015-E006 |
| DS-154 | DB | [`invite_token` V122__dispatch_invitation_invite_token.sql, lines 13-25](../../local/source/3lababee-new/src/main/resources/db/migration/V122__dispatch_invitation_invite_token.sql#L13-L25) | `invite_token` | 13-25 | Token column, plain text, unique | DF-015-E006 |
| DS-154, DS-237 | Flutter | [`_create` schedule_order_dispatch_screen.dart:483-572](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L483-L572) | `_create` | 483-572 | Create body; no idempotency key | DF-015-E007 |
| DS-154 | API | [`dispatchUserCreate` alababee_api.dart:1118-1122](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1118-L1122) | `dispatchUserCreate` | 1118-1122 | `POST v1/user/dispatch/create` | DF-015-E007 |
| DS-154 | Backend | [`create` UserDispatchController.kt:62-70](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchController.kt#L62-L70) | `create` | 62-70 | Caller from the token | DF-015-E007 |
| DS-154 | Backend | [`UserDispatchCreateRequest` UserDispatchDto.kt:27-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchDto.kt#L27-L60) | `UserDispatchCreateRequest` | 27-60 | Recipient ID and name from the client | DF-015-E007 |
| DS-154 | Backend | [`createDispatch` UserDispatchService.kt:102-280](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L102-L280) | `createDispatch` | 102-280 | Re-check, holds, order, push, invitation | DF-015-E007 |
| DS-154 | Backend | [`requireRegisteredRecipientForAddress` UserDispatchService.kt:313-321](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L313-L321) | `requireRegisteredRecipientForAddress` | 313-321 | Phone-to-ID check for addresses only | DF-015-E007 |
| DS-154 | Backend | [`reserveRecipientLockerIfVerified` DispatchLockerCheckSupport.kt:458-494](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L458-L494) | `reserveRecipientLockerIfVerified` | 458-494 | INCOMING_DELIVERY hold for the request's user | DF-015-E007 |
| DS-154 | Backend | [`createOrderReservation` ReservationService.kt:84-229](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L84-L229) | `createOrderReservation` | 84-229 | Own transaction, lock, occupancy, budget, access code | DF-015-E007 |
| DS-154 | Backend | [`generateAccessCode` ReservationService.kt:397-399](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L397-L399) | `generateAccessCode` | 397-399 | Six-digit code | DF-015-E007 |
| DS-154 | Backend | [`dispatchProofImageUrl` OrdersEntity.kt:179-200](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L179-L200) | `dispatchProofImageUrl` | 179-200 | Dispatch fields on the order | DF-015-E007 |
| DS-154 | DB | [`recipient_phone` V46__vendor_dispatch_orders.sql:2-7](../../local/source/3lababee-new/src/main/resources/db/migration/V46__vendor_dispatch_orders.sql#L2-L7) | `recipient_phone` | 2-7 | Dispatch columns; base table not in Flyway (SYS-F003) | DF-015-E007 |
| DS-154 | DB | [`orders` V56__dispatch_recipient_locker_hold.sql:2](../../local/source/3lababee-new/src/main/resources/db/migration/V56__dispatch_recipient_locker_hold.sql#L2) | `orders` | 2 | Recipient hold columns | DF-015-E007 |
| DS-154 | DB | [`orders` V137__dispatch_required_locker_size.sql:13](../../local/source/3lababee-new/src/main/resources/db/migration/V137__dispatch_required_locker_size.sql#L13) | `orders` | 13 | Required size column | DF-015-E007 |
| DS-154 | Backend | [`autoAssignDeliveryPerson` ReservationService.kt:217-225](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L217-L225) | `autoAssignDeliveryPerson` | 217-225 | Auto-assignment after every hold | DF-015-E008 |
| DS-154 | Backend | [`autoAssignDeliveryPerson` DeliveryAssignmentService.kt:30-76](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/DeliveryAssignmentService.kt#L30-L76) | `autoAssignDeliveryPerson` | 30-76 | First free captain set on the hold | DF-015-E008 |
| DS-154 | Backend | [`findFirstAvailableDeliveryPerson` UserRepository.kt:40-61](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/repo/UserRepository.kt#L40-L61) | `findFirstAvailableDeliveryPerson` | 40-61 | Free means no active assignment | DF-015-E008 |
| DS-155 | Backend | [`requireOpenAccess` LockerCompartmentAccessService.kt:55-101](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerCompartmentAccessService.kt#L55-L101) | `requireOpenAccess` | 55-101 | Holder or delivery person may open within the window | DF-015-E008 |
| DS-155 | Backend | [`openLockerForSubscriptionUser` LockerController.kt:535-566](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L535-L566) | `openLockerForSubscriptionUser` | 535-566 | Generic open, token user | DF-015-E008 |
| DS-155 | Backend | [`doorOpenScopeFor` LockerService.kt:1161-1171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L1161-L1171) | `doorOpenScopeFor` | 1161-1171 | Leg follows who asks | DF-015-E008 |
| DS-155 | Backend | [`forReservation` LockerDoorOpening.kt:68-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpening.kt#L68-L91) | `forReservation` | 68-91 | Courier pickup and drop-off legs | DF-015-E008 |
| DS-155 | Backend | [`reservationLeg` LockerDoorOpening.kt:116-158](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpening.kt#L116-L158) | `reservationLeg` | 116-158 | Grant key: reservation and leg | DF-015-E008 |
| DS-155 | Backend | [`claim` LockerDoorOpenGuard.kt:79-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpenGuard.kt#L79-L135) | `claim` | 79-135 | Once per leg; unknown outcome blocks | DF-015-E008 |
| DS-155 | Backend | [`mayOpenAgain` LockerDoorOpenOnceRules.kt:46-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpenOnceRules.kt#L46-L55) | `mayOpenAgain` | 46-55 | Repeat only on the board's reading | DF-015-E008 |
| DS-155 | Backend | [`doOpenPickupLocker` DispatchCourierService.kt:578-600](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L578-L600) | `doOpenPickupLocker` | 578-600 | Invited courier uses the same pickup key | DF-015-E008 |
| DS-155 | Backend | [`requireMatchingCustody` LockerServiceClient.kt:120-145](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClient.kt#L120-L145) | `requireMatchingCustody` | 120-145 | Custody check off by default | DF-015-E008 |
| DS-155, DS-237 | Flutter | [`_openLocker` schedule_dispatch_deposit_screen.dart:126-153](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L126-L153) | `_openLocker` | 126-153 | Open request | DF-015-E009 |
| DS-155, DS-237 | Flutter | [`_takePhoto` schedule_dispatch_deposit_screen.dart:155-188](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L155-L188) | `_takePhoto` | 155-188 | Upload and proof, not gated on the open | DF-015-E009 |
| DS-155, DS-237 | Flutter | [`_confirm` schedule_dispatch_deposit_screen.dart:190-235](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L190-L235) | `_confirm` | 190-235 | Local courier gate; *Done* and return | DF-015-E009 |
| DS-155, DS-237 | Flutter | [`dispatch_confirm_closed` schedule_dispatch_deposit_screen.dart:282-320](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L282-L320) | `dispatch_confirm_closed` | 282-320 | Button states | DF-015-E009 |
| DS-155 | API | [`uploadFiles` alababee_api.dart:828-830](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L828-L830) | `uploadFiles` | 828-830 | Generic upload, `directory=docs` (SYS-F014) | DF-015-E009 |
| DS-155 | API | [`dispatchUserOpenSenderLocker` alababee_api.dart:1124-1141](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1124-L1141) | `dispatchUserOpenSenderLocker` | 1124-1141 | Open, proof, confirm endpoints | DF-015-E009 |
| DS-155 | Backend | [`openSenderLocker` UserDispatchService.kt:335-374](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L335-L374) | `openSenderLocker` | 335-374 | Owner and type; no hold-status or window check | DF-015-E009 |
| DS-155 | Backend | [`registerProofImage` UserDispatchService.kt:382-391](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L382-L391) | `registerProofImage` | 382-391 | Any URL stored | DF-015-E009 |
| DS-155 | Backend | [`confirmDeposit` UserDispatchService.kt:393-441](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L393-L441) | `confirmDeposit` | 393-441 | Proof and courier required; hold completed without an accepted courier | DF-015-E009 |
| DS-155 | Backend | [`hasDeliveryPerson` DispatchCourierService.kt:304-314](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L304-L314) | `hasDeliveryPerson` | 304-314 | Pending, unexpired invitation counts | DF-015-E009 |
| DS-155 | Backend | [`onSenderDepositConfirmed` DispatchCourierService.kt:321-339](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L321-L339) | `onSenderDepositConfirmed` | 321-339 | Accepted courier told, guest by link | DF-015-E009 |
| DS-155 | Backend | [`openLocker` LockerServiceClientImpl.kt:87-127](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L87-L127) | `openLocker` | 87-127 | Claim, unlock, ledger, contents | DF-015-E009 |
| DS-155 | Backend | [`refuseCustodyMismatch` LockerServiceClientImpl.kt:140-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L140-L176) | `refuseCustodyMismatch` | 140-176 | Deposit leg refused into another parcel | DF-015-E009 |
| DS-155 | Backend | [`completeReservation` ReservationService.kt:342-358](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L342-L358) | `completeReservation` | 342-358 | Hold completed at deposit | DF-015-E009 |
| DS-155 | Backend | [`isOccupied` LockerOccupancyService.kt:63](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/occupancy/LockerOccupancyService.kt#L63) | `isOccupied` | 63 | Occupancy independent of hold status | DF-015-E009 |
| DS-155 | DB | [`locker_door_openings` V138__locker_door_openings.sql:35](../../local/source/3lababee-new/src/main/resources/db/migration/V138__locker_door_openings.sql#L35) | `locker_door_openings` | 35 | Door-opening ledger | DF-015-E009 |
| DS-155 | External | Unverified: the device gateway contract and board firmware are not in the workspace; which path (gateway or legacy board) is live depends on configuration not read | — | — | Hardware boundary | — |
| DS-154 | External | [`notifyDispatchIncoming` AppPushNotificationService.kt:542-559](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L542-L559) | `notifyDispatchIncoming` | 542-559 | Async English push to the request's recipient | DF-015-E010 |
| DS-155 | Backend | [`expireInvitation` DispatchCourierService.kt:1137-1159](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1137-L1159) | `expireInvitation` | 1137-1159 | Expiry push to the sender | DF-015-E010, DF-015-E011 |
| DS-155 | Backend | [`remindInvitation` DispatchCourierService.kt:1162-1169](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1162-L1169) | `remindInvitation` | 1162-1169 | Reminder without an order-status check | DF-015-E011 |
| DS-155 | Backend | [`recipientUserIdOf` DispatchCourierService.kt:1531-1534](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1531-L1534) | `recipientUserIdOf` | 1531-1534 | DF-016 derives the recipient from the phone | DF-015-E010 |
| DS-154, DS-155 | Backend | [`expireInvitations` DispatchCourierScheduledJobs.kt:34-41](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierScheduledJobs.kt#L34-L41) | `expireInvitations` | 34-41 | Invitation expiry job | DF-015-E011 |
| DS-154, DS-155 | Backend | [`remindCouriers` DispatchCourierScheduledJobs.kt:43-57](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierScheduledJobs.kt#L43-L57) | `remindCouriers` | 43-57 | Reminder job | DF-015-E011 |
| DS-154 | Backend | [`cancelOrder` OrderService.kt:1114-1144](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1114-L1144) | `cancelOrder` | 1114-1144 | Generic cancel; invitation untouched | DF-015-E011 |
| DS-154 | Backend | [`releaseHeldCompartments` OrderService.kt:1150-1163](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1150-L1163) | `releaseHeldCompartments` | 1150-1163 | Both holds released | DF-015-E011 |
| DS-154 | Backend | [`canCancel` OrderStateValidator.kt:78-86](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderStateValidator.kt#L78-L86) | `canCancel` | 78-86 | Any non-terminal status | DF-015-E011 |
| DS-155 | Backend | [`expireElapsedReservations` LockerReservationExpiryJob.kt:43-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerReservationExpiryJob.kt#L43-L65) | `expireElapsedReservations` | 43-65 | Holds expire; order untouched | DF-015-E011 |
| DS-154 | Backend | [`cancelInvitation` DispatchCourierService.kt:267-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L267-L288) | `cancelInvitation` | 267-288 | Sender's own withdrawal notifies the courier | DF-015-E006, DF-015-E011 |
| DS-154 | Backend | [`requireInvitable` DispatchCourierService.kt:1247-1257](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1247-L1257) | `requireInvitable` | 1247-1257 | Cancelled orders refuse acceptance | DF-015-E011 |
| DS-155, DS-237 | Flutter | [`openOrderTile` order_widget.dart:41-84](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/widget/order_widget.dart#L41-L84) | `openOrderTile` | 41-84 | Resume deposit for a CONFIRMED dispatch | DF-015-E011 |
| DS-154 | Flutter | [`customerCanCancelVendorOrder` customer_order_flow.dart:34-56](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/customer_order_flow.dart#L34-L56) | `customerCanCancelVendorOrder` | 34-56 | Cancel before READY_FOR_DELIVERY only | DF-015-E011 |
| DS-154 | Flutter | [`dispatchDepositReady` upcoming_order_tile.dart:192-198](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/widget/upcoming_order_tile.dart#L192-L198) | `dispatchDepositReady` | 192-198 | Dashboard deposit and cancel conditions | DF-015-E011 |
| DS-238 | Backend | [`openViaDeviceGateway` LockerServiceClientImpl.kt:576-590](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L576-L590) | `openViaDeviceGateway` | 576-590 | Gateway mapping missing | DF-015-E012 |
| DS-238 | Backend | [`failureResult` LockerServiceClientImpl.kt:299-312](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L299-L312) | `failureResult` | 299-312 | Legacy path mapping missing | DF-015-E012 |
| DS-238 | Backend | [`failureResult` LockerServiceClientImpl.kt:795-804](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L795-L804) | `failureResult` | 795-804 | User message kept, code dropped | DF-015-E012 |
| DS-238 | Backend | [`LOCKER_MAPPING_NOT_CONFIGURED` LockerHardwareErrorMapper.kt:24-29](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/hardware/LockerHardwareErrorMapper.kt#L24-L29) | `LOCKER_MAPPING_NOT_CONFIGURED` | 24-29 | English sentence and code | DF-015-E012 |
| DS-238 | Flutter | [`_showErrorBanner` schedule_dispatch_deposit_screen.dart:119-124](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L119-L124) | `_showErrorBanner` | 119-124 | Banner with the API message | DF-015-E012 |
| DS-238 | Flutter | [`apiErrorMessage` api_error_message.dart:60-112](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L60-L112) | `apiErrorMessage` | 60-112 | Server sentence shown verbatim | DF-015-E012 |
| DS-238 | Flutter | [`locker_mapping_not_configured` api_error_message.dart:429-431](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L429-L431) | `locker_mapping_not_configured` | 429-431 | Localized text matched only by code or words | DF-015-E012 |
| DS-238 | Flutter | [`locker_mapping_not_configured` ar.json:1633](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L1633) | `locker_mapping_not_configured` | 1633 | Arabic text exists | DF-015-E012 |
| All | CMS | [`LockerOperationsWorkspace` page.tsx:4-7](../../local/source/3lababee-cms-portal-only/src/app/dashboard/locker-operations/page.tsx#L4-L7) | `LockerOperationsWorkspace` | 4-7 | Generic locker operations; dispatch filtering not traced | DF-015-E013 |
| All | CMS | [`orderType` page.tsx:1089-1093](../../local/source/3lababee-cms-portal-only/src/app/dashboard/admin/orders/page.tsx#L1089-L1093) | `orderType` | 1089-1093 | Generic order detail shows the type | DF-015-E013 |
| All | CMS | Searched `src` for "dispatch", "USER_LOCKER_DISPATCH", "VENDOR_DISPATCH" and "OUTGOING_PICKUP": no dispatch view, no invitation view, no retrieval action (SYS-F004) | — | — | Missing CMS support | DF-015-E013 |
| DS-155 | Flutter | Search record: no QR or access-code display in the dispatch screens or the dispatch order tiles | — | — | See DF-015-E014 | DF-015-E014 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Lookup fails (offline or server error) | DS-150 | Offline | Source-derived | Proposed (platform practice): a message and a retry | *Lookup failed* banner; the recipient state is reset | Partially Collected | DF-015-E002 | — |
| NS-2 Phone too short or invalid | DS-150 | Validation | Source-derived | A clear refusal | App banner; the server refuses inputs under eight characters | Partially Collected | DF-015-E002 | — |
| NS-3 Lookup input is a user ID, e-mail or name | DS-150, DS-154 | Permission | Source-derived | Proposed (security baseline): phone only, minimal data | Resolved; name, stored phone, user ID and locations returned; the courier lookup also returns them | Verified | DF-015-E002, DF-015-E006 | DF-015-F001 |
| NS-4 Recipient unregistered | DS-150 | Validation | Source-derived | Designed: stop message (DR-181) | Information banner; no recipient hold; the courier hands over in person | Verified | DF-015-E002, DF-015-E004 | — (Q-006) |
| NS-5 Registered recipient without a locker | DS-150, DS-152 | Validation | Source-derived | Designed: address path (DR-180) | Locker segment disabled; address form; recipient leg skipped | Partially Collected | DF-015-E004 | — (Q-006, CF-024) |
| NS-6 Sender has no live subscription, or the location load fails | DS-152 | Validation | Source-derived | Proposed (platform practice): the reason, and a retry on failure | Empty list with a *no subscription locations* hint in both cases | Partially Collected | DF-015-E004 | — (DF-026-F005 pattern) |
| NS-7 Recipient locker full at that time | DS-153, DS-235 | Validation | Source-derived | Designed: availability before review | `dispatchReady` false; English reason and suggestions; *Continue* disabled | Partially Collected | DF-015-E004 | — |
| NS-8 Recipient check fails internally | DS-153 | Dependency | Source-derived | Proposed (platform practice): retry, not a silent change of route | Downgraded to send without a recipient hold, with an extra terms sentence | Partially Collected | DF-015-E004 | — (Q-006) |
| NS-9 Time changed after a successful check | DS-153 | Consistency | Source-derived | Designed: check before Continue | The check is kept; the server re-checks at create and may refuse | Partially Collected | DF-015-E004 | — |
| NS-10 Time after the sender's subscription end | DS-153 | Validation | Source-derived | Refused | Refused with the end date (dispatch checks it, unlike DF-007-F006) | Partially Collected | DF-015-E004 | — |
| NS-11 Create fails after the recipient hold | DS-154 | Concurrency | Source-derived | Proposed (platform practice): nothing left behind | Recipient hold stays ACTIVE until expiry; a push may already have gone | Verified | DF-015-E007, DF-015-E010 | DF-015-F006 |
| NS-12 Create retried after a lost response | DS-154 | Timeout | Source-derived | Proposed (platform practice): one dispatch | No idempotency key; second order, two more holds, second invitation | Verified | DF-015-E007 | DF-015-F006 |
| NS-13 Recipient user ID belongs to another account | DS-154 | Permission | Source-derived | Proposed (security baseline): derived from the phone | Accepted for locker delivery; hold, budget and push go to that account | Verified | DF-015-E007 | DF-015-F003 |
| NS-14 Auto-assigned captain opens a dispatch compartment | DS-154, DS-155 | Permission | Source-derived | Proposed (security baseline): only the dispatch's parties | Captain is party to both holds; generic open within the window, spending the courier's leg | Verified | DF-015-E008 | DF-015-F002 |
| NS-15 Sender opens after the hold expired | DS-155 | Validation | Source-derived | Proposed (platform practice): refused | No hold-status or window check; refused only if another parcel is inside | Verified | DF-015-E009, DF-015-E011 | DF-015-F005 |
| NS-16 Photo and confirm without opening the door | DS-155, DS-237 | Validation | Source-derived | Designed: open, photograph, close, confirm (DR-125) | Accepted; any URL is accepted as proof | Verified | DF-015-E009 | DF-015-F004 |
| NS-17 Confirm with no courier, or an expired invitation | DS-155 | Validation | Source-derived | A clear refusal | Refused by the app (card message) and the server | Partially Collected | DF-015-E009 | — |
| NS-18 Door does not open (board refused, unreachable) | DS-155 | Hardware | Source-derived | Retry possible | Claim released; HTTP 400 with the mapped message; retry allowed | Partially Collected | DF-015-E009, DF-015-E012 | — |
| NS-19 Door-open outcome unknown | DS-155 | Hardware | Source-derived | Proposed (platform practice): a recovery path | Later opens refused with *Contact support before trying again* | Partially Collected | DF-015-E008 | — |
| NS-20 Hardware mapping missing | DS-238 | Hardware | Source-derived | Designed: mapping error state (UI-260) | English sentence without code; advises another locker | Verified | DF-015-E012 | DF-015-F009 |
| NS-21 Sender never deposits | DS-155 | Timeout | Source-derived | Proposed (platform practice): dispatch expires; parties told | Order stays CONFIRMED; holds expire after grace; deposit and cancel still offered | Verified | DF-015-E011 | DF-015-F005 |
| NS-22 No courier accepts after deposit | DS-155 | Timeout | Source-derived | Proposed (platform practice): re-invite or retrieval | Sender hold already completed; re-invite from order details; no retrieval | Verified | DF-015-E009, DF-015-E011 | DF-015-F005 |
| NS-23 Sender cancels before deposit | DS-154 | Cancellation | Source-derived | Proposed (platform practice): holds released, courier told | Holds released; invitation stays live; reminders continue | Verified | DF-015-E011 | DF-015-F007 |
| NS-24 Sender wants the parcel back after deposit | DS-155 | Cancellation | Source-derived | Proposed (platform practice): a retrieval path | App offers no cancel; sender-deposit leg spent; server cancel would release holds with the parcel inside | Verified | DF-015-E011 | DF-015-F005 |
| NS-25 Courier accepts but never collects | DS-155 | Timeout | Source-derived | Proposed (platform practice): escalation | Sender hold stays until expiry plus grace; no job ends the order | Partially Collected | DF-015-E011 | — (DF-016) |
| NS-26 Offline during confirm | DS-155 | Offline | Source-derived | Safe retry | Error banner; the server returns early if already confirmed | Partially Collected | DF-015-E009 | — |
| NS-27 Proof photo publicly reachable | DS-155 | Permission | Source-derived | Proposed (security baseline): owner-only access | Uploaded to the public directory (SYS-F014) | Partially Collected | DF-015-E009 | — (SYS-F014) |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-015-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart:419-430, 916-919`; `lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_intro_screen.dart:18-43`; `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:34-70, 637-676`; `lib/application/app_router.dart:721-729`; `lib/common/constants/routes.dart:60`; `assets/translations/en.json:966-973, 1051-1055, 1213-1216` | 2026-12-24 | Yes | DS-149, DS-151, UI-128, UI-129, DR-120, DR-128 |
| DF-015-E002 | Source citation | Flutter, API, Backend | mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:239-242, 327-400, 678-860, 2390`; `lib/data/api_services/alababee_api.dart:1106-1110`; `assets/translations/en.json:980, 1015, 1026`. backend: `main/order/dispatch/UserDispatchController.kt:41-50`; `main/order/dispatch/UserDispatchService.kt:63-64`; `main/order/dispatch/DispatchRecipientLookup.kt:17-93`; `main/gifts/service/GiftRecipientLookup.kt:28-40`; `main/auth/repo/UserRepository.kt:87-88`; `main/order/dispatch/VendorDispatchDto.kt:15-23`; `main/locker/dto/LockerDto.kt:104-126`; `main/shops/controller/other/LockerController.kt:469-480`; `main/config/CurrentUserIdArgumentResolver.kt:28-37`; `main/config/JwtAuthenticationFilter.kt:71-82` | 2026-12-24 | Yes | DS-150, DS-232, UI-129, UI-130, UI-185, UI-186, DR-121, DR-127, DR-181, AC-1 |
| DF-015-E003 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:862-868, 889-902, 1298-1356`; `assets/translations/en.json:982-992`. backend: `main/order/dispatch/UserDispatchDto.kt:27-60` | 2026-12-24 | Yes | DS-151, DS-152, DS-233, DS-234, UI-131, UI-258, DR-122 |
| DF-015-E004 | Source citation | Flutter, API, Backend | mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:151-185, 402-481, 574-578, 904-910, 1328-1335, 1468-1564, 1612-1670, 2081`; `lib/data/api_services/alababee_api.dart:341-344, 1112-1116`. backend: `main/order/dispatch/UserDispatchController.kt:52-60`; `main/order/dispatch/UserDispatchService.kt:66-89`; `main/order/dispatch/UserDispatchDto.kt:12-25`; `main/order/dispatch/DispatchLockerCheckSupport.kt:33-63, 100-249, 387-429`; `main/order/dispatch/DispatchRecipientDestinationRules.kt:16-51`; `main/order/recieveOrder/service/QrOrderService.kt:322-505` | 2026-12-24 | Yes | DS-152, DS-153, DS-234, DS-235, DS-236, UI-132, UI-249, UI-259, DR-123, DR-127, DR-128, DR-179, DR-180, DR-181, AC-2 |
| DF-015-E005 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:654-676, 1566-1610`; `assets/translations/en.json:876, 962, 965`. backend: `main/order/recieveOrder/service/QrOrderService.kt:96-103`; `main/order/dispatch/DispatchLockerCheckSupport.kt:182-195`; `main/order/dispatch/UserDispatchService.kt:104-106` | 2026-12-24 | Yes | DS-153, DS-154, DS-236, DS-237, UI-133, UI-255, DR-124, DR-177, DR-178 |
| DF-015-E006 | Source and migration citation | Flutter, API, Backend, DB, External | mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:930-935, 1053-1117, 1119-1271`; `lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_sender_card.dart:25, 160-170`; `lib/data/api_services/alababee_api.dart:1143-1164`; `assets/translations/en.json:931, 933`; `lib/utils/dispatch_sender_courier_card_rule.dart:18-29`. backend: `main/order/dispatch/UserDispatchService.kt:111-119, 259-274, 287-311`; `main/order/dispatch/courier/DispatchCourierService.kt:74-76, 82-84, 106-125, 136-180, 188-263, 267-288, 1706-1715, 1718-1752`; `main/order/dispatch/courier/DispatchCourierNotifier.kt:57-120, 303-321`. migrations: `V113__dispatch_delivery_invitations.sql:29-58`; `V122__dispatch_invitation_invite_token.sql:13-25` | 2026-12-24 | Yes | DS-154, DS-155, UI-115, DR-107, DR-182 |
| DF-015-E007 | Source and migration citation | Flutter, API, Backend, DB | mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:483-572`; `lib/data/api_services/alababee_api.dart:1118-1122`. backend: `main/order/dispatch/UserDispatchController.kt:62-70`; `main/order/dispatch/UserDispatchDto.kt:27-60`; `main/order/dispatch/UserDispatchService.kt:102-280, 313-321`; `main/order/dispatch/DispatchLockerCheckSupport.kt:387-494`; `main/locker/service/ReservationService.kt:74-79, 84-229, 397-399`; `main/order/domain/OrdersEntity.kt:179-200, 325-352, 354-394`. migrations: `V46__vendor_dispatch_orders.sql:2-7`; `V56__dispatch_recipient_locker_hold.sql:2`; `V137__dispatch_required_locker_size.sql:13` | 2026-12-24 | Yes | DS-154, DS-237, UI-133, UI-134, DR-128, DR-180 |
| DF-015-E008 | Source citation | Backend | backend: `main/locker/service/ReservationService.kt:217-225`; `main/locker/service/DeliveryAssignmentService.kt:30-76`; `main/auth/repo/UserRepository.kt:40-61`; `main/locker/access/LockerCompartmentAccessService.kt:55-101`; `main/shops/controller/other/LockerController.kt:535-566`; `main/locker/service/LockerService.kt:1132-1171`; `main/locker/access/LockerDoorOpening.kt:68-91, 116-158`; `main/locker/access/LockerDoorOpenGuard.kt:79-135`; `main/locker/access/LockerDoorOpenOnceRules.kt:46-55`; `main/order/client/LockerServiceClient.kt:120-145`; `main/order/dispatch/courier/DispatchCourierService.kt:578-600, 645-676` | 2026-12-24 | Yes | DS-154, DS-155, DS-237, UI-134, DR-128 |
| DF-015-E009 | Source and migration citation | Flutter, API, Backend, DB | mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart:18-65, 119-235, 237-329`; `lib/data/api_services/alababee_api.dart:828-830, 1124-1141`; `assets/translations/en.json:884, 891, 963, 981`. backend: `main/order/dispatch/UserDispatchController.kt:72-103`; `main/order/dispatch/UserDispatchService.kt:335-441, 461-465`; `main/order/dispatch/courier/DispatchCourierService.kt:304-339`; `main/locker/service/ReservationService.kt:342-358`; `main/order/client/LockerServiceClientImpl.kt:87-127, 140-176`; `main/locker/occupancy/LockerOccupancyService.kt:12-44, 63`. migrations: `V138__locker_door_openings.sql:35` | 2026-12-24 | Yes | DS-155, DS-237, DS-238, UI-134, UI-115, DR-107, DR-125, AC-3 |
| DF-015-E010 | Source citation | Backend, External | backend: `main/notifications/AppPushNotificationService.kt:542-559`; `main/order/dispatch/courier/DispatchCourierNotifier.kt:57-120`; `main/order/dispatch/courier/DispatchCourierService.kt:1137-1169, 1531-1534` | 2026-12-24 | Yes | DS-154, DS-155 |
| DF-015-E011 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/vendor_flow/vendor_orders/widget/order_widget.dart:41-84`; `lib/presentation/screens/lockers_flow/locker_dashboard/widget/upcoming_order_tile.dart:192-198, 398-410`; `lib/utils/customer_order_flow.dart:34-56`; `lib/utils/dispatch_sender_courier_card_rule.dart:18-29`. backend: `main/order/service/OrderService.kt:1114-1163`; `main/order/service/OrderStateValidator.kt:78-86`; `main/locker/service/LockerReservationExpiryJob.kt:43-65`; `main/order/dispatch/courier/DispatchCourierScheduledJobs.kt:34-57`; `main/order/dispatch/courier/DispatchCourierService.kt:121-125, 267-288, 1137-1169, 1247-1257` | 2026-12-24 | Yes | DS-154, DS-155, DS-237 |
| DF-015-E012 | Source citation | Flutter, Backend | backend: `main/order/client/LockerServiceClientImpl.kt:299-312, 576-590, 795-804`; `main/order/client/hardware/LockerHardwareErrorMapper.kt:24-29`; `main/shops/controller/other/LockerController.kt:560-563`. mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart:119-124`; `lib/utils/api_error_message.dart:60-112, 206-213, 429-431`; `assets/translations/en.json:1633`; `assets/translations/ar.json:1633` | 2026-12-24 | Yes | DS-238, UI-134, UI-260, AC-4 |
| DF-015-E013 | Source search and citation | CMS | cms: `src/app/dashboard/locker-operations/page.tsx:4-7`; `src/app/dashboard/admin/orders/page.tsx:1089-1093`; `src/infrastructure/services/orders.service.ts:255-259` (order-level open service, not called by any page). Search of `src` for "dispatch", "USER_LOCKER_DISPATCH", "VENDOR_DISPATCH" and "OUTGOING_PICKUP": only a mock reservation type in `src/infrastructure/services/mock-locker-data.service.ts:138` | 2026-12-24 | Yes | All |
| DF-015-E014 | Source search | Flutter, Backend | Search record, 2026-12-24. Layers and entry points: the dispatch screens (`lib/presentation/screens/vendor_flow/schedule_dispatch/*.dart`), the deposit confirmation (`schedule_dispatch_deposit_screen.dart:190-235`), the order-list resume (`vendor_orders/widget/order_widget.dart:41-84`) and the dashboard tile (`upcoming_order_tile.dart`; its QR preview applies only to LOCKER_QR orders, `lib/utils/customer_order_flow.dart:16-17`). Terms, case-insensitive: "qr", "accessCode", "access_code", "lockerAccessCode". Result: no QR widget or access-code display for a dispatch. Backend: the create response carries the order's `lockerAccessCode` (`main/order/domain/OrdersEntity.kt:354-394`; `main/order/dispatch/UserDispatchService.kt:202, 276-279`); the courier credential is the invitation link (`main/order/dispatch/courier/DispatchCourierNotifier.kt:303-308`) | 2026-12-24 | Yes | DS-155, UI-115, UI-256, UI-257, DR-107 |

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-006 | DS-150 and DS-232 (lookup outcomes); DR-127, DR-179, DR-180, DR-181; NS-4, NS-5, NS-8. The DF-015 context is routes for recipients without a locker. | DR-127, DR-179, DR-180 and DR-181 stay *Notes only*; DR-181 is a Confirmed Mismatch against the stop message. Built: a registered recipient with locations gets a locker or address choice. Registered without locations: address only. Unregistered: send without a recipient hold, with an in-person hand-over. A failed recipient check is treated like an unregistered recipient. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-006) | Drafted |
| Q-005 | DS-154 (reserving a door on the recipient's subscription); DS-155 and DS-237 with UI-134, UI-115, UI-256, UI-257, DR-107 and DR-125 (deposit proof and courier credential). Related findings: DF-015-F002, DF-015-F004, DF-015-F008. | These items stay *Notes only*. Built: the sender reserves the recipient's door without consent. A platform captain is auto-assigned to both holds. The courier receives a link and, as a guest, a one-time code. The deposit proof is a photo URL and a button. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-005) | Drafted |
| CF-009 | DS-149 (DR-120); DS-151, DS-152 and DS-233 (UI-131, UI-258, DR-122). | These items stay *Notes only*. Built: five steps, adding a Delivery person step. The destination choice sits inside Lockers. The step-2 label *Order Description* sits over a type selector, followed by *What are you sending?*. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-009) | Drafted |
| CF-024 | DS-151, DS-152 and DS-233; DR-180. | These items stay *Notes only*. Built: for a registered recipient without a locker, the address is asked in Lockers, after parcel details (the UI-141 order). | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-024) | Drafted |

## 12. Findings

### DF-015-F001 · The recipient and courier lookups return another account's name, phone number, user ID and locker locations, for any identifier

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-015 · DS-150, DS-232, DS-154 · UI-129, UI-130, UI-185, UI-186 · DR-121 |
| Affected actor | Every registered user, as the data subject. The caller can be any signed-in account, including an unverified one. |
| Preconditions | An account token with a numeric user ID; guest tokens are refused. For enumeration: a user ID padded to at least eight characters, or a known e-mail address or exact display name of at least eight characters. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: 1. Call `GET /api/v1/user/dispatch/lookup-recipient` with the phone parameter set to a user ID padded with leading zeros. 2. The response carries `registered`, the user ID, the display name, the account's stored phone number and the subscription locations: name, address, coordinates and mapping ID. 3. Repeat for each ID. `GET /api/v1/user/dispatch/lookup-courier` uses the same resolver and returns the user ID, name and stored phone. |
| Expected behaviour | Designed: DR-121 shows a found recipient as verified by name. Proposed (security baseline): resolve the phone only. Return only what the sender needs to confirm the person and choose a route. Do not return the stored phone, internal ID or hardware mapping, and limit the request rate. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the lookup requires eight characters ([`lookup` DispatchRecipientLookup.kt:17-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchRecipientLookup.kt#L17-L50)). It then calls [`findUserByIdentifier` GiftRecipientLookup.kt:28-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientLookup.kt#L28-L40). That tries the input as a user ID, then as an e-mail or exact name, then as phone candidates. An active match returns `userId`, `displayName`, `phone` (the account's stored number) and `recipientSubscriptionLocations`, which carry address, coordinates and `mappingId` (DF-015-E002). The courier lookup returns `userId`, `displayName` and the stored phone (DF-015-E006). The app itself always sends a composed phone, so the other identifiers need a direct API call. The path-based accessible-locations endpoint returns the same locations for any user ID (SYS-E024, class B). No rate limit was found. |
| Evidence IDs | DF-015-E002, DF-015-E006 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The lookups reuse the gift-recipient resolver, which also accepts QR payloads, IDs, e-mail and names. They return the account record instead of a minimal confirmation. SYS-F012 lets unverified accounts call them. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Any account holder can learn other users' phone numbers, names and locker sites, including by walking through user IDs. |
| Business impact | Rating basis: README 29.2 Critical (c), personal data exposed to another account. The whole user base is exposed, with trust and legal consequences. |
| Operational impact | Enumeration would not be visible without request-rate monitoring (unverified). |
| Recommendation type | Correct |
| Recommended correction | Accept only a canonical phone in both lookups. Do not echo the stored phone. Remove `userId` and `mappingId` from the responses, and resolve the recipient again on the server at create (DF-015-F003). Return only the locations the chosen route needs, and limit requests per caller. |
| Alternatives | Return a masked name until the sender confirms the number. |
| Acceptance criteria | A lookup with a user ID, e-mail or name returns *not registered*. The responses contain no stored phone, user ID or mapping ID. Lookups beyond the limit are refused. |
| Retest requirements | Non-production backend with fictional accounts, including an unverified one. |
| Shared reference | SYS-F016 (identifier lookups) and SYS-F012 (any authenticated caller). Flow-specific impact: the dispatch lookups return phone numbers and locker locations, which sets Critical here. DF-016 and DF-017 cite this finding |
| Status | Draft |

### DF-015-F002 · Each dispatch hold is auto-assigned a platform captain, who can then open the compartment

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-015 · DS-154, DS-155, DS-237 (consequences in DF-016) · UI-134 · DR-128 |
| Affected actor | Sender and recipient, as parcel owners; platform captains not involved in the dispatch; the invited courier |
| Preconditions | A platform captain who is active, verified and free when the dispatch is created; the compartment's locker ID; a time inside the hold's window. For the sender compartment with a parcel inside, the courier must have accepted before the deposit, so that the hold stays ACTIVE. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend and a simulated board. Static path: 1. Create a dispatch. Both holds go through `createOrderReservation`, which calls `autoAssignDeliveryPerson`. 2. The first free captain becomes `deliveryPersonId` on each hold. 3. As that captain, call `POST /api/v1/lockers/users/{any}/lockers/{lockerId}/open` within the window. Result (source-derived): the captain counts as party to the booking, and the door opens on that hold's courier pickup or drop-off leg. The invited courier's own open on the same leg is then refused, unless the board reports the compartment shut and still occupied (pickup) or shut and empty (drop-off). |
| Expected behaviour | Designed: the sender supplies the carrier (DR-182), and an external driver collects the parcel (DF-016 handoff). Q-005 (who may open which doors) is open. Proposed (security baseline): only the dispatch's parties may open its compartments: the sender to deposit, the invited courier to collect and deliver, and the recipient to collect. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`autoAssignDeliveryPerson` ReservationService.kt:217-225](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L217-L225) runs after every hold. It sets the most recently active free captain ([`autoAssignDeliveryPerson` DeliveryAssignmentService.kt:30-76](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/DeliveryAssignmentService.kt#L30-L76)). The dispatch never clears it; the accepted courier is stored on the order instead. [`requireOpenAccess` LockerCompartmentAccessService.kt:55-101](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerCompartmentAccessService.kt#L55-L101) admits the hold's user or delivery person. [`doorOpenScopeFor` LockerService.kt:1161-1171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L1161-L1171) spends the reservation's courier leg. [`doOpenPickupLocker` DispatchCourierService.kt:578-600](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L578-L600) uses the same key. On this path, take-out legs skip the custody check (DF-015-E008). The product shows the captain no list of these holds; the locker ID is returned by reservation and order reads that SYS-F013 exposes (DF-007-F002). |
| Evidence IDs | DF-015-E007, DF-015-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Reservation-level auto-assignment runs for every reservation type, including dispatch holds, while dispatch has its own courier model. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A captain unrelated to the dispatch can open the sender's compartment while the parcel waits for collection. The captain can also spend the courier's single opening on either compartment and strand the parcel. |
| Business impact | Rating basis: README 29.2, physical locker access. A door can open for a party outside the dispatch, but only through a chain (a captain account, a locker ID taken from another defect, and the window), so it is rated High, not Critical (a). Parcel loss would leave no record linking the captain to the dispatch. |
| Operational impact | Each dispatch removes up to two captains from the auto-assignment pool for the hold windows, because the query skips captains with an active assignment. Shop locker orders may then find no captain. |
| Recommendation type | Correct |
| Recommended correction | Skip auto-assignment for holds created by a dispatch, or clear the delivery person. Grant courier legs only through the dispatch courier service. |
| Alternatives | Set the accepted courier as the hold's delivery person at acceptance, and refuse the generic open for dispatch holds. |
| Acceptance criteria | After a dispatch is created, neither hold has a delivery person. A captain who is not the invited courier gets 403 from the generic open for either compartment. |
| Retest requirements | Non-production backend, a fictional captain and a simulated board. |
| Shared reference | None. First confirmed in DF-015; auto-assignment runs for every locker reservation, so other locker flows cite this finding, and sprint 9 decides whether a shared record replaces it (reviews README). SYS-F013 supplies the locker ID. |
| Status | Draft |

### DF-015-F003 · Locker delivery trusts the recipient account ID sent by the app

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-015 · DS-153, DS-154, DS-235 · UI-132, UI-133 · DR-121, DR-128 |
| Affected actor | Any subscriber whose locker can be named; the recipient named by phone |
| Preconditions | A signed-in sender with a live subscription; another account's user ID and one of its locations (both returned by the lookup, DF-015-F001). |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: create a locker dispatch with recipient phone X, recipient user ID Y (another account) and Y's location. Result (source-derived): the check and the hold run for Y, and Y's door allowance is consumed. Y receives *A package is on the way*, while the order names X. |
| Expected behaviour | Implemented (declared in the code): *Never trust the client-supplied user id for an address delivery* ([`requireRegisteredRecipientForAddress` UserDispatchService.kt:313-321](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L313-L321)). Proposed (security baseline): the same rule for every route, so the server derives the recipient account from the phone. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the check and create pass the request's `recipientUserId` to the recipient leg and to the INCOMING_DELIVERY hold ([`reserveRecipientLockerIfVerified` DispatchLockerCheckSupport.kt:458-494](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L458-L494)). The phone-to-ID check runs only for HOME_ADDRESS. The push goes to the request's ID, and the display name is client text (DF-015-E007, DF-015-E010). DF-016 resolves the recipient from the phone ([`recipientUserIdOf` DispatchCourierService.kt:1531-1534](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1531-L1534)). When the two differ, arrival notices go to the phone owner, while the collection right (the hold) belongs to the other account. |
| Evidence IDs | DF-015-E004, DF-015-E007, DF-015-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | SYS-F013: a party's identity is taken from the request. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A subscriber can have a door booked on their locker and receive notices without consent. A mismatched recipient cannot collect. |
| Business impact | No door opens for the wrong party, and no personal data returns to the caller. The effect is capacity and notices on another account, undone by cancellation or expiry. |
| Operational impact | Support cannot tell from the order which account holds the collection right. |
| Recommendation type | Correct |
| Recommended correction | Resolve the recipient account from the phone on the server for every route. Ignore or refuse a different `recipientUserId`. Derive the display name from the account. |
| Alternatives | Keep the field, but refuse the request when it differs from the phone's account. |
| Acceptance criteria | A create whose ID does not match the phone is refused, or acts for the phone's account. The hold, push and DF-016 notices name the same account. |
| Retest requirements | Non-production backend with three fictional accounts. |
| Shared reference | SYS-F013 |
| Status | Draft |

### DF-015-F004 · A deposit can be confirmed without the door having been opened, with any image URL as proof

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-015 · DS-155, DS-237 · UI-134 · DR-125 · AC-3 |
| Affected actor | Sender; invited courier; recipient |
| Preconditions | A created dispatch with a courier invited. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: 1. On the deposit screen, tap *Take photo inside locker* without opening the door; the button is enabled whenever no request is running. 2. Tap *Locker closed with package inside*. Result (source-derived): the server accepts the confirmation. The order becomes READY_FOR_DELIVERY, or ASSIGNED_TO_DELIVERY when the courier has accepted. Without an accepted courier, the sender hold is completed. |
| Expected behaviour | Designed: open, photograph inside, close and confirm (DR-125); a photo and a door-closed confirmation (AC-3). Proposed (platform practice): the server enforces the order, accepts only an image uploaded for this order, and records the board's own closed and occupied reading where available. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`confirmDeposit` UserDispatchService.kt:393-441](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L393-L441) requires a proof URL and a delivery person. It does not require the recorded open time and reads no door status. [`registerProofImage` UserDispatchService.kt:382-391](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L382-L391) stores any string. The app's photo step does not depend on the open (DF-015-E009). The photo is served publicly (SYS-F014). |
| Evidence IDs | DF-015-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The confirmation checks proof and courier only. The proof is a free URL, the same pattern as DF-008-F002, and the closed state is a button. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A courier can be sent to an empty compartment. In a dispute, the deposit record cannot show that the parcel was placed. |
| Business impact | The custody record can be false. No money moves in the app, and the parcel is not lost by this defect alone. |
| Operational impact | Support must investigate disputed deposits without door evidence. |
| Recommendation type | Correct |
| Recommended correction | Refuse a proof or confirmation before a successful open of the sender-deposit leg. Accept only files uploaded by the sender for this order. Store the board's closed and occupied reading when the hardware reports it. |
| Alternatives | Keep the button, but mark deposits without a door reading as unverified for the courier. |
| Acceptance criteria | A confirmation without a prior open is refused. A foreign URL is refused. A deposit with a board reading stores it. |
| Retest requirements | Non-production backend and a simulated board. |
| Shared reference | None (DF-008-F002 pattern; SYS-F014 for the public photo) |
| Status | Draft |

### DF-015-F005 · A dispatch has no deadline before deposit and no retrieval path after it

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-015 · DS-154, DS-155, DS-237, DS-238 · UI-134 · DR-124 |
| Affected actor | Sender; operations |
| Preconditions | (a) A dispatch whose sender never deposits; (b) a deposited dispatch that the sender wants back, or that no courier collects. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path. (a) Leave a dispatch CONFIRMED. The holds expire after slot end plus grace, and the order stays CONFIRMED. The order list still opens the deposit screen, and the server opens the compartment once without checking the hold. (b) Deposit, then try to get the parcel back. The app hides *Cancel* from READY_FOR_DELIVERY. The sender-deposit leg is spent, so the sender cannot reopen the door. A server cancel would release both holds with the parcel still inside. |
| Expected behaviour | Designed: a reservation time window (DR-124). Proposed (platform practice): a dispatch expires with its holds and tells the parties. While no courier has collected, the sender has a retrieval path. Q-007 owns the actor for each change. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`expireElapsedReservations` LockerReservationExpiryJob.kt:43-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerReservationExpiryJob.kt#L43-L65) expires holds and leaves the order untouched. No job reads dispatch orders. [`openSenderLocker` UserDispatchService.kt:335-374](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L335-L374) checks the owner and type, but not the hold's status or window. The custody check refuses only a compartment that holds another delivery's parcel. Without an accepted courier, the deposit completes the sender hold. The app offers *Cancel* only before READY_FOR_DELIVERY ([`customerCanCancelVendorOrder` customer_order_flow.dart:34-56](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/customer_order_flow.dart#L34-L56)). A re-invite stays possible from order details (DF-015-E006). The CMS snapshot has no dispatch view or retrieval action (DF-015-E013). |
| Evidence IDs | DF-015-E009, DF-015-E011, DF-015-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The lifecycle is handled per hold and per invitation, never per dispatch. The deposit leg is once-only, with no sender retrieval leg. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A sender who changes their mind after depositing cannot get the parcel back in the app. A stale dispatch stays open, and its door can still be opened after the hold has ended. |
| Business impact | Rating basis: README 29.2 High (c). The only workaround is support or operator intervention for every occurrence, and the CMS offers no dispatch tools (SYS-F004). |
| Operational impact | Every retrieval needs a manual door opening. Stale CONFIRMED dispatches accumulate in order lists. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Add a deposit deadline: at the end of the sender hold, cancel the dispatch, release the recipient hold and settle the invitation. Add a sender retrieval leg while no courier has collected. Check the hold's status and window in the sender open. |
| Alternatives | Let operations retrieve parcels from a CMS dispatch view. |
| Acceptance criteria | A dispatch without a deposit ends when its sender hold ends, and the parties are notified. A deposited, uncollected dispatch can be retrieved by the sender once. A sender open after the hold ends is refused. |
| Retest requirements | Non-production backend, short configured windows and a simulated board. |
| Shared reference | SYS-F004 (no CMS view) |
| Status | Draft |

### DF-015-F006 · Dispatch creation has no idempotency key, and a failure after the first hold leaves it behind

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-015 · DS-154, DS-237 · UI-133 · DR-128 |
| Affected actor | Sender; recipient, whose door is held; courier, who may get duplicate invitations |
| Preconditions | A create that fails after the recipient hold (sender door taken in the meantime, courier conflict), or a response lost to a timeout followed by a retry. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: 1. Create a dispatch whose sender door is taken between the check and the create. 2. The recipient hold commits; the sender hold fails; the order rolls back. Result (source-derived): the recipient hold stays ACTIVE until slot end plus grace. 3. Retry a create after a lost response. Result: a second order, two more holds and a second invitation. |
| Expected behaviour | Implemented (declared in the code): *the invitation and the order live or die together* ([`createDispatch` UserDispatchService.kt:102-280](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L102-L280)). Proposed (platform practice): one dispatch per sender intent; nothing left behind on failure; notifications only after commit. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: neither the app body nor the server uses an idempotency key, and the order ID is random per call. The recipient hold is created first, through [`createOrderReservation` ReservationService.kt:84-229](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L84-L229) in its own transaction. Then come the sender hold (also its own transaction), the order, the recipient push (asynchronous, sent before commit) and the invitation (DF-015-E007, DF-015-E010). |
| Evidence IDs | DF-015-E007, DF-015-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Holds commit in separate transactions before the order, and the create has no idempotency key. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The recipient's door can stay blocked for hours, and the recipient may get a push for a dispatch that does not exist. A retry creates duplicates for the sender to cancel. |
| Business impact | Door capacity is wasted and notices are confusing. The effect is reversible by expiry or cancellation. |
| Operational impact | Orphan holds have no order to trace them to. |
| Recommendation type | Correct |
| Recommended correction | Accept an idempotency key on create. Create the holds inside the order's outcome, or release them on failure. Send the recipient push after commit. |
| Alternatives | Make holds idempotent on a client-supplied order ID. |
| Acceptance criteria | A failed create leaves no ACTIVE hold. A repeated key returns the first dispatch. No push is sent for a rolled-back create. |
| Retest requirements | Non-production backend with forced conflicts and timeouts. |
| Shared reference | None (related to DF-027-F004 and to the orphan-hold note in DF-007) |
| Status | Draft |

### DF-015-F007 · Cancelling a dispatch leaves the courier invitation live and the courier uninformed

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-015 · DS-154 (cancellation before deposit) · UI-134 |
| Affected actor | Invited courier (registered or guest); sender |
| Preconditions | A CONFIRMED dispatch with a pending or accepted invitation, cancelled from the dashboard. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: cancel the dispatch. Result (source-derived): the order becomes CANCELLED, both holds are released, and the invitation keeps its status. Reminders re-send the link. At expiry the sender is told to invite another courier. An acceptance is refused. An accepted courier is not told. |
| Expected behaviour | Proposed (platform practice): cancelling a dispatch settles its invitation and tells the courier. The sender's own *cancel invitation* already does this ([`cancelInvitation` DispatchCourierService.kt:267-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L267-L288)). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`cancelOrder` OrderService.kt:1114-1144](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1114-L1144) releases holds and stock only. [`remindInvitation` DispatchCourierService.kt:1162-1169](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1162-L1169) does not check the order status. [`expireInvitation` DispatchCourierService.kt:1137-1159](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1137-L1159) pushes *Invite another delivery person*. The public landing page reads only the invitation status (DF-015-E006, DF-015-E011). |
| Evidence IDs | DF-015-E006, DF-015-E011 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The generic cancel does not know about dispatch invitations. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A courier may travel for a cancelled job. The sender gets a misleading prompt to re-invite. |
| Business impact | Reminder SMS are sent for cancelled jobs. |
| Operational impact | Couriers may report failed jobs that were cancelled. |
| Recommendation type | Correct |
| Recommended correction | On cancelling a dispatch, settle every open or accepted invitation as cancelled and send the courier the existing cancellation notice. Skip reminders for terminal orders. |
| Alternatives | Settle the invitation in the reminder and expiry jobs when the order is terminal. |
| Acceptance criteria | After cancellation the invitation is CANCELLED, the courier is told once, and no reminder or expiry push follows. |
| Retest requirements | Non-production backend with a fictional courier and an SMS sandbox. |
| Shared reference | None (DF-012-F008 is the same pattern for captain jobs; DF-007-F003 lets any token holder cancel) |
| Status | Draft |

### DF-015-F008 · After deposit the sender receives no QR code or access code; the courier is reached by an SMS link and a one-time code

| Field | Value |
|---|---|
| Category | Design Inconsistency |
| Affected flow, steps, screens and rules | DF-015 · DS-155 · UI-115, UI-256, UI-257 · DR-107 · DF-016 handoff |
| Affected actor | Sender; external courier |
| Preconditions | A confirmed deposit. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: confirm the deposit. Result (source-derived): a *Done* message and a return; no QR code or access-code screen. The courier gets the invitation by SMS, plus a push when registered. A guest courier opens doors after a one-time code sent to their phone. |
| Expected behaviour | Designed: DS-155 leads to *Receive QR and access code* (UI-115). DR-107 has a QR code and a copyable code. The external driver receives the dispatch QR code (DF-016 handoff). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`_confirm` schedule_dispatch_deposit_screen.dart:190-235](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_dispatch_deposit_screen.dart#L190-L235) shows *Done* and returns. A search of the dispatch screens and tiles found no QR or code display (DF-015-E014). The courier credential is the link built by [`invitationLink` DispatchCourierNotifier.kt:303-308](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierNotifier.kt#L303-L308) from a random 12-character token (DF-015-E006). |
| Evidence IDs | DF-015-E006, DF-015-E009, DF-015-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The build replaced the shared QR credential with per-courier invitations (migrations V113, V122, V124), and the design was not updated. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Not estimated |
| Customer impact | A sender following the design expects a code to share and gets none. The courier must rely on the SMS arriving. |
| Business impact | The designed DF-016 handoff cannot happen as drawn; a working alternative exists. |
| Operational impact | Support material based on the design will not match the app. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide the courier credential under Q-005. If the link with a one-time code is kept, update DS-155, UI-115 and DR-107 for DF-015 and DF-016. If a QR code is required, bind it to the invited courier. |
| Alternatives | Show the sender the invitation status and a *resend link* action instead of a code. |
| Acceptance criteria | Design and build describe the same credential, and the deposit's last screen states what the courier will receive. |
| Retest requirements | Non-production backend with fictional registered and guest couriers. |
| Shared reference | None |
| Status | Draft |

### DF-015-F009 · The hardware mapping error reaches the sender in English only and suggests another locker, which the deposit step cannot offer

| Field | Value |
|---|---|
| Category | API Contract Mismatch |
| Affected flow, steps, screens and rules | DF-015 · DS-238 · UI-260 · AC-4 |
| Affected actor | Sender |
| Preconditions | The sender's compartment or its location has no hardware mapping. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend and an unmapped test compartment. Static path: tap *Open your locker*. Result (source-derived): HTTP 400 with *This locker is not linked to the hardware yet. Try another locker or contact support.*; an English banner. |
| Expected behaviour | Designed: a deposit error state for a missing mapping (UI-260). Implemented (declared in the code): the generic open sends the reason as a code as well as a sentence, so that it can be shown in the person's language ([`openLockerForSubscriptionUser` LockerController.kt:535-566](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L535-L566)). The app holds English and Arabic text for this error. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`failureResult` LockerServiceClientImpl.kt:795-804](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L795-L804) keeps the mapper's sentence and drops its code. The dispatch service raises the sentence as a 400. The app's mapping ([`locker_mapping_not_configured` api_error_message.dart:429-431](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L429-L431)) matches only the code or the words *mapping* and *not configured*, so the sentence is shown as sent (DF-015-E012). |
| Evidence IDs | DF-015-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The hardware failure result has no code field set, and the dispatch path passes only the sentence. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Arabic users read English, and every sender is told to try another locker, which this screen cannot do. |
| Business impact | Minor; the deposit cannot proceed anyway. |
| Operational impact | Support contact is likely; the message does not identify the compartment. |
| Recommendation type | Correct |
| Recommended correction | Set the error code in the failure result, return it from the dispatch open, and map it in the app. Word the advice for the deposit step: cancel and choose another location, or contact support. |
| Alternatives | Exclude unmapped compartments from the availability check. |
| Acceptance criteria | The response carries `LOCKER_MAPPING_NOT_CONFIGURED`. The app shows the localized text in English and Arabic, with advice that the sender can follow. |
| Retest requirements | Non-production backend with an unmapped test compartment; no live hardware. |
| Shared reference | SYS-F022. Flow-specific impact: the dispatch deposit shows the English sentence and suggests another locker |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-015-R01 | D. Technical | Correct | Resolve both lookups by phone only and return a minimal confirmation; limit the request rate. | DF-015-F001 (DF-015-E002, DF-015-E006) | No |
| DF-015-R02 | D. Technical | Correct | Do not auto-assign captains to dispatch holds; open courier legs only through the dispatch courier service. | DF-015-F002 (DF-015-E008) | No |
| DF-015-R03 | E. Operational | Requires Product Decision | Give the dispatch one lifecycle: a deposit deadline, a sender retrieval leg, and a cancellation that settles the invitation and tells the courier. | DF-015-F005, DF-015-F007 (DF-015-E009, DF-015-E011) | Yes: Q-007 (state machine) |
| DF-015-R04 | D. Technical | Correct | Derive the recipient from the phone on the server; add an idempotency key; no orphan holds; notify after commit. | DF-015-F003, DF-015-F006 (DF-015-E007, DF-015-E010) | No |
| DF-015-R05 | B. Product | Requires Product Decision | Decide the courier credential (QR code and code, or link and one-time code) once, for DF-015 and DF-016. | DF-015-F008 (DF-015-E006, DF-015-E014) | Yes: Q-005 |
| DF-015-R06 | C. UI/UX | Correct | Enforce open, photo and confirm on the server; add a review summary; carry the hardware error code to the app. | DF-015-F004, DF-015-F009 (DF-015-E005, DF-015-E009, DF-015-E012) | No |
| DF-015-R07 | A. Business | Requires Product Decision | Decide whether the platform charges for dispatch. Today the order records cash on delivery, payment pending and a zero total, and the fee is agreed outside the app. | DF-015-E006, DF-015-E007 | Yes |

### DF-015-R03 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: a dispatch stays CONFIRMED until deposited or cancelled. Holds expire on their own, and the deposit screen stays available. After deposit, the app offers no cancellation or retrieval. Cancellation leaves the courier invitation live (DF-015-E009, DF-015-E011). |
| Intended behaviour | Not stated in the ticket. The design shows a reservation time window (DR-124). |
| Identified problem | No owner for the dispatch's end states. Parcels and doors depend on operator help (DF-015-F005, DF-015-F007). |
| Supporting evidence (IDs) | DF-015-E009, DF-015-E011, DF-015-E013 |
| Root cause | The lifecycle is handled per hold and per invitation, not per dispatch. |
| User impact | Senders cannot undo a deposit. Couriers get notices for cancelled jobs. |
| Business impact | Support cost for every retrieval; risk of disputes. |
| Operational impact | Manual door openings; stale orders. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: when the sender hold ends without a deposit, the dispatch is cancelled, the recipient hold is released, the invitation is settled, and sender and courier are told. While no courier has collected, the sender sees *Retrieve my parcel*, which opens the door once on a retrieval leg and cancels the dispatch. Any cancellation settles the invitation. |
| Alternatives, with advantages and disadvantages | Operator-only retrieval from a CMS dispatch view: less app work, but support handles every case. Longer holds: fewer expiries, but more blocked doors. |
| Dependencies and implementation considerations | Q-007 (actors per state); a new door leg; the scheduled job; CMS view (SYS-F004). |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer support contacts about stuck dispatches. Measure: the count of dispatches left CONFIRMED after their sender hold ended, and of operator door openings for dispatch orders, before and after the change. |
| Acceptance and retest criteria | As in DF-015-F005 and DF-015-F007. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product or commercial) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is"]
    A1["CONFIRMED"] -- "holds expire" --> A2["Still CONFIRMED, deposit offered"]
    A1 -- "deposit" --> A3["READY_FOR_DELIVERY, no retrieval"]
    A1 -- "cancel" --> A4["CANCELLED, invitation live"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    B1["CONFIRMED"] -- "sender hold ends" --> B2["CANCELLED, holds and invitation settled, parties told"]
    B1 -- "deposit" --> B3["READY_FOR_DELIVERY"]
    B3 -- "Retrieve my parcel (no courier pickup yet)" --> B4["CANCELLED after one retrieval open"]
    B1 -- "cancel" --> B2
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-015 (whole flow) | Notes only | Confirmed Mismatch | Verified | DF-015-E002, DF-015-E004, DF-015-E009, DF-015-E014 | In the source, the dispatch is built from lookup to deposit, with server checks of both lockers. Not yet observed in build 19 (no test account or backend). After deposit the app shows no QR code or access code; the courier gets an SMS link. Unregistered recipients are not stopped. Decisions wait for Q-006, Q-005, CF-009 and CF-024. |
| `DF-015/DS-149` | Approve | Unverified | Partially Collected | DF-015-E001 | *Start Now* opens the wizard at the recipient lookup. |
| `DF-015/DS-149/UI-128` | Approve | Unverified | Partially Collected | DF-015-E001 | Intro with Secure, Fast and Flexible and *Start Now*, in English and Arabic. |
| `DF-015/DS-149/UI-129` | Approve | Unverified | Partially Collected | DF-015-E001, DF-015-E002 | Receiver step with a phone field and *Look up*. |
| `DF-015/DS-150` | Approve | Unverified | Partially Collected | DF-015-E002 | Lookup by phone shows the verified name; the server returns more data than needed. |
| `DF-015/DS-150/UI-129` | Approve | Unverified | Partially Collected | DF-015-E002 | Phone lookup with format checks. |
| `DF-015/DS-150/UI-130` | Approve | Unverified | Partially Collected | DF-015-E002 | *Verified receiver* card with the name. |
| `DF-015/DS-151` | Notes only | Unverified | Partially Collected | DF-015-E001, DF-015-E003 | *Continue* opens parcel details; the step order waits for CF-009 and CF-024. |
| `DF-015/DS-151/UI-130` | Approve | Unverified | Partially Collected | DF-015-E002 | *Continue* from the verified card. |
| `DF-015/DS-151/UI-131` | Notes only | Unverified | Partially Collected | DF-015-E003 | *Order Description* labels a type selector; the field naming waits for CF-009. |
| `DF-015/DS-152` | Notes only | Unverified | Partially Collected | DF-015-E003, DF-015-E004 | *Continue* opens Lockers; the step order waits for CF-009 and CF-024. |
| `DF-015/DS-152/UI-131` | Notes only | Unverified | Partially Collected | DF-015-E003 | A type and a title are required (CF-009). |
| `DF-015/DS-152/UI-132` | Approve | Unverified | Partially Collected | DF-015-E004 | Lockers step; the size is chosen on the parcel step. |
| `DF-015/DS-153` | Approve | Unverified | Partially Collected | DF-015-E004, DF-015-E005 | Availability is checked before review and again at create. |
| `DF-015/DS-153/UI-132` | Approve | Unverified | Partially Collected | DF-015-E004 | Check button; *Continue* needs a ready result. |
| `DF-015/DS-153/UI-133` | Notes only | Unverified | Partially Collected | DF-015-E005 | Review shows the terms only; the wording has no owner yet. |
| `DF-015/DS-154` | Notes only | Unverified | Partially Collected | DF-015-E006, DF-015-E007, DF-015-E008, DF-015-E010 | Create holds both doors and invites the courier; who may reserve and open doors waits for Q-005. |
| `DF-015/DS-154/UI-133` | Notes only | Unverified | Partially Collected | DF-015-E005, DF-015-E007 | The button reads *Create order*; terms wording open. |
| `DF-015/DS-154/UI-134` | Approve | Unverified | Partially Collected | DF-015-E007, DF-015-E009 | Create opens the deposit screen. |
| `DF-015/DS-155` | Notes only | Confirmed Mismatch | Verified | DF-015-E009, DF-015-E014 | Open, photo and confirm exist; no QR code or access code follows. The credential waits for Q-005. |
| `DF-015/DS-155/UI-134` | Notes only | Unverified | Partially Collected | DF-015-E009 | Photo and confirm do not require the door open; the deposit proof waits for Q-005. |
| `DF-015/DS-155/UI-115` | Notes only | Confirmed Mismatch | Verified | DF-015-E009, DF-015-E014 | No QR code or access-code screen after deposit. |
| `DF-015/DS-232` | Approve | Unverified | Partially Collected | DF-015-E002 | Same lookup as DS-150. |
| `DF-015/DS-232/UI-185` | Approve | Unverified | Partially Collected | DF-015-E002 | Same Receiver step. |
| `DF-015/DS-232/UI-186` | Approve | Unverified | Partially Collected | DF-015-E002 | Same verified card. |
| `DF-015/DS-233` | Notes only | Unverified | Partially Collected | DF-015-E003 | Parcel type, size, title and description; waits for CF-009 and CF-024. |
| `DF-015/DS-233/UI-186` | Approve | Unverified | Partially Collected | DF-015-E002 | *Continue* from the verified card. |
| `DF-015/DS-233/UI-258` | Notes only | Unverified | Partially Collected | DF-015-E003 | Fields match; label naming waits for CF-009. |
| `DF-015/DS-234` | Approve | Unverified | Partially Collected | DF-015-E004 | Sender location, recipient locker and time are chosen. |
| `DF-015/DS-234/UI-258` | Notes only | Unverified | Partially Collected | DF-015-E003 | Parcel step gate (CF-009). |
| `DF-015/DS-234/UI-132` | Approve | Unverified | Partially Collected | DF-015-E004 | Lockers step with a time picker. |
| `DF-015/DS-235` | Approve | Unverified | Partially Collected | DF-015-E004 | Both lockers are checked; a full recipient locker blocks *Continue*. |
| `DF-015/DS-235/UI-132` | Approve | Unverified | Partially Collected | DF-015-E004 | Check covers both legs. |
| `DF-015/DS-235/UI-259` | Approve | Unverified | Partially Collected | DF-015-E004 | A card shows both assigned doors. |
| `DF-015/DS-236` | Approve | Unverified | Partially Collected | DF-015-E004, DF-015-E005 | *Continue* leads through the courier step to review. |
| `DF-015/DS-236/UI-259` | Approve | Unverified | Partially Collected | DF-015-E004 | Continue from the assigned-doors card. |
| `DF-015/DS-236/UI-133` | Notes only | Unverified | Partially Collected | DF-015-E005 | Terms shown, repeated when both legs pass; wording owner open. |
| `DF-015/DS-237` | Notes only | Unverified | Partially Collected | DF-015-E007, DF-015-E009 | Placement is recorded as a photo URL and timestamps; the proof waits for Q-005. |
| `DF-015/DS-237/UI-133` | Notes only | Unverified | Partially Collected | DF-015-E005, DF-015-E007 | *Create order* from review; wording owner open. |
| `DF-015/DS-237/UI-134` | Notes only | Unverified | Partially Collected | DF-015-E009 | Deposit screen, also reached from the order list; proof waits for Q-005. |
| `DF-015/DS-238` | Approve | Unverified | Partially Collected | DF-015-E012 | The mapping error is shown, in English only. |
| `DF-015/DS-238/UI-134` | Approve | Unverified | Partially Collected | DF-015-E009, DF-015-E012 | Door open fails with the mapping error. |
| `DF-015/DS-238/UI-260` | Approve | Unverified | Partially Collected | DF-015-E012 | Error banner; the Arabic text is not used. |
| `DF-015/UI-249` | Notes only | Unverified | Partially Collected | DF-015-E004 | The dispatch reuses this form's availability check; its role in DF-015 is not stated. |
| `DF-015/UI-255` | Notes only | Unverified | Partially Collected | DF-015-E005 | The same reservation disclaimer is shown at review; wording owner open. |
| `DF-015/UI-256` | Notes only | Confirmed Mismatch | Verified | DF-015-E014 | No QR code is shown in the dispatch. |
| `DF-015/UI-257` | Notes only | Confirmed Mismatch | Verified | DF-015-E014 | No code or pickup details screen in the dispatch. |
| `DF-015/DR-107` | Notes only | Confirmed Mismatch | Verified | DF-015-E006, DF-015-E009, DF-015-E014 | The dispatch uses courier invitations instead of a QR code and code; waits for Q-005. |
| `DF-015/DR-120` | Notes only | Unverified | Partially Collected | DF-015-E001 | Five steps are built; the wizard shape waits for CF-009. |
| `DF-015/DR-121` | Approve | Unverified | Partially Collected | DF-015-E002 | Lookup by phone with the verified name. |
| `DF-015/DR-122` | Notes only | Unverified | Partially Collected | DF-015-E003 | Type, size, title and optional description; naming waits for CF-009. |
| `DF-015/DR-123` | Approve | Unverified | Partially Collected | DF-015-E004 | Lockers, time and a check before *Continue*; the size is on the parcel step. |
| `DF-015/DR-124` | Approve | Unverified | Partially Collected | DF-015-E005 | Review shows a time-window clause. |
| `DF-015/DR-125` | Notes only | Unverified | Partially Collected | DF-015-E009 | Instructions shown; order not enforced; proof waits for Q-005. |
| `DF-015/DR-127` | Notes only | Unverified | Partially Collected | DF-015-E002, DF-015-E004 | Branches on registration and locations; waits for Q-006. |
| `DF-015/DR-128` | Notes only | Unverified | Partially Collected | DF-015-E004, DF-015-E007 | Both lockers are checked and reserved; the help mentions only the check. |
| `DF-015/DR-177` | Notes only | Unverified | Partially Collected | DF-015-E005 | Liability and compliance clauses present, English only; owner needed. |
| `DF-015/DR-178` | Approve | Unverified | Partially Collected | DF-015-E005 | Final button creates the dispatch; labelled *Create order*. |
| `DF-015/DR-179` | Notes only | Unverified | Partially Collected | DF-015-E004 | Locker or address choice built; waits for Q-006. |
| `DF-015/DR-180` | Notes only | Unverified | Partially Collected | DF-015-E004, DF-015-E007 | Address path built; waits for Q-006 and CF-024. |
| `DF-015/DR-181` | Notes only | Confirmed Mismatch | Verified | DF-015-E002, DF-015-E004 | Unregistered recipients get a banner, not a stop; waits for Q-006. |
| `DF-015/DR-182` | Approve | Unverified | Partially Collected | DF-015-E006 | The sender enters the courier phone; the courier gets an SMS link. |

## 15. Remaining limitations

- No runtime evidence. The flow needs sign-in, a backend and fictional sender, recipient and courier accounts. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16, and the runtime is build 19 (D07). No string census of build 19 was taken for this flow.
- Figma is unavailable (D06). Node content is known only from the handoff titles; no visual equivalence is claimed.
- Configuration was not read, because it may hold secrets. As a result, these are unknown: whether dispatch pushes and SMS are enabled, the invitation lifetime (12 hours by default), the collection grace, the public link host, and whether the device gateway or the legacy board is live.
- No hardware was contacted. Door behaviour, board readings and the gateway contract are unverified.
- The SMS service was not checked for message-body logging.
- DF-016 owns the courier's acceptance, pickup and drop-off. DF-017 owns the recipient routing board. Their screens were traced only where DF-015 hands over.
- The CMS in use today may differ from the snapshot (D08).
- Whether the accepted terms text, or its version, is stored with the order was not traced.
- The Arabic copy was checked for presence only, not reviewed by a native editor. Accessibility was not exercised.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 62 of 62 flow items and 4 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-015 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:48.357Z) |
| Native submission status | Submitted in the explorer and exported natively; 66 records in the flow export |
| Expected scoped decision items | 62 |
| Submitted scoped decision items | 62 |
| Approved count | 30 |
| Rejected count | 0 |
| Notes-only count | 32 |
| Linked questions answered | 2 (Q-005, Q-006) |
| Linked conflicts answered | 2 (CF-009, CF-024) |
| Missing review items | 0 |
| Pending management decisions | CF-009, CF-024, Q-005, Q-006 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `b4707c57cd534cdcf131daf122ea3f60136f2405bf24095d8b84014f38cc1761`) |

### Submission summary

- **Overall engineering assessment.** The locker-to-locker dispatch design is clear from the recipient lookup through the locker check and review, and the build 16 source implements that part with server checks of both lockers. The deposit and the courier hand-over cannot be approved until the company decides who may reserve and open each dispatch door, what proves the deposit and which credential the courier receives. Nothing was observed in build 19, because runtime inspection stopped at the sign-in boundary.
- **Main strengths.** The recipient is verified by mobile number before any parcel details are entered, both lockers are checked before the review and again at creation, a full recipient locker blocks the sender with a reason, and a missing hardware mapping has its own error state.
- **Main concerns.** The recipient and courier lookups return another account's name, phone number, user ID and locker locations for any identifier (DF-015-F001, Critical). Every hold is auto-assigned a platform captain who can open the compartment (DF-015-F002), and the create trusts the recipient account ID sent by the app (DF-015-F003). A deposit can be confirmed without the door having been opened (DF-015-F004), a dispatch has no deadline before deposit and no retrieval path after it (DF-015-F005), a failed creation can leave a hold behind (DF-015-F006), and cancelling leaves the courier invitation live (DF-015-F007). After deposit no QR code or access code is shown, while the design depicts one (DF-015-F008).
- **Remaining implementation risks.** Build 19 equivalence is unproven. The locker board, SMS delivery and the hand-over to the courier relay (DF-016) were not exercised. The terms and the deposit window wording have no owner, and server messages reach the sender in English only.
- **Remaining business decisions.** Q-005 (door authority, the courier credential and deposit proof), Q-006 (routes for recipients without a locker or without an account), CF-009 (wizard shape and parcel labels) and CF-024 (order of address and parcel details).
- **Recommended improvements.** Keep the lookup, parcel, locker and review structure as designed, and treat the lookup exposure, captain auto-assignment, recipient identity, deposit gating, failure clean-up and invitation cancellation as engineering corrections. The product owner must decide Q-005, Q-006, CF-009 and CF-024; the deposit and hand-over steps should then be re-reviewed together with DF-016 in an isolated build 19 test environment.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 1 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-015/DR-128` | Approve | Notes only | The help describes reserving a door on the recipient's subscription, which is the open Q-005 question that already governs the create step (DS-154); the rule is now treated consistently with that step. |
