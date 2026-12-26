# DF-005 · Offer a dry-clean service: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a vendor with a store offer dry cleaning through 3lababee lockers. The vendor sets service areas, drop-off and return windows, working days, capacity and the payout account. The vendor then publishes a first package with care level, turnaround, price and plans. Customers subscribe to it in DF-002. |
| Main users | Vendors (store owners) in vendor view. Customers are affected downstream (DF-002). Operations have no CMS tool for services (SYS-F004). |
| Current implementation | Source-derived only. The service chooser opens a three-page wizard that breakfast also uses: service settings, package, summary. *Continue* on page 1 creates the service at once, with status ACTIVE. It stores drop-off and return windows, slot length, working days, capacity per slot and bank details. The package page sets photo, name, description, price, care level, turnaround (24, 48, 72 or 96 hours, or a custom value from 1 to 720), category, included items, add-ons and plans (One time, 2 weeks, 1, 2 or 3 months). *Create Package* on the summary sends the package. A success snackbar appears and the wizard closes. The server checks ownership from the token, validates the request and stores it. No notification is sent. |
| Main observations | The five designed steps are built, with some differences. The dry-clean card skips the introduction, which only *Learn more* opens. Plans sit on the package page, not on step 1. The vendor setup help (UI-151) does not exist. Included-item quantity and extra-item pricing (DR-151) are not modelled. Capacity is counted per drop-off slot when the customer books, but the label says *per Day* (CF-012), and acceptance does not check capacity again. The vendor sets return windows and turnaround, the customer picks the return slot, and the server computes the return day (CF-021). Prices are fixed on each request. Turnaround and working days are read again at acceptance and at resume (Q-010). Findings: a store that is not active or not approved keeps its service listed and bookable (DF-005-F001, High); no success notification is sent (cited as DF-004-F004: same wizard, same root cause); the summary omits the locker statement, and lockers are held per window (DF-005-F002, Low). |
| Evidence limitations | Not observed in build 19. Vendor view needs sign-in, a vendor account with a store and a backend. Runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). Upload limits and push configuration were not read. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 20 Approve, 2 Reject, 18 Notes only; whole flow Notes only. Draft before revalidation: Source-derived. 35 of the 40 step, screen and rule items are *Unverified* with *Partially Collected* evidence. Five items are *Verified*: DR-045 and DR-143 are *Confirmed Mismatch*; UI-151 (at both steps) and DR-151 are *Missing*. Design: *Approve* for 9 items: the chooser and introduction steps and screens, UI-034, DR-035, DR-038 and DR-045. *Notes only* for the rest, mainly pending Q-010 (capacity, return times, reservation, effect of edits), Q-009 (plans), CF-001, CF-012 and Q-016. Two findings: one High, one Low. The missing success notification is cited as DF-004-F004 (same wizard and root cause). |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 5/5 · screen-at-step items 16/16 · rules 19/19 · acceptance criteria 3/3 · linked Q 2 · linked CF 3 · findings 2 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-005 · Offer a dry-clean service |
| Domain | Scheduled services |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-005 · `local/workbooks/DF-005.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-005) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Offer a dry-clean service. |
| Business area | Scheduled services |
| Actors | Primary: Vendor · others: none |
| Trigger | Choose Dry Cleaning in the vendor service chooser. |
| Preconditions | Vendor has access to service creation. |
| Inputs | Not stated in the ticket. Implemented, page 1: service areas drawn as map circles, drop-off windows, return windows, slot length, working days, capacity per slot and bank details. Page 2: package photo, name, description, price, care level, turnaround, category, included items, add-ons and plans. |
| Outputs | Not stated in the ticket. Implemented: an ACTIVE dry-clean service with its windows and zones, stored after page 1; an ACTIVE package, stored after the summary; the success snackbar; a dry-clean catalogue entry for DF-002. |
| Completion condition | The dashboard displays the package-created state. Source-derived: a success snackbar (*Package created successfully!...*) appears over the screen that opened the chooser, which is the dashboard when the vendor started there. There is no banner state and no notification (DF-004-F004). Not observed. |
| Upstream dependencies | None |
| Downstream handoffs | DF-002 (linking steps DS-046, DS-017) |
| Blocking decision | Branch · Q-010 |

Implementation dependencies outside the ticket: a store owned by the vendor (DF-028); vendor view opens only for an active shop (DF-029-E012). Downstream, DF-006 accepts the requests, and the bank details written here are shown on the DF-001 to DF-003 payment step (IL-11, Vendor banking).

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-044 moves from service settings to dry-clean package setup. | Source-derived: *Continue* on page 1 creates the service (POST, or PUT on a second pass). On success the wizard opens the package page; on failure it shows a message and stays. Met in the source; not observed in build 19. To verify: a fictional vendor with an approved store on the approved non-production backend, in English and Arabic. | Partially Collected | DF-005-E002, DF-005-E008 |
| AC-2 | DS-045 presents service and return details for review. | Source-derived: *Continue* on the package page opens the summary. The summary shows areas, working days, drop-off windows, capacity, care level, estimated return time, return windows, price, add-ons and four rules. It does not show plans, included items or a locker statement. Met in the source; not observed. | Partially Collected | DF-005-E002, DF-005-E005 |
| AC-3 | DS-046 shows the creation confirmation. | Source-derived: after the package is stored, a success snackbar appears and the wizard closes. It is a transient message, not a dashboard banner state, and no notification is sent. Partly met in the source; not observed. | Partially Collected | DF-005-E002, DF-005-E005 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). The vendor opens the service chooser from the dashboard services cards or from *My services*. A service type the store already offers is greyed and marked *Enrolled*. A tap on the dry-clean card replaces the chooser with the setup wizard. *Learn more* opens the dry-clean introduction instead, and its *Continue* replaces it with the wizard. Page 1 holds the service settings. *Continue* sends them, and the server stores an ACTIVE service with its drop-off and return windows and coverage zones. Page 2 holds the package; its *Continue* opens the summary without a server call. *Create Package* on the summary stores the package. The app then shows a success snackbar and returns to the screen that opened the chooser. The package appears in the customer dry-clean catalogue. When a customer submits a request, the price is fixed on it. Cycles, return dates and locker holds are created only when the vendor accepts (DF-006).

```mermaid
flowchart LR
  E["Dashboard services cards or My services"] --> C["UI-029 chooser"]
  C -- "Dry Cleaning card" --> P1["Page 1: service settings (UI-036 role)"]
  C -- "Learn more" --> I["UI-035 introduction"]
  I -- "Continue" --> P1
  P1 -- "Continue: POST service (PUT on a second pass)" --> S{"Server"}
  S -- "201: ACTIVE service" --> P2["Page 2: package (UI-037 role)"]
  S -- "409 or 422: message" --> P1
  P2 -- "Continue (no server call)" --> P3["Summary (UI-038 role)"]
  P3 -- "Create Package: POST package" --> S2{"Server"}
  S2 -- "201: ACTIVE package" --> D["Snackbar; back to the opener (UI-034 role)"]
  S2 -- "409 or 422: message" --> P3
  D -. "catalogue" .-> DF2["DF-002 customer request"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-042 · Choose Dry Cleaning

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Choose Dry Cleaning — Dry-clean branch |
| Expected system response (Designed) | Service chooser → Dry-clean vendor introduction (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The entry is in vendor view, behind sign-in and a vendor account with a store. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-005 row). |
| Source-derived behaviour (Implemented) | Implemented: the chooser shows a Daily Breakfast card and a Dry Cleaning card. It reads the vendor's services and greys an enrolled type, which then cannot be tapped (DF-005-E001). A tap on the dry-clean card replaces the chooser with the setup wizard for DRY_CLEANING. *Learn more* opens the dry-clean introduction (UI-035), and its *Continue* replaces the introduction with the wizard (DF-005-E001). The chooser is opened from the dashboard services cards and from *My services*. |
| Source-derived reading | Partly consistent |
| Next state | Wizard page 1 (card tap), or the introduction (*Learn more*). |
| Alternative branches | Breakfast card (DF-004). If dry cleaning is already enrolled, the card is disabled and marked *Enrolled*; the vendor manages the existing service from *My services* (DF-006). |
| Error scenarios | If the read of the vendor's services fails, the enrolled set stays empty and the card stays tappable. A second dry-clean service is then refused by the server with 409 (NS-10). |
| Screens | UI-029, UI-035 |
| Rules | DR-035 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-005-E001 |
| Findings | — |
| Outstanding questions | — |

### DS-043 · Continue

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Continue — "swipe left and right" label `4327:361` repeated here • Dry Clean selected |
| Expected system response (Designed) | Dry-clean vendor introduction → Dry-clean service settings (Canvas annotation) |
| Observed in build 19 | Not observed. The entry is in vendor view, behind sign-in and a vendor account with a store. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-005 row). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* on the introduction replaces it with the setup wizard for DRY_CLEANING (DF-005-E001). The wizard title is *Setup your Dry Clean Service*, and page 1 holds the service settings (DF-005-E002, DF-005-E003). The vendor setup help (UI-151) is not implemented: no help entry or content exists (DF-005-E015). |
| Source-derived reading | Partly consistent |
| Next state | Wizard page 1 (service settings). |
| Alternative branches | Back from the introduction returns to the chooser. The dry-clean card reaches page 1 without the introduction (DS-042). |
| Error scenarios | None at this step; nothing is sent. |
| Screens | UI-035, UI-036, UI-151 |
| Rules | DR-036 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-005-E001, DF-005-E002, DF-005-E003, DF-005-E015 |
| Findings | — |
| Outstanding questions | — |

### DS-044 · Continue

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Continue — Service settings completed |
| Expected system response (Designed) | Dry-clean service settings → Create Dry-clean Package (Canvas annotation) |
| Observed in build 19 | Not observed. The entry is in vendor view, behind sign-in and a vendor account with a store. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-005 row). |
| Source-derived behaviour (Implemented) | Implemented, page 1 fields (DF-005-E003): service areas as map circles with a live coverage preview; drop-off windows labelled *Pickup & Delivery Time Window*; a slot length of 30, 60, 90, 120, 180 or 240 minutes; return windows labelled *Return Time Slot* (dry clean only); working days; capacity (*Capacity per Day*, *Per individual time slot*, default 5); bank details. *Continue* is enabled only when areas, days, one complete drop-off window, one complete return window, capacity and valid bank details are present (DF-005-E002). It sends POST with the drop-off and return windows, no status and the bank block; a second pass sends PUT to the same service ID (DF-005-E002, DF-005-E006). The server takes the caller from the token, resolves the caller's store and refuses a second dry-clean service with 409 (DF-005-E007, DF-005-E008). It validates zones, bank details, days, capacity, slot length and at least one drop-off and one return window. It stores the service as ACTIVE and creates the windows and zones. The wizard then opens the package page. The handoff places plans on step 1 (UI-036); the build places them on the package page (DS-045). |
| Source-derived reading | Partly consistent |
| Next state | Wizard page 2 (package). |
| Alternative branches | Back from the package page followed by *Continue* updates the same service and writes the bank block again (NS-5; SYS-F007). Edit mode, opened from *My services*, is a single page that saves with PUT (DR-044). |
| Error scenarios | 409 for a duplicate service, 422 for validation (one combined English message), or offline and timeout: a snackbar, with the input kept (NS-1, NS-2, NS-9, NS-10). Overlapping windows are accepted (NS-3). A store that is not active or not approved is accepted (DF-005-F001). |
| Screens | UI-036, UI-037, UI-151 |
| Rules | DR-036, DR-038, DR-039, DR-040, DR-041, DR-042, DR-043, DR-151, DR-053 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-005-E002, DF-005-E003, DF-005-E006, DF-005-E007, DF-005-E008, DF-005-E010, DF-005-E012 |
| Findings | DF-005-F001 |
| Outstanding questions | Q-010: capacity unit, return windows and the effect of edits. Q-009 and CF-001: plans and their names. CF-012: capacity label. Q-006 (through DR-036): how lockers are matched to service areas. |

### DS-045 · Create Package

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Create Package — Dry-clean package configured |
| Expected system response (Designed) | Create Dry-clean Package → Dry-clean Service Summary (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The entry is in vendor view, behind sign-in and a vendor account with a store. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-005 row). |
| Source-derived behaviour (Implemented) | Implemented, package page fields (DF-005-E004, DF-005-E006): a photo, which is required and uploaded at once through the generic upload to directory `docs`; a name of up to 100 characters; a description of up to 200 characters (app only); a decimal price with the JOD suffix, which must be above zero in the app; care-level chips Wash, Iron, Wash & Iron and Premium Care (optional); a turnaround of 24, 48, 72 or 96 hours or a custom 1 to 720 (required); category; included items as free text; add-ons with name and price; plans One time, 2 weeks, 1 month, 2 months and 3 months. The page's button reads *Continue*, not *Create Package*, and opens the summary without a server call (DF-005-E002). The summary shows the package card with price, the areas and covered lockers, working days, drop-off windows, capacity (*{count} orders per slot*), care level, estimated return time, return windows, active add-ons and four rules. It does not show plans or included items, and it has no locker statement (DF-005-E005; DF-005-F002). |
| Source-derived reading | Partly consistent |
| Next state | Summary. |
| Alternative branches | Back to the package or settings page; a second pass updates the service (DS-044). |
| Error scenarios | Photo upload failure (NS-7). *Continue* stays disabled while the package is incomplete. |
| Screens | UI-037, UI-038 |
| Rules | DR-042, DR-043, DR-140, DR-141, DR-142, DR-143 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-005-E002, DF-005-E004, DF-005-E005, DF-005-E006, DF-005-E013 |
| Findings | DF-005-F002 |
| Outstanding questions | Q-010: return details and locker reservation. Q-016: required fields and the price basis. Q-009: plans. |

