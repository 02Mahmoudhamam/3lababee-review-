# DF-001 · Breakfast subscription request: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Designed: a customer subscribes to scheduled breakfast deliveries from a vendor to a smart locker. The customer chooses a package and a schedule and sends a request. After the vendor approves, the customer pays the vendor by bank transfer and uploads the receipt. Activation follows the vendor's verification. |
| Main users | Signed-in customers. Vendors who offer breakfast accept or reject requests and verify payment proofs. Operations reach the flow only through the admin API, for which the CMS snapshot has no page (SYS-F004). |
| Current implementation | Source-derived only. The Home *Services* tile opens Scheduled Services. From there the customer reaches the breakfast packages, package details, a setup wizard (start date, delivery days, plan, time slot, locker location) and a review that the server validates. Each delivery is checked for locker and slot capacity, and conflicting deliveries can be moved or skipped. *Submit Request* opens a confirmation dialog with a fixed policy sentence. The server stores the request as PENDING_VENDOR_APPROVAL with its own quote: (package price + add-ons) × number of deliveries. On acceptance it creates the delivery cycles, reserves a shared locker compartment for each delivery and sets a 24-hour payment deadline (default). A push opens the payment screen, which shows the bank details with copy controls and the receipt upload. After the vendor confirms the proof, the subscription is activated and the customer is notified. |
| Main observations | The happy path matches the design in the source, in English and Arabic. There are two High findings. First, a subscription whose proof was uploaded on time expires if the vendor has not reviewed it by the payment deadline, and neither expiry nor customer cancellation opens a refund case (DF-001-F001). Second, the customer's conflict fixes are priced but never stored, so acceptance schedules the original deliveries (DF-001-F002). There are four Medium findings: acceptance does not re-check slot capacity (F003); a customer without a matching locker reaches an error page instead of the designed Locker Required prompt (F004); the active-locker rule exists only in the app, which fails open, while the server deliberately does not require it (F005); and the customer agrees to a vendor policy that is never shown, with no record of acceptance (F006). There are two Low findings: the proof URL accepts any string (F007), and package prices are shown without the per-delivery unit (F008). The CMS has no page for subscription operations (SYS-F004). |
| Evidence limitations | Not observed in build 19. The entry needs sign-in, a customer account, a vendor offering breakfast and a backend. Runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). Push configuration and the vendor-side screens were read only as far as they bear on this flow. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 39 Approve, 0 Reject, 43 Notes only; whole flow Notes only. Draft before revalidation: Partly consistent with the design in the source. Not verified at runtime: source-only items are *Unverified* with *Partially Collected* evidence. Nine items rest on exact citations: the Locker Required branch (DS-006 to DS-008, UI-008, DR-008, DR-131) is *Confirmed Mismatch*, and DR-132 is *Missing*. Design: *Approve* is proposed for the entry, discovery, package choice and waiting steps and for six rules. *Notes only* is proposed for the eligibility, setup, consent, approval and payment items until Q-006, Q-009, Q-015, Q-003, Q-008, CF-001, CF-003, CF-004 and CF-018 are decided. Eight findings: two High, four Medium, two Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 14/14 · screen-at-step items 47/47 · rules 21/21 · acceptance criteria 4/4 · linked Q 5 · linked CF 4 · findings 8 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-001 · Breakfast subscription request |
| Domain | Scheduled services |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-001 · `local/workbooks/DF-001.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-001) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Breakfast subscription request. |
| Business area | Scheduled services |
| Actors | Primary: Customer · others: Vendor |
| Trigger | Open Services from Home and choose Daily Breakfast. |
| Preconditions | A breakfast package is listed. Continuing through setup requires an active locker. |
| Inputs | Package, optional add-ons and a note; start date; delivery days; plan; time slot; locker location; any conflict fixes (move or skip a delivery); confirmation of the request; a transfer receipt image. |
| Outputs | Implemented: a subscription request (PENDING_VENDOR_APPROVAL) with a server-computed quote and add-on snapshots. After vendor approval: delivery cycles with locker reservations and a payment deadline. Then a payment proof under vendor review (PAYMENT_VERIFICATION), and pushes to customer and vendor at each step. |
| Completion condition | The customer has submitted proof. The vendor receives it for verification. The help text places activation and notification after verification. |
| Upstream dependencies | DF-004 (linking steps DS-041, DS-004) |
| Downstream handoffs | DF-003 (linking steps DS-014, DS-025); DF-006 (linking steps DS-011, DS-014, DS-050, DS-053) |
| Blocking decision | Branch · Q-009 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-001 starts on Home (UI-001) and opens the chooser (UI-003), where Daily Breakfast is visible. | Source-derived: the Home *Services* tile pushes Scheduled Services. The Daily Breakfast card with a *Popular* badge is shown there. Met in the source; not observed in build 19. To verify: a fictional customer on the approved non-production backend, in both languages. | Partially Collected | DF-001-E001 |
| AC-2 | DS-006 shows Locker Required with Buy a Locker and Not Now (DR-008). | Source-derived: not met. A customer with no locker at a served location gets an error page with the no-owned-locker text and a Back button only. The dedicated no-locker state is never emitted (DF-001-F004). Basis: source citation; build 19 equivalence unproven. To verify: a fictional customer without a locker subscription. | Verified | DF-001-E006 |
| AC-3 | On DS-010–DS-012 the review defers payment until vendor approval and the submitted request shows a waiting state. | Source-derived: the review says *Payment will be requested after vendor approval.* The submitted screen says the vendor will review the request and a notification will follow. The server accepts a proof only after acceptance. Met in the source; not observed. | Partially Collected | DF-001-E010, DF-001-E016 |
| AC-4 | On DS-014 the approved customer sees transfer details and can submit a receipt (DR-014, DR-015). Proof submission ends the customer task. | Source-derived: the payment layout shows the amount, the vendor's bank name, account name, IBAN and account number, each with Copy, then a receipt upload from camera or gallery. Upload moves the request to PAYMENT_VERIFICATION. Met in the source. The task does not end safely: the request can still expire while the proof awaits review (DF-001-F001). Not observed. | Partially Collected | DF-001-E015, DF-001-E016, DF-001-E017 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19).

1. **Entry.** On Home, the *Services* tile opens Scheduled Services. That screen shows *My Active Subscriptions*, *Daily Breakfast* (Popular), *Dry Cleaning* and a coming-soon card. The breakfast card opens the package list directly; its *Learn more* opens *How it works*, whose *Continue* replaces it with the package list.
2. **Package choice.** Package cards show vendor, contents, and price with currency. A sold-out package is dimmed and cannot be opened. Package details list what is included, priced add-ons and an optional note.
3. **Locker check.** *Continue* opens setup. Setup keeps only the served locker locations where the customer holds an active locker subscription. If none match, an error page with Back is shown. If the customer's lockers cannot be read, all served locations are kept.
4. **Setup and review.** The customer picks a start date (two to 92 days ahead), delivery days, a plan, a time slot and a location. Entering the review calls server validation. Conflicting deliveries can be moved or skipped and revalidated. The review shows the server quote.
5. **Submission.** *Submit Request* opens a dialog with a fixed sentence about the vendor's return and refund policy. *Submit* sends the request, and the waiting screen offers *Back to Services*.
6. **Vendor decision.** The vendor accepts or rejects. Acceptance creates cycles, reserves lockers and starts a 24-hour payment window; the push opens the payment screen. A rejection, or 24 hours without a decision, ends the request.
7. **Payment.** The customer uploads a receipt and the vendor confirms, rejects or asks for a new proof. Confirmation activates the subscription. If the payment deadline passes first, the request expires, even with a proof waiting for review.

```mermaid
flowchart LR
  H["Home: Services tile"] --> S["UI-003 Scheduled Services"]
  S -- "Daily Breakfast card" --> P["UI-006 Breakfast packages"]
  S -- "Learn more" --> W["UI-005 How it works"]
  W -- "Continue" --> P
  P -- "package not sold out" --> D["UI-007 Package details"]
  D -- "Continue" --> G{"Locker at a served location?"}
  G -- "yes, or locker list unreadable" --> U["UI-009 Setup"]
  G -- "no" --> E["Error page with Back; UI-008 not shown"]
  U -- "server validation" --> R["UI-010 Review"]
  R -- "conflict" --> C["Move or skip deliveries"]
  C --> R
  R -- "Submit Request" --> X["Dialog with fixed policy sentence"]
  X -- "Submit" --> Q["UI-012 Waiting for vendor approval"]
  Q -. "vendor accepts: cycles, lockers, 24 h payment window" .-> N["Push opens UI-013 payment"]
  Q -. "vendor rejects, or 24 h pass" .-> Z["REJECTED or EXPIRED"]
  N -- "upload receipt" --> V["PAYMENT_VERIFICATION"]
  V -. "vendor confirms" .-> A["PAYMENT_CONFIRMED, then ACTIVE (UI-021)"]
  V -. "deadline passes before review" .-> Z
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-001 · Open Services

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Open Services |
| Expected system response (Designed) | Home → Scheduled Services (Canvas annotation) |
| Observed in build 19 | Not observed. The entry needs sign-in with a customer account and a backend. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-001 row). |
| Source-derived behaviour (Implemented) | Implemented: Home builds six entries: add or buy a locker, Smart Shop, Gifts, Orders, Delivery and Services. The Services tile (*Services*, *Scheduled services made simple*) pushes the Scheduled Services hub. The hub shows a *My Active Subscriptions* card, *Daily Breakfast* with a *Popular* badge, *Dry Cleaning* and a *More services coming soon!* card (DF-001-E001). |
| Source-derived reading | Consistent |
| Next state | UI-003 Scheduled Services |
| Alternative branches | A subscription push opens the subscription detail directly (DF-001-E015). The *My Active Subscriptions* card opens the subscription list, on the active filter when the customer has running subscriptions (DF-001-E001). |
| Error scenarios | The hub has no load-dependent content except the active-count chip, which depends on the subscription list (DF-001-E001). |
| Screens | UI-001, UI-003 |
| Rules | DR-001, DR-004, DR-002 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E001 |
| Findings | — |
| Outstanding questions | — (the DR-001 and DR-002 product points sit with Q-018 and Q-022, outside this flow's links) |

### DS-002 · Choose Daily Breakfast

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose Daily Breakfast — Services open |
| Expected system response (Designed) | Scheduled Services → Breakfast introduction • Alternate evidence: Scheduled Services → Breakfast Packages (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: tapping the Daily Breakfast card opens the breakfast package list. Its *Learn more* pill opens *How it works* (UI-005), with four steps: *Scheduled Delivery*, *We Prepare*, *We Deliver* and *Ready for Pickup* (DF-001-E001, DF-001-E002). |
| Source-derived reading | Consistent |
| Next state | UI-006 Breakfast packages, or UI-005 How it works |
| Alternative branches | The Dry Cleaning card starts the dry-cleaning flow. Back returns to Home. |
| Error scenarios | None specific to this step. |
| Screens | UI-003, UI-005, UI-006, UI-150 |
| Rules | DR-004 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E001, DF-001-E002, DF-001-E003 |
| Findings | — |
| Outstanding questions | — |

### DS-003 · Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue — Services open |
| Expected system response (Designed) | Breakfast introduction → Breakfast Packages • Alternate evidence: Scheduled Services → Breakfast Packages (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* on UI-005 replaces it with the package list for the same service type. The list loads the categories and the first page of active packages (DF-001-E002, DF-001-E003). The *How to Subscribe* help texts (UI-150) exist as translation keys, but no screen uses them (DF-001-E002). |
| Source-derived reading | Consistent |
| Next state | UI-006 Breakfast packages |
| Alternative branches | Back from the list returns to the hub, because *How it works* was replaced. |
| Error scenarios | A failed list load shows an error view with Retry; offline shows the no-internet message (DF-001-E003). |
| Screens | UI-005, UI-006, UI-003, UI-150 |
| Rules | DR-031, DR-138, DR-134, DR-010 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E002, DF-001-E003 |
| Findings | — |
| Outstanding questions | — |

### DS-004 · Choose a package

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose a package — Package not "SOLD OUT" (inferred) • Package available |
| Expected system response (Designed) | Breakfast Packages → Package Details (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: cards show image, vendor, contents, and price with currency. A sold-out package is dimmed, carries a *SOLD OUT* badge and is not tappable (DF-001-E003). The server marks a package sold out when the vendor flags it, or when no slot occurrence within the sold-out horizon has capacity left (DF-001-E004). A tap opens Package Details: *What's Included*, add-ons with prices, an optional note and *Continue*. *Continue* is disabled for a sold-out package (DF-001-E005). |
| Source-derived reading | Consistent |
| Next state | UI-007 Package details |
| Alternative branches | Category chips filter the list. The catalogue call sends no locker location, so packages are listed from vendors that may not serve any of the customer's lockers. The customer learns this only in setup (DF-001-E003, DF-001-E004; DF-001-R03). |
| Error scenarios | A failed detail load shows a message and Retry (DF-001-E005). If a package sells out after it is opened, submission is refused with PACKAGE_SOLD_OUT (DF-001-E009). |
| Screens | UI-006, UI-007, UI-150 |
| Rules | DR-005, DR-006 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E003, DF-001-E004, DF-001-E005 |
| Findings | DF-001-F008 |
| Outstanding questions | CF-003 (the *Cancel Anytime* badge on this screen) |

### DS-005 · Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue — Customer has a locker • Eligible customer |
| Expected system response (Designed) | Package Details → Subscription Setup (locker eligible). Review & Confirm is the subsequent review state. (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* passes the package, the selected add-ons and the note to setup (DF-001-E005). Setup loads the package and its served locker locations. It then keeps only the locations where the customer holds an active locker subscription. On any failure to read the customer's lockers, it keeps every served location (DF-001-E006). With at least one location, the setup form (UI-009) opens. The server requires a served location but no locker subscription (DF-001-E007). |
| Source-derived reading | Partly consistent |
| Next state | UI-009 Setup, then UI-010 Review |
| Alternative branches | The vendor covers none of the served locations: coverage error page. No owned locker at a served location: the DS-006 branch (DF-001-E006). |
| Error scenarios | A failed package load shows the error page with Back (DF-001-E006). |
| Screens | UI-007, UI-009, UI-010, UI-150, UI-157 |
| Rules | DR-007, DR-008, DR-011, DR-030, DR-131 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E005, DF-001-E006, DF-001-E007 |
| Findings | DF-001-F005 |
| Outstanding questions | Q-006 and CF-018 (who must hold a locker); Q-009 (plans) |

### DS-006 · Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue — "اذا ماعنده لوكر" ("if he has no locker") • No active locker |
| Expected system response (Designed) | Package Details → Locker Required (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: when no served location matches the customer's lockers, the setup bloc emits a load error. Its text reads *None of your locker locations are served by this vendor. You need an active locker subscription at a served location to subscribe.* The screen shows it in the generic error view with a Back button only. A dedicated no-locker state and view exist, but no code emits that state (DF-001-E006). |
| Source-derived reading | Inconsistent |
| Next state | Error page. Back returns to Package Details. |
| Alternative branches | If the customer's lockers cannot be read, the check passes and setup continues (DF-001-F005). |
| Error scenarios | — |
| Screens | UI-007, UI-008 |
| Rules | DR-008, DR-131 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E006 |
| Findings | DF-001-F004, DF-001-F005 |
| Outstanding questions | Q-006, CF-018 |

### DS-007 · Buy a Locker

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Buy a Locker |
| Expected system response (Designed) | Locker Required → off-screen — "BUY YOUR LOCKER" page (not drawn) (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the no-locker branch offers no Buy a Locker control. Both existing Buy actions are unreachable. The one in the dedicated no-locker view is unreachable because the state is never emitted. The one in the review banner needs the server flag `lockerSubscriptionRequired`, which the server always returns as false. The locker purchase route exists (DF-001-E006, DF-001-E007). |
| Source-derived reading | Inconsistent |
| Next state | None reachable from this flow |
| Alternative branches | The customer can still reach *Buy Your Locker* from Home (DF-001-E001). |
| Error scenarios | — |
| Screens | UI-008 |
| Rules | DR-008, DR-131 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E006 |
| Findings | DF-001-F004 |
| Outstanding questions | Q-006, CF-018 |

### DS-008 · Not Now

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Not Now |
| Expected system response (Designed) | Locker Required → unverified destination (Control only) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: there is no Not Now control, because Locker Required is not shown. The error page's Back returns to Package Details, a plausible Not Now destination. The unreachable no-locker view has a Buy action only (DF-001-E006). |
| Source-derived reading | Inconsistent |
| Next state | Package Details (through Back on the error page) |
| Alternative branches | — |
| Error scenarios | — |
| Screens | UI-008 |
| Rules | DR-008, DR-131 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E006 |
| Findings | DF-001-F004 |
| Outstanding questions | Q-006 (where Not Now returns, DR-131) |

### DS-009 · Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue — Eligible customer |
| Expected system response (Designed) | Subscription Setup → Review & Confirm. The setup-to-review transition is inferred from adjacent states. (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: setup collects a start date (earliest two days ahead, at most 90 days after that) and delivery days, of which several may be selected. It also collects the plan (One-Time, 2 Weeks or Full Month, as the package offers), a time slot and the locker location. A price bar shows the server quote, or a client estimate before validation (DF-001-E008). Entering the review calls server validation (DF-001-E008, DF-001-E009), which checks: field rules, coverage, locker status, a duplicate warning, and a free locker and slot capacity for every delivery, with alternatives. Conflicts open a view where each conflicting delivery can be moved or skipped; revalidation is enabled only when all are fixed. The review then shows the server's quoted total (DF-001-E008, DF-001-E010). |
| Source-derived reading | Partly consistent |
| Next state | UI-010 Review & Confirm |
| Alternative branches | The app does not offer start dates less than two days ahead; the server accepts any date that is not in the past. Changing delivery days resets validation (DF-001-E008, DF-001-E009). |
| Error scenarios | Field errors and blocker banners appear on the review. A network failure shows a message and keeps the form (DF-001-E008, DF-001-E010). The conflict fixes are priced but not stored (DF-001-F002). |
| Screens | UI-009, UI-010, UI-007, UI-150, UI-157 |
| Rules | DR-009, DR-010, DR-011, DR-030 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E008, DF-001-E009, DF-001-E010 |
| Findings | DF-001-F002 |
| Outstanding questions | Q-009 and CF-001 (plan meaning and names); CF-004 (the payment note on UI-010); Q-006 |

### DS-010 · Submit Request

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Submit Request — Policy pop-up shown on top of Review & Confirm • Review complete |
| Expected system response (Designed) | Review & Confirm → Store policy overlay note (policy annotation). Waiting for vendor approval depicts the submitted state. (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Submit Request* is enabled once validation passes. It opens a dialog with plan type, start date, total and the sentence *By submitting you agree to the vendor's return & refund policy. Refunds are handled by the vendor according to their policy.*, with Cancel and Submit (DF-001-E010). *Submit* posts the request with an idempotency key. The server re-validates (sold out, inactive, coverage, slot conflict, duplicate) and stores PENDING_VENDOR_APPROVAL with its own quote and add-on snapshots. It sets the approval deadline (24 hours by default) and pushes the customer and the vendor (DF-001-E009, DF-001-E011, DF-001-E013). On success, the waiting screen (UI-012) opens (DF-001-E010). |
| Source-derived reading | Partly consistent |
| Next state | UI-012 Waiting for vendor approval |
| Alternative branches | Cancel in the dialog leaves the request unsent. |
| Error scenarios | A 409 slot conflict reopens the conflicts view. A replay of a request that has already ended shows a message. A network failure shows a message and keeps the form; a retry reuses the idempotency key (DF-001-E010, DF-001-E011). |
| Screens | UI-010, UI-011, UI-012, UI-150 |
| Rules | DR-010, DR-011, DR-132 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E009, DF-001-E010, DF-001-E011, DF-001-E012 |
| Findings | DF-001-F006, DF-001-F002 |
| Outstanding questions | Q-015 (which policy, and what constitutes acceptance) |

### DS-011 · Accept the vendor policy

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Accept the vendor policy — Review complete |
| Expected system response (Designed) | Store policy overlay note → Waiting for vendor approval after policy consent, per the annotation. (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: acceptance is the *Submit* button of the same dialog. The dialog has no checkbox, no policy text beyond the fixed sentence and no link. No vendor policy exists in any layer (search record DF-001-E012). The submit body and the subscription record hold no acceptance flag, policy version or time (DF-001-E011). |
| Source-derived reading | Partly consistent |
| Next state | UI-012 Waiting for vendor approval |
| Alternative branches | Cancel: no request is sent. |
| Error scenarios | As DS-010. |
| Screens | UI-011, UI-012, UI-010, UI-150 |
| Rules | DR-011, DR-012, DR-132 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E010, DF-001-E011, DF-001-E012 |
| Findings | DF-001-F006 |
| Outstanding questions | Q-015 |

### DS-012 · Vendor approves. customer taps the notification

| Field | Value |
|---|---|
| Actor | Vendor → customer |
| User action | Vendor approves. customer taps the notification — After the vendor approves the service request |
| Expected system response (Designed) | Waiting for vendor approval → approval notification → Approved breakfast request and proof. The vendor decision occurs off-screen here. (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the vendor sees the request in the Pending tab. Its detail shows a schedule preview with Accept and Reject (DF-001-E013, DF-001-E014). Accept locks the request and checks the vendor's ownership and the approval deadline. It then creates the delivery cycles, reserves a locker compartment for each delivery, sets the payment deadline (24 hours by default), moves the request to PAYMENT_REQUIRED and pushes the customer (DF-001-E013). The push opens the subscription detail, which shows the *Vendor Approved Your Request!* payment layout (DF-001-E015). |
| Source-derived reading | Partly consistent |
| Next state | UI-013 Approved request and payment |
| Alternative branches | Reject requires a reason; the customer is pushed with the reason and the request becomes REJECTED. If the vendor does not decide, a job expires the request after the approval deadline and pushes the customer; the vendor is reminded before expiry. The customer can also open the detail from *My Active Subscriptions* (DF-001-E013, DF-001-E017). |
| Error scenarios | Accept fails with 409 when a delivery's locker is no longer free; the vendor app shows a conflicts dialog. Accept after the deadline is refused (APPROVAL_WINDOW_EXPIRED). Accept regenerates the schedule without the customer's fixes (DF-001-F002) and does not re-check capacity (DF-001-F003). With push disabled, the customer sees the new state on the next visit (DF-001-E013, DF-001-E014, DF-001-E015). |
| Screens | UI-012, UI-013, UI-040, UI-041 |
| Rules | DR-012, DR-013 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E013, DF-001-E014, DF-001-E015, DF-001-E017 |
| Findings | DF-001-F002, DF-001-F003 |
| Outstanding questions | CF-004 (a proof shown on a request still pending, UI-041); Q-003 |

### DS-013 · Back to Services

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Back to Services |
| Expected system response (Designed) | Waiting for vendor approval → Scheduled Services (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Back to Services* pops to the hub if it is on the stack, or otherwise replaces the screen with the hub (DF-001-E010). The waiting screen has no cancel action; cancellation is available from the subscription detail in any non-terminal state (DF-001-E018). |
| Source-derived reading | Consistent |
| Next state | UI-003 Scheduled Services |
| Alternative branches | System Back behaves like the button (pop). |
| Error scenarios | — |
| Screens | UI-012, UI-003 |
| Rules | DR-012 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E010, DF-001-E001 |
| Findings | — |
| Outstanding questions | — |

### DS-014 · Upload receipt, Submit Payment Proof

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Upload receipt, Submit Payment Proof — The approved customer has made the transfer and has a receipt to upload |
| Expected system response (Designed) | Approved breakfast request and proof → proof sent to vendor for verification (off-screen). My Active Subscriptions depicts the later active state. (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the payment layout shows: the amount (the stored server quote), the method *Bank Transfer*, and the vendor's bank name, account name, IBAN and account number, each with *Copy*. It also shows an exact-amount warning, a countdown to the payment deadline and *Upload Receipt* (camera or gallery) (DF-001-E015, DF-001-E016). The image goes to the generic upload endpoint (directory `docs`), and its URL is then posted as the proof. The server checks ownership, status and deadline, stores a PENDING_REVIEW proof, moves the request to PAYMENT_VERIFICATION and pushes both parties (DF-001-E016). The vendor reviews proofs in the *Accepted* tab: Confirm, Reject with a reason, or Request New Proof. Confirmation moves the request to PAYMENT_CONFIRMED and triggers activation, which pushes the customer (DF-001-E014, DF-001-E016, DF-001-E017). |
| Source-derived reading | Partly consistent |
| Next state | PAYMENT_VERIFICATION (under-review layout). After confirmation: ACTIVE, listed under *My Active Subscriptions* (UI-021). |
| Alternative branches | After a rejection, the upload layout returns with the reason, and the customer may upload again until the original deadline. The customer may cancel from the detail (DF-001-E015, DF-001-E016, DF-001-E018). |
| Error scenarios | A failed upload shows a message, and the customer can retry. An upload after the deadline is refused (PAYMENT_WINDOW_EXPIRED). The request expires even with a proof waiting for review (DF-001-F001). Any string is accepted as the proof URL (DF-001-F007). Activation failures are retried; after the maximum number of attempts they are only logged (DF-001-E017). |
| Screens | UI-013, UI-021, UI-042, UI-043, UI-150 |
| Rules | DR-014, DR-015, DR-133, DR-134 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-001-E014, DF-001-E015, DF-001-E016, DF-001-E017 |
| Findings | DF-001-F001, DF-001-F007 |
| Outstanding questions | Q-003 (who verifies, the review deadline, what follows each outcome); CF-004; Q-008 (cancellation after money is sent) |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-001 | UI-001 | Design 4192:523, Design 4278:1286 | Home: "Hi Maya! Your smart locker journey starts here". Smart Shops, Add New Locker / Buy Your Locker, My Orders And Lockers, My Gifts, Services, My Delivery. "!" info icons: Primary screen | Approve | Unverified | Partially Collected | DF-001-E001 | Home offers the *Services* tile that starts this flow, among six entries that match DR-001's list. The "!" markers belong to DR-002. The Home tile widgets show no such marker; the only information icon sits inside My Delivery's coming-soon notice. No visual equivalence is claimed. |
| DS-001 | UI-003 | Design 3922:230, Design 4327:373 | "Scheduled Services": "What would you like to subscribe to?" — Daily Breakfast (Popular), Dry Cleaning, "More services coming soon!": Primary screen | Approve | Unverified | Partially Collected | DF-001-E001 | Implemented as the services hub: title *Scheduled Services*, section *What would you like to subscribe to?*, Daily Breakfast with *Popular*, Dry Cleaning and the coming-soon card. It also has a *My Active Subscriptions* card at the top, which is always shown. |
| DS-002 | UI-003 | Design 3922:230, Design 4327:373 | "Scheduled Services": "What would you like to subscribe to?" — Daily Breakfast (Popular), Dry Cleaning, "More services coming soon!": Primary screen | Approve | Unverified | Partially Collected | DF-001-E001 | The card opens the packages; *Learn more* opens UI-005. Both designed transitions exist. |
| DS-002 | UI-005 | Design 3550:486 | Breakfast "How it works?" (Scheduled Delivery, We Prepare, We Deliver, Ready for Pickup): Primary screen | Approve | Unverified | Partially Collected | DF-001-E002 | Title *How it works?* and the four designed step titles, each with a body text and an illustration, in English and Arabic. |
| DS-002 | UI-006 | Design 3405:86 | "Breakfast Packages": category chips, vendor, contents, price "/ delivery", "Choose", "SOLD OUT": Primary screen | Approve | Unverified | Partially Collected | DF-001-E003 | Category chips, vendor, contents, price and *SOLD OUT* are implemented. The price has no "/ delivery" unit (DF-001-F008), and the whole card is the tap target instead of a *Choose* button. The *Cancel Anytime* badge in the footer waits for CF-003. |
| DS-002 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-001-E002 | The *How to Subscribe* texts exist as English and Arabic keys, but no screen shows them. The in-app help is UI-005. Where this help content belongs, and its plan vocabulary (*Daily / Weekly / Monthly*, CF-001), are open. |
| DS-003 | UI-005 | Design 3550:486 | Breakfast "How it works?" (Scheduled Delivery, We Prepare, We Deliver, Ready for Pickup): Primary screen | Approve | Unverified | Partially Collected | DF-001-E002 | *Continue* replaces the screen with the package list. |
| DS-003 | UI-006 | Design 3405:86 | "Breakfast Packages": category chips, vendor, contents, price "/ delivery", "Choose", "SOLD OUT": Primary screen | Approve | Unverified | Partially Collected | DF-001-E003 | As at DS-002: missing unit (DF-001-F008); badge wording open under CF-003. |
| DS-003 | UI-003 | Design 3922:230, Design 4327:373 | "Scheduled Services": "What would you like to subscribe to?" — Daily Breakfast (Popular), Dry Cleaning, "More services coming soon!": Primary screen | Approve | Unverified | Partially Collected | DF-001-E001 | Back from the package list returns here, because UI-005 was replaced. |
| DS-003 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-001-E002 | As at DS-002. |
| DS-004 | UI-006 | Design 3405:86 | "Breakfast Packages": category chips, vendor, contents, price "/ delivery", "Choose", "SOLD OUT": Primary screen | Approve | Unverified | Partially Collected | DF-001-E003, DF-001-E004 | A sold-out card is dimmed and cannot be tapped. The list is not filtered by the customer's locker locations (DF-001-R03). Missing unit (DF-001-F008); CF-003 badge. |
| DS-004 | UI-007 | Design 3403:85 | "Package Details": What's Included, Add Ons with prices, Notes (optional), Continue: Primary screen | Approve | Unverified | Partially Collected | DF-001-E005 | *What's Included*, add-ons with prices (toggle), an optional note (five lines, no length limit) and *Continue*, which is disabled when sold out. |
| DS-004 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-001-E002 | As at DS-002. |
| DS-005 | UI-007 | Design 3403:85 | "Package Details": What's Included, Add Ons with prices, Notes (optional), Continue: Primary screen | Approve | Unverified | Partially Collected | DF-001-E005 | *Continue* passes the package, add-ons and note to setup. |
| DS-005 | UI-009 | Design 4200:632, Design 4200:628, Design 3701:512, Design 3425:541, Design 3703:202, Design 3425:487, Design 3425:633 | "Subscription Setup": start date, delivery day, Subscription Type (One-Time / 2 Weeks / Full Month), time, locker. "Continue 42.00 JOD / month": Primary screen | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | All five fields exist, and the plan titles match. The One-Time caption reads *Try the service once*, while the plan schedules one delivery on each selected day of the first week (CF-001, Q-009). The CTA shows a total for all deliveries, not a monthly figure. |
| DS-005 | UI-010 | Design 3425:175 | "Review & Confirm" … "Payment will be requested after vendor approval" — Submit Request: Primary screen | Approve | Unverified | Partially Collected | DF-001-E010 | The review shows the designed payment note and *Submit Request*. CF-004 names this screen: the verdict waits for that decision, which the build and every customer artefact already meet as proposed. |
| DS-005 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-001-E002 | As at DS-002. |
| DS-005 | UI-157 | Design 3703:202 | Plan duration choices: Standalone action panel | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | Plan cards come from the package's plans. Breakfast allows One-Time, 2 Weeks and Full Month. Meaning and names are open (Q-009, CF-001). |
| DS-006 | UI-007 | Design 3403:85 | "Package Details": What's Included, Add Ons with prices, Notes (optional), Continue: Primary screen | Approve | Unverified | Partially Collected | DF-001-E005 | The screen is as designed; the defect lies in what *Continue* opens (DF-001-F004). |
| DS-006 | UI-008 | Design 4244:343 | "Locker Required … To continue, you'll need to purchase a locker first." — Buy a Locker / Not Now: Modal state | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | Not implemented as designed. A full-page error with the no-owned-locker text and Back is shown instead. The dedicated state is never emitted (DF-001-F004). Basis: source citation; build 19 equivalence unproven. |
| DS-007 | UI-008 | Design 4244:343 | "Locker Required … To continue, you'll need to purchase a locker first." — Buy a Locker / Not Now: Modal state | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | No reachable Buy a Locker action (DF-001-F004). |
| DS-008 | UI-008 | Design 4244:343 | "Locker Required … To continue, you'll need to purchase a locker first." — Buy a Locker / Not Now: Modal state | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | No Not Now control. The error page's Back returns to Package Details. Where Not Now should lead is Q-006. |
| DS-009 | UI-009 | Design 4200:632, Design 4200:628, Design 3701:512, Design 3425:541, Design 3703:202, Design 3425:487, Design 3425:633 | "Subscription Setup": start date, delivery day, Subscription Type (One-Time / 2 Weeks / Full Month), time, locker. "Continue 42.00 JOD / month": Primary screen | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | Entering the review calls server validation. Conflicts can be moved or skipped (DF-001-F002). Plan meaning is open (Q-009, CF-001). |
| DS-009 | UI-010 | Design 3425:175 | "Review & Confirm" … "Payment will be requested after vendor approval" — Submit Request: Primary screen | Approve | Unverified | Partially Collected | DF-001-E010 | The review shows the package price, add-ons, the server quote, blockers and field errors. CF-004 pending. |
| DS-009 | UI-007 | Design 3403:85 | "Package Details": What's Included, Add Ons with prices, Notes (optional), Continue: Primary screen | Approve | Unverified | Partially Collected | DF-001-E005 | The add-ons chosen here carry into setup; setup offers no add-on toggle. |
| DS-009 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-001-E002 | As at DS-002. |
| DS-009 | UI-157 | Design 3703:202 | Plan duration choices: Standalone action panel | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | As at DS-005. |
| DS-010 | UI-010 | Design 3425:175 | "Review & Confirm" … "Payment will be requested after vendor approval" — Submit Request: Primary screen | Approve | Unverified | Partially Collected | DF-001-E010 | *Submit Request*, with the quoted total as subtitle, opens the confirmation dialog. CF-004 pending. |
| DS-010 | UI-011 | Design 4210:691, Design 4210:692, Design 4216:694, Design 4216:695 | Store return/refund policy pop-up to accept before the request completes — described in a note, not drawn: Annotated placeholder (overlay) | Notes only | Unverified | Partially Collected | DF-001-E010, DF-001-E012 | Implemented as a confirmation dialog with a fixed sentence about the vendor's policy. No policy text, no vendor policy and no acceptance record exist (DF-001-F006). Q-015 decides the content and the acceptance action. |
| DS-010 | UI-012 | Design 3445:262, Design 3506:433 | "Your request is waiting for vendor approval." — Back to Services: Primary screen | Approve | Unverified | Partially Collected | DF-001-E010 | The submitted screen says the vendor will review the request and that a notification will follow approval; *Back to Services*. English and Arabic. |
| DS-010 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-001-E002 | As at DS-002. |
| DS-011 | UI-011 | Design 4210:691, Design 4210:692, Design 4216:694, Design 4216:695 | Store return/refund policy pop-up to accept before the request completes — described in a note, not drawn: Annotated placeholder (overlay) | Notes only | Unverified | Partially Collected | DF-001-E010, DF-001-E012 | Acceptance is the dialog's *Submit*, with no explicit consent control (DF-001-F006). |
| DS-011 | UI-012 | Design 3445:262, Design 3506:433 | "Your request is waiting for vendor approval." — Back to Services: Primary screen | Approve | Unverified | Partially Collected | DF-001-E010 | As at DS-010. |
| DS-011 | UI-010 | Design 3425:175 | "Review & Confirm" … "Payment will be requested after vendor approval" — Submit Request: Primary screen | Notes only | Unverified | Partially Collected | DF-001-E010 | Cancel in the dialog returns here with the request unsent. CF-004 pending. |
| DS-011 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-001-E002 | As at DS-002. |
| DS-012 | UI-012 | Design 3445:262, Design 3506:433 | "Your request is waiting for vendor approval." — Back to Services: Primary screen | Approve | Unverified | Partially Collected | DF-001-E010, DF-001-E015 | While waiting, the subscription detail shows an approval-deadline countdown. |
| DS-012 | UI-013 | Design 3460:94 | "Vendor Approved Your Request!" bank details, upload receipt, Submit Payment Proof (breakfast): Primary screen | Approve | Unverified | Partially Collected | DF-001-E015 | Implemented as the payment layout shown in PAYMENT_REQUIRED, and again after a rejected proof. The deadline and review outcomes depend on Q-003 (DF-001-F001). Bank details come live from the vendor's record (SYS-F007 impact). |
| DS-012 | UI-040 | Design 4230:321 | "Requests" — tab New. cards "Pending Approval" with Accept / Reject: Primary screen | Notes only | Unverified | Partially Collected | DF-001-E013, DF-001-E014 | The vendor list has tabs Pending, Accepted (with the payment reviews) and Cancelled, and offers Accept and Reject. Acceptance does not re-check capacity (DF-001-F003). The full vendor-side assessment belongs to the vendor flow. |
| DS-012 | UI-041 | Design 4239:627 | "Request Details" — Pending Approval. Accept / Reject: Primary screen | Notes only | Unverified | Partially Collected | DF-001-E013, DF-001-E014 | The detail has a schedule preview with Accept and Reject; a 409 opens a conflicts dialog. The preview omits the customer's conflict fixes (DF-001-F002). CF-004: the designed *Payment Proof — Approval Need* on a pending request has no counterpart in the build. |
| DS-013 | UI-012 | Design 3445:262, Design 3506:433 | "Your request is waiting for vendor approval." — Back to Services: Primary screen | Approve | Unverified | Partially Collected | DF-001-E010 | *Back to Services* pops to, or replaces with, the hub. |
| DS-013 | UI-003 | Design 3922:230, Design 4327:373 | "Scheduled Services": "What would you like to subscribe to?" — Daily Breakfast (Popular), Dry Cleaning, "More services coming soon!": Primary screen | Approve | Unverified | Partially Collected | DF-001-E001 | The hub refreshes the active-subscription count on return. |
| DS-014 | UI-013 | Design 3460:94 | "Vendor Approved Your Request!" bank details, upload receipt, Submit Payment Proof (breakfast): Primary screen | Notes only | Unverified | Partially Collected | DF-001-E015, DF-001-E016 | Amount, bank details with Copy, exact-amount warning, countdown and upload (camera or gallery). The countdown keeps running while the proof is under review (DF-001-F001). |
| DS-014 | UI-021 | Design 3702:572, Design 3702:571 | "My Active Subscriptions": cards with Pause / Cancel: Primary screen | Notes only | Unverified | Partially Collected | DF-001-E018, DF-001-E001 | Reached from the hub card. Pause, Resume and Cancel sit in the detail's actions sheet; whether list cards carry them was not traced. Cancellation and pause rules wait for Q-008, CF-003 and Q-009. |
| DS-014 | UI-042 | Design 4230:552 | "Payment Requests" tab. "Pending Payment approval". Payment Proof. Accept / Reject / Request New Proof: State variant (tab) | Notes only | Unverified | Partially Collected | DF-001-E014, DF-001-E016 | The vendor's payment reviews list includes the proof of an expired request, which can then no longer be confirmed (DF-001-F001). Q-003 pending. |
| DS-014 | UI-043 | Design 4239:996 | "Request Details" — Pending Payment approval. Accept / Reject / Request New Proof: Primary screen | Notes only | Unverified | Partially Collected | DF-001-E014, DF-001-E016 | Confirm, Reject (invalid proof, amount mismatch) and Request New Proof exist. Confirm records no received amount. Q-003 pending. |
| DS-014 | UI-150 | Design 5335:1110, Design 5335:1111 | "Breakfast – How to Subscribe" and "Dry Clean – How to Subscribe", English and Arabic: Help content | Notes only | Unverified | Partially Collected | DF-001-E002 | As at DS-002. |
| — | UI-245 | Sites 2506:911 | Home with Services tile: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-001-E001 | Home has the Services tile that this image shows. No visual equivalence is claimed. |

### Screen observations

No screenshot exists for this flow. The notes below are source-derived (Implemented) and unverified at runtime.

- **Language.** Every string read for this flow has English and Arabic keys at matching lines (DF-001-E010, DF-001-E015). Right-to-left layout and text fit were not observed.
- **Price clarity.** The list shows a bare price (DF-001-F008). The setup bar shows a client estimate until validation, then the server quote, and the review and dialog show the quoted total (DF-001-E008, DF-001-E010). The payment screen falls back to "JOD" when the currency is missing (DF-001-E015).
- **Deadlines.** The detail counts down to the approval deadline while the request is pending. In both payment states it counts down to the payment deadline, labelled *Payment due in*, including after the proof was uploaded (DF-001-E015; DF-001-F001).
- **Navigation.** The no-locker case is a full-page error with Back only (DF-001-F004). The waiting screen offers only *Back to Services*.
- **Accessibility.** TalkBack, large text and contrast were not exercised.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-001 · Home offers these entries: Smart Shops, Add New Locker / Buy Your Locker, My Orders And Lockers, My Gifts, Services, My Delivery.

| Field | Value |
|---|---|
| Requirement | Home offers these entries: Smart Shops, Add New Locker / Buy Your Locker, My Orders And Lockers, My Gifts, Services, My Delivery. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens Home |
| Enforced at | Client (Home layout) |
| Implementation behaviour | Implemented: Home builds six entries: add or buy a locker, Smart Shop, Gifts, Orders, Delivery and Services (DF-001-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | My Delivery shows a coming-soon notice (DF-001-E001). |
| Consistency | All six entries exist. The order differs from the depicted one, which the rule does not fix. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E001 |
| Rationale | All six entries are present, and in this flow the Services entry opens the hub. Which entries open a destination in the release is open under Q-018 and Q-022 (the handoff's decision line), as DF-019 records. |
| Findings | — |

### DR-004 · Two scheduled services are offered: Daily Breakfast (tagged "Popular") and Dry Cleaning. Others are "coming soon".

| Field | Value |
|---|---|
| Requirement | Two scheduled services are offered: Daily Breakfast (tagged "Popular") and Dry Cleaning. Others are "coming soon". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens Scheduled Services |
| Enforced at | Client (hub layout) |
| Implementation behaviour | Implemented: Daily Breakfast with *Popular*, Dry Cleaning, and *More services coming soon!*. A *My Active Subscriptions* card is always shown above them (DF-001-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E001 |
| Rationale | The rule is clear and met in the source. The open handoff point on when the *My Active Subscriptions* card appears (Q-018) does not change the two offered services. No linked Q or CF affects the rule. |
| Findings | — |

### DR-005 · Breakfast packages are listed with category chips (All, Arabic, Turkish, Healthy, Light), vendor name, contents, price "/ delivery" and "Choose". A package can be shown "SOLD OUT".

| Field | Value |
|---|---|
| Requirement | Breakfast packages are listed with category chips (All, Arabic, Turkish, Healthy, Light), vendor name, contents, price "/ delivery" and "Choose". A package can be shown "SOLD OUT". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer browses breakfast packages |
| Enforced at | Client (list); server (catalogue and sold-out rule) |
| Implementation behaviour | Implemented: an *All* chip plus categories from the server; cards with vendor, contents, price and currency; a *SOLD OUT* badge on a disabled card. The vendor's flag or a lack of capacity in the horizon makes a package sold out (DF-001-E003, DF-001-E004). No "/ delivery" unit and no *Choose* button (DF-001-E003). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Category names come from data; the depicted chips are examples. |
| Consistency | Partly consistent: unit missing (DF-001-F008). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E003, DF-001-E004 |
| Rationale | What makes a package sold out is a product decision on the handoff's line (Q-016). The source applies a vendor flag and a capacity horizon. |
| Findings | DF-001-F008 |

### DR-007 · Package details show "What's Included", optional paid add-ons each with a price, and an optional note.

| Field | Value |
|---|---|
| Requirement | Package details show "What's Included", optional paid add-ons each with a price, and an optional note. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens breakfast package details |
| Enforced at | Client (details); server (quote and snapshot) |
| Implementation behaviour | Implemented: *What's Included*, add-ons with prices and an optional note (DF-001-E005). The server charges each selected add-on on every delivery: (package price + add-ons) × deliveries. It snapshots add-on names and prices on submission (DF-001-E009, DF-001-E011). The note has no length limit in the app or on the server (DF-001-E005, DF-001-E009). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent with the depicted content. The per-delivery charge for add-ons is an implementation choice. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E005, DF-001-E009 |
| Rationale | Add-on prices and their charging unit are a product decision on the handoff's line (Q-016). |
| Findings | — |

### DR-008 · The breakfast eligibility dialog says an active locker is required to continue.

| Field | Value |
|---|---|
| Requirement | The breakfast eligibility dialog says an active locker is required to continue. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Customer; when Customer has no active locker |
| Enforced at | Client only, and failing open. The server deliberately does not enforce it. |
| Implementation behaviour | Implemented: the app keeps only served locations where the customer has an active locker subscription. If none match, it shows an error page whose text says a locker subscription at a served location is needed (DF-001-E006). If the customer's lockers cannot be read, it keeps every served location (DF-001-E006). The server states that no personal locker subscription is required; it checks coverage, location status and a free shared compartment per delivery (DF-001-E007). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | An unreadable locker list opens the gate. A direct API call bypasses it. |
| Consistency | Inconsistent: the layers disagree, and the designed dialog is not shown. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-001-E006, DF-001-E007 |
| Rationale | The rule text is clear. Whether breakfast requires a personal locker subscription is contradicted by the server's deliberate choice, and Q-006 and CF-018 must settle it. Basis: source citation; build 19 equivalence unproven. |
| Findings | DF-001-F004, DF-001-F005 |

### DR-009 · Breakfast setup collects a start date, delivery day, plan, time slot and locker. The pictured plans are One-Time, 2 Weeks and Full Month.

| Field | Value |
|---|---|
| Requirement | Breakfast setup collects a start date, delivery day, plan, time slot and locker. The pictured plans are One-Time, 2 Weeks and Full Month. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when An eligible customer configures breakfast delivery |
| Enforced at | Client (form); server (field rules, plan window) |
| Implementation behaviour | Implemented: the app collects a start date (two days ahead at the earliest, 90-day horizon) and delivery days (several allowed). It also collects the plan cards (*One-Time*, *2 Weeks*, *Full Month*, filtered by the package), a slot and a location (DF-001-E008). The server allows these three plans for breakfast. One-Time is the first occurrence of each selected day on or after the start; 2 Weeks covers 14 days and Full Month one calendar month. Delivery days must fall within the vendor's working days, and the start date must not be in the past (DF-001-E009). The One-Time caption reads *Try the service once* (DF-001-E008). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | The two-day lead time exists only in the app. |
| Consistency | Partly consistent. The fields and plan titles match. The One-Time caption differs from the design's *Try the service for one week* and from what the plan schedules. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E008, DF-001-E009 |
| Rationale | What One-Time covers and whether several days may be chosen are open: Q-009 and CF-001 here, with Q-010 and Q-021 on the handoff's line. |
| Findings | — |

### DR-010 · The review offers Submit Request and says payment follows vendor approval.

| Field | Value |
|---|---|
| Requirement | The review offers Submit Request and says payment follows vendor approval. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer reviews a service request before submitting it |
| Enforced at | Client (copy); server (a proof is accepted only after acceptance) |
| Implementation behaviour | Implemented: the review shows *Payment will be requested after vendor approval.* and *Submit Request* (DF-001-E010). The server refuses a proof unless the request is in PAYMENT_REQUIRED or PAYMENT_VERIFICATION (DF-001-E016). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent across the review, the waiting screen, the payment screen and the server. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E010, DF-001-E016 |
| Rationale | CF-004 names UI-010 and asks at which status a proof may be submitted. The rule is proposed for approval once CF-004 is decided as drafted (proof only after approval). |
| Findings | — |

### DR-011 · An annotation calls for a store return/refund policy overlay before a service request completes.

| Field | Value |
|---|---|
| Requirement | An annotation calls for a store return/refund policy overlay before a service request completes. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer selects Submit Request |
| Enforced at | Client only |
| Implementation behaviour | Implemented: a confirmation dialog shows a fixed sentence about the vendor's return and refund policy, and *Submit* sends the request. No policy text, no vendor policy and no acceptance record exist (DF-001-E010, DF-001-E011, DF-001-E012). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Partly consistent: an overlay exists, but the policy itself is absent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E010, DF-001-E012 |
| Rationale | Which services need consent, which text applies and what follows a refusal are open under Q-015. |
| Findings | DF-001-F006 |

### DR-012 · The request-submitted screen tells the customer to await vendor approval and a notification.

| Field | Value |
|---|---|
| Requirement | The request-submitted screen tells the customer to await vendor approval and a notification. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Request submitted |
| Enforced at | Client (copy) |
| Implementation behaviour | Implemented: the submitted screen says the vendor will review the request, and that once it is approved the customer will receive a notification to complete payment. English and Arabic (DF-001-E010). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent with the push sent on acceptance (DF-001-E013). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E010 |
| Rationale | The rule is clear and met in the source. The handoff's open point (Q-007, the state after a rejection or expiry) concerns later states, not this screen. No linked Q or CF affects it. |
| Findings | — |

### DR-013 · The annotation calls for the vendor approval notification to open the customer’s payment screen.

| Field | Value |
|---|---|
| Requirement | The annotation calls for the vendor approval notification to open the customer’s payment screen. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor and customer; when Customer opens the vendor approval notification |
| Enforced at | Server (push on acceptance); client (push routing and detail layout) |
| Implementation behaviour | Implemented: acceptance pushes an approval event with the subscription route. The app opens the subscription detail, which shows the payment layout in PAYMENT_REQUIRED (DF-001-E013, DF-001-E015). The customer can reopen it from *My Active Subscriptions* (DF-001-E001). |
| User-facing behaviour | Unverified: not observed in build 19. Push configuration was not read. |
| Exceptions | With push disabled, the customer finds the state in the list. |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E013, DF-001-E015 |
| Rationale | The rule is clear and met in the source. The handoff's question (which notification opens payment, and reopening from My Services) is answered by the built behaviour. No linked Q or CF affects it. |
| Findings | — |

### DR-014 · The transfer screen provides copy controls for the vendor bank name, account name and IBAN.

| Field | Value |
|---|---|
| Requirement | The transfer screen provides copy controls for the vendor bank name, account name and IBAN. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens the transfer instructions after approval |
| Enforced at | Client (rows); server (bank details only in the payment states) |
| Implementation behaviour | Implemented: Bank Name, Account Name, IBAN and Account Number rows, each with *Copy*, plus the vendor's payment note (DF-001-E015). The server returns the bank details only in PAYMENT_REQUIRED and PAYMENT_VERIFICATION, live from the vendor's service record (DF-001-E015). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A row is hidden when its value is empty. |
| Consistency | Consistent; adds the account number. Flow impact of SYS-F007: a change to the vendor's account shows on this screen at once, with no verification. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E015 |
| Rationale | The rule is clear and met in the source. No linked Q or CF affects copy controls. Data reliability is SYS-F007. |
| Findings | — |

### DR-015 · The customer can submit a screenshot or receipt as subscription payment proof.

| Field | Value |
|---|---|
| Requirement | The customer can submit a screenshot or receipt as subscription payment proof. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer has paid and has a receipt |
| Enforced at | Client (picker, upload); server (proof record) |
| Implementation behaviour | Implemented: an image from the camera or gallery is uploaded to the generic upload endpoint, directory `docs`, and the returned URL is posted (DF-001-E016). No PDF option and no size limit in the app. The server accepts any non-empty string as the URL (DF-001-F007). The deadline is the payment deadline (DF-001-E017). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Uploads after the deadline are refused. Receipts are served publicly (SYS-F014). |
| Consistency | Partly consistent: images only. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E016, DF-001-E017 |
| Rationale | Receipt formats, size limits and the deadline are open on the handoff's line (Q-002). The deadline also depends on Q-003 (DF-001-F001). |
| Findings | DF-001-F007 |

### DR-030 · Breakfast delivery is available to smart lockers only.

| Field | Value |
|---|---|
| Requirement | Breakfast delivery is available to smart lockers only. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Customer; when Customer chooses breakfast delivery |
| Enforced at | Server and client |
| Implementation behaviour | Implemented: breakfast requires a delivery location, which is a locker location. The server reserves a small shared compartment for each delivery. No address route exists for breakfast (DF-001-E007). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E007, DF-001-E006 |
| Rationale | The handoff ties this rule to Q-006. The drafted DF-001 answer keeps breakfast locker-only (D1-A), but the decision is pending. |
| Findings | — |

### DR-031 · Service help describes selecting the service, submitting, waiting for store approval, paying and uploading proof.

| Field | Value |
|---|---|
| Requirement | Service help describes selecting the service, submitting, waiting for store approval, paying and uploading proof. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Customer; when Customer reads the service instructions |
| Enforced at | Client (copy) |
| Implementation behaviour | Implemented: the in-app help (UI-005) shows delivery steps only. The subscribe sequence appears across the review note, the submitted screen and the payment footer (DF-001-E010, DF-001-E015). The *How to Subscribe* texts, which describe approval, transfer and receipt upload, exist but no screen uses them (DF-001-E002). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Partly consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E002, DF-001-E010 |
| Rationale | Where UI-150 is meant to appear, and its plan vocabulary, are open (CF-001, Q-009). |
| Findings | — |

### DR-131 · Locker Required offers Buy a Locker and Not Now. An annotation names the purchase page as the buy action’s destination.

| Field | Value |
|---|---|
| Requirement | Locker Required offers Buy a Locker and Not Now. An annotation names the purchase page as the buy action’s destination. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Customer has no active locker / No active locker |
| Enforced at | Client |
| Implementation behaviour | Implemented: Locker Required is not shown. The dedicated view has a Buy action to the locker purchase route but no Not Now, and it is unreachable (DF-001-E006). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Inconsistent. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-001-E006 |
| Rationale | Where Not Now returns is open (Q-006), and CF-018 decides whether any alternative route is offered. Basis: source citation; build 19 equivalence unproven. |
| Findings | DF-001-F004 |

### DR-132 · The note says the vendor supplies the policy during store application.

| Field | Value |
|---|---|
| Requirement | The note says the vendor supplies the policy during store application. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor applicant; when Vendor applies as a store and supplies its return/refund policy |
| Enforced at | None |
| Implementation behaviour | Not implemented: no return or refund policy field exists in vendor setup, vendor services, packages, providers or the mobile models. The only hit is the fixed sentence in the confirmation dialog (search record DF-001-E012). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Missing. |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-001-E012 |
| Rationale | Who owns the policy text and how acceptance is recorded are open under Q-015. DF-022-F005 records the same gap at checkout. |
| Findings | DF-001-F006 |

### DR-133 · The screen asks for the exact amount to be transferred.

| Field | Value |
|---|---|
| Requirement | The screen asks for the exact amount to be transferred. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Vendor approved |
| Enforced at | Client (copy); vendor review (reason AMOUNT_MISMATCH) |
| Implementation behaviour | Implemented: *Please transfer the exact amount to the vendor's bank account.* and *Please ensure you transfer the exact amount. Incorrect amounts may delay verification.*, with the server quote shown to two decimals (DF-001-E015). The vendor can reject a proof with AMOUNT_MISMATCH. Confirmation records no received amount (DF-001-E016). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E015, DF-001-E016 |
| Rationale | The rule is clear and met in the source. What follows a mismatch is the handoff's open point (Q-002). Q-003 decides the review outcomes but not this text. |
| Findings | — |

### DR-134 · The subscription help says activation follows vendor verification of the payment proof. The customer is then notified.

| Field | Value |
|---|---|
| Requirement | The subscription help says activation follows vendor verification of the payment proof. The customer is then notified. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor and customer; when Vendor has verified the customer’s subscription transfer proof |
| Enforced at | Server (state machine, activation); client (copy) |
| Implementation behaviour | Implemented: the payment footer says the vendor will verify the payment before activating, and that the customer will be notified (DF-001-E015). Confirmation pushes a payment-confirmed event. Activation then reserves lockers, moves to ACTIVE and pushes an activation event (DF-001-E016, DF-001-E017). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Activation failures are retried; after the maximum attempts they are only logged. A proof not reviewed by the deadline is never verified (DF-001-F001). |
| Consistency | Consistent on the happy path. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E015, DF-001-E016, DF-001-E017 |
| Rationale | Who verifies, within what time and what follows each outcome are open under Q-003. |
| Findings | DF-001-F001 |

### DR-138 · The breakfast help promises an in-app notification when breakfast reaches the customer’s locker.

| Field | Value |
|---|---|
| Requirement | The breakfast help promises an in-app notification when breakfast reaches the customer’s locker. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Customer; when Breakfast reaches the customer’s smart locker |
| Enforced at | Server (push on DELIVERED); client (copy) |
| Implementation behaviour | Implemented: UI-005 step 4 says *You'll be notified when your meal is ready for pickup.* (DF-001-E002). When the vendor or the delivery agent marks a breakfast delivery DELIVERED, the server pushes a cycle-delivered event. The customer's access code is returned only while the delivery is DELIVERED (DF-001-E019). |
| User-facing behaviour | Unverified: not observed in build 19. Push configuration was not read. |
| Exceptions | A failed delivery sends the customer no push (DF-001-R04). |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E002, DF-001-E019 |
| Rationale | The rule is clear and met in the source. No linked Q or CF affects it. Delivery operations are assessed in DF-006. |
| Findings | — |

### DR-002 · The feature information markers refer to explanatory text on the canvas.

| Field | Value |
|---|---|
| Requirement | The feature information markers refer to explanatory text on the canvas. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer or vendor; when User opens a feature explanation |
| Enforced at | Not applicable in the app if the markers are canvas annotations |
| Implementation behaviour | Implemented: the Home tile widgets carry no "!" marker. The only information icon sits inside My Delivery's coming-soon notice (DF-001-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent if the markers are canvas-only; not implemented if they are meant as in-app help. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E001 |
| Rationale | Whether the UI-001 markers ship as in-app explanations is open on the handoff's line (Q-018, Q-022). |
| Findings | — |

### DR-006 · Package lists carry the badges "Trusted Vendors", "Pause Anytime", "Cancel Anytime".

| Field | Value |
|---|---|
| Requirement | Package lists carry the badges "Trusted Vendors", "Pause Anytime", "Cancel Anytime". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer views the package list or review |
| Enforced at | Client (footer strip); server (cancellation behaviour) |
| Implementation behaviour | Implemented: a footer strip on the package list shows *Trusted Vendors*, *Pause Anytime* and *Cancel Anytime* (DF-001-E003). The customer can cancel at once in any non-terminal state, without vendor approval. After money is sent, no refund case is opened (DF-001-E018; DF-001-F001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | The badge text matches the design and the built cancellation. It conflicts with the designed vendor-reviewed cancellation (CF-003). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-001-E003, DF-001-E018 |
| Rationale | The badge wording waits for CF-003 and Q-008; the pause rules wait for Q-009 and DF-003. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The flow sells recurring breakfast deliveries paid by bank transfer straight to the vendor. The platform holds no money, and its refund cases are tracking records only. No platform fee or commission appears in the quote or on the subscription record. Trust and legal position are weakest where money has moved: a customer who paid on time can be expired without a refund record (F001), and the delivered schedule can differ from the one paid for (F002). The customer also agrees to a refund policy that is never shown (F006). The locker-sales funnel designed into DS-006 to DS-008 is not built (F004). | DF-001-E009, DF-001-E012, DF-001-E017, DF-001-E018 | DF-001-F001, DF-001-F002, DF-001-F004, DF-001-F006, DF-001-R01 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Built end to end in the source: catalogue, setup with conflict resolution, request, vendor decision, payment, verification and activation. It adds an active-subscriptions card, approval and payment countdowns, and a conflict resolver that the design does not show. Product decisions are open on plan meaning (Q-009, CF-001), eligibility (Q-006, CF-018), consent (Q-015), payment review (Q-003, CF-004) and cancellation (Q-008, CF-003). The *How to Subscribe* help is not in the app. | DF-001-E001, DF-001-E002, DF-001-E008, DF-001-E013 | DF-001-F005, Q-009, Q-006, Q-015, Q-003, Q-008 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The wizard is clear: server validation, alternatives for full slots, a quote before submitting, countdowns, copy controls and bilingual strings. Avoidable effort or error: a dead end without a matching locker (F004); prices without a unit (F008); the One-Time caption does not match its schedule. The countdown keeps saying *Payment due in* after the proof is uploaded. The list shows vendors that cannot serve the customer's lockers. The cancel confirmation says nothing about refunds. Accessibility was not exercised. | DF-001-E003, DF-001-E006, DF-001-E008, DF-001-E015, DF-001-E018 | DF-001-F004, DF-001-F008, DF-001-R03 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strengths: the price is computed on the server; validation runs again on submit; rows are locked and entities carry JPA versions; submit and accept are idempotent; the user comes from the token, with ownership checks on every customer and vendor action. Weaknesses: conflict fixes are not stored (F002); acceptance skips the capacity check (F003); expiry ignores a pending proof (F001); the proof URL is free text (F007); the locker rule is client-only (F005). Also: error code INVALID_DELIVERY_DAYS is reused for an empty proof URL; the note has no size limit; and, unverified, activation checks locker availability before reusing an existing reservation. | DF-001-E009, DF-001-E011, DF-001-E013, DF-001-E016, DF-001-E017, DF-001-E020 | DF-001-F001, DF-001-F002, DF-001-F003, DF-001-F005, DF-001-F007 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Operations have no CMS page for the deadlines (24-hour defaults are configurable only through the admin API), refund cases, retrying activation or forcing a cancellation (SYS-F004). Activation failures at the retry limit are only logged. Vendors are reminded before a request expires, but a failed delivery sends the customer nothing. Payout details change at once (SYS-F007). Transfer receipts are publicly served (SYS-F014). The vendor sees the customer's full phone in requests and reviews, as ticket FA-001 sanctions. | DF-001-E013, DF-001-E017, DF-001-E019, DF-001-E020, DF-001-E021 | SYS-F004, SYS-F007, SYS-F014, DF-001-R04, DF-001-R05 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One payment timeline: the payment clock stops at upload, and a review deadline escalates to operations. A refund case opens whenever a request with money sent ends without activation. The customer sees the current step and the next deadline. | DF-001-E016, DF-001-E017, DF-001-E018 | DF-001-R01 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The entry needs sign-in with a customer account and a backend. The isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-001). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Home *Services* tile for a signed-in customer. Second entry: a subscription push, which opens the subscription detail. |
| Evidence still needed | On the approved non-production backend, with a fictional customer and a fictional vendor offering breakfast: the hub, *How it works*, the package list and details in English and Arabic; setup with and without an owned locker at a served location, and with the locker list unreadable; a capacity conflict fixed by skip and move, then the vendor's preview and acceptance; the confirmation dialog; acceptance and rejection with the pushes; the payment screen and copy controls; a receipt upload, then confirmation, rejection and a new-proof request; expiry with a proof pending (with a shortened deadline set in configuration); cancellation in each state; and the APK build 19 behaviour of each finding. No real transfer is made. |

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06); nodes kept as listed in section 4 (for example Design 4192:523 for UI-001, 4244:343 for UI-008, 3460:94 for UI-013, Sites 2506:911 for UI-245) | — | — | Designed transitions are taken from the handoff | — |
| All | APK | Unverified: not reachable without a backend and a customer account; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-001 | Flutter | [`_order` main_dashboard_body.dart:57-64](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/main_dashboard_body.dart#L57-L64) | `_order` | 57-64 | Six Home entries; Services is last | DF-001-E001 |
| DS-001 | Flutter | [`servicesHubScreen` my_services.dart:33](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/my_services.dart#L33) | `servicesHubScreen` | 33 | The Services tile opens the hub | DF-001-E001 |
| DS-001 | Flutter | [`MyActiveSubscriptionsCard` services_hub_screen.dart:78-99](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L78-L99) | `MyActiveSubscriptionsCard` | 78-99 | Active-subscriptions card, always shown | DF-001-E001 |
| DS-002 | Flutter | [`showPopularBadge` services_hub_screen.dart:104-138](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L104-L138) | `showPopularBadge` | 104-138 | Daily Breakfast (Popular), Dry Cleaning, coming-soon card | DF-001-E001 |
| DS-002 | Flutter | [`_openPackages` services_hub_screen.dart:41-56](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart#L41-L56) | `_openPackages` | 41-56 | The card opens packages; *Learn more* opens How it works | DF-001-E001 |
| DS-002 | Flutter | [`ServiceHowItWorksScreen` service_how_it_works_screen.dart:33-93](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/how_it_works/service_how_it_works_screen.dart#L33-L93) | `ServiceHowItWorksScreen` | 33-93 | Four breakfast steps | DF-001-E002 |
| DS-003 | Flutter | [`pushReplacementNamed` service_how_it_works_screen.dart:119-128](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/how_it_works/service_how_it_works_screen.dart#L119-L128) | `pushReplacementNamed` | 119-128 | *Continue* replaces the screen with the package list | DF-001-E002 |
| DS-003 | Flutter | [`_loadFirstPageWithCategories` services_packages_bloc.dart:80-91](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/bloc/services_packages_bloc.dart#L80-L91) | `_loadFirstPageWithCategories` | 80-91 | Catalogue request with no locker location | DF-001-E003 |
| DS-004 | Flutter | [`_soldOut` service_package_card.dart:12-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/widgets/service_package_card.dart#L12-L37) | `_soldOut` | 12-37 | Sold-out card dimmed and not tappable | DF-001-E003 |
| DS-004 | Flutter | [`price` service_package_card.dart:97-111](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/widgets/service_package_card.dart#L97-L111) | `price` | 97-111 | Price and currency, no unit | DF-001-E003 |
| DS-004 | Flutter | [`_TrustFooter` service_packages_screen.dart:339-415](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/service_packages_screen.dart#L339-L415) | `_TrustFooter` | 339-415 | Trusted Vendors, Pause Anytime, Cancel Anytime | DF-001-E003 |
| DS-004 | Backend | [`listPackages` SubscriptionServiceCatalogController.kt:43-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceCatalogController.kt#L43-L67) | `listPackages` | 43-67 | Location filter is optional | DF-001-E004 |
| DS-004 | Backend | [`isSoldOut` SoldOutEvaluator.kt:35-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SoldOutEvaluator.kt#L35-L67) | `isSoldOut` | 35-67 | Sold-out rule over the horizon | DF-001-E004 |
| DS-005 | Flutter | [`_continueToSetup` service_package_detail_screen.dart:140-152](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/service_package_detail_screen.dart#L140-L152) | `_continueToSetup` | 140-152 | Passes package, add-ons and note | DF-001-E005 |
| DS-005 | Flutter | [`_restrictToUserLocations` subscription_setup_bloc.dart:171-194](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L171-L194) | `_restrictToUserLocations` | 171-194 | Keeps owned locations; fails open | DF-001-E006 |
| DS-005 | Backend | [`lockerSubscriptionRequired` SubscriptionValidationService.kt:116-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L116-L120) | `lockerSubscriptionRequired` | 116-120 | No personal locker subscription required; always false | DF-001-E007 |
| DS-006 | Flutter | [`_onInit` subscription_setup_bloc.dart:111-166](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L111-L166) | `_onInit` | 111-166 | Coverage and no-owned-locker cases emitted as load errors | DF-001-E006 |
| DS-006 | Flutter | [`SubscriptionSetupNoLocker` subscription_setup_state.dart:56-57](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_state.dart#L56-L57) | `SubscriptionSetupNoLocker` | 56-57 | Declared, never emitted | DF-001-E006 |
| DS-006 | Flutter | [`_LoadErrorView` subscription_setup_screen.dart:450-488](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart#L450-L488) | `_LoadErrorView` | 450-488 | Message and Back only | DF-001-E006 |
| DS-007 | Flutter | [`_NoLockerView` subscription_setup_screen.dart:490-538](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart#L490-L538) | `_NoLockerView` | 490-538 | Buy action, no Not Now, unreachable | DF-001-E006 |
| DS-007 | Flutter | [`lockerSubscriptionRequired` setup_review_view.dart:71-82](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/setup_review_view.dart#L71-L82) | `lockerSubscriptionRequired` | 71-82 | Review banner with Buy, only when the server flag is true | DF-001-E006 |
| DS-009 | Flutter | [`BreakfastSetupView` breakfast_setup_view.dart:16-121](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/breakfast_setup_view.dart#L16-L121) | `BreakfastSetupView` | 16-121 | Start date, days, plan, slot, location | DF-001-E008 |
| DS-009 | Flutter | [`_planMeta` breakfast_setup_view.dart:195-216](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/breakfast_setup_view.dart#L195-L216) | `_planMeta` | 195-216 | Plan titles and captions | DF-001-E008 |
| DS-009 | Flutter | [`pickSetupStartDate` breakfast_setup_view.dart:236-262](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/views/breakfast_setup_view.dart#L236-L262) | `pickSetupStartDate` | 236-262 | Two-day lead time, 90-day horizon | DF-001-E008 |
| DS-009 | Flutter | [`_onValidate` subscription_setup_bloc.dart:372-421](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L372-L421) | `_onValidate` | 372-421 | Server validation on entering the review | DF-001-E008 |
| DS-009 | Flutter | [`buildDraftBody` subscription_setup_bloc.dart:501-551](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L501-L551) | `buildDraftBody` | 501-551 | Request body including `slotOverrides` | DF-001-E010 |
| DS-009 | Backend | [`allowedFor` SubscriptionEnums.kt:61-75](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L61-L75) | `allowedFor` | 61-75 | Breakfast plans: One-Time, 2 Weeks, 1 Month | DF-001-E009 |
| DS-009 | Backend | [`generate` CycleGenerationService.kt:41-90](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleGenerationService.kt#L41-L90) | `generate` | 41-90 | Plan windows; One-Time covers each selected day once | DF-001-E009 |
| DS-009 | Backend | [`checkCycleAvailability` SubscriptionValidationService.kt:285-358](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L285-L358) | `checkCycleAvailability` | 285-358 | Free locker and slot capacity per delivery | DF-001-E009 |
| DS-009 | Backend | [`applySlotOverrides` SubscriptionValidationService.kt:413-463](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L413-L463) | `applySlotOverrides` | 413-463 | Skip or move a delivery | DF-001-E009 |
| DS-009 | Backend | [`collectFieldErrors` SubscriptionValidationService.kt:469-554](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L469-L554) | `collectFieldErrors` | 469-554 | Plan, date, days, slot and location rules | DF-001-E009 |
| DS-010 | Flutter | [`_showSubmitConfirmation` subscription_setup_screen.dart:229-356](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart#L229-L356) | `_showSubmitConfirmation` | 229-356 | Dialog with a fixed policy sentence | DF-001-E010 |
| DS-010 | Flutter | [`_onSubmit` subscription_setup_bloc.dart:423-496](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L423-L496) | `_onSubmit` | 423-496 | Submit, 409 conflicts, replay | DF-001-E010 |
| DS-010 | Backend | [`submit` ServiceSubscriptionController.kt:60-70](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/ServiceSubscriptionController.kt#L60-L70) | `submit` | 60-70 | POST with optional idempotency key; 201 | DF-001-E011 |
| DS-010 | Backend | [`submit` SubscriptionRequestService.kt:67-147](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L67-L147) | `submit` | 67-147 | Stored quote, approval deadline, add-on snapshot, pushes | DF-001-E011 |
| DS-010 | Backend | [`assertSubmittable` SubscriptionValidationService.kt:192-279](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L192-L279) | `assertSubmittable` | 192-279 | Re-validation and a quote including overrides (256, 276) | DF-001-E009 |
| DS-010 | Backend | [`quotedTotalPrice` ServiceSubscription.kt:108-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L108-L110) | `quotedTotalPrice` | 108-110 | Server quote stored; no override column in the entity | DF-001-E011 |
| DS-010 | DB | [`service_subscriptions` V81__service_subscriptions.sql:5](../../local/source/3lababee-new/src/main/resources/db/migration/V81__service_subscriptions.sql#L5) | `service_subscriptions` | 5 | Subscription table | DF-001-E011 |
| DS-011 | Backend | [`SubmitSubscriptionRequest` SubscriptionDtos.kt:46-90](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/dto/SubscriptionDtos.kt#L46-L90) | `SubmitSubscriptionRequest` | 46-90 | No acceptance or policy field | DF-001-E011 |
| DS-012 | Flutter | [`_tabLabelKeys` vendor_requests_screen.dart:23-27](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart#L23-L27) | `_tabLabelKeys` | 23-27 | Vendor tabs Pending, Accepted, Cancelled | DF-001-E014 |
| DS-012 | Flutter | [`AcceptVendorRequestEvent` vendor_request_detail_screen.dart:374-392](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_request_detail_screen.dart#L374-L392) | `AcceptVendorRequestEvent` | 374-392 | Reject and Accept on the request detail | DF-001-E014 |
| DS-012 | Backend | [`accept` VendorDecisionService.kt:149-198](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L149-L198) | `accept` | 149-198 | Deadline check, cycles, reservations, payment deadline, push; no capacity check | DF-001-E013 |
| DS-012 | Backend | [`regeneratePlans` VendorDecisionService.kt:265-297](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L265-L297) | `regeneratePlans` | 265-297 | Rebuilds the schedule without the customer's overrides | DF-001-E013 |
| DS-012 | Backend | [`reserveLeg` CycleReservationOrchestrator.kt:123-179](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L123-L179) | `reserveLeg` | 123-179 | Locker per delivery; conflict raises 409 | DF-001-E013 |
| DS-012 | Backend | [`SoldOutEvaluator` SoldOutEvaluator.kt:14-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SoldOutEvaluator.kt#L14-L26) | `SoldOutEvaluator` | 14-26 | Declares an authoritative re-check inside vendor accept | DF-001-E013 |
| DS-012 | Backend | [`expireApprovals` SubscriptionServiceScheduledJobs.kt:64-77](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L64-L77) | `expireApprovals` | 64-77 | Pending requests expire after the approval deadline | DF-001-E017 |
| DS-012 | Flutter | [`service_subscription` notification_navigation.dart:222-232](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L222-L232) | `service_subscription` | 222-232 | Push opens the subscription detail | DF-001-E015 |
| DS-012 | Flutter | [`_showsPaymentRequiredLayout` subscription_detail_screen.dart:41-49](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart#L41-L49) | `_showsPaymentRequiredLayout` | 41-49 | Payment layout when an upload is expected | DF-001-E015 |
| DS-013 | Flutter | [`_backToServices` subscription_submitted_screen.dart:17-27](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_submitted_screen.dart#L17-L27) | `_backToServices` | 17-27 | Pops to, or replaces with, the hub | DF-001-E010 |
| DS-014 | Flutter | [`_amountText` payment_required_view.dart:40-46](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L40-L46) | `_amountText` | 40-46 | Amount from the server quote | DF-001-E015 |
| DS-014 | Flutter | [`_BankDetailRow` payment_required_view.dart:705-790](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/payment_required_view.dart#L705-L790) | `_BankDetailRow` | 705-790 | Copy control on each bank row | DF-001-E015 |
| DS-014 | Flutter | [`activeDeadlineFor` subscription_status_helpers.dart:234-252](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_status_helpers.dart#L234-L252) | `activeDeadlineFor` | 234-252 | Payment countdown also during verification | DF-001-E015 |
| DS-014 | Flutter | [`_onUploadProof` subscription_detail_bloc.dart:129-171](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart#L129-L171) | `_onUploadProof` | 129-171 | Upload the image, then post its URL | DF-001-E016 |
| DS-014 | Flutter | [`uploadFiles` alababee_api.dart:824-830](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L824-L830) | `uploadFiles` | 824-830 | Generic upload, directory `docs` | DF-001-E016 |
| DS-014 | Flutter | [`_confirmRequestNewProof` vendor_payment_review_detail_screen.dart:254-305](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/payment_reviews/vendor_payment_review_detail_screen.dart#L254-L305) | `_confirmRequestNewProof` | 254-305 | Vendor asks for a new proof | DF-001-E014 |
| DS-014 | Backend | [`bankDetailsIfPayable` SubscriptionServiceMappers.kt:591-598](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L591-L598) | `bankDetailsIfPayable` | 591-598 | Bank details only in the payment states | DF-001-E015 |
| DS-014 | Backend | [`upload` PaymentProofService.kt:46-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L46-L106) | `upload` | 46-106 | Owner, status and deadline checks; any non-empty URL | DF-001-E016 |
| DS-014 | Backend | [`reject` PaymentProofService.kt:174-218](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L174-L218) | `reject` | 174-218 | Stays in verification with the same deadline | DF-001-E016 |
| DS-014 | Backend | [`findPendingReviewsForVendorServices` SubscriptionRepositories.kt:231-241](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/SubscriptionRepositories.kt#L231-L241) | `findPendingReviewsForVendorServices` | 231-241 | Review inbox ignores the subscription status | DF-001-E016 |
| DS-014 | Backend | [`expirePayments` SubscriptionServiceScheduledJobs.kt:91-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L91-L104) | `expirePayments` | 91-104 | Expires PAYMENT_REQUIRED and PAYMENT_VERIFICATION | DF-001-E017 |
| DS-014 | Backend | [`expireOne` SubscriptionJobWorkers.kt:35-64](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionJobWorkers.kt#L35-L64) | `expireOne` | 35-64 | No check for a proof under review; no refund case | DF-001-E017 |
| DS-014 | Backend | [`activate` SubscriptionActivationService.kt:78-141](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionActivationService.kt#L78-L141) | `activate` | 78-141 | Activation, reservations, push | DF-001-E017 |
| DS-014 | DB | [`payment_upload_sla_hours` V82__subscription_services_config_and_outbox.sql:6-7](../../local/source/3lababee-new/src/main/resources/db/migration/V82__subscription_services_config_and_outbox.sql#L6-L7) | `payment_upload_sla_hours` | 6-7 | 24-hour defaults for approval and payment | DF-001-E013 |
| — | Backend | [`cancel` SubscriptionRequestService.kt:190-247](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L190-L247) | `cancel` | 190-247 | Immediate customer cancellation; stage by status; no refund case | DF-001-E018 |
| — | Backend | [`openedBy` AdminCases.kt:46-52](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/AdminCases.kt#L46-L52) | `openedBy` | 46-52 | Declares a system-opened refund case on AFTER_PAYMENT cancellation | DF-001-E018 |
| — | Backend | [`applyForceCancel` SubscriptionAdminActionService.kt:169-228](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminActionService.kt#L169-L228) | `applyForceCancel` | 169-228 | Only an admin cancellation opens a refund case | DF-001-E018 |
| — | Backend | [`applyCycleTransition` VendorOperationsService.kt:203-261](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorOperationsService.kt#L203-L261) | `applyCycleTransition` | 203-261 | DELIVERED pushes the customer; FAILED does not | DF-001-E019 |
| — | Backend | [`AuthenticatedUser` CurrentUserIdArgumentResolver.kt:34-36](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L34-L36) | `AuthenticatedUser` | 34-36 | User identity from the token principal | DF-001-E020 |
| — | Backend | [`requireOwned` SubscriptionRequestService.kt:294-302](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L294-L302) | `requireOwned` | 294-302 | Customer ownership check | DF-001-E020 |
| — | Backend | [`customerRef` SubscriptionServiceMappers.kt:223-230](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L223-L230) | `customerRef` | 223-230 | Customer name, masked and full phone for vendor views | DF-001-E020 |
| All | CMS | Searched (re-run): no page for subscription services, packages, refund cases, payment reviews or activation; see DF-001-E021 and SYS-F004 | — | — | Operations have no CMS tool for this flow | DF-001-E021 |
| All | Device | Not traced: locker compartments are reserved on the server per delivery; door opening for the vendor's deposit and the customer's pickup belongs to DF-006 | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Package sold out | DS-004 | Availability | Source-derived | Cannot be chosen | The card is disabled and *Continue* on details is disabled; submission is refused with PACKAGE_SOLD_OUT | Partially Collected | DF-001-E003, DF-001-E005, DF-001-E009 | — |
| NS-2 No owned locker at a served location | DS-006 | Eligibility | Source-derived | Locker Required with Buy a Locker and Not Now | Error page with Back only | Verified | DF-001-E006 | DF-001-F004 |
| NS-3 Customer's locker list cannot be read | DS-005 | Eligibility | Source-derived | Clear refusal, or a retry | All served locations are kept and setup continues; the server does not check either | Verified | DF-001-E006, DF-001-E007 | DF-001-F005 |
| NS-4 Vendor covers none of the locations | DS-005 | Coverage | Source-derived | Clear message | Coverage error page with Back; the server also refuses with SERVICE_AREA_NOT_COVERED | Partially Collected | DF-001-E006, DF-001-E009 | — |
| NS-5 Slot full or locker busy for some deliveries | DS-009 | Capacity | Source-derived | Alternatives, then a consistent schedule | CAPACITY_FULL or SLOT_CONFLICT with alternatives; the customer moves or skips each one. The fixes are priced but not stored | Verified | DF-001-E009, DF-001-E013 | DF-001-F002 |
| NS-6 Two customers take the last place in a slot | DS-010, DS-012 | Concurrency | Source-derived | The second is refused or warned | Both pass validation (pending requests hold nothing); the vendor can accept both | Verified | DF-001-E009, DF-001-E013 | DF-001-F003 |
| NS-7 Duplicate request | DS-010 | Duplicate | Source-derived | Warning and confirmation | A duplicate warning on validation; submission without acknowledgement is refused with 409 | Partially Collected | DF-001-E009 | — |
| NS-8 Double tap or retry after a timeout | DS-010 | Idempotency | Source-derived | One request | The submit handler drops repeat taps; the idempotency key returns the same request on retry | Partially Collected | DF-001-E010, DF-001-E011 | — |
| NS-9 Offline at submission | DS-010 | Offline | Source-derived | Message; form kept | Network message; the form and the key are kept. Not observed | Partially Collected | DF-001-E010 | — |
| NS-10 Customer cancels the policy dialog | DS-011 | Consent | Source-derived | Nothing sent | Dialog closes; no request | Partially Collected | DF-001-E010 | — |
| NS-11 Vendor never responds | DS-012 | Timeout | Source-derived | Request ends with notice | After the approval deadline (24 hours by default) the request becomes EXPIRED and the customer is pushed; nothing was reserved | Partially Collected | DF-001-E013, DF-001-E017 | — |
| NS-12 Vendor rejects | DS-012 | State | Source-derived | Reason reaches the customer | A reason is required; the customer is pushed with it; REJECTED | Partially Collected | DF-001-E013 | — |
| NS-13 Vendor accepts after the deadline | DS-012 | State | Source-derived | Refused | APPROVAL_WINDOW_EXPIRED | Partially Collected | DF-001-E013 | — |
| NS-14 Locker no longer free at acceptance | DS-012 | Capacity | Source-derived | Clear refusal | 409 with a conflicts dialog in the vendor app; the request stays pending until it expires | Partially Collected | DF-001-E013, DF-001-E014 | DF-001-F002 |
| NS-15 No proof before the payment deadline | DS-014 | Timeout | Source-derived | Request ends; holds released | EXPIRED; reservations released; customer and vendor pushed | Partially Collected | DF-001-E017 | — |
| NS-16 Proof uploaded on time, not reviewed by the deadline | DS-014 | State transition | Source-derived | Not expired; review continues | EXPIRED; a later confirmation is refused; the proof stays in the vendor's inbox; no refund case | Verified | DF-001-E016, DF-001-E017 | DF-001-F001 |
| NS-17 Proof rejected or new proof requested near the deadline | DS-014 | State transition | Source-derived | A fresh upload window | The customer may re-upload only until the original deadline | Verified | DF-001-E016 | DF-001-F001 |
| NS-18 Amount transferred differs | DS-014 | Payment | Source-derived | Vendor can refuse; outcome defined | Reject reason AMOUNT_MISMATCH; confirmation records no received amount; what follows is Q-002 | Partially Collected | DF-001-E016 | — |
| NS-19 Proof URL not from an upload | DS-014 | Validation | Source-derived | Refused | Any non-empty string accepted | Verified | DF-001-E016 | DF-001-F007 |
| NS-20 Cancel before approval or before payment | DS-012, DS-013 | Cancellation | Source-derived | Immediate, nothing owed | Immediate; holds released; vendor pushed with the reason; stage BEFORE_APPROVAL or BEFORE_PAYMENT | Partially Collected | DF-001-E018 | — |
| NS-21 Cancel after the proof is uploaded, or after activation | DS-014 | Cancellation | Source-derived | Refund tracked | Recorded as BEFORE_PAYMENT in verification and AFTER_PAYMENT after confirmation; no refund case in either case | Verified | DF-001-E018 | DF-001-F001 |
| NS-22 Activation fails | DS-014 | Recovery | Source-derived | Retry, then operator action | Retried by a job; at the limit only logged; no CMS page (SYS-F004) | Partially Collected | DF-001-E017, DF-001-E021 | — |
| NS-23 Another customer's subscription ID | DS-012, DS-014 | Permission | Source-derived | Refused | Detail, proof and cancel refuse a non-owner (NOT_SUBSCRIPTION_OWNER); identity comes from the token, so SYS-F013 does not apply here | Partially Collected | DF-001-E020 | — |
| NS-24 Guest or unverified account | All | Permission | Source-derived | Signed-in, verified customers only | Guests are refused where the token user is required; unverified accounts pass (SYS-F012) | Partially Collected | DF-001-E020 | — |
| NS-25 Breakfast delivery fails | After DS-014 | Notification | Source-derived | Customer told | The vendor marks FAILED with a reason and the reservation is released; no customer push (DF-006) | Partially Collected | DF-001-E019 | — |
| NS-26 Breakfast not collected | After DS-014 | Operations | Unverified | Defined handling | No automatic handling found for an uncollected DELIVERED breakfast; searched terms listed in DF-001-E019 | Partially Collected | DF-001-E019 | — |
| NS-27 Vendor changes the package price after the request | DS-012, DS-014 | Price integrity | Source-derived | The agreed price holds | The stored quote and add-on snapshots are used; acceptance does not re-price | Partially Collected | DF-001-E011, DF-001-E015 | — |
| NS-28 Vendor changes bank details after approval | DS-014 | Payment | Source-derived | Customer pays the verified account | UI-013 shows the new details at once (SYS-F007) | Partially Collected | DF-001-E015 | — |
| NS-29 Arabic layout, large text and TalkBack | All | Accessibility | Unverified | Readable, mirrored, operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-001-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/dashboard/widgets/main_dashboard_body.dart:57-64`; `lib/presentation/screens/dashboard/widgets/my_services.dart:13-74`; `lib/presentation/screens/dashboard/widgets/my_delivery.dart:30-43`; `lib/presentation/screens/services_flow/services_hub/services_hub_screen.dart:26-138, 196-330, 358-400`; `lib/presentation/screens/services_flow/services_hub/widgets/my_active_subscriptions_card.dart:33-60`; `assets/translations/en.json:1750-1751, 2355-2374` | 2026-12-24 | Yes | DS-001, DS-002, DS-013, UI-001, UI-003, UI-245, UI-021, DR-001, DR-004, DR-002, AC-1 |
| DF-001-E002 | Source citation and search | Flutter | mobile: `lib/presentation/screens/services_flow/how_it_works/service_how_it_works_screen.dart:33-128`; `assets/translations/en.json:2303-2319, 2330`. Search: the `service_how_breakfast_*` keys (en.json:2311-2319) and any *how to subscribe* key are referenced nowhere in `lib` | 2026-12-24 | Yes | DS-002, DS-003, UI-005, UI-150, DR-031, DR-138 |
| DF-001-E003 | Source citation and search | Flutter | mobile: `lib/presentation/screens/services_flow/packages/service_packages_screen.dart:19, 301, 339-415`; `lib/presentation/screens/services_flow/packages/widgets/service_package_card.dart:12-37, 97-111, 174-186`; `lib/presentation/screens/services_flow/packages/bloc/services_packages_bloc.dart:80-91`; `assets/translations/en.json:2351-2353`. Search: no *per delivery* or *"/ delivery"* string in en.json and no unit or *Choose* label in the card | 2026-12-24 | Yes | DS-002, DS-003, DS-004, UI-006, DR-005, DR-006, DF-001-F008 |
| DF-001-E004 | Source citation | Backend | backend: `main/subscriptionservices/api/SubscriptionServiceCatalogController.kt:43-67`; `main/subscriptionservices/service/SoldOutEvaluator.kt:14-80`; `main/subscriptionservices/repo/SubscriptionRepositories.kt:286-303`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:253-321` | 2026-12-24 | Yes | DS-004, UI-006, DR-005, DF-001-F003 |
| DF-001-E005 | Source citation | Flutter | mobile: `lib/presentation/screens/services_flow/packages/service_package_detail_screen.dart:60-90, 116-155, 210-218, 261-321, 359-375` | 2026-12-24 | Yes | DS-004, DS-005, DS-006, DS-009, UI-007, DR-007 |
| DF-001-E006 | Source citation and search | Flutter | mobile: `lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart:111-213`; `.../subscription_setup/bloc/subscription_setup_state.dart:56-64`; `.../subscription_setup/subscription_setup_screen.dart:105-117, 450-538`; `.../subscription_setup/views/setup_review_view.dart:71-93`; `assets/translations/en.json:2554-2557, 2617`. Search: `SubscriptionSetupNoLocker` appears in `lib` only at its declaration and in the screen's switch; nothing emits it | 2026-12-24 | Yes | DS-005, DS-006, DS-007, DS-008, UI-008, DR-008, DR-131, AC-2, DF-001-F004, DF-001-F005 |
| DF-001-E007 | Source citation | Backend | backend: `main/subscriptionservices/service/SubscriptionValidationService.kt:68-74, 94-186, 529-533, 595-596`; `main/subscriptionservices/service/CycleReservationOrchestrator.kt:44-106` | 2026-12-24 | Yes | DS-005, DS-007, DR-008, DR-030, DF-001-F005 |
| DF-001-E008 | Source citation | Flutter | mobile: `lib/presentation/screens/services_flow/subscription_setup/views/breakfast_setup_view.dart:16-262`; `.../views/setup_total_price_bar.dart:7-134`; `.../views/setup_conflicts_view.dart:77-89, 206-218`; `.../bloc/subscription_setup_bloc.dart:284-321, 345-421`; `assets/translations/en.json:2636-2643` | 2026-12-24 | Yes | DS-009, UI-009, UI-157, DR-009, Q-009, CF-001 |
| DF-001-E009 | Source citation and search | Backend | backend: `main/subscriptionservices/domain/SubscriptionEnums.kt:61-75`; `main/subscriptionservices/service/CycleGenerationService.kt:41-90`; `main/subscriptionservices/service/SubscriptionValidationService.kt:192-279, 285-358, 371-463, 469-574`; `main/subscriptionservices/api/dto/SubscriptionDtos.kt:16-98`. Search: `slotOverride` and `slot_override` match only the DTOs and SubscriptionValidationService; no entity column or migration | 2026-12-24 | Yes | DS-004, DS-009, DS-010, DR-007, DR-009, DF-001-F002, DF-001-F003, DF-001-F008 |
| DF-001-E010 | Source citation | Flutter | mobile: `lib/presentation/screens/services_flow/subscription_setup/views/setup_review_view.dart:129, 216-217, 293-297, 421-443`; `.../subscription_setup/subscription_setup_screen.dart:80-87, 204-356`; `.../bloc/subscription_setup_bloc.dart:423-551`; `.../subscription_setup/subscription_submitted_screen.dart:17-110`; `assets/translations/en.json:2565-2566, 2655-2659`; `assets/translations/ar.json:2565-2566, 2656-2659` | 2026-12-24 | Yes | DS-009, DS-010, DS-011, DS-013, UI-010, UI-011, UI-012, DR-010, DR-011, DR-012, AC-3, DF-001-F002, DF-001-F006 |
| DF-001-E011 | Source citation | Backend, DB | backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:50-70, 163-164`; `main/subscriptionservices/service/SubscriptionRequestService.kt:67-147`; `main/subscriptionservices/domain/ServiceSubscription.kt:25-178`; resources: `db/migration/V81__service_subscriptions.sql:5, 24-25` | 2026-12-24 | Yes | DS-010, DS-011, DR-007, DF-001-F002, DF-001-F006 |
| DF-001-E012 | Search record (vendor policy and consent) | Backend, DB, Flutter | Terms `refund_policy`, `return_policy`, `returnPolicy`, `refundPolicy`, `policy_version`, `policyVersion`, `policyAccepted`, `terms_accepted`, `consent` in backend `src/main` (`.kt` and `.sql`): hits only for the checkout pricing-policy version. Term `policy` in `main/subscriptionservices` and `main/shops/domain`: no return or refund policy field. Mobile `lib/presentation/screens/services_flow` and `lib/data/models`: only the confirmation dialog (`subscription_setup_screen.dart:228, 295`) | 2026-12-24 | Yes | DS-010, DS-011, UI-011, DR-011, DR-132, DF-001-F006, Q-015 |
| DF-001-E013 | Source citation | Backend, DB | backend: `main/subscriptionservices/service/VendorDecisionService.kt:60-356`; `main/subscriptionservices/domain/SubscriptionStateMachine.kt:12-59`; `main/subscriptionservices/service/SoldOutEvaluator.kt:14-26, 76-80`; `main/subscriptionservices/service/CycleReservationOrchestrator.kt:123-179`; `main/subscriptionservices/domain/SubscriptionServiceConfiguration.kt:18-22`; resources: `db/migration/V82__subscription_services_config_and_outbox.sql:6-7` | 2026-12-24 | Yes | DS-010, DS-012, UI-040, UI-041, DR-012, DR-013, DF-001-F002, DF-001-F003 |
| DF-001-E014 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/requests/vendor_requests_screen.dart:23-27, 113, 250-280`; `.../requests/vendor_request_detail_screen.dart:25, 374-392`; `.../payment_reviews/vendor_payment_review_detail_screen.dart:185-210, 254-305` | 2026-12-24 | Yes | DS-012, DS-014, UI-040, UI-041, UI-042, UI-043, CF-004 |
| DF-001-E015 | Source citation | Flutter, Backend | mobile: `lib/application/notification_navigation.dart:222-232`; `lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart:41-49, 200-262`; `lib/presentation/screens/services_flow/subscription_status_helpers.dart:223-252`; `.../subscription_detail/widgets/payment_required_view.dart:40-120, 260-272, 637-790`; `.../subscription_detail/widgets/bank_details_card.dart:11-80`; `assets/translations/en.json:2512, 2526-2543`; backend: `main/subscriptionservices/service/SubscriptionRequestService.kt:166-184`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:245-251, 591-598` | 2026-12-24 | Yes | DS-012, DS-014, UI-012, UI-013, DR-013, DR-014, DR-031, DR-133, DR-134, AC-4, DF-001-F001 |
| DF-001-E016 | Source citation | Flutter, Backend, DB | mobile: `lib/presentation/screens/services_flow/subscription_detail/bloc/subscription_detail_bloc.dart:129-171`; `.../subscription_detail/widgets/payment_proof_section.dart:14-33`; `lib/data/api_services/alababee_api.dart:824-830, 1432-1433`; backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:92-102`; `main/subscriptionservices/service/PaymentProofService.kt:46-234`; `main/subscriptionservices/repo/SubscriptionRepositories.kt:231-241`; `main/subscriptionservices/api/dto/SubscriptionDtos.kt:135-145, 313-315`; resources: `db/migration/V81__service_subscriptions.sql:62` | 2026-12-24 | Yes | DS-014, UI-013, UI-042, UI-043, DR-010, DR-015, DR-133, DR-134, AC-3, AC-4, DF-001-F001, DF-001-F007 |
| DF-001-E017 | Source citation | Backend | backend: `main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt:64-104`; `main/subscriptionservices/jobs/SubscriptionJobWorkers.kt:35-64`; `main/subscriptionservices/service/SubscriptionTransitionSupport.kt:33`; `main/subscriptionservices/service/SubscriptionActivationService.kt:64-194` | 2026-12-24 | Yes | DS-012, DS-014, DR-015, DR-134, AC-4, DF-001-F001 |
| DF-001-E018 | Source citation and search | Backend, Flutter | backend: `main/subscriptionservices/api/ServiceSubscriptionController.kt:104-113`; `main/subscriptionservices/service/SubscriptionRequestService.kt:190-247`; `main/subscriptionservices/domain/AdminCases.kt:18-52`; `main/subscriptionservices/service/SubscriptionAdminActionService.kt:169-228`; mobile: `lib/presentation/screens/services_flow/subscription_status_helpers.dart:206-212`; `.../subscription_detail/widgets/subscription_actions_sheet.dart:80-163`; `assets/translations/en.json:2351-2352, 2499-2502`. Search: `ServiceRefundCase(` is constructed only at `SubscriptionAdminActionService.kt:216` and `SubscriptionAdminOpsService.kt:413` | 2026-12-24 | Yes | DS-013, DS-014, UI-021, DR-006, DF-001-F001, CF-003, Q-008 |
| DF-001-E019 | Source citation and search | Backend | backend: `main/subscriptionservices/service/VendorOperationsService.kt:146-261`; `main/subscriptionservices/service/SubscriptionRequestService.kt:175-180`; `main/subscriptionservices/api/dto/SubscriptionDtos.kt:147-178`. Search: the only cycle push types are SUBSCRIPTION_CYCLE_DELIVERED and SUBSCRIPTION_CYCLE_RETURN_READY; terms `uncollected`, `not picked`, `pickup window`, `overdue`, `noShow`, `missed` find only the admin overdue-occurrence listing | 2026-12-24 | Yes | DR-138, NS-25, NS-26, DF-001-R04 |
| DF-001-E020 | Source citation | Backend | backend: `main/config/CurrentUserIdArgumentResolver.kt:34-36`; `main/subscriptionservices/service/SubscriptionRequestService.kt:294-302`; `main/subscriptionservices/service/VendorDecisionService.kt:100, 312, 351-356`; `main/subscriptionservices/service/PaymentProofService.kt:112-136, 220-234`; `main/subscriptionservices/api/dto/SubscriptionDtos.kt:189-262`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:223-230`; shared sweep `local/evidence/shared/SYS-E024-authorization-sweep.md` | 2026-12-24 | Yes | NS-23, NS-24, SYS-F012, SYS-F013 |
| DF-001-E021 | Recorded CMS search (re-run) | CMS | `review_matrix.csv`, row DF-001, layer `cms`, and `local/evidence/traceability/TRC-G5-notes.md`. Re-run on cms `src` and `docs`, case-insensitive: `subscription-services`, `subscriptionservices`, `service-subscription`, `refund-case`, `breakfast`, `payment-review`, `vendor-services`, `activation`. Only hit: `activation` in `src/presentation/components/lockers/support/SupportIssuesWorkspace.tsx:767` (a drag setting, unrelated) | 2026-12-24 | Yes | SYS-F004, NS-22 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and its baseline log, and is cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-009 | The flow's blocking decision. DS-005 and DS-009 at UI-009 and UI-157 (what One-Time covers, several delivery days, the price unit); DR-009; DR-031 and UI-150 (help vocabulary); DR-006 (*Pause Anytime*) | DS-005, DS-009, UI-009, UI-157, UI-150, DR-009 and DR-031 stay *Notes only*. The DF-001 context (options D1-A to D1-C) is merged into the record that DF-004 drafted first. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-009) | Drafted |
| Q-003 | DS-012 (UI-041) and DS-014 (UI-013, UI-042, UI-043): who verifies the proof, the review deadline, and what follows each outcome; DR-134; DR-015 | DS-012, DS-014, UI-013, UI-042, UI-043 and DR-134 stay *Notes only*. The answer drives the correction of DF-001-F001. DF-001 context (D1-A to D1-C) merged. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-003) | Drafted |
| Q-015 | DS-010 and DS-011 (UI-010, UI-011); DR-011; DR-132; the handoff also lists DS-005 and DS-009 for DR-011 | DS-010, DS-011, UI-011, DR-011 and DR-132 stay *Notes only*. The answer defines the correction of DF-001-F006. Full record drafted with DF-001 as the primary context. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-015) | Drafted |
| Q-008 | Cancellation from the subscription detail before approval (UI-012 state), before payment (UI-013), after the proof upload and after activation (UI-021); CF-003 | UI-021 and DS-014 stay *Notes only*. The cancellation part of DF-001-F001 depends on it. DF-001 context (D1-A to D1-C) merged. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-008) | Drafted |
| Q-006 | DS-005 to DS-008 (UI-007, UI-008); DR-008, DR-030 and DR-131 (who must hold a locker, any non-locker route, where Not Now leads) | DS-005 to DS-008, UI-008, DR-008, DR-030 and DR-131 stay *Notes only*. The answer decides DF-001-F005 and the Not Now destination in DF-001-F004. DF-001 context (D1-A to D1-C) merged. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-006) | Drafted |
| CF-001 | UI-009 and UI-157 plan labels and the One-Time caption; UI-150 help (*Daily / Weekly / Monthly*); vendor plan names and request-card labels (UI-040) | UI-009, UI-157, UI-150, DR-009 and DR-031 stay *Notes only*. DF-001 context (D1-A to D1-C) merged into the record that DF-004 drafted first; the DF-004 plan names were reconciled with it. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-001) | Drafted |
| CF-003 | DS-004 at UI-006 (*Cancel Anytime*, DR-006); DS-014 at UI-021 (Pause and Cancel); vendor UI-024 and UI-044 in DF-003 | UI-006 rows, UI-021 and DR-006 stay *Notes only*. Full record drafted with DF-001 as the primary context. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-003) | Drafted |
| CF-004 | DS-012 at UI-041 (a proof needing approval on a pending request); UI-010 (*Payment will be requested after vendor approval*); DR-010 | UI-010 rows, UI-041 and DR-010 stay *Notes only*; they are proposed for approval once CF-004 is decided as drafted. Full record drafted with DF-001 as the primary context. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-004) | Drafted |
| CF-018 | DS-006 at UI-008 (Locker Required offers only the purchase); DR-008; DR-131 | DS-006 to DS-008 and UI-008 stay *Notes only*. DF-001 context (D1-A to D1-C) merged: breakfast stays locker-only, with no address switch. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-018) | Drafted |

## 12. Findings

### DF-001-F001 · Money already sent is ignored: a subscription whose proof awaits review expires at the payment deadline, and no refund case opens on expiry or cancellation

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-001 · DS-014 · UI-013, UI-042, UI-043, UI-021 · DR-134, DR-015 |
| Affected actor | Customer who has paid; vendor; operations |
| Preconditions | The subscription is in PAYMENT_REQUIRED. The customer transfers the amount and uploads a proof before the payment deadline (24 hours after acceptance by default). |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: (1) the customer uploads a proof, and the request moves to PAYMENT_VERIFICATION. (2) The vendor does not decide before the payment deadline, or rejects with a new-proof request and does not review the new upload in time. (3) The payment-expiry job moves the request to EXPIRED, releases the lockers and pushes both parties. (4) The vendor's later *Confirm* is refused, because EXPIRED has no exit, while the proof stays in the vendor's review list. Variant: the customer cancels while the proof is under review, or after confirmation; no refund case is opened. |
| Expected behaviour | Designed: the proof is sent to the vendor for verification, and activation follows verification (DS-014, DR-134). No design says what happens when the review is late. Implemented (declared in the code): a refund case records money returned outside the platform, and the system opens one when a paid subscription is cancelled ([`openedBy` AdminCases.kt:46-52](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/AdminCases.kt#L46-L52)). Proposed (platform practice): a proof uploaded on time stops the payment clock, and money sent is tracked to an outcome, either activation or refund. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the payment job selects PAYMENT_REQUIRED and PAYMENT_VERIFICATION past the deadline ([`expirePayments` SubscriptionServiceScheduledJobs.kt:91-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionServiceScheduledJobs.kt#L91-L104)). The worker does not check for a proof under review and opens no refund case ([`expireOne` SubscriptionJobWorkers.kt:35-64](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/jobs/SubscriptionJobWorkers.kt#L35-L64)). A rejection keeps the original deadline ([`reject` PaymentProofService.kt:174-218](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L174-L218)). EXPIRED is terminal (DF-001-E013), and transitions are asserted (DF-001-E017). The vendor's review list ignores the subscription status ([`findPendingReviewsForVendorServices` SubscriptionRepositories.kt:231-241](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/SubscriptionRepositories.kt#L231-L241)). The customer's countdown continues during review (DF-001-E015). Customer cancellation records PAYMENT_VERIFICATION as BEFORE_PAYMENT and never opens a refund case ([`cancel` SubscriptionRequestService.kt:190-247](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L190-L247)); only admin paths create one (DF-001-E018). |
| Evidence IDs | DF-001-E013, DF-001-E015, DF-001-E016, DF-001-E017, DF-001-E018 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | One deadline governs both the upload and the review, and the lifecycle treats PAYMENT_VERIFICATION as unpaid. The system path for refund cases that the code declares is not implemented. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A customer who paid on time loses the subscription. The money is held by the vendor, with no case or record in the app. The app shows *Expired* and offers Renew. |
| Business impact | Rating basis: a money defect (D02: never below High); High rather than Critical: it requires a late vendor review, and the money can be recovered by a vendor refund through support. Nothing prevents the expiry, and no refund record exists. Mahmoud decides whether the missing record makes it Critical. |
| Operational impact | Support must reconcile transfers manually. The vendor sees a proof it cannot confirm. Refund cases have no CMS page (SYS-F004). |
| Recommendation type | Correct |
| Recommended correction | When a proof is uploaded, stop the payment deadline and start a review deadline set by product; expire only PAYMENT_REQUIRED. Escalate an overdue review to operations. A rejection or new-proof request reopens a full upload window. A cancellation or expiry after a proof was uploaded or payment confirmed opens a refund case automatically. Stop the customer's countdown after upload. |
| Alternatives | Extend the deadline by a review allowance at upload: a smaller change, but still time-boxed. Or block expiry while a proof is PENDING_REVIEW and alert operations. |
| Acceptance criteria | The payment job never expires a subscription with a PENDING_REVIEW proof. The vendor can confirm it. After a rejection the customer has a full new window. Cancelling after a proof or a confirmation creates a refund case visible to operations. |
| Retest requirements | On the non-production backend with a shortened deadline: upload and wait past the deadline without review, then confirm; reject with a new-proof request near the deadline and upload again; cancel during verification and after activation, and check refund cases through the admin API. |
| Shared reference | SYS-F024. Flow-specific impact: subscriptions, where expiry is not paused during review and no refund case opens on expiry or cancellation; DF-002, DF-003 and DF-006 cite this finding. Related to DF-027-F003 |
| Status | Draft |

### DF-001-F002 · Conflict fixes are priced but not stored, so the vendor's acceptance schedules the original deliveries

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-001 · DS-009, DS-010, DS-012, DS-014 · UI-010, UI-041, UI-013 · DR-009 |
| Affected actor | Customer; vendor |
| Preconditions | Review validation reports a slot conflict (CAPACITY_FULL or SLOT_CONFLICT) for one or more deliveries. The customer moves or skips them and submits. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: the submit body carries `slotOverrides`. The server prices the overridden plan and stores the quote, but stores no overrides. The vendor's preview and acceptance rebuild the schedule from the stored fields without the overrides, and acceptance reserves lockers for the original slots. |
| Expected behaviour | No design covers conflicts. Implemented (declared in the code): the wizard's fixes skip or move a delivery, and the price is computed on the server from that plan (*the client-side price is never trusted*, [`quotedTotalPrice` ServiceSubscription.kt:108-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L108-L110)). Proposed (engineering baseline): the schedule the vendor accepts and the customer pays for is the one priced at submission. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the app sends the overrides ([`buildDraftBody` subscription_setup_bloc.dart:501-551](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L501-L551)). Submission builds cycle plans with them and quotes those plans ([`assertSubmittable` SubscriptionValidationService.kt:192-279](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L192-L279), lines 256 and 276). Neither the entity nor any migration stores them (search in DF-001-E009). Acceptance rebuilds the schedule without them ([`regeneratePlans` VendorDecisionService.kt:265-297](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L265-L297)), and the vendor's preview uses the same path. If the original conflict was a busy locker, acceptance fails with 409, and the request expires at the approval deadline. If it was capacity, acceptance succeeds: skipped deliveries are restored and moved ones return to their original times, while the amount due remains the quote for the fixed plan. For dry cleaning (DF-002), acceptance also re-reads the package turnaround, so a turnaround edit between submission and acceptance moves the return dates. |
| Evidence IDs | DF-001-E009, DF-001-E010, DF-001-E011, DF-001-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The submit contract carries the overrides into the price, but persistence and acceptance ignore them. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Breakfasts arrive at times the customer moved away from, or on days the customer skipped. Or the request fails silently at acceptance and expires. |
| Business impact | Price and delivered service diverge (money, D02). The vendor may deliver unpaid breakfasts into slots that were full. High: it affects every request that used a fix; recoverable through vendor and support action. |
| Operational impact | The vendor meets an acceptance conflict without knowing the customer had resolved it, and reschedules manually. |
| Recommendation type | Correct |
| Recommended correction | Store the overrides, or the planned schedule, with the request. Use them for the vendor preview and at acceptance. If an override no longer applies, re-quote and ask the customer to confirm. |
| Alternatives | Store the planned cycles at submission and reuse them at acceptance. Or remove move and skip, and ask the customer to choose another slot or start date. |
| Acceptance criteria | For a request with one skipped and one moved delivery, the vendor preview, the accepted cycles and the amount due all reflect the same plan. |
| Retest requirements | On the non-production backend: force a capacity conflict, skip one delivery and move another, submit, accept as the vendor, then compare cycles and amount. |
| Shared reference | None. The dry-clean request (DF-002) runs the same submission and acceptance code and cites this finding. |
| Status | Draft |

### DF-001-F003 · Vendor acceptance does not re-check slot capacity

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-001 · DS-010, DS-012 · UI-040, UI-041 |
| Affected actor | Vendor; customers sharing a slot |
| Preconditions | Several requests target the same slot occurrence while one place is left. All pass validation, because pending requests hold no capacity. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: two customers validate and submit for the same slot; the vendor accepts both. |
| Expected behaviour | No design statement. Implemented (declared in the code): the sold-out evaluator is *the authoritative re-check inside vendor-accept* ([`SoldOutEvaluator` SoldOutEvaluator.kt:14-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SoldOutEvaluator.kt#L14-L26)). Proposed: acceptance refuses, or warns, when a delivery's slot occurrence is at capacity. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: occupancy counts only cycles of subscriptions from PAYMENT_REQUIRED to ACTIVE, and cycles exist only after acceptance (DF-001-E004, DF-001-E013). Acceptance checks ownership, the approval deadline and a free locker per delivery, but never calls the capacity count ([`accept` VendorDecisionService.kt:149-198](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L149-L198)). The count is called only from validation and resume. |
| Evidence IDs | DF-001-E004, DF-001-E009, DF-001-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Capacity is checked only at the customer's validation, before any capacity is held. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A request may be accepted into a slot the vendor cannot serve, and deliveries may fail or be late. |
| Business impact | Vendor overbooking. No money, access or personal-data effect by itself. Lockers stay protected, because each delivery needs a free compartment. |
| Operational impact | The vendor manages the overflow manually. |
| Recommendation type | Correct |
| Recommended correction | At acceptance, count live occupancy for each delivery's slot and refuse with CAPACITY_FULL and alternatives, reusing the vendor's conflicts dialog. |
| Alternatives | Hold capacity from submission until the approval deadline. |
| Acceptance criteria | Accepting a request that would exceed the slot capacity for any delivery is refused with a clear message. |
| Retest requirements | Capacity 1, two requests for the same slot, accept both. |
| Shared reference | None. First confirmed here; DF-002 and DF-006 (vendor acceptance) cite it. DF-005 recorded the same gap without a finding. |
| Status | Draft |

### DF-001-F004 · A customer without a matching locker gets an error page with Back only; the designed Locker Required prompt never appears

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-001 · DS-006, DS-007, DS-008 · UI-008 · DR-008, DR-131 |
| Affected actor | Customer without an active locker subscription at a location the vendor serves |
| Preconditions | The customer's locker list can be read, and none of its locations is served by the vendor. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: Package Details, then *Continue*. Setup starts and shows the error page. |
| Expected behaviour | Designed: Locker Required, *To continue, you'll need to purchase a locker first.*, with Buy a Locker (to the locker purchase page) and Not Now (UI-008, DR-008, DR-131, AC-2). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the bloc emits a load error with the no-owned-locker text ([`_onInit` subscription_setup_bloc.dart:111-166](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L111-L166)), which the screen shows with Back only ([`_LoadErrorView` subscription_setup_screen.dart:450-488](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart#L450-L488)). The dedicated state exists, but nothing emits it ([`SubscriptionSetupNoLocker` subscription_setup_state.dart:56-57](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_state.dart#L56-L57)); its view has Buy but no Not Now. The review banner's Buy needs a server flag that is always false (DF-001-E006, DF-001-E007). |
| Evidence IDs | DF-001-E006, DF-001-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The no-owned-locker case is wired as a load error instead of the dedicated state. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A dead end: no path to buy a locker from the flow. The customer has to find *Buy Your Locker* on Home. |
| Business impact | Locker and subscription sales are lost at the point of intent. A secondary branch with a workaround: Medium. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Emit the no-locker state for this case and show Locker Required with Buy a Locker (the purchase page) and Not Now (back to Package Details, or as Q-006 decides). Keep the coverage message separate. |
| Alternatives | Check the customer's lockers on Package Details and show the prompt before setup opens. |
| Acceptance criteria | AC-2: a customer without a locker at a served location sees Locker Required. Buy a Locker opens the purchase page, and Not Now returns as decided. |
| Retest requirements | Fictional customers with no locker, and with a locker at an unserved location; tap both actions; English and Arabic. |
| Shared reference | None. Related: Q-006, CF-018. |
| Status | Draft |

### DF-001-F005 · The active-locker requirement exists only in the app, which fails open; the server deliberately does not require it

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-001 · DS-005, DS-006, DS-009, DS-010 · UI-008, UI-009 · DR-008, DR-030 |
| Affected actor | Customer; vendor |
| Preconditions | The app cannot read the customer's lockers (network error, missing profile), or a client calls the API directly. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: the locker read fails, so all served locations are kept, and setup and submission continue without a locker subscription. |
| Expected behaviour | Designed: an active locker is required to continue (DR-008; ticket precondition). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the server states that the customer does not rent a locker, so no personal locker subscription is required ([`lockerSubscriptionRequired` SubscriptionValidationService.kt:116-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L116-L120)). The app keeps only owned locations, and on any failure keeps all of them ([`_restrictToUserLocations` subscription_setup_bloc.dart:171-194](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/bloc/subscription_setup_bloc.dart#L171-L194)). The server requires a served location and a free shared compartment for every delivery (DF-001-E007). |
| Evidence IDs | DF-001-E006, DF-001-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The two layers implement different rules: the server deliberately serves any customer at a served location; the app tries to apply DR-008 and fails open. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The same customer may be allowed or refused depending on a network read. |
| Business impact | If the locker subscription is intended, it is not enforced; if not, the app refuses customers the server would accept. No money, access or personal-data defect: deliveries use shared compartments reserved per delivery. |
| Operational impact | Support cannot explain eligibility consistently. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide the rule (Q-006, CF-018). Under D1-A, enforce it on the server, and make the app fail closed with a retry. Under D1-B, remove the app gate and the Locker Required state. |
| Alternatives | D1-B with a clear picker of all served locations. |
| Acceptance criteria | The server and the app give the same answer for a customer without a locker subscription, with and without a network failure. |
| Retest requirements | An API call without a locker subscription; the app with the locker read failing. |
| Shared reference | None. Related: Q-006, CF-018. |
| Status | Draft |

### DF-001-F006 · The customer agrees to a vendor return and refund policy that is never shown, and acceptance is not recorded

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-001 · DS-010, DS-011 · UI-011 · DR-011, DR-132 |
| Affected actor | Customer; vendor; the company |
| Preconditions | Any submission. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: *Submit Request*, then the dialog, then *Submit*. |
| Expected behaviour | Designed: a store return or refund policy overlay is accepted before the request completes (DR-011, UI-011), and the vendor supplies the policy during store application (DR-132). Who owns the text, which version applies and how acceptance is recorded are open (Q-015). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the dialog shows a fixed sentence with no policy text or link, and *Submit* sends the request ([`_showSubmitConfirmation` subscription_setup_screen.dart:229-356](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_setup/subscription_setup_screen.dart#L229-L356)). No vendor policy field exists (search record DF-001-E012). The submit body and the subscription record hold no acceptance, version or time ([`SubmitSubscriptionRequest` SubscriptionDtos.kt:46-90](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/dto/SubscriptionDtos.kt#L46-L90)). |
| Evidence IDs | DF-001-E010, DF-001-E011, DF-001-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | There is no policy model (owner, text, version) and no acceptance record. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The customer agrees to terms never shown, and refund expectations are unclear. |
| Business impact | A weak position in a refund dispute; the same gap as DF-022-F005 at checkout. |
| Operational impact | Support has no record of what a customer accepted. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Apply the Q-015 answer: show the applicable policy, whether the vendor's approved text or the platform's standard terms, and store the policy version and acceptance time with the request. |
| Alternatives | Platform standard terms only (Q-015 option B). |
| Acceptance criteria | The dialog shows or links the applicable policy. The subscription stores its version and the acceptance time. Declining leaves no request. |
| Retest requirements | Submit as a fictional customer and read the record through the admin API. |
| Shared reference | SYS-F020. Flow-specific impact: subscription requests (DR-011, DR-132); DF-002 cites this finding |
| Status | Draft |

### DF-001-F007 · The subscription payment proof accepts any string as the image URL

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-001 · DS-014 · UI-013, UI-042, UI-043 · DR-015 |
| Affected actor | Customer acting on their own subscription; vendor |
| Preconditions | The caller's own subscription is in PAYMENT_REQUIRED. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: post a proof whose URL is any non-empty string. |
| Expected behaviour | Designed: a screenshot or receipt image (DR-015). Proposed (security baseline): accept only a file the caller uploaded for this purpose. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the proof request is a bare string ([`UploadProofRequest` SubscriptionDtos.kt:313-315](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/dto/SubscriptionDtos.kt#L313-L315)). The server checks only that it is not empty, and uses error code INVALID_DELIVERY_DAYS when it is ([`upload` PaymentProofService.kt:46-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L46-L106)). The app uploads receipts to the public `docs` directory (DF-001-E016; SYS-F014). |
| Evidence IDs | DF-001-E016 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The proof references a free-text URL instead of an upload owned by the caller. The same pattern as DF-008-F002, in different code. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None for honest customers. |
| Business impact | A vendor can be shown an external link, or another customer's public receipt, as proof. The vendor's review is the control. Rated as DF-008-F002. |
| Operational impact | Misleading proofs reach the vendor. |
| Recommendation type | Correct |
| Recommended correction | Bind the proof to an upload created by the same user for payment proof, serve it privately (SYS-F014), and return a specific error code. |
| Alternatives | Validate that the URL points to the platform's upload store, under the caller's upload. |
| Acceptance criteria | A proof whose URL was not produced by the caller's upload is refused with a clear code. |
| Retest requirements | An API call with an external URL and with another user's upload. |
| Shared reference | None. Same pattern as DF-008-F002 on the subscription proof endpoint; held for sprint 9 as a SYS-F014 addition with DF-008-F002. |
| Status | Draft |

### DF-001-F008 · Package prices are shown without the per-delivery unit

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-001 · DS-002, DS-003, DS-004 · UI-006 · DR-005 |
| Affected actor | Customer |
| Preconditions | None. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: open the breakfast package list. |
| Expected behaviour | Designed: each package shows its price with "/ delivery" (DR-005, UI-006). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the card shows the price and currency only ([`price` service_package_card.dart:97-111](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/packages/widgets/service_package_card.dart#L97-L111)). No per-delivery string exists (search in DF-001-E003). The server charges price × deliveries (DF-001-E009). The review shows the total before submission (DF-001-E010). |
| Evidence IDs | DF-001-E003, DF-001-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The unit label is omitted. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The price may be read as the price of the plan; the review total corrects this before submission. |
| Business impact | Possible abandonment when the total appears. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Show the per-delivery unit, in English and Arabic, on the cards and on Package Details. |
| Alternatives | Also show an estimated plan total on setup before validation; the client estimate already exists. |
| Acceptance criteria | Cards and details show the unit in both languages. |
| Retest requirements | Package list and details in English and Arabic. |
| Shared reference | None |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-001-R01 | F. Improvement | Requires Product Decision | One payment timeline: the payment clock stops at upload, a review deadline escalates to operations, a rejection reopens the window, and a refund case opens whenever a request with money sent ends without activation | The current single deadline expires paid requests, and refunds are untracked (DF-001-E016, DF-001-E017, DF-001-E018; DF-001-F001) | Yes: Q-003, Q-008 |
| DF-001-R02 | B. Product | Requires Product Decision | One eligibility rule for breakfast, enforced on the server, with the Locker Required prompt as designed | The layers disagree, and the designed prompt is not reached (DF-001-E006, DF-001-E007; DF-001-F004, DF-001-F005) | Yes: Q-006, CF-018 |
| DF-001-R03 | C. UI/UX | Simplify | Send the customer's locker location (or served locations) to the catalogue, so the list shows only packages that can be delivered to them | The catalogue supports a location filter that the app does not use; the customer learns of non-coverage only in setup (DF-001-E003, DF-001-E004) | No |
| DF-001-R04 | E. Operational | Requires Product Decision | Define what happens to a failed or uncollected breakfast: notify the customer, decide on a credit or replacement, and say whether the delivery counts | FAILED sends the customer no push; no handling of uncollected deliveries was found (DF-001-E019) | Yes: new question for DF-006 |
| DF-001-R05 | E. Operational | Implement | Give operations a CMS view over the existing admin API: deadlines, reviews past their deadline, activation failures, refund cases and forced cancellation | Admin APIs exist, but no CMS page uses them; activation failures are only logged (DF-001-E017, DF-001-E021; SYS-F004) | No |

### DF-001-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: acceptance sets one payment deadline (24 hours by default). Upload moves the request to PAYMENT_VERIFICATION, but the same deadline still applies. A rejection keeps it. The payment job expires PAYMENT_REQUIRED and PAYMENT_VERIFICATION alike. A late confirmation is refused. Customer cancellation never opens a refund case. The customer's countdown keeps running during review. |
| Intended behaviour | Designed: the proof is sent to the vendor for verification, and activation follows verification (DS-014, DR-134). No business statement covers late reviews or refunds. |
| Identified problem | A customer who paid on time can lose the subscription with no record of the money sent. The vendor sees a proof it cannot confirm. |
| Supporting evidence (IDs) | DF-001-E015, DF-001-E016, DF-001-E017, DF-001-E018 |
| Root cause | The upload and the review share one deadline, and the system path for refund cases declared in the code is not implemented. |
| User impact | Paid customers expired; unclear refunds. |
| Business impact | Hypothesis: disputes and support load wherever vendors review slowly. Not measured. |
| Operational impact | Manual reconciliation outside the system; no CMS page for refund cases. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: upload closes the payment window and opens a review window set by product. When the review window passes, the case goes to an operations queue, and the subscription is not expired. A rejection or new-proof request gives a fresh upload window. Confirmation activates and notifies. Any end without activation after a proof upload or confirmation (expiry by operations, cancellation by either side) opens a refund case, which the customer can see. The customer sees *Under review* without a payment countdown. |
| Alternatives, with advantages and disadvantages | (a) Extend the deadline by a fixed review allowance at upload: smallest change, still time-boxed. (b) Block expiry while a proof is pending, with an alert: simple, but needs an operations owner. (c) Full model as proposed: clearest, but needs product decisions and work on two layers. |
| Dependencies and implementation considerations | Q-003 (review deadline and owner), Q-008 (refund rules), Q-015 (policy text); SYS-F004 (CMS queue); DF-008-F001 for orders, so that both payment gates behave alike. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: no subscription with a proof under review expires. Measure the count of expiries in PAYMENT_VERIFICATION and the time from upload to decision. |
| Acceptance and retest criteria | As in DF-001-F001. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (review deadline, operations ownership, refund policy) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Vendor accepts: one 24 h deadline"] --> a2["Proof uploaded: PAYMENT_VERIFICATION"]
    a2 --> a3["Deadline passes before review"] --> a4["EXPIRED; late confirm refused; no refund case"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Vendor accepts: upload window"] --> b2["Proof uploaded: review window starts"]
    b2 --> b3["Vendor confirms: ACTIVE"]
    b2 --> b4["Review overdue: operations queue"]
    b2 --> b5["Rejected: fresh upload window"]
    b4 --> b6["Ends without activation: refund case"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-001 (whole flow) | Notes only | Unverified | Partially Collected | DF-001-E001, DF-001-E006, DF-001-E010, DF-001-E013, DF-001-E015, DF-001-E016, DF-001-E017, DF-001-E021 | In the source the breakfast request is built end to end, in English and Arabic. Not yet observed in build 19 (no test account or backend). Corrections are needed: paid requests can expire while the proof is under review; schedule fixes are not stored; the no-locker prompt is not reached; and the policy acceptance is not recorded. Plans, eligibility, consent, payment review and cancellation wait for Q-009, Q-006, Q-015, Q-003 and Q-008. |
| `DF-001/DS-001` | Approve | Unverified | Partially Collected | DF-001-E001 | The Home Services tile opens Scheduled Services. |
| `DF-001/DS-001/UI-001` | Approve | Unverified | Partially Collected | DF-001-E001 | Home offers the Services tile among the six designed entries. |
| `DF-001/DS-001/UI-003` | Approve | Unverified | Partially Collected | DF-001-E001 | Scheduled Services shows Daily Breakfast (Popular), Dry Cleaning and a coming-soon card. |
| `DF-001/DS-002` | Approve | Unverified | Partially Collected | DF-001-E001, DF-001-E002, DF-001-E003 | The breakfast card opens the packages; *Learn more* opens How it works. |
| `DF-001/DS-002/UI-003` | Approve | Unverified | Partially Collected | DF-001-E001 | Both designed exits from the hub exist. |
| `DF-001/DS-002/UI-005` | Approve | Unverified | Partially Collected | DF-001-E002 | How it works shows the four designed steps. |
| `DF-001/DS-002/UI-006` | Approve | Unverified | Partially Collected | DF-001-E003 | The package list is built. The price lacks its per-delivery unit, and the *Cancel Anytime* wording waits for CF-003. |
| `DF-001/DS-002/UI-150` | Notes only | Unverified | Partially Collected | DF-001-E002 | The How to Subscribe texts exist but no screen shows them; placement and plan names are open (CF-001). |
| `DF-001/DS-003` | Approve | Unverified | Partially Collected | DF-001-E002, DF-001-E003 | *Continue* opens the package list. |
| `DF-001/DS-003/UI-005` | Approve | Unverified | Partially Collected | DF-001-E002 | *Continue* replaces How it works with the package list. |
| `DF-001/DS-003/UI-006` | Approve | Unverified | Partially Collected | DF-001-E003 | As above: price unit missing; badge wording open under CF-003. |
| `DF-001/DS-003/UI-003` | Approve | Unverified | Partially Collected | DF-001-E001 | Back from the package list returns to the hub. |
| `DF-001/DS-003/UI-150` | Notes only | Unverified | Partially Collected | DF-001-E002 | Help content not shown in the app; open under CF-001. |
| `DF-001/DS-004` | Approve | Unverified | Partially Collected | DF-001-E003, DF-001-E004, DF-001-E005 | A package that is not sold out opens its details; a sold-out package cannot be chosen. |
| `DF-001/DS-004/UI-006` | Approve | Unverified | Partially Collected | DF-001-E003, DF-001-E004 | Sold-out handling is built. Price unit missing; the list is not filtered by the customer's lockers. |
| `DF-001/DS-004/UI-007` | Approve | Unverified | Partially Collected | DF-001-E005 | Details show What's Included, priced add-ons, a note and Continue. |
| `DF-001/DS-004/UI-150` | Notes only | Unverified | Partially Collected | DF-001-E002 | Help content not shown in the app. |
| `DF-001/DS-005` | Notes only | Unverified | Partially Collected | DF-001-E005, DF-001-E006, DF-001-E007 | Continue opens setup for a customer with a locker at a served location. The app's locker check fails open and the server does not apply it; the rule waits for Q-006. |
| `DF-001/DS-005/UI-007` | Approve | Unverified | Partially Collected | DF-001-E005 | Continue passes the package, add-ons and note to setup. |
| `DF-001/DS-005/UI-009` | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | All setup fields are built. What One-Time covers, and its caption, wait for Q-009 and CF-001. |
| `DF-001/DS-005/UI-010` | Approve | Unverified | Partially Collected | DF-001-E010 | The review says payment follows vendor approval. Proposed for approval once CF-004 is decided. |
| `DF-001/DS-005/UI-150` | Notes only | Unverified | Partially Collected | DF-001-E002 | Help content not shown in the app. |
| `DF-001/DS-005/UI-157` | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | One-Time, 2 Weeks and Full Month are offered; their meaning waits for Q-009. |
| `DF-001/DS-006` | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | Without a matching locker, the app shows an error page with Back, not Locker Required (source). |
| `DF-001/DS-006/UI-007` | Approve | Unverified | Partially Collected | DF-001-E005 | The details screen is as designed. |
| `DF-001/DS-006/UI-008` | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | Locker Required is not shown (source); a full-page error appears instead. |
| `DF-001/DS-007` | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | No reachable Buy a Locker action in this branch (source). |
| `DF-001/DS-007/UI-008` | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | The Buy action exists only in an unreachable view (source). |
| `DF-001/DS-008` | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | No Not Now control; Back on the error page returns to the package (source). The destination waits for Q-006. |
| `DF-001/DS-008/UI-008` | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | Not Now is absent (source). |
| `DF-001/DS-009` | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009, DF-001-E010 | The setup is validated by the server, with alternatives for full slots. Fixes are priced but not stored. Plan meaning waits for Q-009. |
| `DF-001/DS-009/UI-009` | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | Entering the review calls server validation; plan meaning is open. |
| `DF-001/DS-009/UI-010` | Approve | Unverified | Partially Collected | DF-001-E010 | The review shows the server quote and the payment note; CF-004 pending. |
| `DF-001/DS-009/UI-007` | Approve | Unverified | Partially Collected | DF-001-E005 | The add-ons chosen in details carry into setup. |
| `DF-001/DS-009/UI-150` | Notes only | Unverified | Partially Collected | DF-001-E002 | Help content not shown in the app. |
| `DF-001/DS-009/UI-157` | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | Plan choices are built; their meaning is open. |
| `DF-001/DS-010` | Notes only | Unverified | Partially Collected | DF-001-E009, DF-001-E010, DF-001-E011, DF-001-E012 | Submit opens a dialog with a fixed policy sentence, then sends the request. No policy is shown and nothing is recorded; Q-015 decides. |
| `DF-001/DS-010/UI-010` | Approve | Unverified | Partially Collected | DF-001-E010 | *Submit Request* with the total opens the dialog; CF-004 pending. |
| `DF-001/DS-010/UI-011` | Notes only | Unverified | Partially Collected | DF-001-E010, DF-001-E012 | A dialog with a fixed sentence stands in for the policy overlay; the content and the acceptance action wait for Q-015. |
| `DF-001/DS-010/UI-012` | Approve | Unverified | Partially Collected | DF-001-E010 | The submitted screen says the vendor will review and a notification will follow. |
| `DF-001/DS-010/UI-150` | Notes only | Unverified | Partially Collected | DF-001-E002 | Help content not shown in the app. |
| `DF-001/DS-011` | Notes only | Unverified | Partially Collected | DF-001-E010, DF-001-E011, DF-001-E012 | Acceptance is the dialog's Submit; no vendor policy, version or record exists. Q-015 decides. |
| `DF-001/DS-011/UI-011` | Notes only | Unverified | Partially Collected | DF-001-E010, DF-001-E012 | No explicit consent control; open under Q-015. |
| `DF-001/DS-011/UI-012` | Approve | Unverified | Partially Collected | DF-001-E010 | The waiting state follows submission. |
| `DF-001/DS-011/UI-010` | Notes only | Unverified | Partially Collected | DF-001-E010 | Cancel in the dialog returns to the review; CF-004 pending. |
| `DF-001/DS-011/UI-150` | Notes only | Unverified | Partially Collected | DF-001-E002 | Help content not shown in the app. |
| `DF-001/DS-012` | Approve | Unverified | Partially Collected | DF-001-E013, DF-001-E014, DF-001-E015, DF-001-E017 | Vendor acceptance creates the schedule and the payment deadline, and the push opens the payment screen. Acceptance ignores the customer's fixes and does not re-check capacity. CF-004 and Q-003 are open. |
| `DF-001/DS-012/UI-012` | Approve | Unverified | Partially Collected | DF-001-E010, DF-001-E015 | The waiting state shows an approval countdown in the detail. |
| `DF-001/DS-012/UI-013` | Approve | Unverified | Partially Collected | DF-001-E015 | The payment screen is built; deadlines and review outcomes wait for Q-003. |
| `DF-001/DS-012/UI-040` | Notes only | Unverified | Partially Collected | DF-001-E013, DF-001-E014 | Vendor tabs with Accept and Reject are built; acceptance does not re-check capacity. |
| `DF-001/DS-012/UI-041` | Notes only | Unverified | Partially Collected | DF-001-E013, DF-001-E014 | The request detail has Accept and Reject. The proof label on a pending request waits for CF-004. |
| `DF-001/DS-013` | Approve | Unverified | Partially Collected | DF-001-E010, DF-001-E001 | *Back to Services* returns to the hub. |
| `DF-001/DS-013/UI-012` | Approve | Unverified | Partially Collected | DF-001-E010 | *Back to Services* pops to, or replaces with, the hub. |
| `DF-001/DS-013/UI-003` | Approve | Unverified | Partially Collected | DF-001-E001 | The hub is the destination. |
| `DF-001/DS-014` | Notes only | Unverified | Partially Collected | DF-001-E014, DF-001-E015, DF-001-E016, DF-001-E017 | Receipt upload sends the proof to the vendor, and confirmation activates. A proof not reviewed by the deadline lets the request expire, and any string is accepted as the proof link. Q-003 is open. |
| `DF-001/DS-014/UI-013` | Notes only | Unverified | Partially Collected | DF-001-E015, DF-001-E016 | Bank details with copy, the exact amount and the upload are built; the countdown continues during review. |
| `DF-001/DS-014/UI-021` | Notes only | Unverified | Partially Collected | DF-001-E018, DF-001-E001 | Active subscriptions are reachable from the hub, with pause and cancel in the detail; rules wait for Q-008, CF-003 and Q-009. |
| `DF-001/DS-014/UI-042` | Notes only | Unverified | Partially Collected | DF-001-E014, DF-001-E016 | The vendor's payment review list is built; it can include proofs of expired requests. |
| `DF-001/DS-014/UI-043` | Notes only | Unverified | Partially Collected | DF-001-E014, DF-001-E016 | Confirm, Reject and Request New Proof are built; Q-003 pending. |
| `DF-001/DS-014/UI-150` | Notes only | Unverified | Partially Collected | DF-001-E002 | Help content not shown in the app. |
| `DF-001/UI-245` | Approve | Unverified | Partially Collected | DF-001-E001 | Home has the Services tile shown in this image. |
| `DF-001/DR-001` | Notes only | Unverified | Partially Collected | DF-001-E001 | All six Home entries are present. Which entries open a destination in the release waits for Q-018 and Q-022. |
| `DF-001/DR-004` | Approve | Unverified | Partially Collected | DF-001-E001 | Daily Breakfast (Popular), Dry Cleaning and a coming-soon card are offered. |
| `DF-001/DR-005` | Approve | Unverified | Partially Collected | DF-001-E003, DF-001-E004 | The list, chips and sold-out state are built. The per-delivery unit is missing; what makes a package sold out is open. |
| `DF-001/DR-007` | Notes only | Unverified | Partially Collected | DF-001-E005, DF-001-E009 | Details show priced add-ons and a note. Add-ons are charged on every delivery; the charging unit is a product decision. |
| `DF-001/DR-008` | Notes only | Confirmed Mismatch | Verified | DF-001-E006, DF-001-E007 | The active-locker rule exists only in the app, which fails open; the server does not require it, and the dialog is not shown (source). Q-006 decides. |
| `DF-001/DR-009` | Notes only | Unverified | Partially Collected | DF-001-E008, DF-001-E009 | All setup fields are built. The One-Time caption and its schedule differ from the design; Q-009 and CF-001 decide. |
| `DF-001/DR-010` | Approve | Unverified | Partially Collected | DF-001-E010, DF-001-E016 | The review says payment follows approval, and the server accepts a proof only after acceptance. Proposed for approval once CF-004 is decided. |
| `DF-001/DR-011` | Notes only | Unverified | Partially Collected | DF-001-E010, DF-001-E012 | A dialog with a fixed sentence; no policy text or record. Q-015 decides. |
| `DF-001/DR-012` | Approve | Unverified | Partially Collected | DF-001-E010 | The submitted screen says to await approval and a notification. |
| `DF-001/DR-013` | Approve | Unverified | Partially Collected | DF-001-E013, DF-001-E015 | The approval push opens the subscription's payment screen. |
| `DF-001/DR-014` | Approve | Unverified | Partially Collected | DF-001-E015 | Bank name, account name, IBAN and account number each have a copy control. |
| `DF-001/DR-015` | Approve | Unverified | Partially Collected | DF-001-E016, DF-001-E017 | Images from camera or gallery only; formats, size and deadline are open. |
| `DF-001/DR-030` | Notes only | Unverified | Partially Collected | DF-001-E007, DF-001-E006 | Breakfast is delivered only to locker locations (source); Q-006 confirms. |
| `DF-001/DR-031` | Approve | Unverified | Partially Collected | DF-001-E002, DF-001-E010 | The in-app help shows delivery steps only; the How to Subscribe texts are unused. |
| `DF-001/DR-131` | Notes only | Confirmed Mismatch | Verified | DF-001-E006 | Locker Required with Buy a Locker and Not Now is not shown (source). |
| `DF-001/DR-132` | Notes only | Missing | Verified | DF-001-E012 | No vendor policy exists in any layer (search). Q-015 decides ownership and acceptance. |
| `DF-001/DR-133` | Approve | Unverified | Partially Collected | DF-001-E015, DF-001-E016 | The payment screen asks for the exact amount. |
| `DF-001/DR-134` | Notes only | Unverified | Partially Collected | DF-001-E015, DF-001-E016, DF-001-E017 | Confirmation activates the subscription and notifies the customer. Review deadline and outcomes wait for Q-003. |
| `DF-001/DR-138` | Approve | Unverified | Partially Collected | DF-001-E002, DF-001-E019 | A push is sent when a breakfast delivery is marked delivered. |
| `DF-001/DR-002` | Notes only | Unverified | Partially Collected | DF-001-E001 | No in-app information markers on Home; whether they are meant to ship waits for Q-018 and Q-022. |
| `DF-001/DR-006` | Notes only | Unverified | Partially Collected | DF-001-E003, DF-001-E018 | The three badges are shown. *Cancel Anytime* wording waits for CF-003 and Q-008. |

## 15. Remaining limitations

- No runtime evidence. The flow needs sign-in, a customer account, a vendor offering breakfast and a backend. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19; equivalence is not assumed (D07). The eight findings and the nine Verified items rest on exact citations, with build 19 equivalence unproven.
- Figma is unavailable (D06). Node content is known only from the handoff; no visual equivalence is claimed.
- Push configuration and the default push copy were not read, because configuration files may hold secrets. The V84 templates are seeded inactive by design. Whether pushes arrive, and in which language, is unverified.
- The vendor-side screens were read only where they bear on this flow; vendor plan labels (CF-001) were not traced.
- Not traced: whether acceptance checks the package status; the behaviour when the vendor deletes a slot before acceptance; locker door operations; and whether activation's forward shift of stale cycles also moves their reservations.
- The CMS in use today may differ from the April 2026 snapshot (D08).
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
| Export check (exported count equals approved items) | 83 of 83 flow items and 9 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-001 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:29.024Z) |
| Native submission status | Submitted in the explorer and exported natively; 92 records in the flow export |
| Expected scoped decision items | 83 |
| Submitted scoped decision items | 83 |
| Approved count | 39 |
| Rejected count | 0 |
| Notes-only count | 44 |
| Linked questions answered | 5 (Q-003, Q-006, Q-008, Q-009, Q-015) |
| Linked conflicts answered | 4 (CF-001, CF-003, CF-004, CF-018) |
| Missing review items | 0 |
| Pending management decisions | CF-001, CF-003, CF-004, CF-018, Q-003, Q-006, Q-008, Q-009, Q-015 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `fbb4842b7d2d45e5eea339851fda7ce32884e5e02532f09539158d5e3693add3`) |

### Submission summary

- **Overall engineering assessment.** The breakfast subscription request is a coherent design from the Home "Services" entry through package choice, setup, review, vendor approval and payment proof. Of the 82 component items, 39 are approved and 43 are Notes only; none is rejected. The flow as a whole stays Notes only because the locker branch, the plan terms, the store policy and the proof review outcomes depend on open product decisions. All implementation statements are source verified (build 16); no step was observed in build 19 because runtime stopped at the sign-in boundary.
- **Main strengths.** The hub, introduction, package list, details, setup, review, waiting and payment screens form a clear sequence, and the design consistently places payment after vendor approval. In the source the request path exists end to end in English and Arabic, the server validates the schedule and computes the quote, and the approval notification opens the payment screen.
- **Main concerns.** A request whose proof is under review still expires at the payment deadline, with no refund record (DF-001-F001). Schedule fixes are priced but lost at acceptance (DF-001-F002), and acceptance does not re-check capacity (DF-001-F003). Locker Required is never shown (DF-001-F004), and app and server disagree on whether a locker is needed (DF-001-F005). No store policy is shown or recorded (DF-001-F006). The proof accepts any text link (DF-001-F007), and prices lack the per-delivery unit (DF-001-F008).
- **Remaining implementation risks.** Money can be received for a request that then expires without a refund path, and customers can pay for slot fixes that are never scheduled, both rated High. Over-booking is possible when several requests for one slot are accepted. No CMS page exists for subscription services (SYS-F004).
- **Remaining business decisions.** Q-006 and CF-018 decide the locker requirement and the "Not Now" destination; Q-009 and CF-001 decide what One-Time, 2 Weeks and Full Month mean; Q-015 decides the store policy content, owner and acceptance record; Q-003 decides who verifies proof, the review deadline and the outcomes; CF-003 and Q-008 decide the "Cancel Anytime" promise. CF-004 should be closed by removing the proof block from the vendor's pending-request view.
- **Recommended improvements.** The product owner should decide Q-006, Q-009, Q-015 and Q-003 and confirm the CF-004 outcome. Engineering should correct DF-001-F001 and DF-001-F002 first, then the locker branch, the policy record and the price unit, and retest in build 19 with an isolated backend and test accounts. These are proposals for the authorized decision-maker, not approved requirements.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 12 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-001/DS-002/UI-006` | Notes only | Approve | The missing per-delivery unit is an implementation gap, not a design problem, and the "Cancel Anytime" badge is decided separately under DR-006 and CF-003, so the list design can be approved. |
| `DF-001/DS-003/UI-006` | Notes only | Approve | Same basis as at DS-002: the price unit is an implementation gap and the badge is decided under DR-006, so the list design is approvable. |
| `DF-001/DS-004/UI-006` | Notes only | Approve | Sold-out handling and the list layout are clearly designed; the missing unit and the location filter are implementation gaps, and the sold-out criterion does not change the screen. |
| `DF-001/DS-005/UI-010` | Notes only | Approve | Payment after vendor approval is stated by the ticket, AC-3, DR-010, DR-012 and DR-013; CF-004 concerns only the vendor pending-request view, so it does not change this screen. |
| `DF-001/DS-009/UI-010` | Notes only | Approve | The review content is clear and payment after approval is established; plan labels are governed at setup, so the open questions do not change this screen. |
| `DF-001/DS-010/UI-010` | Notes only | Approve | The submit control and payment note are clear and consistent with DR-010; the policy overlay is decided separately at UI-011 under Q-015. |
| `DF-001/DS-012` | Notes only | Approve | The approval and notification sequence is clearly designed and matches DS-023 in DF-002; the open proof-review question governs DS-014, not this step, and the defects are implementation gaps. |
| `DF-001/DS-012/UI-013` | Notes only | Approve | The payment instructions are clear and consistent with UI-020 in DF-002; review deadlines and outcomes belong to DS-014 and Q-003, not to the arrival on this screen. |
| `DF-001/DR-005` | Notes only | Approve | The list presentation is clear; the sold-out criterion is a catalogue decision that does not alter the rule, and the missing unit is an implementation gap. |
| `DF-001/DR-010` | Notes only | Approve | Payment after approval is stated throughout the design; CF-004 concerns a single vendor screen, and the draft held the rule only until CF-004 was decided. |
| `DF-001/DR-015` | Notes only | Approve | The rule is clear and is approved in DF-002; file formats and limits are detail decisions under Q-002 that do not change the rule. |
| `DF-001/DR-031` | Notes only | Approve | The described sequence is clear and consistent with the flow and with DF-002; the unused help texts are an implementation gap. |
