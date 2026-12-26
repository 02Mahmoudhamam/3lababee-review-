# DF-002 · Dry-clean subscription request: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Intended (ticket): a customer subscribes to dry cleaning through smart lockers. The customer chooses a package, a one-time or weekly plan, drop-off and pick-up lockers and times. The vendor approves the request, and the customer pays by bank transfer and uploads proof. Each cycle then runs drop-off, cleaning and return to the pick-up locker. |
| Main users | Customers (primary). Vendors approve requests, review transfer proofs, and collect and return clothes (DF-006). A vendor may hand a cycle leg to one of its captains. |
| Current implementation | The Flutter services flow has these screens: hub, how-it-works, package list, package detail, a three-step setup, review, confirmation dialog and waiting screen. A subscription detail screen shows the payment layout and the cycle list. Behind it is a Kotlin subscription-services module. It provides server validation and quote, and submission with an idempotency key. Vendor acceptance creates the cycles and holds a locker compartment for both legs. The vendor reviews the transfer proof, and scheduled jobs handle expiry and activation. The vendor or a captain moves each cycle forward, and the customer opens the door for the final collection. Push notices go through an outbox dispatcher. The CMS has no page for any of this. |
| Main observations | Source-derived only; nothing was observed in build 19. The request, approval and payment path is implemented, with owner checks, row locks, version columns and an idempotency key. Defects found: the customer has no in-app way to open the drop-off compartment (DF-002-F001). The return compartment expires 48 hours after the return window, with no notice to the customer (DF-002-F002). The vendor can record collection and return without a door event (DF-002-F003). Weekly and one-time plans accept several drop-off days (DF-002-F004). Item allowances and extra items are not built (DF-002-F005). Acceptance rebuilds the schedule without the customer's conflict fixes and re-reads the turnaround (cited as DF-001-F002). A proof awaiting review does not stop the payment clock (cited as DF-001-F001). A late activation moves overdue cycles onto later weeks and keeps their old holds (DF-002-F006). Two of the four designed notices are not sent (DF-002-F007). The review omits the chosen collection window (DF-002-F008). Q-010 (who sets the return time): the vendor sets the turnaround and the return windows, the customer picks a window, and the server computes the date. |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). There is no approved backend, no test account and no locker hardware. Figma is unavailable (D06). The source declares build 16; equivalence with APK build 19 is not assumed (D07). Configuration files were not opened, so values such as the 48-hour grace and the approval and payment windows are code defaults. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 26 Approve, 0 Reject, 52 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for most items, where the source reading is consistent or partly consistent. Twelve items are *Confirmed Mismatch* or *Missing* on exact source evidence: the drop-off step, the weekly-day rules and setup screen, the policy overlay, item allowances and notices. Design: 21 items are approved. 57 items are *Notes only*, pending Q-010, Q-009, Q-003, CF-001, CF-004 and CF-021 and the related Q-005, Q-006, Q-015 and Q-016. Eight findings: four High, three Medium, one Low. Two further problems have the same code and root cause as DF-001 findings and are cited as DF-001-F001 and DF-001-F002, not counted again. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 12/12 · screen-at-step items 43/43 · rules 23/23 · acceptance criteria 3/3 · linked Q 3 · linked CF 3 · findings 8 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-002 · Dry-clean subscription request |
| Domain | Scheduled services |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-002 · `local/workbooks/DF-002.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-002) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Dry-clean subscription request. |
| Business area | Scheduled services |
| Actors | Primary: Customer · others: Vendor |
| Trigger | Choose Dry Cleaning in Scheduled Services. |
| Preconditions | A cleaning package and drop-off/pickup lockers are available for selection. |
| Inputs | Implemented: the customer supplies these inputs. Service type and package. Add-ons. Special instructions (up to 500 characters). Drop-off locker location and pick-up locker location. Mode (*One-Time Service* or *Weekly Subscription*) and duration plan. Start date and drop-off weekdays. A drop-off window, and a collection window when the package defines return windows. Conflict fixes (skip or move a cycle) and a duplicate acknowledgement. After approval, an image of the transfer receipt. The app adds an idempotency key per wizard session (DF-002-E004 to DF-002-E008, DF-002-E012). |
| Outputs | Implemented: submission creates a request with a server-computed quote and an approval deadline. On acceptance the server creates cycles with a compartment hold for each drop-off and return leg, plus a payment deadline. After proof verification the subscription is active. For each cycle there are status changes, push notices, and a customer door opening for collection (DF-002-E008, DF-002-E010, DF-002-E013, DF-002-E017). |
| Completion condition | The customer sees proof instructions after approval. Help describes drop-off, processing and collection at the pickup locker. |
| Upstream dependencies | DF-005 (linking steps DS-046, DS-017) |
| Downstream handoffs | DF-003 (linking steps DS-024, DS-025); DF-006 (linking steps DS-022, DS-024, DS-050, DS-053) |
| Blocking decision | Branch · Q-010 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-018 shows duration for a weekly subscription. | Source-derived: the duration chips are built only in weekly mode, and one-time hides them (DF-002-E004). Runtime check still needed: a signed-in test customer on a non-production backend, a dry-clean package offering ONE_TIME and weekly plans, English and Arabic. | Partially Collected | DF-002-E004 |
| AC-2 | DS-020 presents the chosen drop-off and pickup details for review. | Source-derived: the review lists drop-off days, drop-off window, drop-off and pick-up locations and the estimated return in hours. It omits the chosen collection window (DF-002-F008). Runtime check of the review in both languages still needed. | Partially Collected | DF-002-E007 |
| AC-3 | DS-023 shows payment instructions after approval. DS-185 describes collection after the arrival notice. | Source-derived: the acceptance push opens the subscription detail. While payment is required, it shows the bank details, the amount, the exact-amount warning, the deadline and the upload box (DF-002-E011). The *Clothes ready* push and the cycle *Unlock* action cover collection (DF-002-E017). Collection depends on DF-002-F002 and DF-002-F003. Runtime check with a test vendor and a locker simulator still needed. | Partially Collected | DF-002-E011, DF-002-E017 |

### Current journey (As-Is)

Implemented (source, build 16); not observed in build 19.

```mermaid
flowchart TD
  A["Home: Services tile"] --> B["Services hub: Dry Cleaning card"]
  B -->|Learn more| C["How it works: four steps"]
  C -->|Continue| D["Dry-clean packages: category chips, trust footer"]
  B -->|Tap card| D
  D --> E["Package detail: included items, add-ons, notes"]
  E --> F["Setup 1: drop-off and pick-up locker, One-Time or Weekly, duration"]
  F --> G["Setup 2: start date, drop-off days (several allowed), drop-off window, collection window"]
  G --> H["Review: server validation, conflicts, quote"]
  H -->|"Submit, dialog with a fixed policy sentence"| I["PENDING_VENDOR_APPROVAL: waiting screen"]
  I -->|"Vendor rejects, or approval deadline passes"| X1["REJECTED or EXPIRED"]
  I -->|"Vendor accepts: schedule rebuilt, compartments held"| J["PAYMENT_REQUIRED: bank details, exact amount, upload"]
  J -->|Receipt image uploaded| K["PAYMENT_VERIFICATION"]
  K -->|Vendor asks for a new proof| K
  K -->|Vendor confirms| L["PAYMENT_CONFIRMED, then ACTIVE"]
  J -->|Deadline passes| X2["EXPIRED"]
  K -->|"Deadline passes, even with a proof pending"| X2
  L --> M["Cycle SCHEDULED: no customer drop-off action in the app"]
  M -->|"Vendor marks collected, or captain collects after opening the door"| N["IN_PROGRESS"]
  N -->|"Vendor marks returned, or captain deposits"| O["DELIVERED: Clothes ready push"]
  O -->|Customer opens the return compartment| P["COMPLETED"]
  O -->|"Not collected within 48 h of the window"| Q["Hold EXPIRED: door refused, cycle stays DELIVERED"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-015 · Choose Dry Cleaning

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose Dry Cleaning — Dry Clean selected |
| Expected system response (Designed) | Scheduled Services → Dry-clean introduction • Alternate evidence: Scheduled Services → Dry Clean Packages (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the home *Services* tile opens the services hub (UI-245). The hub shows three cards. A *Daily Breakfast* card carries the *Popular* badge. A *Dry Cleaning* card is captioned "Pickup and return cleaning service.". The third is a coming-soon card. Tapping the dry-clean card opens the dry-clean package list. *Learn more* opens the dry-clean how-it-works screen, and a help button opens the services help (DF-002-E001). Both designed paths exist. |
| Source-derived reading | Consistent |
| Next state | Dry-clean how-it-works (UI-014) or the dry-clean package list (UI-015) |
| Alternative branches | The locker dashboard's *schedule services* action also opens the hub (DF-002-E001). |
| Error scenarios | None specific: the cards are static. The hub's active-subscription count loads separately. |
| Screens | UI-003, UI-014, UI-015, UI-150 |
| Rules | DR-004 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E001, DF-002-E002 |
| Findings | — |
| Outstanding questions | None affects this step. Q-009 and Q-010 concern the plan and schedule steps. |

### DS-016 · Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue — Dry Clean selected |
| Expected system response (Designed) | Dry-clean introduction → Dry Clean Packages • Alternate evidence: Scheduled Services → Dry Clean Packages (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the how-it-works screen lists four dry-clean steps: *Pick a package*, *Drop off your clothes*, *Confirm & pay* ("The vendor approves your request, then you pay by bank transfer and upload the receipt") and *Get them back clean*. *Continue* replaces the screen with the dry-clean package list. The English and Arabic copy match (DF-002-E001). |
| Source-derived reading | Consistent |
| Next state | Dry-clean package list (UI-015) |
| Alternative branches | Back returns to the hub. |
| Error scenarios | None specific: the screen is static. |
| Screens | UI-014, UI-015, UI-003, UI-150 |
| Rules | DR-031, DR-138, DR-134, DR-010 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E001 |
| Findings | — |
| Outstanding questions | None affects the navigation. The help content it shows is assessed under DR-031 and DR-134; DR-134 depends on Q-003. |

### DS-017 · Choose a package

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose a package — Store selected |
| Expected system response (Designed) | Dry Clean Packages → Details & Setup (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the package list loads the dry-clean catalogue and a chip row: *All*, then one chip per vendor category. If the categories fail to load, the chips are hidden and the list stays (DF-002-E002). Each card shows name, vendor, description and price; a sold-out card is dimmed and cannot be opened. A trust footer shows *Trusted Vendors*, *Pause Anytime* and *Cancel Anytime*. Tapping a card opens a package detail screen with the vendor's included items as free text, add-ons and a notes field. Its *Continue* opens setup. The design path has no such intermediate screen. A completed search found no item allowance and no extra-item quantity in the package, the request or the quote (DF-002-E003; DF-002-F005). |
| Source-derived reading | Partly consistent |
| Next state | Package detail, then setup step 1 (UI-016 role) |
| Alternative branches | Chip filter. A sold-out package cannot be opened. |
| Error scenarios | A failed list load shows an error view with retry. A package that sells out or becomes inactive before submission is refused by the server (DF-002-E006). |
| Screens | UI-015, UI-016, UI-150 |
| Rules | DR-016, DR-032, DR-006 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E002, DF-002-E003 |
| Findings | DF-002-F005 |
| Outstanding questions | Q-016 decides item allowances and paid extras (DR-016, DR-032). Q-009 decides the plans and the pause promise on the package list (DR-006). |

### DS-018 · Pick One-Time Service or Weekly Subscription

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Pick One-Time Service or Weekly Subscription — Weekly shows Subscription Duration. One-Time hides it • Store selected |
| Expected system response (Designed) | Details & Setup → change subscription type on the same form. One-time and weekly comparison compares the one-time and weekly duration states side by side. (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: setup step 1 asks for the drop-off locker and the pick-up locker. Both come from the vendor's served locations, and when that lookup succeeds the device narrows them to the customer's own locker locations. A same-locker hint follows. Next come *One-Time Service* (only when the package offers the ONE_TIME plan) and *Weekly Subscription*. The duration chips (2 weeks, 1, 2 or 3 months) appear only in weekly mode (DF-002-E004). The server refuses a mode and plan that disagree. *One-Time* is captioned "Drop off once on each chosen day", and the server books one drop-off on each selected day (DF-002-E005; DF-002-F004). |
| Source-derived reading | Partly consistent |
| Next state | Setup step 2 (UI-018 role) |
| Alternative branches | The same location may be used for both legs. The one-time option is hidden when the package does not offer it. |
| Error scenarios | No served location: an error state. If the own-locker lookup fails, the device falls back to all served locations; the server does not require an own locker (DF-002-E004). |
| Screens | UI-016, UI-017, UI-015, UI-150 |
| Rules | DR-017, DR-018, DR-032 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E004, DF-002-E005 |
| Findings | DF-002-F004 |
| Outstanding questions | Q-009 and CF-001 (what One-Time and Weekly mean, and the durations sold). Q-006 (which locker locations a customer may choose). |

### DS-019 · Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue — Screen content is weekly-specific. the one-time path is not drawn • Setup |
| Expected system response (Designed) | Details & Setup → Weekly Subscription Setup (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: step 2 asks for a start date, drop-off days and a drop-off window. Several days may be chosen, with the hint "You can choose more than one day". When the package defines return windows, the step also asks for a *Clean clothes collection time* window. It shows an estimated-return pill ("ready for pickup within N hours after each drop-off") from the package turnaround, and an instructions field (DF-002-E005). The server sets each return date to the first return window at or after drop-off end plus the turnaround, moved to the vendor's next working day when needed. A return can therefore come later than the N hours shown (DF-002-E005). The same screen serves both modes. |
| Source-derived reading | Partly consistent |
| Next state | Review (UI-019 role) |
| Alternative branches | No collection-window picker for a package without return windows. |
| Error scenarios | A package without return windows: the device lets the customer continue. The server requires a return window for dry cleaning, so validation fails and the request cannot be submitted (DF-002-E005, DF-002-E006). |
| Screens | UI-016, UI-018, UI-150 |
| Rules | DR-017, DR-018, DR-135, DR-139 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E005, DF-002-E006 |
| Findings | DF-002-F004 |
| Outstanding questions | Q-010 (who sets the return time) and CF-021 (the Arabic-only vendor qualification). Q-009 (one drop-off day per week). |

### DS-020 · Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue — Setup complete |
| Expected system response (Designed) | Weekly Subscription Setup → Dry-clean Review & Confirm (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: moving to review calls server validation. It returns field errors and per-cycle conflicts (no free compartment, or drop-off capacity reached). It also returns a duplicate warning and a quote computed from the planned cycles (DF-002-E006). The review lists type, start date, duration, total drop-offs (a device estimate), drop-off days and window, and estimated return in hours. It also lists drop-off and pick-up locations, add-ons, instructions and the payment note, with the server quote as the total (DF-002-E007). The chosen collection window is not listed (DF-002-F008). Conflict fixes (skip a cycle, or move it to another window) change the quote. Acceptance later drops them (DF-001-F002). |
| Source-derived reading | Partly consistent |
| Next state | Confirmation dialog (UI-011 role) |
| Alternative branches | Conflicts: skip or move. Duplicate subscription: acknowledgement required before submission. |
| Error scenarios | Validation failure or no network: an error with retry. *Submit Request* does not check the validity flag, but the server repeats every check at submission (DF-002-E006). |
| Screens | UI-018, UI-019, UI-150 |
| Rules | DR-019, DR-020, DR-033, DR-135 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E006, DF-002-E007 |
| Findings | DF-002-F004, DF-001-F002, DF-002-F008 |
| Outstanding questions | Q-010 (return window, return capacity). Q-009 (whether the review shows a monthly price or the total). |

### DS-021 · Submit Request

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Submit Request — Policy pop-up (alias node `4216:694`) • Details reviewed |
| Expected system response (Designed) | Dry-clean Review & Confirm → Store policy overlay note (dry-clean consent placeholder and annotation) → Waiting for vendor approval after acceptance. (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Submit Request* opens a confirmation dialog. It lists type, start date, drop-off days and total, then the fixed sentence "By submitting you agree to the vendor's return & refund policy. Refunds are handled by the vendor according to their policy.", with *Cancel* and a confirm button (DF-002-E008). No vendor policy text is shown, and no acceptance is sent or stored (DF-002-E009). Confirming submits once, through a handler that drops repeat taps, with an idempotency key that is reused within the wizard session. The server repeats validation and stores the server quote as the price. It sets the approval deadline and notifies the customer and the vendor. The device then shows *Your request is waiting for vendor approval.* with *Back to Services* (DF-002-E008). |
| Source-derived reading | Partly consistent |
| Next state | PENDING_VENDOR_APPROVAL; waiting screen (UI-012) |
| Alternative branches | A replay with the same key returns the existing request. A replay of a request that has since ended asks the customer to start a new one. |
| Error scenarios | A slot conflict (HTTP 409) returns the customer to the conflicts. A sold-out or inactive package is refused. With no network, the error is shown; a retry reuses the key (DF-002-E008). |
| Screens | UI-019, UI-011, UI-012, UI-150 |
| Rules | DR-010, DR-011, DR-132 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E008, DF-002-E009 |
| Findings | — (the policy gap uses the same code as DF-001; see section 15) |
| Outstanding questions | Q-015: who owns the store policy, which version applies, and what counts as acceptance. Q-002: when subscription money is due. |

### DS-022 · Accept the vendor policy

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Accept the vendor policy — Details reviewed |
| Expected system response (Designed) | Store policy overlay note, dry-clean policy note → Waiting for vendor approval pending vendor approval. (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the dialog's confirm button is the only acceptance. The text is a fixed translation, the same for every vendor. The request carries no policy reference, and the backend has no policy field (DF-002-E008, DF-002-E009). After confirmation the request is PENDING_VENDOR_APPROVAL. The customer may cancel it while it is pending (stage BEFORE_APPROVAL). The approval-expiry job ends it as EXPIRED, with a push, when the vendor does not answer in time. Before that deadline the vendor gets a reminder (DF-002-E013, DF-002-E018). |
| Source-derived reading | Partly consistent |
| Next state | Waiting for vendor approval (UI-012) |
| Alternative branches | *Cancel* in the dialog returns to the review. The pending request can be cancelled from the subscription detail. |
| Error scenarios | The vendor does not respond: EXPIRED with a customer push (DF-002-E013). |
| Screens | UI-011, UI-012, UI-019, UI-150 |
| Rules | DR-011, DR-012, DR-132 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E008, DF-002-E009, DF-002-E013, DF-002-E018 |
| Findings | — (see section 15 for the shared policy gap) |
| Outstanding questions | Q-015, as for DS-021. |

### DS-023 · Vendor approves. customer taps the notification

| Field | Value |
|---|---|
| Actor | Vendor → customer |
| User action | Vendor approves. customer taps the notification — After the vendor approves the cleaning request |
| Expected system response (Designed) | Waiting for vendor approval → vendor approval notification → Approved dry-clean request and proof transfer instructions. The vendor decision happens in DF-006. (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the vendor sees the request: customer name and phone, drop-off and pick-up locations, instructions and a schedule preview. The vendor accepts, or rejects with a reason (DF-002-E010; vendor screens assessed in DF-006). Acceptance locks the row and checks the approval deadline. It rebuilds the cycles from the stored request and holds a compartment for each drop-off and return leg. It then sets the payment deadline and pushes "Request accepted" (DF-002-E010). The rebuild ignores the customer's conflict fixes and reads the package turnaround again (DF-001-F002). The push opens the subscription detail. While payment is required, the detail shows the "Vendor Approved Your Request!" payment layout: summary, amount (the server quote), payment method, and bank details with copy buttons. It also shows an exact-amount warning, a deadline countdown and the upload box (DF-002-E011). Bank details are returned only in PAYMENT_REQUIRED and PAYMENT_VERIFICATION. They are read live from the vendor's current account (SYS-F007 impact). |
| Source-derived reading | Partly consistent |
| Next state | PAYMENT_REQUIRED (UI-020) |
| Alternative branches | Rejection: REJECTED with the reason and a push. An acceptance conflict shows the vendor a conflict dialog, and the request stays pending (DF-002-E010). |
| Error scenarios | Acceptance after the approval deadline is refused. If a compartment was taken in the meantime, the whole acceptance rolls back with SLOT_CONFLICT (DF-002-E010). |
| Screens | UI-012, UI-020, UI-150, UI-040, UI-041 |
| Rules | DR-012, DR-013 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E010, DF-002-E011 |
| Findings | DF-001-F002 |
| Outstanding questions | None blocks the transition. CF-004 concerns the vendor's pending card (UI-041), not this step. Q-010 decides when capacity is reserved; the build reserves it at acceptance. |

### DS-024 · Submit Payment Proof

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Submit Payment Proof — The approved customer has paid and has proof to submit |
| Expected system response (Designed) | Approved dry-clean request and proof → receipt submitted for vendor review (off-screen). The annotations describe successive notices for payment, deposit, cleaning and pickup. (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the customer picks an image from the camera or gallery. The app uploads it through the generic upload and sends the returned URL as the proof (DF-002-E012). The server checks the owner, the status (PAYMENT_REQUIRED or PAYMENT_VERIFICATION) and the deadline, and refuses a second pending proof. It moves the request to PAYMENT_VERIFICATION with a "Payment proof received" push. The vendor reviews it in *Payment Requests* (UI-042, UI-043). Confirmation sets PAYMENT_CONFIRMED and starts activation. *Reject* and *Request New Proof* both keep PAYMENT_VERIFICATION, and the customer may re-upload until the original deadline (DF-002-E012). The payment-expiry job also expires PAYMENT_VERIFICATION, even with a proof pending (DF-001-F001). Activation moves overdue cycles forward week by week and keeps existing holds (DF-002-F006). Of the four designed notices, two exist: *payment verified* (confirmed and activated pushes) and *ready for pickup*. *Deposit received* and *collected for cleaning* do not (DF-002-F007). |
| Source-derived reading | Partly consistent |
| Next state | PAYMENT_VERIFICATION, then PAYMENT_CONFIRMED and ACTIVE |
| Alternative branches | A new proof is requested. A failed activation is retried by a scheduled job (DF-002-E013). |
| Error scenarios | Upload after the deadline is refused. Any URL is accepted as a proof (DF-008-F002 class), and receipts in the documents directory are publicly served (SYS-F014). |
| Screens | UI-020, UI-012, UI-150, UI-042, UI-043 |
| Rules | DR-014, DR-015, DR-021, DR-133, DR-134 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E012, DF-002-E013, DF-002-E014 |
| Findings | DF-001-F001, DF-002-F006, DF-002-F007 |
| Outstanding questions | Q-003 (who verifies, deadlines, retries and terminal outcomes). CF-004 (at which status proof may be sent). |

### DS-184 · Drop off clothes in the selected locker

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Drop off clothes in the selected locker — Payment verified |
| Expected system response (Designed) | Customer subscription help, Dry Clean help, “Drop Off Your Clothes” → customer places clothes in the chosen locker at the chosen time. No verified deposit screen. (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: each drop-off leg holds a SERVICE_RETURN compartment for the customer, for the drop-off window only (DF-002-E015). A completed search found no customer action that opens it. The cycle list offers *Unlock* only for DELIVERED, which is the return leg, and the cycle data carries no locker and no drop-off code. The reservation row of a service leg opens the subscription detail with the hint "This is a service delivery. Open it from My subscriptions." The generic door helper is called only from the gift and QR screens (DF-002-E015). The backend states that the customer's first deposit uses the generic reservation endpoint, but the app never calls it for a service leg. Next, the vendor marks the cycle *collected* (IN_PROGRESS) with no door record and no date check. A captain, by contrast, must open the door and photograph the items first (DF-002-E016; DF-002-F003). |
| Source-derived reading | Not implemented |
| Next state | IN_PROGRESS (collected for cleaning) |
| Alternative branches | The vendor collects through the cycle door on the cycle date, or hands the leg to a captain (DF-002-E016). |
| Error scenarios | The hold is expired or stale after a late activation (DF-002-F006). The vendor marks FAILED with a reason: the holds are released and the customer gets no push (DF-002-F007). |
| Screens | UI-020, UI-150 |
| Rules | DR-021 |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E015, DF-002-E016 |
| Findings | DF-002-F001, DF-002-F003 |
| Outstanding questions | The design has no deposit screen and gives no door rule. Q-005 (door authority and proof of deposit) and Q-010 (window and capacity) prevent a design verdict. |

### DS-185 · Receive completion notification and collect clothes

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Receive completion notification and collect clothes — Items reach pickup locker |
| Expected system response (Designed) | Customer subscription help, Dry Clean help, “Receive a Notification” and “Collect Your Clothes” → customer collects at the selected pickup locker. The notification and collection are off-screen. (Canvas annotation) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the cycle becomes DELIVERED when the vendor marks it returned, or when a captain completes the deposit after opening the door and taking a photo. The customer then receives *Clothes ready* (SUBSCRIPTION_CYCLE_RETURN_READY). The detail shows the access code and an *Unlock* action. The server checks the owner, DELIVERED status, the RETURN leg, an ACTIVE hold and its code. It opens the door through the locker gateway; on success it completes the hold and the cycle (DF-002-E017). The hold expires 48 hours (default) after the return window. After that the door is refused with RESERVATION_NOT_ACTIVE, the cycle stays DELIVERED and the subscription cannot complete. No deadline is shown, and no reminder exists (DF-002-F002). The vendor can set DELIVERED without a deposit (DF-002-F003). |
| Source-derived reading | Partly consistent |
| Next state | COMPLETED. The subscription completes once no cycle is open. |
| Alternative branches | The vendor may close a cycle as COMPLETED manually (DF-002-E016). |
| Error scenarios | A gateway failure returns *not opened* with the gateway message. An expired hold is refused. A vendor failure ends the cycle as FAILED (DF-002-E017). |
| Screens | UI-150 |
| Rules | DR-021 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-002-E016, DF-002-E017 |
| Findings | DF-002-F002, DF-002-F003 |
| Outstanding questions | The design has no collection screen and no collection time limit. Q-005 (door authority) and Q-010 (return windows) prevent a design verdict. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-015 | UI-003 | Design 3922:230, Design 4327:373 | "Scheduled Services": "What would you like to subscribe to?" — Daily Breakfast (Popular), Dry Cleaning, "More services coming soon!": Primary screen | Approve | Unverified | Partially Collected | DF-002-E001 | Implemented as `ServicesHubScreen`: a breakfast card with the *Popular* badge, a dry-clean card and a coming-soon card. Source-derived only; no visual equivalence is claimed. |
| DS-015 | UI-014 | Design 3550:466 | Dry clean "How it works?" (Scheduled Delivery, We collect, We clean, We return): Primary screen | Approve | Unverified | Partially Collected | DF-002-E001 | Implemented as `ServiceHowItWorksScreen`, with four steps under other titles. The steps are *Pick a package*, *Drop off your clothes*, *Confirm & pay* and *Get them back clean*. Drop-off is listed before payment. |
| DS-015 | UI-015 | Design 3476:97 | "Dry Clean Packages": chips, "Up to N items", prices: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E002 | Reached directly from the hub card. Chips are vendor categories; there is no item allowance (DF-002-F005). The verdict waits for Q-016. |
| DS-015 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | Implemented as the services help sheet and the how-it-works steps, consistent in English and Arabic. The verdict waits for CF-021, Q-009 and Q-016 on the help content. |
| DS-016 | UI-014 | Design 3550:466 | Dry clean "How it works?" (Scheduled Delivery, We collect, We clean, We return): Primary screen | Approve | Unverified | Partially Collected | DF-002-E001 | *Continue* replaces the screen with the package list. |
| DS-016 | UI-015 | Design 3476:97 | "Dry Clean Packages": chips, "Up to N items", prices: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E002 | As at DS-015. |
| DS-016 | UI-003 | Design 3922:230, Design 4327:373 | "Scheduled Services": "What would you like to subscribe to?" — Daily Breakfast (Popular), Dry Cleaning, "More services coming soon!": Primary screen | Approve | Unverified | Partially Collected | DF-002-E001 | Back returns here. |
| DS-016 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| DS-017 | UI-015 | Design 3476:97 | "Dry Clean Packages": chips, "Up to N items", prices: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E002, DF-002-E003 | Chips: *All* plus vendor categories. Cards: name, vendor, description, price, sold-out state. Trust footer present. No "Up to N items" field exists (DF-002-F005). |
| DS-017 | UI-016 | Design 3520:232 | "Details & Setup": drop-off and pick-up location, Subscription Type, Subscription Duration: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E002, DF-002-E004 | Reached through an extra package detail screen (included items, add-ons, notes) that the design path does not show. |
| DS-017 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | The in-app help mentions extras as fixed add-ons only, not extra item quantities. |
| DS-018 | UI-016 | Design 3520:232 | "Details & Setup": drop-off and pick-up location, Subscription Type, Subscription Duration: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E004 | Drop-off and pick-up pickers, the same-locker hint, *One-Time Service* (only when offered) and *Weekly Subscription*. Duration chips appear only for weekly. |
| DS-018 | UI-017 | Design 3717:906 | Side-by-side mock: One-Time hides Subscription Duration, Weekly shows it. "Developer Note": Reference image (annotation) | Approve | Unverified | Partially Collected | DF-002-E004 | The show-and-hide rule is implemented (AC-1, source). What *One-Time* means is open (Q-009; DF-002-F004). |
| DS-018 | UI-015 | Design 3476:97 | "Dry Clean Packages": chips, "Up to N items", prices: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E002 | The plans offered come from the package's `availablePlans`. |
| DS-018 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| DS-019 | UI-016 | Design 3520:232 | "Details & Setup": drop-off and pick-up location, Subscription Type, Subscription Duration: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E004 | *Continue* is enabled once both locations, the mode and a plan are chosen. |
| DS-019 | UI-018 | Design 3520:410 | Dry clean "Subscription Setup": start date, weekly drop-off day, drop-off time, estimated return within 48 hours: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-002-E005 | The design asks for one weekly drop-off day. The build offers several days ("You can choose more than one day"), and the server accepts them (DF-002-F004). It adds a collection-window picker and shows "within N hours" from the package turnaround. Basis: exact source citation; build 19 equivalence unproven. |
| DS-019 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | The in-app help says the customer chooses when to collect; it does not say the vendor sets the time (CF-021). |
| DS-020 | UI-018 | Design 3520:410 | Dry clean "Subscription Setup": start date, weekly drop-off day, drop-off time, estimated return within 48 hours: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-002-E005 | As at DS-019. *Continue* validates on the server before showing the review. |
| DS-020 | UI-019 | Design 3506:231 | Dry clean "Review & Confirm": subscription summary, monthly price — Submit Request: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E007 | Shows the term total from the server quote, not a monthly price. The collection window is omitted (DF-002-F008). Total drop-offs is a device estimate. |
| DS-020 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| DS-021 | UI-019 | Design 3506:231 | Dry clean "Review & Confirm": subscription summary, monthly price — Submit Request: Primary screen | Approve | Unverified | Partially Collected | DF-002-E007, DF-002-E008 | *Submit Request* with "Payment will be requested after vendor approval." |
| DS-021 | UI-011 | Design 4210:691, Design 4210:692, Design 4216:694, Design 4216:695 | Store return/refund policy pop-up to accept before the request completes — described in a note, not drawn: Annotated placeholder (overlay) | Notes only | Confirmed Mismatch | Verified | DF-002-E008, DF-002-E009 | Implemented as a confirmation dialog with one fixed sentence. No store policy is shown, and acceptance is not recorded (DR-011, DR-132; DF-001-F006). |
| DS-021 | UI-012 | Design 3445:262, Design 3506:433 | "Your request is waiting for vendor approval." — Back to Services: Primary screen | Approve | Unverified | Partially Collected | DF-002-E008 | `SubscriptionSubmittedScreen`: the same title, a "What happens next?" note and *Back to Services*. |
| DS-021 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| DS-022 | UI-011 | Design 4210:691, Design 4210:692, Design 4216:694, Design 4216:695 | Store return/refund policy pop-up to accept before the request completes — described in a note, not drawn: Annotated placeholder (overlay) | Notes only | Confirmed Mismatch | Verified | DF-002-E008, DF-002-E009 | As at DS-021. The confirm button is the only acceptance. |
| DS-022 | UI-012 | Design 3445:262, Design 3506:433 | "Your request is waiting for vendor approval." — Back to Services: Primary screen | Approve | Unverified | Partially Collected | DF-002-E008 | Shown after confirmation. |
| DS-022 | UI-019 | Design 3506:231 | Dry clean "Review & Confirm": subscription summary, monthly price — Submit Request: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E007 | *Cancel* in the dialog returns here. |
| DS-022 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| DS-023 | UI-012 | Design 3445:262, Design 3506:433 | "Your request is waiting for vendor approval." — Back to Services: Primary screen | Approve | Unverified | Partially Collected | DF-002-E008, DF-002-E011 | While pending, the subscription detail shows the approval deadline. The acceptance push opens the detail. |
| DS-023 | UI-020 | Design 3506:477 | "Vendor Approved Your Request!" payment and proof (dry clean, "Basic Wash"): Primary screen | Approve | Unverified | Partially Collected | DF-002-E011 | `PaymentRequiredView`: header, summary, amount, method, bank card with copy buttons, exact-amount warning, countdown, upload. Bank data is served live (SYS-F007). The verdict waits for Q-002 and Q-003. |
| DS-023 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | The help says to transfer the exact amount and upload the receipt. |
| DS-023 | UI-040 | Design 4230:321 | "Requests" — tab New. cards "Pending Approval" with Accept / Reject: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E010 | `VendorRequestsScreen`, with tabs by status. Assessed in DF-006. CF-004 affects the pending cards. |
| DS-023 | UI-041 | Design 4239:627 | "Request Details" — Pending Approval. Accept / Reject: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E010 | `VendorRequestDetailScreen`: Accept (with a conflict dialog) and Reject (a reason is required). It has no payment-proof row, so the build resolves CF-004 as "proof only after approval". |
| DS-024 | UI-020 | Design 3506:477 | "Vendor Approved Your Request!" payment and proof (dry clean, "Basic Wash"): Primary screen | Notes only | Unverified | Partially Collected | DF-002-E011, DF-002-E012 | The upload box opens the camera or gallery. A rejected proof shows *Re-upload* under the original deadline (DF-001-F001). |
| DS-024 | UI-012 | Design 3445:262, Design 3506:433 | "Your request is waiting for vendor approval." — Back to Services: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E011, DF-002-E012 | While a proof is pending, the generic "under review" detail is shown instead of a dedicated waiting screen. CF-004 and Q-003 decide the waiting state after proof. |
| DS-024 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001 | The help says the store checks the payment and the subscription then starts. |
| DS-024 | UI-042 | Design 4230:552 | "Payment Requests" tab. "Pending Payment approval". Payment Proof. Accept / Reject / Request New Proof: State variant (tab) | Notes only | Unverified | Partially Collected | DF-002-E012 | `VendorPaymentReviewsScreen`. Assessed in DF-006. |
| DS-024 | UI-043 | Design 4239:996 | "Request Details" — Pending Payment approval. Accept / Reject / Request New Proof: Primary screen | Notes only | Unverified | Partially Collected | DF-002-E012 | `VendorPaymentReviewDetailScreen`. *Reject* and *Request New Proof* both keep the request in verification; neither is terminal (Q-003). |
| DS-184 | UI-020 | Design 3506:477 | "Vendor Approved Your Request!" payment and proof (dry clean, "Basic Wash"): Primary screen | Notes only | Unverified | Partially Collected | DF-002-E011, DF-002-E015 | After activation the payment layout gives way to the generic detail and the cycle list. Neither offers a drop-off action (DF-002-F001). |
| DS-184 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001, DF-002-E015 | The in-app step "Place your clothes in your locker on the drop-off day and slot you chose" has no matching action (DF-002-F001). |
| DS-185 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-002-E001, DF-002-E017 | The step "returned to your pick-up locker — we notify you when they're ready" matches the push. No collection deadline is stated (DF-002-F002). |
| — | UI-245 | Sites 2506:911 | Home with Services tile: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-002-E001 | The home *Services* tile (`MyServices`) opens the services hub. This resolves in source the handoff's unverified navigation endpoint. |

### Screen observations

No DF-002 screen was observed in build 19, so this review makes no visual or runtime claim. Source-derived points for the runtime pass:

- **Extra screen.** A package detail screen (included items as vendor text, add-ons, notes) sits between the package list and *Details & Setup*. The design goes straight from the list to setup (DF-002-E002).
- **Language.** The dry-clean steps, setup, review, confirmation and services help exist in English and Arabic with matching meaning. Neither language says that the vendor sets the return time (DF-002-E001, DF-002-E005; CF-021).
- **Return estimate.** The setup pill and the review say "within N hours". The server places the return on the first return window after that time, so the real return can be later (DF-002-E005; DR-135).
- **Accessibility.** Not assessed: no screen was rendered (Unverified).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-004 · Two scheduled services are offered: Daily Breakfast (tagged "Popular") and Dry Cleaning. Others are "coming soon".

| Field | Value |
|---|---|
| Requirement | Two scheduled services are offered: Daily Breakfast (tagged "Popular") and Dry Cleaning. Others are "coming soon". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens Scheduled Services |
| Enforced at | Client presentation: fixed cards in the hub. |
| Implementation behaviour | Implemented: two service cards (breakfast with `showPopularBadge`, dry cleaning) and a coming-soon card (DF-002-E001). |
| User-facing behaviour | Unverified at runtime. Implemented: the customer sees the three cards in this order. |
| Exceptions | None. The catalogue behind each card depends on the vendor packages. |
| Consistency | Consistent with UI-003. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E001 |
| Rationale | The handoff anchor (nodes 3922:230 and 5147:1212) is examined. No Q or CF is linked to this rule, and the rule is a clear presentation choice. |
| Findings | — |

### DR-010 · The review offers Submit Request and says payment follows vendor approval.

| Field | Value |
|---|---|
| Requirement | The review offers Submit Request and says payment follows vendor approval. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer reviews a service request before submitting it |
| Enforced at | Client copy on the review. Server: proof upload is accepted only after acceptance (PAYMENT_REQUIRED or PAYMENT_VERIFICATION). |
| Implementation behaviour | Implemented: the review shows "Payment will be requested after vendor approval." and *Submit Request*. The server refuses proof before acceptance and serves bank details only from PAYMENT_REQUIRED onwards (DF-002-E007, DF-002-E008). |
| User-facing behaviour | Unverified at runtime. Implemented: the customer submits with no payment step. |
| Exceptions | None. |
| Consistency | The build follows the rule. The how-it-works copy lists drop-off before payment (DR-031). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E007, DF-002-E008 |
| Rationale | When subscription money is due is part of Q-002. The Q-002 record has no subscription context yet, so no verdict is given. |
| Findings | — |

### DR-011 · An annotation calls for a store return/refund policy overlay before a service request completes.

| Field | Value |
|---|---|
| Requirement | An annotation calls for a store return/refund policy overlay before a service request completes. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer selects Submit Request |
| Enforced at | Client only: a confirmation dialog. |
| Implementation behaviour | Implemented: the dialog shows a fixed sentence: "By submitting you agree to the vendor's return & refund policy. Refunds are handled by the vendor according to their policy." The vendor's policy text is not shown. The request carries no policy reference or acceptance, and the backend stores none (DF-002-E008, DF-002-E009). |
| User-facing behaviour | Unverified at runtime. Implemented: the customer "agrees" to a policy that the app cannot show. |
| Exceptions | None. |
| Consistency | Inconsistent with the annotation (a store policy overlay) and with DR-132 (the vendor supplies the policy). |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-002-E008, DF-002-E009 |
| Rationale | Q-015 (policy owner, version and what counts as acceptance) is unanswered. Basis: exact source citation and a completed search; build 19 equivalence unproven; confidence Medium. The same code serves DF-001, which owns the finding (section 15). |
| Findings | DF-001-F006 |

### DR-012 · The request-submitted screen tells the customer to await vendor approval and a notification.

| Field | Value |
|---|---|
| Requirement | The request-submitted screen tells the customer to await vendor approval and a notification. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Request submitted |
| Enforced at | Client screen. Server push SUBSCRIPTION_SUBMITTED to the customer and a vendor push. |
| Implementation behaviour | Implemented: the waiting screen says "Your request is waiting for vendor approval." and "Once approved, you'll receive a notification to complete payment" (DF-002-E008). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Expiry and rejection are notified by push (DF-002-E010, DF-002-E013). |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E008 |
| Rationale | Anchor examined. Q-007 is about the order state machine and does not change this message. |
| Findings | — |

### DR-013 · The annotation calls for the vendor approval notification to open the customer’s payment screen.

| Field | Value |
|---|---|
| Requirement | The annotation calls for the vendor approval notification to open the customer’s payment screen. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor and customer; when Customer opens the vendor approval notification |
| Enforced at | Server push with the subscription ID. Client notification routing to the subscription detail, which picks the payment layout by status. |
| Implementation behaviour | Implemented: acceptance pushes SUBSCRIPTION_ACCEPTED_PAYMENT_REQUIRED. The `service_subscription` route opens the detail, and PAYMENT_REQUIRED shows the payment layout (DF-002-E010, DF-002-E011). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | A push with no subscription ID opens *My subscriptions*. |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E010, DF-002-E011 |
| Rationale | Anchor examined (4216:693, 4216:697). Q-007 and Q-002 do not change which screen the notice opens. |
| Findings | — |

### DR-014 · The transfer screen provides copy controls for the vendor bank name, account name and IBAN.

| Field | Value |
|---|---|
| Requirement | The transfer screen provides copy controls for the vendor bank name, account name and IBAN. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens the transfer instructions after approval |
| Enforced at | Client card. Server returns bank details only in PAYMENT_REQUIRED and PAYMENT_VERIFICATION. |
| Implementation behaviour | Implemented: rows for bank name, account holder, IBAN and account number, each shown when present and each with a copy button. A payment note is shown when the vendor set one (DF-002-E011). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | A missing field hides its row. The details are read live from the vendor service, so a payout change during payment changes them at once (SYS-F007 impact; SYS-F011 masking applies). |
| Consistency | Consistent with the rule. It adds an account-number row. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E011 |
| Rationale | Anchor examined (3460:94, 3506:477). No Q is linked. The vendor banking defects are already recorded as SYS-F007 to SYS-F011. |
| Findings | — (SYS-F007 cited) |

### DR-015 · The customer can submit a screenshot or receipt as subscription payment proof.

| Field | Value |
|---|---|
| Requirement | The customer can submit a screenshot or receipt as subscription payment proof. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer has paid and has a receipt |
| Enforced at | Client image picker (camera or gallery) and generic upload. The server accepts any non-blank URL. |
| Implementation behaviour | Implemented: an image is picked at quality 82, uploaded, and its URL sent as the proof (DF-002-E012). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Only images: no PDF receipt. Any URL is accepted (DF-008-F002 class). Receipts in the documents directory are publicly served (SYS-F014). |
| Consistency | Consistent for screenshots and photographed receipts. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E012 |
| Rationale | The rule concerns the proof format only. Q-003 (who verifies and what follows) does not change it. |
| Findings | — (DF-008-F002, SYS-F014 cited) |

### DR-016 · Dry-clean packages are listed with chips (All, Wash, Ironing, Wash & Iron, Light) and each states an item limit ("Up to 5 / 8 / 12 items").

| Field | Value |
|---|---|
| Requirement | Dry-clean packages are listed with chips (All, Wash, Ironing, Wash & Iron, Light) and each states an item limit ("Up to 5 / 8 / 12 items"). |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer browses dry-clean packages |
| Enforced at | Client chip row (vendor categories). Package entity (care level, included items as text). |
| Implementation behaviour | Implemented: the chips are *All* plus the vendor's categories, not a fixed care-level list. The care levels in the model are WASH, IRON, WASH_AND_IRON and PREMIUM_CARE; there is no *Light*. A completed search found no item-limit field (DF-002-E002, DF-002-E003). |
| User-facing behaviour | Unverified at runtime. Implemented: a vendor can write an allowance only as free text in the included items. |
| Exceptions | None. |
| Consistency | Inconsistent. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-002-E002, DF-002-E003 |
| Rationale | Q-016 decides catalogue fields and allowances. Basis: exact source citation and a completed search; build 19 equivalence unproven; confidence Medium. |
| Findings | DF-002-F005 |

### DR-017 · Drop-off and pick-up locker locations are chosen separately and may be the same.

| Field | Value |
|---|---|
| Requirement | Drop-off and pick-up locker locations are chosen separately and may be the same. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Customer; when Customer configures dry-clean pickup and drop-off |
| Enforced at | Client pickers and the same-locker hint. Server field checks: drop-off and pick-up locations required for dry cleaning. Each leg is held at its own location. |
| Implementation behaviour | Implemented: two pickers over the served locations, which the device narrows to the customer's own locker locations when that lookup succeeds. The same location is allowed (DF-002-E004). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | If the own-locker lookup fails, the device offers all served locations. The server needs no own locker, while the help says "A locker location of your own" (DF-002-E001, DF-002-E004). |
| Consistency | Consistent with the rule. Inconsistent between device, server and help on whether an own locker is needed. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E004 |
| Rationale | Q-006 decides which locker locations a customer may use for a service; it is unanswered for subscriptions. Q-010 decides capacity. |
| Findings | DF-001-F005 |

### DR-018 · "Subscription Duration" is shown only when "Weekly Subscription" is selected and hidden for "One-Time Service".

| Field | Value |
|---|---|
| Requirement | "Subscription Duration" is shown only when "Weekly Subscription" is selected and hidden for "One-Time Service". |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Customer chooses the subscription type |
| Enforced at | Client details view. The server refuses a mode and plan that disagree. |
| Implementation behaviour | Implemented: the duration chips are built only in weekly mode; one-time sets the ONE_TIME plan (DF-002-E004). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | *One-Time Service* is hidden when the package does not offer ONE_TIME. |
| Consistency | Consistent (AC-1, source). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E004 |
| Rationale | Anchor examined (3717:906). Q-010 (capacity, return time) does not affect showing the duration. Q-021 affects the labels only. |
| Findings | — |

### DR-019 · Weekly dry-clean setup asks for a start date, weekly drop-off day and time window.

| Field | Value |
|---|---|
| Requirement | Weekly dry-clean setup asks for a start date, weekly drop-off day and time window. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Weekly subscription |
| Enforced at | Client setup view (multi-select). Server `effectiveDeliveryDays` and cycle generation. |
| Implementation behaviour | Implemented: start date, several drop-off days, a drop-off window and a collection window. The server plans one drop-off on each chosen day of every week (DF-002-E005). |
| User-facing behaviour | Unverified at runtime. Implemented: "Drop off your clothes on your chosen days each week." |
| Exceptions | None. |
| Consistency | Inconsistent: several days instead of one weekly day. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-002-E005 |
| Rationale | Q-009 and Q-021 (cadence and the editable schedule) are unanswered. Basis: exact source citation; build 19 equivalence unproven; confidence Medium. |
| Findings | DF-002-F004 |

### DR-020 · The dry-clean review shows subscription type, start date, duration, total drop-offs, drop-off day and time, estimated return, locker and monthly price.

| Field | Value |
|---|---|
| Requirement | The dry-clean review shows subscription type, start date, duration, total drop-offs, drop-off day and time, estimated return, locker and monthly price. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Dry-clean request review |
| Enforced at | Client review rows. Total from the server quote. |
| Implementation behaviour | Implemented: type, start date, duration, total drop-offs (device estimate), days, drop-off window, estimated return in hours, drop-off and pick-up locations, add-ons and instructions. The term total comes from the server (DF-002-E007). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | No monthly price. The chosen collection window is missing (DF-002-F008). |
| Consistency | Partly consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E007 |
| Rationale | Q-009 decides whether the price is shown per month or per term. Q-010 decides how the return is presented. |
| Findings | DF-002-F008 |

### DR-021 · The annotations describe four notifications covering verified payment and permission to deposit, deposit received, collection for cleaning, and readiness for pickup.

| Field | Value |
|---|---|
| Requirement | The annotations describe four notifications covering verified payment and permission to deposit, deposit received, collection for cleaning, and readiness for pickup. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when The service reaches one of the four stages named in the annotations |
| Enforced at | Server push catalogue and cycle transitions. |
| Implementation behaviour | Implemented: payment confirmed and activated pushes, and *Clothes ready* on DELIVERED. Moving to IN_PROGRESS sends nothing. The captain service pushes only for deposit legs and states that a drop-off collection is not news to the customer. A completed search of the push catalogue found no deposit-received, collected-for-cleaning or cycle-failed customer event (DF-002-E014, DF-002-E016). |
| User-facing behaviour | Unverified at runtime. Implemented: the customer sees the cycle status change in the app only on refresh. |
| Exceptions | No deposit event can exist while the customer drop-off is not implemented (DF-002-F001). |
| Consistency | Inconsistent: two of four notices. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-002-E014, DF-002-E016 |
| Rationale | Anchor examined (3512:232, 3510:233, 3511:232, 3511:233, 3511:236). Each notice maps to a defined cycle event. Q-007 is about orders and does not change the rule. Basis: exact source citation and a completed search; build 19 equivalence unproven; confidence Medium. |
| Findings | DF-002-F007 |

### DR-031 · Service help describes selecting the service, submitting, waiting for store approval, paying and uploading proof.

| Field | Value |
|---|---|
| Requirement | Service help describes selecting the service, submitting, waiting for store approval, paying and uploading proof. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Customer; when Customer reads the service instructions |
| Enforced at | Client help copy. |
| Implementation behaviour | Implemented: the services help lists the designed sequence and adds the exact-amount transfer and pause, resume and cancel. The dry-clean how-it-works lists drop-off before *Confirm & pay* (DF-002-E001). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | None. |
| Consistency | Partly consistent: the how-it-works order differs from the real sequence. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E001 |
| Rationale | Anchor examined. Q-009 affects plan names, not the help sequence. |
| Findings | — (the how-it-works order is covered by the DF-002-F001 correction) |

### DR-032 · The dry-clean help says customers can add items above the package allowance and the total updates with the quantity.

| Field | Value |
|---|---|
| Requirement | The dry-clean help says customers can add items above the package allowance and the total updates with the quantity. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer wants more items than the dry-clean package includes |
| Enforced at | Not implemented. |
| Implementation behaviour | Implemented: add-ons only, each with a fixed price per occurrence and no quantity. The quote is occurrences x (price + add-ons). A completed search found no item allowance, item count or extra-item quantity (DF-002-E003). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | None. |
| Consistency | Not implemented. |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-002-E003 |
| Rationale | Q-016 (paid extras) and Q-022 (control states) are unanswered. The completed search is recorded in DF-002-E003. |
| Findings | DF-002-F005 |

### DR-033 · The dry-clean help text limits a weekly subscription to one drop-off per week.

| Field | Value |
|---|---|
| Requirement | The dry-clean help text limits a weekly subscription to one drop-off per week. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Customer; when Weekly subscription / Setup complete |
| Enforced at | Not enforced: device multi-select, and the server accepts several days. |
| Implementation behaviour | Implemented: several drop-off days per week (DF-002-E005). |
| User-facing behaviour | Unverified at runtime. Implemented: "You can choose more than one day." |
| Exceptions | None. |
| Consistency | Inconsistent. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-002-E005 |
| Rationale | Q-009 is unanswered. Basis: exact source citation; build 19 equivalence unproven; confidence Medium. |
| Findings | DF-002-F004 |

### DR-132 · The note says the vendor supplies the policy during store application.

| Field | Value |
|---|---|
| Requirement | The note says the vendor supplies the policy during store application. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor applicant; when Vendor applies as a store and supplies its return/refund policy |
| Enforced at | Not implemented. |
| Implementation behaviour | Implemented: a completed search of the backend, the migrations and the app found no field for a store return or refund policy, no version and no acceptance record. The app has only a platform refund-policy screen and a fixed order return-policy note (DF-002-E009). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | None. |
| Consistency | Not implemented. |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-002-E009 |
| Rationale | Q-015 is unanswered. The vendor application belongs to the vendor flows, and the request side is shared with DF-001. |
| Findings | DF-001-F006 |

### DR-133 · The screen asks for the exact amount to be transferred.

| Field | Value |
|---|---|
| Requirement | The screen asks for the exact amount to be transferred. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Vendor approved |
| Enforced at | Client payment layout. The amount is the stored server quote. |
| Implementation behaviour | Implemented: the amount row shows `quotedTotalPrice` with the currency, and an exact-amount warning (DF-002-E011). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | A missing quote shows a dash. |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E011 |
| Rationale | Anchor examined. Q-002 does not change the exact-amount instruction. |
| Findings | — |

### DR-134 · The subscription help says activation follows vendor verification of the payment proof. The customer is then notified.

| Field | Value |
|---|---|
| Requirement | The subscription help says activation follows vendor verification of the payment proof. The customer is then notified. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor and customer; when Vendor has verified the customer’s subscription transfer proof |
| Enforced at | Server proof confirmation, activation service and retry job. |
| Implementation behaviour | Implemented: vendor confirmation sets PAYMENT_CONFIRMED, and activation sets ACTIVE and pushes *activated*. A failed activation is retried (DF-002-E012, DF-002-E013). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | The request can expire while the proof awaits review (DF-001-F001). A late activation moves overdue cycles (DF-002-F006). |
| Consistency | Consistent on the main path. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E012, DF-002-E013 |
| Rationale | Q-003 (who verifies, and within which deadline) and Q-002 are unanswered. |
| Findings | DF-001-F001, DF-002-F006 |

### DR-135 · The example promises pickup within 48 hours after each drop-off. Applicability across packages is unknown.

| Field | Value |
|---|---|
| Requirement | The example promises pickup within 48 hours after each drop-off. Applicability across packages is unknown. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Weekly subscription / Weekly dry-clean setup |
| Enforced at | Package turnaround hours (fallback: service hours, 1 to 720) and cycle generation. |
| Implementation behaviour | Implemented: turnaround is set per package. The return is placed on the first return window at or after drop-off end plus the turnaround, moved to a working day (DF-002-E005). |
| User-facing behaviour | Unverified at runtime. Implemented: "ready for pickup within N hours after each drop-off". |
| Exceptions | The real return can exceed N hours because of the window and working-day rounding. |
| Consistency | Partly consistent: per package, and "within" is not guaranteed. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E005 |
| Rationale | Q-010 and Q-021 (who sets return time, helper text) are unanswered. |
| Findings | — (see DF-002-R02) |

### DR-138 · The breakfast help promises an in-app notification when breakfast reaches the customer’s locker.

| Field | Value |
|---|---|
| Requirement | The breakfast help promises an in-app notification when breakfast reaches the customer’s locker. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Customer; when Breakfast reaches the customer’s smart locker |
| Enforced at | Server push SUBSCRIPTION_CYCLE_DELIVERED on DELIVERED for breakfast. |
| Implementation behaviour | Implemented: the breakfast DELIVERED transition pushes *delivered* (DF-002-E014, DF-002-E016). This rule appears in DF-002 only as shared help content (UI-150). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | DELIVERED can be set without a deposit, the same class as DF-002-F003; assessed in DF-001. |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E014, DF-002-E016 |
| Rationale | Anchor examined. Q-009 does not change the notice promise. The breakfast behaviour is assessed in DF-001. |
| Findings | — |

### DR-006 · Package lists carry the badges "Trusted Vendors", "Pause Anytime", "Cancel Anytime".

| Field | Value |
|---|---|
| Requirement | Package lists carry the badges "Trusted Vendors", "Pause Anytime", "Cancel Anytime". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer views the package list or review |
| Enforced at | Client trust footer. Server pause and cancel rules. |
| Implementation behaviour | Implemented: the footer shows the three badges. Pause is allowed only from ACTIVE and skips future scheduled cycles. Cancel is allowed from any non-terminal status, and cycles already under way continue. No refund record is created (DF-002-E002, DF-002-E018). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Pause is not possible before activation. Cancellation during PAYMENT_VERIFICATION is recorded as BEFORE_PAYMENT although a proof exists. |
| Consistency | Partly consistent: "anytime" holds only within the status rules, and the refund outcome is undefined. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E002, DF-002-E018 |
| Rationale | Q-009 (pause rules) and Q-008 with CF-003 (cancellation and refund) are unanswered. |
| Findings | — |

### DR-139 · Arabic copy adds that the vendor determines the return time. The English text omits this qualification.

| Field | Value |
|---|---|
| Requirement | Arabic copy adds that the vendor determines the return time. The English text omits this qualification. |
| Supporting evidence | Handoff: Uncertain interpretation · Business policy · service behavior · Approval pending; actor Customer and vendor; when Customer is planning dry-clean return |
| Enforced at | Vendor package and slot configuration. Customer collection-window choice. Server date computation. |
| Implementation behaviour | Implemented: the vendor sets the turnaround and the return windows. The customer picks one window, and the server computes the date. The in-app copy in both languages says the customer chooses when to collect; neither says the vendor determines the time (DF-002-E001, DF-002-E005). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Packages without return windows cannot complete validation (section 9, NS-5). |
| Consistency | Partly consistent: the vendor sets the bounds and the customer picks within them. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-002-E001, DF-002-E005 |
| Rationale | CF-021 and Q-010 are unanswered. |
| Findings | — (see DF-002-R02) |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Partly. The request is priced on the server and the price is stored. But the paid schedule can drift from the quote at acceptance and at late activation. A paid request can expire while its proof waits for review, with no refund record. The customer "accepts" a vendor policy the platform does not hold. The vendor receives the customer's full phone number from the request stage, before acceptance. That is a data-sharing choice that needs a product decision (Proposed, security baseline: share only after acceptance). | DF-002-E009, DF-002-E010, DF-002-E013, DF-002-E019 | DF-001-F002, DF-001-F001, DF-002-F006, DF-002-R03 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Not complete. The drop-off has no customer action. Item allowances and extras are missing. Weekly and one-time semantics differ from the design. The return-time model is built but not explained (Q-010, CF-021). The request, approval and payment path matches DF-001 and differs from the order path on proof expiry (Q-003). | DF-002-E003, DF-002-E005, DF-002-E015 | DF-002-F001, DF-002-F004, DF-002-F005, DF-002-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The setup and review are clear in both languages. The how-it-works order and the "within N hours" estimate can mislead. The review omits the collection window. After *Clothes ready*, nothing tells the customer how long the clothes stay reachable. No screen was rendered, so accessibility is unverified. | DF-002-E001, DF-002-E005, DF-002-E007, DF-002-E017 | DF-002-F002, DF-002-F008 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | The request path is defensive. It has owner checks on every customer endpoint, vendor ownership checks, row locks on accept, upload, cancel and expiry, version columns, an idempotency key and droppable handlers. SYS-F015 does not apply to this module. Defects remain in state integrity: the overrides are not persisted, the stale-cycle shift ignores other cycles and old holds, and a generic hold expiry is applied to subscription legs. The vendor status path also bypasses the door funnel that the captain path enforces. | DF-002-E010, DF-002-E013, DF-002-E016, DF-002-E017, DF-002-E020 | DF-002-F003, DF-001-F002, DF-002-F006 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Weakly. Admin APIs exist for skip or fail cycle, refund cases, incidents and payment-deadline extension, but the CMS has no page for them (SYS-F004). Overdue proof reviews have no owner. An expired return hold leaves clothes behind a refused door, with no flow-specific recovery. | DF-002-E013, DF-002-E017, DF-002-E018 | DF-002-F002, DF-001-F001, SYS-F004 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Make the locker handover a recorded, cycle-scoped sequence for both parties, each step with a door event, a notice and a stated deadline. Freeze the submitted schedule as the contract. | DF-002-E015, DF-002-E016, DF-002-E017 | DF-002-R01, DF-002-R02 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry, so runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-002). No DF-002 screen was reached. |
| Entry point | Home → *Services* tile, or the locker dashboard → *schedule services*. Then the services hub → *Dry Cleaning* card or *Learn more*. Push notices open the subscription detail. |
| Evidence still needed | An approved non-production backend. A fictional customer, and a fictional vendor with an approved dry-clean service: packages with and without return windows, ONE_TIME and weekly plans, served locations, and drop-off and return slots. A locker simulator or a test board. English and Arabic. These runs: proof upload and vendor review, expiry with a proof pending, late activation, a vendor status change without a door event, and collection after the grace period. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-015 | Figma | Unverified: Figma unavailable (D06); nodes Design 3922:230, 4327:373, 3550:466, 3476:97, 5335:1110, 5335:1111 and Sites 2506:911 kept | — | — | — | — |
| DS-015 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-015 | Flutter | [`servicesHubScreen` my_services.dart:33](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/my_services.dart#L33) | `servicesHubScreen` | 33 | The home *Services* tile opens the hub (UI-245) | DF-002-E001 |
| DS-015 | Flutter | [`_ComingSoonCard` services_hub_screen.dart:105-132](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L105-L132) | `_ComingSoonCard` | 105-132 | Breakfast card with *Popular*, dry-clean card, coming-soon card | DF-002-E001 |
| DS-015 | Flutter | [`_openPackages` services_hub_screen.dart:41-47](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L41-L47) | `_openPackages` | 41-47 | Tapping the card opens the package list for the service | DF-002-E001 |
| DS-015 | Flutter | [`_openHowItWorks` services_hub_screen.dart:49-55](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L49-L55) | `_openHowItWorks` | 49-55 | *Learn more* opens how-it-works | DF-002-E001 |
| DS-015 | Flutter | [`FeatureHelpButton` services_hub_screen.dart:185-188](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L185-L188) | `FeatureHelpButton` | 185-188 | Services help (UI-150) | DF-002-E001 |
| DS-015 | API | Not applicable: the hub cards are static | — | — | — | — |
| DS-016 | Flutter | [`service_how_dry_step1_title` service_how_it_works_screen.dart:40-66](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/how_it_works/service_how_it_works_screen.dart#L40-L66) | `service_how_dry_step1_title` | 40-66 | Four dry-clean steps | DF-002-E001 |
| DS-016 | Flutter | [`servicePackagesScreen` service_how_it_works_screen.dart:119-128](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/how_it_works/service_how_it_works_screen.dart#L119-L128) | `servicePackagesScreen` | 119-128 | *Continue* replaces the screen with the package list | DF-002-E001 |
| DS-016 | Flutter | [`service_how_dry_step3_body` en.json:2321-2329](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2321-L2329) | `service_how_dry_step3_body` | 2321-2329 | English steps: drop-off is step 2; approval and payment step 3 | DF-002-E001 |
| DS-016 | Flutter | [`service_how_dry_step3_body` ar.json:2321-2329](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L2321-L2329) | `service_how_dry_step3_body` | 2321-2329 | Arabic steps, same order | DF-002-E001 |
| DS-016 | Flutter | [`feature_help_services_steps` en.json:1217-1220](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1217-L1220) | `feature_help_services_steps` | 1217-1220 | Services help: steps, own locker location, choose drop-off and collection time | DF-002-E001 |
| DS-016 | Flutter | [`feature_help_services_steps` ar.json:1217-1220](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L1217-L1220) | `feature_help_services_steps` | 1217-1220 | Arabic help, same content | DF-002-E001 |
| DS-017 | Flutter | [`_CategoryChipsRow` service_packages_screen.dart:214-251](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/service_packages_screen.dart#L214-L251) | `_CategoryChipsRow` | 214-251 | *All* plus one chip per vendor category | DF-002-E002 |
| DS-017 | Flutter | [`categories` services_packages_bloc.dart:79-100](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/bloc/services_packages_bloc.dart#L79-L100) | `categories` | 79-100 | Chips and the first page load in parallel | DF-002-E002 |
| DS-017 | Flutter | [`ServicePackageCard` service_package_card.dart:13-127](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/widgets/service_package_card.dart#L13-L127) | `ServicePackageCard` | 13-127 | Name, vendor, description, price; a sold-out card cannot be opened | DF-002-E002 |
| DS-017 | Flutter | [`_TrustFooter` service_packages_screen.dart:341-418](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/service_packages_screen.dart#L341-L418) | `_TrustFooter` | 341-418 | Trusted Vendors, Pause Anytime, Cancel Anytime | DF-002-E002 |
| DS-017 | Flutter | [`includedItems` service_package_detail_screen.dart:227-240](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/service_package_detail_screen.dart#L227-L240) | `includedItems` | 227-240 | Included items listed as vendor text | DF-002-E002 |
| DS-017 | Flutter | [`_continueToSetup` service_package_detail_screen.dart:140-160](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/service_package_detail_screen.dart#L140-L160) | `_continueToSetup` | 140-160 | Package, add-ons and notes passed to setup | DF-002-E002 |
| DS-017 | API | [`getServicePackages` alababee_api.dart:1384-1385](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1384-L1385) | `getServicePackages` | 1384-1385 | Catalogue page | DF-002-E002 |
| DS-017 | API | [`getServicePackageDetail` alababee_api.dart:1401-1402](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1401-L1402) | `getServicePackageDetail` | 1401-1402 | Package detail | DF-002-E002 |
| DS-017 | Backend | [`listPackages` SubscriptionServiceCatalogController.kt:43-45](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceCatalogController.kt#L43-L45) | `listPackages` | 43-45 | Catalogue endpoint | DF-002-E002 |
| DS-017 | Backend | [`packageDetail` SubscriptionServiceCatalogController.kt:110-112](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceCatalogController.kt#L110-L112) | `packageDetail` | 110-112 | Detail endpoint | DF-002-E002 |
| DS-017 | Backend | [`includedItems` ServicePackage.kt:43-75](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServicePackage.kt#L43-L75) | `includedItems` | 43-75 | Care level, turnaround, price per occurrence, included items as strings, plans; no item limit | DF-002-E002 |
| DS-017 | Backend | [`DryCleanServiceType` SubscriptionEnums.kt:54-59](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L54-L59) | `DryCleanServiceType` | 54-59 | WASH, IRON, WASH_AND_IRON, PREMIUM_CARE | DF-002-E002 |
| DS-017 | DB | [`included_items` V80__subscription_services_vendor_setup.sql:46-62](../../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L46-L62) | `included_items` | 46-62 | Package table; included items are a JSON array of strings | DF-002-E002 |
| DS-017 | DB | [`dry_clean_service_type` V86__service_package_dry_clean_service_type.sql:1-6](../../local/source/3lababee-new/src/main/resources/db/migration/V86__service_package_dry_clean_service_type.sql#L1-L6) | `dry_clean_service_type` | 1-6 | Care-level column | DF-002-E002 |
| DS-017 | Backend | Search record: no item allowance or quantity (see DF-002-E003) | — | — | Completed search | DF-002-E003 |
| DS-018 | Flutter | [`dropoff` dry_clean_details_view.dart:35-46](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_details_view.dart#L35-L46) | `dropoff` | 35-46 | Drop-off locker picker | DF-002-E004 |
| DS-018 | Flutter | [`pickup` dry_clean_details_view.dart:48-59](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_details_view.dart#L48-L59) | `pickup` | 48-59 | Pick-up locker picker | DF-002-E004 |
| DS-018 | Flutter | [`subscription_setup_same_locker_hint` dry_clean_details_view.dart:61-71](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_details_view.dart#L61-L71) | `subscription_setup_same_locker_hint` | 61-71 | Same location allowed | DF-002-E004 |
| DS-018 | Flutter | [`ONE_TIME` dry_clean_details_view.dart:75-119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_details_view.dart#L75-L119) | `ONE_TIME` | 75-119 | One-Time when offered; Weekly; duration chips for weekly only | DF-002-E004 |
| DS-018 | Flutter | [`_onInit` subscription_setup_bloc.dart:111-166](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L111-L166) | `_onInit` | 111-166 | Served locations; error when none | DF-002-E004 |
| DS-018 | Flutter | [`_restrictToUserLocations` subscription_setup_bloc.dart:171-194](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L171-L194) | `_restrictToUserLocations` | 171-194 | Narrows to own locations; all served locations on failure | DF-002-E004 |
| DS-018 | Flutter | [`returnSlotSatisfied` subscription_setup_state.dart:178-209](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_state.dart#L178-L209) | `returnSlotSatisfied` | 178-209 | Step completeness rules | DF-002-E004 |
| DS-018 | Backend | [`SubscriptionDurationType` SubscriptionEnums.kt:61-75](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L61-L75) | `SubscriptionDurationType` | 61-75 | Dry clean: ONE_TIME, TWO_WEEKS, ONE_MONTH, TWO_MONTHS, THREE_MONTHS | DF-002-E004 |
| DS-018 | Backend | [`subscriptionMode` SubscriptionValidationService.kt:495-502](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L495-L502) | `subscriptionMode` | 495-502 | Mode and plan must agree | DF-002-E004 |
| DS-018 | Backend | [`lockerSubscriptionRequired` SubscriptionValidationService.kt:116-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L116-L120) | `lockerSubscriptionRequired` | 116-120 | No own locker needed | DF-002-E004 |
| DS-019 | Flutter | [`startDate` dry_clean_setup_view.dart:56-68](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_setup_view.dart#L56-L68) | `startDate` | 56-68 | Start date | DF-002-E005 |
| DS-019 | Flutter | [`subscription_setup_dropoff_days_hint` dry_clean_setup_view.dart:70-88](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_setup_view.dart#L70-L88) | `subscription_setup_dropoff_days_hint` | 70-88 | Multi-select drop-off days | DF-002-E005 |
| DS-019 | Flutter | [`_onToggleDeliveryDay` subscription_setup_bloc.dart:300-321](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L300-L321) | `_onToggleDeliveryDay` | 300-321 | Days toggled in a set | DF-002-E005 |
| DS-019 | Flutter | [`slot` dry_clean_setup_view.dart:90-109](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_setup_view.dart#L90-L109) | `slot` | 90-109 | Drop-off window | DF-002-E005 |
| DS-019 | Flutter | [`returnSlot` dry_clean_setup_view.dart:110-132](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_setup_view.dart#L110-L132) | `returnSlot` | 110-132 | Collection window when the package defines return windows | DF-002-E005 |
| DS-019 | Flutter | [`subscription_setup_estimated_return_body` dry_clean_setup_view.dart:155-191](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_setup_view.dart#L155-L191) | `subscription_setup_estimated_return_body` | 155-191 | Estimated-return pill | DF-002-E005 |
| DS-019 | Flutter | [`subscription_setup_dropoff_days_hint` en.json:3354](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3354) | `subscription_setup_dropoff_days_hint` | 3354 | "You can choose more than one day" | DF-002-E005 |
| DS-019 | Flutter | [`subscription_setup_return_slot` en.json:2601-2626](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2601-L2626) | `subscription_setup_return_slot` | 2601-2626 | Mode captions, return estimate, collection time label | DF-002-E005 |
| DS-019 | Backend | [`effectiveDeliveryDays` SubscriptionValidationService.kt:582-592](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L582-L592) | `effectiveDeliveryDays` | 582-592 | Several weekdays accepted for dry cleaning | DF-002-E005 |
| DS-019 | Backend | [`ONE_TIME` CycleGenerationService.kt:59-69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleGenerationService.kt#L59-L69) | `ONE_TIME` | 59-69 | One-time: first occurrence of each selected day | DF-002-E005 |
| DS-019 | Backend | [`buildPlan` CycleGenerationService.kt:120-153](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleGenerationService.kt#L120-L153) | `buildPlan` | 120-153 | Return: first return window at or after drop-off end plus hours, on a working day | DF-002-E005 |
| DS-019 | Backend | [`effectiveHours` DryCleanTurnaround.kt:14-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/DryCleanTurnaround.kt#L14-L26) | `effectiveHours` | 14-26 | Package hours, service fallback, 1 to 720 | DF-002-E005 |
| DS-019 | Backend | [`resolveReturnHours` SubscriptionValidationService.kt:366-369](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L366-L369) | `resolveReturnHours` | 366-369 | Reads the current package | DF-002-E005 |
| DS-019 | Backend | [`estimatedReturnHours` ServicePackage.kt:48-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServicePackage.kt#L48-L55) | `estimatedReturnHours` | 48-55 | Turnaround per package | DF-002-E005 |
| DS-019 | DB | [`estimated_return_hours` V126__service_package_return_hours.sql:15-16](../../local/source/3lababee-new/src/main/resources/db/migration/V126__service_package_return_hours.sql#L15-L16) | `estimated_return_hours` | 15-16 | Package turnaround column | DF-002-E005 |
| DS-020 | Flutter | [`_onValidate` subscription_setup_bloc.dart:372-421](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L372-L421) | `_onValidate` | 372-421 | Server validation on entering review | DF-002-E006 |
| DS-020 | Flutter | [`canSubmit` subscription_setup_state.dart:218-226](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_state.dart#L218-L226) | `canSubmit` | 218-226 | Submit gating; validity flag not checked | DF-002-E006 |
| DS-020 | Flutter | [`lockerSubscriptionRequired` setup_review_view.dart:72-97](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/setup_review_view.dart#L72-L97) | `lockerSubscriptionRequired` | 72-97 | Review blockers | DF-002-E007 |
| DS-020 | Flutter | [`_dryCleanRows` setup_review_view.dart:143-206](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/setup_review_view.dart#L143-L206) | `_dryCleanRows` | 143-206 | Review rows; no collection window | DF-002-E007 |
| DS-020 | Flutter | [`setupQuotedTotalLabel` setup_review_view.dart:292-298](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/setup_review_view.dart#L292-L298) | `setupQuotedTotalLabel` | 292-298 | Total from the server quote | DF-002-E007 |
| DS-020 | Flutter | [`estimatedDryCleanDropoffs` setup_review_view.dart:301-302](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/setup_review_view.dart#L301-L302) | `estimatedDryCleanDropoffs` | 301-302 | Device estimate of drop-offs | DF-002-E007 |
| DS-020 | Flutter | [`subscription_review_total_dropoffs` en.json:2561-2573](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2561-L2573) | `subscription_review_total_dropoffs` | 2561-2573 | Review labels, payment and policy notes | DF-002-E007 |
| DS-020 | API | [`validateServiceSubscription` alababee_api.dart:1407-1408](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1407-L1408) | `validateServiceSubscription` | 1407-1408 | `POST .../validate` | DF-002-E006 |
| DS-020 | Backend | [`validate` ServiceSubscriptionController.kt:50-58](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L50-L58) | `validate` | 50-58 | Validation endpoint | DF-002-E006 |
| DS-020 | Backend | [`validate` SubscriptionValidationService.kt:94-186](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L94-L186) | `validate` | 94-186 | Coverage, locker online, duplicate, plans, conflicts, quote | DF-002-E006 |
| DS-020 | Backend | [`checkCycleAvailability` SubscriptionValidationService.kt:285-358](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L285-L358) | `checkCycleAvailability` | 285-358 | Drop-off: free compartment and capacity per slot; return: free compartment only | DF-002-E006 |
| DS-020 | Backend | [`buildCyclePlans` SubscriptionValidationService.kt:371-407](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L371-L407) | `buildCyclePlans` | 371-407 | Plans with the return configuration | DF-002-E006 |
| DS-020 | Backend | [`applySlotOverrides` SubscriptionValidationService.kt:413-463](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L413-L463) | `applySlotOverrides` | 413-463 | Skip or move a cycle | DF-002-E006 |
| DS-020 | Backend | [`collectFieldErrors` SubscriptionValidationService.kt:469-554](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L469-L554) | `collectFieldErrors` | 469-554 | Field rules, including the required return window | DF-002-E006 |
| DS-020 | Backend | [`quote` SubscriptionValidationService.kt:571-574](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L571-L574) | `quote` | 571-574 | Occurrences x (price + add-ons) | DF-002-E006 |
| DS-021 | Flutter | [`_buildCta` subscription_setup_screen.dart:204-225](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart#L204-L225) | `_buildCta` | 204-225 | *Submit Request* | DF-002-E008 |
| DS-021 | Flutter | [`_showSubmitConfirmation` subscription_setup_screen.dart:229-240](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart#L229-L240) | `_showSubmitConfirmation` | 229-240 | Confirmation dialog | DF-002-E008 |
| DS-021 | Flutter | [`subscription_review_policy_note` subscription_setup_screen.dart:294-301](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart#L294-L301) | `subscription_review_policy_note` | 294-301 | Fixed policy sentence | DF-002-E008 |
| DS-021 | Flutter | [`_submitAttemptId` subscription_setup_bloc.dart:37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L37) | `_submitAttemptId` | 37 | Idempotency key per wizard session | DF-002-E008 |
| DS-021 | Flutter | [`_onSubmit` subscription_setup_bloc.dart:423-496](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L423-L496) | `_onSubmit` | 423-496 | Submission, replay and conflict handling | DF-002-E008 |
| DS-021 | Flutter | [`buildDraftBody` subscription_setup_bloc.dart:500-551](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L500-L551) | `buildDraftBody` | 500-551 | Request body; no policy reference | DF-002-E008 |
| DS-021 | Flutter | [`SubscriptionSubmittedScreen` subscription_submitted_screen.dart:12-120](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_submitted_screen.dart#L12-L120) | `SubscriptionSubmittedScreen` | 12-120 | Waiting screen with *Back to Services* | DF-002-E008 |
| DS-021 | Flutter | [`subscription_submitted_title` en.json:2655-2659](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2655-L2659) | `subscription_submitted_title` | 2655-2659 | Waiting copy | DF-002-E008 |
| DS-021 | API | [`submitServiceSubscription` alababee_api.dart:1413-1414](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1413-L1414) | `submitServiceSubscription` | 1413-1414 | Submit endpoint | DF-002-E008 |
| DS-021 | Backend | [`submit` ServiceSubscriptionController.kt:60-70](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L60-L70) | `submit` | 60-70 | Idempotency-Key header | DF-002-E008 |
| DS-021 | Backend | [`submit` SubscriptionRequestService.kt:67-147](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L67-L147) | `submit` | 67-147 | Replay, quote stored, approval deadline, pushes | DF-002-E008 |
| DS-021 | Backend | [`assertSubmittable` SubscriptionValidationService.kt:192-279](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L192-L279) | `assertSubmittable` | 192-279 | Sold out, inactive, conflicts, duplicate; quote from plans after overrides | DF-002-E006 |
| DS-021 | Backend | [`quotedTotalPrice` ServiceSubscription.kt:108-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L108-L110) | `quotedTotalPrice` | 108-110 | Server-computed price | DF-002-E008 |
| DS-021 | Backend | [`idempotencyKey` ServiceSubscription.kt:156-162](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L156-L162) | `idempotencyKey` | 156-162 | Stored key | DF-002-E008 |
| DS-021 | DB | [`service_subscriptions` V81__service_subscriptions.sql:5-50](../../local/source/3lababee-new/src/main/resources/db/migration/V81__service_subscriptions.sql#L5-L50) | `service_subscriptions` | 5-50 | Request table | DF-002-E008 |
| DS-022 | Backend | Search record: no store policy field, version or acceptance in the backend, migrations or app (see DF-002-E009) | — | — | Completed search | DF-002-E009 |
| DS-022 | Flutter | [`subscription_review_policy_note` en.json:2565-2566](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2565-L2566) | `subscription_review_policy_note` | 2565-2566 | Payment note and fixed policy sentence | DF-002-E008 |
| DS-022 | Backend | [`cancel` ServiceSubscriptionController.kt:104-113](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L104-L113) | `cancel` | 104-113 | Customer cancel endpoint | DF-002-E018 |
| DS-022 | Backend | [`cancel` SubscriptionRequestService.kt:190-247](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L190-L247) | `cancel` | 190-247 | Stage by status; scheduled cycles released; no refund record | DF-002-E018 |
| DS-022 | Backend | [`expireApprovals` SubscriptionServiceScheduledJobs.kt:64-89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L64-L89) | `expireApprovals` | 64-89 | Approval expiry and vendor reminder | DF-002-E013 |
| DS-023 | Flutter | [`VendorRequestsScreen` vendor_requests_screen.dart:20](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart#L20) | `VendorRequestsScreen` | 20 | Vendor request tabs (UI-040; DF-006) | DF-002-E010 |
| DS-023 | Flutter | [`VendorRequestAcceptConflicts` vendor_request_detail_screen.dart:25-49](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart#L25-L49) | `VendorRequestAcceptConflicts` | 25-49 | Accept conflict dialog; reason required on reject | DF-002-E010 |
| DS-023 | Flutter | [`AcceptVendorRequestEvent` vendor_request_detail_screen.dart:374-392](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart#L374-L392) | `AcceptVendorRequestEvent` | 374-392 | Accept and Reject buttons (UI-041) | DF-002-E010 |
| DS-023 | Backend | [`requestDetail` VendorDecisionService.kt:74-143](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L74-L143) | `requestDetail` | 74-143 | Vendor view: customer name and phone, locations, schedule preview | DF-002-E010 |
| DS-023 | Backend | [`accept` VendorDecisionService.kt:149-198](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L149-L198) | `accept` | 149-198 | Lock, deadline, rebuild, hold, payment deadline, push | DF-002-E010 |
| DS-023 | Backend | [`reject` VendorDecisionService.kt:200-233](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L200-L233) | `reject` | 200-233 | Reason required | DF-002-E010 |
| DS-023 | Backend | [`regeneratePlans` VendorDecisionService.kt:265-297](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L265-L297) | `regeneratePlans` | 265-297 | Request rebuilt without overrides; current package read | DF-002-E010 |
| DS-023 | Backend | [`slotOverrides` SubscriptionDtos.kt:43](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/dto/SubscriptionDtos.kt#L43) | `slotOverrides` | 43 | Overrides exist only in request DTOs (search) | DF-002-E010 |
| DS-023 | Backend | [`ensureReservations` CycleReservationOrchestrator.kt:44-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L44-L106) | `ensureReservations` | 44-106 | Holds for drop-off and return legs | DF-002-E010 |
| DS-023 | Backend | [`createSubscriptionCycleReservation` ReservationService.kt:236-251](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L236-L251) | `createSubscriptionCycleReservation` | 236-251 | Existing ACTIVE hold per (cycle, leg) reused | DF-002-E010 |
| DS-023 | External | [`SUBSCRIPTION_ACCEPTED_PAYMENT_REQUIRED` AppPushEventType.kt:125](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L125) | `SUBSCRIPTION_ACCEPTED_PAYMENT_REQUIRED` | 125 | Acceptance push, subscription route | DF-002-E010 |
| DS-023 | External | [`deliver` SubscriptionPushDispatcher.kt:36-69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/notifications/SubscriptionPushDispatcher.kt#L36-L69) | `deliver` | 36-69 | Outbox delivery with retry | DF-002-E011 |
| DS-023 | Flutter | [`serviceSubscriptionDetailScreen` notification_navigation.dart:222-231](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L222-L231) | `serviceSubscriptionDetailScreen` | 222-231 | Push opens the subscription detail | DF-002-E011 |
| DS-023 | Flutter | [`_showsPaymentRequiredLayout` subscription_detail_screen.dart:41-49](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart#L41-L49) | `_showsPaymentRequiredLayout` | 41-49 | Payment layout while payment or re-upload is expected | DF-002-E011 |
| DS-023 | Flutter | [`PaymentRequiredView` subscription_detail_screen.dart:197-237](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart#L197-L237) | `PaymentRequiredView` | 197-237 | Deadline and upload wiring | DF-002-E011 |
| DS-023 | Flutter | [`_amountText` payment_required_view.dart:40-46](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L40-L46) | `_amountText` | 40-46 | Amount from the stored quote | DF-002-E011 |
| DS-023 | Flutter | [`DeadlineCountdown` payment_required_view.dart:93-130](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L93-L130) | `DeadlineCountdown` | 93-130 | Countdown and upload box | DF-002-E011 |
| DS-023 | Flutter | [`subscription_payment_exact_amount_warning` payment_required_view.dart:260-275](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L260-L275) | `subscription_payment_exact_amount_warning` | 260-275 | Exact-amount warning | DF-002-E011 |
| DS-023 | Flutter | [`_BankDetailsFigmaCard` payment_required_view.dart:637-704](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L637-L704) | `_BankDetailsFigmaCard` | 637-704 | Bank name, holder, IBAN, account number, note | DF-002-E011 |
| DS-023 | Flutter | [`Clipboard` payment_required_view.dart:716-720](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L716-L720) | `Clipboard` | 716-720 | Copy action | DF-002-E011 |
| DS-023 | API | [`getServiceSubscriptionDetail` alababee_api.dart:1426-1427](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1426-L1427) | `getServiceSubscriptionDetail` | 1426-1427 | Detail endpoint | DF-002-E011 |
| DS-023 | Backend | [`detail` ServiceSubscriptionController.kt:82-90](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L82-L90) | `detail` | 82-90 | Detail endpoint | DF-002-E011 |
| DS-023 | Backend | [`bankDetailsIfPayable` SubscriptionServiceMappers.kt:591-598](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L591-L598) | `bankDetailsIfPayable` | 591-598 | Bank details only while payable, from the live vendor service | DF-002-E011 |
| DS-024 | Flutter | [`_onUploadProof` subscription_detail_bloc.dart:129-170](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart#L129-L170) | `_onUploadProof` | 129-170 | Pick image, generic upload, proof URL | DF-002-E012 |
| DS-024 | API | [`uploadFiles` alababee_api.dart:828-830](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L828-L830) | `uploadFiles` | 828-830 | Generic upload (SYS-F014) | DF-002-E012 |
| DS-024 | API | [`uploadServicePaymentProof` alababee_api.dart:1432-1433](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1432-L1433) | `uploadServicePaymentProof` | 1432-1433 | Proof endpoint | DF-002-E012 |
| DS-024 | Backend | [`uploadProof` ServiceSubscriptionController.kt:92-102](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L92-L102) | `uploadProof` | 92-102 | Proof endpoint | DF-002-E012 |
| DS-024 | Backend | [`upload` PaymentProofService.kt:46-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L46-L106) | `upload` | 46-106 | Any non-blank URL; owner, status, deadline; deadline not extended | DF-002-E012 |
| DS-024 | Backend | [`pendingReviews` PaymentProofService.kt:112-136](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L112-L136) | `pendingReviews` | 112-136 | Vendor queue | DF-002-E012 |
| DS-024 | Backend | [`confirm` PaymentProofService.kt:143-172](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L143-L172) | `confirm` | 143-172 | Vendor confirms, then activation | DF-002-E012 |
| DS-024 | Backend | [`reject` PaymentProofService.kt:174-218](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L174-L218) | `reject` | 174-218 | Stays in verification; re-upload until the deadline | DF-002-E012 |
| DS-024 | Flutter | [`VendorPaymentReviewsScreen` vendor_payment_reviews_screen.dart:16](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_reviews_screen.dart#L16) | `VendorPaymentReviewsScreen` | 16 | Vendor proof queue (UI-042; DF-006) | DF-002-E012 |
| DS-024 | Flutter | [`_confirmRequestNewProof` vendor_payment_review_detail_screen.dart:254-299](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_review_detail_screen.dart#L254-L299) | `_confirmRequestNewProof` | 254-299 | *Request New Proof* is a reject with a reason code | DF-002-E012 |
| DS-024 | Backend | [`expirePayments` SubscriptionServiceScheduledJobs.kt:91-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L91-L104) | `expirePayments` | 91-104 | Selects PAYMENT_REQUIRED and PAYMENT_VERIFICATION past the deadline | DF-002-E013 |
| DS-024 | Backend | [`expireOne` SubscriptionJobWorkers.kt:35-64](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionJobWorkers.kt#L35-L64) | `expireOne` | 35-64 | EXPIRED, cycles released, pushes; no refund case | DF-002-E013 |
| DS-024 | Backend | [`retryActivations` SubscriptionServiceScheduledJobs.kt:106-126](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L106-L126) | `retryActivations` | 106-126 | Activation retry | DF-002-E013 |
| DS-024 | Backend | [`activate` SubscriptionActivationService.kt:79-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionActivationService.kt#L79-L135) | `activate` | 79-135 | Shift overdue cycles, ensure holds, ACTIVE, push | DF-002-E013 |
| DS-024 | Backend | [`shiftStaleCyclesForward` SubscriptionActivationService.kt:176-195](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionActivationService.kt#L176-L195) | `shiftStaleCyclesForward` | 176-195 | Whole-week shift of both legs; other cycles not checked | DF-002-E013 |
| DS-024 | Backend | [`findActiveByServiceCycleIdAndReservationType` LockerReservationRepository.kt:345-358](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/repo/LockerReservationRepository.kt#L345-L358) | `findActiveByServiceCycleIdAndReservationType` | 345-358 | Hold reuse query has no window filter | DF-002-E010 |
| DS-024 | Backend | [`PAYMENT_VERIFICATION` SubscriptionStateMachine.kt:12-47](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionStateMachine.kt#L12-L47) | `PAYMENT_VERIFICATION` | 12-47 | Subscription transitions | DF-002-E013 |
| DS-024 | External | [`SUBSCRIPTION_CYCLE_RETURN_READY` AppPushEventType.kt:124-165](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L124-L165) | `SUBSCRIPTION_CYCLE_RETURN_READY` | 124-165 | Subscription push catalogue | DF-002-E014 |
| DS-024 | DB | [`subscription_payment_proofs` V81__service_subscriptions.sql:62-75](../../local/source/3lababee-new/src/main/resources/db/migration/V81__service_subscriptions.sql#L62-L75) | `subscription_payment_proofs` | 62-75 | Proof table | DF-002-E012 |
| DS-184 | Figma | Unverified: Figma unavailable (D06); note 3510:233 kept; no deposit screen designed | — | — | — | — |
| DS-184 | Backend | [`SERVICE_RETURN` CycleReservationOrchestrator.kt:54-72](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L54-L72) | `SERVICE_RETURN` | 54-72 | Drop-off hold for the customer, drop-off window only | DF-002-E015 |
| DS-184 | Backend | [`doorOpenScope` VendorOperationsService.kt:381-397](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L381-L397) | `doorOpenScope` | 381-397 | Comment: the customer's first deposit uses the reservation path | DF-002-E015 |
| DS-184 | Backend | [`openLockerForSubscriptionUser` LockerService.kt:1132-1148](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L1132-L1148) | `openLockerForSubscriptionUser` | 1132-1148 | Generic holder open | DF-002-E015 |
| DS-184 | Backend | [`forReservation` LockerDoorOpening.kt:68-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpening.kt#L68-L91) | `forReservation` | 68-91 | SERVICE_RETURN means a sender deposit for the holder | DF-002-E015 |
| DS-184 | Backend | [`CycleDto` SubscriptionDtos.kt:147-166](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/dto/SubscriptionDtos.kt#L147-L166) | `CycleDto` | 147-166 | No locker and no drop-off code in the cycle data | DF-002-E015 |
| DS-184 | Flutter | [`canUnlockCycle` subscription_status_helpers.dart:359-382](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_status_helpers.dart#L359-L382) | `canUnlockCycle` | 359-382 | *Unlock* only for DELIVERED | DF-002-E015 |
| DS-184 | Flutter | [`isServiceLeg` customer_order_flow.dart:194-216](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/customer_order_flow.dart#L194-L216) | `isServiceLeg` | 194-216 | A service-leg row opens the subscription detail, not a door | DF-002-E015 |
| DS-184 | Flutter | [`isServiceLeg` locker_reservation_tile.dart:111-131](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/widget/locker_reservation_tile.dart#L111-L131) | `isServiceLeg` | 111-131 | Service-leg row: headline and hint, no open action | DF-002-E015 |
| DS-184 | Flutter | [`isServiceLeg` user_locker_reservation.dart:71-85](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/user_locker_reservation/user_locker_reservation.dart#L71-L85) | `isServiceLeg` | 71-85 | Service-leg detection | DF-002-E015 |
| DS-184 | Flutter | [`service_locker_reservation_hint` en.json:2332](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2332) | `service_locker_reservation_hint` | 2332 | "Open it from My subscriptions." | DF-002-E015 |
| DS-184 | Flutter | [`openSubscriptionLockerDoor` subscription_locker_open_helper.dart:9-60](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/subscription_locker_open_helper.dart#L9-L60) | `openSubscriptionLockerDoor` | 9-60 | Generic door helper; callers are gift and QR screens only | DF-002-E015 |
| DS-184 | API | [`openSubscriptionLocker` alababee_api.dart:1041-1046](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1041-L1046) | `openSubscriptionLocker` | 1041-1046 | Generic open; not called for service legs | DF-002-E015 |
| DS-184 | Backend | [`updateCycleStatus` VendorOperationsService.kt:144-170](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L144-L170) | `updateCycleStatus` | 144-170 | Ownership and reason checks only | DF-002-E016 |
| DS-184 | Backend | [`assertNoAgentIsCarryingIt` VendorOperationsService.kt:182-194](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L182-L194) | `assertNoAgentIsCarryingIt` | 182-194 | Blocked only while a captain is out | DF-002-E016 |
| DS-184 | Backend | [`IN_PROGRESS` VendorOperationsService.kt:219-223](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L219-L223) | `IN_PROGRESS` | 219-223 | Collected: drop-off hold completed, no push | DF-002-E016 |
| DS-184 | Backend | [`vendorBlocker` ServiceCycleLockerAccessPolicy.kt:33-81](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/ServiceCycleLockerAccessPolicy.kt#L33-L81) | `vendorBlocker` | 33-81 | Vendor door rules: leg, operational date, captain, active hold | DF-002-E016 |
| DS-184 | Backend | [`DELIVERED` ServiceCycleDeliveryService.kt:63-74](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L63-L74) | `DELIVERED` | 63-74 | Declared intent: transitions follow the agent's door and goods | DF-002-E016 |
| DS-184 | Backend | [`confirmPickup` ServiceCycleDeliveryService.kt:297-336](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L297-L336) | `confirmPickup` | 297-336 | Captain: door first, photo; push only for deposit legs | DF-002-E016 |
| DS-184 | Flutter | [`_primaryAction` operation_cycle_card.dart:104-119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart#L104-L119) | `_primaryAction` | 104-119 | Vendor *Collected* and *Returned* buttons | DF-002-E016 |
| DS-184 | API | [`updateVendorCycleStatus` alababee_api.dart:1595-1596](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1595-L1596) | `updateVendorCycleStatus` | 1595-1596 | Vendor status endpoint | DF-002-E016 |
| DS-184 | DB | [`service_cycle_id` V83__locker_reservations_service_cycles.sql:1-10](../../local/source/3lababee-new/src/main/resources/db/migration/V83__locker_reservations_service_cycles.sql#L1-L10) | `service_cycle_id` | 1-10 | Cycle holds in the shared reservation table | DF-002-E016 |
| DS-184 | DB | [`service_cycles` V81__service_subscriptions.sql:76-101](../../local/source/3lababee-new/src/main/resources/db/migration/V81__service_subscriptions.sql#L76-L101) | `service_cycles` | 76-101 | Cycle table | DF-002-E016 |
| DS-184 | External | Unverified: the locker gateway behind `lockerClient.openLocker` was not traced further, and no live board was contacted | — | — | — | — |
| DS-185 | Backend | [`SUBSCRIPTION_CYCLE_RETURN_READY` VendorOperationsService.kt:225-232](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L225-L232) | `SUBSCRIPTION_CYCLE_RETURN_READY` | 225-232 | *Clothes ready* push on DELIVERED | DF-002-E016 |
| DS-185 | Backend | [`applyCycleTransition` VendorOperationsService.kt:202-260](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L202-L260) | `applyCycleTransition` | 202-260 | Shared transition; FAILED releases holds without a push | DF-002-E016 |
| DS-185 | Backend | [`complete` ServiceCycleDeliveryService.kt:399-451](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt#L399-L451) | `complete` | 399-451 | Captain deposit: door opened and photo required | DF-002-E016 |
| DS-185 | Flutter | [`accessCode` subscription_cycles_list.dart:382-396](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/subscription_cycles_list.dart#L382-L396) | `accessCode` | 382-396 | Access code shown on a DELIVERED cycle | DF-002-E017 |
| DS-185 | Flutter | [`canUnlockCycle` subscription_cycles_list.dart:285](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/subscription_cycles_list.dart#L285) | `canUnlockCycle` | 285 | *Unlock* action gating | DF-002-E017 |
| DS-185 | Flutter | [`_onUnlockCycle` subscription_detail_bloc.dart:298-320](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart#L298-L320) | `_onUnlockCycle` | 298-320 | Unlock call, droppable | DF-002-E017 |
| DS-185 | API | [`unlockServiceCycle` alababee_api.dart:1467-1468](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1467-L1468) | `unlockServiceCycle` | 1467-1468 | Cycle unlock endpoint | DF-002-E017 |
| DS-185 | Backend | [`unlock` ServiceSubscriptionController.kt:147-161](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L147-L161) | `unlock` | 147-161 | Customer path, optional leg | DF-002-E017 |
| DS-185 | Backend | [`unlockForCycle` VendorOperationsService.kt:272-425](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L272-L425) | `unlockForCycle` | 272-425 | Customer branch: owner, DELIVERED, RETURN leg | DF-002-E017 |
| DS-185 | Backend | [`RESERVATION_NOT_ACTIVE` VendorOperationsService.kt:369-374](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L369-L374) | `RESERVATION_NOT_ACTIVE` | 369-374 | Door refused when the hold is not ACTIVE | DF-002-E017 |
| DS-185 | Backend | [`COMPLETED` VendorOperationsService.kt:407-422](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L407-L422) | `COMPLETED` | 407-422 | Successful collection completes hold and cycle | DF-002-E017 |
| DS-185 | Backend | [`customerFinalCollectionLeg` ServiceCycleLockerAccessPolicy.kt:49-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/ServiceCycleLockerAccessPolicy.kt#L49-L50) | `customerFinalCollectionLeg` | 49-50 | The customer's only door action is the RETURN leg | DF-002-E017 |
| DS-185 | Backend | [`expireElapsedReservations` LockerReservationExpiryJob.kt:20-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerReservationExpiryJob.kt#L20-L66) | `expireElapsedReservations` | 20-66 | Every ACTIVE hold expired after window plus grace | DF-002-E017 |
| DS-185 | Backend | [`collectionGraceHours` LockerPickupProperties.kt:10-20](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/config/LockerPickupProperties.kt#L10-L20) | `collectionGraceHours` | 10-20 | Default 48 hours, then an operations matter | DF-002-E017 |
| DS-185 | Backend | [`completeIfEnded` SubscriptionLifecycleService.kt:214-238](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L214-L238) | `completeIfEnded` | 214-238 | An open DELIVERED cycle blocks completion | DF-002-E017 |
| DS-185 | Backend | [`detail` SubscriptionRequestService.kt:166-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L166-L184) | `detail` | 166-184 | Owner check; access code only when DELIVERED | DF-002-E017 |
| DS-185 | Backend | [`DELIVERED` SubscriptionStateMachine.kt:87-92](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionStateMachine.kt#L87-L92) | `DELIVERED` | 87-92 | Dry-clean cycle path | DF-002-E016 |
| All | CMS | Not found: a search of the CMS snapshot `src/` for the subscription-services admin paths and refund cases found no client (SYS-F004) | — | — | No operator page | DF-002-E018 |
| All | Backend | [`openRefundCase` SubscriptionServiceAdminOpsController.kt:41-208](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceAdminOpsController.kt#L41-L208) | `openRefundCase` | 41-208 | Admin API: skip or fail cycle, refund cases, incidents | DF-002-E018 |
| All | Backend | [`executeAction` SubscriptionServiceAdminController.kt:156-169](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceAdminController.kt#L156-L169) | `executeAction` | 156-169 | Admin actions endpoint | DF-002-E018 |
| All | Backend | [`EXTEND_PAYMENT_DEADLINE` SubscriptionEnums.kt:166-177](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L166-L177) | `EXTEND_PAYMENT_DEADLINE` | 166-177 | Admin action codes | DF-002-E018 |
| All | Backend | [`pause` SubscriptionLifecycleService.kt:50-82](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L50-L82) | `pause` | 50-82 | Pause from ACTIVE only | DF-002-E018 |
| All | Backend | [`releaseCycles` CycleReservationOrchestrator.kt:113-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L113-L121) | `releaseCycles` | 113-121 | Only SCHEDULED cycles released | DF-002-E018 |
| All | Backend | [`customerPhone` VendorDecisionService.kt:93-100](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L93-L100) | `customerPhone` | 93-100 | Full phone in the vendor's request view | DF-002-E019 |
| All | Backend | [`customerPhone` VendorOperationsService.kt:476-483](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L476-L483) | `customerPhone` | 476-483 | Full phone in the operations plan | DF-002-E019 |
| All | Backend | [`customerPhone` PaymentProofService.kt:126-127](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L126-L127) | `customerPhone` | 126-127 | Full phone in the proof queue | DF-002-E019 |
| All | Backend | [`requireUser` ServiceSubscriptionController.kt:163-164](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L163-L164) | `requireUser` | 163-164 | Identity from the token; none refused | DF-002-E020 |
| All | Backend | [`requireOwned` SubscriptionRequestService.kt:294-302](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L294-L302) | `requireOwned` | 294-302 | Customer owner check | DF-002-E020 |
| All | Backend | [`assertVendorOwns` VendorOperationsService.kt:540-545](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L540-L545) | `assertVendorOwns` | 540-545 | Vendor ownership check | DF-002-E020 |
| All | Backend | [`loadForReview` PaymentProofService.kt:220-234](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L220-L234) | `loadForReview` | 220-234 | Vendor ownership for proof review | DF-002-E020 |
| All | Backend | [`Version` ServiceSubscription.kt:170-172](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L170-L172) | `Version` | 170-172 | Optimistic version column | DF-002-E020 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 No served location, or no own locker at a served location | DS-018 | Precondition | Source-derived | Not designed. The help says an own locker location is needed. | No served location: an error state. If the own-locker lookup fails, all served locations are offered. The server needs no own locker. | Partially Collected | DF-002-E004 | — |
| NS-2 Package sold out or inactive | DS-017, DS-021 | Validation | Source-derived | The customer cannot buy it | The card cannot be opened. Submission is refused with SOLD_OUT or INACTIVE. | Partially Collected | DF-002-E002, DF-002-E006 | — |
| NS-3 Drop-off capacity full or no free compartment | DS-020 | Capacity | Source-derived | Not designed (Q-010) | Per-cycle conflicts. The customer may skip or move a cycle, and the quote follows. Acceptance later drops the fix. | Partially Collected | DF-002-E006, DF-002-E010 | DF-001-F002 |
| NS-4 Vendor return capacity | DS-020 | Capacity | Source-derived | Not designed (Q-010) | The return leg checks only a free compartment at the pick-up location; there is no vendor return capacity. | Partially Collected | DF-002-E006 | — |
| NS-5 Package with no return windows | DS-019 | Configuration | Source-derived | The customer can book or is told why not | The device hides the picker and lets the customer continue. The server requires a return window, so validation fails and submission is refused. | Partially Collected | DF-002-E005, DF-002-E006 | — |
| NS-6 Several drop-off days, or one-time with several days | DS-019 | Validation | Source-derived | One weekly drop-off day; one-time is a single drop-off | Accepted; one drop-off on each chosen day | Verified | DF-002-E005 | DF-002-F004 |
| NS-7 Double tap or retry on submit | DS-021 | Concurrency | Source-derived | One request | A droppable handler and an idempotency key per wizard session; the server replays | Partially Collected | DF-002-E008 | — |
| NS-8 Network loss or timeout on submit | DS-021 | Offline | Source-derived | Retry without duplicates | An error is shown. A retry reuses the key, and the server replays or creates the request once. | Partially Collected | DF-002-E008 | — |
| NS-9 Duplicate active subscription | DS-020 | Validation | Source-derived | Not designed | A warning; acknowledgement required before submission | Partially Collected | DF-002-E006 | — |
| NS-10 Vendor does not respond | DS-022, DS-023 | Timeout | Source-derived | Not designed | Vendor reminder before the deadline. Then EXPIRED, with customer and vendor pushes. | Partially Collected | DF-002-E013 | — |
| NS-11 Vendor rejects | DS-023 | Rejection | Source-derived | Customer informed | REJECTED with a required reason and a push | Partially Collected | DF-002-E010 | — |
| NS-12 A compartment taken between validation and acceptance | DS-023 | Concurrency | Source-derived | Vendor and customer informed | The acceptance rolls back with SLOT_CONFLICT. The vendor sees a conflict dialog, and the request stays pending until expiry. | Partially Collected | DF-002-E010 | DF-001-F002 |
| NS-13 Payment window lapses before upload | DS-024 | Timeout | Source-derived | Request ends; holds released | EXPIRED, cycles cancelled and holds released, pushes to both | Partially Collected | DF-002-E013 | — |
| NS-14 Payment window lapses while a proof awaits review | DS-024 | Timeout | Source-derived | Proposed (Q-003 option C): a pending proof stops the clock; the review is escalated | EXPIRED with the proof pending; no refund record | Verified | DF-002-E012, DF-002-E013 | DF-001-F001 |
| NS-15 Receipt rejected or new proof requested | DS-024 | Retry | Source-derived | Q-003 draft: a new-proof request reopens the window | Stays in verification; re-upload only until the original deadline (DF-008-F001 class) | Partially Collected | DF-002-E012 | — |
| NS-16 Proof URL not from the upload, or another person's receipt | DS-024 | Permission | Source-derived | Only the customer's uploaded file | Any non-blank URL is accepted (DF-008-F002); receipts are publicly served (SYS-F014) | Partially Collected | DF-002-E012 | — (DF-008-F002, SYS-F014) |
| NS-17 Cancellation before approval | DS-022 | Cancellation | Source-derived | Not designed | CANCELLED, stage BEFORE_APPROVAL; vendor push with the reason | Partially Collected | DF-002-E018 | — |
| NS-18 Cancellation during verification after paying | DS-024 | Cancellation | Source-derived | Q-008: refund recorded | Recorded as BEFORE_PAYMENT; no refund case | Partially Collected | DF-002-E018 | — |
| NS-19 Cancellation after activation with clothes in a cycle | DS-184, DS-185 | Cancellation | Source-derived | In-flight clothes still returned | Only SCHEDULED cycles are released; IN_PROGRESS and DELIVERED cycles continue | Partially Collected | DF-002-E018 | — |
| NS-20 Activation after the first drop-off date | DS-024 | State | Source-derived | Distinct dates and live holds | Cycles shifted onto later cycles' dates; old-window holds reused | Verified | DF-002-E013, DF-002-E010 | DF-002-F006 |
| NS-21 Customer at the drop-off locker | DS-184 | Hardware | Source-derived | Door opens in the window | No customer action exists | Verified | DF-002-E015 | DF-002-F001 |
| NS-22 Vendor marks collected or returned without a door | DS-184, DS-185 | State | Source-derived | The transition follows the door | Accepted; *Clothes ready* is sent | Verified | DF-002-E016 | DF-002-F003 |
| NS-23 Captain executes the leg | DS-184, DS-185 | Hardware | Source-derived | Door and proof | Door opening and photo required before collection and deposit | Partially Collected | DF-002-E016 | — |
| NS-24 Clothes not collected within 48 hours of the return window | DS-185 | Timeout | Source-derived | Proposed (platform practice): deadline shown, reminder, recovery path | Hold expired; door refused; cycle stays DELIVERED; no notice | Verified | DF-002-E017 | DF-002-F002 |
| NS-25 Vendor cannot return on the return date | DS-185 | Failure | Source-derived | Customer informed with the reason | FAILED with a reason; holds released; no customer push | Partially Collected | DF-002-E016 | DF-002-F007 |
| NS-26 Garment damage or loss | DS-184, DS-185 | Liability | Source-derived | Not designed (Q-015, Q-008) | No customer report path. Admin incidents and refund cases exist only through the API (SYS-F004). The vendor path has no door evidence (DF-002-F003). | Partially Collected | DF-002-E018 | — |
| NS-27 Another user calls the customer endpoints | DS-021 to DS-185 | Permission | Source-derived | Owner only | Owner checks on read, cancel, proof and unlock; vendor ownership on decision, review and status. The census lists no subscription-service exception. SYS-F012 applies as for every non-admin endpoint, with no flow-specific impact. | Partially Collected | DF-002-E020 | — |
| NS-28 Vendor accepts while the customer cancels | DS-023 | Concurrency | Source-derived | One outcome | Row locks on accept, cancel, upload and expiry, plus version columns; SYS-F015 does not apply here | Partially Collected | DF-002-E020 | — |
| NS-29 Vendor changes the payout account during payment | DS-023, DS-024 | Data | Source-derived | Stable instructions | Bank details are read live (SYS-F007) | Partially Collected | DF-002-E011 | — (SYS-F007) |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-002-E001 | Source citation | Flutter | Mobile: `lib/presentation/screens/dashboard/widgets/my_services.dart:33`; `lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart:41-55, 105-132, 185-188`; `lib/presentation/screens/services_flow/how_it_works/service_how_it_works_screen.dart:40-66, 119-128`; `assets/translations/en.json` and `ar.json`: 1217-1220, 2321-2329, 2361 | 2026-12-24 | Yes | DS-015, DS-016, UI-003, UI-014, UI-150, UI-245, DR-004, DR-031, DR-139 |
| DF-002-E002 | Source citation | Flutter, API, Backend, DB | Mobile: `lib/presentation/screens/services_flow/packages/service_packages_screen.dart:214-251, 341-418`; `.../packages/bloc/services_packages_bloc.dart:79-100`; `.../packages/widgets/service_package_card.dart:13-127`; `.../packages/service_package_detail_screen.dart:140-160, 227-240`; `lib/data/api_services/alababee_api.dart:1384-1385, 1401-1402`. Backend: `main/subscriptionservices/api/SubscriptionServiceCatalogController.kt:43-45, 110-112`; `main/subscriptionservices/domain/ServicePackage.kt:43-75`; `main/subscriptionservices/domain/SubscriptionEnums.kt:54-59`. Resources: `db/migration/V80__subscription_services_vendor_setup.sql:46-62`; `db/migration/V86__service_package_dry_clean_service_type.sql:1-6` | 2026-12-24 | Yes | DS-015, DS-017, UI-015, UI-016, DR-006, DR-016 |
| DF-002-E003 | Source search | Flutter, Backend, DB | Search record. Backend `main/subscriptionservices/` (domain, DTOs, services, mappers) for itemLimit, maxItems, item_limit, max_items, itemCount, quantity, garment, extraItem, extra_item. Resources `db/migration/V80`, `V81`, `V86`, `V126`. Mobile `lib/presentation/screens/services_flow/`, `lib/presentation/screens/vendor_flow/vendor_services/` and `lib/data/models/responses/` for the same terms. Found only `included_items` as free-text strings (`ServicePackage.kt:68-70`, V80:55) and fixed-price add-ons per occurrence (`domain/ServicePackageAddon.kt`, `domain/ServiceSubscriptionAddon.kt`). The quote is occurrences x (price + add-ons) (`SubscriptionValidationService.kt:571-574`). The mobile matches were list-view counters and an order-line quantity only. No item allowance, item count or extra-item quantity exists. | 2026-12-24 | Yes | DS-017, UI-015, DR-016, DR-032, DF-002-F005 |
| DF-002-E004 | Source citation | Flutter, Backend | Mobile: `lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_details_view.dart:35-119`; `.../subscription_setup/bloc/subscription_setup_bloc.dart:111-194`; `.../subscription_setup/bloc/subscription_setup_state.dart:57, 178-209`. Backend: `main/subscriptionservices/domain/SubscriptionEnums.kt:61-75`; `main/subscriptionservices/service/SubscriptionValidationService.kt:116-120, 495-502` | 2026-12-24 | Yes | DS-018, UI-016, UI-017, DR-017, DR-018, AC-1 |
| DF-002-E005 | Source citation | Flutter, Backend, DB | Mobile: `lib/presentation/screens/services_flow/subscription_setup/views/dry_clean_setup_view.dart:56-191`; `.../subscription_setup/bloc/subscription_setup_bloc.dart:300-321`; `assets/translations/en.json:2601-2626, 3354` and `ar.json:2601, 2624` (mode captions at 2610-2615). Backend: `main/subscriptionservices/service/SubscriptionValidationService.kt:366-369, 582-592`; `main/subscriptionservices/service/CycleGenerationService.kt:46-90, 120-153`; `main/subscriptionservices/domain/DryCleanTurnaround.kt:14-26`; `main/subscriptionservices/domain/ServicePackage.kt:48-55`. Resources: `db/migration/V126__service_package_return_hours.sql:15-16` | 2026-12-24 | Yes | DS-018, DS-019, UI-018, DR-019, DR-033, DR-135, DR-139, DF-002-F004 |
| DF-002-E006 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart:372-421`; `.../bloc/subscription_setup_state.dart:218-226`; `lib/data/api_services/alababee_api.dart:1407-1408`. Backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:50-58`; `main/subscriptionservices/service/SubscriptionValidationService.kt:67-75, 94-186, 192-279, 285-358, 371-407, 413-463, 469-554, 571-574` | 2026-12-24 | Yes | DS-019, DS-020, DS-021, DF-001-F002 |
| DF-002-E007 | Source citation | Flutter | Mobile: `lib/presentation/screens/services_flow/subscription_setup/views/setup_review_view.dart:72-97, 103-136, 143-206, 292-302`; `assets/translations/en.json:2561-2573` | 2026-12-24 | Yes | DS-020, UI-019, DR-010, DR-020, AC-2, DF-002-F008 |
| DF-002-E008 | Source citation | Flutter, API, Backend, DB | Mobile: `lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart:204-240, 294-301`; `.../subscription_setup/bloc/subscription_setup_bloc.dart:30-37, 423-551`; `.../subscription_setup/subscription_submitted_screen.dart:12-120`; `assets/translations/en.json:2565-2566, 2655-2659`; `lib/data/api_services/alababee_api.dart:1413-1414`. Backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:60-70`; `main/subscriptionservices/service/SubscriptionRequestService.kt:67-147`; `main/subscriptionservices/domain/ServiceSubscription.kt:64-67, 86-103, 108-110, 115-119, 156-162`. Resources: `db/migration/V81__service_subscriptions.sql:5-50` | 2026-12-24 | Yes | DS-021, DS-022, UI-011, UI-012, DR-010, DR-011, DR-012 |
| DF-002-E009 | Source search | Flutter, Backend, DB | Search record. Backend Kotlin and `db/migration/` for refundPolicy, returnPolicy, refund_policy, return_policy, policyText, policyAccepted, acceptedPolicy, policy_accepted, termsAccepted: no match. Mobile `lib/` for the same terms: only a platform refund-policy screen route (`lib/application/app_router.dart:520-523`), a fixed order return-policy note (`lib/presentation/widgets/order_return_policy_note.dart:12-13`) and the sign-in terms flag. The subscription request body has no policy reference (`subscription_setup_bloc.dart:500-551`). | 2026-12-24 | Yes | DS-021, DS-022, UI-011, DR-011, DR-132 |
| DF-002-E010 | Source citation and search | Flutter, Backend, External | Backend: `main/subscriptionservices/service/VendorDecisionService.kt:74-143, 149-198, 200-233, 240-263, 265-297`; `main/subscriptionservices/service/CycleReservationOrchestrator.kt:44-106`; `main/locker/service/ReservationService.kt:236-251`; `main/locker/repo/LockerReservationRepository.kt:345-358`; `main/notifications/AppPushEventType.kt:125`. Search: `slotOverrides` occurs only in `api/dto/SubscriptionDtos.kt:43, 66, 88, 92` and in `SubscriptionValidationService.kt`; it is not stored. Mobile: `lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart:20`; `.../requests/vendor_request_detail_screen.dart:25-49, 374-392` (no payment-proof row) | 2026-12-24 | Yes | DS-023, UI-040, UI-041, DR-013, DF-001-F002, DF-002-F006 |
| DF-002-E011 | Source citation | Flutter, API, Backend, External | Mobile: `lib/application/notification_navigation.dart:222-231`; `lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart:41-49, 197-237`; `.../subscription_detail/widgets/payment_required_view.dart:40-130, 260-275, 637-720`; `lib/data/api_services/alababee_api.dart:1426-1427`. Backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:82-90`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:591-598`; `main/subscriptionservices/notifications/SubscriptionPushDispatcher.kt:36-69` | 2026-12-24 | Yes | DS-023, UI-012, UI-020, DR-013, DR-014, DR-133, AC-3 |
| DF-002-E012 | Source citation | Flutter, API, Backend, DB | Mobile: `lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart:129-170`; `lib/data/api_services/alababee_api.dart:828-830, 1432-1433`; `lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_reviews_screen.dart:16`; `.../payment_reviews/vendor_payment_review_detail_screen.dart:254-299`. Backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:92-102`; `main/subscriptionservices/service/PaymentProofService.kt:46-106, 112-136, 143-172, 174-218`. Resources: `db/migration/V81__service_subscriptions.sql:62-75`. Census `local/evidence/shared/SYS-E024-authorization-sweep.md`, line 69 (subscription proofs use the public documents directory) | 2026-12-24 | Yes | DS-024, UI-020, UI-042, UI-043, DR-015, DR-134, DF-001-F001 |
| DF-002-E013 | Source citation | Backend | Backend: `main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt:64-89, 91-104, 106-126`; `main/subscriptionservices/jobs/SubscriptionJobWorkers.kt:35-64`; `main/subscriptionservices/service/SubscriptionActivationService.kt:79-135, 176-195`; `main/subscriptionservices/domain/SubscriptionStateMachine.kt:12-47` | 2026-12-24 | Yes | DS-022, DS-024, DR-134, DF-001-F001, DF-002-F006 |
| DF-002-E014 | Source citation and search | Backend, External | Backend: `main/notifications/AppPushEventType.kt:124-165`. Search of the catalogue and of `main/subscriptionservices/` for customer events covering deposit received, collected for cleaning, a collection deadline or a failed cycle: none. Present: submitted, accepted, rejected, expired, proof received, proof rejected, payment confirmed, activated, activation failed, cycle delivered, return ready, paused, resumed, cancelled, ending soon, completed, agent on the way. | 2026-12-24 | Yes | DS-024, DR-021, DR-138, DF-002-F002, DF-002-F007 |
| DF-002-E015 | Source citation and search | Flutter, API, Backend | Backend: `main/subscriptionservices/service/CycleReservationOrchestrator.kt:54-72`; `main/subscriptionservices/service/VendorOperationsService.kt:381-397`; `main/locker/service/LockerService.kt:1132-1148`; `main/locker/access/LockerDoorOpening.kt:68-91`; `main/subscriptionservices/api/dto/SubscriptionDtos.kt:147-166`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:398-410`. Mobile: `lib/utils/customer_order_flow.dart:194-216`; `lib/presentation/screens/vendor_flow/vendor_orders/widget/locker_reservation_tile.dart:41-44, 111-131`; `lib/data/models/responses/user_locker_reservation/user_locker_reservation.dart:71-85`; `assets/translations/en.json:2332`; `lib/presentation/screens/services_flow/subscription_status_helpers.dart:359-382`; `.../subscription_detail/widgets/subscription_cycles_list.dart:285`; `lib/utils/subscription_locker_open_helper.dart:9-60`; `lib/data/api_services/alababee_api.dart:1041-1046`. The search covered the services-flow detail, cycle list and bloc, every door and unlock endpoint in the API client (lines 321, 700, 1035, 1041-1046, 1086, 1124, 1199, 1211, 1276, 1313, 1467-1468, 1617-1618, 1657), the callers of `openSubscriptionLockerDoor` (gift deposit, gift outgoing, QR unlock), the order-pickup helper (order ID only), the reservation tile and its routing, and the cycle DTO. Terms: SERVICE_RETURN, isServiceLeg, openSubscriptionLocker, unlockServiceCycle, dropoff. No customer path opens the drop-off hold. | 2026-12-24 | Yes | DS-184, UI-020, UI-150, DF-002-F001 |
| DF-002-E016 | Source citation | Flutter, API, Backend, DB | Backend: `main/subscriptionservices/service/VendorOperationsService.kt:76-139, 144-170, 182-194, 202-260, 449-508`; `main/subscriptionservices/service/ServiceCycleLockerAccessPolicy.kt:33-81`; `main/subscriptionservices/delivery/service/ServiceCycleDeliveryService.kt:63-74, 297-336, 399-451`; `main/subscriptionservices/domain/SubscriptionStateMachine.kt:68-104`. Mobile: `lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart:104-119`; `lib/data/api_services/alababee_api.dart:1595-1596`. Resources: `db/migration/V83__locker_reservations_service_cycles.sql:1-10`; `db/migration/V81__service_subscriptions.sql:76-101` | 2026-12-24 | Yes | DS-184, DS-185, DR-021, DR-138, DF-002-F003, DF-002-F007 |
| DF-002-E017 | Source citation | Flutter, API, Backend | Backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:147-161`; `main/subscriptionservices/service/VendorOperationsService.kt:272-425`; `main/subscriptionservices/service/ServiceCycleLockerAccessPolicy.kt:49-50`; `main/subscriptionservices/service/SubscriptionRequestService.kt:166-184`; `main/subscriptionservices/service/SubscriptionLifecycleService.kt:214-238`; `main/subscriptionservices/domain/ServiceCycle.kt:58-87`; `main/locker/service/LockerReservationExpiryJob.kt:20-66`; `main/locker/config/LockerPickupProperties.kt:10-30`. Mobile: `lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart:298-320`; `.../subscription_detail/widgets/subscription_cycles_list.dart:382-396`; `lib/data/api_services/alababee_api.dart:1467-1468` | 2026-12-24 | Yes | DS-185, UI-150, AC-3, DF-002-F002, DF-002-F006 |
| DF-002-E018 | Source citation and search | Backend, CMS | Backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:104-113`; `main/subscriptionservices/service/SubscriptionRequestService.kt:190-247`; `main/subscriptionservices/service/CycleReservationOrchestrator.kt:113-121`; `main/subscriptionservices/service/SubscriptionLifecycleService.kt:50-82`; `main/subscriptionservices/api/SubscriptionServiceAdminOpsController.kt:41-208`; `main/subscriptionservices/api/SubscriptionServiceAdminController.kt:156-169`; `main/subscriptionservices/domain/SubscriptionEnums.kt:166-177`. CMS: a search of `src/` for `subscription-services` and `refund-cases` found no match; see also the `review_matrix.csv` DF-002 `cms` row (missing). | 2026-12-24 | Yes | DS-022, DR-006, DF-002-F002, DF-001-F001, SYS-F004 |
| DF-002-E019 | Source citation | Backend | Backend: `main/subscriptionservices/service/VendorDecisionService.kt:93-100`; `main/subscriptionservices/service/VendorOperationsService.kt:476-483`; `main/subscriptionservices/service/PaymentProofService.kt:126-127`. Values not reproduced. | 2026-12-24 | Yes: no personal value recorded | Perspective A, DS-023 |
| DF-002-E020 | Source citation | Backend | Backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:39-48, 163-164`; `main/subscriptionservices/service/SubscriptionRequestService.kt:294-302`; `main/subscriptionservices/service/VendorOperationsService.kt:540-545`; `main/subscriptionservices/service/PaymentProofService.kt:220-234`; `main/subscriptionservices/domain/ServiceSubscription.kt:170-172`; `main/subscriptionservices/domain/ServiceCycle.kt:82-84`; `main/subscriptionservices/domain/ServicePackage.kt:83-85`. Census `local/evidence/shared/SYS-E024-authorization-sweep.md`: no subscription-service exception listed | 2026-12-24 | Yes | Perspective D, NS-27, NS-28 |

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-010 | DS-019, DS-020, DS-023, DS-185; UI-016, UI-018, UI-019; DR-017, DR-018, DR-019, DR-020, DR-135, DR-139 | It keeps DS-019, DS-020, DS-184 and DS-185, the setup and review screens, and DR-017, DR-020, DR-135 and DR-139 at *Notes only*. The build answers it in a shared form: the vendor sets the turnaround and the windows, the customer picks a window, and the server computes the date. There is no return capacity, and the turnaround is re-read at acceptance. DF-002 context merged; it follows the DF-005 answer (D5-A). | [Q-010](../QUESTIONS_AND_CONFLICTS.md#q-010) | Drafted |
| Q-009 | DS-017, DS-018, DS-019, DS-020; UI-015, UI-016, UI-017, UI-018, UI-019, UI-150; DR-006, DR-019, DR-020, DR-033 | It keeps DS-017 to DS-020, the help content and the plan rules at *Notes only*. The build sells several drop-off days per week (DF-002-F004). | [Q-009](../QUESTIONS_AND_CONFLICTS.md#q-009) | Drafted |
| Q-003 | DS-024; UI-020, UI-042, UI-043; DR-015, DR-134 | It keeps DS-024, its screens and DR-134 at *Notes only*. Subscription proofs expire with the payment window, unlike orders (DF-001-F001). | [Q-003](../QUESTIONS_AND_CONFLICTS.md#q-003) | Drafted |
| CF-001 | DS-018; UI-016, UI-017 | It keeps DS-018 and UI-016 and UI-017 at *Notes only*. DR-018 is approved: show and hide does not depend on the labels. | [CF-001](../QUESTIONS_AND_CONFLICTS.md#cf-001) | Drafted |
| CF-004 | DS-023, DS-024; UI-041, UI-043, UI-012 | It keeps UI-040, UI-041, UI-043 and UI-012 at DS-024 at *Notes only*. The build accepts proof only after acceptance, and the vendor's pending request has no proof row. | [CF-004](../QUESTIONS_AND_CONFLICTS.md#cf-004) | Drafted |
| CF-021 | DS-019; UI-150, UI-018; DR-139, DR-135 | It keeps UI-150 and DR-139 at *Notes only*. The in-app copy in both languages omits the vendor qualification. | [CF-021](../QUESTIONS_AND_CONFLICTS.md#cf-021) | Drafted |

## 12. Findings

### DF-002-F001 · The app has no action to open the drop-off compartment

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-002 · DS-184 · UI-020, UI-150 · DR-021 |
| Affected actor | Customer |
| Preconditions | An ACTIVE dry-clean subscription with a SCHEDULED cycle inside its drop-off window. |
| Reproduction steps | Not reproducible at runtime: build 19 stops at sign-in without an approved backend and test accounts (RTB-E014). |
| Expected behaviour | Designed: at DS-184 the customer places clothes in the chosen locker at the chosen time. The in-app step says "Place your clothes in your locker on the drop-off day and slot you chose" (DF-002-E001). Proposed (platform practice): a door action tied to the cycle and limited to its drop-off window. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the drop-off leg holds a SERVICE_RETURN compartment for the customer. The customer's only cycle door action is the final collection: *Unlock* appears for DELIVERED only. The cycle data has no locker and no drop-off code. A service-leg reservation row opens the subscription detail, and the generic door helper is not called for service legs. The backend comment says the first deposit uses the generic reservation endpoint, which the app never calls for a service leg. Completed search: DF-002-E015. |
| Evidence IDs | DF-002-E015, DF-002-E001 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The cycle design gives the customer one door action (`customerFinalCollectionLeg`, the RETURN leg). The first deposit was left to the generic reservation endpoint, which no app screen calls for a service leg. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The customer reaches the locker on the chosen day with no way to open it. |
| Business impact | Paid cycles cannot start, which leads to refunds, disputes and lost trust in the service. Rating basis: the primary path fails at every drop-off, and the only workaround is vendor or support intervention each time (README 29.2, High c). Re-rate to Critical if build 19 confirms there is no customer path and no keypad entry. |
| Operational impact | Vendors or support must open compartments by other means for every cycle. |
| Recommendation type | Implement |
| Recommended correction | Add an *Open drop-off locker* action on a SCHEDULED dry-clean cycle during its drop-off window, plus the early-access allowance. Back it with a cycle-scoped endpoint that opens the DELIVERY leg once (customer deposit door leg) and records a deposit event. Show the locker location and window on the card. Correct the how-it-works order so that payment comes before drop-off. |
| Alternatives | (a) Call the existing generic reservation endpoint from the cycle card. This is a small change, but the grant is not tied to the cycle and records no deposit; the order-pickup helper's comment describes the same risk. (b) Show the reservation code for a keypad; this depends on locker hardware support, which is unverified. |
| Acceptance criteria | For a SCHEDULED cycle inside its window, one *Open drop-off locker* action is shown and opens the door once. Outside the window the action is disabled and shows the window. A successful opening records a deposit event that the vendor sees. |
| Retest requirements | Build 19 or later on a non-production backend with a test locker or simulator; English and Arabic; inside and outside the window. |
| Shared reference | None |
| Status | Draft |

### DF-002-F002 · Clean clothes become unreachable 48 hours after the return window

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-002 · DS-185 · UI-150 · DR-021, DR-135 |
| Affected actor | Customer |
| Preconditions | A DELIVERED dry-clean cycle not collected by the end of the return window plus the collection grace (48 hours by default). |
| Reproduction steps | Not reproducible at runtime: no backend, test account or locker (RTB-E014). |
| Expected behaviour | Designed: the customer collects at the pick-up locker after the arrival notice (DS-185). The design states no time limit. Proposed (platform practice): any collection deadline is stated with the notice, a reminder comes before it, and the owner can still recover the goods afterwards. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the return hold is ACTIVE for the return window. The locker expiry job runs every 15 minutes. It expires every ACTIVE hold whose window ended more than `collectionGraceHours` ago, whatever its type, and its comment treats the compartment as "an operations matter" from then on. The customer unlock requires an ACTIVE hold, so it then fails with RESERVATION_NOT_ACTIVE. The cycle stays DELIVERED, and `completeIfEnded` keeps the subscription open while any cycle is DELIVERED (DF-002-E017). The *Clothes ready* push, the cycle card and the help carry no deadline, and no reminder event exists (DF-002-E014). The vendor can close the cycle as COMPLETED, which does not give the clothes back. No subscription-specific recovery exists apart from admin API cases that have no CMS page (SYS-F004). |
| Evidence IDs | DF-002-E017, DF-002-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A generic reservation expiry sized for parcel orders applies to subscription return legs, and the subscription flow neither states that deadline nor handles its outcome. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Clothes are locked away with no warning and no self-service recovery. |
| Business impact | Complaints and liability for garments held in the locker. The compartment stays occupied in practice while its hold has lapsed. Rating basis: the customer's goods are held from their owner, and every occurrence needs support (README 29.2, High c; physical-access defect). |
| Operational impact | Manual recovery for each case. The subscription never reaches COMPLETED. |
| Recommendation type | Correct |
| Recommended correction | State the collection deadline in the *Clothes ready* push and on the cycle card. Send a reminder before it. Product to decide what happens after it (Q-005, Q-010): an extension, a vendor retrieval, or an operator opening from the CMS. Let the cycle be closed or failed by an operator so the subscription can complete. |
| Alternatives | Exempt subscription return holds from the generic expiry until an explicit outcome. This is simpler, but the compartment is blocked indefinitely. |
| Acceptance criteria | The push and the card show the deadline. A reminder is sent before it. After it, a documented path returns the clothes and closes the cycle without engineering. |
| Retest requirements | Locker simulator: let a DELIVERED cycle pass the grace period; check the door, the notices and the recovery path. |
| Shared reference | None. Analogous to DF-022-F004 on the order side. The breakfast delivery leg (DF-001) is subject to the same 48-hour hold expiry; held for sprint 9 as a candidate shared finding. |
| Status | Draft |

### DF-002-F003 · The vendor can record collection and return without a door event or on another day

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-002 · DS-184, DS-185 · UI-150 · DR-021 |
| Affected actor | Vendor (the customer is affected) |
| Preconditions | A cycle with no live captain assignment. |
| Reproduction steps | Not reproducible at runtime: no backend or test vendor (RTB-E014). |
| Expected behaviour | Implemented (declared in the code): the captain service says DELIVERED is the status the customer reads as "it is in your locker". It requires each cycle transition to be a consequence of the agent's work: goods on board, compartment opened, completed (`ServiceCycleDeliveryService.kt:63-74`). Designed: the *collected for cleaning* and *ready for pickup* notices follow the physical events (DR-021). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `updateCycleStatus` checks only these things: the vendor owns the subscription, FAILED has a reason, and no captain is out. It requires no door opening, no photo and no match with the cycle date. IN_PROGRESS completes the drop-off hold, and DELIVERED sends *Clothes ready*. The vendor app shows *Collected* and *Returned* whenever no captain is assigned. The captain path requires the door to be opened and photos taken (DF-002-E016). |
| Evidence IDs | DF-002-E016 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The vendor's own status endpoint predates the door funnel and was kept as a fallback without the same checks. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A false *Clothes ready* notice and an empty compartment, or a drop-off hold closed early. |
| Business impact | Disputes over garments that cannot be settled from records. Rating basis: a physical-handover record can be asserted without a door event. The customer can be told the clothes are ready when they are not, and the drop-off hold can close before the customer deposits. No evidence remains for loss or damage disputes. |
| Operational impact | Support cannot tell what physically happened. |
| Recommendation type | Correct |
| Recommended correction | Before IN_PROGRESS and DELIVERED, require a successful vendor door opening for the matching leg on the operational date, as the captain path does. Alternatively, route vendor execution through the same funnel. Keep an operator override that requires a reason and is audited. |
| Alternatives | Keep the vendor buttons but label the transitions as unverified, and hold the customer notice until a door event arrives. |
| Acceptance criteria | Without a recorded door opening for the leg on the operational date, the vendor cannot set IN_PROGRESS or DELIVERED. The override is audited. |
| Retest requirements | Test vendor: try both transitions with and without a door opening, and on another date. |
| Shared reference | SYS-F018. Flow-specific impact: dry-clean collection and return, on the vendor status path also used for the breakfast DELIVERED step (DF-001) and in DF-006 |
| Status | Draft |

### DF-002-F004 · Several drop-off days per week, and *One-Time* books one drop-off on each chosen day

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-002 · DS-018, DS-019, DS-020 · UI-016, UI-018 · DR-019, DR-033 |
| Affected actor | Customer |
| Preconditions | Any dry-clean package. |
| Reproduction steps | Not reproducible at runtime (RTB-E014). |
| Expected behaviour | Designed: the weekly setup asks for "a weekly drop-off day" (DR-019). The help limits weekly to one drop-off per week (DR-033). One-Time is a single service (DS-018). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the device offers multi-select days ("You can choose more than one day"). The weekly caption reads "Drop off your clothes on your chosen days each week". The server's `effectiveDeliveryDays` accepts several weekdays for dry cleaning. ONE_TIME generates the first occurrence of every selected day, and the quote counts them all (DF-002-E005). |
| Evidence IDs | DF-002-E005 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The dry-clean schedule reuses the multi-day model of breakfast. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A one-time order can become several drop-offs and a higher total. |
| Business impact | Plans sold differ from the designed offer. Rating basis: the price follows the number of drop-offs, so no money defect; the defect is in the plan semantics. |
| Operational impact | More legs per week than the vendor planned for. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Product to decide under Q-009. Proposed default, matching the design: weekly means exactly one drop-off day per week, and one-time means exactly one drop-off. Enforce it on device and server and update the captions. |
| Alternatives | Keep multi-day as a premium option and update the design and help to match. |
| Acceptance criteria | The chosen rule is enforced by the server and explained in both languages. |
| Retest requirements | Setup with one and with several days in each mode; check the quote and the cycles. |
| Shared reference | None |
| Status | Draft |

### DF-002-F005 · Item allowances and extra-item quantities are not implemented

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-002 · DS-017 · UI-015, UI-150 · DR-016, DR-032 |
| Affected actor | Customer, vendor |
| Preconditions | Any dry-clean package. |
| Reproduction steps | Not reproducible at runtime (RTB-E014). |
| Expected behaviour | Designed: each package states "Up to 5 / 8 / 12 items" (DR-016). The help says the customer can add items above the allowance and the total updates with the quantity (DR-032). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: there is no allowance field, no item count and no quantity for extras. Add-ons have a fixed price per occurrence. Completed search: DF-002-E003. |
| Evidence IDs | DF-002-E003 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The package model was built without an allowance or quantity concept. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | The customer cannot see the allowance or pay for extra items in the app. |
| Business impact | Extras are settled off-platform or refused, and the designed pricing is not available. Rating basis: a secondary path, worked around outside the app; nothing is charged wrongly in the app. |
| Operational impact | Vendors count garments and settle differences by hand. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Product to decide the allowance and the extra-item pricing (Q-016). Then add an allowance field, an extra-item price and a quantity to the package, request, quote and vendor form. |
| Alternatives | Keep the allowance as text only, and let the vendor bill extras through a separate, recorded adjustment. |
| Acceptance criteria | The package shows its allowance. The customer can add extra items, and the server quote reflects the quantity. |
| Retest requirements | Packages with and without extras; check the quote and the stored request. |
| Shared reference | None |
| Status | Draft |

### DF-002-F006 · A late activation moves overdue cycles onto later weeks and keeps holds for the old window

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-002 · DS-024, DS-184, DS-185 · DR-134 |
| Affected actor | Customer, vendor |
| Preconditions | Activation on or after the first cycle date. This is reachable: the app sets the earliest start date two days ahead and the server accepts any start date that is not in the past, while the approval and payment windows (24 hours each by default) can together exceed that lead time. |
| Reproduction steps | Not reproducible at runtime (RTB-E014). |
| Expected behaviour | Proposed (platform practice): after a late activation, each paid cycle has its own date, both legs hold a live compartment for their own window, and the customer sees the new schedule. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `shiftStaleCyclesForward` moves every cycle dated before tomorrow forward by whole weeks, both legs, without checking the other cycles. In a weekly plan the first cycle therefore lands on the second cycle's date. `ensureReservations` then reuses any ACTIVE hold for the cycle and leg; the lookup has no window filter. A hold made at acceptance for the old window therefore survives. The expiry job expires it 48 hours after the old window, and on the new date the vendor and customer doors are refused with RESERVATION_NOT_ACTIVE (DF-002-E013, DF-002-E010, DF-002-E017). |
| Evidence IDs | DF-002-E013, DF-002-E010, DF-002-E017 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The shift changes cycle dates in place, but the hold reuse is keyed on the cycle and leg rather than on the window. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A doubled week and refused doors. |
| Business impact | Under-delivery against the price paid. Rating basis: the paid service scope is reduced (two cycles in one week, one fewer distinct week), and the doors are refused on moved cycles. |
| Operational impact | Manual repair of cycles and holds. |
| Recommendation type | Correct |
| Recommended correction | On a late activation, re-plan from the activation date, or append the missed cycles after the last one, and re-quote if needed. Cancel and recreate every hold whose window no longer matches its cycle. Notify the customer of the new dates. |
| Alternatives | Refuse a start date earlier than the approval window plus the payment window. |
| Acceptance criteria | After a late activation, cycle dates are distinct, the cycle count equals the paid count, and every leg holds a reservation for its own window. |
| Retest requirements | Start today; activate after the first slot; inspect the cycles, the holds and a door opening on the new date. |
| Shared reference | None. First confirmed here; the same activation code serves breakfast (DF-001 held the point as unverified) and DF-003. |
| Status | Draft |

### DF-002-F007 · Two of the four designed dry-clean notices are not sent

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-002 · DS-024, DS-184, DS-185 · UI-150 · DR-021 |
| Affected actor | Customer |
| Preconditions | An active dry-clean cycle. |
| Reproduction steps | Not reproducible at runtime (RTB-E014). |
| Expected behaviour | Designed: four notices. Payment verified with permission to deposit; deposit received; collected for cleaning; ready for pickup (DR-021). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: payment confirmed and activated pushes, and *Clothes ready* on DELIVERED. IN_PROGRESS sends nothing. The captain service pushes only for deposit legs and says a drop-off collection is not news. FAILED sends nothing. A search of the push catalogue found no deposit-received, collected-for-cleaning or failed-cycle event (DF-002-E014, DF-002-E016). |
| Evidence IDs | DF-002-E014, DF-002-E016 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The push catalogue covers the breakfast events. The dry-clean intermediate states were not added. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | No confirmation that the clothes were taken, and no notice when a cycle fails. |
| Business impact | Lower trust in a service that holds the customer's garments. Rating basis: the status is visible in the app on refresh, with no money, access or privacy impact. |
| Operational impact | More support contacts asking where clothes are. |
| Recommendation type | Implement |
| Recommended correction | Push on IN_PROGRESS ("collected for cleaning") and on FAILED, with the reason. Add "deposit received" once DF-002-F001 records deposits. |
| Alternatives | An in-app activity feed without pushes. |
| Acceptance criteria | Each of the four designed events, and a failure, produces a localized customer notice. |
| Retest requirements | Run a full cycle and a failed cycle; check the notices in both languages. |
| Shared reference | None |
| Status | Draft |

### DF-002-F008 · The review does not show the chosen collection window

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-002 · DS-020 · UI-019 · DR-020 |
| Affected actor | Customer |
| Preconditions | A package with return windows. |
| Reproduction steps | Not reproducible at runtime (RTB-E014). |
| Expected behaviour | Designed: "DS-020 presents the chosen drop-off and pickup details for review" (AC-2). DR-020 lists the estimated return. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the review shows the estimated return in hours and the pick-up location. It does not show the collection window chosen at step 2, and the confirmation dialog omits it too (DF-002-E007, DF-002-E008). |
| Evidence IDs | DF-002-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The review rows were not updated when the collection-window picker was added. |
| Severity (proposed) | Low |
| Business priority (proposed) | P4 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer cannot check the collection time before submitting. |
| Business impact | Minor. |
| Operational impact | Minor. |
| Recommendation type | Correct |
| Recommended correction | Add the collection window and the first planned return date from validation to the review. |
| Alternatives | None needed. |
| Acceptance criteria | The review shows the chosen collection window and the first return date in both languages. |
| Retest requirements | Review screen in English and Arabic. |
| Shared reference | None |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-002-R01 | B. Product, E. Operational | Redesign | Make the locker handover a recorded sequence scoped to each cycle: customer deposit, vendor collection, vendor return, customer collection. Each step gets a door event, a notice and a stated deadline. | DF-002-F001, DF-002-F002, DF-002-F003, DF-002-F007 (DF-002-E015, DF-002-E016, DF-002-E017) | Yes (Q-005, Q-010) |
| DF-002-R02 | B. Product | Clarify | State the return-time model in both languages: the vendor sets turnaround and windows, the customer picks a window, the system sets the date. Show the first planned return date instead of "within N hours". | DF-002-E005, DF-002-E001 (DR-135, DR-139, CF-021) | Yes (Q-010) |
| DF-002-R03 | A. Business | Requires Product Decision | Decide the subscription refund path for expiry with a proof, cancellation after a proof, and failed cycles, and record refund cases automatically. | DF-001-F001 (DF-002-E013, DF-002-E018) | Yes (Q-008, Q-003) |

### DF-002-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the customer has no drop-off action. The vendor can mark *collected* and *returned* without a door event. Only the final collection opens a door, and that hold lapses 48 hours after the window with no notice. Two of the four notices are missing. |
| Intended behaviour | Designed: drop off at the chosen locker and time; four notices; collect at the pick-up locker after the arrival notice (DS-184, DS-185, DR-021). |
| Identified problem | The physical handover cannot be done or proven in the app, and its outcome can be falsified or lost. |
| Supporting evidence (IDs) | DF-002-E015, DF-002-E016, DF-002-E017, DF-002-E014 |
| Root cause | The cycle model gives door actions to captains and to the final customer collection only. Vendor status changes and hold expiry are generic. |
| User impact | Customers cannot start a cycle, and can lose access to their clothes. |
| Business impact | Disputes and refunds; the service cannot be run without support. |
| Operational impact | Manual door operations and recovery for each cycle. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: four door-backed steps per cycle. (1) The customer opens the drop-off compartment in the window, and a deposit is recorded with a notice to the vendor and the customer. (2) The vendor or captain opens it on the cycle date to collect; IN_PROGRESS follows from the door, with a customer notice. (3) The vendor or captain deposits on the return date; DELIVERED follows from the door, with *Clothes ready* and the collection deadline. (4) The customer collects; a reminder comes before the deadline, and an operator path in the CMS handles a missed deadline. |
| Alternatives, with advantages and disadvantages | (a) Captain-only execution: it reuses the existing funnel, but vendors without captains cannot operate. (b) Vendor buttons kept, with the notices held back until a door event: a smaller change, but the state can still be false. |
| Dependencies and implementation considerations | Q-005 (door authority and proof), Q-010 (windows and capacity), SYS-F004 (CMS page). The locker gateway must support customer deposit legs (unverified). |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer support contacts per cycle and fewer garment disputes. Proposed measurement: support tickets per 100 cycles, and cycles closed without a door event, before and after. |
| Acceptance and retest criteria | Every transition of a dry-clean cycle has a matching door event or an audited operator override. Every notice is sent. A missed collection is recoverable without engineering. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product or commercial) |

As-Is:

```mermaid
flowchart LR
  A["SCHEDULED"] -->|"no customer door"| B["Vendor taps Collected (no door)"]
  B --> C["IN_PROGRESS (no notice)"]
  C -->|"Vendor taps Returned (no door)"| D["DELIVERED: Clothes ready"]
  D -->|"Customer unlock"| E["COMPLETED"]
  D -->|"48 h after window"| F["Hold EXPIRED: door refused"]
```

To-Be (Proposed):

```mermaid
flowchart LR
  A["SCHEDULED"] -->|"Customer opens drop-off door in window"| B["Deposit recorded: notice"]
  B -->|"Vendor or captain opens door on cycle date"| C["IN_PROGRESS: collected notice"]
  C -->|"Vendor or captain deposits on return date"| D["DELIVERED: ready notice with deadline"]
  D -->|"Customer opens door before deadline"| E["COMPLETED"]
  D -->|"Reminder, then deadline passes"| F["Operator path in CMS: retrieve or extend"]
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-002 (whole flow) | Notes only | Confirmed Mismatch | Verified | DF-002-E005, DF-002-E010, DF-002-E013, DF-002-E015, DF-002-E016, DF-002-E017 | Request, approval and payment are built. The drop-off has no customer action; collection and return can be recorded without a door; the return hold lapses silently. Plan and return-time rules await Q-009 and Q-010. Source only; not observed in build 19. |
| `DF-002/DS-015` | Approve | Unverified | Partially Collected | DF-002-E001, DF-002-E002 | Hub card opens packages; *Learn more* opens how-it-works. Source only. |
| `DF-002/DS-015/UI-003` | Approve | Unverified | Partially Collected | DF-002-E001 | Hub with breakfast (Popular), dry cleaning and coming soon. Source only. |
| `DF-002/DS-015/UI-014` | Approve | Unverified | Partially Collected | DF-002-E001 | How-it-works exists with different step titles; drop-off listed before payment. |
| `DF-002/DS-015/UI-015` | Notes only | Unverified | Partially Collected | DF-002-E002 | Vendor-category chips; no item allowance. Awaits Q-016. |
| `DF-002/DS-015/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | Help consistent in both languages. Awaits CF-021, Q-009, Q-016. |
| `DF-002/DS-016` | Approve | Unverified | Partially Collected | DF-002-E001 | *Continue* opens the package list. Source only. |
| `DF-002/DS-016/UI-014` | Approve | Unverified | Partially Collected | DF-002-E001 | *Continue* replaces the screen with packages. |
| `DF-002/DS-016/UI-015` | Notes only | Unverified | Partially Collected | DF-002-E002 | As at DS-015. Awaits Q-016. |
| `DF-002/DS-016/UI-003` | Approve | Unverified | Partially Collected | DF-002-E001 | Back returns to the hub. |
| `DF-002/DS-016/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| `DF-002/DS-017` | Approve | Unverified | Partially Collected | DF-002-E002, DF-002-E003 | Packages, chips and trust footer built; an extra package detail screen precedes setup; no allowances (F005). Awaits Q-016, Q-009. |
| `DF-002/DS-017/UI-015` | Notes only | Unverified | Partially Collected | DF-002-E002, DF-002-E003 | No "Up to N items" field. Awaits Q-016. |
| `DF-002/DS-017/UI-016` | Notes only | Unverified | Partially Collected | DF-002-E002, DF-002-E004 | Reached through the package detail screen. |
| `DF-002/DS-017/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | Help names fixed add-ons only. |
| `DF-002/DS-018` | Notes only | Unverified | Partially Collected | DF-002-E004, DF-002-E005 | Duration only for weekly (AC-1, source). One-time books one drop-off per chosen day (F004). Awaits Q-009, CF-001, Q-006. |
| `DF-002/DS-018/UI-016` | Notes only | Unverified | Partially Collected | DF-002-E004 | Both lockers, same-locker hint, both modes. |
| `DF-002/DS-018/UI-017` | Approve | Unverified | Partially Collected | DF-002-E004 | Show and hide built; one-time meaning open. |
| `DF-002/DS-018/UI-015` | Notes only | Unverified | Partially Collected | DF-002-E002 | Plans offered come from the package. |
| `DF-002/DS-018/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| `DF-002/DS-019` | Notes only | Unverified | Partially Collected | DF-002-E005, DF-002-E006 | Start date, several days, drop-off window and collection window; return date computed by the server. Awaits Q-010, CF-021, Q-009. |
| `DF-002/DS-019/UI-016` | Notes only | Unverified | Partially Collected | DF-002-E004 | *Continue* needs both locations, mode and plan. |
| `DF-002/DS-019/UI-018` | Notes only | Confirmed Mismatch | Verified | DF-002-E005 | Several drop-off days instead of one weekly day (F004). Source-derived; build 19 unproven. |
| `DF-002/DS-019/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | Help says the customer picks the collection time. |
| `DF-002/DS-020` | Notes only | Unverified | Partially Collected | DF-002-E006, DF-002-E007 | Server validation, conflicts and quote. Review omits the collection window (DF-002-F008); conflict fixes lost at acceptance (DF-001-F002). |
| `DF-002/DS-020/UI-018` | Notes only | Confirmed Mismatch | Verified | DF-002-E005 | As at DS-019. |
| `DF-002/DS-020/UI-019` | Notes only | Unverified | Partially Collected | DF-002-E007 | Term total, not monthly price; collection window missing. |
| `DF-002/DS-020/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| `DF-002/DS-021` | Notes only | Unverified | Partially Collected | DF-002-E008, DF-002-E009 | Idempotent submission with server quote; fixed policy sentence, no store policy. Awaits Q-015, Q-002. |
| `DF-002/DS-021/UI-019` | Approve | Unverified | Partially Collected | DF-002-E007, DF-002-E008 | *Submit Request* with the payment-after-approval note. |
| `DF-002/DS-021/UI-011` | Notes only | Confirmed Mismatch | Verified | DF-002-E008, DF-002-E009 | Confirmation dialog without the store policy; acceptance not recorded. |
| `DF-002/DS-021/UI-012` | Approve | Unverified | Partially Collected | DF-002-E008 | Waiting screen with the designed text. |
| `DF-002/DS-021/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| `DF-002/DS-022` | Notes only | Unverified | Partially Collected | DF-002-E008, DF-002-E009, DF-002-E013, DF-002-E018 | Confirm button is the only acceptance; pending request can be cancelled; approval expiry built. Awaits Q-015. |
| `DF-002/DS-022/UI-011` | Notes only | Confirmed Mismatch | Verified | DF-002-E008, DF-002-E009 | As at DS-021. |
| `DF-002/DS-022/UI-012` | Approve | Unverified | Partially Collected | DF-002-E008 | Shown after confirmation. |
| `DF-002/DS-022/UI-019` | Notes only | Unverified | Partially Collected | DF-002-E007 | Dialog *Cancel* returns here. |
| `DF-002/DS-022/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| `DF-002/DS-023` | Approve | Unverified | Partially Collected | DF-002-E010, DF-002-E011 | Acceptance push opens the payment layout. Acceptance rebuilds the schedule without the customer's fixes (DF-001-F002). |
| `DF-002/DS-023/UI-012` | Approve | Unverified | Partially Collected | DF-002-E008, DF-002-E011 | Pending detail shows the approval deadline. |
| `DF-002/DS-023/UI-020` | Approve | Unverified | Partially Collected | DF-002-E011 | Amount, bank details with copy, exact-amount warning, countdown, upload. Awaits Q-002, Q-003. |
| `DF-002/DS-023/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | Help says transfer the exact amount and upload. |
| `DF-002/DS-023/UI-040` | Notes only | Unverified | Partially Collected | DF-002-E010 | Vendor request tabs; assessed in DF-006. Awaits CF-004. |
| `DF-002/DS-023/UI-041` | Notes only | Unverified | Partially Collected | DF-002-E010 | Accept and Reject; no proof row on a pending request. Awaits CF-004. |
| `DF-002/DS-024` | Notes only | Unverified | Partially Collected | DF-002-E012, DF-002-E013, DF-002-E014 | Proof upload and vendor review built; pending proof can expire (DF-001-F001); late activation shifts cycles (DF-002-F006); two notices missing (DF-002-F007). Awaits Q-003, CF-004. |
| `DF-002/DS-024/UI-020` | Notes only | Unverified | Partially Collected | DF-002-E011, DF-002-E012 | Camera or gallery upload; re-upload under the original deadline. |
| `DF-002/DS-024/UI-012` | Notes only | Unverified | Partially Collected | DF-002-E011, DF-002-E012 | Generic "under review" detail after the proof. Awaits CF-004, Q-003. |
| `DF-002/DS-024/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001 | As at DS-015. |
| `DF-002/DS-024/UI-042` | Notes only | Unverified | Partially Collected | DF-002-E012 | Vendor proof queue; assessed in DF-006. |
| `DF-002/DS-024/UI-043` | Notes only | Unverified | Partially Collected | DF-002-E012 | Reject and Request New Proof both keep verification. Awaits Q-003. |
| `DF-002/DS-184` | Notes only | Missing | Verified | DF-002-E015, DF-002-E016 | No customer action opens the drop-off compartment (completed search, F001). Vendor can mark collected without a door (F003). |
| `DF-002/DS-184/UI-020` | Notes only | Unverified | Partially Collected | DF-002-E011, DF-002-E015 | After activation, no drop-off action on any screen. |
| `DF-002/DS-184/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001, DF-002-E015 | Help tells the customer to drop off; the app has no action. |
| `DF-002/DS-185` | Notes only | Unverified | Partially Collected | DF-002-E016, DF-002-E017 | *Clothes ready* push and customer unlock built. Hold lapses 48 hours after the window with no notice (F002). |
| `DF-002/DS-185/UI-150` | Notes only | Unverified | Partially Collected | DF-002-E001, DF-002-E017 | Help matches the push; no collection deadline stated. |
| `DF-002/UI-245` | Approve | Unverified | Partially Collected | DF-002-E001 | Home Services tile opens the services hub. |
| `DF-002/DR-004` | Approve | Unverified | Partially Collected | DF-002-E001 | Two service cards and a coming-soon card. |
| `DF-002/DR-010` | Approve | Unverified | Partially Collected | DF-002-E007, DF-002-E008 | Payment after approval is built. Q-002 needs a subscription context. |
| `DF-002/DR-011` | Notes only | Confirmed Mismatch | Verified | DF-002-E008, DF-002-E009 | Fixed sentence instead of the store policy; no acceptance record. Awaits Q-015. |
| `DF-002/DR-012` | Approve | Unverified | Partially Collected | DF-002-E008 | Waiting screen text matches. |
| `DF-002/DR-013` | Approve | Unverified | Partially Collected | DF-002-E010, DF-002-E011 | Acceptance push opens the payment layout. |
| `DF-002/DR-014` | Approve | Unverified | Partially Collected | DF-002-E011 | Copy buttons for each bank field; live vendor data (SYS-F007). |
| `DF-002/DR-015` | Approve | Unverified | Partially Collected | DF-002-E012 | Image upload from camera or gallery; any URL accepted (DF-008-F002). |
| `DF-002/DR-016` | Notes only | Confirmed Mismatch | Verified | DF-002-E002, DF-002-E003 | Vendor-category chips; no item limit. Awaits Q-016. |
| `DF-002/DR-017` | Notes only | Unverified | Partially Collected | DF-002-E004 | Separate lockers, same allowed. Own-locker rule open (Q-006). |
| `DF-002/DR-018` | Approve | Unverified | Partially Collected | DF-002-E004 | Duration shown only for weekly. |
| `DF-002/DR-019` | Notes only | Confirmed Mismatch | Verified | DF-002-E005 | Several drop-off days accepted (F004). Awaits Q-009. |
| `DF-002/DR-020` | Notes only | Unverified | Partially Collected | DF-002-E007 | Total instead of monthly price; collection window missing (DF-002-F008). |
| `DF-002/DR-021` | Approve | Confirmed Mismatch | Verified | DF-002-E014, DF-002-E016 | Only payment verified and ready-for-pickup notices exist (DF-002-F007). |
| `DF-002/DR-031` | Approve | Unverified | Partially Collected | DF-002-E001 | Help sequence matches; how-it-works lists drop-off before payment. |
| `DF-002/DR-032` | Notes only | Missing | Verified | DF-002-E003 | No extra-item quantity (completed search, F005). Awaits Q-016. |
| `DF-002/DR-033` | Notes only | Confirmed Mismatch | Verified | DF-002-E005 | More than one drop-off per week accepted (F004). Awaits Q-009. |
| `DF-002/DR-132` | Notes only | Missing | Verified | DF-002-E009 | No store policy field (completed search). Awaits Q-015. |
| `DF-002/DR-133` | Approve | Unverified | Partially Collected | DF-002-E011 | Exact amount from the server quote with a warning. |
| `DF-002/DR-134` | Notes only | Unverified | Partially Collected | DF-002-E012, DF-002-E013 | Vendor confirmation activates and notifies; expiry and shift defects (DF-001-F001, DF-002-F006). Awaits Q-003. |
| `DF-002/DR-135` | Notes only | Unverified | Partially Collected | DF-002-E005 | Turnaround per package; real return can exceed the stated hours. Awaits Q-010. |
| `DF-002/DR-138` | Approve | Unverified | Partially Collected | DF-002-E014, DF-002-E016 | Breakfast delivered push exists; assessed in DF-001. |
| `DF-002/DR-006` | Notes only | Unverified | Partially Collected | DF-002-E002, DF-002-E018 | Badges shown; pause only when active; cancel without a refund record. Awaits Q-009, Q-008. |
| `DF-002/DR-139` | Notes only | Unverified | Partially Collected | DF-002-E001, DF-002-E005 | Vendor sets turnaround and windows, customer picks; app copy omits the vendor qualification in both languages. Awaits CF-021. |

## 15. Remaining limitations

- **Runtime.** No DF-002 screen was observed. The flow is behind sign-in, and runtime stopped at RTB-E014. Verifying it needs an approved non-production backend, a fictional customer, a fictional dry-clean vendor with packages, slots and served locations, and a locker simulator or test board. Every *Unverified* item and every finding should be retested on build 19 or later.
- **Build provenance.** The source declares build 16, and the runtime reference is build 19 (D07). Every *Confirmed Mismatch* and *Missing* rests on source and carries Medium confidence.
- **Figma.** Unavailable (D06). Node IDs are kept, and no visual equivalence is claimed.
- **Hardware.** The locker gateway behind `lockerClient.openLocker` was not traced further, and no board was contacted. Two points stay unverified: whether a physical keypad accepts a reservation code (relevant to the severity of DF-002-F001), and how general locker operations recover an expired compartment (relevant to DF-002-F002).
- **Configuration.** Configuration files were not opened, under the secrets rule. The 48-hour grace, the approval and payment windows, and the early-access minutes are code defaults or configuration-service values that were not read. How often DF-002-F006 occurs depends on them.
- **Shared with DF-001 (drafted in parallel).** The fixed policy sentence without a store policy or acceptance record (DR-011, DR-132, UI-011), and the device narrowing lockers to owned locations while the server requires none (DR-017). Both use the same code as DF-001, which owns Q-015 and Q-006 there. This review records no separate finding for them. They are linked to DF-001-F006 (policy) and DF-001-F005 (locker rule). The conflict-fix and payment-expiry problems are the root causes of DF-001-F002 and DF-001-F001 and are cited, not counted again. DF-002-F003 and DF-002-F006 are first confirmed here; DF-001 shares their code.
- **Vendor screens.** UI-040 to UI-043 are assessed in DF-006. Only their effect on this flow is recorded here.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 79 of 79 flow items and 6 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-002 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:30.406Z) |
| Native submission status | Submitted in the explorer and exported natively; 85 records in the flow export |
| Expected scoped decision items | 79 |
| Submitted scoped decision items | 79 |
| Approved count | 26 |
| Rejected count | 0 |
| Notes-only count | 53 |
| Linked questions answered | 3 (Q-003, Q-009, Q-010) |
| Linked conflicts answered | 3 (CF-001, CF-004, CF-021) |
| Missing review items | 0 |
| Pending management decisions | CF-001, CF-004, CF-021, Q-003, Q-009, Q-010 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `764daec23fc1ceeff4d57fa02286813f2a566e5da3ca8821db74d5cc466d2f99`) |

### Submission summary

- **Overall engineering assessment.** The dry-clean subscription request is designed from the hub through package choice, one-time or weekly setup, review, store policy, vendor approval, payment proof, drop-off and collection. Of the 78 component items, 26 are approved and 52 are Notes only; none is rejected. The flow as a whole stays Notes only because the plan terms, the return time, the store policy, the proof review and the physical drop-off are not settled. All implementation statements are source verified (build 16); no step was observed in build 19 because runtime stopped at the sign-in boundary.
- **Main strengths.** The entry, introduction, package choice, waiting screen and payment instructions are clear; the duration field appears only for weekly subscriptions, as AC-1 requires; and the design keeps payment after vendor approval. In the source the request, approval, payment and ready-for-pickup notice exist in English and Arabic, and the server computes the quote and the return date.
- **Main concerns.** No customer action opens the drop-off compartment (DF-002-F001), and the vendor can record collection and return without a door event (DF-002-F003). The return hold lapses 48 hours after the collection window without notice (DF-002-F002). One-time bookings accept several drop-off days (DF-002-F004), and item allowances and paid extras are absent (DF-002-F005). A late activation doubles a week and keeps holds for the old window (DF-002-F006). Two of the four designed notices are missing (DF-002-F007), and the review omits the collection window (DF-002-F008).
- **Remaining implementation risks.** Physical-access defects rated High (DF-002-F001 to DF-002-F003) mean clothes may not be deposited, or a ready notice may be sent without a recorded door event. The money defects DF-001-F001 and DF-001-F002 apply equally here, and no CMS page exists for subscription services (SYS-F004).
- **Remaining business decisions.** Q-009 and CF-001 decide the one-time and weekly terms; Q-010, Q-021 and CF-021 decide who sets the return time and whether the 48-hour promise is fixed; Q-016 decides allowances and extras; Q-015 decides the store policy and its record; Q-003 decides proof review outcomes; Q-005 governs door authority and proof of deposit and collection. CF-004 should be closed by removing the vendor's proof block on pending requests.
- **Recommended improvements.** The product owner should decide Q-009, Q-010 and Q-005 first, then Q-016, Q-015 and Q-003. Engineering should add the customer drop-off action once designed, tie collection and return to door events, and retest in build 19 with an isolated backend and test accounts. These are proposals for the authorized decision-maker, not approved requirements.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 5 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-002/DS-017` | Notes only | Approve | The package choice and its destination are clear; the extra screen and the missing allowance are implementation gaps, and the allowance field is decided at DR-016 under Q-016. |
| `DF-002/DS-018/UI-017` | Notes only | Approve | The mock defines only the show and hide behaviour, which is clear and matches the approved DR-018; the open one-time meaning is governed elsewhere. |
| `DF-002/DS-021/UI-019` | Notes only | Approve | The submit control and payment note are clear and established; the open price presentation is governed at DS-020, not at submission. |
| `DF-002/DS-023/UI-020` | Notes only | Approve | The payment instructions are clear and consistent with UI-013 in DF-001; proof review outcomes under Q-003 belong to DS-024. |
| `DF-002/DR-010` | Notes only | Approve | Payment after approval is established by the ticket and AC-3; Q-002 is answered for subscriptions by the design, and CF-004 concerns a single vendor screen. |
