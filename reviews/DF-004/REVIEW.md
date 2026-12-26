# DF-004 · Offer a breakfast service: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a vendor with an active store set up a breakfast subscription service (service areas, delivery windows, working days, capacity and bank details) and publish a first package that customers can request in DF-001. |
| Main users | Vendors, in vendor view. Customers see the result in DF-001. Administrators can only suspend a service afterwards, through the admin API. |
| Current implementation | Source-derived only. The dashboard services promotion and the My Services card open a service chooser. The Daily Breakfast card goes straight to a setup wizard; its learn-more pill opens the introduction, whose *Continue* also opens the wizard. Page 1 (service info) is saved on the server as an ACTIVE service when the vendor continues. Page 2 is the package form. Page 3 is the summary, whose *Create Package* saves an ACTIVE package. The app then shows a success snackbar and closes the wizard. The package is listed to customers at once; there is no review step. |
| Main observations | The designed sequence is built, with differences: the summary omits the included items and the plans (DF-004-F009); completion is a snackbar and no notification is sent (DF-004-F004); the UI-151 help does not exist (DF-004-F008). Packages stay listed and bookable after the store is deactivated or sent back to review (DF-004-F001). The price fields do not accept Arabic digits or a comma, and an unreadable add-on price is saved as 0 (DF-004-F002). The server accepts a zero price, any currency and a third decimal that the database rounds (DF-004-F003). Capacity is counted per bookable slot and shared by all the service's packages, while the setup heading says *per Day* (CF-012). Price edits do not change submitted subscriptions. |
| Evidence limitations | Not observed in build 19: the entry needs sign-in, an active vendor account and a backend; runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). Upload and push configuration was not read. Database rounding and exception translation were reasoned from source, not run. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 23 Approve, 2 Reject, 19 Notes only; whole flow Notes only. Draft before revalidation: Mostly consistent with the design in the source but not verified at runtime: items are *Unverified* with *Partially Collected* evidence, except DS-041, UI-034 and DR-045 (*Confirmed Mismatch*) and UI-151 (*Missing*). Design: *Notes only* for the whole flow, DS-039, DS-040 and the items that depend on Q-010, Q-009, CF-001, CF-012 and CF-014; DS-036, DS-037, DS-038, DS-041, UI-029, UI-034, DR-036, DR-037, DR-038, DR-042 and DR-045 are proposed for approval. Nine findings: three High, six Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 6/6 · screen-at-step items 18/18 · rules 20/20 · acceptance criteria 3/3 · linked Q 3 · linked CF 3 · findings 9 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-004 · Offer a breakfast service |
| Domain | Scheduled services |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-004 · `local/workbooks/DF-004.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-004) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Offer a breakfast service. |
| Business area | Scheduled services |
| Actors | Primary: Vendor · others: none |
| Trigger | Open the services promotion on the vendor dashboard. |
| Preconditions | Vendor has access to the service setup area. Implemented: signed in, in vendor view (opened only for an active store, DF-029-E012), and the store has no breakfast service yet. |
| Inputs | Not stated in the ticket. Implemented: page 1, service areas drawn as circles on a map, slot length, delivery windows, working days, capacity per slot and bank details; page 2, package image, name, description, category, price, included items, add-ons and plans. |
| Outputs | Not stated in the ticket. Implemented: an ACTIVE breakfast service with its windows, areas and bank details (after page 1); an ACTIVE first package listed to customers whose locker lies in an area (after page 3); a success snackbar. |
| Completion condition | The dashboard displays Package Created Successfully. Source-derived: a snackbar reads *Package created successfully!...* and the wizard closes to the screen that opened it; no banner (DF-004-F004). Not observed in build 19. |
| Upstream dependencies | None documented. Implementation dependency: an active, approved store (vendor onboarding). |
| Downstream handoffs | DF-001 (linking steps DS-041, DS-004): customers browse and request ACTIVE and SOLD_OUT packages of ACTIVE services. Implementation dependency: DF-006 uses the service's capacity, windows and bank details when the vendor accepts requests. |
| Blocking decision | Branch · Q-010 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-039 exposes the breakfast service settings before package review. | Source-derived: page 1 holds every service setting and must be complete before *Continue*; the package page and the summary follow. Met in the source; not observed in build 19. To verify: a fictional vendor with an approved store on the approved non-production backend, in both languages. | Partially Collected | DF-004-E003, DF-004-E004, DF-004-E005 |
| AC-2 | DS-040 shows package contents and price in the summary. | Source-derived: the summary shows the photo, name, two lines of description, price, add-ons, areas, schedule and capacity, but not the included items or the plans (DF-004-F009). Partly met. To verify: the same session, a package with items and plans. | Partially Collected | DF-004-E007 |
| AC-3 | DS-041 returns to a dashboard with the creation banner. | Source-derived: a success snackbar, then the wizard closes to the screen that opened it (the dashboard, the chooser or Manage Services); no banner and no notification (DF-004-F004). Not met in the source. | Verified | DF-004-E003, DF-004-E018 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). In vendor view the dashboard shows a My Services card and, lower down, a services promotion. The promotion's *Learn More*, and the My Services *start offering* button while the store has no service, open the service chooser. The chooser offers Daily Breakfast (with a *Popular* badge) and Dry Cleaning, and dims a type the store already offers. Tapping the breakfast card replaces the chooser with the setup wizard. Its learn-more pill opens the breakfast introduction instead; *Continue* there replaces the introduction with the wizard. Page 1 collects the service settings and bank details. *Continue* posts the service, which the server saves as ACTIVE, and opens page 2. Page 2 is the package form; *Continue* opens the summary without a server call. On the summary, *Create Package* posts the package, which the server saves as ACTIVE. The app shows a success snackbar and closes the wizard. The package is in the customer catalog from that moment. Later edits go through Manage Services.

```mermaid
flowchart LR
  D["Vendor dashboard (UI-028)"] -- "Services promotion: Learn More" --> C["Service chooser (UI-029)"]
  M["My Services: start offering"] --> C
  C -- "Daily Breakfast card" --> S1["Page 1: service info (UI-031)"]
  C -- "Learn more pill" --> I["Breakfast introduction (UI-030)"]
  I -- "Continue" --> S1
  S1 -- "Continue: POST service, saved ACTIVE" --> S2["Page 2: package form (UI-032)"]
  S2 -- "Continue, no save" --> S3["Page 3: summary (UI-033)"]
  S3 -- "Create Package: POST package, ACTIVE" --> X["Snackbar; wizard closes to its opener"]
  X -. "listed at once" .-> K["Customer catalog (DF-001)"]
  S1 -. "409 if breakfast already exists" .-> E["Error message"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-036 · Open the services offer

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open the services offer |
| Expected system response (Designed) | Vendor dashboard → Service chooser (Canvas annotation) |
| Observed in build 19 | Not observed. The entry is in vendor view, behind sign-in and an active vendor account. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-004 row). |
| Source-derived behaviour (Implemented) | Implemented: the dashboard places My Services and the services promotion card; the promotion's *Learn More* opens the service chooser (DF-004-E001). The My Services card offers *start offering* (to the chooser) until the store has a service, then *Manage Services*; when its list fails to load it keeps *Manage Services* (declared in the code). The chooser reads `GET /api/v1/vendor/subscription-services/services` and marks the types the store already offers (DF-004-E002, DF-004-E009, DF-004-E010). |
| Source-derived reading | Consistent |
| Next state | Service chooser (UI-029). |
| Alternative branches | My Services *start offering*; Manage Services (vendor services entry screen) also links to the chooser. |
| Error scenarios | The services list fails: the chooser marks no type as offered, so a vendor who already offers breakfast can start a new setup that fails at page 1 (DF-004-F006). |
| Screens | UI-028, UI-029 |
| Rules | DR-034, DR-035 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-004-E001, DF-004-E002, DF-004-E009, DF-004-E010 |
| Findings | — |
| Outstanding questions | — (the dashboard's counters and tabs follow CF-011, judged at UI-028) |

### DS-037 · Choose Daily Breakfast

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Choose Daily Breakfast — Breakfast branch |
| Expected system response (Designed) | Service chooser → Breakfast vendor introduction (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (see DS-036; RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: tapping the Daily Breakfast card replaces the chooser with the setup wizard; the introduction opens from the card's learn-more pill (DF-004-E002). A type the store already offers is dimmed and its card is not tappable, but its learn-more pill stays active (DF-004-F006). |
| Source-derived reading | Partly consistent: the introduction exists but is optional; the designed order (chooser, then introduction) is not enforced. |
| Next state | Setup wizard page 1 (card) or breakfast introduction (pill). |
| Alternative branches | Dry Cleaning (DF-005). |
| Error scenarios | Enrolled type reached through the pill (DF-004-F006). |
| Screens | UI-029, UI-030 |
| Rules | DR-035 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-004-E002 |
| Findings | DF-004-F006 |
| Outstanding questions | — |

### DS-038 · Continue

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Continue — A label "swipe left and right" with a two-way arrow sits between the two screens. its meaning is not stated • Vendor starts setup |
| Expected system response (Designed) | Breakfast vendor introduction → Setup Breakfast Service (Canvas annotation) |
| Observed in build 19 | Not observed (see DS-036; RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the introduction shows a headline, a body, four benefits, a four-step *How It Works* list that scrolls horizontally, and *What You Can Offer* chips *Daily Plans*, *Weekly Plans* and *Monthly Plans* (DF-004-E002). *Continue* replaces the introduction with the setup wizard. The bank-transfer help points exist as translation entries, but no screen shows them. No UI-151 help screen exists (DF-004-E019, DF-004-F008). |
| Source-derived reading | Partly consistent: the transition is built; the designed setup help (UI-151) is not. The "swipe left and right" label is read as the horizontally scrolling steps list. |
| Next state | Setup wizard page 1 (UI-031). |
| Alternative branches | System Back returns to the chooser. |
| Error scenarios | The type is already offered (DF-004-F006). |
| Screens | UI-030, UI-031, UI-151 |
| Rules | DR-036 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-004-E002, DF-004-E003, DF-004-E019 |
| Findings | DF-004-F008 |
| Outstanding questions | CF-001 (the introduction's plan chips); Q-010 and Q-021 (UI-151 content) |

### DS-039 · Continue

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Continue — Service settings completed |
| Expected system response (Designed) | Setup Breakfast Service → Create Breakfast Package (Canvas annotation) |
| Observed in build 19 | Not observed (see DS-036; RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: page 1 collects service areas (circles on a map, with a warning when an area reaches no locker), a slot length (chips from 30 minutes to 4 hours), delivery windows, working days, capacity (a stepper from 1, default 5, no maximum, headed *Capacity per Day* with the hint *Per individual time slot*) and bank details (DF-004-E005). *Continue* is enabled only when areas, days, a complete window, capacity and valid bank details are present (DF-004-E003, DF-004-E004). It posts the service; the server requires an owned store, refuses a second breakfast service with 409, and validates 1 to 25 areas, working days 1 to 7, capacity of at least 1, a slot length of 30 to 480 minutes, at least one window, HH:mm with the end after the start, and distinct start times (DF-004-E011). The service is saved ACTIVE with its windows, areas and bank details, then page 2 opens. A second pass after *Previous* updates the same service (PUT). |
| Source-derived reading | Partly consistent: the settings come before the package as designed, but the service is saved and live at this step, before the summary; capacity is counted per slot while the heading says per day (CF-012). |
| Next state | Page 2, package form (UI-032). |
| Alternative branches | *Previous* from page 2 returns here; the next *Continue* updates the service. |
| Error scenarios | Server validation message (for example a window that ends before it starts, which the app does not check); network failure keeps the form; 409 when breakfast already exists (DF-004-F006); leaving after this step is described as losing everything (DF-004-F005); concurrent edits (DF-004-F007). |
| Screens | UI-031, UI-032, UI-151 |
| Rules | DR-036, DR-037, DR-038, DR-039, DR-141, DR-053 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-004-E003, DF-004-E004, DF-004-E005, DF-004-E008, DF-004-E009, DF-004-E010, DF-004-E011, DF-004-E012 |
| Findings | DF-004-F005, DF-004-F007 |
| Outstanding questions | Q-010 and CF-012: capacity per day, per slot or both, and which edits affect existing subscriptions |

### DS-040 · Create Package

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Create Package — Breakfast package configured |
| Expected system response (Designed) | Create Breakfast Package → Breakfast Service Summary (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (see DS-036; RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: page 2 holds the package form: image (required, uploaded at once), name (at most 100), description (at most 200 in the app), category, price (with a JOD suffix, above 0 in the app), included items, add-ons and plan chips *One time*, *2 weeks* and *1 month* (DF-004-E006). The button on this page reads *Continue* and opens the summary without a server call (DF-004-E003). The summary shows the package card (photo, name, two lines of description, price), the areas with the count of lockers covered, working days, windows, capacity *{count} orders per slot* under the label *Capacity per Day*, paid add-ons and four service rules (DF-004-E007). It does not show the included items or the plans (DF-004-F009). |
| Source-derived reading | Partly consistent |
| Next state | Page 3, summary (UI-033). |
| Alternative branches | *Previous* returns to page 1. |
| Error scenarios | Image upload failure: a message and the draft is kept. Arabic digits or a comma in a price (DF-004-F002). A third decimal is accepted and later rounded by the database (DF-004-F003). |
| Screens | UI-032, UI-033 |
| Rules | DR-039, DR-041, DR-042, DR-140, DR-141, DR-142, DR-144, DR-145 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-004-E003, DF-004-E004, DF-004-E006, DF-004-E007, DF-004-E008, DF-004-E009, DF-004-E011, DF-004-E020 |
| Findings | DF-004-F002, DF-004-F003, DF-004-F009 |
| Outstanding questions | Q-009 and CF-001 (plans and their names); CF-014 (sample values and currency per language) |

### DS-041 · Create Package (on the summary)

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Create Package (on the summary) — Vendor also receives a success notification • Creation succeeds |
| Expected system response (Designed) | Breakfast Service Summary → Package Created Successfully (Canvas annotation) |
| Observed in build 19 | Not observed (see DS-036; RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Create Package* posts the package; the server validates it, enforces a unique name per service and saves it ACTIVE with its add-ons (DF-004-E004, DF-004-E011). On success the app shows the snackbar *Package created successfully! Your new service package is now ready to be offered to customers.* and closes the wizard to the screen that opened the flow: the dashboard, the chooser (when started from the introduction) or Manage Services (DF-004-E003). No banner is shown and no notification is sent (DF-004-E018). The package is listed to customers at once, because the catalog lists ACTIVE and SOLD_OUT packages of ACTIVE services (DF-004-E013); it stays listed if the store is later deactivated (DF-004-F001). |
| Source-derived reading | Inconsistent: snackbar instead of the dashboard banner; no notification. |
| Next state | The screen that opened the flow. The package is visible in DF-001. |
| Alternative branches | — |
| Error scenarios | Duplicate name: 409 and a message. Network failure or timeout: a message and the summary stays; a retry after a timeout that the server completed gets 409 for the name, so no duplicate is created. |
| Screens | UI-033, UI-034 |
| Rules | DR-044, DR-045, DR-144, DR-145 |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-004-E003, DF-004-E004, DF-004-E009, DF-004-E010, DF-004-E011, DF-004-E013, DF-004-E014, DF-004-E015, DF-004-E018 |
| Findings | DF-004-F001, DF-004-F004 |
| Outstanding questions | — (Q-010 concerns later edits, not creation) |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-036 | UI-028 | Design 4197:317 | Dashboard "Hi Stars Cake": order counters, My Services › Manage Services, Orders Summary, promos: Primary screen | Approve | Unverified | Partially Collected | DF-004-E001 | Implemented: My Services card and services promotion present, with AI Reels, availability and Deliveries cards. Counters, tabs and Orders Summary are judged in DF-009 under CF-011, which names this screen; the verdict waits for CF-011. Visual equivalence not claimed. |
| DS-036 | UI-029 | Design 3782:520 | "What service do you offer?" — Daily Breakfast (Popular) / Dry Cleaning: Primary screen | Approve | Unverified | Partially Collected | DF-004-E002 | Implemented as `VendorServiceApplyScreen`: two cards, *Popular* on breakfast, enrolled types dimmed. The design role is clear; no linked Q or CF changes it. Not observed in build 19. |
| DS-037 | UI-029 | Design 3782:520 | "What service do you offer?" — Daily Breakfast (Popular) / Dry Cleaning: Primary screen | Approve | Unverified | Partially Collected | DF-004-E002 | The breakfast card opens setup directly; the learn-more pill opens UI-030. The pill stays active for an enrolled type (DF-004-F006). |
| DS-037 | UI-030 | Design 3874:705 | "Offer Breakfast Subscriptions Through 3lababee": benefits, How It Works, Continue: Primary screen | Approve | Unverified | Partially Collected | DF-004-E002 | Implemented as `VendorServiceLearnMoreScreen`: headline, body, four benefits, four steps, *What You Can Offer* chips Daily, Weekly and Monthly Plans, *Continue*. The chips and the step 2 caption (*Users choose daily, weekly, or monthly plans*) conflict with the package plans (CF-001). |
| DS-038 | UI-030 | Design 3874:705 | "Offer Breakfast Subscriptions Through 3lababee": benefits, How It Works, Continue: Primary screen | Approve | Unverified | Partially Collected | DF-004-E002 | *Continue* replaces the introduction with setup. Plan chips wait for CF-001. |
| DS-038 | UI-031 | Design 4216:699 | "Setup Breakfast Service" step 1 Service Info: service areas, time slots, working days, capacity: Primary screen | Approve | Unverified | Partially Collected | DF-004-E003, DF-004-E005 | Page 1 of the wizard opens on arrival. Capacity wording waits for CF-012 and Q-010. |
| DS-038 | UI-151 | Design 5448:1096, Design 5448:1097 | "Breakfast – How to Set Up" and "Dry Clean – How to Set Up", English and Arabic: Help content | Approve | Missing | Verified | DF-004-E019 | No help screen, sheet or text exists (completed search, DF-004-E019; DF-004-F008). Design content is known only from the node's layer name; the verdict needs the full text (Q-010, Q-021 for the slot choices). |
| DS-039 | UI-031 | Design 4216:699 | "Setup Breakfast Service" step 1 Service Info: service areas, time slots, working days, capacity: Primary screen | Reject | Unverified | Partially Collected | DF-004-E004, DF-004-E005, DF-004-E008 | Areas map with locker warning, slot length chips, windows, working days, capacity stepper (*Capacity per Day*, *Per individual time slot*), bank details, *You're in control* panel. *Continue* saves the service. Capacity basis open (CF-012, Q-010). |
| DS-039 | UI-032 | Design 4252:492 | "Create Package" step 2 (breakfast): image, name, description, price, included items, add-ons, plans: Primary screen | Approve | Unverified | Partially Collected | DF-004-E006 | Opens after page 1 is saved. The design shows a dry-clean sample name (CF-014); plans wait for CF-001 and Q-009. |
| DS-039 | UI-151 | Design 5448:1096, Design 5448:1097 | "Breakfast – How to Set Up" and "Dry Clean – How to Set Up", English and Arabic: Help content | Notes only | Missing | Verified | DF-004-E019 | As at DS-038. |
| DS-040 | UI-032 | Design 4252:492 | "Create Package" step 2 (breakfast): image, name, description, price, included items, add-ons, plans: Primary screen | Notes only | Unverified | Partially Collected | DF-004-E006, DF-004-E020 | Implemented as `VendorPackageForm`. Name capped at 100 (design counter 50, DR-140); description 200 in the app only; price field without the shared pricing formatter (DF-004-F002). |
| DS-040 | UI-033 | Design 4233:1154 | Breakfast "Service Summary … before activation". Important Service Rules. Create Package: Primary screen | Notes only | Unverified | Partially Collected | DF-004-E007, DF-004-E008 | Implemented as `ServiceSummaryView`; subtitle *Review your service details before activation*; four rules. Omits included items and plans (DF-004-F009). Capacity label waits for CF-012. |
| DS-041 | UI-033 | Design 4233:1154 | Breakfast "Service Summary … before activation". Important Service Rules. Create Package: Primary screen | Approve | Unverified | Partially Collected | DF-004-E003, DF-004-E007 | *Create Package* posts the package. Rule 4 (edits apply to new orders) waits for Q-010. |
| DS-041 | UI-034 | Design 4278:549, Design 4278:873 | Dashboard with banner "Package Created Successfully!": State variant | Approve | Confirmed Mismatch | Verified | DF-004-E003, DF-004-E018 | The banner state is clear (CF-011 affects only the dashboard's counters, judged at UI-028). Implemented: a snackbar, then the wizard closes to its opener; no banner on the dashboard (DF-004-F004). |
| — | UI-036 | Design 4270:1949 | "Setup your Dry Clean Service" step 1: areas, pickup & delivery time window, working days, capacity, plans: Primary screen | Notes only | Unverified | Partially Collected | DF-004-E004, DF-004-E005 | Dry-clean branch of the shared wizard; judged in DF-005. In DF-004 it is context only. |
| — | UI-037 | Design 3814:598 | Dry clean "Create Package": service type, estimated return time, return time slot: Primary screen | Notes only | Unverified | Partially Collected | DF-004-E006 | Shared package form with dry-clean fields; judged in DF-005. |
| — | UI-038 | Design 4241:1972 | Dry clean "Service Summary". Important Service Rules. Create Package: Primary screen | Notes only | Unverified | Partially Collected | DF-004-E007 | Shared summary with a dry-clean details card; judged in DF-005. |
| — | UI-035 | Design 4254:489 | "Offer Laundry & Dry Cleaning Services 3lababee": benefits, How It Works, Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-004-E002 | Same introduction screen with the dry-clean text set; judged in DF-005. |

### Screen observations

No screenshot exists for this flow. The notes below are source-derived (Implemented) and unverified at runtime.

- **Language.** Every setup, package and summary string has English and Arabic entries (DF-004-E008). The currency is shown as the code *JOD* in both languages (CF-014). Right-to-left layout was not observed.
- **Progress.** The page indicator lists two steps (*Service Info*, *Package*) while the wizard has three pages; the summary has no step label (DF-004-E003).
- **Feedback.** A full-screen loading mask during each save; errors as snackbars; success as a snackbar (DF-004-F004). *Continue* and *Create Package* are disabled, without a reason on the field, until the page is complete.
- **Leaving.** System Back and the app-bar back open a leave dialog whenever data is entered; its text is wrong after page 1 has been saved (DF-004-F005).
- **Manage Services.** The service card shows the raw status value (for example *ACTIVE* or *INACTIVE*) in a green badge in both languages, and the package card labels deactivation *Delete* with a bin icon (DF-004-E021; Q-023).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-034 · The vendor dashboard shows four order counters, a My Services card ("Manage Services"), an Orders Summary (Delivered, Cancelled, Returned, Delivery Failed) and two promos.

| Field | Value |
|---|---|
| Requirement | The vendor dashboard shows four order counters, a My Services card ("Manage Services"), an Orders Summary (Delivered, Cancelled, Returned, Delivery Failed) and two promos. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens the dashboard. Product decisions in the handoff: dashboard tab set, Q-018, Q-022. |
| Enforced at | Client (dashboard layout) |
| Implementation behaviour | Implemented: the dashboard shows the order counters, the My Services card, a vendor availability card, a Deliveries entry, the completed-orders list and two promotions (AI Reels and services) (DF-004-E001). The counters and the Orders Summary are assessed in [DF-009](../DF-009/REVIEW.md) (DR-034 there): no *Returned* entry; availability and Deliveries cards added (CF-011). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | When the services list fails, My Services keeps *Manage Services*. |
| Consistency | As DF-009. DF-004 adds only that both service entries exist. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E001 |
| Rationale | Consistent with DF-009: CF-011 and Q-018 decide the counters, tabs and entries. The service entries this flow needs are present. |
| Findings | — |

### DR-035 · A vendor may offer Daily Breakfast or Dry Cleaning. Each has an introduction with benefits and a four-step "How It Works".

| Field | Value |
|---|---|
| Requirement | A vendor may offer Daily Breakfast or Dry Cleaning. Each has an introduction with benefits and a four-step "How It Works". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor chooses which service to offer. Product decision in the handoff: "Can the same vendor offer both services?" (Q-018). |
| Enforced at | Client (chooser and introduction); server and database (one service per type per store) |
| Implementation behaviour | Implemented: the chooser offers both services; each introduction has four benefits and four steps (DF-004-E002). A store may hold one service of each type: the server refuses a second one with 409 and the table has a unique provider and type constraint (DF-004-E011, DF-004-E012). One vendor can therefore offer both. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | An enrolled type can still be reached through the learn-more pill (DF-004-F006). |
| Consistency | Client and server agree on one service per type. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E002, DF-004-E011, DF-004-E012 |
| Rationale | The open product question whether one vendor may offer both services bears directly on the rule's "or". The build allows both. |
| Findings | DF-004-F006 |

### DR-036 · The vendor setup instructions say packages are shown to customers whose lockers lie in the selected service areas.

| Field | Value |
|---|---|
| Requirement | The vendor setup instructions say packages are shown to customers whose lockers lie in the selected service areas. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Vendor and customer; when Vendor defines the service area. Product decision in the handoff: "How are locker locations matched to a service area?" (Q-010, Q-006). |
| Enforced at | Server (catalog coverage); client (copy) |
| Implementation behaviour | Implemented: the vendor draws 1 to 25 circles (radius 200 m to 100 km). The customer catalog lists the packages of services whose circles contain the customer's locker location. Page 1 warns when an area reaches no locker, the summary states the number of lockers covered, and summary rule 1 reads *Customers will only see selected service areas.* (DF-004-E005, DF-004-E007, DF-004-E011, DF-004-E013). Package detail is returned by ID whatever the area; booking is checked at validation (DF-004-E013). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Removed areas are deleted at once; existing subscriptions keep their locker (Q-010). |
| Consistency | Client copy and server coverage agree. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E005, DF-004-E007, DF-004-E011, DF-004-E013 |
| Rationale | The rule is clear. Matching by locker coordinates inside drawn circles is an implementation choice. Q-010 (capacity and edits) and Q-006 (delivery routes) do not change who sees the package. |
| Findings | — |

### DR-037 · For breakfast the vendor defines one or more delivery time slots.

| Field | Value |
|---|---|
| Requirement | For breakfast the vendor defines one or more delivery time slots. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Breakfast set-up. Product decision in the handoff: "Where does the vendor select delivery-slot duration?" (Q-010, Q-021). |
| Enforced at | Client and server |
| Implementation behaviour | Implemented: the vendor enters one or more windows; breakfast windows are sent as delivery slots and the server requires at least one (DF-004-E004, DF-004-E011). Each window is cut into bookable slots of the chosen length (default 120 minutes; app chips 30 to 240; server 30 to 480), and the customer books a slot, not the whole window (DF-004-E005, DF-004-E012). Removed windows are deactivated, not deleted. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | The app does not check that a window ends after it starts; the server refuses it. Overlapping windows with different start times are accepted. |
| Consistency | Client and server agree; the server adds the end-after-start check. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E004, DF-004-E005, DF-004-E011, DF-004-E012 |
| Rationale | The rule is clear and suits the step. Where the slot length is chosen is proposed in Q-010 (on the same page, as built); it does not change that the vendor defines one or more windows. |
| Findings | — |

### DR-038 · The vendor selects working days.

| Field | Value |
|---|---|
| Requirement | The vendor selects working days. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor sets a service schedule. Product decision in the handoff: Q-010. |
| Enforced at | Client and server |
| Implementation behaviour | Implemented: day chips on page 1; at least one day in the app and on the server (ISO 1 to 7) (DF-004-E005, DF-004-E011). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A later change of days applies at once (Q-010). |
| Consistency | Client and server agree. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E005, DF-004-E011 |
| Rationale | The rule is clear. Q-010 governs later edits, not the selection itself. |
| Findings | — |

### DR-039 · Setup reads “Capacity per Day” with “Per individual time slot” beneath it. The summary calls it “Capacity per Slot”.

| Field | Value |
|---|---|
| Requirement | Setup reads “Capacity per Day” with “Per individual time slot” beneath it. The summary calls it “Capacity per Slot”. |
| Supporting evidence | Handoff: Uncertain interpretation · Business policy · validation · Approval pending; actor Vendor; when Vendor sets service capacity. Product decision in the handoff: "Should capacity be counted per day, per time slot, or against both limits?" (Q-010). Nodes 4216:977, 4216:980, 4233:1368 (CF-012). |
| Enforced at | Client (copy); server (counting) |
| Implementation behaviour | Implemented: the setup heading reads *Capacity per Day* with *Max Orders* and the hint *Per individual time slot* (Arabic: *السعة اليومية*, *لكل فترة زمنية*). The summary row is labelled *Capacity per Day* with the value *{count} orders per slot* (DF-004-E005, DF-004-E007, DF-004-E008). The server counts capacity per bookable slot occurrence (date and slot start), shared by all packages of the service, against subscriptions from vendor acceptance to the end (cycles holding reservations, PAYMENT_REQUIRED to ACTIVE); there is no daily cap (DF-004-E013). Minimum 1 in the app, the server and the database; no maximum. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Requests waiting for vendor approval do not use capacity until accepted. |
| Consistency | The setup copy matches the design; the summary label differs from the design's *Capacity per Slot*; the counting is per slot. |
| Design decision | Reject |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E005, DF-004-E007, DF-004-E008, DF-004-E013 |
| Rationale | CF-012 and Q-010 are open. The proposed answer (per slot, labelled *Capacity per slot*) matches the server. |
| Findings | — |

### DR-041 · The vendor selects which plans to offer: Daily, 2 Weeks, 1 Month.

| Field | Value |
|---|---|
| Requirement | The vendor selects which plans to offer: Daily, 2 Weeks, 1 Month. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Service set-up. Product decision in the handoff: "Which vendor plans correspond to customer plan names?" (Q-009, Q-021). |
| Enforced at | Client and server |
| Implementation behaviour | Implemented: plan chips *One time*, *2 weeks* and *1 month* (stored ONE_TIME, TWO_WEEKS, ONE_MONTH); at least one is required in the app and on the server; the server refuses any other name, case-sensitively (DF-004-E006, DF-004-E011, DF-004-E012). ONE_TIME means one delivery on each selected day in the first week (DF-004-E013). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Three plans as designed; the first is labelled *One time* rather than *Daily*; the introduction says Daily, Weekly and Monthly (CF-001). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E006, DF-004-E011, DF-004-E012, DF-004-E013 |
| Rationale | Q-009 and CF-001 are open: the plan names differ across the vendor, customer and help screens. |
| Findings | DF-004-F009 |

### DR-042 · Package image guidance specifies JPG or PNG up to 5 MB.

| Field | Value |
|---|---|
| Requirement | Package image guidance specifies JPG or PNG up to 5 MB. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Vendor; when Create Package / Creating a package. Product decision in the handoff: "Which image fields are required and what happens when the upload falls outside the specified format or limit?" (Q-016, Q-022). |
| Enforced at | Client (hint, picker); server (generic upload; photo required) |
| Implementation behaviour | Implemented: the form shows *JPG, PNG up to 5MB* (Arabic equivalent). The picker compresses the image (quality 85) and uploads it at once through the generic upload with directory `docs`; the app checks neither type nor size (DF-004-E004, DF-004-E008, DF-004-E009). The upload's size limit and extension list are recorded in SYS-E024 and come from configuration not read here; the list is wider than JPG and PNG ([SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory)). The server requires a non-blank photo URL but accepts any URL (DF-004-E011). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Upload failure: a message, and the draft keeps its previous image. |
| Consistency | Hint present; enforcement is wider than the hint. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E004, DF-004-E008, DF-004-E009, DF-004-E011 |
| Rationale | The guidance is explicit and fits the step. Requiredness (built: required) and failure handling belong to Q-016, which does not change the guidance. |
| Findings | — |

### DR-043 · The dry-clean setup offers 24, 48 or 72 hours or a custom return duration and a return slot.

| Field | Value |
|---|---|
| Requirement | The dry-clean setup offers 24, 48 or 72 hours or a custom return duration and a return slot. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Dry-clean package / Vendor configures a dry-clean package. Product decision in the handoff: "What bounds apply to a custom return duration?" |
| Enforced at | Client and server (dry-clean branch) |
| Implementation behaviour | Implemented, as it touches breakfast: the server refuses a return duration on a breakfast package (`turnaroundProblems`, DF-004-E011). The dry-clean behaviour is assessed in DF-005. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Not applicable to the breakfast branch. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E011 |
| Rationale | Flow-level context only in DF-004; the verdict belongs to DF-005. |
| Findings | — |

### DR-044 · The vendor can edit areas, time windows and plans.

| Field | Value |
|---|---|
| Requirement | The vendor can edit areas, time windows and plans. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor edits an active service. Product decision in the handoff: "Which edits affect existing subscriptions?" (Q-010). |
| Enforced at | Client (Manage Services); server |
| Implementation behaviour | Implemented: Manage Services opens the wizard in edit mode (one page; *Save* sends PUT), and each package has an edit screen (PUT) (DF-004-E003, DF-004-E021). Areas, windows, days, capacity, slot length and bank details can change; plans change per package. The server applies edits at once, without checking pending or active subscriptions: removed windows are deactivated, removed areas deleted, removed add-ons deactivated (DF-004-E011). Submitted subscriptions keep their quoted price and add-on prices, and accepted ones keep the cycles created at acceptance; requests still waiting are re-planned at acceptance against the current settings (DF-004-E014). The page 1 panel says *You can update your service areas, time window, and plans anytime from your dashboard.* |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A service suspended by an administrator cannot be set ACTIVE by the vendor (`SERVICE_SUSPENDED_BY_ADMIN`). The app offers no service-level pause (status is not sent); per-package *Sold out* and deactivation exist. |
| Consistency | Edit rights match the rule. The effect on existing subscriptions is undecided (Q-010). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E003, DF-004-E011, DF-004-E014, DF-004-E021 |
| Rationale | Q-010 must decide which edits affect existing subscriptions before the rule can be approved. |
| Findings | DF-004-F005, DF-004-F007 |

### DR-045 · Pressing "Create Package" on the summary returns the vendor to the dashboard, shows a success banner and sends a success notification.

| Field | Value |
|---|---|
| Requirement | Pressing "Create Package" on the summary returns the vendor to the dashboard, shows a success banner and sends a success notification. |
| Supporting evidence | Handoff: Explicit design text · Business policy · operational notification · Approval pending; actor Vendor; when Package created / Creation succeeds. Note 4278:843; nodes 4278:549 and 4278:873. Product decision in the handoff: Q-018. |
| Enforced at | Client (completion); server (no notification) |
| Implementation behaviour | Implemented: a success snackbar, then the wizard closes to its opener (the dashboard, the chooser or Manage Services) (DF-004-E003). The setup service has no notification dependency and the push catalogue has no service or package creation event; the dashboard has no creation banner (completed search, DF-004-E018). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Return partly as designed; banner and notification absent. |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-004-E003, DF-004-E018 |
| Rationale | The rule is explicit; Q-018 (navigation and promotion entries) does not change it. Basis: source-derived; build 19 equivalence unproven. |
| Findings | DF-004-F004 |

### DR-140 · The package-name and description counters show limits of 50 and 200. Requiredness is unclear.

| Field | Value |
|---|---|
| Requirement | The package-name and description counters show limits of 50 and 200. Requiredness is unclear. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Create Package. Product decision in the handoff: "Which package fields are required?" (Q-016, Q-022). |
| Enforced at | Client (counters); server (name only) |
| Implementation behaviour | Implemented: the name is required and capped at 100 in the app and on the server, and must be unique within the service (409); the description is optional and capped at 200 in the app only; the server stores it in a text column with no limit (DF-004-E006, DF-004-E011, DF-004-E012). Image, price and a plan are also required. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A direct call can store a longer description (DF-004-F003). |
| Consistency | Description limit as designed in the app; name limit 100 rather than 50. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E006, DF-004-E011, DF-004-E012 |
| Rationale | Requiredness and the name limit are undecided in the design (Q-016, Q-022); the build's 100 is a backend contract choice. |
| Findings | DF-004-F003 |

### DR-141 · Price is displayed in JOD. Breakfast setup includes contents and optional priced add-ons.

| Field | Value |
|---|---|
| Requirement | Price is displayed in JOD. Breakfast setup includes contents and optional priced add-ons. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Create Package / Breakfast package setup. Product decision in the handoff: "Are add-on prices per delivery or per subscription?" (Q-016, Q-022). |
| Enforced at | Client (JOD suffix, fields); server and database (price per delivery, two decimals) |
| Implementation behaviour | Implemented: the price field shows the code *JOD* in both languages; included items are a list; add-ons have a name and a price per delivery occurrence (DF-004-E006). The server stores the package and add-on prices per delivery occurrence with two decimals; the quote is occurrences × (price + selected add-ons) (DF-004-E012, DF-004-E014). The currency defaults to JOD, but the server accepts any non-blank code (DF-004-F003). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Arabic digits or a comma in a price (DF-004-F002); a third decimal is rounded (DF-004-F003). |
| Consistency | JOD in the app; open on the server. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E006, DF-004-E011, DF-004-E012, DF-004-E014 |
| Rationale | CF-014 (currency and sample values per language) and the add-on price basis (Q-009 here; Q-016) are open. |
| Findings | DF-004-F002, DF-004-F003 |

### DR-142 · Dry-clean setup includes service type, estimated return time and a return slot.

| Field | Value |
|---|---|
| Requirement | Dry-clean setup includes service type, estimated return time and a return slot. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Create Package |
| Enforced at | Client and server (dry-clean branch) |
| Implementation behaviour | Implemented: the shared package form shows the dry-clean fields only for a dry-clean service; the summary adds a dry-clean details card (DF-004-E006, DF-004-E007). Assessed in DF-005. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Not applicable to the breakfast branch. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E006, DF-004-E007 |
| Rationale | Linked to DS-040 through the shared form; the verdict belongs to DF-005. |
| Findings | — |

### DR-143 · The dry-clean summary says a locker is reserved from pickup through the selected return slot.

| Field | Value |
|---|---|
| Requirement | The dry-clean summary says a locker is reserved from pickup through the selected return slot. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Dry-clean package / Dry-clean package configured |
| Enforced at | Client (dry-clean summary) |
| Implementation behaviour | Implemented: the summary shows the same four rules for both service types (DF-004-E007); whether the dry-clean summary states the reservation is assessed in DF-005. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Not applicable to the breakfast branch. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E007 |
| Rationale | Flow-level context only in DF-004; the verdict belongs to DF-005. |
| Findings | — |

### DR-144 · Changes to an active service may apply only to new orders. The affected settings are unspecified.

| Field | Value |
|---|---|
| Requirement | Changes to an active service may apply only to new orders. The affected settings are unspecified. |
| Supporting evidence | Handoff: Uncertain interpretation · Business policy · service behavior · Approval pending; actor Vendor; when After activation / Vendor edits an active service. Product decision in the handoff: "Which active-service settings apply only to future orders?" (Q-010). |
| Enforced at | Client (summary rule 4); server and database (snapshots, persisted cycles) |
| Implementation behaviour | Implemented: summary rule 4 reads *Changes after active subscriptions may only apply to new orders.* (DF-004-E007). The quote and add-on prices are stored on the subscription at submission, and accepted subscriptions keep the cycles created at acceptance, so price, add-on and schedule edits do not rewrite them (DF-004-E014). Requests still waiting are re-planned at acceptance against the current settings. A change of slot length re-cuts every window, and capacity is counted by slot start; its effect on live subscriptions is unverified (DF-004-E011, DF-004-E013). The app warns about existing subscriptions only when a package is deactivated (DF-004-E021). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Capacity can be lowered below current bookings; it then blocks new bookings only. |
| Consistency | Largely consistent with the rule's direction; the settings concerned are undecided. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E007, DF-004-E011, DF-004-E013, DF-004-E014, DF-004-E021 |
| Rationale | Q-010 is open. The proposed answer states which settings apply to new requests only. |
| Findings | — |

### DR-145 · The summary states that customers see the vendor’s configured prices and add-ons.

| Field | Value |
|---|---|
| Requirement | The summary states that customers see the vendor’s configured prices and add-ons. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor; when After activation / Package review. Product decision in the handoff: "Which price applies when the vendor edits an active package?" (Q-010, Q-016). |
| Enforced at | Client (summary rule 3); server (catalog, quote) |
| Implementation behaviour | Implemented: summary rule 3 reads *Prices and add-ons will appear to customers as shown.* (DF-004-E007). The customer catalog and package detail return the package price, currency, plans, included items and active add-ons; the server computes the quote and stores it at submission (DF-004-E013, DF-004-E014). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A price typed with a third decimal is rounded by the database (DF-004-F003); an unreadable add-on price becomes 0 (DF-004-F002). |
| Consistency | Consistent for prices stored as entered. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E007, DF-004-E013, DF-004-E014 |
| Rationale | Which price applies after an edit of an active package is open under Q-010 (proposed: new requests only, as built). |
| Findings | DF-004-F002, DF-004-F003 |

### DR-151 · Dry-clean package setup specifies included item quantity and additional-item pricing.

| Field | Value |
|---|---|
| Requirement | Dry-clean package setup specifies included item quantity and additional-item pricing. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Service settings completed |
| Enforced at | Client and server (dry-clean branch) |
| Implementation behaviour | Implemented: the shared package form carries a dry-clean section; assessed in DF-005 (DF-004-E006). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Not applicable to the breakfast branch. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E006 |
| Rationale | Flow-level context only in DF-004; the verdict belongs to DF-005. |
| Findings | — |

### DR-150 · The vendor setup help includes providing bank transfer details. An entry into the separate bank form is unverified.

| Field | Value |
|---|---|
| Requirement | The vendor setup help includes providing bank transfer details. An entry into the separate bank form is unverified. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Vendor follows the written setup instructions. Product decision in the handoff: "At what stage does the vendor supply transfer details?" (Q-010, Q-021). Summarized in [VENDOR_BANKING.md](../VENDOR_BANKING.md). |
| Enforced at | Client (inline form); server (bank details required at creation) |
| Implementation behaviour | Implemented: bank details are collected inline on page 1 and are required before *Continue*; the server requires them when the service is created (DF-004-E005, DF-004-E011). The help text that mentions bank transfer exists only as unused translation entries, and no UI-151 help exists (DF-004-E002, DF-004-E019). Setup does not open the separate bank board (SYS-F008). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Every service edit resends the bank block, which replaces the stored details at once ([SYS-F007](../SHARED_FINDINGS.md#sys-f007--changes-to-a-vendors-payout-account-take-effect-for-customers-at-once-with-no-verification-audit-trail-or-notice)). |
| Consistency | Bank details collected during setup, as the help implies; the help itself is missing. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E002, DF-004-E005, DF-004-E011, DF-004-E019 |
| Rationale | The help's content is known only from a layer name, and the stage at which transfer details are supplied depends on Q-021 and the bank decisions (Q-017, CF-025). |
| Findings | DF-004-F008 |

### DR-053 · Vendor help lists delivery slot duration choices from 30 minutes to four hours.

| Field | Value |
|---|---|
| Requirement | Vendor help lists delivery slot duration choices from 30 minutes to four hours. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Vendor reads service setup instructions. Product decision in the handoff: "Which slot-duration choices should appear in the setup form?" (Q-010, Q-021). |
| Enforced at | Client (chips); server (range) |
| Implementation behaviour | Implemented: page 1 offers chips for 30, 60, 90, 120, 180 and 240 minutes; the server accepts 30 to 480 (DF-004-E005, DF-004-E011). No help text lists the choices (DF-004-E019). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | — |
| Consistency | Choices match the stated range; the help is missing. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-004-E005, DF-004-E019 |
| Rationale | The help content is not fully known, and the choice set is open under Q-021. |
| Findings | DF-004-F008 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Vendors can publish a breakfast service without platform involvement, which supports supply growth. Customers pay the vendor directly by bank transfer; no fee or commission appears in the subscription-services source, and the design states none. Trust risks: no platform review before customers see a package (R01); packages of a store the platform took offline stay sellable; prices can be stored differently from what the vendor typed. | DF-004-E011, DF-004-E013, DF-004-E014, DF-004-E015 | DF-004-F001, DF-004-F002, DF-004-F003, DF-004-R01 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The designed steps are built in a three-page wizard. Differences: the introduction is optional; the service is saved and live after page 1; completion is a snackbar; the help is missing; the summary omits contents and plans. Open: capacity basis and edit rules (Q-010), plan durations and names (Q-009, CF-001), review before publication, and a service-level pause (API only). DF-001 sees ACTIVE and SOLD_OUT packages of ACTIVE services; DF-006 consumes capacity at acceptance. | DF-004-E002, DF-004-E003, DF-004-E007, DF-004-E013, DF-004-E019 | DF-004-F004, DF-004-F008, DF-004-F009, DF-004-R02, DF-004-R03 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | A guided wizard with completeness gating, a leave confirmation, a locker-coverage warning and a slot preview. Avoidable effort or error: Arabic digits in a price block creation or zero an add-on; messages misstate what was saved; an enrolled vendor can fill page 1 only to be refused; the capacity heading says per day; the progress indicator shows two steps for three pages; Manage Services shows the raw status value. Accessibility was not exercised. | DF-004-E002, DF-004-E003, DF-004-E005, DF-004-E006, DF-004-E021 | DF-004-F002, DF-004-F005, DF-004-F006, CF-012, Q-023 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | The acting user comes from the session principal and every service and package call checks ownership; one service per type is enforced by the service and a unique constraint; windows and add-ons are deactivated rather than deleted; quotes are server-computed and snapshotted. Weaknesses: store status not read; package validation weaker than the app and than product pricing; the JPA version is not part of the edit contract and a conflict becomes 500; overlapping windows accepted. Traffic is subject to SYS-F001 and SYS-F002; V80 references the `providers` table outside Flyway (SYS-F003); the photo goes through the generic upload (SYS-F014). | DF-004-E010, DF-004-E011, DF-004-E012, DF-004-E014, DF-004-E015, DF-004-E017 | DF-004-F001, DF-004-F003, DF-004-F007, SYS-F001, SYS-F002, SYS-F003, SYS-F014 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Operations have no CMS page to list, review, suspend or reactivate services and packages; suspension is an admin API call only (SYS-F004). After a suspension the vendor sees *INACTIVE* with no reason. No creation notification leaves a record in the vendor's inbox. Bank detail changes made through service edits take effect at once (SYS-F007). | DF-004-E016, DF-004-E018, DF-004-E021 | SYS-F004, SYS-F007, DF-004-F004, DF-004-R01 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Tie publication to store eligibility and, if product wants it, to a light platform review visible in the CMS; and show the vendor, before saving an edit, how many pending and active subscriptions it affects. | DF-004-E011, DF-004-E013, DF-004-E014, DF-004-E016 | DF-004-R01, DF-004-R02 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The entry needs sign-in with an active vendor account and a backend; the isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-004). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Vendor view, dashboard services promotion card (*Learn More*). Second entry: the My Services *start offering* button while the store has no service. |
| Evidence still needed | On the approved non-production backend, with a fictional vendor account and an approved store: the chooser, introduction, three wizard pages and completion in English and Arabic; a price and an add-on price typed with Arabic digits and with three decimals; leaving after page 1; the learn-more path for an enrolled type; an image upload failure; an edit of capacity and windows with a pending and an active subscription; the catalog after the store is deactivated; two devices editing the same service. |

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-036 to DS-041 | Figma | Unverified: Figma unavailable (D06); nodes 4197:317 (UI-028), 3782:520 (UI-029), 3874:705 (UI-030), 4216:699 (UI-031), 4252:492 (UI-032), 4233:1154 (UI-033), 4278:549 and 4278:873 (UI-034), 5448:1096 and 5448:1097 (UI-151) kept | — | — | Two transitions are inferred in the design | — |
| DS-036 to DS-041 | APK | Unverified: not reachable without a backend and a vendor account; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-036 | Flutter | [`ServicesPromoCard` vendor_dashboard_screen.dart:56-66](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart#L56-L66) | `ServicesPromoCard` | 56-66 | My Services and the services promotion on the dashboard | DF-004-E001 |
| DS-036 | Flutter | [`vendorServiceApplyScreen` services_promo_card.dart:12-23](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/services_promo_card.dart#L12-L23) | `vendorServiceApplyScreen` | 12-23 | The promotion opens the chooser | DF-004-E001 |
| DS-036 | Flutter | [`_hasServices` my_services_card.dart:13-29](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/my_services_card.dart#L13-L29) | `_hasServices` | 13-29 | Declared intent: start offering until a service exists; a load failure keeps Manage Services | DF-004-E001 |
| DS-036 | Flutter | [`_buildStartOfferingCard` my_services_card.dart:73-89](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/my_services_card.dart#L73-L89) | `_buildStartOfferingCard` | 73-89 | Manage Services or start offering | DF-004-E001 |
| DS-036 | Flutter | [`_load` vendor_service_apply_screen.dart:38-50](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L38-L50) | `_load` | 38-50 | Marks offered types; on failure none | DF-004-E002 |
| DS-036 | API | [`getVendorSubscriptionServices` alababee_api.dart:1474-1475](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1474-L1475) | `getVendorSubscriptionServices` | 1474-1475 | GET vendor services. Traffic subject to SYS-F001 and SYS-F002 | DF-004-E009 |
| DS-036 | Backend | [`listServices` VendorSubscriptionServiceController.kt:44-47](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionServiceController.kt#L44-L47) | `listServices` | 44-47 | The caller's services | DF-004-E010 |
| DS-037 | Flutter | [`_openSetup` vendor_service_apply_screen.dart:136-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L136-L142) | `_openSetup` | 136-142 | Breakfast card opens setup; pill opens the introduction | DF-004-E002 |
| DS-037 | Flutter | [`_openLearnMore` vendor_service_apply_screen.dart:52-66](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L52-L66) | `_openLearnMore` | 52-66 | Introduction pushed; setup replaces the chooser | DF-004-E002 |
| DS-037 | Flutter | [`onTap` vendor_service_apply_screen.dart:200-206](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L200-L206) | `onTap` | 200-206 | An offered type is dimmed and not tappable | DF-004-E002 |
| DS-037 | Flutter | [`onLearnMore` vendor_service_apply_screen.dart:319-324](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L319-L324) | `onLearnMore` | 319-324 | The pill stays active for an offered type | DF-004-E002 |
| DS-037 | Flutter | [`prefix` vendor_service_learn_more_screen.dart:24-34](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L24-L34) | `prefix` | 24-34 | Breakfast text set; four benefits | DF-004-E002 |
| DS-038 | Flutter | [`stepPrefix` vendor_service_learn_more_screen.dart:180-200](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L180-L200) | `stepPrefix` | 180-200 | Four How It Works steps in a horizontal list | DF-004-E002 |
| DS-038 | Flutter | [`vendor_learn_offer_daily` vendor_service_learn_more_screen.dart:202-230](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L202-L230) | `vendor_learn_offer_daily` | 202-230 | Daily, Weekly and Monthly chips (CF-001) | DF-004-E002 |
| DS-038 | Flutter | [`vendor_learn_get_started` vendor_service_learn_more_screen.dart:238-246](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L238-L246) | `vendor_learn_get_started` | 238-246 | *Continue* replaces the introduction with setup | DF-004-E002 |
| DS-038 | Flutter | [`vendor_learn_breakfast_point3` en.json:2834](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2834) | `vendor_learn_breakfast_point3` | 2834 | Bank-transfer help text present but shown by no screen | DF-004-E002 |
| DS-038 | Flutter | Searched: no help screen or text for UI-151 (DF-004-E019) | — | — | Completed search | DF-004-E019 |
| DS-039 | Flutter | [`VendorServiceSetupScreen` vendor_service_setup_screen.dart:18-20](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L18-L20) | `VendorServiceSetupScreen` | 18-20 | Wizard; edit mode is one page | DF-004-E003 |
| DS-039 | Flutter | [`serviceInfoComplete` vendor_service_setup_screen.dart:214-223](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L214-L223) | `serviceInfoComplete` | 214-223 | Button gating per page | DF-004-E003 |
| DS-039 | Flutter | [`ServiceInfoView` vendor_service_setup_screen.dart:233-244](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L233-L244) | `ServiceInfoView` | 233-244 | Three pages; package and summary only outside edit mode | DF-004-E003 |
| DS-039 | Flutter | [`serviceInfoComplete` vendor_service_setup_state.dart:146-152](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart#L146-L152) | `serviceInfoComplete` | 146-152 | Areas, days, a window, capacity, valid bank details | DF-004-E004 |
| DS-039 | Flutter | [`isComplete` vendor_service_setup_state.dart:4-17](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart#L4-L17) | `isComplete` | 4-17 | A window is complete when both times are set; end after start is not checked | DF-004-E004 |
| DS-039 | Flutter | [`capacityPerSlot` vendor_service_setup_state.dart:90-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart#L90-L96) | `capacityPerSlot` | 90-96 | Default capacity 5 | DF-004-E004 |
| DS-039 | Flutter | [`vendor_service_area_empty_warning` service_info_view.dart:84-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L84-L96) | `vendor_service_area_empty_warning` | 84-96 | Areas note; warning for an area with no locker | DF-004-E005 |
| DS-039 | Flutter | [`_SlotDurationPicker` service_info_view.dart:114-133](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L114-L133) | `_SlotDurationPicker` | 114-133 | Slot length beside the windows editor | DF-004-E005 |
| DS-039 | Flutter | [`vendor_service_setup_capacity_hint` service_info_view.dart:175-250](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L175-L250) | `vendor_service_setup_capacity_hint` | 175-250 | *Capacity per Day*, *Max Orders*, *Per individual time slot*; stepper from 1, no maximum | DF-004-E005 |
| DS-039 | Flutter | [`BankDetailsForm` service_info_view.dart:259-281](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L259-L281) | `BankDetailsForm` | 259-281 | Inline bank details (Vendor banking) | DF-004-E005 |
| DS-039 | Flutter | [`kSlotDurationChoices` service_info_view.dart:610-645](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L610-L645) | `kSlotDurationChoices` | 610-645 | Slot length chips | DF-004-E005 |
| DS-039 | Flutter | [`kSlotDurationChoices` vendor_slot_duration.dart:6-17](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_slot_duration.dart#L6-L17) | `kSlotDurationChoices` | 6-17 | 30, 60, 90, 120, 180, 240 minutes; range 30 to 480 | DF-004-E005 |
| DS-039 | Flutter | [`showTimePicker` time_slots_editor.dart:48](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/time_slots_editor.dart#L48) | `showTimePicker` | 48 | Time entry by picker | DF-004-E005 |
| DS-039 | Flutter | [`_serviceBody` vendor_service_setup_bloc.dart:312-364](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L312-L364) | `_serviceBody` | 312-364 | Body: areas, days, windows, capacity, slot length, bank block; no status | DF-004-E004 |
| DS-039 | Flutter | [`_onSubmitServiceInfo` vendor_service_setup_bloc.dart:366-422](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L366-L422) | `_onSubmitServiceInfo` | 366-422 | Page 1 creates the service, or updates it on a second pass; edit mode completes here | DF-004-E004 |
| DS-039 | External | [`GoogleMap` service_area_map_picker.dart:354](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/service_area_map_picker.dart#L354) | `GoogleMap` | 354 | Map in the area picker (configuration not read) | DF-004-E005 |
| DS-039 | API | [`createVendorSubscriptionService` alababee_api.dart:1479-1492](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1479-L1492) | `createVendorSubscriptionService` | 1479-1492 | POST and PUT service | DF-004-E009 |
| DS-039 | Backend | [`PreAuthorize` VendorSubscriptionServiceController.kt:31-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionServiceController.kt#L31-L38) | `PreAuthorize` | 31-38 | Any session; ownership per call in the service layer | DF-004-E010 |
| DS-039 | Backend | [`createService` VendorSubscriptionServiceController.kt:49-56](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionServiceController.kt#L49-L56) | `createService` | 49-56 | 201 with the service | DF-004-E010 |
| DS-039 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | User from the session principal; none gives 401 | DF-004-E010 |
| DS-039 | Backend | [`requireProvider` VendorAccessSupport.kt:30-45](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorAccessSupport.kt#L30-L45) | `requireProvider` | 30-45 | Owned store and owned service checks; store status not read | DF-004-E010 |
| DS-039 | Backend | [`findByUserId` ProviderOwnershipOperations.kt:88-97](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderOwnershipOperations.kt#L88-L97) | `findByUserId` | 88-97 | Active store selected among owned stores | DF-004-E010 |
| DS-039 | Backend | [`createService` VendorServiceSetupService.kt:110-149](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L110-L149) | `createService` | 110-149 | Duplicate type 409; bank details required; saved ACTIVE by default | DF-004-E011 |
| DS-039 | Backend | [`validateServiceRequest` VendorServiceSetupService.kt:421-480](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L421-L480) | `validateServiceRequest` | 421-480 | Days, capacity, slot length, windows; overlaps with distinct starts pass | DF-004-E011 |
| DS-039 | Backend | [`coverageZoneProblems` VendorServiceSetupService.kt:567-598](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L567-L598) | `coverageZoneProblems` | 567-598 | 1 to 25 areas, radius bounds | DF-004-E011 |
| DS-039 | Backend | [`applySlots` VendorServiceSetupService.kt:700-741](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L700-L741) | `applySlots` | 700-741 | Removed windows deactivated, never deleted | DF-004-E011 |
| DS-039 | Backend | [`applyCoverageZones` VendorServiceSetupService.kt:745-779](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L745-L779) | `applyCoverageZones` | 745-779 | Removed areas deleted | DF-004-E011 |
| DS-039 | Backend | [`UpsertVendorServiceRequest` VendorServiceDtos.kt:72-98](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/dto/VendorServiceDtos.kt#L72-L98) | `UpsertVendorServiceRequest` | 72-98 | Request contract; no version field | DF-004-E011 |
| DS-039 | Backend | [`DEFAULT_DURATION_MINUTES` BookableSlots.kt:44-63](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/BookableSlots.kt#L44-L63) | `DEFAULT_DURATION_MINUTES` | 44-63 | Default 120, range 30 to 480 | DF-004-E012 |
| DS-039 | Backend | [`expand` BookableSlots.kt:70-93](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/BookableSlots.kt#L70-L93) | `expand` | 70-93 | A window cut into bookable slots | DF-004-E012 |
| DS-039 | DB | [`capacity_per_slot` V80__subscription_services_vendor_setup.sql:6-24](../../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L6-L24) | `capacity_per_slot` | 6-24 | Capacity above 0; status default DRAFT; one service per type; `providers` reference outside Flyway (SYS-F003) | DF-004-E012 |
| DS-039 | DB | [`ux_vsts_service_kind_start` V80__subscription_services_vendor_setup.sql:26-35](../../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L26-L35) | `ux_vsts_service_kind_start` | 26-35 | Windows: end after start; unique start per kind | DF-004-E012 |
| DS-040 | Flutter | [`ServicePackageView` service_package_view.dart:10-47](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_package_view.dart#L10-L47) | `ServicePackageView` | 10-47 | Page 2 wraps the shared package form | DF-004-E006 |
| DS-040 | Flutter | [`kBreakfastPlanOptions` service_ui_helpers.dart:68-82](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/service_ui_helpers.dart#L68-L82) | `kBreakfastPlanOptions` | 68-82 | Breakfast plans ONE_TIME, TWO_WEEKS, ONE_MONTH | DF-004-E006 |
| DS-040 | Flutter | [`serviceDurationLabel` service_ui_helpers.dart:103-123](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/service_ui_helpers.dart#L103-L123) | `serviceDurationLabel` | 103-123 | Plan labels | DF-004-E006 |
| DS-040 | Flutter | [`subscription_setup_duration_one_time` en.json:2595-2599](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2595-L2599) | `subscription_setup_duration_one_time` | 2595-2599 | *One time*, *2 weeks*, *1 month* | DF-004-E006 |
| DS-040 | Flutter | [`tryParse` vendor_package_form.dart:204-215](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L204-L215) | `tryParse` | 204-215 | An unreadable add-on price is saved as 0 | DF-004-E006 |
| DS-040 | Flutter | [`maxNameLength` vendor_package_form.dart:325-330](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L325-L330) | `maxNameLength` | 325-330 | Name capped at 100 | DF-004-E006 |
| DS-040 | Flutter | [`maxLength` vendor_package_form.dart:359-369](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L359-L369) | `maxLength` | 359-369 | Description capped at 200 in the app | DF-004-E006 |
| DS-040 | Flutter | [`tryParse` vendor_package_form.dart:371-392](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L371-L392) | `tryParse` | 371-392 | Price field: no formatter, no decimal limit, JOD suffix | DF-004-E006 |
| DS-040 | Flutter | [`serviceDurationLabel` vendor_package_form.dart:679-713](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L679-L713) | `serviceDurationLabel` | 679-713 | Plan chips | DF-004-E006 |
| DS-040 | Flutter | [`currency` vendor_package_draft.dart:35-38](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/packages/models/vendor_package_draft.dart#L35-L38) | `currency` | 35-38 | Currency fixed to JOD in the app | DF-004-E006 |
| DS-040 | Flutter | [`isComplete` vendor_package_draft.dart:69-87](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/packages/models/vendor_package_draft.dart#L69-L87) | `isComplete` | 69-87 | Name within 100, photo, price above 0, a plan | DF-004-E006 |
| DS-040 | Flutter | [`toBody` vendor_package_draft.dart:96-118](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/packages/models/vendor_package_draft.dart#L96-L118) | `toBody` | 96-118 | Package request body | DF-004-E006 |
| DS-040 | Flutter | [`_onPickPackagePhoto` vendor_service_setup_bloc.dart:273-310](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L273-L310) | `_onPickPackagePhoto` | 273-310 | Pick at quality 85, upload, error message on failure | DF-004-E004 |
| DS-040 | Flutter | [`isProductPriceValid` vendor_product_pricing.dart:3-26](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_product_pricing.dart#L3-L26) | `isProductPriceValid` | 3-26 | Product pricing rules: above 0, two decimals, mirroring the server | DF-004-E020 |
| DS-040 | Flutter | [`PricingInputFormatter` vendor_product_pricing.dart:61-94](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_product_pricing.dart#L61-L94) | `PricingInputFormatter` | 61-94 | Arabic digits and a comma folded to a decimal point | DF-004-E020 |
| DS-040 | Flutter | [`PricingInputFormatter` vendor_product_pricing_fields.dart:764](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_product_pricing_fields.dart#L764) | `PricingInputFormatter` | 764 | Used by the product form, not by the package form | DF-004-E020 |
| DS-040 | Flutter | [`ServiceSummaryView` service_summary_view.dart:10-52](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L10-L52) | `ServiceSummaryView` | 10-52 | Summary page; four rules | DF-004-E007 |
| DS-040 | Flutter | [`ServicesPricePill` service_summary_view.dart:54-125](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L54-L125) | `ServicesPricePill` | 54-125 | Package card: photo, name, description, price; no items or plans | DF-004-E007 |
| DS-040 | Flutter | [`vendor_summary_capacity_value` service_summary_view.dart:186-213](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L186-L213) | `vendor_summary_capacity_value` | 186-213 | Days, windows, capacity row | DF-004-E007 |
| DS-040 | Flutter | [`vendor_summary_paid_addons` service_summary_view.dart:245-282](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L245-L282) | `vendor_summary_paid_addons` | 245-282 | Paid add-ons with price | DF-004-E007 |
| DS-040 | Flutter | [`vendor_service_setup_capacity` en.json:3082-3083](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3082-L3083) | `vendor_service_setup_capacity` | 3082-3083 | *Capacity per Day*, *Per individual time slot* | DF-004-E008 |
| DS-040 | Flutter | [`vendor_summary_rule1` en.json:3166-3172](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3166-L3172) | `vendor_summary_rule1` | 3166-3172 | Four rules; *before activation* subtitle | DF-004-E008 |
| DS-040 | API | [`uploadFiles` alababee_api.dart:825-830](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L825-L830) | `uploadFiles` | 825-830 | Generic upload, directory `docs` (SYS-F014) | DF-004-E009 |
| DS-041 | Flutter | [`SubmitServicePackageEvent` vendor_service_setup_screen.dart:273-281](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L273-L281) | `SubmitServicePackageEvent` | 273-281 | Summary creates; package page only moves on | DF-004-E003 |
| DS-041 | Flutter | [`_onSubmitServicePackage` vendor_service_setup_bloc.dart:424-453](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L424-L453) | `_onSubmitServicePackage` | 424-453 | POST package, then Completed | DF-004-E004 |
| DS-041 | Flutter | [`showSuccessSnackBar` vendor_service_setup_screen.dart:134-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L134-L142) | `showSuccessSnackBar` | 134-142 | Snackbar and close; also after an edit | DF-004-E003 |
| DS-041 | Flutter | [`vendor_service_setup_saved` en.json:3108](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3108) | `vendor_service_setup_saved` | 3108 | *Package created successfully!...* | DF-004-E008 |
| DS-041 | API | [`createVendorServicePackage` alababee_api.dart:1512-1513](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1512-L1513) | `createVendorServicePackage` | 1512-1513 | POST package | DF-004-E009 |
| DS-041 | Backend | [`createPackage` VendorSubscriptionServiceController.kt:101-109](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionServiceController.kt#L101-L109) | `createPackage` | 101-109 | 201 with the package | DF-004-E010 |
| DS-041 | Backend | [`createPackage` VendorServiceSetupService.kt:236-273](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L236-L273) | `createPackage` | 236-273 | Validate, unique name, currency from the request, add-ons; no notification | DF-004-E011 |
| DS-041 | Backend | [`validatePackageRequest` VendorServiceSetupService.kt:604-646](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L604-L646) | `validatePackageRequest` | 604-646 | Name, photo, category, price not negative, plans; no currency, scale or description check | DF-004-E011 |
| DS-041 | Backend | [`UpsertPackageRequest` VendorServiceDtos.kt:141-170](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/dto/VendorServiceDtos.kt#L141-L170) | `UpsertPackageRequest` | 141-170 | Package contract | DF-004-E011 |
| DS-041 | Backend | [`price` ServicePackage.kt:59-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServicePackage.kt#L59-L66) | `price` | 59-66 | Status ACTIVE by default; price per delivery, two decimals; currency JOD default | DF-004-E012 |
| DS-041 | DB | [`service_packages` V80__subscription_services_vendor_setup.sql:46-69](../../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L46-L69) | `service_packages` | 46-69 | Packages and add-ons: NUMERIC(10,2), price not negative | DF-004-E012 |
| DS-041 | Backend | [`findCatalog` VendorSetupRepositories.kt:95-112](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/VendorSetupRepositories.kt#L95-L112) | `findCatalog` | 95-112 | Catalog: package and service status only | DF-004-E013 |
| DS-041 | Backend | [`findCatalogForVendorServices` VendorSetupRepositories.kt:114-138](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/VendorSetupRepositories.kt#L114-L138) | `findCatalogForVendorServices` | 114-138 | Catalog by coverage; no store status | DF-004-E013 |
| DS-041 | Backend | [`packageDetail` SubscriptionServiceCatalogController.kt:110-122](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceCatalogController.kt#L110-L122) | `packageDetail` | 110-122 | Detail by ID, any status | DF-004-E013 |
| DS-041 | Backend | [`toPackageDetail` SubscriptionServiceMappers.kt:271-306](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L271-L306) | `toPackageDetail` | 271-306 | What customers receive: price, currency, plans, items, active add-ons, days, bookable slots, capacity | DF-004-E013 |
| DS-041 | Backend | [`valid` SubscriptionValidationService.kt:169-171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L169-L171) | `valid` | 169-171 | Bookable when package and service are ACTIVE; store status not read | DF-004-E013 |
| DS-041 | Backend | [`SoldOutEvaluator` SoldOutEvaluator.kt:15-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SoldOutEvaluator.kt#L15-L26) | `SoldOutEvaluator` | 15-26 | Capacity per bookable slot occurrence; occupancy from acceptance | DF-004-E013 |
| DS-041 | Backend | [`isSoldOut` SoldOutEvaluator.kt:35-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SoldOutEvaluator.kt#L35-L67) | `isSoldOut` | 35-67 | Counted per vendor service, across packages | DF-004-E013 |
| DS-041 | Backend | [`capacityLeft` SubscriptionValidationService.kt:285-331](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L285-L331) | `capacityLeft` | 285-331 | CAPACITY_FULL when occupancy reaches capacity | DF-004-E013 |
| DS-041 | Backend | [`generate` CycleGenerationService.kt:41-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/CycleGenerationService.kt#L41-L60) | `generate` | 41-60 | Plan windows: ONE_TIME first week, TWO_WEEKS 14 days, months | DF-004-E013 |
| DS-041 | Backend | [`isConsumerVisible` ConsumerVisibleProviderSpec.kt:11-20](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ConsumerVisibleProviderSpec.kt#L11-L20) | `isConsumerVisible` | 11-20 | Shop rule: shoppers see approved and active stores only | DF-004-E015 |
| DS-041 | Backend | [`requiresAdminReview` ProviderService.kt:401-404](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L401-L404) | `requiresAdminReview` | 401-404 | A store edit needing review makes the store inactive | DF-004-E015 |
| DS-041 | Backend | [`toggleProviderStatus` ProviderService.kt:896-906](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L896-L906) | `toggleProviderStatus` | 896-906 | Admin toggle; no effect on vendor services | DF-004-E015 |
| DS-041 | External | [`SUBSCRIPTION_SUBMITTED` AppPushEventType.kt:121-165](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L121-L165) | `SUBSCRIPTION_SUBMITTED` | 121-165 | Subscription push events; none for service or package creation | DF-004-E018 |
| DS-041 | Backend | [`VendorServiceSetupService` VendorServiceSetupService.kt:85-101](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L85-L101) | `VendorServiceSetupService` | 85-101 | Constructor without a notification dependency | DF-004-E018 |
| — | Backend | [`quote` SubscriptionValidationService.kt:571-574](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L571-L574) | `quote` | 571-574 | Occurrences × (price + add-ons) | DF-004-E014 |
| — | Backend | [`quotedTotalPrice` SubscriptionRequestService.kt:108-123](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L108-L123) | `quotedTotalPrice` | 108-123 | Quote, currency and add-on prices stored at submission | DF-004-E014 |
| — | Backend | [`quotedTotalPrice` ServiceSubscription.kt:108-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscription.kt#L108-L110) | `quotedTotalPrice` | 108-110 | Server-computed quote | DF-004-E014 |
| — | Backend | [`priceAtPurchase` ServiceSubscriptionAddon.kt:13-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServiceSubscriptionAddon.kt#L13-L37) | `priceAtPurchase` | 13-37 | Add-on snapshot so later edits do not rewrite history | DF-004-E014 |
| — | Backend | [`generateAndPersistCycles` VendorDecisionService.kt:240-263](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L240-L263) | `generateAndPersistCycles` | 240-263 | Cycles stored at acceptance | DF-004-E014 |
| — | Backend | [`regeneratePlans` VendorDecisionService.kt:265-297](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorDecisionService.kt#L265-L297) | `regeneratePlans` | 265-297 | Waiting requests re-planned against current settings | DF-004-E014 |
| — | Backend | [`updateService` VendorServiceSetupService.kt:151-201](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L151-L201) | `updateService` | 151-201 | Edits applied at once; bank block replaced; suspension guard | DF-004-E011 |
| — | Backend | [`updatePackage` VendorServiceSetupService.kt:275-327](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L275-L327) | `updatePackage` | 275-327 | Price replaced in place; add-ons deactivated, not deleted | DF-004-E011 |
| — | Backend | [`setPackageStatus` VendorServiceSetupService.kt:329-347](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L329-L347) | `setPackageStatus` | 329-347 | ACTIVE, SOLD_OUT, INACTIVE; existing subscriptions untouched | DF-004-E011 |
| — | Backend | [`setPackageStatus` VendorSubscriptionServiceController.kt:120-138](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionServiceController.kt#L120-L138) | `setPackageStatus` | 120-138 | No delete endpoint exists for a service or package | DF-004-E010 |
| — | Flutter | [`_confirmToggle` vendor_packages_screen.dart:184-233](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/packages/vendor_packages_screen.dart#L184-L233) | `_confirmToggle` | 184-233 | Deactivate dialog with the count of existing subscriptions | DF-004-E021 |
| — | Flutter | [`vendor_package_delete` vendor_package_card.dart:329-370](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/packages/widgets/vendor_package_card.dart#L329-L370) | `vendor_package_delete` | 329-370 | *Delete* label performs deactivation | DF-004-E021 |
| — | Flutter | [`onEdit` vendor_services_entry_screen.dart:298-312](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/vendor_services_entry_screen.dart#L298-L312) | `onEdit` | 298-312 | Edit opens the wizard in edit mode | DF-004-E021 |
| — | Flutter | [`_confirmLeave` vendor_service_setup_screen.dart:57-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L57-L96) | `_confirmLeave` | 57-96 | Leave dialog judged on entered data, not on what was saved | DF-004-E003 |
| — | Backend | [`handleOptimisticLock` GlobalExceptionHandler.kt:432-440](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L432-L440) | `handleOptimisticLock` | 432-440 | Only the JPA exception mapped, with a cart message | DF-004-E017 |
| — | Backend | [`handleGenericException` GlobalExceptionHandler.kt:508-512](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L508-L512) | `handleGenericException` | 508-512 | Anything else becomes 500 | DF-004-E017 |
| — | Backend | [`Version` VendorService.kt:104-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/VendorService.kt#L104-L106) | `Version` | 104-106 | JPA version on the service | DF-004-E017 |
| — | Backend | [`Version` ServicePackage.kt:83-85](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServicePackage.kt#L83-L85) | `Version` | 83-85 | JPA version on the package | DF-004-E017 |
| — | Backend | [`suspendService` SubscriptionAdminOpsService.kt:314-342](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminOpsService.kt#L314-L342) | `suspendService` | 314-342 | Admin suspend sets INACTIVE; reactivate | DF-004-E016 |
| — | Backend | [`suspend` SubscriptionServiceAdminOpsController.kt:97-123](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/SubscriptionServiceAdminOpsController.kt#L97-L123) | `suspend` | 97-123 | Impact, suspend, reactivate endpoints; no approve | DF-004-E016 |
| All | CMS | Searched: no CMS page, component or route calls the subscription-services admin API. Confirms the recorded search; cited as SYS-F004 | — | — | Recorded search, re-run | DF-004-E016 |
| All | Device | Not applicable: setup only; coverage is computed from locker coordinates in the database, with no locker or device call | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Double tap on *Continue* or *Create Package* | DS-039, DS-041 | Concurrency | Source-derived | One request | Submit events are dropped while one runs and the bloc ignores a submit while busy; a loading mask covers the screen | Partially Collected | DF-004-E003, DF-004-E004 | — |
| NS-2 Capacity zero | DS-039 | Validation | Source-derived | Refused | The stepper stops at 1; the server refuses below 1; the database requires above 0 | Partially Collected | DF-004-E005, DF-004-E011, DF-004-E012 | — |
| NS-3 Very large capacity | DS-039 | Validation | Source-derived | A bound agreed with the business | No maximum in the app, server or database | Partially Collected | DF-004-E005, DF-004-E011 | — (Q-010) |
| NS-4 Window that ends before it starts | DS-039 | Validation | Source-derived | Refused with a clear message | The app accepts it; the server refuses with VENDOR_SERVICE_INCOMPLETE and an English technical message; how the app shows it is unverified | Partially Collected | DF-004-E004, DF-004-E011 | — |
| NS-5 Overlapping windows with different start times | DS-039 | Validation | Source-derived | Refused or merged | Accepted; bookable slots that share a start time share capacity because counting is keyed by start; effect unverified | Partially Collected | DF-004-E011, DF-004-E013 | — |
| NS-6 Invalid plan or a plan in lower case | DS-040 | Validation | Source-derived | Refused | The app offers only the three plans; the server refuses any other name, case-sensitively | Partially Collected | DF-004-E006, DF-004-E011 | — |
| NS-7 Price zero, another currency, a long description (direct call) | DS-041 | Validation | Source-derived | Refused as in the app | Stored | Verified | DF-004-E011, DF-004-E012 | DF-004-F003 |
| NS-8 Arabic digits or a comma in a price | DS-040 | Validation | Source-derived | Accepted as the same amount | Package price stays empty and creation stays disabled; add-on price saved as 0 | Verified | DF-004-E006, DF-004-E020 | DF-004-F002 |
| NS-9 Price with three decimals | DS-040, DS-041 | Money | Source-derived | Refused or stored as entered | Accepted by the app and server; the two-decimal column rounds it on write (database behaviour, not run) | Verified | DF-004-E006, DF-004-E011, DF-004-E012 | DF-004-F003 |
| NS-10 Image upload failure, oversize or wrong type | DS-040 | Upload | Source-derived | Clear message; JPG or PNG up to 5 MB enforced | A message; the draft keeps its previous image; no type or size check in the app; server limits from configuration (SYS-E024); any photo URL accepted by the server (SYS-F014) | Partially Collected | DF-004-E004, DF-004-E009, DF-004-E011 | — |
| NS-11 Offline or timeout at *Continue* or *Create Package* | DS-039, DS-041 | Offline | Source-derived | Message; data kept; safe retry | A message and the page is kept. A retry after a timeout the server completed: page 1 updates nothing new until the id is known and may create a 409 for the type; *Create Package* gets 409 for the name, so no duplicate. Not observed: the app requires sign-in first | Partially Collected | DF-004-E004, DF-004-E011 | — |
| NS-12 Leaving after page 1 | DS-039 | Navigation | Source-derived | The vendor is told the service is saved | The dialog says nothing was saved; an ACTIVE service without a package remains | Verified | DF-004-E003, DF-004-E004, DF-004-E008 | DF-004-F005 |
| NS-13 Breakfast already offered (learn-more pill, or the list failed) | DS-037 to DS-039 | Navigation | Source-derived | Lead to editing | A new setup; 409 after page 1 is filled | Verified | DF-004-E002, DF-004-E011 | DF-004-F006 |
| NS-14 Edit capacity, days, windows or areas with active subscriptions | — | State | Source-derived | Rule decided under Q-010 | Accepted at once, no warning. Accepted subscriptions keep their cycles and quote; waiting requests are re-planned at acceptance; removed windows deactivated, removed areas deleted. Effect on resume and on capacity after a slot-length change unverified (DF-006) | Partially Collected | DF-004-E011, DF-004-E014 | — (Q-010) |
| NS-15 Price change with active subscriptions | — | Money | Source-derived | Existing subscriptions keep their price | Submitted subscriptions keep their quote and add-on prices; new requests use the new price | Partially Collected | DF-004-E011, DF-004-E014 | — |
| NS-16 Delete a package or the service with active subscriptions | — | State | Source-derived | Existing subscriptions protected | No delete endpoint. The card's *Delete* deactivates after a dialog stating that existing subscriptions continue; no service-level delete or pause in the app | Partially Collected | DF-004-E010, DF-004-E021 | — |
| NS-17 Store deactivated or returned to review | DS-041 | Permission | Source-derived | Packages hidden and not bookable | Still listed, detailed and bookable | Verified | DF-004-E013, DF-004-E015 | DF-004-F001 |
| NS-18 Service suspended by an administrator | — | Permission | Source-derived | Vendor cannot reactivate; informed why | Refused with SERVICE_SUSPENDED_BY_ADMIN; Manage Services shows the raw status with no reason | Partially Collected | DF-004-E011, DF-004-E016, DF-004-E021 | — |
| NS-19 Two devices edit the same service | — | Concurrency | Source-derived | The stale edit is refused | Last write wins; an overlapping save gives 500 (exception translation not run) | Verified | DF-004-E011, DF-004-E017 | DF-004-F007 |
| NS-20 Another vendor's service or package ID | — | Permission | Source-derived | Refused | Refused with 403 NOT_SERVICE_VENDOR; the user comes from the session; no session gives 401 | Partially Collected | DF-004-E010 | — |
| NS-21 Arabic layout, large text and TalkBack on the wizard | DS-038 to DS-041 | Accessibility | Unverified | Readable, mirrored, operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-004-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart:56-66`; `lib/presentation/screens/vendor_flow/vendor_dashboard/widget/services_promo_card.dart:12-23, 88-97`; `lib/presentation/screens/vendor_flow/vendor_dashboard/widget/my_services_card.dart:13-89` | 2026-12-24 | Yes | DS-036, UI-028, DR-034 |
| DF-004-E002 | Source citation and search | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart:38-66, 136-146, 200-206, 319-324`; `lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart:20-37, 95, 108, 180-246`; `assets/translations/en.json:2825-2863`. Search: no Dart file in `lib` reads a `_point` translation entry | 2026-12-24 | Yes | DS-036, DS-037, DS-038, UI-029, UI-030, UI-035, DR-035, DR-150, CF-001, DF-004-F006 |
| DF-004-E003 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart:18-20, 57-107, 115-142, 200-299` | 2026-12-24 | Yes | DS-038 to DS-041, UI-031, UI-033, UI-034, DR-044, DR-045, AC-1, AC-3, DF-004-F004, DF-004-F005 |
| DF-004-E004 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart:273-453`; `lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart:4-17, 90-96, 114-156` | 2026-12-24 | Yes | DS-039, DS-040, DS-041, UI-031, UI-036, DR-037, DR-042, AC-1, DF-004-F005 |
| DF-004-E005 | Source citation | Flutter, External | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart:57-133, 160-250, 259-322, 610-645`; `lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/time_slots_editor.dart:48`; `lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/service_area_map_picker.dart:354`; `lib/utils/vendor_slot_duration.dart:6-20` | 2026-12-24 | Yes | DS-039, UI-031, UI-036, DR-036 to DR-039, DR-053, DR-150, CF-012, AC-1 |
| DF-004-E006 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_package_view.dart:10-47`; `lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart:155-215, 325-392, 679-713`; `lib/presentation/screens/vendor_flow/vendor_services/packages/models/vendor_package_draft.dart:35-118`; `lib/presentation/screens/services_flow/service_ui_helpers.dart:68-123`; `assets/translations/en.json:2595-2599` | 2026-12-24 | Yes | DS-040, UI-032, UI-037, DR-041, DR-140, DR-141, DR-142, DR-151, CF-001, DF-004-F002, DF-004-F003 |
| DF-004-E007 | Source citation and search | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart:10-340`. Search: the view reads neither `includedItems` nor `availablePlans` | 2026-12-24 | Yes | DS-040, DS-041, UI-033, UI-038, DR-036, DR-039, DR-142, DR-143, DR-144, DR-145, AC-2, DF-004-F009 |
| DF-004-E008 | Source citation | Flutter | mobile: `assets/translations/en.json:2964, 2984, 3077-3122, 3160-3174`; `assets/translations/ar.json:2852, 2957, 2984, 3082-3083, 3095, 3108, 3162, 3172` | 2026-12-24 | Yes | DS-039, DS-040, UI-031, UI-033, DR-039, DR-042, DR-045, CF-012, Q-023, DF-004-F005 |
| DF-004-E009 | Source citation | Flutter | mobile: `lib/data/api_services/alababee_api.dart:825-830, 1474-1600` | 2026-12-24 | Yes | DS-036, DS-039, DS-040, DS-041, DR-042, DF-004-F003 |
| DF-004-E010 | Source citation | Backend | backend: `main/subscriptionservices/api/VendorSubscriptionServiceController.kt:31-176`; `main/subscriptionservices/service/VendorAccessSupport.kt:30-45`; `main/config/CurrentUserIdArgumentResolver.kt:28-37`; `main/shops/repo/provider/ProviderOwnershipOperations.kt:88-97` | 2026-12-24 | Yes | DS-036, DS-039, DS-041, DR-044, DF-004-F001 |
| DF-004-E011 | Source citation | Backend | backend: `main/subscriptionservices/service/VendorServiceSetupService.kt:85-201, 236-347, 370-415, 421-480, 493-598, 604-680, 700-817`; `main/subscriptionservices/api/dto/VendorServiceDtos.kt:72-98, 141-170, 181-207` | 2026-12-24 | Yes | DS-039, DS-041, DR-035 to DR-045, DR-140, DR-141, DR-144, DR-150, DR-053, DF-004-F003, DF-004-F006, DF-004-F007 |
| DF-004-E012 | Source citation | Backend, DB | backend: `main/subscriptionservices/domain/VendorService.kt:24-106`; `main/subscriptionservices/domain/ServicePackage.kt:21-85`; `main/subscriptionservices/domain/SubscriptionEnums.kt:14-75`; `main/subscriptionservices/domain/BookableSlots.kt:44-93`; resources: `db/migration/V80__subscription_services_vendor_setup.sql:6-69` | 2026-12-24 | Yes | DS-039, DS-041, DR-035, DR-037, DR-039, DR-041, DR-140, DR-141, Q-009, Q-010, DF-004-F003 |
| DF-004-E013 | Source citation | Backend | backend: `main/subscriptionservices/api/SubscriptionServiceCatalogController.kt:43-122`; `main/subscriptionservices/repo/VendorSetupRepositories.kt:95-138`; `main/subscriptionservices/service/SubscriptionValidationService.kt:169-171, 193-211, 285-331`; `main/subscriptionservices/service/SoldOutEvaluator.kt:15-80`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:253-306`; `main/subscriptionservices/service/CycleGenerationService.kt:41-60` | 2026-12-24 | Yes | DS-041, DR-036, DR-039, DR-041, DR-144, DR-145, Q-009, Q-010, DF-004-F001 |
| DF-004-E014 | Source citation | Backend | backend: `main/subscriptionservices/service/SubscriptionValidationService.kt:571-574`; `main/subscriptionservices/service/SubscriptionRequestService.kt:108-123`; `main/subscriptionservices/domain/ServiceSubscription.kt:108-110`; `main/subscriptionservices/domain/ServiceSubscriptionAddon.kt:13-37`; `main/subscriptionservices/service/VendorDecisionService.kt:150-297` | 2026-12-24 | Yes | DS-041, DR-044, DR-141, DR-144, DR-145, Q-009, Q-010 |
| DF-004-E015 | Source citation and search | Backend | backend: `main/shops/services/provider/ConsumerVisibleProviderSpec.kt:11-20`; `main/shops/services/provider/ProviderService.kt:401-404, 896-906`. Search: no file under `main/subscriptionservices` reads the store's `isActive` or `reviewStatus`; no file under `main/shops` references a vendor service | 2026-12-24 | Yes | DS-041, DF-004-F001 |
| DF-004-E016 | Source citation and recorded CMS search (re-run) | Backend, CMS | backend: `main/subscriptionservices/api/SubscriptionServiceAdminOpsController.kt:97-123`; `main/subscriptionservices/service/SubscriptionAdminOpsService.kt:314-342`. `review_matrix.csv`, row DF-004, layer `cms`; re-run on cms `src` for `subscription-services`, `vendor-services`, `service_packages`, `breakfast`, `DRY_CLEANING`, `admin/subscription`: no hit | 2026-12-24 | Yes | SYS-F004, DF-004-R01 |
| DF-004-E017 | Source citation and search | Backend | backend: `main/globalExceptions/GlobalExceptionHandler.kt:432-440, 486-501, 508-512`; `main/subscriptionservices/exception/SubscriptionServiceExceptions.kt:63-101`; `main/subscriptionservices/domain/VendorService.kt:104-106`; `main/subscriptionservices/domain/ServicePackage.kt:83-85`. Search: no handler for Spring's `ObjectOptimisticLockingFailureException` in the backend; no version field in `VendorServiceDtos.kt` | 2026-12-24 | Yes | DF-004-F007 |
| DF-004-E018 | Search record (DR-045) | Backend, External, Flutter | backend: `main/subscriptionservices/service/VendorServiceSetupService.kt:85-101` (no notification dependency); `main/notifications/AppPushEventType.kt:121-165` (no service or package creation event); `review_matrix.csv`, row DF-004, layer `external`. mobile: no banner or creation message under `lib/presentation/screens/vendor_flow/vendor_dashboard/` (terms `banner`, `showSuccessSnackBar`, `vendor_service_setup_saved`) | 2026-12-24 | Yes | DS-041, UI-034, DR-045, AC-3, DF-004-F004 |
| DF-004-E019 | Search record (UI-151) | Flutter, Backend, CMS | Terms `How to Set Up`, `كيفية إعداد`, `how_to`, `setup_help`, `setup_guide`, `_point` in mobile `lib`, `assets/translations/en.json` and `ar.json`; cms `src`; backend kotlin and resources. No vendor setup help. Nearest content: FAQ answers `faq_28_a` and `faq_34_a` (mobile `assets/translations/en.json:1155, 1167`), reachable from vendor settings (`lib/presentation/screens/vendor_flow/vendor_settings/vendor_settings_screen.dart:112`) | 2026-12-24 | Yes | DS-038, UI-151, DR-053, DR-150, DF-004-F008 |
| DF-004-E020 | Source citation | Flutter | mobile: `lib/utils/vendor_product_pricing.dart:3-26, 57-94`; `lib/presentation/screens/vendor_flow/widgets/vendor_product_pricing_fields.dart:764` | 2026-12-24 | Yes | DS-040, DF-004-F002, DF-004-F003 |
| DF-004-E021 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_services/packages/vendor_packages_screen.dart:18-19, 170-233`; `lib/presentation/screens/vendor_flow/vendor_services/packages/widgets/vendor_package_card.dart:329-370`; `lib/presentation/screens/vendor_flow/vendor_services/vendor_services_entry_screen.dart:298-335, 562-575`; `assets/translations/en.json:2943, 2955-2957` | 2026-12-24 | Yes | DR-044, DR-144, Q-023 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and its baseline log, and is cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-010 | DS-039 and UI-031 (capacity, slot length), UI-033 (rule 4), DR-036 to DR-039, DR-044, DR-053, DR-144, DR-145, DR-150 (product decisions in the handoff) | The flow's branch decision. DS-039, DS-040, UI-031, UI-033, DR-039, DR-044, DR-144, DR-145 and the whole flow stay *Notes only*. DR-036, DR-037 and DR-038 are proposed for approval because Q-010 does not change them. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-010) | Drafted |
| Q-009 | DS-040, UI-032 (plans), DR-041, DR-141 (price basis) | DS-040, UI-032, DR-041 and DR-141 stay *Notes only*. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-009) | Drafted |
| Q-023 | UI-031 and UI-033 (capacity copy), UI-030 (plan chips), DS-041 (edit-mode message), Manage Services status badge | Copy corrections only; no decision waits on it alone. DF-004 context proposed for merging. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-023) | Drafted |
| CF-001 | UI-030 (*Daily, Weekly, Monthly Plans*), UI-032 (*One time, 2 weeks, 1 month*), DR-041 | UI-030 and UI-032 stay *Notes only*. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-001) | Drafted |
| CF-012 | UI-031 (*Capacity per Day* with *Per individual time slot*), UI-033 (label and value), DR-039 | UI-031, UI-033 and DR-039 stay *Notes only*. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-012) | Drafted |
| CF-014 | UI-032 (a dry-clean sample name in the breakfast design), DR-141 (currency shown as *JOD* in both languages; server accepts any code) | UI-032 and DR-141 stay *Notes only*. DF-004 context proposed for merging. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-014) | Drafted |

## 12. Findings

### DF-004-F001 · A breakfast package stays listed and bookable after its store is deactivated or returned to review

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-004 · DS-041 (publication) · UI-033, UI-034 · DR-036, DR-145; downstream DF-001 |
| Affected actor | Customers; a vendor whose store is deactivated or under review; operations |
| Preconditions | A store with an ACTIVE breakfast service and package is deactivated by an administrator, or the vendor makes a store edit that requires review |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: an administrator toggles the store inactive, or a store edit sets it UNDER_REVIEW and inactive. The store's breakfast packages remain in the customer catalog and package detail, and validation and submission accept them. The vendor endpoints do not check the store status either, so a request can be accepted from a vendor session still open or by a direct call; otherwise it expires unanswered. |
| Expected behaviour | Implemented (declared in the code): "Providers (and their products) visible to shoppers: approved and active" ([`isConsumerVisible` ConsumerVisibleProviderSpec.kt:11-20](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ConsumerVisibleProviderSpec.kt#L11-L20)), applied to shop products. No design statement covers the services of an inactive store. Proposed (engineering baseline): the subscription catalog applies the same visibility rule. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: both catalog queries filter on package and service status only ([`findCatalog` VendorSetupRepositories.kt:95-112](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/repo/VendorSetupRepositories.kt#L95-L112)); validation requires only an ACTIVE package and service ([`valid` SubscriptionValidationService.kt:169-171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionValidationService.kt#L169-L171)); package detail returns any package by ID. No subscription-services code reads the store's `isActive` or `reviewStatus`, and neither the store-review edit nor the admin toggle changes vendor services ([`requiresAdminReview` ProviderService.kt:401-404](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L401-L404); DF-004-E015). Setup requires only an owned store (DF-004-E010). |
| Evidence IDs | DF-004-E010, DF-004-E013, DF-004-E015 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The subscription-services module has its own catalog and validation queries and does not reuse the shop visibility rule; store status changes do not reach vendor services. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A customer can choose and request a breakfast package from a store the platform has taken offline. The request may expire unanswered, or be accepted and then paid by bank transfer to that store. |
| Business impact | By impact domain a money and trust exposure: customers can be led to pay a store the platform removed. Rated High, not Critical: payment needs the vendor's acceptance, which the app normally blocks by closing vendor view for an inactive store (a preventive control in the client, README 29.2 High (b)). Every store edit that requires review triggers it, so it is not rare. |
| Operational impact | Operations must suspend each service through the admin API; there is no CMS page (SYS-F004). |
| Recommendation type | Correct |
| Recommended correction | Apply the consumer-visible rule (store active and approved) in both catalog queries, package detail, validation and submission. Refuse service and package setup and vendor decisions for a store that is not active and approved (the shared candidate below). |
| Alternatives | Set the store's services INACTIVE with a reason when the store is deactivated or sent to review, and restore them on reactivation. Simpler queries, but needs restore logic and loses the vendor's own INACTIVE choice. |
| Acceptance criteria | A package of an inactive or unapproved store is absent from the catalog, refused at validation and submission, and reappears when the store is active and approved again. |
| Retest requirements | Non-production backend: active store (listed); admin deactivation (absent; validation refused); a store edit that requires review (absent); reactivation (listed). |
| Shared reference | SYS-F017. Flow-specific impact: breakfast offers and DF-001 customers |
| Status | Draft |

### DF-004-F002 · The package and add-on price fields reject Arabic digits and a comma decimal, and an unreadable add-on price is saved as 0

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-004 · DS-040 · UI-032, UI-033 · DR-141, DR-145 |
| Affected actor | Vendors whose keyboard types Arabic-Indic digits or a comma decimal; their customers |
| Preconditions | Creating or editing a breakfast package |
| Reproduction steps | Not reproducible at runtime. Source-derived: (a) a package price typed as `١٢٫٥` or `12,5` leaves the draft price empty, so *Continue* and *Create Package* stay disabled with no message on the field; (b) an add-on price typed the same way is saved as 0, shown as *0 JOD* on the add-on row and the summary, and creation succeeds. |
| Expected behaviour | Implemented (declared in the code): "An Arabic keyboard types Arabic-Indic digits (`١٢٫٥`) and some keyboards type a comma as the decimal separator; both are folded to `12.5` as they are typed, so a vendor writing in Arabic is never told a valid price is invalid" ([`PricingInputFormatter` vendor_product_pricing.dart:61-94](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_product_pricing.dart#L61-L94)), used by the product price fields. Designed: add-ons are priced (DR-141). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the price field parses with `num.tryParse` and has no input formatter ([`tryParse` vendor_package_form.dart:371-392](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L371-L392)); the add-on dialog stores `price ?? 0` ([`tryParse` vendor_package_form.dart:204-215](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/vendor_package_form.dart#L204-L215)); completeness requires a price above 0 (DF-004-E006). The package form does not use the formatter. |
| Evidence IDs | DF-004-E006, DF-004-E007, DF-004-E020 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The package form was built without the shared pricing formatter and validator used by the product form. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Customers may receive an add-on free that the vendor meant to charge for. |
| Business impact | High under README 29.2 on two counts: (a) the primary path fails for vendors whose keyboard types Arabic digits, recoverable by switching keyboard; (b) an add-on price is recorded as 0 instead of the amount typed, a money defect contained only because the vendor acts within their own account and the summary shows *0 JOD* before creation. A confirmed money defect is never below High (D02). |
| Operational impact | Likely support contacts from vendors unable to finish setup; not measured. |
| Recommendation type | Correct |
| Recommended correction | Apply `PricingInputFormatter` and the `VendorProductPricing` rules to the package price (above 0, two decimals) and to add-on prices (0 or more, two decimals), in the setup and edit forms; refuse an empty or unreadable add-on price with an inline message instead of storing 0. |
| Alternatives | A locale-aware number parser in the form. |
| Acceptance criteria | Arabic-Indic digits and a comma decimal are accepted and stored as the same amount; an unreadable add-on price cannot be saved. |
| Retest requirements | Arabic and English keyboards; package and add-on prices; create and edit. |
| Shared reference | None |
| Status | Draft |

### DF-004-F003 · The server does not enforce the package price, currency and description rules

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-004 · DS-040, DS-041 · UI-032 · DR-140, DR-141, DR-145 |
| Affected actor | Vendor; customers |
| Preconditions | A package create or update request, from the app or by the vendor's own direct call |
| Reproduction steps | Not reproducible at runtime. Source-derived: (a) the app sends a price typed with three decimals, for example 1.125; the two-decimal column rounds it on write, so customers are quoted 1.13 (database behaviour, not run). (b) A direct call by the vendor sends price 0, a currency such as `USD`, or a description longer than 200 characters; each is stored and returned to customers. |
| Expected behaviour | Implemented (declared in the code): product pricing rules "mirror the server's request validation exactly: a price above 0 ... at most two decimals each" ([`isProductPriceValid` vendor_product_pricing.dart:3-26](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_product_pricing.dart#L3-L26)); the package form requires a price above 0, sends JOD and caps the description at 200 (DF-004-E006). Designed: price shown in JOD (DR-141); description counter 200 (DR-140). Proposed (engineering baseline): the server enforces the rules the client presents. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: package validation refuses only a negative price, and checks no scale, currency or description length ([`validatePackageRequest` VendorServiceSetupService.kt:604-646](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L604-L646)); the currency is taken from the request when not blank ([`currency` VendorServiceSetupService.kt:287-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L287-L288), also line 252); the price is stored with two decimals ([`price` ServicePackage.kt:59-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/ServicePackage.kt#L59-L66); V80 line 53); the description is a text column. |
| Evidence IDs | DF-004-E006, DF-004-E011, DF-004-E012, DF-004-E020 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Package validation was written separately from the product pricing rules. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Customers may be quoted a rounded price, or a price labelled with another currency if the vendor sends one. |
| Business impact | Proposed High only through D02: a price typed in the app with a third decimal is stored and quoted differently from what the vendor entered, by at most 0.005 per delivery. Not Critical: the vendor reviews each payment proof before activation (vendor payment-review endpoints, DF-004-E009) and can correct the price for new requests. The other parts need the vendor's own direct call and alone would be Low. |
| Operational impact | Possible disputes over amounts; not measured. |
| Recommendation type | Correct |
| Recommended correction | On the server, require a price above 0 (unless product allows free packages), at most two decimals for the price and add-ons (or the precision decided under DF-004-R04), the currency JOD (or an allow-list), and a description of at most 200 characters. Mirror the two-decimal rule in the app (DF-004-F002). |
| Alternatives | If prices in fils are needed, widen the money columns to three decimals; this needs a migration and a platform decision (DF-004-R04). |
| Acceptance criteria | The server refuses each invalid value with a field message; a valid price is stored exactly as entered. |
| Retest requirements | Direct calls with each invalid value; app entry with three decimals; the stored price after reload. |
| Shared reference | None. Platform-wide money precision is raised in DF-004-R04. |
| Status | Draft |

### DF-004-F004 · Package creation ends with a snackbar instead of the dashboard banner, and no success notification is sent

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-004 · DS-041 · UI-034 · DR-045 · AC-3 |
| Affected actor | Vendor |
| Preconditions | Package creation succeeds |
| Reproduction steps | Not reproducible at runtime. Source-derived: after *Create Package* a success snackbar appears and the wizard closes to its opener: the dashboard when started from the dashboard card, the chooser when started from the introduction, Manage Services when started there. No banner appears and no push or inbox entry is created. |
| Expected behaviour | Designed: "Pressing Create Package on the summary returns the vendor to the dashboard, shows a success banner and sends a success notification" (DR-045; UI-034, nodes 4278:549 and 4278:873; Note 4278:843). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the completion listener shows a snackbar and pops ([`showSuccessSnackBar` vendor_service_setup_screen.dart:134-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L134-L142)). The setup service has no notification dependency ([`VendorServiceSetupService` VendorServiceSetupService.kt:85-101](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L85-L101)) and the push catalogue has no creation event (DF-004-E018). |
| Evidence IDs | DF-004-E003, DF-004-E004, DF-004-E018 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Completion was implemented as a transient message, and no creation event was defined. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | None |
| Business impact | Low: the flow completes; the vendor keeps no record of the creation in the inbox. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | After creation, return to the dashboard and show the UI-034 banner; add a vendor push and inbox record on package creation, in the vendor's language. |
| Alternatives | Keep the snackbar and remove the notification from the design (product decision). |
| Acceptance criteria | AC-3 met from every entry; one notification per created package. |
| Retest requirements | Each entry; English and Arabic; push permission granted and denied. |
| Shared reference | None |
| Status | Draft |

### DF-004-F005 · Wizard messages misstate what has been saved

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-004 · DS-039, DS-041 · UI-031, UI-034 · DR-044, DR-045 |
| Affected actor | Vendor |
| Preconditions | (a) Page 1 has been saved and the vendor leaves the wizard; (b) the vendor edits an existing service |
| Reproduction steps | Not reproducible at runtime. Source-derived: (a) after *Continue* on page 1, Back on page 2 or 3 shows *Your service details haven't been saved yet. If you leave now, everything you entered will be lost.*, although the service already exists and is ACTIVE; on return the chooser shows breakfast as offered. (b) *Save* in edit mode shows *Package created successfully! Your new service package is now ready to be offered to customers.* |
| Expected behaviour | No design statement covers these messages. Implemented (declared in the code): page 1 "already created the service" ([`serviceIdToUpdate` vendor_service_setup_bloc.dart:380-391](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L380-L391)). Proposed (platform practice): messages state what was saved. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the leave dialog is decided on entered data, not on the saved service ([`_confirmLeave` vendor_service_setup_screen.dart:57-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L57-L96)); edit mode completes after page 1 ([`isEditMode` vendor_service_setup_bloc.dart:411-413](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L411-L413)) and the same listener shows the creation text (DF-004-E003, DF-004-E008). |
| Evidence IDs | DF-004-E003, DF-004-E004, DF-004-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The messages were written for a wizard that saved only at the end; edit mode reuses the creation completion. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None |
| Business impact | A vendor may believe nothing was saved and start again (refused with 409, DF-004-F006), or believe an edit created a package. |
| Operational impact | Possible support questions |
| Recommendation type | Correct |
| Recommended correction | After page 1, say that the service is saved and the package can be added later from Manage Services; in edit mode, show a *Service updated* message. Both languages. |
| Alternatives | Save the service only on the final step (reverses the ticket 27.8-RA-006 change). |
| Acceptance criteria | Each message matches the saved state. |
| Retest requirements | Leave after page 1; edit and save; English and Arabic. |
| Shared reference | None |
| Status | Draft |

### DF-004-F006 · The learn-more path re-opens setup for a service already offered, and fails only after page 1

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-004 · DS-037, DS-038, DS-039 · UI-029, UI-030, UI-031 · DR-035 |
| Affected actor | Vendor who already offers breakfast |
| Preconditions | The store has a breakfast service, or the chooser's services list failed to load |
| Reproduction steps | Not reproducible at runtime. Source-derived: on the chooser the offered breakfast card is dimmed and inactive, but its learn-more pill opens the introduction; *Continue* opens a new setup; the vendor fills page 1, including bank details; *Continue* returns 409 *You already offer BREAKFAST — edit the existing service instead*. |
| Expected behaviour | Implemented (declared in the code): an offered type's card is not tappable ([`onTap` vendor_service_apply_screen.dart:200-206](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L200-L206)), and the server tells the vendor to edit the existing service. Proposed (platform practice): an offered type leads to editing, not to a new setup. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the pill stays active ([`onLearnMore` vendor_service_apply_screen.dart:319-324](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L319-L324)); the introduction opens setup with the type only ([`vendor_learn_get_started` vendor_service_learn_more_screen.dart:238-246](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L238-L246)); the server refuses the create ([`VENDOR_SERVICE_EXISTS` VendorServiceSetupService.kt:116-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L116-L121)). When the list fails, no type is marked offered. |
| Evidence IDs | DF-004-E002, DF-004-E011 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Enrolment is checked on the card only; the introduction and the wizard do not know whether the type is offered. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None |
| Business impact | Wasted vendor effort; nothing is stored wrongly. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | For an offered type, relabel the pill (for example *Manage*) or make the introduction's *Continue* open the existing service in edit mode; treat a failed list as unknown and retry before opening setup. |
| Alternatives | Check enrolment when the wizard opens and switch to edit mode. |
| Acceptance criteria | A vendor who offers breakfast never reaches a new breakfast setup. |
| Retest requirements | Offered type through card and pill; chooser with a failed list. |
| Shared reference | None |
| Status | Draft |

### DF-004-F007 · The optimistic version is not part of the edit contract, and a conflict returns HTTP 500

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-004 · DS-039 (second pass), DS-041 · DR-044, DR-144 |
| Affected actor | Vendor editing from two devices or from a form loaded before another edit |
| Preconditions | Two edits of the same service or package overlap, or one is made from a stale form |
| Reproduction steps | Not reproducible at runtime. Source-derived: (a) device A opens the service; device B saves a new capacity and bank details; device A saves; A's values replace B's without warning. (b) Two saves in overlapping transactions: the version check fails at commit and the generic handler answers 500 *unexpected error* (exception translation not run). |
| Expected behaviour | Implemented (declared in the code): both entities carry a JPA version ([`Version` VendorService.kt:104-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/VendorService.kt#L104-L106); ServicePackage.kt:83-85), and the global handler maps the JPA optimistic-lock exception to 409 ([`handleOptimisticLock` GlobalExceptionHandler.kt:432-440](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L432-L440)). Proposed (platform practice): a stale edit is refused with 409 and the form reloads. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: no request or response DTO carries the version (DF-004-E011); updates load the current row and overwrite its fields (`updateService`, `updatePackage`); Spring's `ObjectOptimisticLockingFailureException`, raised at commit, has no handler and reaches the generic 500 handler (DF-004-E017). |
| Evidence IDs | DF-004-E011, DF-004-E017 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The version protects only overlapping transactions and is not part of the API contract; the exception mapping covers only the JPA type and carries a cart message. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | None directly; a reverted capacity or window may change what customers can book. |
| Business impact | Rare. The values written are the vendor's own earlier values, so no money moves to another party. |
| Operational impact | A 500 gives support no reason to report. |
| Recommendation type | Correct |
| Recommended correction | Return the version in the service and package DTOs, require it on PUT, refuse a mismatch with 409 and a reload message; map `ObjectOptimisticLockingFailureException` to 409 with a neutral message. |
| Alternatives | Map the exception only (prevents the 500, not the stale overwrite). |
| Acceptance criteria | A stale edit is refused with 409 and nothing changes; overlapping saves never give 500. |
| Retest requirements | Two devices editing the same service and package. |
| Shared reference | None (the handler gap may affect other modules; see the notes to the primary) |
| Status | Draft |

### DF-004-F008 · The vendor setup help (UI-151) is not implemented

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-004 · DS-038, DS-039 · UI-151 · DR-053, DR-150 |
| Affected actor | Vendor |
| Preconditions | A vendor looks for setup guidance |
| Reproduction steps | Not reproducible at runtime. Source-derived: no screen, sheet or text matches the designed breakfast setup help (DF-004-E019). |
| Expected behaviour | Designed: UI-151 help content (nodes 5448:1096 and 5448:1097), English and Arabic, whose layer name begins "Breakfast – How to Set Up Open Services and Select Breakfast Go to the Services section and choose…"; DR-053 and DR-150 state what it lists. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: completed search (DF-004-E019). The introduction (UI-030) and inline hints exist; the bank-transfer help points are unused translation entries ([`vendor_learn_breakfast_point3` en.json:2834](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2834)); FAQ answers 28 and 34 give general guidance. |
| Evidence IDs | DF-004-E002, DF-004-E019 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | Unverified: the help may postdate the build or be intended for another channel. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None |
| Business impact | Vendors rely on inline hints; the slot-length choices and the bank-details step are not explained in one place. |
| Operational impact | Possible onboarding questions |
| Recommendation type | Implement |
| Recommended correction | Once the full text is taken from Figma, add the help as a screen or sheet reachable from the introduction and from page 1, in both languages. |
| Alternatives | A vendor setup section in the FAQ. |
| Acceptance criteria | The help is reachable from setup and lists the designed steps, slot choices and bank-details step. |
| Retest requirements | Open the help from each entry; English and Arabic. |
| Shared reference | None |
| Status | Draft |

### DF-004-F009 · The summary omits the included items and the plans offered

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-004 · DS-040 · UI-033 · DR-041, DR-145 · AC-2 |
| Affected actor | Vendor |
| Preconditions | A package with included items and selected plans |
| Reproduction steps | Not reproducible at runtime. Source-derived: the summary shows the photo, name, up to two lines of description, price, areas, schedule, capacity, add-ons and rules, but neither the included items nor the plans selected. |
| Expected behaviour | Designed: "DS-040 shows package contents and price in the summary" (AC-2). Implemented (declared in the code): "Package card: photo + name + includes + price pill" (service_summary_view.dart line 54). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the package card renders name, description and price only ([`ServicesPricePill` service_summary_view.dart:54-125](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_summary_view.dart#L54-L125)); the view reads neither the items nor the plans (DF-004-E007). |
| Evidence IDs | DF-004-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The card omits the items, contrary to its comment, and no plan row was added. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None directly; a wrong item or plan selection is less likely to be noticed before publication. |
| Business impact | Low |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | List the included items and the plans on the summary card. |
| Alternatives | — |
| Acceptance criteria | AC-2 met in both languages. |
| Retest requirements | Package with several items and plans; English and Arabic. |
| Shared reference | None |
| Status | Draft |

Shared findings that apply to this flow: [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) and [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) for the app's traffic; [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration) for the `providers` table that V80 references; [SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis) for the missing CMS page to list, suspend and reactivate services, confirmed by the re-run search (DF-004-E016); [SYS-F007](../SHARED_FINDINGS.md#sys-f007--changes-to-a-vendors-payout-account-take-effect-for-customers-at-once-with-no-verification-audit-trail-or-notice), [SYS-F008](../SHARED_FINDINGS.md#sys-f008--bank-details-are-collected-in-two-unsynchronised-places-with-different-field-sets), [SYS-F009](../SHARED_FINDINGS.md#sys-f009--bank-field-rules-differ-from-the-bank-board) and [SYS-F010](../SHARED_FINDINGS.md#sys-f010--the-bank-list-is-a-single-country-code-constant-and-the-stored-value-is-the-banks-name-not-its-id) for the bank block on page 1; flow-specific impact: every service edit resends the bank block, which replaces the stored details at once; [SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory) for the package photo, uploaded through the generic upload to `docs` and accepted by the server as any URL. [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts) and [SYS-F013](../SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) have no flow-specific instance: the acting user comes from the session principal and every service and package call checks store ownership (DF-004-E010).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-004-R01 | E. Operational | Requires Product Decision | Decide whether new breakfast services and packages need platform review before customers see them, and give operations a CMS view to list, review, suspend and reactivate them | Services and packages are ACTIVE on creation and listed at once; the admin API can only suspend; no CMS page (DF-004-E011, DF-004-E013, DF-004-E016; SYS-F004) | Yes |
| DF-004-R02 | B. Product | Requires Product Decision | Settle Q-010: capacity per slot, labelled so; warn before saving an edit that affects pending or active subscriptions; restrict slot-length changes while subscriptions are live | Edits apply at once without a warning; capacity counting is keyed by slot start (DF-004-E005, DF-004-E011, DF-004-E013, DF-004-E014) | Yes: Q-010 |
| DF-004-R03 | C. UI/UX | Clarify | Use one plan vocabulary in the introduction, package form, customer setup and request cards (CF-001, Q-009) | The introduction says Daily, Weekly and Monthly; the form says One time, 2 weeks, 1 month (DF-004-E002, DF-004-E006, DF-004-E013) | Yes: CF-001 |
| DF-004-R04 | D. Technical | Requires Product Decision | Decide the price precision for JOD across the platform (two decimals as stored today, or three) and enforce it in every price field and column | Money columns use two decimals; product pricing enforces two; packages round silently (DF-004-E012, DF-004-E020; DF-004-F003) | Yes |

### DF-004-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the service is saved ACTIVE after page 1 and the package ACTIVE on *Create Package*; customers see the package at once. The admin API offers impact, suspend and reactivate, with no approve step; the CMS snapshot has no page for any of them. A store's deactivation does not hide its packages (DF-004-F001). |
| Intended behaviour | Designed: the summary says *Review your service details before activation*; the design states no platform review, and DF-001 leaves publication timing unspecified. No business statement exists. |
| Identified problem | Publication has no platform control, and operations cannot see or act on services and packages from a tool. |
| Supporting evidence (IDs) | DF-004-E011, DF-004-E013, DF-004-E015, DF-004-E016 |
| Root cause | Unverified: the feature was built for vendor self-service; the CMS snapshot predates or omits the operations pages (SYS-F004). |
| User impact | Customers may see packages that do not meet platform standards or belong to stores taken offline. |
| Business impact | Hypothesis: food-service quality and trust issues cannot be prevented before customers see them. Not measured. |
| Operational impact | Suspensions need engineering-level API access; no audit view in a tool. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: only active, approved stores publish (DF-004-F001). The decision-maker states whether new breakfast packages go live at once or after a light platform review. A CMS page lists services and packages with store status, shows the impact on subscriptions, and records suspend and reactivate with a reason that the vendor sees. If review is chosen, the summary says the package will be visible after review and the vendor is notified of the outcome. |
| Alternatives, with advantages and disadvantages | (a) Self-service with eligibility only: fastest for vendors; no quality gate. (b) Review before first publication only: one gate per vendor; small queue. (c) Review of every package: strongest control; slows vendors and needs staffing. |
| Dependencies and implementation considerations | SYS-F004 (CMS pages); DF-004-F001; a PENDING_REVIEW package state if review is chosen; DF-001 catalog filter. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer customer complaints about unsuitable packages. Measure suspensions and complaints per package from the admin action log once the CMS page exists. |
| Acceptance and retest criteria | An operator can list, suspend and reactivate from the CMS with a reason; inactive stores publish nothing; if review is chosen, an unreviewed package is not listed. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: review policy) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Vendor creates package"] --> a2["ACTIVE at once"] --> a3["Listed to customers"]
    a4["Store deactivated"] -.-> a3
    a5["Admin API suspend, no CMS page"] -.-> a2
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Active, approved store creates package"] --> b2{"Review policy"}
    b2 -- "self-service" --> b4["Listed"]
    b2 -- "review" --> b3["CMS queue: approve or reject with reason"] --> b4
    b5["CMS suspend or reactivate with reason; vendor informed"] -.-> b4
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-004 (whole flow) | Notes only | Unverified | Partially Collected | DF-004-E003, DF-004-E004, DF-004-E011, DF-004-E013, DF-004-E019 | In the source, the chooser, introduction, three-page setup and package creation are built in English and Arabic. Not yet observed in build 19. Capacity basis and edit rules (Q-010), plans and their names (Q-009, CF-001) and the capacity wording (CF-012) remain open. Packages go live at once and stay listed if the store is deactivated. |
| `DF-004/DS-036` | Approve | Unverified | Partially Collected | DF-004-E001, DF-004-E002, DF-004-E009, DF-004-E010 | The dashboard promotion and My Services open the service chooser as designed. Not yet observed in build 19. |
| `DF-004/DS-036/UI-028` | Approve | Unverified | Partially Collected | DF-004-E001 | The service entries are present. Counters, tabs and Orders Summary follow CF-011, as judged in DF-009. |
| `DF-004/DS-036/UI-029` | Approve | Unverified | Partially Collected | DF-004-E002 | Chooser with Daily Breakfast (Popular) and Dry Cleaning; offered types dimmed. |
| `DF-004/DS-037` | Approve | Unverified | Partially Collected | DF-004-E002 | The breakfast card opens setup directly; the introduction opens from its learn-more pill. |
| `DF-004/DS-037/UI-029` | Approve | Unverified | Partially Collected | DF-004-E002 | As designed. For a type already offered, the learn-more pill should not lead to a new setup. |
| `DF-004/DS-037/UI-030` | Approve | Unverified | Partially Collected | DF-004-E002 | Introduction built; its Daily, Weekly and Monthly chips wait for CF-001. |
| `DF-004/DS-038` | Approve | Unverified | Partially Collected | DF-004-E002, DF-004-E003, DF-004-E019 | *Continue* opens setup. The "swipe" label is read as the scrolling steps list. The setup help (UI-151) is not built. |
| `DF-004/DS-038/UI-030` | Approve | Unverified | Partially Collected | DF-004-E002 | As at DS-037; plan chips wait for CF-001. |
| `DF-004/DS-038/UI-031` | Approve | Unverified | Partially Collected | DF-004-E003, DF-004-E005 | Setup page 1 opens; capacity wording waits for CF-012 and Q-010. |
| `DF-004/DS-038/UI-151` | Approve | Missing | Verified | DF-004-E019 | No setup help exists in the source. The design text is known only from the layer name; the full text is needed. |
| `DF-004/DS-039` | Approve | Unverified | Partially Collected | DF-004-E003, DF-004-E004, DF-004-E005, DF-004-E008, DF-004-E009, DF-004-E010, DF-004-E011, DF-004-E012 | Settings come before the package as designed; the service is saved and live at this step. Capacity basis waits for Q-010 and CF-012. |
| `DF-004/DS-039/UI-031` | Reject | Unverified | Partially Collected | DF-004-E004, DF-004-E005, DF-004-E008 | Areas, slot length, windows, days, capacity and bank details. *Capacity per Day* is counted per slot (CF-012). |
| `DF-004/DS-039/UI-032` | Approve | Unverified | Partially Collected | DF-004-E006 | Package form opens after page 1. Plans wait for CF-001 and Q-009; the design's sample name is a dry-clean leftover (CF-014). |
| `DF-004/DS-039/UI-151` | Notes only | Missing | Verified | DF-004-E019 | As at DS-038. |
| `DF-004/DS-040` | Approve | Unverified | Partially Collected | DF-004-E003, DF-004-E004, DF-004-E006, DF-004-E007, DF-004-E008, DF-004-E009, DF-004-E011, DF-004-E020 | Package form and summary built; the summary omits included items and plans. Price fields need Arabic-digit support and two-decimal checks. Plans wait for Q-009 and CF-001. |
| `DF-004/DS-040/UI-032` | Notes only | Unverified | Partially Collected | DF-004-E006, DF-004-E020 | Name limit 100 (design counter 50); description 200 in the app only; plans wait for CF-001. |
| `DF-004/DS-040/UI-033` | Notes only | Unverified | Partially Collected | DF-004-E007, DF-004-E008 | Summary with rules; omits items and plans; capacity label waits for CF-012. |
| `DF-004/DS-041` | Approve | Confirmed Mismatch | Verified | DF-004-E003, DF-004-E004, DF-004-E009, DF-004-E010, DF-004-E011, DF-004-E013, DF-004-E014, DF-004-E015, DF-004-E018 | The package is created and listed at once. The app shows a snackbar instead of the dashboard banner, and no notification is sent. |
| `DF-004/DS-041/UI-033` | Approve | Unverified | Partially Collected | DF-004-E003, DF-004-E007 | *Create Package* creates the package. Rule 4 waits for Q-010. |
| `DF-004/DS-041/UI-034` | Approve | Confirmed Mismatch | Verified | DF-004-E003, DF-004-E018 | The designed banner is clear; the source shows a snackbar and returns to the screen that opened the flow. |
| `DF-004/UI-036` | Notes only | Unverified | Partially Collected | DF-004-E004, DF-004-E005 | Dry-clean branch of the shared wizard; judged in DF-005. |
| `DF-004/UI-037` | Notes only | Unverified | Partially Collected | DF-004-E006 | Dry-clean package form; judged in DF-005. |
| `DF-004/UI-038` | Notes only | Unverified | Partially Collected | DF-004-E007 | Dry-clean summary; judged in DF-005. |
| `DF-004/UI-035` | Notes only | Unverified | Partially Collected | DF-004-E002 | Dry-clean introduction; judged in DF-005. |
| `DF-004/DR-034` | Notes only | Unverified | Partially Collected | DF-004-E001 | As in DF-009: counters and entries follow CF-011 and Q-018. |
| `DF-004/DR-035` | Approve | Unverified | Partially Collected | DF-004-E002, DF-004-E011, DF-004-E012 | Both services offered, one of each per store. Whether one vendor may offer both is an open product question. |
| `DF-004/DR-036` | Approve | Unverified | Partially Collected | DF-004-E005, DF-004-E007, DF-004-E011, DF-004-E013 | Packages are listed to customers whose locker lies inside the vendor's drawn areas. |
| `DF-004/DR-037` | Approve | Unverified | Partially Collected | DF-004-E004, DF-004-E005, DF-004-E011, DF-004-E012 | One or more delivery windows, cut into bookable slots of the chosen length. |
| `DF-004/DR-038` | Approve | Unverified | Partially Collected | DF-004-E005, DF-004-E011 | Working days required in the app and on the server. |
| `DF-004/DR-039` | Reject | Unverified | Partially Collected | DF-004-E005, DF-004-E007, DF-004-E008, DF-004-E013 | Capacity is counted per slot and shared by the service's packages; wording waits for CF-012 and Q-010. |
| `DF-004/DR-041` | Notes only | Unverified | Partially Collected | DF-004-E006, DF-004-E011, DF-004-E012, DF-004-E013 | Three plans; the first is labelled One time and means one week. Names wait for Q-009 and CF-001. |
| `DF-004/DR-042` | Approve | Unverified | Partially Collected | DF-004-E004, DF-004-E008, DF-004-E009, DF-004-E011 | The JPG or PNG up to 5 MB hint is shown; enforcement is wider than the hint. |
| `DF-004/DR-043` | Notes only | Unverified | Partially Collected | DF-004-E011 | Dry-clean rule; judged in DF-005. Breakfast packages cannot carry a return time. |
| `DF-004/DR-044` | Notes only | Unverified | Partially Collected | DF-004-E003, DF-004-E011, DF-004-E014, DF-004-E021 | Areas, windows, days, capacity and plans are editable. Which edits affect existing subscriptions waits for Q-010. |
| `DF-004/DR-045` | Approve | Confirmed Mismatch | Verified | DF-004-E003, DF-004-E018 | The rule is clear. The source shows a snackbar, no banner, and sends no notification. |
| `DF-004/DR-140` | Notes only | Unverified | Partially Collected | DF-004-E006, DF-004-E011, DF-004-E012 | Name limit 100 rather than 50; description 200 in the app only; requiredness undecided. |
| `DF-004/DR-141` | Notes only | Unverified | Partially Collected | DF-004-E006, DF-004-E011, DF-004-E012, DF-004-E014 | Prices per delivery in JOD in the app; the server accepts any currency. Waits for CF-014 and the add-on price basis. |
| `DF-004/DR-142` | Notes only | Unverified | Partially Collected | DF-004-E006, DF-004-E007 | Dry-clean fields in the shared form; judged in DF-005. |
| `DF-004/DR-143` | Notes only | Unverified | Partially Collected | DF-004-E007 | Dry-clean summary rule; judged in DF-005. |
| `DF-004/DR-144` | Notes only | Unverified | Partially Collected | DF-004-E007, DF-004-E011, DF-004-E013, DF-004-E014, DF-004-E021 | Submitted subscriptions keep their price and accepted ones their schedule; the settings concerned wait for Q-010. |
| `DF-004/DR-145` | Approve | Unverified | Partially Collected | DF-004-E007, DF-004-E013, DF-004-E014 | Customers receive the configured price and active add-ons; the price after an edit waits for Q-010. |
| `DF-004/DR-151` | Notes only | Unverified | Partially Collected | DF-004-E006 | Dry-clean rule; judged in DF-005. |
| `DF-004/DR-150` | Notes only | Unverified | Partially Collected | DF-004-E002, DF-004-E005, DF-004-E011, DF-004-E019 | Bank details are collected inline and required; the help text is not built. |
| `DF-004/DR-053` | Notes only | Unverified | Partially Collected | DF-004-E005, DF-004-E019 | Slot choices from 30 minutes to 4 hours are offered on the form; no help lists them. |

## 15. Remaining limitations

- No runtime evidence: the flow needs sign-in, an active vendor account with an approved store, and a backend. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19; equivalence is not assumed (D07). The confirmed mismatches rest on exact citations, with build 19 equivalence unproven.
- Figma is unavailable (D06). UI-151's content is known only from a layer name; no visual equivalence is claimed for any node.
- The database rounding in DF-004-F003 follows the documented behaviour of a two-decimal numeric column; it was not run. The translation of the version conflict into a 500 (DF-004-F007) was reasoned from the handlers; it was not run.
- Whether build 19's numeric keyboard produces Arabic-Indic digits on the test device is unverified; the product form's declared intent says some keyboards do.
- Upload limits and allowed types, map configuration and push configuration were not read, because configuration files may hold secrets.
- The effect of a slot-length or window change on live subscriptions (resume, capacity counting) belongs to DF-006 and was not traced in full.
- The CMS in use today may differ from the April 2026 snapshot (D08).
- Arabic copy was not reviewed by a native editor; accessibility (TalkBack, large text, right-to-left layout) was not exercised.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 45 of 45 flow items and 6 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-004 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:33.173Z) |
| Native submission status | Submitted in the explorer and exported natively; 51 records in the flow export |
| Expected scoped decision items | 45 |
| Submitted scoped decision items | 45 |
| Approved count | 23 |
| Rejected count | 2 |
| Notes-only count | 20 |
| Linked questions answered | 3 (Q-009, Q-010, Q-023) |
| Linked conflicts answered | 3 (CF-001, CF-012, CF-014) |
| Missing review items | 0 |
| Pending management decisions | CF-001, CF-012, CF-014, Q-009, Q-010, Q-023 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `1b63c46288d84909286c25c86f79466b23488e408e9435f7fac2e4f1bdb2c767`) |

### Submission summary

- **Overall engineering assessment.** The breakfast service setup is a clear, mostly implementable design: entry, chooser, introduction, settings, package form, summary and confirmation. Of the 44 component items, 23 are approved, 2 are rejected and 19 are Notes only; the flow as a whole stays Notes only because capacity, plans and edit rules depend on open decisions. Implementation statements are source verified (build 16); no step was observed in build 19.
- **Main strengths.** The sequence is coherent and the source builds it in English and Arabic, with an area map that warns when no locker is covered, server validation of areas, days, slots and windows, and quoted prices fixed at submission.
- **Main concerns.** The design states the capacity limit in two units ("Capacity per Day" with "Per individual time slot", and "Capacity per Slot" on the summary), which is rejected on the settings page and in DR-039. In the build, completion is a snackbar with no banner or notification (DF-004-F004), the summary omits the included items and plans (DF-004-F009), and the setup help is missing (DF-004-F008).
- **Remaining implementation risks.** Packages stay listed and bookable after the store is deactivated or returned to review (DF-004-F001, SYS-F017). Price fields reject Arabic digits and an unreadable add-on price is saved as 0 (DF-004-F002). The server accepts a zero price, any currency and extra decimals (DF-004-F003). The service is saved as active before the summary, and wizard messages misstate what was saved (DF-004-F005).
- **Remaining business decisions.** Q-010 and CF-012 (capacity unit and which edits affect existing subscriptions); Q-009 and CF-001 (plan set and names); Q-016 (required fields, add-on price basis); CF-014 and Q-023 (currency and sample values per language); Q-021 and the vendor banking decisions for the help content.
- **Recommended improvements.** The product owner should decide the capacity unit first, then plans and field rules. Engineering should correct DF-004-F001 and DF-004-F002 regardless of those decisions, then align completion, summary and help with the design, and retest in both languages with a fictional vendor on an isolated environment. Evidence: source verified (build 16); runtime pending; business decision pending: Q-010, Q-009, Q-016, CF-001, CF-012, CF-014.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 13 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-004/DS-036/UI-028` | Notes only | Approve | The dashboard's role at DS-036 is the services entry, which is clear; the counters and tabs governed by CF-011 are decided in DF-009. |
| `DF-004/DS-037/UI-030` | Notes only | Approve | UI-030 is not among the CF-001 evidence screens, so the open plan vocabulary does not block the introduction itself; any plan wording on it should follow CF-001. |
| `DF-004/DS-038/UI-030` | Notes only | Approve | The Continue action is clear and no open question affects it. |
| `DF-004/DS-038/UI-031` | Notes only | Approve | Arrival on the settings page is clear; the capacity-unit problem is assessed where the vendor completes the settings (DS-039). |
| `DF-004/DS-038/UI-151` | Notes only | Approve | The help's purpose at the start of setup is clear; Figma being unavailable is not a reason to withhold a verdict. |
| `DF-004/DS-039` | Notes only | Approve | The transition from settings to package is clear; the capacity-unit conflict is a defect of the settings page and rule, recorded there. |
| `DF-004/DS-039/UI-031` | Notes only | Reject | The capacity field states two units on one page, a self-contradiction that cannot be built as drawn whichever unit Q-010 selects. |
| `DF-004/DS-039/UI-032` | Notes only | Approve | Arrival on the package form is clear; the open plan and field questions are assessed at DS-040. |
| `DF-004/DS-040` | Notes only | Approve | The move from package form to summary is clear; the plan vocabulary and field rules govern the form content, kept at Notes only on UI-032. |
| `DF-004/DS-041/UI-033` | Notes only | Approve | The confirmation action is clear; the scope of the edits rule is an open Q-010 matter assessed at DR-144. |
| `DF-004/DR-035` | Notes only | Approve | Aligned with DF-005: the per-service introduction is clear, and the exclusivity question under Q-018 does not change it. |
| `DF-004/DR-039` | Notes only | Reject | The rule itself states two units for one limit; that self-contradiction must change whichever unit Q-010 selects. |
| `DF-004/DR-145` | Notes only | Approve | The statement is true regardless of the post-edit pricing rule, which is assessed at DR-144. |