### DS-046 · Create Package (on the summary)

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Create Package (on the summary) — Creation succeeds |
| Expected system response (Designed) | Dry-clean Service Summary → Package Created Successfully (Canvas annotation) |
| Observed in build 19 | Not observed. The entry is in vendor view, behind sign-in and a vendor account with a store. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-005 row). |
| Source-derived behaviour (Implemented) | Implemented: *Create Package* sends POST with the package (DF-005-E002, DF-005-E006). The server checks that one of the caller's stores owns the service (DF-005-E007). It validates name, photo, price (zero or more), care level, turnaround and plans, and refuses a duplicate name with 409 (DF-005-E009). It stores the package as ACTIVE, with currency JOD unless the body says otherwise, and stores the add-ons. No notification is sent (DF-005-E016). The app shows *Package created successfully! Your new service package is now ready to be offered to customers.* as a snackbar, closes the wizard and returns to the screen that opened the chooser (DF-005-E005). The package is then listed in the dry-clean catalogue (DF-005-E011). |
| Source-derived reading | Partly consistent |
| Next state | The dashboard or *My services*, with the snackbar. The package is in the catalogue for DF-002. |
| Alternative branches | Later changes go through *My services* and the package screens (DF-006): service edit (PUT), package edit, and package status ACTIVE, SOLD_OUT or INACTIVE. The design's *Delete* maps to INACTIVE. |
| Error scenarios | 409, 422, offline or timeout: a snackbar; the summary is kept (NS-8, NS-9). A store that is not active or not approved is accepted, and its package is listed (DF-005-F001). |
| Screens | UI-038, UI-034 |
| Rules | DR-044, DR-045, DR-144, DR-145 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-005-E002, DF-005-E005, DF-005-E006, DF-005-E007, DF-005-E009, DF-005-E011, DF-005-E016 |
| Findings | DF-005-F001, DF-004-F004 |
| Outstanding questions | Q-010: which edits affect existing subscriptions. Q-016: who may change prices, and when a change applies. Q-018: scope of the success notification (DR-045). |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-042 | UI-029 | Design 3782:520 | "What service do you offer?" — Daily Breakfast (Popular) / Dry Cleaning: Primary screen | Approve | Unverified | Partially Collected | DF-005-E001 | Implemented as `VendorServiceApplyScreen`, which its class comment ties to node 3782:520. It has two cards, each with a *Learn more* pill. An enrolled card is greyed, marked *Enrolled* and cannot be tapped. The dry-clean card opens setup directly. Q-010 and Q-009 do not affect this screen. Visual equivalence is not claimed. |
| DS-042 | UI-035 | Design 4254:489 | "Offer Laundry & Dry Cleaning Services 3lababee": benefits, How It Works, Continue: Primary screen | Approve | Unverified | Partially Collected | DF-005-E001 | Implemented as `VendorServiceLearnMoreScreen` with dry-clean keys. It has the headline *Offer Laundry & Dry Cleaning Services 3lababee*, a body, four benefits shared with breakfast, and four dry-clean steps (Drop Off Items, Collect Items, Clean & Process, Return to Locker). It also shows *What You Can Offer* chips (*Daily Plans, Weekly Plans, Monthly Plans*), copied from the breakfast design; they do not match the dry-clean plans (Q-009, CF-001). The `vendor_learn_dry_point1` to `_point4` texts exist but are not used. Reached only through *Learn more*. |
| DS-043 | UI-035 | Design 4254:489 | "Offer Laundry & Dry Cleaning Services 3lababee": benefits, How It Works, Continue: Primary screen | Approve | Unverified | Partially Collected | DF-005-E001 | *Continue* replaces the introduction with the dry-clean setup wizard, as designed. |
| DS-043 | UI-036 | Design 4270:1949 | "Setup your Dry Clean Service" step 1: areas, pickup & delivery time window, working days, capacity, plans: Primary screen | Approve | Unverified | Partially Collected | DF-005-E002, DF-005-E003 | Opened with the designed title. Plans are not on this page; they are on the package page. The verdict waits for Q-010 (windows and capacity) and Q-009 (plans). |
| DS-043 | UI-151 | Design 5448:1096, Design 5448:1097 | "Breakfast – How to Set Up" and "Dry Clean – How to Set Up", English and Arabic: Help content | Approve | Missing | Verified | DF-005-E015 | No vendor setup help exists in either language: no translation keys, no help topic and no help entry in the vendor service screens (completed search). Its content depends on Q-010 and Q-021 (DR-036, DR-150, DR-151, DR-053). |
| DS-044 | UI-036 | Design 4270:1949 | "Setup your Dry Clean Service" step 1: areas, pickup & delivery time window, working days, capacity, plans: Primary screen | Reject | Unverified | Partially Collected | DF-005-E003, DF-005-E008 | Areas, *Pickup & Delivery Time Window* (drop-off), slot length, *Return Time Slot*, working days, *Capacity per Day* with *Per individual time slot*, bank details and *You're in control*. The capacity label reproduces CF-012; the server counts capacity per drop-off slot. Return windows sit here; the design shows the return slot on UI-037. |
| DS-044 | UI-037 | Design 3814:598 | Dry clean "Create Package": service type, estimated return time, return time slot: Primary screen | Approve | Unverified | Partially Collected | DF-005-E004, DF-005-E009 | Opened after page 1 is stored. Care level (optional) and turnaround (required) are present. The return slot is chosen on page 1, not here. The bounds of a custom return duration are open under Q-010 (DR-043); the build uses 1 to 720 hours. |
| DS-044 | UI-151 | Design 5448:1096, Design 5448:1097 | "Breakfast – How to Set Up" and "Dry Clean – How to Set Up", English and Arabic: Help content | Notes only | Missing | Verified | DF-005-E015 | As at DS-043: not implemented (completed search). |
| DS-045 | UI-037 | Design 3814:598 | Dry clean "Create Package": service type, estimated return time, return time slot: Primary screen | Notes only | Unverified | Partially Collected | DF-005-E004, DF-005-E006 | Shared package editor with dry-clean fields. The price field shows no basis, although the price is charged per pickup (Q-016). The photo picker checks no type or size, while the guidance says *JPG, PNG up to 5MB*. The button reads *Continue*. |
| DS-045 | UI-038 | Design 4241:1972 | Dry clean "Service Summary". Important Service Rules. Create Package: Primary screen | Notes only | Unverified | Partially Collected | DF-005-E005 | Shows service and return details and four rules. No locker statement (DF-005-F002). Plans and included items are absent. The capacity row is labelled *Capacity per Day* with the value *{count} orders per slot*. |
| DS-046 | UI-038 | Design 4241:1972 | Dry clean "Service Summary". Important Service Rules. Create Package: Primary screen | Approve | Unverified | Partially Collected | DF-005-E002, DF-005-E005 | *Create Package* sends the package. It is enabled under the same completeness rule as the package page. Rule 4 (*Changes after active subscriptions may only apply to new orders*) depends on Q-010 (DR-144). |
| DS-046 | UI-034 | Design 4278:549, Design 4278:873 | Dashboard with banner "Package Created Successfully!": State variant | Approve | Unverified | Partially Collected | DF-005-E005, DF-005-E016 | The design is clear and no open question changes it. Implemented: a snackbar with the same message, shown just before the wizard closes, over the screen that opened the chooser. There is no dashboard banner state and no notification (DF-004-F004). Whether the snackbar meets the designed banner cannot be judged without Figma or runtime. |
| — | UI-030 | Design 3874:705 | "Offer Breakfast Subscriptions Through 3lababee": benefits, How It Works, Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-005-E001 | Breakfast variant of the same introduction screen; assessed in DF-004. No DF-005 step uses it. The plan chips that the dry-clean variant shows come from this design. |
| — | UI-031 | Design 4216:699 | "Setup Breakfast Service" step 1 Service Info: service areas, time slots, working days, capacity: Primary screen | Notes only | Unverified | Partially Collected | DF-005-E003 | Breakfast variant of the shared settings page; assessed in DF-004. The dry-clean variant adds return windows and renames the windows section. CF-012 applies to both. |
| — | UI-033 | Design 4233:1154 | Breakfast "Service Summary … before activation". Important Service Rules. Create Package: Primary screen | Notes only | Unverified | Partially Collected | DF-005-E005 | Breakfast summary; assessed in DF-004. The same four rules appear in the dry-clean summary, whose only addition is the Service Details card. |
| — | UI-032 | Design 4252:492 | "Create Package" step 2 (breakfast): image, name, description, price, included items, add-ons, plans: Primary screen | Notes only | Unverified | Partially Collected | DF-005-E004 | Breakfast package page; assessed in DF-004. In DF-005 the same editor adds care level and turnaround and offers the longer plans. |

### Screen observations

No screenshot exists for this flow. The notes below are source-derived (Implemented) and unverified at runtime.

- **Language.** Every setup string has English and Arabic entries. The Arabic capacity label (*السعة اليومية*, daily capacity) carries the same conflict as the English *Capacity per Day* (DF-005-E003). Right-to-left layout and text fit were not observed.
- **Labels.** The drop-off section is labelled *Pickup & Delivery Time Window*. The slot-length hint says *How long each delivery window lasts*, although one length cuts both drop-off and return windows (DF-005-E003, DF-005-E008). The price field reads *Price*, with no basis (per pickup) (DF-005-E004).
- **Feedback.** Buttons show a loading state. Errors appear as snackbars. A slot-validation error comes back as one combined English server message (DF-005-E002, DF-005-E008). The photo area shows an uploading state.
- **Summary content.** No plans and no included items. The capacity row pairs the label *Capacity per Day* with the value *orders per slot*. No locker statement (DF-005-E005).
- **Navigation.** The chooser is replaced by the wizard, so Back leaves to the opener. Leaving with input asks for confirmation, but the check ignores return windows (NS-6). After a service edit in edit mode, the app shows the creation message *Package created successfully!* (DF-005-E002). This belongs to the shared editor.
- **Introduction.** The dry-clean introduction shows *Daily, Weekly, Monthly Plans* chips (Q-009, CF-001).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-035 · A vendor may offer Daily Breakfast or Dry Cleaning. Each has an introduction with benefits and a four-step "How It Works".

| Field | Value |
|---|---|
| Requirement | A vendor may offer Daily Breakfast or Dry Cleaning. Each has an introduction with benefits and a four-step "How It Works". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor chooses which service to offer |
| Enforced at | Client (chooser, introduction). Server: one service per store and type (unique constraint and a 409). |
| Implementation behaviour | Implemented: the chooser offers both types. The dry-clean introduction has four benefits and four dry-clean *How It Works* steps (DF-005-E001). A store may hold one service of each type, so both types are possible (DF-005-E008, DF-005-E010). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | The dry-clean card bypasses the introduction; *Learn more* opens it (DS-042). |
| Consistency | Consistent with the rule. The benefits are shared with breakfast (*Reach more customers, Flexible plans, Smart locker delivery, Recurring revenue*). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E001 |
| Rationale | The rule is clear for the dry-clean branch. Q-018 asks whether one vendor may offer both services; that does not change the dry-clean introduction. The build allows both. |
| Findings | — |

### DR-036 · The vendor setup instructions say packages are shown to customers whose lockers lie in the selected service areas.

| Field | Value |
|---|---|
| Requirement | The vendor setup instructions say packages are shown to customers whose lockers lie in the selected service areas. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Vendor and customer; when Vendor defines the service area |
| Enforced at | Server (coverage zones; catalogue filter when a locker location is given; check at request time). Client (area hint and summary rule 1). |
| Implementation behaviour | Implemented: the vendor draws coverage circles; the server validates them and resolves the covered lockers (DF-005-E003, DF-005-E008). The catalogue narrows to covering services only when the request carries a `locationId`; without one, every active package is listed. A request whose lockers are outside the area is refused with SERVICE_AREA_NOT_COVERED (DF-005-E011). The setup help that states the rule (UI-151) does not exist (DF-005-E015). |
| User-facing behaviour | Unverified: not observed in build 19. The summary says *Customers will only see selected service areas.* |
| Exceptions | TRACEABILITY records that the DF-001 catalogue request sends no location filter. If DF-002 does the same, customers see packages outside their area and are refused only at request time. Not traced here (DF-002). |
| Consistency | Partly consistent: enforced at request time, and listing depends on the client sending the location. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E003, DF-005-E008, DF-005-E011, DF-005-E015 |
| Rationale | Q-010 and Q-006 ask how locker locations are matched to a service area. The build uses geographic circles, and listing filters only when a location is sent. The verdict waits for that decision. |
| Findings | — |

### DR-038 · The vendor selects working days.

| Field | Value |
|---|---|
| Requirement | The vendor selects working days. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor sets a service schedule |
| Enforced at | Client (at least one day); server (ISO days 1 to 7, not empty). |
| Implementation behaviour | Implemented: day chips on page 1. The server stores the set and refuses an empty or invalid set (DF-005-E003, DF-005-E008). For dry clean, the working days also move each return day to the vendor's next working day (DF-005-E013). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Working days are read again at acceptance and at resume, so an edit after a customer's request can move that request's return days (DR-144, Q-010). |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E003, DF-005-E008, DF-005-E013 |
| Rationale | Clear rule. Q-010 covers capacity, return times, reservation and the effect of edits; it does not change that the vendor selects working days. The effect of a later edit is assessed under DR-144. |
| Findings | — |

### DR-039 · Setup reads “Capacity per Day” with “Per individual time slot” beneath it. The summary calls it “Capacity per Slot”.

| Field | Value |
|---|---|
| Requirement | Setup reads “Capacity per Day” with “Per individual time slot” beneath it. The summary calls it “Capacity per Slot”. |
| Supporting evidence | Handoff: Uncertain interpretation · Business policy · validation · Approval pending; actor Vendor; when Vendor sets service capacity |
| Enforced at | Client (stepper, at least 1); server (at least 1; capacity check when the customer validates and submits). |
| Implementation behaviour | Implemented: the label is *Capacity per Day* with the hint *Per individual time slot*, in both languages (DF-005-E003). The summary keeps the label and shows the value *{count} orders per slot* (DF-005-E005). The server counts capacity per drop-off bookable slot, from cycles of accepted subscriptions (payment required to active) (DF-005-E012). Pending requests are not counted, and acceptance does not check capacity again, although the evaluator's comment declares such a check (*Implemented (declared in the code)*). Accepted orders can therefore exceed the set capacity. That acceptance step belongs to DF-006. The return leg needs a free locker but is not counted against capacity. |
| User-facing behaviour | Unverified: not observed in build 19. A full slot is offered back to the customer as CAPACITY_FULL, with alternative slots (DF-002). |
| Exceptions | Capacity is per vendor service, not per package. |
| Consistency | Partly consistent: the unit is per slot in the server and in the hint and summary value, but *per Day* in the label. |
| Design decision | Reject |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E003, DF-005-E005, DF-005-E012 |
| Rationale | CF-012 and Q-010 (Q-021 for the helper text) decide whether the limit is per day, per slot or both. The build implements per slot. |
| Findings | — |

### DR-040 · The setup asks for a pickup and delivery window. Its wording limits customer choices to slots inside that window.

