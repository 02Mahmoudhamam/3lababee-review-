# DF-017 · Route a dispatch by recipient status: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a sender route a locker-to-locker dispatch by the recipient's status. A registered recipient receives at a smart locker or an address. For an unregistered recipient, the flow stops with a message (ticket and handoff). DF-017 is the alternative design to the DF-015 dispatch wizard. |
| Main users | Senders with an accessible locker location (an owned or shared subscription). The recipient is identified by phone number. System actors are the lookup and locker-check services. |
| Current implementation | There is no separate DF-017 wizard. The locker dashboard opens the DF-015 wizard, which the code declares as a four-step wizard: Receiver, Package, Lockers and Review. The user flow adds an optional Delivery person step before Review. The server decides two things: whether the input belongs to an active account, and which live locker locations that account has. The app then picks the route. A registered recipient with a locker gets locker delivery by default, with an address option. A registered recipient without a locker gets address delivery only. An unregistered recipient continues with no recipient locker. The destination choice and the address sit in the Lockers step, after parcel details. At Create, the server re-checks the lockers and the address route. |
| Main observations | Source-derived only; nothing was observed in build 19. The build follows the four-step DF-015 board and the UI-141 field order (parcel before address). It does not follow the UI-262 order, or the six-stage order that puts the destination choice first. An unregistered recipient does not stop the flow. The sender sees "Not on 3lababee yet — you can still send.", and the dispatch is created without a recipient locker. Later, the courier is told to hand the parcel over in person (AC-1 not met in source; DF-017-F001). The lookup endpoint resolves accounts by numeric user ID, e-mail or exact name as well as by phone. It returns the account's stored phone, name and locker locations with coordinates to any signed-in account (DF-015-F001). The locker route trusts the recipient account ID that the client sends (DF-015-F003). A recipient change after the locker check keeps the old check and the accepted terms (DF-017-F002). The incoming-package push promises locker delivery on the address route (DF-017-F003). |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). No build 19 screenshot of the flow exists. Figma is unavailable (D06); node IDs are kept. The source declares build 16; equivalence with build 19 is not assumed (D07). Push settings and stored notification templates live in configuration and the database, which were not read. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 6 Approve, 0 Reject, 17 Notes only; whole flow Notes only. Draft before revalidation: Blocked: whole flow · Q-006. Design: *Notes only* for the whole flow and 22 items until Q-006 selects the dispatch board and field order. UI-129 at DS-170 (phone entry, common to both boards) is proposed for approval. Implementation: *Confirmed Mismatch* on exact source citations for the whole flow, DS-171, UI-141 and UI-129 at DS-171, and DR-181 (no stop for an unregistered recipient). All other items are *Unverified*; their source readings are consistent or partly consistent. Five findings: one High, two Medium, two Low. The lookup exposure and the recipient account trusted on the locker route are DF-015 findings (DF-015-F001, DF-015-F003); this flow uses the same endpoints and cites them. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 5/5 · screen-at-step items 13/13 · rules 5/5 · acceptance criteria 3/3 · linked Q 1 · linked CF 2 · findings 5 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-017 · Route a dispatch by recipient status |
| Domain | Lockers and parcels |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-017 · `local/workbooks/DF-017.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-017) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-24 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Route a dispatch by recipient status. |
| Business area | Lockers and parcels |
| Actors | Primary: Sender · others: System |
| Trigger | Search for the recipient’s phone number. |
| Preconditions | Lookup can return registered with locker, registered without locker or unregistered. |
| Inputs | Not stated in the ticket. Implemented: the recipient phone with a country code; the parcel type, size, title and optional description; the sender locker location, pickup slot and door size; the recipient destination (a locker location, or an address with building, apartment, driver note and optional map pin); an optional delivery person; acceptance of the disclaimer. |
| Outputs | Not stated in the ticket. Implemented: a USER_LOCKER_DISPATCH order (status DRAFT, with a CONFIRMED history entry) and a sender door hold (OUTGOING_PICKUP). When the recipient check passed, a recipient door hold (INCOMING_DELIVERY, two hours). Also an incoming-package push to the named recipient account and an optional delivery-person invitation. The deposit screen follows. |
| Completion condition | The unregistered path stops with a message. Eligible paths reach review and send. Source-derived: the unregistered path does not stop (DF-017-F001). Eligible paths reach the Review step and *Create order*. |
| Upstream dependencies | None (ticket). Implementation: the sender needs an accessible locker location, from a subscription or shared membership (DF-027). Entry is from the locker dashboard. |
| Downstream handoffs | None (ticket). Implementation: Create opens the deposit screen, and the courier legs follow in DF-016 (Move a parcel between lockers), which was not traced here. |
| Blocking decision | Whole flow · Q-006 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-171 shows a stop message and back action for the unregistered case. | Design: the handoff text describes the message, the stop and "العودة" (English translation: "Back") (Figma not viewed, D06). Source-derived: not built. After an unregistered lookup, the Receiver step shows an information banner and enables Continue. The search found no stop message (DF-017-F001). Not observed at runtime (sign-in boundary). To verify: a fictional unregistered number on the non-production backend. | Partially Collected | DF-017-E002, DF-017-E012 |
| AC-2 | DS-172 depicts both locker and recipient-location choices for a registered locker user. | Design: the handoff text names *Deliver to Smart Locker* and *Deliver to Recipient Location* (Figma not viewed). Source-derived: for a registered recipient with locker locations, the Lockers step offers *Deliver to locker* and *Deliver to address*. The choice comes after parcel details, not before. To verify: a fictional recipient with a locker subscription. | Partially Collected | DF-017-E004 |
| AC-3 | DS-173 depicts an address path for a registered user without a locker. | Design: the handoff text describes parcel details, then the address on a map. Source-derived: for a registered recipient without locations, the address route is preset and the locker option is disabled. The address is typed, and the map pin is optional. To verify: a fictional registered recipient without a subscription. | Partially Collected | DF-017-E002, DF-017-E004 |

### Current journey (As-Is)

Implemented (source snapshot). Nothing was observed in build 19 beyond sign-in. From the locker dashboard, *Schedule Send* opens an intro screen, and *Start Now* opens the wizard. On the Receiver step, the sender enters a phone number and taps *Search*. A registered recipient produces a *Verified receiver* card. An unregistered recipient produces an information banner, and the sender continues in both cases. The Package step asks for type, size and title. The Lockers step asks for the sender location, then the recipient destination (locker, address or none), the slot and the door size, followed by *Check*. An optional Delivery person step follows. The Review step shows the disclaimer and an acceptance checkbox, and *Create order* sends the dispatch.

```mermaid
flowchart LR
  LD["Locker dashboard: Schedule Send"] --> IN["Intro: Start Now"]
  IN --> P["Receiver: phone and Search (UI-129)"]
  P -- "Active account" --> VC["Verified receiver card (UI-130)"]
  P -- "No active account" --> NB["Banner: you can still send"]
  P -- "Any lookup error" --> ER["Error banner: could not find this number"]
  VC --> PK["Package: type, size, title"]
  NB --> PK
  PK --> LK{"Lockers step"}
  LK -- "Registered, has locker" --> CH["Deliver to locker or Deliver to address"]
  LK -- "Registered, no locker" --> AD["Address fields, optional map pin"]
  LK -- "Unregistered" --> NL["No recipient locker to choose"]
  CH --> CK["Sender location, slot, size, Check"]
  AD --> CK
  NL --> CK
  CK --> CO["Delivery person (optional)"]
  CO --> RV["Review: disclaimer and accept"]
  RV --> CR["Create order: sender door held; recipient door only when verified"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-170 · Enter recipient phone, search

| Field | Value |
|---|---|
| Actor | Sender (handoff). Implemented: a signed-in user with at least one accessible locker location, entering from the locker dashboard. |
| User action | Enter recipient phone, search — System checks the recipient's account • Registered with a locker |
| Expected system response (Designed) | رحلة إرسال الطلب (English translation: "Order dispatch journey") • dispatch board → رحلة إرسال الطلب • dispatch board • Alternate evidence: Recipient lookup → Verified recipient (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Schedule Send* opens an intro and then the wizard. The code declares the wizard as "phone → parcel → locker check → disclaimer → create" (DF-017-E001). The Receiver step asks "Who receives this package?". It has a country picker that defaults to Jordan, a national-format check and *Search*. Continue stays disabled until a lookup for the current number succeeds; registration is not required (DF-017-E002). The app calls `GET /api/v1/user/dispatch/lookup-recipient` with the phone as a query parameter. The server takes the caller from the token (guests receive 401) and refuses input shorter than 8 characters. It then resolves an active account and returns the registration flag, account ID and name, the phone stored on the account, and its live owned or shared locker locations (DF-017-E003). For a registered recipient, the app shows a *Verified receiver* card with the name and "Smart lockers · secure handoff". It preselects the first location and presets the destination: locker when locations exist, address when there are none (DF-017-E002, DF-017-E004). |
| Source-derived reading | Partly consistent |
| Next state | Package step, whatever the status |
| Alternative branches | A registered recipient without a locker sees the same card; the address route is preset but appears only in the Lockers step (DS-173). An unregistered recipient gets an information banner, and the flow continues (DS-171). |
| Error scenarios | Implemented: input that fails the national-format check shows a "too short" banner. Any lookup exception (offline, timeout, server error) clears the result and shows "We could not find this number. Check the country code and number, then try again." (DF-017-F005). If the server fails to load the recipient's locations, it returns an empty list, so a recipient with a locker is routed to address delivery (NS-6). Changing the number or dial code clears the lookup but not an earlier locker check (DF-017-F002). |
| Screens | UI-141, UI-129, UI-130, UI-262 |
| Rules | DR-127, DR-128, DR-179, DR-180, DR-181 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-017-E001, DF-017-E002, DF-017-E003, DF-017-E004 |
| Findings | DF-015-F001, DF-017-F002, DF-017-F004, DF-017-F005 |
| Outstanding questions | Q-006: which board applies, and what the lookup shows for each status (DF-015 DR-121 asks the same) |

### DS-171 · Show unregistered-recipient message

| Field | Value |
|---|---|
| Actor | System (handoff). Implemented: the app, after the lookup returns *not registered*. |
| User action | Show unregistered-recipient message — "Recipient is not registered on the app" → message shown, flow stops, "العودة" ("back") • Unregistered in the no-locker path |
| Expected system response (Designed) | رحلة إرسال الطلب (English translation: "Order dispatch journey") • dispatch board, unregistered-recipient branch → stop message and Back. (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: when no active account matches, the server returns *not registered* with the message "This number is not registered on Alababee yet. You can still send." (DF-017-E003). The app presets the locker destination with no location and shows the information banner "Not on 3lababee yet — you can still send.". Continue stays enabled (DF-017-E002). No stop message or Back action exists for this case. A completed search found three related strings, and none of them stops the flow (DF-017-E012). In the Lockers step, the recipient section reads "The receiver isn't on 3lababee, so there's no locker to choose." (DF-017-E004). The server's locker check skips the recipient and marks the dispatch ready when the sender locker is available. The disclaimer asks the sender to "confirm they can collect from the chosen location" (DF-017-E007). Create holds the sender door only. It names the recipient "Not on Alababee" unless the client sends a name, stores the sender's locker address as the delivery address and sends no recipient notice (DF-017-E007). At drop-off, the courier's door-open step refuses with "No locker was reserved for the receiver. Hand the package over in person, then confirm delivery." Delivery is then confirmed on the courier's word, with an optional photo (DF-017-E008). |
| Source-derived reading | Inconsistent |
| Next state | Implemented: Package step. Designed: the flow stops, with Back. |
| Alternative branches | The same skip applies when the recipient check fails internally (degraded). Through the API only, it also applies to a registered recipient without locker locations on the locker route (DF-017-E007). |
| Error scenarios | Unverified: whether the unregistered recipient is told about the parcel by SMS or another channel. The create path sends nothing, and the DF-016 legs were not traced. |
| Screens | UI-141, UI-129, UI-262 |
| Rules | DR-127, DR-179, DR-180, DR-181 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-017-E002, DF-017-E004, DF-017-E007, DF-017-E008, DF-017-E012 |
| Findings | DF-017-F001 |
| Outstanding questions | Q-006: whether an unregistered recipient stops (DF-017 board), continues (DF-015 as built) or gets an invitation or holding route. DR-181 also asks which message and exit. Basis of the mismatch: source-derived; build 19 equivalence unproven. |

### DS-172 · Choose destination, then continue

| Field | Value |
|---|---|
| Actor | Sender (handoff). Implemented: a sender whose recipient is an active account with at least one live locker location. |
| User action | Choose destination, then continue — "Recipient has a smart locker" → choose Deliver to Smart Locker or Deliver to Recipient Location → parcel details → recipient address (only if location chosen) → time and sender locker → review and send • Recipient has a locker |
| Expected system response (Designed) | رحلة إرسال الطلب (English translation: "Order dispatch journey") • dispatch board, registered with locker → choose locker or recipient location → review and send. (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: at lookup, the recipient's first locker location is preselected and the destination defaults to locker (DF-017-E002). The sender completes the Package step before the Lockers step (DF-017-E005). The Lockers step holds, in order, the sender location, the recipient section, the slot and the door size, then *Check* (DF-017-E006). For a registered recipient in the user flow, the recipient section offers *Deliver to locker* or *Deliver to address*. The locker segment lists the recipient's locations. The address segment asks for an address of at least 5 characters, a building, an apartment, a note for the driver and an optional map pin (DF-017-E004). Any change of destination, location or address clears the check (DF-017-E006). The check sends the recipient account ID and, on the locker route, the recipient location. The server checks the sender locker and the named account's availability at the recipient location (DF-017-E007). After a ready check, the step shows the assigned sender and recipient lockers, or the address (DF-017-E006). |
| Source-derived reading | Partly consistent |
| Next state | The optional Delivery person step, then Review |
| Alternative branches | Address chosen: the server requires a registered recipient, re-resolved from the phone, with no locker fields, an address of at least 5 characters and coordinates in range (DF-017-E007). Recipient locker unavailable: the check returns reasons and suggested actions and Continue stays disabled. The sender can retry, change the slot or size, or switch to the address (NS-9). |
| Error scenarios | Implemented: check errors appear in a snackbar with the server message, or a generic fallback (DF-017-E006). At Create, a change in availability returns "Locker availability changed — run the check again before you send." A failed door hold is mapped to a 400 message (DF-017-E007). |
| Screens | UI-141, UI-130 |
| Rules | DR-127, DR-179, DR-180, DR-181 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-017-E002, DF-017-E004, DF-017-E005, DF-017-E006, DF-017-E007 |
| Findings | DF-015-F003, DF-017-F003 |
| Outstanding questions | Q-006: who fulfils the address branch (DR-179). CF-009: where the destination choice sits. CF-024: whether the address comes before or after parcel details. |

### DS-173 · Continue without a destination choice

| Field | Value |
|---|---|
| Actor | Sender (handoff). Implemented: a sender whose recipient is an active account without a live locker location. |
| User action | Continue without a destination choice — "Recipient does not have a smart locker" (registered) → parcel details → recipient address on map → time and sender locker → review → send • Registered without a locker |
| Expected system response (Designed) | رحلة إرسال الطلب (English translation: "Order dispatch journey") • dispatch board, registered without locker → parcel details then address. Dispatch board showing a registered recipient without a locker, address selection, then parcel details reverses these fields. (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: at lookup, the app shows the same *Verified receiver* card, including "Smart lockers · secure handoff" (DF-017-F004), and presets the address route (DF-017-E002). The Package step comes next. It has a type dropdown labelled "Order Description" (ELECTRONICS, DOCUMENTS, CLOTHES, FOOD, GENERAL), a size, a required "What are you sending?" and an optional description. Continue needs a type and a title (DF-017-E005, DF-017-E006). In the Lockers step, the locker segment is disabled and the address fields are shown: address (required, at least 5 characters), building, apartment and driver note. An optional map pin opens a map centred on the sender's device location, with Amman as the fallback. A hint says the delivery person can call the receiver at the account's phone (DF-017-E004). The sender location, slot and size are on the same step. |
| Source-derived reading | Partly consistent |
| Next state | The optional Delivery person step, then Review |
| Alternative branches | If the server could not load the recipient's locations, a recipient with a locker also lands on this route (NS-6). |
| Error scenarios | Implemented: an address shorter than 5 characters shows an inline error and blocks the check (DF-017-E004). Unverified: the map's behaviour without location permission beyond the declared fallback. |
| Screens | UI-141, UI-129, UI-262 |
| Rules | DR-127, DR-179, DR-180, DR-181 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-017-E002, DF-017-E004, DF-017-E005, DF-017-E006, DF-017-E007 |
| Findings | DF-017-F003, DF-017-F004 |
| Outstanding questions | CF-024: field order (UI-141 parcel first, as built; UI-262 address first). Q-006: the address path for a registered recipient without a locker, and who fulfils it (DR-180). |

### DS-186 · Review parcel, recipient, timing and final details, then confirm and send

| Field | Value |
|---|---|
| Actor | Sender |
| User action | Review parcel, recipient, timing and final details, then confirm and send — Eligible path |
| Expected system response (Designed) | رحلة إرسال الطلب (English translation: "Order dispatch journey") • dispatch board, eligible branches → review then send within the board. Each panel belongs to the same raster. (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the optional Delivery person step comes first. It asks for the carrier's phone, an eligibility lookup and an acknowledgement that payment is arranged outside the app. The Review step shows the address card on the address route (address and recipient phone), the server's disclaimer text and the checkbox "I understand — continue". It does not summarise the parcel, the recipient name, the lockers or the time; the assigned lockers appear in the Lockers step instead (DF-017-E006, DF-017-E009). *Create order* posts `POST /api/v1/user/dispatch/create` with the recipient phone, account ID and display name, the destination, the sender door, slot and size, the package title and description, `disclaimerAccepted` and any courier fields. There is no idempotency key (DF-017-E006, DF-017-E007). In one transaction, the server re-validates the destination, re-runs the locker check and holds the sender door (OUTGOING_PICKUP). When the recipient check passed, it also holds a recipient door for two hours (INCOMING_DELIVERY). It creates a USER_LOCKER_DISPATCH order in DRAFT with the CONFIRMED history entry "Send scheduled — drop off the package in your locker", pushes an incoming notice to the named recipient account and invites the courier (DF-017-E007, DF-017-E010, DF-017-E011). The app then opens the deposit screen (DF-017-E006). |
| Source-derived reading | Partly consistent |
| Next state | Deposit screen; the courier legs continue in DF-016 |
| Alternative branches | When a courier is named, the invitation is part of the same transaction, and the push or SMS leaves after commit (DF-017-E007). |
| Error scenarios | Implemented: create errors appear in a snackbar (DF-017-E006). A second tap after a timeout can create a second order (NS-13). |
| Screens | UI-141 |
| Rules | DR-127 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-017-E006, DF-017-E007, DF-017-E009, DF-017-E010, DF-017-E011 |
| Findings | DF-017-F002, DF-017-F003 |
| Outstanding questions | CF-009: four or six steps, and what the review shows. The review content follows DF-015 UI-133 (terms, then create), and the DF-017 board does not describe the Delivery person step. Q-006. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-170 | UI-141 | Design 5324:1106 | "رحلة إرسال الطلب - Dispatch" (English translation: "Order dispatch journey - Dispatch"): six-step journey with three recipient branches (Arabic): Reference diagram | Notes only | Unverified | Partially Collected | DF-017-E001 | Source-derived: the six-step board is not built. The entry opens the DF-015 wizard, declared as four steps. Which board applies is Q-006. The node could not be viewed (D06). |
| DS-170 | UI-129 | Design 4768:880 | Step 1 Recipient: phone number — Look up: Primary screen | Approve | Unverified | Partially Collected | DF-017-E002 | Source-derived: a phone field with a country picker (Jordan default), *Search*, and a hint that a lookup is required before Continue. The approval covers phone entry and lookup, which both boards share. Q-006, CF-009 and CF-024 concern what follows the lookup, not this panel. |
| DS-170 | UI-130 | Design 4770:880 | Step 1 with "Verified recipient … Smart lockers · secure handoff" — Continue: State variant | Approve | Unverified | Partially Collected | DF-017-E002 | Source-derived: the card shows *Verified receiver*, the name and "Smart lockers · secure handoff". It shows them for every registered recipient, with or without a locker (DF-017-F004). What the lookup shows for each status is open under Q-006. |
| DS-170 | UI-262 | Design 5187:1142 | Dispatch board showing a registered recipient without a locker, address selection, then parcel details: Reference diagram | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E005 | Reference board for the no-locker branch. Its field order (address, then parcel) conflicts with UI-141 (CF-024). The build follows UI-141. |
| DS-171 | UI-141 | Design 5324:1106 | "رحلة إرسال الطلب - Dispatch" (English translation: "Order dispatch journey - Dispatch"): six-step journey with three recipient branches (Arabic): Reference diagram | Notes only | Confirmed Mismatch | Verified | DF-017-E002, DF-017-E007, DF-017-E012 | Source-derived: the unregistered branch of the board (stop message and Back) is not built. The sender continues, and the dispatch is created without a recipient locker (DF-017-F001). Basis: source-derived; build 19 equivalence unproven. |
| DS-171 | UI-129 | Design 4768:880 | Step 1 Recipient: phone number — Look up: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-017-E002, DF-017-E012 | Source-derived: after an unregistered lookup, the phone step shows the information banner "Not on 3lababee yet — you can still send." and enables Continue. There is no stop message and no Back. Basis: source-derived; build 19 equivalence unproven. |
| DS-171 | UI-262 | Design 5187:1142 | Dispatch board showing a registered recipient without a locker, address selection, then parcel details: Reference diagram | Notes only | Unverified | Partially Collected | DF-017-E002, DF-017-E012 | The node's title shows the registered no-locker branch. What it shows for the unregistered case is unknown (Figma unavailable), so no mismatch is recorded against it. |
| DS-172 | UI-141 | Design 5324:1106 | "رحلة إرسال الطلب - Dispatch" (English translation: "Order dispatch journey - Dispatch"): six-step journey with three recipient branches (Arabic): Reference diagram | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E006 | Source-derived: both destinations are offered. The choice sits in the Lockers step after parcel details, together with the time and sender locker, rather than first. CF-009. |
| DS-172 | UI-130 | Design 4770:880 | Step 1 with "Verified recipient … Smart lockers · secure handoff" — Continue: State variant | Approve | Unverified | Partially Collected | DF-017-E002, DF-017-E004 | Source-derived: Continue on the verified card leads to Package, and the destination choice comes two steps later. |
| DS-173 | UI-141 | Design 5324:1106 | "رحلة إرسال الطلب - Dispatch" (English translation: "Order dispatch journey - Dispatch"): six-step journey with three recipient branches (Arabic): Reference diagram | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E005 | Source-derived: the build follows this board's order (parcel, then address). The address is typed, and the map pin is optional. |
| DS-173 | UI-129 | Design 4768:880 | Step 1 Recipient: phone number — Look up: Primary screen | Notes only | Unverified | Partially Collected | DF-017-E002, DF-017-E004 | Source-derived: the lookup shows the same verified card as for a recipient with a locker. The no-locker status appears only as a disabled option in the Lockers step (DF-017-F004). Q-006. |
| DS-173 | UI-262 | Design 5187:1142 | Dispatch board showing a registered recipient without a locker, address selection, then parcel details: Reference diagram | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E005 | Source-derived: this order (address, then parcel) is not built. CF-024. |
| DS-186 | UI-141 | Design 5324:1106 | "رحلة إرسال الطلب - Dispatch" (English translation: "Order dispatch journey - Dispatch"): six-step journey with three recipient branches (Arabic): Reference diagram | Notes only | Unverified | Partially Collected | DF-017-E006, DF-017-E009 | Source-derived: Review shows the disclaimer (and the address on the address route) and a checkbox, not a summary of parcel, recipient and timing. An optional Delivery person step precedes it. CF-009. |

### Screen observations

No DF-017 screen was observed in build 19, so this review makes no visual or runtime claim. Source-derived points for the runtime pass:

- **Status display.** The recipient's locker status is not shown at lookup. The card always says "Smart lockers · secure handoff" (DF-017-F004). The unregistered case is shown as an information banner, not as a stop.
- **Labels.** The parcel type is labelled "Order Description" ("وصف الطلب"), although it is a list of parcel types. CF-009 records this conflict ("Order Description" versus "Parcel type").
- **Language.** All dispatch strings exist in English and Arabic. The Arabic unregistered hint has a stray preposition ("غير مسجل في على بابي"; English translation: "not registered in 3lababee". The app name begins with the Arabic word for "on", so "in" and "on" stand side by side), which needs a copy review.
- **Feedback.** Lookup results and errors appear as banners; check and create errors appear as snackbars. A modal barrier with a spinner blocks input while a request runs. Every lookup failure uses the same "could not find this number" text (DF-017-F005).
- **Accessibility.** Unverified; no runtime inspection was possible.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-127 · The recipient lookup branches on registration and smart-locker availability.

| Field | Value |
|---|---|
| Requirement | The recipient lookup branches on registration and smart-locker availability. |
| Supporting evidence | Handoff: Depicted example · Business policy · service behavior · Approval pending; actor Sender; when Lookup returns the recipient’s registration and locker status |
| Enforced at | The server decides registration (an active account matched by the identifier) and locker ownership (live owned or shared subscription locations). The client chooses the route from the response. |
| Implementation behaviour | Implemented: there are three outcomes: registered with locations, registered without locations, and unregistered. The server returns no route; the app picks it. The server re-binds the account to the phone on the address route only (DF-017-E002, DF-017-E003, DF-017-E007). |
| User-facing behaviour | Unverified at runtime. Implemented: both registered outcomes get the same verified card, and the unregistered outcome gets a banner. The no-locker status appears only in the Lockers step. |
| Exceptions | A server error while loading locations yields an empty list, which reads as registered without a locker (NS-6). The lookup also accepts identifiers other than a phone (DF-015-F001). |
| Consistency | The vendor dispatch lookup uses the same resolver and response (DF-017-E003). The location list checks the subscription end date, so DF-007-F006 (checkout resolver) does not apply to it. Source-derived reading: partly consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-017-E002, DF-017-E003, DF-017-E007 |
| Rationale | The branching exists in the source. What each branch leads to is Q-006's product decision, and the build's unregistered branch differs from the DF-017 board (DR-181). |
| Findings | DF-015-F001, DF-017-F004 |

### DR-128 · The dispatch help describes checking both lockers and reserving suitable doors.

| Field | Value |
|---|---|
| Requirement | The dispatch help describes checking both lockers and reserving suitable doors. |
| Supporting evidence | Handoff: Explicit design text · Policy described in design · Approval pending; actor Sender; when Locker-to-locker dispatch |
| Enforced at | Client copy (help topic `send`) and the server (locker check and door holds) |
| Implementation behaviour | Implemented: the help lists the steps, mentions "the receiver's locker or full address", and says "The app checks which doors are free". The server always checks the sender locker. It checks the recipient locker only for a registered recipient with a selected location. At Create, it holds the sender door and, if the recipient check passed, a recipient door for two hours (DF-017-E007, DF-017-E009). |
| User-facing behaviour | Unverified at runtime. The help does not mention door reservation, the unregistered case, or that no recipient door is held when the check is skipped. |
| Exceptions | For unregistered and degraded recipients, no recipient door is checked or held (DF-017-F001). |
| Consistency | The handoff names Q-005 as this rule's product decision, and Q-005 is not linked to DF-017. The reservation and availability service is DF-007's (IL-08; DF-007 DS-060 to DS-063; DF-007-E005, DF-007-E006, DF-007-E023, DF-007-E025). Source-derived reading: partly consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-017-E007, DF-017-E009 |
| Rationale | The help partly describes the build. The rule's product decision (Q-005) lies outside the DF-017 links. The help does not cover the address and unregistered branches that Q-006 decides. |
| Findings | — |

### DR-179 · A registered recipient with a locker may receive at a locker or at a location. The latter path requests an address.

| Field | Value |
|---|---|
| Requirement | A registered recipient with a locker may receive at a locker or at a location. The latter path requests an address. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Sender; when Recipient lookup result / Recipient has a locker |
| Enforced at | Client: the locker or address choice is offered only for a registered recipient in the user flow, and the locker option needs locations. Server: HOME_ADDRESS needs a registered recipient re-resolved from the phone, an address of at least 5 characters and valid coordinates. |
| Implementation behaviour | Implemented as the rule states (DF-017-E004, DF-017-E007). The address route is fulfilled by the delivery person the sender chooses (help copy; DF-017-E009). |
| User-facing behaviour | Unverified at runtime. Implemented: *Deliver to locker* and *Deliver to address* in the Lockers step. |
| Exceptions | The vendor dispatch flow offers no address option. The create path has no service-area check on the address. |
| Consistency | Source-derived reading: consistent. The incoming push still says "delivered to your locker" (DF-017-F003). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-017-E004, DF-017-E007, DF-017-E009 |
| Rationale | Consistent in source. Who fulfils the address branch is Q-006 (the handoff asks this). Where the choice sits is CF-009. |
| Findings | DF-015-F003, DF-017-F003 |

### DR-180 · A registered recipient without a locker follows an address path.

| Field | Value |
|---|---|
| Requirement | A registered recipient without a locker follows an address path. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Sender; when Lookup finds a registered recipient without a locker |
| Enforced at | Client (address preset, locker option disabled) and server (address-route validation). Through the API, a locker route without locations is skipped rather than refused. |
| Implementation behaviour | Implemented: an empty location list presets the address route in the user flow (DF-017-E002, DF-017-E004, DF-017-E007). |
| User-facing behaviour | Unverified at runtime. The card still shows "Smart lockers · secure handoff" (DF-017-F004). |
| Exceptions | A transient failure loading locations makes a recipient with a locker look like one without (NS-6). |
| Consistency | Source-derived reading: consistent with the rule. The field order follows UI-141, not UI-262 (CF-024). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-017-E002, DF-017-E004, DF-017-E007 |
| Rationale | Consistent in source. The address path, its fulfilment (Q-006) and the field order (CF-024) are still open. |
| Findings | DF-017-F003, DF-017-F004 |

### DR-181 · An unregistered recipient is shown a stop message.

| Field | Value |
|---|---|
| Requirement | An unregistered recipient is shown a stop message. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Sender; when Lookup finds an unregistered recipient |
| Enforced at | Nowhere. The client continues, and the server treats the recipient as skipped. |
| Implementation behaviour | Implemented: an information banner "Not on 3lababee yet — you can still send." appears and Continue is enabled. The check is marked ready without a recipient; Create holds no recipient door; the courier is told to hand over in person (DF-017-E002, DF-017-E007, DF-017-E008). The search found no stop message (DF-017-E012). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | A degraded recipient check follows the same path (NS-10). |
| Consistency | The build follows DF-015, which leaves the unregistered case open (DR-121, Q-006). Basis of the mismatch: source-derived; build 19 equivalence unproven. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-017-E002, DF-017-E007, DF-017-E008, DF-017-E012 |
| Rationale | The rule is clear, but whether it applies depends on Q-006, which also asks which message and exit to use. Against the rule as designed, the build does not match. |
| Findings | DF-017-F001 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Senders can reach any phone number, which widens use. In the unregistered case, however, the build sends with no recipient locker and an in-person hand-over. Neither board describes that, and it carries custody and dispute risk. The DF-017 stop protects the locker proposition but loses those sends; the choice is commercial (Q-006). The lookup's data exposure is a trust and legal risk. | DF-017-E002, DF-017-E003, DF-017-E007, DF-017-E008 | DF-017-F001, DF-015-F001, Q-006 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | One wizard has two boards. The build follows DF-015, adds a Delivery person step and has no stop. It follows the UI-141 field order; UI-262 reverses it (CF-024). Neither board covers lookup failure, an unavailable recipient locker, a status change before Create, or cancellation. | DF-017-E001, DF-017-E004, DF-017-E005, DF-017-E012 | DF-017-F001, CF-009, CF-024, DF-017-R03 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The recipient's status is shown late. A registered recipient without a locker is presented with "Smart lockers · secure handoff", and the sender learns of the address route in step 3. Review shows terms, not the details the help says to review. Lookup errors all read as a wrong number. | DF-017-E002, DF-017-E006, DF-017-E009 | DF-017-F004, DF-017-F005, DF-017-R02 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | The server re-validates the destination and the lockers at Create, and the address route re-binds the account to the phone. Weaknesses: the resolver accepts non-phone identifiers and returns account data (DF-015-F001); the locker route trusts the client's account ID (DF-015-F003); a recipient change leaves the old check in place (DF-017-F002); Create has no idempotency key (NS-13, the DF-027-F004 pattern). State transitions are not serialised (SYS-F015). Every call is exposed to SYS-F001 and SYS-F002, and the orders table is outside the migrations (SYS-F003). | DF-017-E003, DF-017-E006, DF-017-E007 | DF-015-F001, DF-015-F003, DF-017-F002, SYS-F001, SYS-F002, SYS-F003, SYS-F015 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The CMS snapshot has no dispatch page (TRACEABILITY DF-017, cross-cutting; SYS-F004). For an unregistered dispatch, the order stores the sender's locker as its address, and delivery rests on the courier's confirmation with an optional photo. Support has little to resolve a dispute with. The lookup has no rate limit, so bulk lookups would not be throttled. | DF-017-E003, DF-017-E007, DF-017-E008 | DF-017-F001, SYS-F004 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One routing model inside the existing wizard: show the status at lookup, apply the Q-006 outcome for unregistered recipients, keep parcel before address, tie the check to the recipient, and end with a real review. | DF-017-E002, DF-017-E004, DF-017-E006, DF-017-E007, DF-017-E009 | DF-017-R01, DF-017-R02 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry, so runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-017, as DF-015). The flow is also blocked by Q-006. No dispatch screen was reached. |
| Entry point | Locker dashboard → *Schedule Send* → intro → *Start Now* → Receiver step (UI-129) |
| Evidence still needed | An approved non-production backend. A fictional sender with a locker subscription. Fictional recipients: registered with a locker, registered without one, and an unregistered number. A forced lookup failure and a forced recipient-check failure. English and Arabic. No locker, board or device-gateway contact, no live courier invitation and no SMS to real numbers. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-170 | Figma | Unverified: Figma unavailable (D06); nodes Design 5324:1106, 4768:880, 4770:880 and 5187:1142 kept | — | — | — | — |
| DS-170 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-170 | Flutter | [`onScheduleDispatch` locker_dashboard_screen.dart:419-428](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L419-L428) | `onScheduleDispatch` | 419-428 | *Schedule Send* opens the dispatch intro | DF-017-E001 |
| DS-170 | Flutter | [`DispatchIntroScreen` dispatch_intro_screen.dart:9-14](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_intro_screen.dart#L9-L14) | `DispatchIntroScreen` | 9-14 | Declared as a single call to action "into the 4-step wizard" | DF-017-E001 |
| DS-170 | Flutter | [`_start` dispatch_intro_screen.dart:36-43](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_intro_screen.dart#L36-L43) | `_start` | 36-43 | *Start Now* replaces the intro with the wizard | DF-017-E001 |
| DS-170 | Flutter | [`ScheduleOrderDispatchScreen` schedule_order_dispatch_screen.dart:31-44](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L31-L44) | `ScheduleOrderDispatchScreen` | 31-44 | "Wizard: phone → parcel → locker check → disclaimer → create"; the user flow applies when there is no provider ID | DF-017-E001 |
| DS-170 | Flutter | [`_stepKeys` schedule_order_dispatch_screen.dart:51-70](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L51-L70) | `_stepKeys` | 51-70 | Steps: phone, details, lockers, courier (user flow only), confirm | DF-017-E001 |
| DS-170 | Flutter | [`_canProceedFromPhone` schedule_order_dispatch_screen.dart:239-250](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L239-L250) | `_canProceedFromPhone` | 239-250 | National-format check; Continue needs a current lookup, not registration | DF-017-E002 |
| DS-170 | Flutter | [`_invalidatePhoneLookup` schedule_order_dispatch_screen.dart:264-282](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L264-L282) | `_invalidatePhoneLookup` | 264-282 | A number change clears the lookup fields, but not the check | DF-017-E002 |
| DS-170 | Flutter | [`_lookup` schedule_order_dispatch_screen.dart:327-400](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L327-L400) | `_lookup` | 327-400 | Lookup, route preset, banners and a catch-all error | DF-017-E002 |
| DS-170 | Flutter | [`_buildPhoneStep` schedule_order_dispatch_screen.dart:678-860](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L678-L860) | `_buildPhoneStep` | 678-860 | "Who receives this package?", Jordan default, *Search*, found card | DF-017-E002 |
| DS-170 | Flutter | [`_RecipientFoundCard` schedule_order_dispatch_screen.dart:2390-2500](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L2390-L2500) | `_RecipientFoundCard` | 2390-2500 | *Verified receiver*, the name and "Smart lockers · secure handoff" for every registered recipient | DF-017-E002 |
| DS-170 | API | [`dispatchUserLookupRecipient` alababee_api.dart:1105-1110](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1105-L1110) | `dispatchUserLookupRecipient` | 1105-1110 | `GET` lookup with the phone as a query parameter | DF-017-E002 |
| DS-170 | Backend | [`lookupRecipient` UserDispatchController.kt:41-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchController.kt#L41-L50) | `lookupRecipient` | 41-50 | Caller from the token; described as "Resolve the receiver's name by phone" | DF-017-E003 |
| DS-170 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | 401 without a non-guest principal | DF-017-E003 |
| DS-170 | Backend | [`lookup` DispatchRecipientLookup.kt:17-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchRecipientLookup.kt#L17-L50) | `lookup` | 17-50 | 8-character minimum; an active account returns name, stored phone and locations | DF-017-E003 |
| DS-170 | Backend | [`loadSubscriptionLocations` DispatchRecipientLookup.kt:79-93](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchRecipientLookup.kt#L79-L93) | `loadSubscriptionLocations` | 79-93 | Empty list on error | DF-017-E003 |
| DS-170 | Backend | [`findUserByIdentifier` GiftRecipientLookup.kt:28-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientLookup.kt#L28-L40) | `findUserByIdentifier` | 28-40 | Numeric user ID first, then e-mail or name, then phone candidates | DF-017-E003 |
| DS-170 | Backend | [`findByEmailOrName` UserRepository.kt:87-88](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/repo/UserRepository.kt#L87-L88) | `findByEmailOrName` | 87-88 | Exact e-mail or account-name match | DF-017-E003 |
| DS-170 | Backend | [`DispatchRecipientLookupResponse` VendorDispatchDto.kt:15-23](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/VendorDispatchDto.kt#L15-L23) | `DispatchRecipientLookupResponse` | 15-23 | Response: registered, user ID, name, phone, message, locations | DF-017-E003 |
| DS-170 | Backend | [`LockerLocationDto` LockerDto.kt:104-126](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/dto/LockerDto.kt#L104-L126) | `LockerLocationDto` | 104-126 | Each location carries an address and coordinates | DF-017-E003 |
| DS-170 | Backend | [`getUserAccessibleLocations` LockerService.kt:1092-1109](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L1092-L1109) | `getUserAccessibleLocations` | 1092-1109 | Owned and shared live subscriptions; end date checked | DF-017-E003 |
| DS-170 | Backend | [`lookupRecipient` VendorDispatchController.kt:31-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/VendorDispatchController.kt#L31-L40) | `lookupRecipient` | 31-40 | Vendor lookup: same resolver and response | DF-017-E003 |
| DS-170 | Census | `local/evidence/shared/SYS-E024-authorization-sweep.md` | — | — | Neither dispatch lookup is listed | DF-017-E003 |
| DS-171 | Figma | Unverified: Figma unavailable (D06); nodes Design 5324:1106, 4768:880 and 5187:1142 kept | — | — | — | — |
| DS-171 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-171 | Flutter | [`_showDispatchBanner` schedule_order_dispatch_screen.dart:380-383](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L380-L383) | `_showDispatchBanner` | 380-383 | Unregistered: an information banner, and the flow continues | DF-017-E002 |
| DS-171 | Translation | [`dispatch_not_registered_hint` en.json:980](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L980) | `dispatch_not_registered_hint` | 980 | "Not on 3lababee yet — you can still send." | DF-017-E002 |
| DS-171 | Flutter | [`_buildRecipientLockerLocationSection` schedule_order_dispatch_screen.dart:1790-1862](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1790-L1862) | `_buildRecipientLockerLocationSection` | 1790-1862 | "The receiver isn't on 3lababee, so there's no locker to choose." | DF-017-E004 |
| DS-171 | Backend | [`dispatchReady` DispatchLockerCheckSupport.kt:122-174](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L122-L174) | `dispatchReady` | 122-174 | Unregistered, no-location and degraded recipients are skipped; the sender locker alone makes the dispatch ready | DF-017-E007 |
| DS-171 | Backend | [`disclaimerParts` DispatchLockerCheckSupport.kt:182-195](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L182-L195) | `disclaimerParts` | 182-195 | The skip reason joins the disclaimer ("confirm they can collect from the chosen location") | DF-017-E007 |
| DS-171 | Backend | [`reserveRecipientLockerIfVerified` DispatchLockerCheckSupport.kt:458-494](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L458-L494) | `reserveRecipientLockerIfVerified` | 458-494 | No recipient door without a verified recipient; otherwise a two-hour INCOMING_DELIVERY hold | DF-017-E007 |
| DS-171 | Backend | [`displayName` UserDispatchService.kt:155-160](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L155-L160) | `displayName` | 155-160 | "Not on Alababee" unless the client sends a name | DF-017-E007 |
| DS-171 | Backend | [`deliveryAddress` UserDispatchService.kt:178-179](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L178-L179) | `deliveryAddress` | 178-179 | Locker route: the sender's locker address is stored | DF-017-E007 |
| DS-171 | Backend | [`doOpenDropoffLocker` DispatchCourierService.kt:645-676](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L645-L676) | `doOpenDropoffLocker` | 645-676 | No recipient door: "Hand the package over in person, then confirm delivery." | DF-017-E008 |
| DS-171 | Backend | [`doConfirmDelivery` DispatchCourierService.kt:678-707](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L678-L707) | `doConfirmDelivery` | 678-707 | Delivered on the courier's confirmation; the photo is optional | DF-017-E008 |
| DS-171 | Search | `local/evidence/traceability/TRC-G4-notes.md` (DF-017) | — | — | No stop message; three related strings, none of which stops the flow | DF-017-E012 |
| DS-172 | Figma | Unverified: Figma unavailable (D06); nodes Design 5324:1106 and 4770:880 kept | — | — | — | — |
| DS-172 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-172 | Flutter | [`_recipientDestination` schedule_order_dispatch_screen.dart:97-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L97-L98) | `_recipientDestination` | 97-98 | Default destination: locker | DF-017-E004 |
| DS-172 | Flutter | [`_usesRecipientAddress` schedule_order_dispatch_screen.dart:252-262](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L252-L262) | `_usesRecipientAddress` | 252-262 | Address route only for a registered recipient in the user flow | DF-017-E004 |
| DS-172 | Flutter | [`_loadLocations` schedule_order_dispatch_screen.dart:151-168](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L151-L168) | `_loadLocations` | 151-168 | Sender locations come from the accessible-locations endpoint; recipient sites come from the lookup | DF-017-E006 |
| DS-172 | Flutter | [`_buildLockerStep` schedule_order_dispatch_screen.dart:1468-1564](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1468-L1564) | `_buildLockerStep` | 1468-1564 | Sender location, recipient section, slot, size, *Check*, reasons | DF-017-E006 |
| DS-172 | Flutter | [`_buildRecipientLocationSection` schedule_order_dispatch_screen.dart:1612-1670](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1612-L1670) | `_buildRecipientLocationSection` | 1612-1670 | *Deliver to locker* or *Deliver to address*; locker disabled without locations; a change clears the check | DF-017-E004 |
| DS-172 | Flutter | [`_pickRecipientPoint` schedule_order_dispatch_screen.dart:1720-1729](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1720-L1729) | `_pickRecipientPoint` | 1720-1729 | Optional map pin | DF-017-E004 |
| DS-172 | Flutter | [`_buildRecipientAddressFields` schedule_order_dispatch_screen.dart:1731-1788](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1731-L1788) | `_buildRecipientAddressFields` | 1731-1788 | Address (5 characters or more), building, apartment, driver note; a hint that the courier can call | DF-017-E004 |
| DS-172 | Flutter | [`dispatchRecipientAddressValidationKey` dispatch_recipient_destination.dart:12-22](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/dispatch_recipient_destination.dart#L12-L22) | `dispatchRecipientAddressValidationKey` | 12-22 | Address refused for an unregistered recipient or when under 5 characters | DF-017-E004 |
| DS-172 | Flutter | [`_checkLockers` schedule_order_dispatch_screen.dart:402-481](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L402-L481) | `_checkLockers` | 402-481 | Check body: phone, account ID, sender location, recipient location (locker route), method, time, size | DF-017-E006 |
| DS-172 | API | [`dispatchUserCheckLockers` alababee_api.dart:1112-1116](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1112-L1116) | `dispatchUserCheckLockers` | 1112-1116 | `POST` check-lockers | DF-017-E006 |
| DS-172 | Backend | [`checkLockers` UserDispatchController.kt:52-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchController.kt#L52-L60) | `checkLockers` | 52-60 | Caller from the token | DF-017-E007 |
| DS-172 | Backend | [`checkLockers` UserDispatchService.kt:66-89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L66-L89) | `checkLockers` | 66-89 | Address route re-binds the account to the phone; locker route passes the client's account ID | DF-017-E007 |
| DS-172 | Backend | [`recipientHasLockerLocations` UserDispatchService.kt:95-100](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L95-L100) | `recipientHasLockerLocations` | 95-100 | Location presence for the locker route | DF-017-E007 |
| DS-172 | Backend | [`requireRegisteredRecipientForAddress` UserDispatchService.kt:313-321](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L313-L321) | `requireRegisteredRecipientForAddress` | 313-321 | "Never trust the client-supplied user id for an address delivery" | DF-017-E007 |
| DS-172 | Backend | [`resolve` DispatchRecipientDestinationRules.kt:21-57](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchRecipientDestinationRules.kt#L21-L57) | `resolve` | 21-57 | LOCKER returns with no checks; HOME_ADDRESS needs an account, an address of 5 or more characters and valid coordinates | DF-017-E007 |
| DS-172 | Backend | [`checkAvailability` QrOrderService.kt:322-360](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L322-L360) | `checkAvailability` | 322-360 | Availability checked for the named account's subscription at the location | DF-017-E007 |
| DS-172 | Backend | [`getUserAccessibleLocations` LockerController.kt:469-483](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L469-L483) | `getUserAccessibleLocations` | 469-483 | Sender locations by path user ID (SYS-E024 class B; SYS-F013) | DF-017-E003 |
| DS-173 | Figma | Unverified: Figma unavailable (D06); nodes Design 5324:1106, 4768:880 and 5187:1142 kept | — | — | — | — |
| DS-173 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-173 | Flutter | [`_recipientDestination` schedule_order_dispatch_screen.dart:363-369](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L363-L369) | `_recipientDestination` | 363-369 | Registered without locations: address preset in the user flow | DF-017-E002 |
| DS-173 | Flutter | [`_buildParcelStep` schedule_order_dispatch_screen.dart:1298-1356](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1298-L1356) | `_buildParcelStep` | 1298-1356 | Type ("Order Description"), size, title, optional description | DF-017-E005 |
| DS-173 | Flutter | [`_parcelTypeCodes` schedule_order_dispatch_screen.dart:862-902](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L862-L902) | `_parcelTypeCodes` | 862-902 | Five type codes; the description is composed with the type | DF-017-E005 |
| DS-173 | Translation | [`dispatch_parcel_type_label` en.json:992](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L992) | `dispatch_parcel_type_label` | 992 | "Order Description" | DF-017-E005 |
| DS-173 | Flutter | [`_canLeaveCurrentStep` schedule_order_dispatch_screen.dart:636-652](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L636-L652) | `_canLeaveCurrentStep` | 636-652 | Package needs a type and a title; Lockers needs a ready check and a sender door | DF-017-E006 |
| DS-173 | Flutter | [`DispatchRecipientMapPicker` dispatch_recipient_map_picker.dart:12-49](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_recipient_map_picker.dart#L12-L49) | `DispatchRecipientMapPicker` | 12-49 | Map centred on the sender's device location, fallback Amman | DF-017-E004 |
| DS-186 | Figma | Unverified: Figma unavailable (D06); node Design 5324:1106 kept | — | — | — | — |
| DS-186 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-186 | Flutter | [`_buildCourierStep` schedule_order_dispatch_screen.dart:1119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1119) | `_buildCourierStep` | 1119 | Optional Delivery person step | DF-017-E006 |
| DS-186 | Flutter | [`_buildAutoLockerAssignments` schedule_order_dispatch_screen.dart:1358-1400](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1358-L1400) | `_buildAutoLockerAssignments` | 1358-1400 | Assigned sender and recipient lockers, or the address, on the Lockers step | DF-017-E006 |
| DS-186 | Flutter | [`_buildReviewStep` schedule_order_dispatch_screen.dart:1566-1610](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L1566-L1610) | `_buildReviewStep` | 1566-1610 | Address card (address route only), disclaimer, "I understand — continue" | DF-017-E009 |
| DS-186 | Flutter | [`_create` schedule_order_dispatch_screen.dart:483-572](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L483-L572) | `_create` | 483-572 | Create body; snackbar on error; deposit screen on success | DF-017-E006 |
| DS-186 | Flutter | [`_invalidateLockerCheck` schedule_order_dispatch_screen.dart:904-910](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L904-L910) | `_invalidateLockerCheck` | 904-910 | Clears the check, the sender door and the accepted terms | DF-017-E006 |
| DS-186 | Flutter | [`onDialCodeChanged` schedule_order_dispatch_screen.dart:778-798](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart#L778-L798) | `onDialCodeChanged` | 778-798 | A dial-code change does not clear the check | DF-017-E002 |
| DS-186 | API | [`dispatchUserCreate` alababee_api.dart:1118-1122](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1118-L1122) | `dispatchUserCreate` | 1118-1122 | `POST` create | DF-017-E006 |
| DS-186 | Backend | [`create` UserDispatchController.kt:62-70](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchController.kt#L62-L70) | `create` | 62-70 | Caller from the token | DF-017-E007 |
| DS-186 | Backend | [`createDispatch` UserDispatchService.kt:102-153](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L102-L153) | `createDispatch` | 102-153 | Disclaimer, destination, courier, re-check, sender door, recipient hold | DF-017-E007 |
| DS-186 | Backend | [`requireCreateAllowed` DispatchLockerCheckSupport.kt:315-321](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L315-L321) | `requireCreateAllowed` | 315-321 | "Locker availability changed — run the check again before you send." | DF-017-E007 |
| DS-186 | Backend | [`mapReservationFailure` DispatchLockerCheckSupport.kt:333-353](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L333-L353) | `mapReservationFailure` | 333-353 | Door-hold failures mapped to 400 messages | DF-017-E007 |
| DS-186 | Backend | [`UserDispatchCreateRequest` UserDispatchDto.kt:27-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchDto.kt#L27-L60) | `UserDispatchCreateRequest` | 27-60 | Client-supplied account ID and display name; no idempotency key | DF-017-E007 |
| DS-186 | Backend | [`DISCLAIMER_TEXT` QrOrderService.kt:94-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L94-L104) | `DISCLAIMER_TEXT` | 94-104 | Generic locker terms included in the disclaimer | DF-017-E007 |
| DS-186 | Backend | [`notifyDispatchIncoming` UserDispatchService.kt:250-257](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L250-L257) | `notifyDispatchIncoming` | 250-257 | Push to the client's recipient account on any route | DF-017-E010 |
| DS-186 | Backend | [`notifyDispatchIncoming` AppPushNotificationService.kt:543-559](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L543-L559) | `notifyDispatchIncoming` | 543-559 | "It will be delivered to your locker." | DF-017-E010 |
| DS-186 | Backend | [`templateResolver` AppPushNotificationService.kt:1042-1051](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L1042-L1051) | `templateResolver` | 1042-1051 | A stored template may override the copy | DF-017-E010 |
| DS-186 | Backend | [`DISPATCH_INCOMING` AppPushEventType.kt:79](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L79) | `DISPATCH_INCOMING` | 79 | Event type | DF-017-E010 |
| DS-186 | Backend | [`recipientUserIdOf` DispatchCourierService.kt:1530-1538](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1530-L1538) | `recipientUserIdOf` | 1530-1538 | Later notices go to the account that owns the stored phone | DF-017-E008 |
| DS-186 | Backend | [`recipientPhone` OrdersEntity.kt:179-190](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L179-L190) | `recipientPhone` | 179-190 | Recipient phone, name, location, door and hold | DF-017-E011 |
| DS-186 | Backend | [`deliveryMethod` OrdersEntity.kt:117](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L117) | `deliveryMethod` | 117 | Delivery method | DF-017-E011 |
| DS-186 | DB | [`recipient_phone` V46__vendor_dispatch_orders.sql:2-4](../../local/source/3lababee-new/src/main/resources/db/migration/V46__vendor_dispatch_orders.sql#L2-L4) | `recipient_phone` | 2-4 | Recipient columns | DF-017-E011 |
| DS-186 | DB | [`recipient_locker_id` V56__dispatch_recipient_locker_hold.sql:2-6](../../local/source/3lababee-new/src/main/resources/db/migration/V56__dispatch_recipient_locker_hold.sql#L2-L6) | `recipient_locker_id` | 2-6 | Recipient hold columns | DF-017-E011 |
| DS-186 | DB | [`delivery_method` V96__delivery_flow_enhancement.sql:12](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L12) | `delivery_method` | 12 | Delivery method column | DF-017-E011 |
| DS-186 | Translation | [`feature_help_send` en.json:1213-1216](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1213-L1216) | `feature_help_send` | 1213-1216 | Help: steps, "The app checks which doors are free", "Review the details, accept the terms" | DF-017-E009 |
| DS-186 | Flutter | [`feature_help_send` feature_help_button.dart:40-58](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/feature_help_button.dart#L40-L58) | `feature_help_send` | 40-58 | Help topic `send` | DF-017-E009 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Unregistered recipient | DS-171 | Branch | Source-derived | Designed: stop message and Back | A banner says the sender can still send. The dispatch is created without a recipient door, and the courier is told to hand over in person. | Verified | DF-017-E002, DF-017-E007, DF-017-E008, DF-017-E012 | DF-017-F001 |
| NS-2 Registered recipient without a locker | DS-173 | Branch | Source-derived | Designed: address path | The address route is preset and the locker option is disabled. The server requires a registered recipient re-resolved from the phone. | Partially Collected | DF-017-E002, DF-017-E004, DF-017-E007 | — |
| NS-3 Address delivery to a registered recipient | DS-172, DS-173 | Notification | Source-derived | Designed: address delivery (DR-179, DR-180) | The recipient is pushed "It will be delivered to your locker." | Verified | DF-017-E007, DF-017-E010 | DF-017-F003 |
| NS-4 Lookup with a numeric user ID, an e-mail or an exact name | DS-170 | Permission | Source-derived | Implemented (declared in the code): "Resolve the receiver's name by phone" | The server resolves the account and returns its stored phone, its name, and its locker locations with coordinates. The app's phone-format check is not repeated on the server. | Verified | DF-017-E003 | DF-015-F001 |
| NS-5 Offline or timeout during lookup | DS-170 | Offline | Source-derived | Proposed: the sender is told the lookup could not run | "We could not find this number. Check the country code and number, then try again." | Verified | DF-017-E002 | DF-017-F005 |
| NS-6 Server fails to load the recipient's locations | DS-170, DS-173 | Failure | Source-derived | Proposed: a recipient with a locker is not misrouted | The lookup returns an empty list and the app presets the address route without telling the sender. | Partially Collected | DF-017-E002, DF-017-E003 | — |
| NS-7 Recipient changed after the locker check | DS-170, DS-186 | State | Source-derived | Implemented (declared in the code): a change of any recipient input clears the check | The check result, the sender door and the accepted terms are kept; Continue stays enabled. | Verified | DF-017-E002, DF-017-E006 | DF-017-F002 |
| NS-8 Recipient's subscription lapses, or account deactivated, between lookup and Create | DS-172, DS-186 | Concurrency | Source-derived | Proposed: the sender is told before sending | Create re-runs the check. A locker-route recipient who is no longer available gets "Locker availability changed — run the check again before you send." The address route re-runs the lookup and refuses an account that no longer matches. The app does not repeat the lookup. Whether the availability check refuses a deactivated account on the locker route was not traced. | Partially Collected | DF-017-E007 | — |
| NS-9 Recipient locker full at the slot | DS-172 | Capacity | Source-derived | Proposed: the sender sees why and can choose another time, size or the address | Reasons and suggested actions are shown, and Continue is disabled; the switch to the address is available. A door taken between check and Create returns a mapped 400, and the transaction rolls back (reservation service: DF-007). | Partially Collected | DF-017-E006, DF-017-E007 | — |
| NS-10 Recipient check fails internally (degraded) | DS-172 | Failure | Source-derived | Proposed: the sender can retry; no silent downgrade | Treated like an unregistered recipient: ready, no recipient door, and a disclaimer saying "confirm they can collect from the chosen location". | Verified | DF-017-E007 | DF-017-F001 |
| NS-11 Client sends a recipient account ID that does not own the phone | DS-172, DS-186 | Permission | Source-derived | Implemented (declared in the code): "Never trust the client-supplied user id for an address delivery" | On the locker route, the server checks only that the named account holds a subscription at the location. It then holds a door for that account and sends it the incoming notice. Later notices follow the phone's account. | Verified | DF-017-E007, DF-017-E008, DF-017-E010 | DF-015-F003 |
| NS-12 Sender leaves or cancels the wizard | All | Cancellation | Source-derived | Not designed | No order or reservation exists before Create, and leaving discards the entries. After Create, cancellation belongs to the order and DF-016 screens (not traced). | Partially Collected | DF-017-E006, DF-017-E007 | — |
| NS-13 Create times out and the sender taps again | DS-186 | Retry | Source-derived | Proposed (platform practice): one order per intent | With no idempotency key, a second request can create a second order and a second set of door holds (the DF-027-F004 pattern). | Partially Collected | DF-017-E006, DF-017-E007 | — |
| NS-14 Two senders reach the last free door at the same time | DS-172, DS-186 | Concurrency | Source-derived | Proposed: one sender wins; the other is told | Create re-checks inside the transaction and maps a reservation conflict to a 400. The reservation service is DF-007's (IL-08), and state transitions are not serialised (SYS-F015). | Partially Collected | DF-017-E007 | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-017-E001 | Source citation | Flutter | Mobile: `lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart:419-428`; `lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_intro_screen.dart:9-14, 36-43`; `lib/presentation/screens/vendor_flow/schedule_dispatch/schedule_order_dispatch_screen.dart:31-70`; `assets/translations/en.json:966-973, 1051-1055` | 2026-12-24 | Yes | Whole flow, DS-170, UI-141, CF-009 |
| DF-017-E002 | Source citation | Flutter, API | Mobile: `schedule_order_dispatch_screen.dart:239-282, 327-400, 678-860, 2390-2500`; `lib/data/api_services/alababee_api.dart:1105-1110`; `assets/translations/en.json:976-977, 980, 994-996, 1009, 1016, 1026`; `assets/translations/ar.json:980` | 2026-12-24 | Yes | DS-170, DS-171, DS-173, UI-129, UI-130, DR-127, DR-180, DR-181, AC-1, AC-3, DF-017-F001, DF-015-F001, DF-017-F002, DF-017-F004, DF-017-F005 |
| DF-017-E003 | Source citation and search | Backend | Backend: `main/order/dispatch/UserDispatchController.kt:41-50, 166-167`; `main/order/dispatch/UserDispatchService.kt:63-64`; `main/order/dispatch/DispatchRecipientLookup.kt:17-93`; `main/gifts/service/GiftRecipientLookup.kt:28-40`; `main/auth/repo/UserRepository.kt:87-88`; `main/auth/domain/AppUser.kt:16`; `main/order/dispatch/VendorDispatchDto.kt:15-23`; `main/locker/dto/LockerDto.kt:104-126`; `main/locker/service/LockerService.kt:1092-1109`; `main/config/CurrentUserIdArgumentResolver.kt:13-37`; `main/order/dispatch/VendorDispatchController.kt:31-40`; `main/shops/controller/other/LockerController.kt:469-483`; `main/notifications/firebase/FcmPushRoutes.kt:45` (shared membership described as the residents of one building's cabinet). Search: rate-limit terms across the backend matched only authentication, OTP and JWT classes, and nothing in `main/order/dispatch/`. Census: `local/evidence/shared/SYS-E024-authorization-sweep.md` lists neither dispatch lookup; it lists the accessible-locations endpoint as class B. | 2026-12-24 | Yes | DS-170, DR-127, DF-015-F001 |
| DF-017-E004 | Source citation | Flutter | Mobile: `schedule_order_dispatch_screen.dart:97-98, 252-262, 1612-1670, 1674-1729, 1731-1788, 1790-1862`; `lib/utils/dispatch_recipient_destination.dart:1-22`; `lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_recipient_map_picker.dart:12-49, 119`; `assets/translations/en.json:998-1005, 1008, 1013-1015, 1019`; `assets/translations/ar.json:1015, 1019` | 2026-12-24 | Yes | DS-170, DS-171, DS-172, DS-173, UI-130, UI-262, DR-179, DR-180, AC-2, AC-3, DF-017-F004 |
| DF-017-E005 | Source citation | Flutter | Mobile: `schedule_order_dispatch_screen.dart:862-902, 1298-1356`; `assets/translations/en.json:982-984, 992`; `assets/translations/ar.json:992` | 2026-12-24 | Yes | DS-172, DS-173, UI-141, UI-262, CF-009, CF-024 |
| DF-017-E006 | Source citation | Flutter, API | Mobile: `schedule_order_dispatch_screen.dart:151-168, 402-481, 483-572, 636-652, 904-910, 930-935, 1119, 1358-1400, 1468-1564`; `lib/data/api_services/alababee_api.dart:341-344, 1112-1122`; `assets/translations/en.json:878-881, 885, 962` | 2026-12-24 | Yes | DS-172, DS-173, DS-186, UI-141, DF-017-F002 |
| DF-017-E007 | Source citation | Backend | Backend: `main/order/dispatch/UserDispatchController.kt:52-70`; `main/order/dispatch/UserDispatchService.kt:66-100, 102-280, 313-321, 467-470`; `main/order/dispatch/DispatchRecipientDestinationRules.kt:21-57`; `main/order/dispatch/UserDispatchDto.kt:12-60`; `main/order/dispatch/DispatchLockerCheckSupport.kt:33-45, 103-249, 315-321, 333-353, 458-494`; `main/order/recieveOrder/service/QrOrderService.kt:94-104, 322-360` | 2026-12-24 | Yes | DS-171, DS-172, DS-173, DS-186, DR-127, DR-128, DR-179, DR-180, DR-181, DF-017-F001, DF-015-F003, DF-017-F002, DF-017-F003 |
| DF-017-E008 | Source citation | Backend | Backend: `main/order/dispatch/courier/DispatchCourierService.kt:645-676, 678-707, 1530-1538` | 2026-12-24 | Yes | DS-171, DR-181, DF-017-F001, DF-015-F003 |
| DF-017-E009 | Source citation | Flutter | Mobile: `schedule_order_dispatch_screen.dart:1566-1610`; `lib/presentation/widgets/feature_help_button.dart:40-58`; `assets/translations/en.json:876, 1213-1216` | 2026-12-24 | Yes | DS-186, UI-141, DR-128, DR-179, DF-017-F002 |
| DF-017-E010 | Source citation and search | Backend, DB | Backend: `main/notifications/AppPushNotificationService.kt:543-559, 1042-1051`; `main/notifications/AppPushEventType.kt:79`. Search: no file under `db/migration/` contains `DISPATCH_INCOMING`. | 2026-12-24 | Yes | DS-186, DR-179, DR-180, DF-015-F003, DF-017-F003 |
| DF-017-E011 | Source citation | Backend, DB | Backend: `main/order/domain/OrdersEntity.kt:117, 179-190, 325`. Resources: `db/migration/V46__vendor_dispatch_orders.sql:2-4`; `db/migration/V56__dispatch_recipient_locker_hold.sql:2-6`; `db/migration/V96__delivery_flow_enhancement.sql:12` | 2026-12-24 | Yes | DS-186 |
| DF-017-E012 | Source search | Flutter, Backend | A search for a DS-171 stop message. Layers: Flutter screens and translations, and the backend dispatch package. Entry points: the wizard's Receiver step and lookup handler, `en.json` and `ar.json`, `DispatchRecipientLookup.kt` and `DispatchLockerCheckSupport.kt`. Terms searched: "not registered", "unregistered", "registered", stop, back, العودة (English translation: "Back"), and the dispatch translation entries. Result: three related strings (`dispatch_not_registered_hint`, `dispatch_recipient_location_unregistered`, `dispatch_courier_not_registered`), none of which stops the flow. Recorded in `local/evidence/traceability/TRC-G4-notes.md` (DF-017); the three strings and the lookup handler were re-checked for this review. | 2026-12-24 | Yes | DS-171, UI-129, UI-141, DR-181, AC-1, DF-017-F001 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-006 | The whole flow (blocking decision: select the applicable dispatch board and field order). DS-170 to DS-173 at UI-141, UI-129, UI-130 and UI-262. DR-127; DR-179 (who fulfils the address branch); DR-180; DR-181 (which message and exit). | Every item except UI-129 at DS-170 stays *Notes only*. The build follows DF-015: there is no stop for an unregistered recipient, and the address branch is fulfilled by the delivery person the sender invites. | [Q-006](../QUESTIONS_AND_CONFLICTS.md#q-006) | Drafted |
| CF-009 | DS-170 to DS-186 at UI-141, UI-130 and UI-262: the four-step DF-015 wizard against the six-stage DF-017 board; where the destination choice sits; "Order Description" against "Parcel type"; what the review shows. | DS-172, DS-186 and their screens stay *Notes only*. The build has four steps plus an optional Delivery person step, with the destination choice in the Lockers step and a terms-only review. | [CF-009](../QUESTIONS_AND_CONFLICTS.md#cf-009) | Drafted |
| CF-024 | DS-173 (UI-141 against UI-262), DS-172 (address after parcel details), DR-180 | DS-173 and its screens stay *Notes only*. The build puts parcel details before the address (UI-141). | [CF-024](../QUESTIONS_AND_CONFLICTS.md#cf-024) | Drafted |

## 12. Findings

### DF-017-F001 · An unregistered recipient does not stop the flow, and the dispatch is created with no recipient destination

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-017 · DS-171 (consequences at DS-186 and in DF-016) · UI-141, UI-129 · DR-181, DR-127 |
| Affected actor | Sender; the unregistered recipient; the delivery person |
| Preconditions | A signed-in sender with an accessible locker location, and a recipient phone with no active account |
| Reproduction steps | Not reproducible at runtime: the wizard is behind sign-in (RTB-E014). Source path: *Schedule Send* → *Start Now* → an unregistered number → *Search* → Continue → Package → Lockers → *Check* → (optional Delivery person) → Review → accept → *Create order*. |
| Expected behaviour | Designed: "Recipient is not registered on the app" → message shown, flow stops, "العودة" (English translation: "Back") (DS-171, DR-181, AC-1). Intended (ticket objective): "Implement the selected recipient-routing design, including the stop message and the destination choice." Which design is selected is open (Q-006). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the banner "Not on 3lababee yet — you can still send." appears, and Continue is enabled (DF-017-E002). No stop message exists (DF-017-E012). The locker check skips the recipient and reports ready. The disclaimer asks the sender to confirm the recipient "can collect from the chosen location", though no location exists (DF-017-E007). Create holds only the sender door, names the recipient "Not on Alababee", stores the sender's locker address as the delivery address, and sends the recipient no notice (DF-017-E007). At drop-off, the courier cannot open a door: "No locker was reserved for the receiver. Hand the package over in person, then confirm delivery." Delivery is confirmed on the courier's word, with an optional photo (DF-017-E008). The same skip covers a degraded recipient check (NS-10). |
| Evidence IDs | DF-017-E002, DF-017-E007, DF-017-E008, DF-017-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The build follows the DF-015 board, which lets the sender continue; the DF-017 stop waits for Q-006. The locker check treats "unregistered" and "check failed" as one *skipped* state that allows sending. Neither board describes an in-person hand-over to an unregistered recipient. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The sender is told the send can proceed, but nothing records where or how the recipient will receive the parcel. The create path sends the recipient no notice; other channels were not traced. |
| Business impact | Rating basis: README 29.2 High (a). A whole recipient segment (every unregistered recipient) gets a result that the DF-017 board excludes, recoverable by cancellation or support. Parcels handed over outside lockers weaken the locker proposition and leave disputes without a door record. If Q-006 approves sending without a locker (option U-B), this finding reduces to the copy and hand-over gaps and should be re-rated Medium. |
| Operational impact | Support cannot tell from the order where the parcel should go, because the stored delivery address is the sender's locker. Disputes rest on the courier's confirmation and an optional photo. |
| Recommendation type | Requires Product Decision |
| Recommended correction | After Q-006: if the stop is confirmed, end the unregistered branch at the Receiver step with the stop message and Back, and have the server refuse a locker dispatch whose recipient has no verified locker. Separate a failed recipient check from "unregistered", and offer a retry instead of a silent skip. If sending without a locker is approved, add the approved recipient channel (invitation or hand-over code) and correct the disclaimer and the stored address. |
| Alternatives | Keep the build and correct only the copy. This is the smallest change, but it leaves the hand-over undefined. |
| Acceptance criteria | With an unregistered number, the wizard shows the approved outcome (stop and Back, or the approved alternative), and the server refuses a dispatch that the outcome does not allow. A failed recipient check offers a retry and does not mark the dispatch ready. |
| Retest requirements | Non-production backend; a fictional sender with a locker subscription; a fictional unregistered number; a forced recipient-check failure. No locker, board or gateway contact. |
| Shared reference | None |
| Status | Draft |

### DF-017-F002 · Changing the recipient after the locker check keeps the old check result, sender door and accepted terms

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-017 · DS-170, DS-172, DS-186 · UI-129, UI-141 · DR-127 |
| Affected actor | Sender |
| Preconditions | A completed, ready check for recipient A |
| Reproduction steps | Not reproducible at runtime (RTB-E014). Source path: complete the Lockers check and accept the terms. Go back to Receiver, enter recipient B and search. Continue to Lockers and on to Review without pressing *Check*. |
| Expected behaviour | Implemented (declared in the code): any change of size, sender location, recipient location or address clears the check, the selected sender door and the accepted terms. Proposed (platform practice): a recipient change does the same. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the phone and dial-code handlers clear the lookup fields but not the check, the selected sender door or the accepted terms. The new lookup sets the recipient location directly, without calling the handler that clears the check. The Lockers gate tests only the stored check (DF-017-E002, DF-017-E006). The Review step then shows recipient A's disclaimer, already ticked (DF-017-E009). The server re-runs the check at Create, so a recipient B whose locker is unavailable is refused. An unregistered or degraded recipient B passes as skipped (DF-017-E007). |
| Evidence IDs | DF-017-E002, DF-017-E006, DF-017-E007, DF-017-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The check invalidation is wired to the Lockers-step inputs only. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The sender accepts terms, and sees assigned lockers, that belong to the previous recipient. |
| Business impact | Rating basis: README 29.2 Medium. This is a secondary path, and the server re-check prevents a wrong door hold. |
| Operational impact | Disputes over which terms were accepted. |
| Recommendation type | Correct |
| Recommended correction | Call the check invalidation from the phone and dial-code handlers and after every lookup. |
| Alternatives | Bind the check result to the recipient phone, and refuse to show a stale result. |
| Acceptance criteria | After a recipient change, the Lockers step requires a new check and the terms are unticked. |
| Retest requirements | A widget test; then on the non-production backend with two fictional recipients. |
| Shared reference | None |
| Status | Draft |

### DF-017-F003 · The incoming-package push promises locker delivery on the address route

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-017 · DS-172, DS-173, DS-186 · UI-141 · DR-179, DR-180 |
| Affected actor | Registered recipient |
| Preconditions | An address-route dispatch to a registered recipient, with dispatch pushes enabled |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Source path: create an address-route dispatch. |
| Expected behaviour | Designed: the recipient-location path requests an address (DR-179), and a recipient without a locker follows an address path (DR-180). Proposed: the notice names the route that was chosen. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: Create pushes DISPATCH_INCOMING to any `recipientUserId`, whatever the delivery method (DF-017-E007). The body reads "… is sending you a package. It will be delivered to your locker." (DF-017-E010). A stored template may override the copy. No migration seeds one, and the database contents were not read (DF-017-E010). |
| Evidence IDs | DF-017-E007, DF-017-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The notice predates the address route and is not given the delivery method. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A recipient without a locker is told the parcel will arrive at a locker they do not have. A recipient with a locker may wait at the locker for an address delivery. |
| Business impact | Rating basis: README 29.2 Medium. A branch behaves wrongly, and the courier's call is the workaround. |
| Operational impact | Calls from recipients looking for a parcel in the wrong place. |
| Recommendation type | Correct |
| Recommended correction | Pass the delivery method to the notice, use copy specific to each route in English and Arabic, and seed the templates. |
| Alternatives | Neutral copy that names no destination. |
| Acceptance criteria | An address-route dispatch produces a notice that names address delivery; a locker-route dispatch produces one that names the locker. |
| Retest requirements | Non-production backend with pushes enabled, and a fictional recipient device. |
| Shared reference | None |
| Status | Draft |

### DF-017-F004 · The verified-receiver card shows "Smart lockers · secure handoff" for every registered recipient

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-017 · DS-170, DS-173 · UI-130, UI-129 · DR-127, DR-180 |
| Affected actor | Sender |
| Preconditions | A lookup of a registered recipient without a locker |
| Reproduction steps | Not reproducible at runtime (RTB-E014). Source path: look up a registered recipient whose response has no locations. |
| Expected behaviour | Designed: the board separates "Recipient has a smart locker" (DS-172) from "Recipient does not have a smart locker" (DS-173). UI-130 shows the smart-locker subtitle for a registered recipient with lockers. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the card always shows *Verified receiver*, the name and "Smart lockers · secure handoff", whatever locations are returned (DF-017-E002). The no-locker status appears only as a disabled option in the Lockers step (DF-017-E004). |
| Evidence IDs | DF-017-E002, DF-017-E004 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The card was built for the with-locker state only. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The sender is told the recipient uses smart lockers, then finds the address route two steps later. |
| Business impact | Rating basis: README 29.2 Low. This is a copy issue, and the flow completes. |
| Operational impact | None expected |
| Recommendation type | Correct |
| Recommended correction | Show the recipient's locker status on the card: for example, "Has a smart locker", or "No smart locker: delivery to an address". |
| Alternatives | Hide the subtitle when no locations are returned. |
| Acceptance criteria | A lookup of a registered recipient without locations shows the no-locker status on the card. |
| Retest requirements | A widget test with both lookup responses; then runtime. |
| Shared reference | None |
| Status | Draft |

### DF-017-F005 · Any lookup failure is reported as "We could not find this number"

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-017 · DS-170 · UI-129 · — |
| Affected actor | Sender |
| Preconditions | The lookup fails for a reason other than the number: offline, timeout, server error, or rejected input |
| Reproduction steps | Not reproducible at runtime (RTB-E014). Source path: run *Search* while the device is offline or the server fails. |
| Expected behaviour | No error state is designed. Proposed (platform practice): the message tells a connection or server problem (retry) apart from an invalid number. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the lookup's catch-all handler clears the result and shows "We could not find this number. Check the country code and number, then try again." for every exception (DF-017-E002). An unregistered result is not an error, so the message never means "not registered". |
| Evidence IDs | DF-017-E002 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | One catch-all handler serves every failure. *Not Applicable*: no designed behaviour exists for a lookup failure. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | An offline sender is told the number is wrong and may retype a correct number. |
| Business impact | Rating basis: README 29.2 Low. |
| Operational impact | Support contacts about numbers "not found" |
| Recommendation type | Clarify |
| Recommended correction | Add a lookup-failure state to the selected board (DF-017-R03). Map connection errors and timeouts to a retry message and a 400 to the server's message. Reuse the error mapper the check and create steps already use. |
| Alternatives | Show a single neutral "Could not search right now; try again" for every non-400 failure. |
| Acceptance criteria | An offline lookup shows a connection message with a retry; a server error shows a temporary-problem message. |
| Retest requirements | A widget test with mocked failures; then runtime once a non-production backend exists. |
| Shared reference | None. Related patterns: DF-026-F005, DF-024-F008. |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-017-R01 | F. Improvement | Requires Product Decision | One routing model inside the existing wizard. Show the recipient's status at lookup, apply the Q-006 outcome for unregistered recipients, keep parcel before address, and tie the locker check to the recipient. | Addresses DF-017-F001, DF-017-F002 and DF-017-F004 and the board conflict (DF-017-E001, DF-017-E002, DF-017-E004, DF-017-E007, DF-017-E012) | Yes: Q-006, CF-009, CF-024 |
| DF-017-R02 | C. UI/UX | Clarify | A review summary before *Create order*: the parcel, the recipient and status, the destination, the sender locker and time, the delivery person, then the terms | DS-186 and the help copy ask the sender to review the details, but the build shows terms only (DF-017-E006, DF-017-E009) | Yes: CF-009 |
| DF-017-R03 | B. Product | Clarify | Add the missing states to the selected board: lookup failure; recipient locker unavailable, with the address option; status changed before Create; cancellation before and after Create | No board state covers them, and the build handles them ad hoc (DF-017-E002, DF-017-E006, DF-017-E007) | Yes: Q-006 |

### DF-017-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the four-step DF-015 wizard with an optional Delivery person step. The recipient's status is not shown at lookup. An unregistered recipient continues without a recipient locker. The destination choice and the address sit in the Lockers step after parcel details. A recipient change keeps the old check. |
| Intended behaviour | Designed (DF-017 board): lookup branches into a registered recipient with a locker (choose locker or location), one without a locker (address path) and an unregistered recipient (stop and Back). Then the eligible branches go to review and send. The ticket objective is to implement the selected design (Q-006). |
| Identified problem | Two boards describe one wizard. The build follows neither in full, and the unregistered case produces a dispatch with no destination. |
| Supporting evidence (IDs) | DF-017-E001, DF-017-E002, DF-017-E004, DF-017-E006, DF-017-E007, DF-017-E012 |
| Root cause | See DF-017-F001, DF-017-F002 and DF-017-F004 |
| User impact | The sender learns the route at lookup, is never sent down a path that has no destination, and reviews what will be sent. |
| Business impact | Hypothesis: fewer disputed or undeliverable sends and fewer support contacts. Not measured. |
| Operational impact | Every dispatch has a defined recipient destination, so support can resolve issues from the order. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the Receiver step shows one of three statuses after the lookup: has a smart locker, no smart locker (address delivery), or not registered. The unregistered status follows the Q-006 outcome (stop and Back, or the approved alternative). Package details come next, then the Lockers step with the destination (locker or address, as the status allows), the time and the sender locker. A recipient change clears the check. Review summarises everything before the terms and *Create order*. The server enforces the same routing. |
| Alternatives, with advantages and disadvantages | (a) Six-stage rebuild to the DF-017 order (destination first): matches the board, but moves the choice away from the locker check it depends on, and costs more. (b) Status at lookup only: the smallest change, but the unregistered branch stays undefined. (c) The To-Be above: a moderate client change and one server rule, consistent with the built contract. |
| Dependencies and implementation considerations | Q-006 (unregistered branch; address fulfilment), CF-009 (step model and labels), CF-024 (field order). DF-015-F001 (lookup response) changes what the Receiver step can show. Translations. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer dispatches without a recipient destination and fewer creates refused at the server re-check. Measure dispatches with no recipient hold, and create refusals, before and after the change. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-017-F001, DF-017-F002 and DF-017-F004, plus a review summary that shows every chosen value |
| Decision needed from | Mahmoud Hamam (engineering) · the authorized company decision-maker (board selection and unregistered branch, Q-006; CF-009; CF-024) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Receiver: lookup, same card for any registered recipient"] --> a2["Package"]
    a1 -- "unregistered: banner, continue" --> a2
    a2 --> a3["Lockers: destination, address, time, sender locker, Check"]
    a3 --> a4["Delivery person (optional)"]
    a4 --> a5["Review: terms only"]
    a5 --> a6["Create: no recipient door for unregistered"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Receiver: lookup shows locker, no locker or not registered"] -- "not registered" --> b0["Q-006 outcome: stop and Back, or approved alternative"]
    b1 --> b2["Package"]
    b2 --> b3["Lockers: destination allowed by status, time, sender locker, Check bound to recipient"]
    b3 --> b4["Delivery person"]
    b4 --> b5["Review: summary, then terms"]
    b5 --> b6["Create: server enforces the same routing"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-017 (whole flow) | Notes only | Confirmed Mismatch | Verified | DF-017-E001, DF-017-E002, DF-017-E007, DF-017-E012 | Q-006: select the applicable dispatch board and field order before assigning the revised wizard for implementation. The source builds the DF-015 four-step wizard (Receiver, Package, Lockers, Review, plus an optional Delivery person step), with parcel details before the address and the destination choice in the Lockers step. An unregistered recipient does not stop; the send continues without a recipient locker. Not observed in build 19 (sign-in boundary). |
| `DF-017/DS-170` | Approve | Unverified | Partially Collected | DF-017-E001, DF-017-E002, DF-017-E003, DF-017-E004 | Lookup by phone and three outcomes exist in the source. What each status shows is open under Q-006. The server also resolves accounts by ID, e-mail or name and returns the account's phone and locker locations; this needs correcting. |
| `DF-017/DS-170/UI-141` | Notes only | Unverified | Partially Collected | DF-017-E001 | Reference board for the six-stage journey. The source builds the four-step DF-015 wizard instead. Board selection is Q-006. |
| `DF-017/DS-170/UI-129` | Approve | Unverified | Partially Collected | DF-017-E002 | Phone entry with a country code and Look up is clear, and both boards share it. Not observed in build 19. |
| `DF-017/DS-170/UI-130` | Approve | Unverified | Partially Collected | DF-017-E002 | In the source, the verified card appears for every registered recipient, with the smart-locker subtitle even without a locker. What the lookup shows is open under Q-006. |
| `DF-017/DS-170/UI-262` | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E005 | Board for the no-locker branch. Its field order conflicts with UI-141 (CF-024). |
| `DF-017/DS-171` | Notes only | Confirmed Mismatch | Verified | DF-017-E002, DF-017-E004, DF-017-E007, DF-017-E008, DF-017-E012 | In the source, an unregistered recipient does not stop: a banner says the sender can still send, and the dispatch is created without a recipient locker. Whether the stop applies is Q-006. |
| `DF-017/DS-171/UI-141` | Notes only | Confirmed Mismatch | Verified | DF-017-E002, DF-017-E007, DF-017-E012 | The board's unregistered branch (stop message and Back) is not built. |
| `DF-017/DS-171/UI-129` | Notes only | Confirmed Mismatch | Verified | DF-017-E002, DF-017-E012 | After an unregistered lookup, the phone step shows an information banner and enables Continue. There is no stop message and no Back. |
| `DF-017/DS-171/UI-262` | Notes only | Unverified | Partially Collected | DF-017-E002, DF-017-E012 | The node's title shows the no-locker branch. Its content for the unregistered case is unknown (Figma unavailable). |
| `DF-017/DS-172` | Notes only | Unverified | Partially Collected | DF-017-E002, DF-017-E004, DF-017-E005, DF-017-E006, DF-017-E007 | For a registered recipient with a locker, the source offers locker or address delivery inside the Lockers step, after parcel details. Placement is CF-009; who fulfils the address branch is Q-006. |
| `DF-017/DS-172/UI-141` | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E006 | Both destinations are built, but the choice is not the first step. CF-009. |
| `DF-017/DS-172/UI-130` | Approve | Unverified | Partially Collected | DF-017-E002, DF-017-E004 | In the source, Continue from the verified card leads to Package; the destination choice comes in the Lockers step. |
| `DF-017/DS-173` | Notes only | Unverified | Partially Collected | DF-017-E002, DF-017-E004, DF-017-E005, DF-017-E006, DF-017-E007 | In the source, a registered recipient without a locker gets the address route, after parcel details (the UI-141 order). Field order is CF-024. |
| `DF-017/DS-173/UI-141` | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E005 | The source follows this board's order: parcel, then address. The map pin is optional. |
| `DF-017/DS-173/UI-129` | Notes only | Unverified | Partially Collected | DF-017-E002, DF-017-E004 | The lookup shows the same verified card as for a recipient with a locker. The no-locker status appears only in the Lockers step. |
| `DF-017/DS-173/UI-262` | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E005 | The source does not follow this order (address, then parcel). CF-024. |
| `DF-017/DS-186` | Approve | Unverified | Partially Collected | DF-017-E006, DF-017-E007, DF-017-E009, DF-017-E010, DF-017-E011 | Confirm and send exist. The review shows the terms (and the address), not a summary of parcel, recipient and timing. An optional Delivery person step precedes it. CF-009. |
| `DF-017/DS-186/UI-141` | Notes only | Unverified | Partially Collected | DF-017-E006, DF-017-E009 | The board's review of parcel, recipient and timing is not built as a summary. The source shows the terms and a checkbox. |
| `DF-017/DR-127` | Approve | Unverified | Partially Collected | DF-017-E002, DF-017-E003, DF-017-E007 | The lookup branches on registration and locker locations in the source. What each branch leads to is Q-006. |
| `DF-017/DR-128` | Notes only | Unverified | Partially Collected | DF-017-E007, DF-017-E009 | The help says the app checks free doors. It does not mention reservation, the unregistered case or skipped recipient checks. The rule's decision (Q-005) is not linked to this flow. |
| `DF-017/DR-179` | Notes only | Unverified | Partially Collected | DF-017-E004, DF-017-E007, DF-017-E009 | Locker or address for a recipient with a locker is built, and the address path asks for an address. Who fulfils the address branch is Q-006. |
| `DF-017/DR-180` | Notes only | Unverified | Partially Collected | DF-017-E002, DF-017-E004, DF-017-E007 | A recipient without a locker gets the address path in the source. Field order is CF-024. |
| `DF-017/DR-181` | Notes only | Confirmed Mismatch | Verified | DF-017-E002, DF-017-E007, DF-017-E008, DF-017-E012 | No stop message exists in the source; an unregistered recipient continues. Which message and exit apply, and whether the stop applies at all, is Q-006. |

## 15. Remaining limitations

- No DF-017 screen was reached in build 19. The app has no guest entry, and the emulator has no backend or test account, so runtime stopped at sign-in (RTB-E014). Every assessment is source-derived and stays *Unverified*, except the *Confirmed Mismatch* items, which rest on exact source citations.
- Figma is unavailable (D06). UI-141, UI-262, UI-129 and UI-130 are known only from handoff titles and descriptions. No visual equivalence is claimed, and UI-262's content for the unregistered case is unknown.
- The source declares build 16, and equivalence with build 19 is not assumed (D07). No build 19 package inspection was made for this flow.
- Push settings and any stored DISPATCH_INCOMING template live in configuration and the database, which were not read. The push copy could be overridden there.
- The courier and recipient legs after Create (DF-016) were not traced: who collects from a recipient door, whether an unregistered recipient is told by SMS, and how cancellation after Create works.
- Races (NS-13, NS-14) and the subscription-lapse case (NS-8) were assessed statically only.
- The CMS snapshot dates from April 2026 (D08). The CMS in use today may differ.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 24 of 24 flow items and 3 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-017 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:51.124Z) |
| Native submission status | Submitted in the explorer and exported natively; 27 records in the flow export |
| Expected scoped decision items | 24 |
| Submitted scoped decision items | 24 |
| Approved count | 6 |
| Rejected count | 0 |
| Notes-only count | 18 |
| Linked questions answered | 1 (Q-006) |
| Linked conflicts answered | 2 (CF-009, CF-024) |
| Missing review items | 0 |
| Pending management decisions | CF-009, CF-024, Q-006 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `2d6d29b873dfd4474f9cab525deacd499c7b338710c27b33b43f0a7bceba8984`) |

### Submission summary

- **Overall engineering assessment.** DF-017 redraws the locker-to-locker send as a six-stage board that branches on the recipient's status: an unregistered recipient stops with a message, a registered recipient with a locker chooses a locker or an address, and one without a locker follows an address path, all ending in a review and send. The build 16 source implements the DF-015 wizard instead (Receiver, Package, Lockers, an optional Delivery person step and Review), with the destination choice inside the Lockers step and no stop for an unregistered recipient. The components that do not depend on the open decisions are approved: phone entry and lookup, the lookup's branching rule, the verified-recipient card and the final review and send step.
- **Main strengths.** the phone lookup, the three lookup outcomes and both destination routes exist in the source, and the address route follows the parcel-first order of the main board.
- **Main concerns.** an unregistered recipient does not stop, and the dispatch is created with no recipient destination (DF-017-F001); changing the recipient keeps the old locker check, sender door and accepted terms (DF-017-F002); the incoming notice promises locker delivery on the address route (DF-017-F003); the verified card shows the smart-locker subtitle to every registered recipient (DF-017-F004); every lookup failure reads as an unknown number (DF-017-F005). The shared lookup also exposes account data (DF-015-F001, SYS-F016).
- **Remaining implementation risks.** no DF-017 screen was observed in build 19 (sign-in boundary), build 19 equivalence is unproven, and the review step shows only the terms rather than a summary.
- **Remaining business decisions.** Q-006 governs the whole flow: whether an unregistered recipient stops, continues or is invited, who fulfils the address branch and the fallback when a locker is unavailable. CF-009 decides four or six steps, where the destination choice sits and what the review summarizes; CF-024 decides whether the address comes before or after the parcel details.
- **Recommended improvements.** keep the flow at Notes only until Q-006, CF-009 and CF-024 are decided. Correct DF-015-F001 and DF-017-F002 whatever the outcome, then assign the selected board for implementation and retest with fictional accounts on a non-production backend.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 5 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-017/DS-170` | Notes only | Approve | Phone entry and lookup are shared by both boards and do not depend on Q-006, which governs the outcomes after the lookup; the over-disclosure is an implementation defect, not a design problem. |
| `DF-017/DS-170/UI-130` | Notes only | Approve | The card is the designed confirmation for the with-locker branch and is approved in DF-015; showing it to recipients without a locker is an implementation defect (DF-017-F004). |
| `DF-017/DS-172/UI-130` | Notes only | Approve | The card and its Continue action are clear on both boards; the placement of the next step is a CF-009 sequencing question that does not change the card. |
| `DF-017/DS-186` | Notes only | Approve | A review and explicit confirmation before sending are part of every option under CF-009; the missing summary is an implementation gap rather than a reason to withhold a verdict. |
| `DF-017/DR-127` | Notes only | Approve | The rule defines only the branching, which is clear and implemented; the outcome of each branch is carried by DR-179 to DR-181 under Q-006. |