| Field | Value |
|---|---|
| Requirement | The setup asks for a pickup and delivery window. Its wording limits customer choices to slots inside that window. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Vendor; when Vendor sets a dry-clean service window |
| Enforced at | Server (windows cut into bookable slots; a booked slot must lie inside an active window of the right kind). Client (preview of the slots under each window). |
| Implementation behaviour | Implemented: the vendor declares drop-off windows and a slot length. The server cuts each window into slots of that length and folds a remainder under 30 minutes into the previous slot. Customers book one of these slots (DF-005-E003, DF-005-E008, DF-005-E012). Capacity applies per drop-off slot. |
| User-facing behaviour | Unverified: not observed in build 19. The editor previews the slots customers will see. |
| Exceptions | Overlapping windows are accepted; only equal start times are refused (NS-3). One slot length applies to drop-off and return windows. |
| Consistency | Consistent with the rule's wording. The label reads *Pickup & Delivery* for what is the customer's drop-off window. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E003, DF-005-E008, DF-005-E012 |
| Rationale | Q-010 settles capacity and return slots, which the window model carries. The build follows the rule's wording. |
| Findings | — |

### DR-041 · The vendor selects which plans to offer: Daily, 2 Weeks, 1 Month.

| Field | Value |
|---|---|
| Requirement | The vendor selects which plans to offer: Daily, 2 Weeks, 1 Month. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Service set-up |
| Enforced at | Client (plan chips per type); server (allow-list per service type; at least one plan). |
| Implementation behaviour | Implemented: for dry clean the vendor chooses among One time, 2 weeks, 1 month, 2 months and 3 months, per package (DF-005-E004, DF-005-E009). One time covers the first occurrence of each selected weekday. The other plans run every selected weekday in the period (DF-005-E013). There is no *Daily* plan. The introduction shows *Daily, Weekly, Monthly Plans* chips (DF-005-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Inconsistent with the rule's list, and consistent with the dry-clean vocabulary in CF-001 (One-Time Service, Weekly Subscription, 2 Weeks to 3 Months). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E001, DF-005-E004, DF-005-E009 |
| Rationale | Q-009, CF-001 and Q-021 decide the plan set and names. The rule's list is the breakfast example. |
| Findings | — |

### DR-042 · Package image guidance specifies JPG or PNG up to 5 MB.

| Field | Value |
|---|---|
| Requirement | Package image guidance specifies JPG or PNG up to 5 MB. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Vendor; when Create Package / Creating a package |
| Enforced at | Client (guidance text only); server (generic upload: size and extension checks; the package requires a non-blank photo URL). |
| Implementation behaviour | Implemented: the form shows *JPG, PNG up to 5MB* (DF-005-E004). The picker applies no type or size check, and the file is sent to the generic upload with directory `docs` (DF-005-E006). There the size default is 5 MB and the code's extension allow-list includes office and PDF documents; the content-type check is commented out (SYS-E024, SYS-F014). The package endpoint accepts any non-blank photo URL (DF-005-E009). |
| User-facing behaviour | Unverified: not observed in build 19. An upload error shows a snackbar. |
| Exceptions | — |
| Consistency | Partly consistent: the guidance is shown, the size limit matches the server default, and the format is not enforced. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E004, DF-005-E006 |
| Rationale | What happens to a file outside the format or limit is the open part of this rule (Q-022, Q-016). The guidance text itself is clear. |
| Findings | — |

### DR-043 · The dry-clean setup offers 24, 48 or 72 hours or a custom return duration and a return slot.

| Field | Value |
|---|---|
| Requirement | The dry-clean setup offers 24, 48 or 72 hours or a custom return duration and a return slot. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Dry-clean package / Vendor configures a dry-clean package |
| Enforced at | Client (presets and a custom field, 1 to 720); server (1 to 720, required for a dry-clean package unless a legacy service value exists). |
| Implementation behaviour | Implemented: the presets are 24, 48, 72 and 96 hours, plus a custom whole number from 1 to 720 that also accepts Arabic-Indic digits (DF-005-E004). The turnaround belongs to the package, with a legacy fallback to the service (DF-005-E009, DF-005-E010). Return windows are set on page 1; the customer chooses one return slot. The server computes each return day: the drop-off slot end plus the turnaround, moved to the next day when this is later than the return slot start, then to the vendor's next working day (DF-005-E013). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | The return slot is chosen by the customer within the vendor's windows, not fixed by the vendor (CF-021). |
| Consistency | Partly consistent: adds a 96-hour preset, and the return slot sits on the settings page. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E004, DF-005-E009, DF-005-E013 |
| Rationale | Q-010 asks what bounds apply to a custom duration and who chooses return times; CF-021 asks the same about return time. |
| Findings | — |

### DR-044 · The vendor can edit areas, time windows and plans.

| Field | Value |
|---|---|
| Requirement | The vendor can edit areas, time windows and plans. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor edits an active service |
| Enforced at | Client (edit mode of the wizard; package edit screen); server (PUT service; PUT package; ownership). |
| Implementation behaviour | Implemented: *My services* opens the wizard in edit mode, a single page that saves areas, windows, slot length, days, capacity and bank details with PUT (DF-005-E002, DF-005-E003). The service type cannot change. Plans are edited per package (DF-006). Removed windows are deactivated, not deleted. Zones are replaced (DF-005-E008, DF-005-E009). An administrator suspension stops the vendor from setting the service back to ACTIVE. |
| User-facing behaviour | Unverified: not observed in build 19. After a service edit, the app shows the creation message *Package created successfully!* (shared editor). |
| Exceptions | Edits that reach existing requests are assessed under DR-144. |
| Consistency | Consistent for the capability. The success message after an edit is wrong. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E002, DF-005-E003, DF-005-E008, DF-005-E009 |
| Rationale | Q-010 asks which edits affect existing subscriptions; the rule's scope depends on that answer. |
| Findings | — |

### DR-045 · Pressing "Create Package" on the summary returns the vendor to the dashboard, shows a success banner and sends a success notification.

| Field | Value |
|---|---|
| Requirement | Pressing "Create Package" on the summary returns the vendor to the dashboard, shows a success banner and sends a success notification. |
| Supporting evidence | Handoff: Explicit design text · Business policy · operational notification · Approval pending; actor Vendor; when Package created / Creation succeeds |
| Enforced at | Client (snackbar and pop). Server: none. |
| Implementation behaviour | Implemented: the app shows a success snackbar and returns to the screen that opened the chooser (the dashboard, when the vendor started there) (DF-005-E002, DF-005-E005). No notification is sent: the setup service has no notification dependency, and no push event exists for package creation (DF-005-E016). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | When the chooser was opened from *My services*, the vendor returns there, not to the dashboard. |
| Consistency | Inconsistent for the notification. Whether the snackbar meets the banner is unverified. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-005-E002, DF-005-E005, DF-005-E016 |
| Rationale | The design is explicit, and Q-018, the rule's linked question, does not remove the confirmation. The missing notification rests on an exact citation and a completed search; basis source-derived, build 19 equivalence unproven. |
| Findings | DF-004-F004 |

### DR-140 · The package-name and description counters show limits of 50 and 200. Requiredness is unclear.

| Field | Value |
|---|---|
| Requirement | The package-name and description counters show limits of 50 and 200. Requiredness is unclear. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Create Package |
| Enforced at | Client (name 100, description 200); server (name required, 100, unique per service ignoring case and spaces; description has no limit). |
| Implementation behaviour | Implemented: the name is required and limited to 100 characters in the app and on the server. The description is optional and limited to 200 characters in the app only (DF-005-E004, DF-005-E009). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A duplicate name gives 409 (*You already have a package with this name.*). |
| Consistency | Partly consistent: the description matches; the name limit is 100 against the depicted 50. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E004, DF-005-E009 |
| Rationale | Q-016 decides required package fields and their limits (Q-022 for the states). The counter may only be illustrative. This belongs to the shared editor; DF-004 is primary. |
| Findings | — |

### DR-141 · Price is displayed in JOD. Breakfast setup includes contents and optional priced add-ons.

| Field | Value |
|---|---|
| Requirement | Price is displayed in JOD. Breakfast setup includes contents and optional priced add-ons. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Create Package / Breakfast package setup |
| Enforced at | Client (JOD suffix; price above zero); server (price zero or more, NUMERIC(10,2); currency free text up to 8 characters, default JOD). |
| Implementation behaviour | Implemented: the price field and the summary show the amount with the draft currency, JOD (DF-005-E004, DF-005-E005). The dry-clean package offers the same included items and priced add-ons as breakfast. The price is charged per pickup, and add-ons are priced per occurrence (DF-005-E009, DF-005-E010). The server does not validate the currency. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A direct call can store a zero price or another currency text (shared editor). |
| Consistency | Partly consistent: JOD is shown. Amounts use two decimals, while ISO 4217 gives the Jordanian dinar three; this is a doubt for Q-016, not a defect. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E004, DF-005-E005, DF-005-E009, DF-005-E010 |
| Rationale | Q-016 asks whether add-on prices are per delivery or per subscription. The build charges per occurrence. |
| Findings | — |

### DR-142 · Dry-clean setup includes service type, estimated return time and a return slot.

| Field | Value |
|---|---|
| Requirement | Dry-clean setup includes service type, estimated return time and a return slot. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Create Package |
| Enforced at | Client and server (turnaround required; return windows required; care level optional). |
| Implementation behaviour | Implemented: care-level chips (optional) and the turnaround (required) on the package page. Return windows, at least one, on the settings page (DF-005-E003, DF-005-E004, DF-005-E009). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Consistent: all three are present. The return slot is entered with the service, not the package. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E003, DF-005-E004, DF-005-E009 |
| Rationale | Q-016 asks which dry-clean fields are mandatory. The build makes the care level optional. |
| Findings | — |

### DR-143 · The dry-clean summary says a locker is reserved from pickup through the selected return slot.

| Field | Value |
|---|---|
| Requirement | The dry-clean summary says a locker is reserved from pickup through the selected return slot. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Dry-clean package / Dry-clean package configured |
| Enforced at | Client (summary text: absent); server (reservations at vendor acceptance). |
| Implementation behaviour | Implemented: the summary lists four rules, none about lockers (DF-005-E005). At acceptance, the server reserves a MEDIUM compartment for each cycle at the drop-off locker, for the drop-off slot window only. It reserves another at the pick-up locker for the return slot window only. Nothing is held between the two windows (DF-005-E013). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | The availability service skips compartments that still hold a parcel (DF-007 describes the mechanism). |
| Consistency | Inconsistent in text and in the holding model. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-005-E005, DF-005-E013 |
| Rationale | Q-010 asks how a long return slot affects availability and who reserves capacity. The verdict waits for it. The mismatch rests on exact citations; basis source-derived, build 19 equivalence unproven. |
| Findings | DF-005-F002 |

### DR-144 · Changes to an active service may apply only to new orders. The affected settings are unspecified.

| Field | Value |
|---|---|
| Requirement | Changes to an active service may apply only to new orders. The affected settings are unspecified. |
| Supporting evidence | Handoff: Uncertain interpretation · Business policy · service behavior · Approval pending; actor Vendor; when After activation / Vendor edits an active service |
| Enforced at | Server (snapshots at submission; reconciliation of windows; regeneration at acceptance and resume). Client (summary rule 4). |
| Implementation behaviour | Implemented, fixed at submission: the quoted total, the currency and each add-on's price (DF-005-E011). Package status changes never touch existing subscriptions. Windows are deactivated rather than deleted, and subscriptions keep their stored slot times (DF-005-E008, DF-005-E009). Read again later: cycles, return days and locker holds are built only at acceptance, from the current package turnaround and service working days; cycles skipped during a pause are rebuilt at resume from the current turnaround (DF-005-E013). A turnaround or working-day edit therefore applies to requests awaiting acceptance, and to resumed cycles. The customer's validation result shows no return dates before acceptance. |
| User-facing behaviour | Unverified: not observed in build 19. Rule 4 reads *Changes after active subscriptions may only apply to new orders.* |
| Exceptions | Coverage zones are replaced on edit; existing subscriptions are not re-checked. |
| Consistency | Partly consistent: money terms are frozen; schedule terms are not. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E005, DF-005-E008, DF-005-E009, DF-005-E011, DF-005-E013 |
| Rationale | Q-010 asks which active-service settings apply only to future orders. The rule itself is uncertain. Recommendation DF-005-R01 proposes freezing the schedule terms at submission. |
| Findings | — |

### DR-145 · The summary states that customers see the vendor’s configured prices and add-ons.

| Field | Value |
|---|---|
| Requirement | The summary states that customers see the vendor’s configured prices and add-ons. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor; when After activation / Package review |
| Enforced at | Client (summary rule 3); server (catalogue shows stored prices; the quote is computed on the server). |
| Implementation behaviour | Implemented: rule 3 reads *Prices and add-ons will appear to customers as shown.* (DF-005-E005). The catalogue and the quote use the stored package price and active add-ons. A price edit applies to new requests only; existing requests keep their stored quote, and payment review compares receipts with it (DF-005-E009, DF-005-E011). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A price changed between a customer's preview and submission is stored at the new price without asking the customer again (DF-002 matter). |
| Consistency | Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E005, DF-005-E009, DF-005-E011 |
| Rationale | Q-010 and Q-016 ask which price applies when the vendor edits an active package. The build answers *new requests only*; the decision is still open. |
| Findings | — |

### DR-151 · Dry-clean package setup specifies included item quantity and additional-item pricing.

| Field | Value |
|---|---|
| Requirement | Dry-clean package setup specifies included item quantity and additional-item pricing. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Service settings completed |
| Enforced at | None. |
| Implementation behaviour | Implemented: included items are free-text lines, and add-ons are fixed extras priced per occurrence (DF-005-E004). The package has no field for an included quantity or a price per additional item. No such field exists in the server, the migrations, the request models or the app (completed search, DF-005-E017). |
| User-facing behaviour | Not applicable: nothing to show. |
| Exceptions | A vendor could describe a quantity in an included-item line and sell an extra as an add-on. The system would not count items or price extras. |
| Consistency | Not implemented. The design's screens (UI-037) do not show these fields either; only the help text states them. |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-005-E004, DF-005-E017 |
| Rationale | Q-010, Q-016 and Q-021 ask where included quantity and extra-item prices belong in setup. The design is incomplete, so no finding is raised; recommendation DF-005-R03 asks for the decision. |
| Findings | — |

### DR-150 · The vendor setup help includes providing bank transfer details. An entry into the separate bank form is unverified.

| Field | Value |
|---|---|
| Requirement | The vendor setup help includes providing bank transfer details. An entry into the separate bank form is unverified. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Vendor follows the written setup instructions |
| Enforced at | Client (inline bank form; *Continue* disabled until valid); server (bank details required at creation; a submitted block is validated in full on edit). |
| Implementation behaviour | Implemented: page 1 embeds its own bank form, and creation requires it (DF-005-E003, DF-005-E008). It does not open the delivery *Payment details* screen (SYS-F008). The app sends the bank block on every page-1 *Continue* and every service edit, and the server overwrites the stored account at once (SYS-F007). This is the flow-specific effect: the account shown to dry-clean customers changes with each pass. There is no setup help (DF-005-E015). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Field rules differ from the bank board (SYS-F009). |
| Consistency | Partly consistent: bank details are collected in setup; the help that mentions them does not exist. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E003, DF-005-E008, DF-005-E015 |
| Rationale | Flow-level context only for DF-005. Q-010 and Q-021 ask at what stage the vendor supplies transfer details. Vendor banking records the area view. |
| Findings | — |

### DR-053 · Vendor help lists delivery slot duration choices from 30 minutes to four hours.

| Field | Value |
|---|---|
| Requirement | Vendor help lists delivery slot duration choices from 30 minutes to four hours. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Vendor reads service setup instructions |
| Enforced at | Client (chips 30, 60, 90, 120, 180, 240 minutes); server (30 to 480 minutes; default 120). |
| Implementation behaviour | Implemented: the setup form offers 30 minutes to 4 hours as chips. The server accepts 30 to 480 minutes (DF-005-E003, DF-005-E008). The help that lists the choices does not exist (DF-005-E015). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | One length applies to drop-off and return windows. |
| Consistency | Partly consistent: the choices match; the help text is absent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-005-E003, DF-005-E008, DF-005-E015 |
| Rationale | Q-010 and Q-021 ask which slot-length choices appear in setup. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The flow lets vendors publish dry-clean plans, and customers pay the vendor directly. Each request fixes its price and currency at submission, so later price edits do not change agreed amounts. Risks: offers of a store that is not active or not approved stay on sale (DF-005-F001). The price field does not say it is charged per pickup, so a vendor who enters a whole-plan price would quote customers the pickup count times that price (Q-016). Extra items have no price (DR-151). | DF-005-E009, DF-005-E011, DF-005-E017 | DF-005-F001, DF-005-R02, DF-005-R03 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | All five steps are built. Differences: the introduction is optional; plans are on the package page; there is no vendor help. The operating model is decided in code but open in design: capacity unit, who sets the return time, when capacity and lockers are reserved, which edits reach existing requests, and plan names. DF-002 and DF-006 depend on these answers. | DF-005-E001, DF-005-E002, DF-005-E004, DF-005-E012, DF-005-E013 | Q-010, Q-009, DF-005-R01 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | A gated wizard with a review page. Copy conflicts: *Capacity per Day* against per-slot enforcement; *Daily, Weekly, Monthly* chips; *Pickup & Delivery* for drop-off; a price with no basis; no locker rule; the creation message reused after a service edit; the leave check ignoring return windows; slot errors as one English server message. Accessibility was not exercised. | DF-005-E002, DF-005-E003, DF-005-E004, DF-005-E005 | DF-005-F002, DF-005-R02 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Every vendor endpoint takes the user from the token and checks store ownership (class C). The `X-User-Id` header the app sends is ignored, so this is not a SYS-F013 instance. JPA versions guard concurrent edits. Windows are deactivated, not deleted. Weaknesses: store status is never checked; capacity is not checked again at acceptance and pending requests are not counted; turnaround and working days are read live at acceptance and resume; overlapping windows are accepted. The server accepts a zero price, any currency text and any photo URL, while the app requires more. Upload type is not enforced (SYS-F014). V80 references the `providers` table, which no migration creates (SYS-F003). | DF-005-E007, DF-005-E008, DF-005-E009, DF-005-E010, DF-005-E012, DF-005-E013 | DF-005-F001, SYS-F003, SYS-F012, SYS-F014 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The admin subscription-services API has no CMS page (SYS-F004). Suspending a service or reviewing offers needs direct API calls. Services of a deactivated store must be suspended one by one. Nothing notifies the vendor or operations of a new offer. Bank details written in setup take effect for customers at once (SYS-F007, SYS-F008). | DF-005-E016, DF-005-E018, DF-005-E019 | SYS-F004, SYS-F007, SYS-F008, DF-005-F001 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Decide and state one dry-clean operating model: capacity per drop-off slot, enforced again at acceptance; vendor windows and turnaround with a customer-chosen return slot; schedule terms frozen at submission; and the same model described accurately in both languages on setup, summary and customer help. | DF-005-E012, DF-005-E013, DF-005-E014 | DF-005-R01, DF-005-R02 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The entry needs sign-in with a vendor account that owns a store, and a backend. The isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-005). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Vendor view: the dashboard services promo card, the dashboard *My services* card, or *Add service* on the vendor services screen. Each opens the service chooser and its Dry Cleaning card. |
| Evidence still needed | On the approved non-production backend, with a fictional vendor who owns an approved store, in English and Arabic: the chooser, *Learn more* and the introduction; page 1 with valid and invalid windows (end before start, overlapping); the package page with a photo upload and a failed upload; the summary; creation, the snackbar and the screen returned to. Also: a second pass through page 1; edit mode; a store under review or deactivated, through the API; acceptance of more requests than the slot capacity (DF-006); a turnaround edit while a request waits for acceptance. |

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-042 | Figma | Unverified: Figma unavailable (D06); nodes Design 3782:520 (UI-029) and 4254:489 (UI-035) kept | — | — | The designed transition is inferred | — |
| All | APK | Unverified: not reachable without a backend and a vendor account; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-042 | Flutter | [`VendorServiceApplyScreen` vendor_service_apply_screen.dart:14-18](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L14-L18) | `VendorServiceApplyScreen` | 14-18 | Chooser tied to node 3782:520; enrolled types greyed and not tappable | DF-005-E001 |
| DS-042 | Flutter | [`_load` vendor_service_apply_screen.dart:38-50](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L38-L50) | `_load` | 38-50 | Enrolled types read from the vendor's services; a failed read leaves the set empty | DF-005-E001 |
| DS-042 | Flutter | [`_openSetup` vendor_service_apply_screen.dart:52-66](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L52-L66) | `_openSetup` | 52-66 | *Learn more* pushes the introduction; the card replaces the chooser with setup | DF-005-E001 |
| DS-042 | Flutter | [`_openSetup` vendor_service_apply_screen.dart:145-158](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L145-L158) | `_openSetup` | 145-158 | Dry-clean card: tap opens setup; *Learn more* opens UI-035 | DF-005-E001 |
| DS-042 | Flutter | [`enrolled` vendor_service_apply_screen.dart:200-206](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L200-L206) | `enrolled` | 200-206 | Enrolled card dimmed with no tap action | DF-005-E001 |
| DS-042 | Flutter | [`vendorServiceApplyScreen` services_promo_card.dart:23](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/services_promo_card.dart#L23) | `vendorServiceApplyScreen` | 23 | Dashboard entry to the chooser | DF-005-E001 |
| DS-042 | Flutter | [`_isDryCleaning` vendor_service_learn_more_screen.dart:20-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L20-L37) | `_isDryCleaning` | 20-37 | Dry-clean key prefixes; benefits shared with breakfast | DF-005-E001 |
| DS-042 | Flutter | [`stepPrefix` vendor_service_learn_more_screen.dart:177-199](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L177-L199) | `stepPrefix` | 177-199 | Four *How It Works* steps | DF-005-E001 |
| DS-042 | Flutter | [`vendor_learn_offer_daily` vendor_service_learn_more_screen.dart:202-229](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L202-L229) | `vendor_learn_offer_daily` | 202-229 | *Daily, Weekly, Monthly Plans* chips for both services | DF-005-E001 |
| DS-043 | Flutter | [`pushReplacementNamed` vendor_service_learn_more_screen.dart:236-247](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L236-L247) | `pushReplacementNamed` | 236-247 | *Continue* replaces the introduction with setup | DF-005-E001 |
| DS-042 | Flutter | [`vendor_learn_dry_headline` en.json:2836-2849](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2836-L2849) | `vendor_learn_dry_headline` | 2836-2849 | Dry-clean headline, body and steps; the `_point` lines 2838-2841 are unused | DF-005-E001 |
| DS-042 | Flutter | [`vendor_learn_offer_daily` en.json:2850-2855](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2850-L2855) | `vendor_learn_offer_daily` | 2850-2855 | *Continue* and the plan chip labels | DF-005-E001 |
| DS-043 | Flutter | [`VendorServiceSetupScreen` vendor_service_setup_screen.dart:18-20](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L18-L20) | `VendorServiceSetupScreen` | 18-20 | Comment says a 2-page wizard; three pages are built | DF-005-E002 |
| DS-043 | Flutter | [`_titleFor` vendor_service_setup_screen.dart:44-55](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L44-L55) | `_titleFor` | 44-55 | *Setup your Dry Clean Service*; *Service Summary* on page 3 | DF-005-E002 |
| DS-044 | Flutter | [`_confirmLeave` vendor_service_setup_screen.dart:57-70](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L57-L70) | `_confirmLeave` | 57-70 | The leave check ignores return windows | DF-005-E002 |
| DS-044 | Flutter | [`_buildWizard` vendor_service_setup_screen.dart:200-282](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L200-L282) | `_buildWizard` | 200-282 | Pages; *Continue* on pages 1 and 2, *Create Package* on the summary; enable rules and actions | DF-005-E002 |
| DS-044 | Flutter | [`isComplete` vendor_service_setup_state.dart:4-17](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart#L4-L17) | `isComplete` | 4-17 | A window is complete once both times are set; the order is not checked | DF-005-E002 |
| DS-044 | Flutter | [`serviceInfoComplete` vendor_service_setup_state.dart:146-155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart#L146-L155) | `serviceInfoComplete` | 146-155 | Page 1 needs a return window for dry clean; package completeness | DF-005-E002 |
| DS-044 | Flutter | [`_SlotDurationPicker` service_info_view.dart:96-157](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L96-L157) | `_SlotDurationPicker` | 96-157 | Drop-off label and hint, slot length, drop-off and return editors | DF-005-E003 |
| DS-044 | Flutter | [`vendor_service_setup_capacity` service_info_view.dart:174-257](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L174-L257) | `vendor_service_setup_capacity` | 174-257 | Capacity stepper and labels | DF-005-E003 |
| DS-044 | Flutter | [`BankDetailsForm` service_info_view.dart:258-281](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L258-L281) | `BankDetailsForm` | 258-281 | Inline bank form (DR-150; SYS-F008) | DF-005-E003 |
| DS-044 | Flutter | [`TimeSlotsEditor` time_slots_editor.dart:10-17](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/time_slots_editor.dart#L10-L17) | `TimeSlotsEditor` | 10-17 | Windows previewed as bookable slots | DF-005-E003 |
| DS-044 | Flutter | [`kSlotDurationChoices` vendor_slot_duration.dart:6-17](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_slot_duration.dart#L6-L17) | `kSlotDurationChoices` | 6-17 | Chips 30 to 240 minutes; range 30 to 480 | DF-005-E003 |
| DS-044 | Flutter | [`vendor_service_setup_capacity` en.json:3082-3083](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3082-L3083) | `vendor_service_setup_capacity` | 3082-3083 | *Capacity per Day*, *Per individual time slot* | DF-005-E003 |
| DS-044 | Flutter | [`vendor_service_setup_capacity` ar.json:3082-3083](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L3082-L3083) | `vendor_service_setup_capacity` | 3082-3083 | Arabic daily capacity, per time slot | DF-005-E003 |
| DS-044 | Flutter | [`vendor_service_setup_return_slots` en.json:3090-3112](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3090-L3112) | `vendor_service_setup_return_slots` | 3090-3112 | Drop-off and return labels; slot length hint | DF-005-E003 |
| DS-044 | Flutter | [`_serviceBody` vendor_service_setup_bloc.dart:312-364](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L312-L364) | `_serviceBody` | 312-364 | Drop-off and return windows; no status; bank block always sent | DF-005-E002 |
| DS-044 | Flutter | [`_onSubmitServiceInfo` vendor_service_setup_bloc.dart:366-422](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L366-L422) | `_onSubmitServiceInfo` | 366-422 | POST, then PUT on a second pass; edit mode completes; otherwise the package page | DF-005-E002 |
| DS-044 | API | [`createVendorSubscriptionService` alababee_api.dart:1474-1531](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1474-L1531) | `createVendorSubscriptionService` | 1474-1531 | Vendor service and package endpoints; an `X-User-Id` header the server ignores | DF-005-E006 |
| DS-044 | Backend | [`createService` VendorSubscriptionServiceController.kt:31-56](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionServiceController.kt#L31-L56) | `createService` | 31-56 | Ownership in the service layer; authenticated only, no role gate; POST services | DF-005-E007 |
| DS-044 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:13-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L13-L37) | `resolveArgument` | 13-37 | User taken from the token; guests get 401 | DF-005-E007 |
| DS-044 | Backend | [`requireOwnedService` VendorAccessSupport.kt:30-45](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorAccessSupport.kt#L30-L45) | `requireOwnedService` | 30-45 | Store resolution and ownership; no store status check | DF-005-E007 |
| DS-044 | Backend | [`ownedRows` ProviderOwnershipOperations.kt:76-97](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderOwnershipOperations.kt#L76-L97) | `ownedRows` | 76-97 | All owned stores, with no status filter | DF-005-E007 |
| DS-044 | Backend | [`rank` VendorStoreSelection.kt:31-59](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/VendorStoreSelection.kt#L31-L59) | `rank` | 31-59 | Inactive and unapproved stores ranked last, not refused | DF-005-E007 |
| DS-044 | Backend | [`createService` VendorServiceSetupService.kt:110-149](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L110-L149) | `createService` | 110-149 | One service per type (409); bank required; status ACTIVE by default; windows and zones | DF-005-E008 |
| DS-044 | Backend | [`updateService` VendorServiceSetupService.kt:151-201](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L151-L201) | `updateService` | 151-201 | Type locked; bank overwritten when sent; admin suspension guard; reconciliation | DF-005-E008 |
| DS-044 | Backend | [`validateServiceRequest` VendorServiceSetupService.kt:421-480](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L421-L480) | `validateServiceRequest` | 421-480 | At least one drop-off and one return window; end after start; distinct starts only | DF-005-E008 |
| DS-044 | Backend | [`applySlots` VendorServiceSetupService.kt:706-741](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L706-L741) | `applySlots` | 706-741 | Removed windows deactivated, never deleted | DF-005-E008 |
| DS-044 | Backend | [`expand` BookableSlots.kt:49-93](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/BookableSlots.kt#L49-L93) | `expand` | 49-93 | Default 120, range 30 to 480, short tail absorbed | DF-005-E008 |
| DS-044 | Backend | [`VendorService` VendorService.kt:30-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/VendorService.kt#L30-L106) | `VendorService` | 30-106 | Status, capacity per slot, slot length, bank columns, admin suspension, JPA version | DF-005-E008 |
| DS-044 | DB | [`vendor_services` V80__subscription_services_vendor_setup.sql:6-35](../../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L6-L35) | `vendor_services` | 6-35 | One service per store and type; window end after start; unique start; `providers` reference (SYS-F003) | DF-005-E010 |
| DS-045 | Flutter | [`maxLength` vendor_package_form.dart:329-392](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L329-L392) | `maxLength` | 329-392 | Name 100, description 200, decimal price with currency suffix | DF-005-E004 |
| DS-045 | Flutter | [`DryCleanReturnConfig` vendor_package_form.dart:393-443](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L393-L443) | `DryCleanReturnConfig` | 393-443 | Care-level chips (optional); turnaround (required) | DF-005-E004 |
| DS-045 | Flutter | [`serviceDurationLabel` vendor_package_form.dart:677-717](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L677-L717) | `serviceDurationLabel` | 677-717 | Plan chips | DF-005-E004 |
| DS-045 | Flutter | [`vendor_package_upload_types` vendor_package_form.dart:299](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L299) | `vendor_package_upload_types` | 299 | Image guidance shown | DF-005-E004 |
| DS-045 | Flutter | [`kTurnaroundPresetHours` dry_clean_return_config.dart:88](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/dry_clean_return_config.dart#L88) | `kTurnaroundPresetHours` | 88 | Preset chips | DF-005-E004 |
| DS-045 | Flutter | [`kTurnaroundPresetHours` dry_clean_turnaround.dart:9-20](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/dry_clean_turnaround.dart#L9-L20) | `kTurnaroundPresetHours` | 9-20 | Presets 24, 48, 72, 96; range 1 to 720 | DF-005-E004 |
| DS-045 | Flutter | [`planOptionsForServiceType` service_ui_helpers.dart:68-123](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/service_ui_helpers.dart#L68-L123) | `planOptionsForServiceType` | 68-123 | Dry-clean plans, care levels and labels | DF-005-E004 |
| DS-045 | Flutter | [`isComplete` vendor_package_draft.dart:70-118](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/packages/models/vendor_package_draft.dart#L70-L118) | `isComplete` | 70-118 | Name within 100, photo, price above zero, plans; turnaround for dry clean; request body with currency | DF-005-E004 |
| DS-045 | Flutter | [`_onPickPackagePhoto` vendor_service_setup_bloc.dart:273-310](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L273-L310) | `_onPickPackagePhoto` | 273-310 | Pick, upload, error resets the uploading flag | DF-005-E006 |
| DS-045 | Flutter | [`pickImageSafely` image_pick.dart:32-46](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/image_pick.dart#L32-L46) | `pickImageSafely` | 32-46 | No type or size check | DF-005-E006 |
| DS-045 | API | [`uploadFiles` alababee_api.dart:828-830](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L828-L830) | `uploadFiles` | 828-830 | Generic upload to directory `docs` (SYS-F014) | DF-005-E006 |
| DS-045 | Flutter | [`vendor_package_upload_types` en.json:2984](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2984) | `vendor_package_upload_types` | 2984 | *JPG, PNG up to 5MB* | DF-005-E004 |
| DS-045 | Flutter | [`vendor_summary_rule4` service_summary_view.dart:38-43](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L38-L43) | `vendor_summary_rule4` | 38-43 | Four rules; no locker statement | DF-005-E005 |
| DS-045 | Flutter | [`ServicesPricePill` service_summary_view.dart:117-119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L117-L119) | `ServicesPricePill` | 117-119 | Price with currency, no basis | DF-005-E005 |
| DS-045 | Flutter | [`vendor_summary_capacity_value` service_summary_view.dart:187-244](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L187-L244) | `vendor_summary_capacity_value` | 187-244 | Schedule card and dry-clean details | DF-005-E005 |
| DS-045 | Flutter | [`vendor_summary_rule4` en.json:3162-3174](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3162-L3174) | `vendor_summary_rule4` | 3162-3174 | Summary labels and rules | DF-005-E005 |
| DS-045 | Flutter | [`vendor_summary_rule4` ar.json:3166-3170](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L3166-L3170) | `vendor_summary_rule4` | 3166-3170 | Arabic rules | DF-005-E005 |
| DS-046 | Flutter | [`_onSubmitServicePackage` vendor_service_setup_bloc.dart:424-453](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L424-L453) | `_onSubmitServicePackage` | 424-453 | POST package; failure message; Completed | DF-005-E002 |
| DS-046 | Flutter | [`showSuccessSnackBar` vendor_service_setup_screen.dart:134-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L134-L142) | `showSuccessSnackBar` | 134-142 | Error snackbar; success snackbar and pop | DF-005-E005 |
| DS-046 | Flutter | [`vendor_service_setup_saved` en.json:3108](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3108) | `vendor_service_setup_saved` | 3108 | *Package created successfully! ...* | DF-005-E005 |
| DS-046 | Backend | [`createPackage` VendorSubscriptionServiceController.kt:101-164](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionServiceController.kt#L101-L164) | `createPackage` | 101-164 | Package endpoints; status: *Existing subscriptions continue in every case* | DF-005-E007 |
| DS-046 | Backend | [`VendorServiceSetupService` VendorServiceSetupService.kt:85-101](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L85-L101) | `VendorServiceSetupService` | 85-101 | No notification dependency | DF-005-E016 |
| DS-046 | Backend | [`createPackage` VendorServiceSetupService.kt:236-273](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L236-L273) | `createPackage` | 236-273 | Ownership, validation, unique name, currency default JOD, add-ons | DF-005-E009 |
| DS-046 | Backend | [`updatePackage` VendorServiceSetupService.kt:275-327](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L275-L327) | `updatePackage` | 275-327 | Price overwritten in place; removed add-ons deactivated | DF-005-E009 |
| DS-046 | Backend | [`setPackageStatus` VendorServiceSetupService.kt:329-347](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L329-L347) | `setPackageStatus` | 329-347 | No state touches existing subscriptions | DF-005-E009 |
| DS-046 | Backend | [`validatePackageRequest` VendorServiceSetupService.kt:604-646](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L604-L646) | `validatePackageRequest` | 604-646 | Name, photo, price zero or more, care level, allowed plans | DF-005-E009 |
| DS-046 | Backend | [`turnaroundProblems` VendorServiceSetupService.kt:648-696](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L648-L696) | `turnaroundProblems` | 648-696 | Turnaround required for dry clean; 1 to 720 | DF-005-E009 |
| DS-046 | Backend | [`allowedFor` SubscriptionEnums.kt:53-75](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/SubscriptionEnums.kt#L53-L75) | `allowedFor` | 53-75 | Care levels; dry-clean plans | DF-005-E009 |
| DS-046 | Backend | [`price` ServicePackage.kt:61-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServicePackage.kt#L61-L66) | `price` | 61-66 | Price per occurrence, two decimals; currency default JOD | DF-005-E009 |
| DS-046 | Backend | [`effectiveHours` DryCleanTurnaround.kt:14-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/DryCleanTurnaround.kt#L14-L26) | `effectiveHours` | 14-26 | Package turnaround, else the service fallback | DF-005-E009 |
| DS-046 | DB | [`service_packages` V80__subscription_services_vendor_setup.sql:46-70](../../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L46-L70) | `service_packages` | 46-70 | Price NUMERIC(10,2) per occurrence; currency text; included items as strings; add-on per occurrence | DF-005-E010 |
| DS-046 | DB | [`dry_clean_service_type` V86__service_package_dry_clean_service_type.sql:1-5](../../local/source/3lababee-new/src/main/resources/db/migration/V86__service_package_dry_clean_service_type.sql#L1-L5) | `dry_clean_service_type` | 1-5 | Care level column | DF-005-E010 |
| DS-046 | DB | [`estimated_return_hours` V126__service_package_return_hours.sql:15-28](../../local/source/3lababee-new/src/main/resources/db/migration/V126__service_package_return_hours.sql#L15-L28) | `estimated_return_hours` | 15-28 | Per-package turnaround and backfill | DF-005-E010 |
| — | Backend | [`findCatalog` VendorSetupRepositories.kt:98-138](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/VendorSetupRepositories.kt#L98-L138) | `findCatalog` | 98-138 | Catalogue filters package and service status only | DF-005-E011 |
| — | Backend | [`listPackages` SubscriptionServiceCatalogController.kt:43-88](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceCatalogController.kt#L43-L88) | `listPackages` | 43-88 | Location filter only when a `locationId` is sent | DF-005-E011 |
| — | Backend | [`assertSubmittable` SubscriptionValidationService.kt:193-244](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L193-L244) | `assertSubmittable` | 193-244 | Submission refuses inactive or sold-out packages, uncovered areas and slot conflicts; no store status | DF-005-E011 |
| — | Backend | [`quotedTotalPrice` SubscriptionRequestService.kt:87-126](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L87-L126) | `quotedTotalPrice` | 87-126 | Quote and currency stored at submission; add-on price at purchase | DF-005-E011 |
| — | Backend | [`quotedTotalPrice` ServiceSubscription.kt:108-113](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L108-L113) | `quotedTotalPrice` | 108-113 | Server-computed quote; fixed currency | DF-005-E011 |
| — | Backend | [`quotedTotalPrice` PaymentProofService.kt:129-130](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/PaymentProofService.kt#L129-L130) | `quotedTotalPrice` | 129-130 | Payment review uses the stored quote | DF-005-E011 |
| — | Backend | [`checkCycleAvailability` SubscriptionValidationService.kt:285-358](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L285-L358) | `checkCycleAvailability` | 285-358 | Capacity per drop-off slot; the return leg checked for a locker only | DF-005-E012 |
| — | Backend | [`bookingSlotKind` SoldOutEvaluator.kt:15-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SoldOutEvaluator.kt#L15-L80) | `bookingSlotKind` | 15-80 | DROPOFF slots for dry clean; occupancy from accepted subscriptions; declared re-check at acceptance | DF-005-E012 |
| — | Backend | [`accept` VendorDecisionService.kt:149-198](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L149-L198) | `accept` | 149-198 | Cycles rebuilt and lockers reserved; no capacity check | DF-005-E012 |
| — | Backend | [`regeneratePlans` VendorDecisionService.kt:239-297](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L239-L297) | `regeneratePlans` | 239-297 | Cycles persisted only at acceptance, from the current package and service | DF-005-E013 |
| — | Backend | [`resolveReturnHours` SubscriptionValidationService.kt:360-407](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L360-L407) | `resolveReturnHours` | 360-407 | Turnaround read live; return plan built | DF-005-E013 |
| — | Backend | [`generate` CycleGenerationService.kt:41-77](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleGenerationService.kt#L41-L77) | `generate` | 41-77 | Plan periods | DF-005-E013 |
| — | Backend | [`buildPlan` CycleGenerationService.kt:120-153](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleGenerationService.kt#L120-L153) | `buildPlan` | 120-153 | Return day: slot end plus turnaround, next day if late, next working day | DF-005-E013 |
| — | Backend | [`resolveReturnHours` SubscriptionLifecycleService.kt:121-130](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionLifecycleService.kt#L121-L130) | `resolveReturnHours` | 121-130 | Resume uses the current turnaround | DF-005-E013 |
| — | Backend | [`ensureReservations` CycleReservationOrchestrator.kt:21-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L21-L106) | `ensureReservations` | 21-106 | Per-window holds for drop-off and return | DF-005-E013 |
| — | Backend | [`requiredLockerSize` SubscriptionValidationService.kt:66-75](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L66-L75) | `requiredLockerSize` | 66-75 | MEDIUM compartments for dry clean | DF-005-E013 |
| — | Backend | [`withoutOccupiedCompartments` LockerSlotAvailabilityService.kt:95-101](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerSlotAvailabilityService.kt#L95-L101) | `withoutOccupiedCompartments` | 95-101 | Compartments holding a parcel are skipped (DF-007 mechanism) | DF-005-E013 |
| — | Flutter | [`feature_help_services_steps` en.json:1219](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1219) | `feature_help_services_steps` | 1219 | Customer help: the customer chooses drop-off and collection | DF-005-E014 |
| — | Flutter | [`feature_help_services_steps` ar.json:1219](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L1219) | `feature_help_services_steps` | 1219 | Same in Arabic | DF-005-E014 |
| DS-043 | Flutter | [`FeatureHelpTopic` feature_help_button.dart:8-21](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/feature_help_button.dart#L8-L21) | `FeatureHelpTopic` | 8-21 | Help topics are customer features only; no vendor setup topic | DF-005-E015 |
| — | Flutter | [`_confirmPackageDelete` vendor_services_entry_screen.dart:384-397](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/vendor_services_entry_screen.dart#L384-L397) | `_confirmPackageDelete` | 384-397 | The design's *Delete* maps to deactivation (DF-006) | DF-005-E009 |
| All | CMS | Searched: no CMS page, component or route calls `/api/v1/admin/subscription-services`. Confirms the recorded search; cited as SYS-F004 | — | — | Recorded search, re-run | DF-005-E018 |
| DS-046 | External | Searched: no push or inbox notification on service or package creation | — | — | DR-045 notification absent | DF-005-E016 |
| All | Device | Not applicable at setup: no locker or gateway call. Locker holds are made at acceptance (DF-006; mechanism in DF-007) | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 No drop-off or no return window | DS-044 | Validation | Source-derived | Refused with a clear message | *Continue* stays disabled until there is one complete drop-off window and one complete return window. The server refuses with 422 VENDOR_SERVICE_INCOMPLETE | Partially Collected | DF-005-E002, DF-005-E008 | — |
| NS-2 Window end before start | DS-044 | Validation | Source-derived | Field error before sending | No app check: a window is complete once both times are set. The server refuses the whole form with one combined English message, shown as a snackbar | Partially Collected | DF-005-E002, DF-005-E008 | — |
| NS-3 Overlapping windows | DS-044 | Validation | Source-derived | Refused or merged | Accepted; only equal start times are refused. Customers can then be offered repeated slots. Shared editor | Partially Collected | DF-005-E008 | — |
| NS-4 Vendor abandons after page 1 | DS-044 | Cancellation | Source-derived | No half-configured offer left behind | The service already exists as ACTIVE with no package. Nothing is listed, because the catalogue lists packages. The chooser marks dry cleaning *Enrolled* and blocks it; a package must be added from *My services*. Shared with DF-004 | Partially Collected | DF-005-E001, DF-005-E002, DF-005-E008 | — |
| NS-5 Back from the package page, then *Continue* again | DS-044 | Retry | Source-derived | The same service is updated | The wizard keeps the service ID and sends PUT. The bank block is written again, and the account shown to customers changes at once (SYS-F007) | Partially Collected | DF-005-E002, DF-005-E008 | — |
| NS-6 Leave the wizard with only return windows entered | DS-044 | Cancellation | Source-derived | Confirm before discarding input | The leave check counts areas, days, drop-off windows, bank name and package name, not return windows; the wizard closes without asking. Minor | Partially Collected | DF-005-E002 | — |
| NS-7 Photo upload fails or the picker is cancelled | DS-045 | Upload | Source-derived | Message; retry; no package without a photo | Error snackbar; the uploading flag is reset; *Continue* stays disabled without a photo. The picker checks no type or size; the generic upload checks size and an extension list (SYS-E024, SYS-F014) | Partially Collected | DF-005-E004, DF-005-E006 | — |
| NS-8 Package name already used in the service | DS-046 | Duplicate | Source-derived | Clear message | 409; names compared ignoring case and spaces, backed by a unique index | Partially Collected | DF-005-E009 | — |
| NS-9 Offline or timeout on *Continue* or *Create Package* | DS-044, DS-046 | Offline | Source-derived | Message; input kept; retry possible | Snackbar from the shared error mapper; state kept; button enabled again. Not observed: the app requires sign-in first | Partially Collected | DF-005-E002 | — |
| NS-10 Second dry-clean service for the same store | DS-042, DS-044 | Duplicate | Source-derived | Refused | The chooser blocks it (*Enrolled*). If reached, the server returns 409 VENDOR_SERVICE_EXISTS, backed by a unique constraint | Partially Collected | DF-005-E001, DF-005-E008, DF-005-E010 | — |
| NS-11 Concurrent edits of one service or package | DS-044, DS-046 | Concurrency | Source-derived | One wins; the other is told | JPA versions on the service and the package make the later save fail. The error mapping was not traced | Partially Collected | DF-005-E008, DF-005-E009 | — |
| NS-12 Price edited after customers have subscribed | DS-046 | Money | Source-derived | Existing requests keep the agreed price | Quote and currency are stored on each request at submission; add-on prices are stored per line; payment review uses the stored quote. No defect found. A price changed between a customer's preview and submission is stored at the new price without asking again (DF-002 matter) | Partially Collected | DF-005-E009, DF-005-E011 | — |
| NS-13 Turnaround or working days edited while requests wait for acceptance | DS-046 | State | Source-derived | Product decision (Q-010) | Acceptance and resume rebuild return days from the current turnaround and working days; the price stays fixed | Partially Collected | DF-005-E013 | — |
| NS-14 Window removed while subscriptions use it | DS-044 | State | Source-derived | Existing subscriptions unaffected | The window is deactivated, not deleted; subscriptions keep their stored slot times; new requests cannot pick it. Zones are replaced; existing subscriptions are not re-checked | Partially Collected | DF-005-E008, DF-005-E011 | — |
| NS-15 Package deactivated (*Delete*) or marked sold out while subscriptions run | DS-046 | State | Source-derived | Existing subscriptions continue | No status touches existing subscriptions. INACTIVE hides the package; SOLD_OUT stays listed and cannot be booked. There is no hard delete (DF-006) | Partially Collected | DF-005-E009 | — |
| NS-16 Store not active or not approved | DS-044, DS-046 | Permission | Source-derived | Refused; offers hidden | Accepted and listed; submission and acceptance do not check the store | Partially Collected | DF-005-E007, DF-005-E011, DF-005-E019 | DF-005-F001 |
| NS-17 Another vendor's service or package ID | DS-044, DS-046 | Permission | Source-derived | Refused | 403 NOT_SERVICE_VENDOR. Identity comes from the token, not the `X-User-Id` header (class C; not a SYS-F013 instance) | Partially Collected | DF-005-E007 | — |
| NS-18 Guest token, or unverified account with a store | DS-044 | Permission | Source-derived | Refused | Guest: 401 from the user resolver. An unverified account that owns a store is accepted (SYS-F012); see DF-005-F001 | Partially Collected | DF-005-E007 | — |
| NS-19 Service suspended by an administrator | DS-044 | State | Source-derived | The vendor cannot reactivate it | A vendor PUT with ACTIVE is refused (SERVICE_SUSPENDED_BY_ADMIN). The app sends no status, so other edits proceed | Partially Collected | DF-005-E008 | — |
| NS-20 More requests than the slot capacity, accepted by the vendor | DS-046 (downstream) | Capacity | Source-derived | The capacity holds | Pending requests are not counted, and acceptance does not check capacity again, so accepted orders can exceed it (DF-006 step) | Partially Collected | DF-005-E012 | — |
| NS-21 Arabic layout, large text and TalkBack | All | Accessibility | Unverified | Readable, mirrored, operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-005-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart:14-66, 145-158, 200-206`; `lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart:20-37, 95-108, 177-247`; `lib/presentation/screens/vendor_flow/vendor_dashboard/widget/services_promo_card.dart:23`; `lib/presentation/screens/vendor_flow/vendor_dashboard/widget/my_services_card.dart:87`; `lib/presentation/screens/vendor_flow/vendor_services/vendor_services_entry_screen.dart:51`; `assets/translations/en.json:2825-2855` | 2026-12-24 | Yes | DS-042, DS-043, UI-029, UI-035, UI-030, DR-035, DR-041, Q-009, CF-001 |
| DF-005-E002 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart:18-20, 44-70, 134-142, 200-282`; `lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart:107-153, 312-453`; `lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart:4-17, 90-96, 108-155`; `assets/translations/en.json:3084, 3092, 3108, 3116-3120` | 2026-12-24 | Yes | DS-043, DS-044, DS-045, DS-046, AC-1, AC-2, AC-3, DR-044, DR-045, DF-004-F004 |
| DF-005-E003 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart:57-334`; `lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/time_slots_editor.dart:10-17`; `lib/utils/vendor_slot_duration.dart:6-17`; `assets/translations/en.json:3079-3112`; `assets/translations/ar.json:3082-3083` | 2026-12-24 | Yes | UI-036, UI-031, DR-036, DR-038, DR-039, DR-040, DR-044, DR-142, DR-150, DR-053, CF-012 |
| DF-005-E004 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart:299, 329-458, 464-603, 677-717`; `lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/dry_clean_return_config.dart:9-15, 88`; `lib/utils/dry_clean_turnaround.dart:9-20`; `lib/presentation/screens/services_flow/service_ui_helpers.dart:68-123`; `lib/presentation/screens/vendor_flow/vendor_services/packages/models/vendor_package_draft.dart:14-37, 70-118`; `assets/translations/en.json:2593-2600, 2949-2984` | 2026-12-24 | Yes | UI-037, UI-032, DR-041, DR-042, DR-043, DR-140, DR-141, DR-142, DR-151, Q-009 |
| DF-005-E005 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart:22-244` (rules panel title at 303); `lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart:134-142`; `assets/translations/en.json:3108, 3162-3174`; `assets/translations/ar.json:3166-3170` | 2026-12-24 | Yes | UI-038, UI-034, UI-033, DR-039, DR-045, DR-141, DR-143, DR-144, DR-145, AC-2, AC-3, DF-004-F004, DF-005-F002 |
| DF-005-E006 | Source citation | Flutter, API | mobile: `lib/data/api_services/alababee_api.dart:826-830, 1474-1531`; `lib/data/models/requests/subscription_services/vendor_service_body.dart:8-37`; `lib/utils/image_pick.dart:32-46`; `lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart:273-310` | 2026-12-24 | Yes | DS-044, DS-045, DS-046, DR-042 |
| DF-005-E007 | Source citation | Backend | backend: `main/subscriptionservices/api/VendorSubscriptionServiceController.kt:31-175`; `main/subscriptionservices/service/VendorAccessSupport.kt:30-66`; `main/config/CurrentUserIdArgumentResolver.kt:13-37`; `main/shops/repo/provider/ProviderOwnershipOperations.kt:76-97`; `main/shops/domain/provider/VendorStoreSelection.kt:31-62` | 2026-12-24 | Yes | DS-044, DS-046, DF-005-F001, SYS-F012, SYS-F013 |
| DF-005-E008 | Source citation | Backend | backend: `main/subscriptionservices/service/VendorServiceSetupService.kt:85-201, 421-480, 706-741`; `main/subscriptionservices/domain/BookableSlots.kt:49-93`; `main/subscriptionservices/domain/VendorService.kt:30-106`; `main/subscriptionservices/domain/SubscriptionEnums.kt:14-18` | 2026-12-24 | Yes | DS-044, AC-1, DR-036, DR-038, DR-040, DR-044, DR-144, DR-150, DR-053, DF-005-F001 |
| DF-005-E009 | Source citation | Backend | backend: `main/subscriptionservices/service/VendorServiceSetupService.kt:56, 236-347, 370-415, 604-696, 786-810`; `main/subscriptionservices/domain/ServicePackage.kt:21-85`; `main/subscriptionservices/domain/DryCleanTurnaround.kt:14-26`; `main/subscriptionservices/domain/SubscriptionEnums.kt:20-34, 53-75`; mobile: `lib/presentation/screens/vendor_flow/vendor_services/vendor_services_entry_screen.dart:384-397` | 2026-12-24 | Yes | DS-046, UI-037, DR-041, DR-042, DR-043, DR-044, DR-140, DR-141, DR-142, DR-144, DR-145 |
| DF-005-E010 | Source citation | DB | resources: `db/migration/V80__subscription_services_vendor_setup.sql:6-70`; `db/migration/V86__service_package_dry_clean_service_type.sql:1-5`; `db/migration/V126__service_package_return_hours.sql:10-28` | 2026-12-24 | Yes | DS-044, DS-046, DR-043, DR-141, SYS-F003 |
| DF-005-E011 | Source citation | Backend | backend: `main/subscriptionservices/api/SubscriptionServiceCatalogController.kt:43-88`; `main/subscriptionservices/repo/VendorSetupRepositories.kt:98-138`; `main/subscriptionservices/service/SubscriptionValidationService.kt:112-113, 193-279, 571-574`; `main/subscriptionservices/service/SubscriptionRequestService.kt:87-126`; `main/subscriptionservices/domain/ServiceSubscription.kt:108-113`; `main/subscriptionservices/service/PaymentProofService.kt:129-130` | 2026-12-24 | Yes | DS-046, DR-036, DR-144, DR-145, DF-005-F001 |
| DF-005-E012 | Source citation | Backend | backend: `main/subscriptionservices/service/SoldOutEvaluator.kt:15-80`; `main/subscriptionservices/service/SubscriptionValidationService.kt:285-358`; `main/subscriptionservices/repo/SubscriptionRepositories.kt:288-313`; `main/subscriptionservices/service/VendorDecisionService.kt:149-198` | 2026-12-24 | Yes | DS-044, DR-039, DR-040, Q-010, CF-012 |
| DF-005-E013 | Source citation | Backend | backend: `main/subscriptionservices/service/CycleGenerationService.kt:41-77, 120-153`; `main/subscriptionservices/service/SubscriptionValidationService.kt:66-75, 360-407`; `main/subscriptionservices/service/VendorDecisionService.kt:239-297`; `main/subscriptionservices/service/SubscriptionLifecycleService.kt:121-130`; `main/subscriptionservices/service/CycleReservationOrchestrator.kt:21-106`; `main/locker/service/LockerSlotAvailabilityService.kt:95-101` | 2026-12-24 | Yes | DS-045, DR-038, DR-041, DR-043, DR-143, DR-144, Q-010, CF-021, DF-005-F002 |
| DF-005-E014 | Source citation | Flutter | mobile: `assets/translations/en.json:1219`; `assets/translations/ar.json:1219` | 2026-12-24 | Yes | CF-021 |
| DF-005-E015 | Search record (vendor setup help) | Flutter | mobile `assets/translations/en.json` and `ar.json`, case-insensitive: *How to Set Up*, `how_to`, `setup_help`, `setup_guide`, `vendor_help`, `help_vendor`, `instructions` (5 hits, all customer subscription or locker fields); Arabic *كيفية إعداد* (English translation: "how to set up") and *طريقة الإعداد* (English translation: "setup method"): no hit. `lib/presentation/widgets/feature_help_button.dart:8-21`: customer topics only. `lib/presentation/screens/vendor_flow/vendor_services/`: no help button or sheet (the only match is a field helper text at `setup/widgets/vendor_package_form.dart:451`). The learn-more `_point` keys (`en.json:2838-2841`) are used nowhere in `lib` | 2026-12-24 | Yes | UI-151, DS-043, DR-036, DR-150, DR-151, DR-053 |
| DF-005-E016 | Recorded search (success notification, re-run) | Backend, External | `review_matrix.csv`, row DF-005, layer `external` (DR-045). Re-run: `main/subscriptionservices/service/VendorServiceSetupService.kt` (constructor 90-101) and `main/subscriptionservices/api/VendorSubscriptionServiceController.kt`, terms `notif`, `push`, `AppPush`, `fcm`, `outbox`: no hit. `main/notifications/AppPushEventType.kt`: no package or service creation event | 2026-12-24 | Yes | DS-046, UI-034, DR-045, DF-004-F004 |
| DF-005-E017 | Search record (item quantity and extra-item price) | Backend, DB, Flutter | backend `main/subscriptionservices/`; resources V80, V82, V85, V86, V107, V111, V118 and V126; mobile `lib/presentation/screens/vendor_flow/vendor_services/` and `lib/data/models/requests/subscription_services/`. Terms, case-insensitive: `quantity`, `itemCount`, `item_count`, `maxItems`, `max_items`, `extraItem`, `extra_item`, `perItem`, `per_item`, `additional_item`, `pieces`. No hit except list-widget `itemCount` counters. Package model: `included_items` JSONB strings (V80:55); add-ons priced per occurrence (V80:67) | 2026-12-24 | Yes | DR-151 |
| DF-005-E018 | Recorded CMS search (re-run) | CMS | `review_matrix.csv`, row DF-005, layer `cms`. Re-run on cms `src` and `docs`, case-insensitive: `subscription-services`, `subscription_services`, `subscriptionServices`, `vendor-services`, `dry clean`, `dryclean`, `service-packages`, `servicePackage`: no hit | 2026-12-24 | Yes | SYS-F004 |
| DF-005-E019 | Search record (store status) | Backend | backend `main/subscriptionservices/`: no read of the store's `reviewStatus` or `isActive`. Outside that package, `VendorServiceRepository` is used only by `main/deliverychat/service/DeliveryChatParticipantResolver.kt`, so no store deactivation path changes vendor services | 2026-12-24 | Yes | DF-005-F001 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and its baseline log, and is cited here as the access boundary only. The upload behaviour is cited from the shared census SYS-E024.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-010 | DS-044 to DS-046; UI-036 (capacity, windows), UI-037 (turnaround), UI-038 (rules), UI-151; DR-036, DR-039, DR-040, DR-043, DR-044, DR-143, DR-144, DR-145, DR-151, DR-150, DR-053 (capacity unit, return-time ownership, reservation timing, effect of edits) | Keeps DS-044 to DS-046, UI-036, UI-037, UI-038, UI-151 and those rules at *Notes only*. DR-038 is approved because Q-010 does not change it. The DF-005 context is merged into the shared record (DF-004 is the primary drafter). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-010) | Drafted |
| Q-009 | DS-044 and DS-045 (plans on the package page); UI-035 (plan chips); UI-036 (plans in the design); UI-037; DR-041 | DR-041 stays *Notes only*. The plan set is built; only the names are open. DF-005 context merged. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-009) | Drafted |
| CF-001 | UI-035 chips; UI-036 and UI-037 plan lists; DR-041 | Plan names on vendor screens stay open; DR-041 *Notes only*. DF-005 context merged. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-001) | Drafted |
| CF-012 | UI-036 capacity label; UI-038 summary capacity row; DR-039 | DR-039 *Notes only*. The build repeats the conflict in both languages. DF-005 context merged. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-012) | Drafted |
| CF-021 | Customer help UI-150 (DF-002), set by DF-005's return windows and turnaround: DS-044, DS-045, UI-036, UI-037, DR-043, DR-142 | No DF-005 item rests on it alone. It adds to the Q-010 hold on DR-043. Full record drafted with DF-005 as the primary context. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-021) | Drafted |

## 12. Findings

### DF-005-F001 · A dry-clean service stays listed and bookable when its store is not active or not approved

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-005 · DS-044, DS-046 · UI-036, UI-038 · DR-036; downstream DF-002 |
| Affected actor | Customers (DF-002); vendors whose store is under review, rejected or deactivated; operations |
| Preconditions | A user owns a store that is not active or not approved (new and under review, rejected, or deactivated by an administrator) and holds a valid session. Either the store already had a dry-clean service, or one is created through a stale app session or a direct call. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: (a) An administrator deactivates a store that offers dry cleaning. Its service and packages stay ACTIVE and listed. A customer submits a request. The owner can accept it, and the customer is then asked to transfer money to the account stored on the service. (b) The owner of a store under review sends `POST /api/v1/vendor/subscription-services/services` and then a package. Both are stored ACTIVE and listed. |
| Expected behaviour | No design or business statement defines store eligibility for services (Q-011 covers vendor eligibility and review). Implemented (declared in the code): the app opens vendor view only for an active shop (DF-029-E012), and store selection ranks inactive and unapproved stores last. Proposed (engineering baseline, README 24.3 rule 5): the server applies the eligibility that the client presents. A store that is not active or not approved cannot create or publish a service, and its offers leave the catalogue while it is inactive. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: creation resolves the store and checks ownership only ([`requireProvider` VendorAccessSupport.kt:31-32](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorAccessSupport.kt#L31-L32)). Store rows are read with no status filter ([`ownedRows` ProviderOwnershipOperations.kt:76-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderOwnershipOperations.kt#L76-L80)). The catalogue filters on package and service status only ([`findCatalog` VendorSetupRepositories.kt:98-112](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/VendorSetupRepositories.kt#L98-L112)). Submission refuses only inactive or sold-out packages and services ([`assertSubmittable` SubscriptionValidationService.kt:193-211](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L193-L211)). No code outside the package changes vendor services when a store is deactivated (DF-005-E019). |
| Evidence IDs | DF-005-E007, DF-005-E008, DF-005-E011, DF-005-E019 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Store eligibility is enforced only by client navigation. Subscription services check ownership and their own service and package status. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Customers can find and request a dry-clean plan from a store the platform has deactivated or not yet approved. After an acceptance they can be asked to pay it. Unanswered requests wait until the approval window expires. |
| Business impact | Offers of suspended stores stay on sale, which is a trust risk if a store was deactivated for cause, and customers can be led to pay a store the platform removed. Rating basis: a money and trust exposure, so decision D02 sets High, the same rating as DF-004-F001, which rests on the same catalogue and validation code. Not Critical: money moves only after the inactive store's owner accepts, and the app hides requests from that owner by closing vendor view for an inactive store (a preventive control in the client), so it takes a stale session or a direct call. |
| Operational impact | To withdraw the offers, operations must suspend each service through the admin API, which has no CMS page (SYS-F004). |
| Recommendation type | Correct |
| Recommended correction | Refuse service and package creation and activation for a store that is not active or not approved. Exclude such stores' services from the catalogue queries, and refuse submission and acceptance for them. Apply the eligibility rule decided under Q-011. |
| Alternatives | When an administrator deactivates a store, suspend its services (`adminSuspendedAt`) in the same transaction, and lift the suspension on reactivation. |
| Acceptance criteria | A store under review, rejected or deactivated cannot create or activate a service. Its packages are not listed. Submission and acceptance are refused with a stable error code. Reactivation restores listing. |
| Retest requirements | On the non-production backend with fictional accounts: create a service for an approved active store (accepted) and for a store under review (refused); deactivate a store with a listed package (the package disappears; submission is refused). |
| Shared reference | SYS-F017. Flow-specific impact: dry-clean offers and DF-002 customers |
| Status | Draft |

### DF-005-F002 · The dry-clean summary omits the locker statement, and the build holds the drop-off and return windows separately

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-005 · DS-045 · UI-038 · DR-143 |
| Affected actor | Vendor; customers of DF-002 indirectly |
| Preconditions | Dry-clean setup reaches the summary. |
| Reproduction steps | Not reproducible at runtime. Source-derived: open the summary. The rules panel lists four rules, none about lockers. |
| Expected behaviour | Designed (DR-143, approval pending): the summary says a locker is reserved from pickup through the selected return slot. Q-010 asks how a long return slot affects availability. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the rules are service areas, capacity per slot, prices and add-ons, and changes applying to new orders ([`vendor_summary_rule4` service_summary_view.dart:38-43](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L38-L43)). At acceptance, the server reserves for each cycle a MEDIUM compartment at the drop-off locker for the drop-off slot window only. It reserves another at the pick-up locker for the return slot window only ([`ensureReservations` CycleReservationOrchestrator.kt:44-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleReservationOrchestrator.kt#L44-L106)). Nothing holds a compartment between the two windows. The availability service skips compartments that still hold a parcel (DF-007 mechanism). |
| Evidence IDs | DF-005-E005, DF-005-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The build adopted holds per window; the design copy describes a continuous hold and was not carried into the summary. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None directly. The vendor's picture of locker use differs from the build. |
| Business impact | Hypothesis: a continuous hold, as designed, would block a compartment for the whole turnaround of every cycle (up to 720 hours); the built model uses fewer compartments. Not measured. |
| Operational impact | Vendors may assume the drop-off compartment stays reserved after the drop-off window. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide the reservation model under Q-010. Proposed: keep the holds per window and add an accurate rule to the summary in both languages, for example: a locker is reserved for your drop-off window and for the customer's return slot. |
| Alternatives | Build a continuous hold from drop-off through return, at the cost of locker capacity. |
| Acceptance criteria | The summary states the decided reservation model in English and Arabic, and the reservations created at acceptance match it. |
| Retest requirements | Accept a dry-clean request on the non-production backend; compare the reservations created with the summary text. |
| Shared reference | None. DF-007 describes the locker reservation mechanism. |
| Status | Draft |

Shared findings that apply to this flow: [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) and [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) for the app's traffic. [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration) for the `providers` table that V80 references. [SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis) for the missing CMS page for the admin subscription-services API, confirmed by the re-run search (DF-005-E018). [SYS-F007](../SHARED_FINDINGS.md#sys-f007--changes-to-a-vendors-payout-account-take-effect-for-customers-at-once-with-no-verification-audit-trail-or-notice), [SYS-F008](../SHARED_FINDINGS.md#sys-f008--bank-details-are-collected-in-two-unsynchronised-places-with-different-field-sets) and [SYS-F009](../SHARED_FINDINGS.md#sys-f009--bank-field-rules-differ-from-the-bank-board) for the bank block written on every page-1 submission (DR-150). [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts): guests are stopped by the user resolver, but an unverified account that owns a store can set up a service. [SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory) for the package photo upload. Not instances: SYS-F013 (ownership is taken from the token; class C) and SYS-F015 (the service, package and subscription entities carry JPA versions).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-005-R01 | B. Product | Requires Product Decision | Decide and enforce one dry-clean operating model. Capacity: orders per drop-off slot, checked again at acceptance. Return: vendor windows and turnaround, with a customer-chosen return slot and a computed day. Reservation: at acceptance, per window. Turnaround and working days frozen on the request at submission, with the expected return day shown to the customer. | The model is decided in code but open in design; acceptance does not enforce capacity; schedule terms are read live (DF-005-E012, DF-005-E013, DF-005-E011) | Yes: Q-010, CF-012, CF-021 |
| DF-005-R02 | C. UI/UX | Clarify | Align vendor copy with the model in both languages. Capacity: *per slot*. Introduction: dry-clean plan names instead of *Daily, Weekly, Monthly*. Price field: *per pickup*, with an example total. Drop-off section: a drop-off label. Slot length: a hint covering return windows. Summary: plans, included items and the locker rule. Edit mode: an edit message instead of the creation message. | Copy conflicts on setup and summary (DF-005-E001, DF-005-E003, DF-005-E004, DF-005-E005) | Yes: Q-009, CF-001, CF-012, Q-016 for the wording |
| DF-005-R03 | B. Product | Requires Product Decision | Decide whether dry-clean packages carry an included-item quantity and a price per extra item (DR-151). If yes, add the fields and carry them into the DF-002 quote and the DF-006 handover. | The help states it; neither the screens nor the build model it (DF-005-E004, DF-005-E017) | Yes: Q-010, Q-016, Q-021 |
| DF-005-R04 | C. UI/UX | Defer | Build the vendor setup help (UI-151) after Q-010 and Q-021 settle its content, or remove it from the design. | Help content is designed in both languages but absent (DF-005-E015) | Yes: Q-021 |

### DF-005-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: capacity counts accepted orders per drop-off slot. It is checked when the customer validates and submits; pending requests are not counted, and acceptance does not check again. The return leg needs a free locker only. The vendor sets return windows and a per-package turnaround; the customer picks a return slot; return days are computed only at acceptance, from the turnaround and working days at that moment, and rebuilt at resume. Lockers are held per window from acceptance. The vendor sees *Capacity per Day*. Customer help says the customer chooses collection; the design's Arabic help says the vendor does. |
| Intended behaviour | Designed: capacity *per Day* with *Per individual time slot* (DR-039); 24, 48 or 72 hours or custom plus a return slot (DR-043); a locker reserved from pickup through the return slot (DR-143); changes may apply only to new orders (DR-144). No business statement exists. |
| Identified problem | The operating model is open in design and partly unenforced in code. Accepted orders can exceed the vendor's capacity. A turnaround edit changes return days of requests already submitted. Vendor and customer copy describe different models. |
| Supporting evidence (IDs) | DF-005-E003, DF-005-E005, DF-005-E011, DF-005-E012, DF-005-E013, DF-005-E014 |
| Root cause | Unverified: the build settled the model ahead of a product decision; the acceptance step was written without the capacity re-check that the evaluator's comment declares. |
| User impact | Vendors may receive more orders than they declared. Customers may find their return day later than the turnaround shown when they subscribed. |
| Business impact | Hypothesis: over-capacity and late returns lead to rejections, cancellations and complaints. Not measured. |
| Operational impact | Support cannot point to one stated rule when a vendor or customer disputes capacity or return timing. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: capacity is the number of orders per drop-off slot. It is checked when the customer books and again inside acceptance, and acceptance is refused with a clear message when the slot is full. The return leg stays limited by lockers only, unless product sets a return capacity. The vendor sets return windows and the turnaround; the customer picks a drop-off slot and a return slot; the review step shows the expected return day. The turnaround and working days in force at submission are stored on the request and used at acceptance and resume. Lockers are held per window from acceptance, and the summary says so. All copy uses *per slot*, in both languages. |
| Alternatives, with advantages and disadvantages | (a) Add a per-day cap on top of per-slot capacity: more vendor control, but a new field and checks across all slots of a day. (b) Let the vendor set the return time per order at acceptance: vendor flexibility, but customers cannot plan collection, and it needs new vendor UI and customer notices. (c) Keep reading terms live and tell the customer at acceptance: no schema change, but the agreed terms can move. |
| Dependencies and implementation considerations | Q-010, CF-012, CF-021, Q-009. DF-006 owns the acceptance step and DF-002 the customer review. Storing the terms needs columns on the subscription (a migration). DF-005-F002 for the locker copy. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer rejections and complaints about capacity and return timing. Measure accepted orders per slot against capacity, and the share of cycles whose return day differs from the turnaround shown at submission, from the cycle table. |
| Acceptance and retest criteria | Acceptance beyond capacity is refused. A turnaround edit does not change a submitted request's return days. The customer sees the expected return day before submitting. Vendor and customer copy state the same model in both languages. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: capacity unit, return-time ownership, edit policy) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Vendor: windows, slot length, capacity per drop-off slot, turnaround per package"] --> a2["Customer: drop-off and return slot; pending request counts for nothing"]
    a2 --> a3["Vendor accepts: plan rebuilt from current turnaround and days; no capacity check; per-window locker holds"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Vendor: same settings; copy says per slot and per pickup"] --> b2["Customer: drop-off and return slot; expected return day shown; terms stored on the request"]
    b2 --> b3["Vendor accepts: capacity checked again; stored terms used; per-window holds stated in the summary"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-005 (whole flow) | Notes only | Unverified | Partially Collected | DF-005-E002, DF-005-E003, DF-005-E004, DF-005-E005, DF-005-E008, DF-005-E009 | In the source, the chooser, settings, package, summary and creation are built in English and Arabic. Not yet observed in build 19 (no test vendor account or backend). Capacity unit, return-time ownership, reservation timing, effect of edits (Q-010) and plan names (Q-009) remain open. A store that is not active or not approved can still offer the service. |
| `DF-005/DS-042` | Approve | Unverified | Partially Collected | DF-005-E001 | Choosing Dry Cleaning starts the dry-clean setup. The card goes straight to settings; *Learn more* opens the introduction. |
| `DF-005/DS-042/UI-029` | Approve | Unverified | Partially Collected | DF-005-E001 | Two service cards; an enrolled service is greyed and marked *Enrolled*. |
| `DF-005/DS-042/UI-035` | Approve | Unverified | Partially Collected | DF-005-E001 | Dry-clean introduction with benefits and four steps. Its plan chips (*Daily, Weekly, Monthly*) should follow the decided plan names. |
| `DF-005/DS-043` | Approve | Unverified | Partially Collected | DF-005-E001, DF-005-E002, DF-005-E003, DF-005-E015 | *Continue* opens the dry-clean settings. The setup help is not built. |
| `DF-005/DS-043/UI-035` | Approve | Unverified | Partially Collected | DF-005-E001 | *Continue* leads to the dry-clean settings, as designed. |
| `DF-005/DS-043/UI-036` | Approve | Unverified | Partially Collected | DF-005-E002, DF-005-E003 | Opens with the designed title. Plans are on the package page. Windows and capacity depend on Q-010. |
| `DF-005/DS-043/UI-151` | Approve | Missing | Verified | DF-005-E015 | Vendor setup help is not implemented in either language (completed search). Content depends on Q-010 and Q-021. |
| `DF-005/DS-044` | Approve | Unverified | Partially Collected | DF-005-E002, DF-005-E003, DF-005-E006, DF-005-E007, DF-005-E008, DF-005-E010, DF-005-E012 | Settings are validated and saved, then the package page opens. Capacity is counted per drop-off slot; the label says per day (CF-012). Q-010 is open. |
| `DF-005/DS-044/UI-036` | Reject | Unverified | Partially Collected | DF-005-E003, DF-005-E008 | Areas, drop-off and return windows, slot length, days, capacity and bank details. Capacity wording depends on CF-012. |
| `DF-005/DS-044/UI-037` | Approve | Unverified | Partially Collected | DF-005-E004, DF-005-E009 | Care level and turnaround (24 to 96 hours or custom, 1 to 720). The return slot is set with the service. Bounds depend on Q-010. |
| `DF-005/DS-044/UI-151` | Notes only | Missing | Verified | DF-005-E015 | Vendor setup help is not implemented (completed search). |
| `DF-005/DS-045` | Approve | Unverified | Partially Collected | DF-005-E002, DF-005-E004, DF-005-E005, DF-005-E006, DF-005-E013 | The package page leads to the summary, which shows service and return details. No locker statement. Q-010 is open. |
| `DF-005/DS-045/UI-037` | Notes only | Unverified | Partially Collected | DF-005-E004, DF-005-E006 | Package fields, including photo, price, care level, turnaround and plans. The price basis (per pickup) is not shown. |
| `DF-005/DS-045/UI-038` | Notes only | Unverified | Partially Collected | DF-005-E005 | Summary of areas, schedule, capacity and dry-clean details. Plans, included items and the locker rule are missing. |
| `DF-005/DS-046` | Approve | Unverified | Partially Collected | DF-005-E002, DF-005-E005, DF-005-E006, DF-005-E007, DF-005-E009, DF-005-E011, DF-005-E016 | *Create Package* saves the package, shows a success message and returns. No notification is sent. Edit effects depend on Q-010. |
| `DF-005/DS-046/UI-038` | Approve | Unverified | Partially Collected | DF-005-E002, DF-005-E005 | *Create Package* saves the package. The rule on later changes depends on Q-010. |
| `DF-005/DS-046/UI-034` | Approve | Unverified | Partially Collected | DF-005-E005, DF-005-E016 | Success confirmation as designed. The build shows a success message on return, with no notification. |
| `DF-005/UI-030` | Notes only | Unverified | Partially Collected | DF-005-E001 | Breakfast introduction; assessed in DF-004. |
| `DF-005/UI-031` | Notes only | Unverified | Partially Collected | DF-005-E003 | Breakfast settings; assessed in DF-004. Shares the capacity wording issue (CF-012). |
| `DF-005/UI-033` | Notes only | Unverified | Partially Collected | DF-005-E005 | Breakfast summary; assessed in DF-004. |
| `DF-005/UI-032` | Notes only | Unverified | Partially Collected | DF-005-E004 | Breakfast package page; assessed in DF-004. |
| `DF-005/DR-035` | Approve | Unverified | Partially Collected | DF-005-E001 | The dry-clean introduction has benefits and four steps. A store may offer both services. |
| `DF-005/DR-036` | Approve | Unverified | Partially Collected | DF-005-E003, DF-005-E008, DF-005-E011, DF-005-E015 | Service areas are map circles. Requests from outside are refused; listing filters only when a locker location is sent. Area matching is open (Q-010, Q-006). |
| `DF-005/DR-038` | Approve | Unverified | Partially Collected | DF-005-E003, DF-005-E008, DF-005-E013 | The vendor selects working days. Return days move to the next working day. |
| `DF-005/DR-039` | Reject | Unverified | Partially Collected | DF-005-E003, DF-005-E005, DF-005-E012 | Capacity is enforced per drop-off slot when the customer books; the label says per day (CF-012). |
| `DF-005/DR-040` | Approve | Unverified | Partially Collected | DF-005-E003, DF-005-E008, DF-005-E012 | Customers book slots cut from the vendor's windows. Depends on Q-010. |
| `DF-005/DR-041` | Notes only | Unverified | Partially Collected | DF-005-E001, DF-005-E004, DF-005-E009 | Dry clean offers One time, 2 weeks, 1, 2 and 3 months; there is no Daily plan. Names depend on Q-009 and CF-001. |
| `DF-005/DR-042` | Approve | Unverified | Partially Collected | DF-005-E004, DF-005-E006 | The guidance is shown; the format is not enforced. What happens outside the limit is open (Q-022). |
| `DF-005/DR-043` | Notes only | Unverified | Partially Collected | DF-005-E004, DF-005-E009, DF-005-E013 | Presets 24, 48, 72, 96 hours, or custom 1 to 720; the customer picks the return slot. Bounds are open (Q-010). |
| `DF-005/DR-044` | Notes only | Unverified | Partially Collected | DF-005-E002, DF-005-E003, DF-005-E008, DF-005-E009 | Areas, windows and days are editable on the service; plans are edited per package. Effects on existing subscriptions depend on Q-010. |
| `DF-005/DR-045` | Approve | Confirmed Mismatch | Verified | DF-005-E002, DF-005-E005, DF-005-E016 | A success message is shown on return; no success notification is sent. |
| `DF-005/DR-140` | Notes only | Unverified | Partially Collected | DF-005-E004, DF-005-E009 | Name required, up to 100 characters (design counter 50); description optional, up to 200. Depends on Q-016. |
| `DF-005/DR-141` | Notes only | Unverified | Partially Collected | DF-005-E004, DF-005-E005, DF-005-E009, DF-005-E010 | Price is shown in JOD and charged per pickup; add-ons are priced per occurrence. The price basis is open (Q-016). |
| `DF-005/DR-142` | Notes only | Unverified | Partially Collected | DF-005-E003, DF-005-E004, DF-005-E009 | Care level (optional), turnaround (required) and return windows (required) are present. Required fields are open (Q-016). |
| `DF-005/DR-143` | Notes only | Confirmed Mismatch | Verified | DF-005-E005, DF-005-E013 | The summary has no locker statement. Lockers are held for the drop-off window and the return slot separately. Depends on Q-010. |
| `DF-005/DR-144` | Notes only | Unverified | Partially Collected | DF-005-E005, DF-005-E008, DF-005-E009, DF-005-E011, DF-005-E013 | Prices are fixed per request. Turnaround and working days are read again at acceptance and resume. Depends on Q-010. |
| `DF-005/DR-145` | Approve | Unverified | Partially Collected | DF-005-E005, DF-005-E009, DF-005-E011 | Customers see the configured prices; a price edit applies to new requests only. Depends on Q-010 and Q-016. |
| `DF-005/DR-151` | Notes only | Missing | Verified | DF-005-E004, DF-005-E017 | No included-item quantity or extra-item price exists (completed search). Where they belong is open (Q-010, Q-016, Q-021). |
| `DF-005/DR-150` | Notes only | Unverified | Partially Collected | DF-005-E003, DF-005-E008, DF-005-E015 | Bank details are entered within setup and required at creation; the help is not built. Depends on Q-010 and Q-021. |
| `DF-005/DR-053` | Notes only | Unverified | Partially Collected | DF-005-E003, DF-005-E008, DF-005-E015 | The form offers 30 minutes to 4 hours; the help is not built. Depends on Q-010 and Q-021. |

## 15. Remaining limitations

- No runtime evidence. The flow needs sign-in, a vendor account that owns a store, and a backend. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19; equivalence is not assumed (D07). The two findings and the three *Missing* items rest on exact citations and completed searches, with build 19 equivalence unproven.
- Figma is unavailable (D06). The content of nodes 3782:520, 4254:489, 4270:1949, 3814:598, 4241:1972, 4278:549, 4278:873, 5448:1096 and 5448:1097 is known only from the handoff. Whether the snackbar meets the designed banner cannot be judged.
- Upload configuration (size, extension list) and push configuration were not read, because configuration files may hold secrets. The upload behaviour is cited from SYS-E024.
- Not traced: how the global handler maps optimistic-lock failures; whether the app shows server text for 422 errors; the job that expires requests at the approval deadline; whether DF-002 sends a locker location to the catalogue.
- The CMS in use today may differ from the April 2026 snapshot (D08).
- Arabic copy was not reviewed by a native editor. Accessibility (TalkBack, large text) was not exercised.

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
| Flow ID | DF-005 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:34.556Z) |
| Native submission status | Submitted in the explorer and exported natively; 46 records in the flow export |
| Expected scoped decision items | 41 |
| Submitted scoped decision items | 41 |
| Approved count | 20 |
| Rejected count | 2 |
| Notes-only count | 19 |
| Linked questions answered | 2 (Q-009, Q-010) |
| Linked conflicts answered | 3 (CF-001, CF-012, CF-021) |
| Missing review items | 0 |
| Pending management decisions | CF-001, CF-012, CF-021, Q-009, Q-010 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `f0b2d177b2edcd87682833c1f6bf0437169727488f9897d673f98cd69228b70c`) |

### Submission summary

- **Overall engineering assessment.** The dry-clean service setup reuses the breakfast sequence and is clear and implementable at the level of steps: chooser, introduction, settings, package, summary and confirmation. Of the 40 component items, 20 are approved, 2 are rejected and 18 are Notes only; four of those Notes only items are breakfast screens decided in DF-004. The flow as a whole stays Notes only because capacity, return times, locker reservation, plans and edit rules depend on open decisions. Implementation statements are source verified (build 16); no step was observed in build 19.
- **Main strengths.** All five steps exist in the source in English and Arabic, with coverage circles and a locker preview, drop-off and return windows, server validation of zones, slots and turnaround, return days computed from turnaround and working days, and prices fixed on each request.
- **Main concerns.** The capacity limit is stated in two units on the settings page and in DR-039 (rejected). The design does not show where included quantities and extra-item prices are entered (DR-151). In the build the summary omits the locker statement (DF-005-F002), completion is a snackbar with no notification (DF-004-F004), and the setup help is missing.
- **Remaining implementation risks.** A store that is not active or not approved keeps its dry-clean service listed and bookable (DF-005-F001, SYS-F017). Acceptance does not re-check capacity, so accepted orders can exceed the limit (DF-006 context). Turnaround and working-day edits change return days for requests awaiting acceptance and for resumed subscriptions. Every page-1 pass overwrites the payout account at once (SYS-F007).
- **Remaining business decisions.** Q-010 and CF-012 (capacity unit, custom return bounds, reservation model, effect of edits); CF-021 (who selects the return time, and the differing Arabic and English instructions); Q-009 and CF-001 (dry-clean plans); Q-016 (required fields, price basis, extra-item pricing); Q-021 and the vendor banking decisions for the help.
- **Recommended improvements.** The product owner should decide Q-010 with CF-012 and CF-021 first, then the plans and field rules. Engineering should correct DF-005-F001 regardless, align the summary, completion and help with the design once decided, and retest every branch in both languages with a fictional vendor on an isolated environment. Evidence: source verified (build 16); runtime pending; business decision pending: Q-010, Q-009, Q-016, CF-001, CF-012, CF-021.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 13 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-005/DS-043/UI-036` | Notes only | Approve | Arrival on the settings page is clear; the capacity, window and plan questions concern the page content, assessed at DS-044. |
| `DF-005/DS-043/UI-151` | Notes only | Approve | The help's purpose at the start of setup is clear; Figma being unavailable is not a reason to withhold a verdict. Aligned with DF-004. |
| `DF-005/DS-044` | Notes only | Approve | The transition from settings to package is clear; the open capacity and plan questions concern the page content, recorded on UI-036 and the rules. |
| `DF-005/DS-044/UI-036` | Notes only | Reject | The capacity field states two units on one page, a self-contradiction that cannot be built as drawn; aligned with the breakfast settings page in DF-004. |
| `DF-005/DS-044/UI-037` | Notes only | Approve | Arrival on the package form is clear; the open return-time and field questions are assessed at DS-045. |
| `DF-005/DS-045` | Notes only | Approve | The move from package form to summary is clear; the return-time, field and plan questions govern the form content, kept at Notes only on UI-037. |
| `DF-005/DS-046` | Notes only | Approve | Creation from the summary is clear and the cited open questions concern later edits, not creation; aligned with DS-041 in DF-004. |
| `DF-005/DS-046/UI-038` | Notes only | Approve | The confirmation action is clear; the edits rule is assessed at DR-144. Aligned with UI-033 at DS-041 in DF-004. |
| `DF-005/DR-036` | Notes only | Approve | The visibility rule is clear and the matching method does not change it; aligned with DR-036 in DF-004. |
| `DF-005/DR-039` | Notes only | Reject | The rule states two units for one limit; that self-contradiction must change whichever unit Q-010 selects. Aligned with DF-004. |
| `DF-005/DR-040` | Notes only | Approve | The window rule is explicit and independent of the capacity and return-slot decisions under Q-010. |
| `DF-005/DR-042` | Notes only | Approve | The guidance text is clear and the failure handling question does not change it; aligned with DR-042 in DF-004. |
| `DF-005/DR-145` | Notes only | Approve | The statement is true regardless of the post-edit pricing rule, which is assessed at DR-144; aligned with DR-145 in DF-004. |
