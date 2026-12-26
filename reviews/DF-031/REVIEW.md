# DF-031 · Open account settings or contact support: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a customer or vendor reach support when a locker or account problem arises. Give them account-level options, such as gift preferences and switching between the customer and vendor roles. |
| Main users | Signed-in customers. *Status & issues* is for customers with an active locker subscription. Vendors use the role switch and vendor settings. |
| Current implementation | For support, the work is in the Flutter app only. A *Status & issues* bottom sheet on Manage my lockers and a Contact support screen hand off to the phone dialler, WhatsApp or the mail app. They use contacts compiled into the app. An e-mail ticket form posts to the backend, which e-mails the ticket and stores nothing. Account settings load the profile from the API. The role view and the language are stored on the device. |
| Main observations | Source-derived only; nothing was observed in build 19. Phone and WhatsApp are offered on both support surfaces (AC-1, source). Gift preferences cannot be opened from Account, although the screen exists (AC-2 not met in source). An issue report creates no record and drops the locker context shown on screen. The vendor shell has no support entry. Sign-out does not end the server session. There is no account deletion. The language choice never reaches the server. The Contact support screen promises both *Available 24/7* and a reply *within one business day*. |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). A read-only inspection of the build 19 package found the same translations and support constants as the source. Code equivalence is still not proven (D07). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 4 Approve, 0 Reject, 7 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for every item, because there is no runtime evidence. The source reading is consistent for customer support and partly consistent for account settings. Design: *Notes only* until Q-018 settles support ownership and role-switch routing; UI-246 is approved. Eight findings: one High (sign-out), four Medium, three Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 3/3 · screen-at-step items 6/6 · rules 2/2 · acceptance criteria 2/2 · linked Q 1 · linked CF 0 · findings 8 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-031 · Open account settings or contact support |
| Domain | Account and onboarding |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-031 · `local/workbooks/DF-031.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-031) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Open account settings or contact support. |
| Business area | Account and onboarding |
| Actors | Primary: Customer or vendor · others: Customer, Vendor |
| Trigger | Open locker status and issues or account settings. |
| Preconditions | Customer or vendor can reach the relevant settings entry. |
| Inputs | Not stated in the ticket. Implemented: taps on *Status & issues*, on the help icon of a locker row, on *Call support*, *WhatsApp support* and *Compose email*, and on the Account rows (switch role, language, logout). |
| Outputs | Not stated in the ticket. Implemented: a hand-off to the dialler, WhatsApp, a browser or the mail app with the configured support contact; an e-mailed ticket; a role view and a language stored on the device; a device session cleared at logout. |
| Completion condition | Phone or WhatsApp support is offered, or the user sees the requested account action. Source-derived: met for phone and WhatsApp in the customer shell. Not met for Gift preferences in account settings (DF-031-F004) or for support in the vendor shell (DF-031-F006). |
| Upstream dependencies | None (ticket). Implementation: *Status & issues* needs an active locker subscription (DF-027). |
| Downstream handoffs | None (ticket). Implementation: *Switch to vendor account* hands over to DF-028 (Become a vendor, Under review) when the profile has no approved shop. |
| Blocking decision | Branch · Q-018 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-363 displays phone and WhatsApp contact options (DR-203). | Source-derived: the *Status & issues* sheet and the Contact support screen both offer *Call support* and *WhatsApp support* with the configured contact. Build 19 bundles the same strings and constants. Not observed at runtime (sign-in boundary). To verify: open both surfaces with a fictional subscriber on the non-production backend. | Partially Collected | DF-031-E002, DF-031-E003, DF-031-E004, DF-031-E006 |
| AC-2 | DS-364 identifies Gift preferences and Switch to vendor account in account settings. | Source-derived: *Switch to vendor account* is on Account. Gift preferences is not, although its screen and route exist. Build 19's compiled code lacks the menu label key. Not met in source (DF-031-F004). To verify: open Account with a fictional customer. | Partially Collected | DF-031-E006, DF-031-E010, DF-031-E011, DF-031-E012 |

### Current journey (As-Is)

Implemented (source snapshot). Nothing was observed in build 19 beyond sign-in. A locker subscriber opens Manage my lockers (UI-246) from the locker dashboard. *Status & issues*, or the help icon on a locker row, opens a bottom sheet (UI-247) with *Call support* and *WhatsApp support*. Both hand off to another app with a compiled contact. Account (UI-252) is reached from the home shell's Account tab or from the drawer. It lists *Contact support* (UI-196), *Change Language*, *Logout* and *Switch to vendor account*, which leads to Become a vendor, Under review or vendor home. In the vendor shell, Settings (UI-235) offers *Switch to user*. The gift preferences screen exists but nothing opens it.

```mermaid
flowchart LR
  LD["Locker dashboard (subscriber)"] -- "Manage my lockers" --> ML["Manage my lockers UI-246"]
  ML -- "Status and issues, or row help icon" --> SH["Sheet UI-247: Call support, WhatsApp support"]
  SH -- Call --> D["Phone dialler (compiled number)"]
  SH -- WhatsApp --> W["WhatsApp or browser"]
  AT["Account tab or drawer"] --> AC["Account UI-252"]
  AC -- "Contact support" --> CS["Contact support UI-196: e-mail, call, WhatsApp"]
  AC -- "Switch to vendor account" --> V{"Shop on profile?"}
  V -- No --> BV["Become a vendor (DF-028)"]
  V -- "Active or approved" --> VH["Vendor home"]
  V -- Otherwise --> UR["Under review"]
  VH -- "Settings UI-235: Switch to user" --> DB["Customer dashboard"]
  AC -. "no entry" .-> GP["Gift preferences screen (route only)"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-362 · Open Status & issues

| Field | Value |
|---|---|
| Actor | Customer or vendor (handoff). Implemented: a signed-in customer with an active locker subscription. No vendor-shell route exists. |
| User action | Open Status & issues — Locker management |
| Expected system response (Designed) | Manage lockers location overview → Locker status and issues sheet (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the locker dashboard opens Manage my lockers from its tile and from the order-tracking card. The screen loads `GET /api/v1/locker-dashboard/user/{userId}`, and the server uses the caller's token rather than the path ID. While the screen is visible it refreshes every 30 seconds. For a subscriber, a *Status & issues* text button beside *Locations and lockers* opens a bottom sheet titled *Status & issues*. The sheet holds no status list; door status chips are on the location cards (DF-031-E001, DF-031-E002). |
| Source-derived reading | Consistent |
| Next state | Locker status and issues sheet (UI-247) with *Call support* and *WhatsApp support* |
| Alternative branches | The help icon on a locker row, or *Contact support* on a location without reservations, opens the same sheet with the location and locker code shown (DF-031-E002). The locker set-up alert on the dashboard opens the e-mail ticket form instead (DF-031-E008). Without a subscription, the screen shows the subscribe view and no *Status & issues* control (DF-031-E001). |
| Error scenarios | Implemented: a failed load shows an error with *Retry*. A failed silent refresh keeps the data and shows a stale-data banner. If the screen is opened from a notification without a cached user ID, it shows the untranslated text "Invalid user" with no retry (DF-031-E001). |
| Screens | UI-246, UI-247 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-031-E001, DF-031-E002, DF-031-E009 |
| Findings | DF-031-F001 |
| Outstanding questions | Q-018: what the sheet shows as status, whether an issue report is recorded, and who handles it |

### DS-363 · Choose Contact support

| Field | Value |
|---|---|
| Actor | Customer or vendor (handoff). Implemented: customers, and captains and delivery persons through their own screens. No entry in the vendor shell (DF-031-F006). |
| User action | Choose Contact support — Support required |
| Expected system response (Designed) | Locker status and issues sheet → Contact support (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: in the sheet, *Call support* opens the dialler with the configured support phone (`tel:`). *WhatsApp support* opens a WhatsApp click-to-chat link to the same number in an external app. Both values are compiled constants (DF-031-E004). The sheet does not open UI-196; it hands off directly. The full Contact support screen (UI-196) is reached from Account and the customer drawer. It shows the phone and a copyable e-mail, offers *Compose email*, *Call support* and *WhatsApp support*, and carries availability copy that contradicts itself (DF-031-F003). Neither surface calls the API (DF-031-E002, DF-031-E003). |
| Source-derived reading | Partly consistent |
| Next state | The external dialler or WhatsApp, or a browser when WhatsApp is not installed. Support receives the contact outside the app. |
| Alternative branches | *Compose email* opens the mail app. The ticket form posts `POST /api/v1/support/tickets`; the server e-mails the ticket to the configured mailbox and stores nothing. If the post fails, the form falls back to the mail app (DF-031-E008). |
| Error scenarios | Implemented: when no app can open the link, a snackbar shows *Could not open phone dialer.* or *Could not open WhatsApp.* (DF-031-E002, DF-031-E003). Unverified: without WhatsApp, the click-to-chat link normally opens in a browser. Offline, the page or chat cannot load, and the app shows no offline notice. |
| Screens | UI-247, UI-196 |
| Rules | DR-203 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-031-E002, DF-031-E003, DF-031-E004, DF-031-E006, DF-031-E008, DF-031-E016 |
| Findings | DF-031-F001, DF-031-F002, DF-031-F003, DF-031-F006 |
| Outstanding questions | Q-018: who owns requests on each channel, the support hours, and whether vendors get an entry in their own shell |

### DS-364 · Open gift preferences or switch account role

| Field | Value |
|---|---|
| Actor | Customer or vendor |
| User action | Open gift preferences or switch account role — Account settings |
| Expected system response (Designed) | Account settings and gift preferences → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the home shell's Account tab, or the drawer, opens Account. Account loads `GET /api/auth/profile`, then falls back to the cached profile, then to a *Guest* view. Rows: Personal Info, Favorites, Delivery requests, Switch to vendor account, Switch to delivery account (captains only), Cart, Notifications (the inbox), My 3lababee style, Change Language, FAQs, Contact support and Logout. There is no Gift preferences row (DF-031-F004) and no account deletion (DF-031-F008). *Switch to vendor account* first stores the vendor view on the device. It then opens Become a vendor when the profile has no shop, vendor home when the shop is active or approved, and Under review otherwise. In vendor settings, *Switch to user* stores the user view and opens the customer dashboard. A language change stays on the device (DF-031-F007). Logout asks for confirmation, then clears the device and opens sign-in; it does not end the server session (DF-031-F005) (DF-031-E010 to DF-031-E015). |
| Source-derived reading | Partly consistent |
| Next state | Off-screen in the design. Implemented: Become a vendor (DF-028), Under review, or vendor home. Gift preferences cannot be reached. |
| Alternative branches | The drawer's Settings screen offers language and legal links only. The dashboard *My Gifts* card has an on/off toggle for receiving gifts that writes the gift preferences (DF-031-E012). |
| Error scenarios | Implemented: an offline profile load shows the cached profile without notice. With no cache, Account shows *Guest* and a reduced menu. An expired session is handled centrally: sign-out, a message, and sign-in (DF-031-E010, DF-031-E014). A failed gift-preference load leaves the *My Gifts* toggle showing "on" (NS-11). At start-up, the vendor shell requires an active shop, while Account also accepts an approved one (DF-031-E011, Q-018). |
| Screens | UI-252 |
| Rules | DR-204 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-031-E010, DF-031-E011, DF-031-E012, DF-031-E013, DF-031-E014, DF-031-E015 |
| Findings | DF-031-F004, DF-031-F005, DF-031-F007, DF-031-F008 |
| Outstanding questions | Q-018: which roles may switch, where each switch leads, and whether the next sign-in reopens the vendor shell |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-362 | UI-246 | Sites 252:684 | Manage lockers location overview: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-031-E001 | Source-derived: for a subscriber, Manage my lockers shows an overview strip, location cards with door status chips, and the *Status & issues* control. The approval covers the screen's role as the entry to the sheet. The node is an embedded screenshot that could not be viewed (D06). |
| DS-362 | UI-247 | Sites 252:685 | Locker status and issues sheet: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-031-E002 | Source-derived: a bottom sheet titled *Status & issues*, with an optional location and locker line, *Call support* and *WhatsApp support*. It holds no status list. What the designed sheet shows as status is unverified, and whether an issue is recorded is open under Q-018. |
| DS-363 | UI-247 | Sites 252:685 | Locker status and issues sheet: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-031-E002, DF-031-E004 | Source-derived: the sheet is itself the contact surface. Both rows hand off directly with the compiled number, so the inferred transition to UI-196 does not occur. The context shown in the sheet is not passed on (DF-031-F001). |
| DS-363 | UI-196 | Sites 1813:879 | Contact support: Screen | Notes only | Unverified | Partially Collected | DF-031-E003, DF-031-E004, DF-031-E007 | Source-derived: an availability line, a hero card, phone and copyable e-mail cards, then *Compose email*, *Call support* and *WhatsApp support*, and a footer note. A code comment says the screen was rebuilt to an approved design (ticket 15/8-05-FA), which cannot be verified here. The availability copy contradicts itself (DF-031-F003). |
| DS-364 | UI-252 | Sites 496:1051 | Account settings and gift preferences: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-031-E010, DF-031-E012 | Source-derived: Account has *Switch to vendor account* but no Gift preferences row (DF-031-F004) and no account deletion (DF-031-F008). The switch destinations are open under Q-018. |
| — | UI-235 | Sites 205:526 | Vendor settings: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-031-E011, DF-031-E016 | No step or rule, and the handoff marks the navigation endpoint unverified. Source-derived: the vendor Settings tab has a shop profile header, *Switch to user*, *Switch to delivery account* (captains only), FAQs, Logout and legal links. Unlike Account, Logout asks no confirmation. There is no Contact support (DF-031-F006) and no language control. The screen is also linked to DF-028. |

### Screen observations

No DF-031 screen was observed in build 19, so this review makes no visual or runtime claim. Source-derived points for the runtime pass:

- **Language.** Every support and account string exists in English and Arabic, and build 19 bundles the same translation files (DF-031-E006, DF-031-E007).
- **Accessibility.** The help icon on each locker row is an icon-only button with no label or tooltip, so a screen reader would announce it without its purpose (Unverified). The Contact support actions are full-width rows.
- **Status display.** The door status chip shows the server's raw status value, except for "holds a parcel". A status code would therefore appear untranslated (Unverified; belongs to the locker flows).
- **Feedback.** Failure to open the dialler or WhatsApp shows a snackbar. There is no loading state, and none is needed.
- **Version.** The Account footer always shows "v1.0.0" because the version lookup is commented out. The build number never appears (DF-031-E010).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-203 · The contact page offers phone and WhatsApp support.

| Field | Value |
|---|---|
| Requirement | The contact page offers phone and WhatsApp support. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer or vendor; when Support required |
| Enforced at | Client presentation only. The contacts are compiled constants, and support is delivered outside the app. |
| Implementation behaviour | Implemented: the locker sheet and the Contact support screen both offer phone and WhatsApp with the same compiled contact. The screen also offers e-mail, which the rule does not name (DF-031-E002, DF-031-E003, DF-031-E004). |
| User-facing behaviour | Unverified at runtime. Implemented: the customer taps *Call support* or *WhatsApp support* and leaves the app for the dialler or WhatsApp. |
| Exceptions | When no app can open the link, a snackbar is shown. The vendor shell has no entry (DF-031-F006). |
| Consistency | The server holds its own phone and WhatsApp settings for the courier web page, and their defaults equal the app constant today. The app cannot change its contacts without a release (DF-031-E005, DF-031-F002). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-031-E002, DF-031-E003, DF-031-E004, DF-031-E016 |
| Rationale | The rule is clear as a presentation rule. Its product decision (who owns the requests sent through each channel) is Q-018, which is unanswered. The source shows the rule implemented for customers only. |
| Findings | DF-031-F001, DF-031-F002, DF-031-F006 |

### DR-204 · The account reference includes Gift preferences and Switch to vendor account.

| Field | Value |
|---|---|
| Requirement | The account reference includes Gift preferences and Switch to vendor account. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer or vendor; when Account settings |
| Enforced at | Client (the Account menu). The server holds the gift preferences and the shop status that steer the switch. |
| Implementation behaviour | Implemented: *Switch to vendor account* is present. Gift preferences is absent from Account, although its screen, route and translated label exist (DF-031-E010, DF-031-E012). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Switch destinations depend on the shop status. Start-up uses a stricter test (active shop only), so an approved but inactive shop opens vendor home from Account but the shopper shell at the next start (DF-031-E011, Q-018). |
| Consistency | The reverse switch is in vendor settings (UI-235). Switches into the captain shell are remembered for the next sign-in; switches into the vendor shell are not (DF-031-E011). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-031-E010, DF-031-E011, DF-031-E012 |
| Rationale | In the source, the Gift preferences half of the rule is not met (DF-031-F004). Which roles may switch and where each switch leads is Q-018's product decision for this rule. |
| Findings | DF-031-F004 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Customers can reach support quickly from two places. Three business exposures exist. The app promises both 24/7 availability and a reply within one business day. Locker faults reported in the app are not tracked. The app offers no account deletion, which app-store rules require for apps that allow account creation (distribution channel unverified). | DF-031-E003, DF-031-E007, DF-031-E009, DF-031-E015 | DF-031-F001, DF-031-F003, DF-031-F008, DF-031-R02 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The flow fits the locker flows (DF-014 to DF-021) and hands over to DF-028 for vendor registration. It is incomplete in three places. Gift preferences cannot be reached (AC-2). Vendors have no support entry in their shell, although the actor is "Customer or vendor". The sheet hands off directly instead of opening UI-196. Support ownership and switch routing wait for Q-018. | DF-031-E010, DF-031-E012, DF-031-E016 | DF-031-F004, DF-031-F006, Q-018 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Customers have short paths to support. The sheet shows the locker and location, but the customer must repeat them by phone or chat. Account mixes shopping entries (Cart, Notifications) with settings, and language appears in both Account and Settings. Vendor sign-out has no confirmation, unlike Account. The row help icon has no accessible label (Unverified). | DF-031-E002, DF-031-E010, DF-031-E011 | DF-031-F001 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Hand-offs fail safely with snackbars. The server takes identity from the token for the dashboard and gift preferences, so the `X-User-Id` header the app sends cannot be abused. Weaknesses: sign-out leaves the server session active; the language is never sent to the server; vendor eligibility is tested differently at the switch and at start-up; the version string is fixed; the gift toggle can send a partial body after a failed load. Every API call here is exposed to SYS-F001 and SYS-F002, and the account data sits in a table outside the migrations (SYS-F003). | DF-031-E011, DF-031-E012, DF-031-E013, DF-031-E014 | DF-031-F005, DF-031-F007, SYS-F001, SYS-F002, SYS-F003 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Operations cannot change the support contacts without an app release. Locker reports made in the app never reach the CMS locker-support workspace. E-mail tickets are not stored, so they cannot be counted or followed up. The CMS ticket queue serves Connect drivers only. Support cannot read the build number from the Account screen. | DF-031-E005, DF-031-E008, DF-031-E009, DF-031-E010 | DF-031-F001, DF-031-F002 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One support entry in every shell, served contacts, and locker reports that carry their context and create a trackable record. | DF-031-E002, DF-031-E005, DF-031-E008, DF-031-E009, DF-031-E016 | DF-031-R01 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry, so runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-031). No support or settings entry exists before sign-in, and no DF-031 screen was reached. |
| Entry point | DS-362 and DS-363: locker dashboard → Manage my lockers (subscriber). DS-364: Account tab or drawer → Account. UI-196: Account or drawer → Contact support. UI-235: vendor home → Settings tab. |
| Evidence still needed | An approved non-production backend. A fictional customer with an active locker subscription, and a fictional vendor with an approved shop. A device without WhatsApp and one without telephony, for the hand-off failure paths. English and Arabic. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-362 | Figma | Unverified: Figma unavailable (D06); nodes Sites 252:684 and 252:685 kept | — | — | — | — |
| DS-362 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-362 | Flutter | [`onManageMyLockers` locker_dashboard_screen.dart:431-444](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L431-L444) | `onManageMyLockers` | 431-444 | The dashboard tile opens Manage my lockers | DF-031-E001 |
| DS-362 | Flutter | [`manageMyLockersScreen` locker_dashboard_screen.dart:336-347](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L336-L347) | `manageMyLockersScreen` | 336-347 | The order-tracking card opens the same screen | DF-031-E001 |
| DS-362 | Flutter | [`manageMyLockersScreen` app_router.dart:789-796](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L789-L796) | `manageMyLockersScreen` | 789-796 | The route, with its bloc | DF-031-E001 |
| DS-362 | Flutter | [`LockerDashboardUseCase` manage_my_lockers_bloc.dart:17-45](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/bloc/manage_my_lockers_bloc.dart#L17-L45) | `LockerDashboardUseCase` | 17-45 | Loads the dashboard; silent refreshes keep the content | DF-031-E001 |
| DS-362 | Flutter | [`_buildError` manage_my_lockers_screen.dart:169-171](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L169-L171) | `_buildError` | 169-171 | No user ID: untranslated "Invalid user", no retry | DF-031-E001 |
| DS-362 | Flutter | [`NoSubscriptionLockersView` manage_my_lockers_screen.dart:186-206](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L186-L206) | `NoSubscriptionLockersView` | 186-206 | Without a subscription: the subscribe view, no *Status & issues* | DF-031-E001 |
| DS-362 | Flutter | [`onStatusAndIssues` manage_my_lockers_screen.dart:208-227](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L208-L227) | `onStatusAndIssues` | 208-227 | *Status & issues* and the row help icon open the same sheet | DF-031-E002 |
| DS-362 | Flutter | [`onStatusAndIssues` manage_my_lockers_content.dart:355-372](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L355-L372) | `onStatusAndIssues` | 355-372 | The *Status & issues* text button beside *Locations and lockers* | DF-031-E002 |
| DS-362 | API | [`loadLockerDashboard` alababee_api.dart:308-311](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L308-L311) | `loadLockerDashboard` | 308-311 | `GET /api/v1/locker-dashboard/user/{userId}` | DF-031-E001 |
| DS-362 | Backend | [`callerUserId` UserLockerDashboardController.kt:25-48](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/UserLockerDashboardController.kt#L25-L48) | `callerUserId` | 25-48 | The dashboard is built for the token's user; the path ID is ignored | DF-031-E001 |
| DS-362 | Backend | [`PreAuthorize` AdminLockerController.kt:33-36](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/AdminLockerController.kt#L33-L36) | `PreAuthorize` | 33-36 | The locker-issue controller is admin-only | DF-031-E009 |
| DS-362 | CMS | [`LockerSupportWorkspace` page.tsx:4-13](../../local/source/3lababee-cms-portal-only/src/app/dashboard/locker-support/page.tsx#L4-L13) | `LockerSupportWorkspace` | 4-13 | The admin locker-support workspace, fed by issues that admins create | DF-031-E009 |
| DS-363 | Figma | Unverified: Figma unavailable (D06); nodes Sites 252:685 and 1813:879 kept | — | — | — | — |
| DS-363 | APK | Binary inspection only (read-only): same support constants and strings in build 19; not observed at runtime | — | — | Build 19 carries the source's contacts and copy | DF-031-E006 |
| DS-363 | Flutter | [`_showStatusAndSupportSheet` manage_my_lockers_screen.dart:344-430](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L344-L430) | `_showStatusAndSupportSheet` | 344-430 | The sheet: title, optional context line, *Call support*, *WhatsApp support*; no API call | DF-031-E002 |
| DS-363 | Flutter | [`launchUrl` manage_my_lockers_screen.dart:391-400](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L391-L400) | `launchUrl` | 391-400 | `tel:` with the configured phone; a snackbar if it cannot open | DF-031-E002 |
| DS-363 | Flutter | [`externalApplication` manage_my_lockers_screen.dart:409-423](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L409-L423) | `externalApplication` | 409-423 | A WhatsApp click-to-chat link with no message text | DF-031-E002 |
| DS-363 | Flutter | [`_issueContextMessage` manage_my_lockers_screen.dart:467-477](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L467-L477) | `_issueContextMessage` | 467-477 | Location and locker code are shown in the sheet only; the locker ID is unused | DF-031-E002 |
| DS-363 | Flutter | [`onReportIssue` manage_my_lockers_content.dart:1153-1163](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L1153-L1163) | `onReportIssue` | 1153-1163 | The help icon on a locker row passes locker code, location and ID | DF-031-E002 |
| DS-363 | Flutter | [`onReportIssue` manage_my_lockers_content.dart:913-924](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L913-L924) | `onReportIssue` | 913-924 | *Contact support* on a location without reservations | DF-031-E002 |
| DS-363 | Flutter | [`SupportConstants` support_constants.dart:2-8](../../local/source/mobile-codex-release-feedback-20261025/lib/common/constants/support_constants.dart#L2-L8) | `SupportConstants` | 2-8 | Compiled e-mail, phone, display phone and WhatsApp (values not reproduced) | DF-031-E004 |
| DS-363 | Flutter | [`contactSupportScreen` app_router.dart:371-375](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L371-L375) | `contactSupportScreen` | 371-375 | The route to Contact support | DF-031-E003 |
| DS-363 | Flutter | [`contactSupportScreen` account_widget.dart:71-81](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/widget/account_widget.dart#L71-L81) | `contactSupportScreen` | 71-81 | The Account entry | DF-031-E003 |
| DS-363 | Flutter | [`contactSupportScreen` dashboard_drawer.dart:71-75](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/dashboard_drawer.dart#L71-L75) | `contactSupportScreen` | 71-75 | The customer drawer entry | DF-031-E003 |
| DS-363 | Flutter | [`ContactSupportScreen` contact_support_screen.dart:17-24](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/customer_support/contact_support_screen.dart#L17-L24) | `ContactSupportScreen` | 17-24 | The screen and its e-mail composer | DF-031-E003 |
| DS-363 | Flutter | [`_openWhatsApp` contact_support_screen.dart:26-38](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/customer_support/contact_support_screen.dart#L26-L38) | `_openWhatsApp` | 26-38 | Call and WhatsApp hand-offs with failure snackbars | DF-031-E003 |
| DS-363 | Flutter | [`support_available_24_7` contact_support_screen.dart:67-76](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/customer_support/contact_support_screen.dart#L67-L76) | `support_available_24_7` | 67-76 | The availability line | DF-031-E003 |
| DS-363 | Flutter | [`support_footer_note` contact_support_screen.dart:137-145](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/customer_support/contact_support_screen.dart#L137-L145) | `support_footer_note` | 137-145 | The reply-time footer | DF-031-E003 |
| DS-363 | Flutter | [`support_available_24_7` en.json:2662-2672](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2662-L2672) | `support_available_24_7` | 2662-2672 | Support copy; the same keys exist in `ar.json` | DF-031-E007 |
| DS-363 | Flutter | [`openTicketScreen` locker_dashboard_screen.dart:350-358](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L350-L358) | `openTicketScreen` | 350-358 | The locker set-up alert opens the ticket form without locker arguments | DF-031-E008 |
| DS-363 | Flutter | [`openTicketScreen` app_router.dart:376-390](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L376-L390) | `openTicketScreen` | 376-390 | The ticket route accepts locker code, location and ID | DF-031-E008 |
| DS-363 | Flutter | [`submit` open_ticket_screen.dart:67-107](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/customer_support/open_ticket_screen.dart#L67-L107) | `submit` | 67-107 | Sends the ticket; falls back to the mail app on failure | DF-031-E008 |
| DS-363 | API | [`submit` support_ticket_service.dart:9-38](../../local/source/mobile-codex-release-feedback-20261025/lib/application/support_ticket_service.dart#L9-L38) | `submit` | 9-38 | `POST /api/v1/support/tickets` through the raw HTTP client | DF-031-E008 |
| DS-363 | Backend | [`submitTicket` CustomerSupportController.kt:32-84](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/support/CustomerSupportController.kt#L32-L84) | `submitTicket` | 32-84 | Checks the token; returns 503 when mail delivery fails | DF-031-E008 |
| DS-363 | Backend | [`send` CustomerSupportService.kt:36-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/support/CustomerSupportService.kt#L36-L55) | `send` | 36-55 | E-mails the ticket to the configured mailbox; nothing is stored | DF-031-E008 |
| DS-363 | Backend | [`contactEmail` CustomerSupportController.kt:26-30](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/support/CustomerSupportController.kt#L26-L30) | `contactEmail` | 26-30 | A public support e-mail endpoint; the app does not call it | DF-031-E005 |
| DS-363 | Backend | [`supportWhatsApp` DispatchGuestPageRenderer.kt:21-27](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L21-L27) | `supportWhatsApp` | 21-27 | Server-configured phone and WhatsApp for the courier web page; the defaults equal the app constant | DF-031-E005 |
| DS-363 | Backend | [`reportIssue` AdminLockerController.kt:496-515](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/AdminLockerController.kt#L496-L515) | `reportIssue` | 496-515 | Locker issue creation exists for admins only; the app never calls it | DF-031-E009 |
| DS-363 | CMS | [`reportIssue` locker-admin.repository.ts:243-249](../../local/source/3lababee-cms-portal-only/src/infrastructure/repositories/locker-admin.repository.ts#L243-L249) | `reportIssue` | 243-249 | The CMS, not the app, creates locker issues | DF-031-E009 |
| DS-363 | CMS | [`support/tickets` Sidebar.tsx:131](../../local/source/3lababee-cms-portal-only/src/presentation/components/Sidebar.tsx#L131) | `support/tickets` | 131 | Connect support tickets for drivers; the customer app does not feed them | DF-031-E009 |
| DS-363 | Flutter | [`VendorSettingsScreen` vendor_home_screen.dart:57-78](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_home/vendor_home_screen.dart#L57-L78) | `VendorSettingsScreen` | 57-78 | The vendor shell's tabs (dashboard, shop, settings); no support entry | DF-031-E016 |
| DS-363 | External | Phone dialler, WhatsApp or a browser, and the mail app, through the platform URL launcher | — | — | Hand-off outside the app; not observable offline | DF-031-E002, DF-031-E003 |
| DS-364 | Figma | Unverified: Figma unavailable (D06); node Sites 496:1051 kept | — | — | — | — |
| DS-364 | APK | Binary inspection only (read-only): gift preferences route present, menu label key absent; no account-deletion or server-logout path | — | — | Corroborates the source for build 19 | DF-031-E006 |
| DS-364 | Flutter | [`AccountScreen` home_screen.dart:92-95](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/home/home_screen.dart#L92-L95) | `AccountScreen` | 92-95 | The Account tab in the home shell | DF-031-E010 |
| DS-364 | Flutter | [`accountScreen` dashboard_drawer.dart:54-58](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/dashboard_drawer.dart#L54-L58) | `accountScreen` | 54-58 | The drawer entry | DF-031-E010 |
| DS-364 | Flutter | [`accountScreen` app_router.dart:339-345](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L339-L345) | `accountScreen` | 339-345 | The route, with AccountBloc | DF-031-E010 |
| DS-364 | Flutter | [`loadAccount` account_bloc.dart:59-76](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/bloc/account_bloc.dart#L59-L76) | `loadAccount` | 59-76 | Remote profile, then cache, then Guest | DF-031-E010 |
| DS-364 | Flutter | [`EnableGuestModeState` account_screen.dart:43-88](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/account_screen.dart#L43-L88) | `EnableGuestModeState` | 43-88 | The loaded and Guest layouts | DF-031-E010 |
| DS-364 | Flutter | [`appVersion` account_bloc.dart:28](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/bloc/account_bloc.dart#L28) | `appVersion` | 28 | The fixed version string shown in the footer | DF-031-E010 |
| DS-364 | Flutter | [`switch_vendor_account` personal_widget.dart:69-95](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/widget/personal_widget.dart#L69-L95) | `switch_vendor_account` | 69-95 | Stores the vendor view, then opens Become a vendor, vendor home or Under review | DF-031-E011 |
| DS-364 | Flutter | [`SetVendorViewEvent` account_bloc.dart:48-55](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/bloc/account_bloc.dart#L48-L55) | `SetVendorViewEvent` | 48-55 | Writes the vendor view; sign-out is started without being awaited | DF-031-E011, DF-031-E014 |
| DS-364 | Flutter | [`effectiveAccountView` account_landing_route.dart:12-26](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/account_landing_route.dart#L12-L26) | `effectiveAccountView` | 12-26 | At start-up the vendor shell needs an active shop | DF-031-E011 |
| DS-364 | Flutter | [`_resolveLandingRoute` splash_bloc.dart:132-140](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/bloc/splash_bloc.dart#L132-L140) | `_resolveLandingRoute` | 132-140 | Discards a stored view that the profile does not support | DF-031-E011 |
| DS-364 | Flutter | [`rememberPreferred` account_switch.dart:16-31](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/account_switch.dart#L16-L31) | `rememberPreferred` | 16-31 | Captain switches are remembered for the next sign-in | DF-031-E011 |
| DS-364 | Flutter | [`preferredFor` auth_navigation.dart:26-47](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/auth_navigation.dart#L26-L47) | `preferredFor` | 26-47 | The next sign-in opens the remembered shell; vendor switches are never remembered | DF-031-E011 |
| DS-364 | Flutter | [`GiftPreferencesScreen` gift_preferences_screen.dart:146-153](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_preferences_screen.dart#L146-L153) | `GiftPreferencesScreen` | 146-153 | The gift preferences screen | DF-031-E012 |
| DS-364 | Flutter | [`giftPreferencesScreen` app_router.dart:832-840](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L832-L840) | `giftPreferencesScreen` | 832-840 | Its route; nothing in `lib/` navigates to it | DF-031-E012 |
| DS-364 | Flutter | [`gift_preferences_menu` en.json:1400](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1400) | `gift_preferences_menu` | 1400 | A translated menu label that no code uses | DF-031-E012 |
| DS-364 | Flutter | [`_loadPreferences` my_gifts.dart:52-70](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/my_gifts.dart#L52-L70) | `_loadPreferences` | 52-70 | Dashboard card: after a failed load, receiving shows as on | DF-031-E012 |
| DS-364 | Flutter | [`_prefsBodyForToggle` my_gifts.dart:110-146](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/my_gifts.dart#L110-L146) | `_prefsBodyForToggle` | 110-146 | The toggle sends the cached preferences with three fields changed | DF-031-E012 |
| DS-364 | API | [`getGiftPreferences` alababee_api.dart:1356-1365](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1356-L1365) | `getGiftPreferences` | 1356-1365 | GET and PUT gift preferences | DF-031-E012 |
| DS-364 | Backend | [`updateGiftPreferences` GiftLockerController.kt:177-187](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L177-L187) | `updateGiftPreferences` | 177-187 | The user comes from the token | DF-031-E012 |
| DS-364 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | The `X-User-Id` header the app sends is not trusted | DF-031-E012 |
| DS-364 | Backend | [`updateGiftPreferences` GiftPreferenceServiceImpl.kt:34-56](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftPreferenceServiceImpl.kt#L34-L56) | `updateGiftPreferences` | 34-56 | Replaces every preference field | DF-031-E012 |
| DS-364 | DB | [`gift_preferences` V76__gift_and_delivery_preferences.sql:8](../../local/source/3lababee-new/src/main/resources/db/migration/V76__gift_and_delivery_preferences.sql#L8) | `gift_preferences` | 8 | The table is created by a migration | DF-031-E012 |
| DS-364 | Flutter | [`showLanguagePickerDialog` account_widget.dart:50-59](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/widget/account_widget.dart#L50-L59) | `showLanguagePickerDialog` | 50-59 | *Change Language* on Account | DF-031-E013 |
| DS-364 | Flutter | [`switchAppLocale` settings_screen.dart:33-44](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/settings/settings_screen.dart#L33-L44) | `switchAppLocale` | 33-44 | The language choice in the drawer's Settings | DF-031-E013 |
| DS-364 | Flutter | [`switchAppLocale` locale_switch.dart:7-14](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locale_switch.dart#L7-L14) | `switchAppLocale` | 7-14 | Sets the app locale and a device flag; no server call | DF-031-E013 |
| DS-364 | Flutter | [`acceptLanguageHeader` in the request interceptor, lines 16-26](../../local/source/mobile-codex-release-feedback-20261025/lib/application/network/token_interceptor.dart#L16-L26) | `acceptLanguageHeader` | 16-26 | The header is read from a key that nothing sets, so it is always "en" | DF-031-E013 |
| DS-364 | Flutter | [`UpdateProfileBody` update_profile_body.dart:6-19](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/requests/update_profile/update_profile_body.dart#L6-L19) | `UpdateProfileBody` | 6-19 | The profile update carries no locale | DF-031-E013 |
| DS-364 | Backend | [`UpdateProfileRequest` Dto.kt:190-205](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/dto/Dto.kt#L190-L205) | `UpdateProfileRequest` | 190-205 | The server accepts a locale | DF-031-E013 |
| DS-364 | Backend | [`wantsArabic` NotificationTemplateResolver.kt:28-54](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/templates/service/NotificationTemplateResolver.kt#L28-L54) | `wantsArabic` | 28-54 | Push templates are rendered in the stored locale | DF-031-E013 |
| DS-364 | DB | [`locale` AppUser.kt:89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/domain/AppUser.kt#L89) | `locale` | 89 | The stored locale, default 'en'; `app_users` predates the migrations (SYS-F003) | DF-031-E013 |
| DS-364 | Flutter | [`LogoutEvent` account_widget.dart:83-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/widget/account_widget.dart#L83-L98) | `LogoutEvent` | 83-98 | Logout after a confirmation dialog | DF-031-E014 |
| DS-364 | Flutter | [`logout` auth_repository_imp.dart:265-317](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/auth_repository_imp.dart#L265-L317) | `logout` | 265-317 | Unregisters push, clears device data, signs out of Firebase; no server logout | DF-031-E014 |
| DS-364 | Flutter | [`unregisterFcmTokenFromBackend` firebase_messaging_service.dart:461-505](../../local/source/mobile-codex-release-feedback-20261025/lib/managers/firebase_messaging_service.dart#L461-L505) | `unregisterFcmTokenFromBackend` | 461-505 | Errors are swallowed; offline, it waits for the request timeout | DF-031-E014 |
| DS-364 | Flutter | [`handleExpiredSession` session_expiry_handler.dart:38-64](../../local/source/mobile-codex-release-feedback-20261025/lib/application/network/session_expiry_handler.dart#L38-L64) | `handleExpiredSession` | 38-64 | Session expiry: central sign-out and a message | DF-031-E014 |
| DS-364 | Backend | [`logout` AuthController.kt:618-656](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/AuthController.kt#L618-L656) | `logout` | 618-656 | Server logout that revokes the session; the app never calls it | DF-031-E014 |
| DS-364 | Backend | [`validateOwnedSession` JwtAuthenticationFilter.kt:52-69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/JwtAuthenticationFilter.kt#L52-L69) | `validateOwnedSession` | 52-69 | Access and refresh tokens of a revoked session are refused | DF-031-E014 |
| DS-364 | Backend | [`deleteAccount` AuthController.kt:1343-1372](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/AuthController.kt#L1343-L1372) | `deleteAccount` | 1343-1372 | Account deletion endpoint; no app caller | DF-031-E015 |
| DS-364 | Backend | [`deleteAccount` UserManagementService.kt:471-487](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserManagementService.kt#L471-L487) | `deleteAccount` | 471-487 | Soft delete: the account is deactivated and renamed; phone and e-mail are kept | DF-031-E015 |
| DS-364 | API | [`loadProfile` alababee_api.dart:140-141](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L140-L141) | `loadProfile` | 140-141 | `GET /api/auth/profile` | DF-031-E010 |
| DS-364 | Backend | [`getProfile` AuthController.kt:782-796](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/AuthController.kt#L782-L796) | `getProfile` | 782-796 | The profile endpoint | DF-031-E010 |
| — | Flutter | [`SwitchAccountEvent` vendor_settings_screen.dart:80-123](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_settings/vendor_settings_screen.dart#L80-L123) | `SwitchAccountEvent` | 80-123 | Vendor settings (UI-235): *Switch to user*, delivery switch, FAQs, Logout without confirmation | DF-031-E011, DF-031-E016 |
| — | Flutter | [`SwitchAccountEvent` vendor_settings_bloc.dart:47-50](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_settings/bloc/vendor_settings_bloc.dart#L47-L50) | `SwitchAccountEvent` | 47-50 | *Switch to user* stores the view; the choice is not remembered for the next sign-in | DF-031-E011 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 No locker subscription | DS-362 | Precondition | Source-derived | Not designed | The subscribe view is shown and *Status & issues* is absent. Support stays reachable from Account and the drawer. | Partially Collected | DF-031-E001 | — |
| NS-2 Dashboard load fails or the device is offline | DS-362 | Offline | Source-derived | The user can retry | An error with *Retry*. A failed silent refresh keeps the data and shows a stale-data banner. | Partially Collected | DF-031-E001 | — |
| NS-3 Manage my lockers opened from a notification without a cached user | DS-362 | Navigation | Source-derived | A usable screen or a clear error | Untranslated "Invalid user" with no retry | Partially Collected | DF-031-E001 | — |
| NS-4 No phone dialler (tablet without telephony) | DS-363 | Hardware | Source-derived | Designed: phone support offered | The launch fails and the snackbar shows *Could not open phone dialer.* No alternative is suggested in the sheet; the Contact support screen also offers e-mail. | Partially Collected | DF-031-E002, DF-031-E003 | — |
| NS-5 WhatsApp not installed | DS-363 | External | Unverified | Designed: WhatsApp support offered | Implemented: the click-to-chat link goes to an external app. Unverified: a browser normally opens it, and the snackbar appears only if no app can handle the link. | Partially Collected | DF-031-E002, DF-031-E003 | — |
| NS-6 Offline when choosing WhatsApp or e-mail | DS-363 | Offline | Unverified | The user knows the contact failed | The hand-off leaves the app; the page, chat or mail send cannot complete, and the app gives no notice | Not Collected | — | — |
| NS-7 Locker context in an issue report | DS-363 | Data hand-off | Source-derived | Proposed: support receives the location and locker identified | The sheet shows location and locker code but passes neither to the dialler nor to WhatsApp, and nothing is recorded | Partially Collected | DF-031-E002, DF-031-E009 | DF-031-F001 |
| NS-8 Ticket e-mail delivery fails on the server | DS-363 | Failure | Source-derived | The user can still reach support | The server returns 503. The form opens the mail app with the same subject and body, or shows *could not open email*. | Partially Collected | DF-031-E008 | — |
| NS-9 Vendor in the vendor shell needs support | DS-363 | Permission | Source-derived | Designed: actor Customer or vendor | No support entry; the vendor must switch to the customer shell | Verified | DF-031-E016 | DF-031-F006 |
| NS-10 Profile load fails offline | DS-364 | Offline | Source-derived | The user sees their account or a clear error | The cached profile is shown without notice. With no cache, *Guest* appears with a reduced menu (language, FAQs, Contact support, Logout). | Partially Collected | DF-031-E010 | — |
| NS-11 Gift receive toggle after a failed preference load | DS-364 | Data integrity | Source-derived | Preferences are not changed unintentionally | The toggle shows "on" whatever is stored. A tap sends only three fields, so the server's full replacement resets the other gift preferences to their defaults. Practical effect is low today because no reachable screen sets them. | Partially Collected | DF-031-E012 | — |
| NS-12 Switch to vendor with no shop, a shop under review, or an approved but inactive shop | DS-364 | Role routing | Source-derived | Open (Q-018) | Become a vendor; Under review; vendor home now but the shopper shell at the next start. The vendor view is stored before the destination is known. | Partially Collected | DF-031-E011 | — |
| NS-13 Session expired while on Account | DS-364 | Session | Source-derived | The user is told and can sign in again | Central handler: loaders closed, device cleared, message shown, sign-in opened | Partially Collected | DF-031-E014 | — |
| NS-14 Sign-out, online or offline | DS-364 | Security | Source-derived | Proposed: the server session ends | Device data is cleared; the server session is never revoked. Offline, the push-token removal waits for the timeout and fails silently, and sign-in has already opened. | Verified | DF-031-E006, DF-031-E014 | DF-031-F005 |
| NS-15 Language changed to Arabic | DS-364 | Localization | Source-derived | Proposed: server messages follow the chosen language | The app UI switches; the server locale stays at its default, so Arabic push templates are never selected | Verified | DF-031-E013 | DF-031-F007 |
| NS-16 User wants to delete the account | DS-364 | Privacy | Source-derived | Proposed: deletion can be started in the app | No in-app path exists. The server endpoint exists but has no caller. | Verified | DF-031-E006, DF-031-E015 | DF-031-F008 |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-031-E001 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart:336-347, 431-444`; `lib/application/app_router.dart:789-796`; `lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart:169-206`; `.../manage_my_lockers/bloc/manage_my_lockers_bloc.dart:17-45`; `lib/data/api_services/alababee_api.dart:308-311`. Backend: `main/locker/UserLockerDashboardController.kt:25-48` | 2026-12-23 | Yes | DS-362, UI-246 |
| DF-031-E002 | Source citation | Flutter | Mobile: `lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart:208-227, 344-430, 467-477`; `.../manage_my_lockers/widgets/manage_my_lockers_content.dart:355-372, 913-924, 1153-1163, 1331-1343` | 2026-12-23 | Yes | DS-362, DS-363, UI-247, DR-203, DF-031-F001 |
| DF-031-E003 | Source citation and search | Flutter | Mobile: `lib/presentation/screens/customer_support/contact_support_screen.dart:17-49, 67-155`; `lib/application/app_router.dart:371-375`; `lib/presentation/screens/account/widget/account_widget.dart:71-81`; `lib/presentation/screens/dashboard/widgets/dashboard_drawer.dart:71-75`. Search: `contactSupportScreen` is pushed only from Account, the customer drawer, captain screens and the delivery-person screen; not from sign-in or the vendor shell. | 2026-12-23 | Yes | DS-363, UI-196, DR-203, DF-031-F003 |
| DF-031-E004 | Source citation | Flutter | Mobile: `lib/common/constants/support_constants.dart:1-9` (values not reproduced); uses at `contact_support_screen.dart:27, 34, 41, 81, 87`, `manage_my_lockers_screen.dart:390-411`, `lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart:1433-1470`. The phone and WhatsApp constants hold the same number. | 2026-12-23 | Yes: no contact value recorded | DS-363, UI-247, UI-196, DR-203, DF-031-F002 |
| DF-031-E005 | Source citation and search | Backend, CMS | Backend: `main/support/CustomerSupportController.kt:26-30`; `main/support/CustomerSupportService.kt:15-20`; `main/order/dispatch/courier/DispatchGuestPageRenderer.kt:21-32`. Defaults were compared with the app constant (equal) and are not reproduced. Search: no app call to `support/contact-email`; no API returns phone or WhatsApp. CMS: `review_matrix.csv` DF-031 `cms` row (missing), and a repeat search of the CMS `src/` for WhatsApp and support-phone terms: only the Connect support-ticket pages matched. | 2026-12-23 | Yes: no contact value recorded | DF-031-F002 |
| DF-031-E006 | Binary inspection of build 19 (read-only, in memory, nothing extracted) | APK | `local/originals/alababee-1.0.0-19-release.apk`, entries `lib/x86_64/libapp.so` and `assets/flutter_assets/assets/translations/en.json` and `ar.json`. The four SupportConstants values are present. Both translation files equal the source (3,185 keys, no differing value). `gift_preferences_menu` is absent from the compiled code and `/giftPreferencesScreen` is present. There is no `auth/account` string, `auth/logout` appears only inside a package path, and there is no `admin/lockers` string. | 2026-12-23 | Yes: counts and comparisons only | DS-363, DS-364, DF-031-F002, DF-031-F003, DF-031-F004, DF-031-F005, DF-031-F008 |
| DF-031-E007 | Source citation | Flutter | Mobile: `assets/translations/en.json:465-466, 473-474, 2662-2672`, and the same keys in `ar.json` (2662, 2664, 2669) | 2026-12-23 | Yes | UI-196, DF-031-F003 |
| DF-031-E008 | Source citation | Flutter, API, Backend | Mobile: `lib/application/support_ticket_service.dart:9-38`; `lib/presentation/screens/customer_support/open_ticket_screen.dart:11-107`; `lib/application/app_router.dart:376-390`; `locker_dashboard_screen.dart:350-358`. Backend: `main/support/CustomerSupportController.kt:32-84`; `main/support/CustomerSupportService.kt:22-56` | 2026-12-23 | Yes | DS-362, DS-363, DF-031-F001 |
| DF-031-E009 | Source citation and search | Backend, CMS | Backend: `main/locker/AdminLockerController.kt:33-36, 496-515`; `main/locker/AdminLockerIssuesController.kt:29-32`. CMS: `src/app/dashboard/locker-support/page.tsx:4-13`; `src/presentation/components/lockers/LockerSupportWorkspace.tsx:51`; `src/infrastructure/repositories/locker-admin.repository.ts:89, 243-249`; `src/presentation/components/Sidebar.tsx:111, 131`; `src/infrastructure/services/support-tickets.service.ts:24`. Search: no `admin/lockers`, `/issues` or `reportIssue` in the app's `lib/`. `review_matrix.csv` DF-031 `cms` row (probable). | 2026-12-23 | Yes | DS-362, DS-363, DF-031-F001 |
| DF-031-E010 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/home/home_screen.dart:92-95`; `dashboard_drawer.dart:54-58`; `app_router.dart:339-345`; `lib/presentation/screens/account/account_screen.dart:43-88`; `account/widget/personal_widget.dart:29-115`; `account/widget/shop_widget.dart:23-42`; `account/widget/account_widget.dart:32-98`; `account/bloc/account_bloc.dart:28, 35-101`; `alababee_api.dart:140-141, 780-781`. Backend: `main/auth/AuthController.kt:782-796` | 2026-12-23 | Yes | DS-364, UI-252, DR-204 |
| DF-031-E011 | Source citation | Flutter | Mobile: `personal_widget.dart:69-95`; `account_bloc.dart:48-50`; `lib/application/account_view_prefs.dart:28-32, 63-81`; `lib/utils/account_switch.dart:16-46`; `lib/utils/account_landing_route.dart:12-26`; `lib/utils/auth_navigation.dart:26-47`; `lib/presentation/screens/splash_screen/bloc/splash_bloc.dart:132-140`; `lib/presentation/screens/vendor_flow/vendor_settings/vendor_settings_screen.dart:18-126`; `.../vendor_settings/bloc/vendor_settings_bloc.dart:34-50` | 2026-12-23 | Yes | DS-364, UI-235, DR-204, Q-018 |
| DF-031-E012 | Source citation and search | Flutter, API, Backend, DB | Mobile: `lib/presentation/screens/gift_flow/gift_preferences_screen.dart:146-153, 175-192, 254-280`; `app_router.dart:832-840`; `lib/common/constants/routes.dart:64`; `assets/translations/en.json:1400`; `lib/presentation/screens/dashboard/widgets/my_gifts.dart:52-70, 110-146`; `alababee_api.dart:1356-1365`. Backend: `main/gifts/GiftLockerController.kt:145-187`; `main/config/CurrentUserIdArgumentResolver.kt:13-37`; `main/gifts/service/GiftPreferenceServiceImpl.kt:34-56`. Resources: `db/migration/V76__gift_and_delivery_preferences.sql:8`. Search: no caller of `giftPreferencesScreen` or `GiftPreferencesScreen`, and no use of `gift_preferences_menu`, in `lib/`. The Account widgets, Settings, the drawer and vendor settings were enumerated. | 2026-12-23 | Yes | DS-364, UI-252, DR-204, DF-031-F004 |
| DF-031-E013 | Source citation and search | Flutter, Backend, DB | Mobile: `lib/presentation/screens/settings/settings_screen.dart:33-44`; `account_widget.dart:50-59`; `lib/utils/locale_switch.dart:7-14`; `lib/application/locale_prefs.dart:24-29`; `lib/application/network/token_interceptor.dart:14-26`; `lib/common/constants/keys.dart:33`; `lib/data/repository/auth_repository_imp.dart:269-280`; `lib/data/models/requests/update_profile/update_profile_body.dart:6-19`. Backend: `main/auth/dto/Dto.kt:190-205`; `main/auth/domain/AppUser.kt:89`; `main/notifications/AppPushNotificationService.kt:1043-1048`; `main/notifications/templates/service/NotificationTemplateResolver.kt:28-54`; `main/notifications/AppPushEventType.kt:8-17`. Search: `Keys.language` is written only when it is restored at sign-out; no migration seeds Arabic template copy. | 2026-12-23 | Yes | DS-364, DF-031-F007 |
| DF-031-E014 | Source citation and search | Flutter, Backend | Mobile: `account_widget.dart:83-98`; `account_bloc.dart:52-55`; `auth_repository_imp.dart:265-317`; `lib/managers/firebase_messaging_service.dart:461-505`; `lib/application/network/session_expiry_handler.dart:38-90`. Backend: `main/auth/AuthController.kt:618-656`; `main/auth/service/AuthServices.kt:954-973`; `main/config/JwtAuthenticationFilter.kt:52-69`. Search: no `auth/logout` path in `alababee_api.dart` or anywhere in `lib/`. | 2026-12-23 | Yes | DS-364, DF-031-F005 |
| DF-031-E015 | Source search and citation | Flutter, Backend | Search of `lib/`, `assets/translations/` and `alababee_api.dart` for delete-account and deactivate terms: no account deletion. Backend: `main/auth/AuthController.kt:1343-1372`; `main/auth/service/UserManagementService.kt:471-487`; `main/auth/repo/UserRepository.kt:262-272` | 2026-12-23 | Yes | DS-364, DF-031-F008 |
| DF-031-E016 | Source search | Flutter | Mobile: `lib/presentation/screens/vendor_flow/vendor_home/vendor_home_screen.dart:57-78`; `vendor_settings_screen.dart:72-126`; `lib/presentation/screens/faq/faq_screen.dart` (no support link). Search of `lib/presentation/screens/vendor_flow/` for Contact support, ticket and support-launcher calls: one match, the delivery-person screen, which is not part of the vendor shell. App-wide callers of `contactSupportScreen` and `openTicketScreen` were enumerated. | 2026-12-23 | Yes | DS-363, UI-235, DR-203, DF-031-F006 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-018 | DS-362 and DS-363 (UI-247, UI-196, DR-203): who owns requests on each support channel, and whether an issue report is recorded. DS-364 (UI-252, DR-204) and UI-235: which roles may switch and where each switch leads. Whether the vendor shell carries a support entry. | Every step, every screen except UI-246, both rules and the whole flow stay *Notes only* until it is decided. The build offers phone and WhatsApp from a compiled constant, records nothing, and routes the vendor switch by shop status. | [Q-018](../QUESTIONS_AND_CONFLICTS.md#q-018) | Drafted |

## 12. Findings

### DF-031-F001 · Issue reports from Manage my lockers create no record and drop the locker context

| Field | Value |
|---|---|
| Category | Operational Gap |
| Affected flow, steps, screens and rules | DF-031 · DS-362, DS-363 · UI-247 · DR-203 |
| Affected actor | Customer with a locker subscription; locker support operators |
| Preconditions | Signed in, with an active locker subscription and a locker problem |
| Reproduction steps | Not reproducible at runtime: the screen is behind sign-in (RTB-E014). Source path: Manage my lockers → *Status & issues*, or the help icon on a locker row → sheet → *Call support* or *WhatsApp support*. |
| Expected behaviour | Designed: the sheet leads to phone or WhatsApp support (DS-362, DS-363, DR-203), and "Support receives contact through the selected channel". Who owns the requests is open (Q-018). No design statement requires a record. Proposed (operational baseline): a locker problem reported in the app reaches the team that works locker issues, with the locker identified. Implemented elsewhere in the code: the ticket form and its backend accept locker code, location and locker ID (DF-031-E008), and the CMS has a locker-issue workspace (DF-031-E009). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the sheet shows the location and locker code but passes neither to the dialler nor to WhatsApp; the WhatsApp link carries no message text. The locker ID argument is unused, and no API call is made (DF-031-E002). The locker-issue endpoints that feed the CMS workspace are admin-only, and the app never calls them (DF-031-E009). The ticket form that does carry locker context opens only from the locker set-up alert, without locker arguments. Its tickets are e-mailed and not stored (DF-031-E008). |
| Evidence IDs | DF-031-E002, DF-031-E008, DF-031-E009 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The sheet was built as a contact shortcut only, and no issue-capture path joins the app to the locker-issue workspace. *Not Applicable*: no designed or approved behaviour requires a record; the gap is operational. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The customer must describe the location and locker again by phone or chat, and has no reference to follow up. |
| Business impact | Locker faults reported by customers are not counted or tracked unless support transcribes them, so repeat faults and response times cannot be measured. |
| Operational impact | For each report, support must identify the locker by hand and enter it in the CMS workspace if it is to be tracked. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Once Q-018 names the owner: prefill the WhatsApp message with the location and locker code (smallest change). Route the row help icon to the existing ticket form with locker context. Later, let the app create a locker-issue record through a customer-facing endpoint that appears in the CMS workspace. |
| Alternatives | Keep contact-only support and have support log each call in the CMS by hand. |
| Acceptance criteria | A report from a locker row reaches the support owner with the location and locker identified. If decided, it also appears in the CMS locker-support workspace. |
| Retest requirements | On the non-production backend, report from a locker row by WhatsApp and by ticket. Confirm that the context arrives and, if applicable, that the record appears in the CMS. |
| Shared reference | None. SYS-F004 does not apply, because the CMS page exists. |
| Status | Draft |

### DF-031-F002 · Support phone and WhatsApp are compiled into the app

| Field | Value |
|---|---|
| Category | Operational Gap |
| Affected flow, steps, screens and rules | DF-031 · DS-363 · UI-247, UI-196 · DR-203 |
| Affected actor | Customers and vendors; operations |
| Preconditions | The support number changes, or the line is unavailable |
| Reproduction steps | Not reproducible at runtime. Static and binary evidence only. |
| Expected behaviour | Proposed (operational baseline; no handoff statement): support contacts can be changed without an app release, from one source shared by the app and the server. Implemented on the server: the support e-mail, and the phone and WhatsApp on the courier web page, come from server configuration (DF-031-E005). |
| Observed behaviour | Not observed at runtime. Binary: build 19 contains the same four constant values (DF-031-E006). |
| Source-derived behaviour | Implemented: `SupportConstants` holds the e-mail, phone, display phone and WhatsApp, and four screens read them (DF-031-E004). No API supplies phone or WhatsApp. The public `support/contact-email` endpoint exists but the app does not call it. The CMS has no support-contact setting (DF-031-E005). |
| Evidence IDs | DF-031-E004, DF-031-E005, DF-031-E006 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The contacts were defined as app constants. The server's support settings were added separately for the courier page and e-mail tickets. *Not Applicable*: no design or decision states where the contacts are configured. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | None today. If the number changes, installed apps keep offering the old number until users update. |
| Business impact | Changing the support line depends on an app release and on users updating. |
| Operational impact | Three copies of the same contacts (the app constant, the server phone and WhatsApp settings, the server e-mail setting) must be kept in step by hand. |
| Recommendation type | Implement |
| Recommended correction | Serve phone, WhatsApp and e-mail from one server setting by extending the public contact endpoint. Cache it in the app and keep the constant only as an offline fallback. Expose the setting in the CMS. |
| Alternatives | Keep the constants and document a release procedure for contact changes. |
| Acceptance criteria | Changing the setting on the non-production server changes the contacts in the app without a new build. Offline, the last known or fallback contacts are shown. |
| Retest requirements | Change the setting, relaunch online and offline, and check both support surfaces and the courier page. |
| Shared reference | None. This is not SYS-F004, which explicitly leaves DF-031's support contacts to this review. |
| Status | Draft |

### DF-031-F003 · Contact support promises "Available 24/7" and a reply "within one business day"

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-031 · DS-363 · UI-196 |
| Affected actor | Customers |
| Preconditions | The Contact support screen is open |
| Reproduction steps | Not reproducible at runtime (behind sign-in). The copy is in the source and in build 19. |
| Expected behaviour | Designed: the handoff leaves response timing open ("Response timing and account-switch destinations are unverified"), and no business statement of support hours exists. Proposed: the screen states one service level that the business has decided. |
| Observed behaviour | Not observed at runtime. Binary: build 19 bundles the same English and Arabic strings (DF-031-E006). |
| Source-derived behaviour | Implemented: the screen opens with "Available 24/7" (and the Arabic equivalent). It labels *Call support* "Talk to someone now". It ends with "We usually reply within one business day." (DF-031-E003, DF-031-E007). |
| Evidence IDs | DF-031-E003, DF-031-E006, DF-031-E007 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The copy was written without a decided service level. *Not Applicable*: the design leaves response timing open. |
| Severity (proposed) | Low |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A customer may call at night expecting an answer, or wait a business day for a service presented as 24/7. |
| Business impact | A public service commitment the business may not meet; a trust risk. |
| Operational impact | Support is held to the stronger promise. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide the hours and target response time per channel, together with Q-018's owner. State them once, in both languages. |
| Alternatives | Remove both statements until a service level is decided. |
| Acceptance criteria | The screen shows one decided availability statement per channel, in English and Arabic. |
| Retest requirements | Contact support in both languages. |
| Shared reference | None |
| Status | Draft |

### DF-031-F004 · Gift preferences cannot be opened from account settings

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-031 · DS-364 · UI-252 · DR-204 |
| Affected actor | Customer |
| Preconditions | Signed in, with Account open |
| Reproduction steps | Not reproducible at runtime. Source: Account lists Personal Info, Favorites, Delivery requests, Switch to vendor account, Cart, Notifications, My 3lababee style, Change Language, FAQs, Contact support and Logout. Gift preferences is not among them. |
| Expected behaviour | Designed: "The account reference includes Gift preferences and Switch to vendor account" (DR-204, AC-2). |
| Observed behaviour | Not observed at runtime. Binary: build 19's compiled code contains the gift preferences route but not the `gift_preferences_menu` label key (DF-031-E006). |
| Source-derived behaviour | Implemented: GiftPreferencesScreen (GET and PUT gift preferences) and its route exist, but nothing navigates to it. The translation `gift_preferences_menu` ("Gift preferences") is unused. The dashboard *My Gifts* card offers only an on/off toggle for receiving gifts (DF-031-E012). |
| Evidence IDs | DF-031-E006, DF-031-E010, DF-031-E012 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The Account menu row was never added, or was removed, while the screen and route remained. *Missing* applies to the entry point, based on the completed search in DF-031-E012. The screen itself exists. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Customers cannot block gift types, limit gift value, set delivery windows or set auto-reject. They can only switch receiving on or off. |
| Business impact | Gift settings exist on the server but cannot be used. Unwanted gifts may lead to rejections or support contacts (not measured). |
| Operational impact | None |
| Recommendation type | Implement |
| Recommended correction | Add a Gift preferences row to Account that opens the existing route. Test the screen end to end, because no user has been able to reach it. |
| Alternatives | Open the preferences from the *My Gifts* card. |
| Acceptance criteria | Account shows Gift preferences in both languages and opens the screen. Saved values persist, and the *My Gifts* toggle reflects them. |
| Retest requirements | On the non-production backend: load, save, a load failure and a save failure, in both languages. |
| Shared reference | None |
| Status | Draft |

### DF-031-F005 · Sign-out leaves the server session active

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-031 · DS-364 · UI-252 (Account *Logout*), UI-235 (vendor settings *Logout*) |
| Affected actor | Every signed-in user |
| Preconditions | An access or refresh token was copied before sign-out, for example over the cleartext connection of SYS-F001 or from a device backup |
| Reproduction steps | Not reproducible in the isolated environment. Source and binary evidence. |
| Expected behaviour | Implemented (declared in the backend): `POST /api/auth/logout` is documented as "Logout user and invalidate session", and the authentication filter refuses access and refresh tokens of a revoked session (DF-031-E014). Proposed (security baseline): signing out ends the session on the server. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: *Logout* on Account and in vendor settings runs the shared sign-out. It unregisters the push token, clears local storage and signs out of Firebase. The API client has no logout method, and no code calls `auth/logout` (DF-031-E014). Build 19's compiled code contains no `auth/logout` API path (DF-031-E006). |
| Evidence IDs | DF-031-E006, DF-031-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Sign-out was implemented as a local clean-up, and the server's session revocation is never requested. Basis: Source-derived, corroborated by the build 19 binary; runtime equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A user who signs out, for example after noticing unusual activity or before handing over a phone, does not end the session. A copied token keeps working until the server session expires. |
| Business impact | The window for account takeover extends beyond sign-out, and personal data, orders and locker access stay exposed during it. Rated High under README 29.2 (b): a credential defect contained only by the need to already hold the token. It is escalated under README 24.3 rule 6. |
| Operational impact | Support cannot advise "sign out" as a containment step; revocation needs server-side action. |
| Recommendation type | Correct |
| Recommended correction | In the shared sign-out use case, call `POST /api/auth/logout` with the current token before local data is cleared, as a best-effort call with a short timeout. Every role's sign-out then benefits. Fix together with SYS-F001 and SYS-F002. |
| Alternatives | Add a server-side "sign out of all devices" action to Account. |
| Acceptance criteria | After sign-out, the non-production server refuses the previous access and refresh tokens with 401. |
| Retest requirements | On the non-production backend with a fictional account: sign in, record the token from a test proxy, sign out, then replay the token. The server must refuse it. |
| Shared reference | SYS-F001 makes token copying likely. The same sign-out code serves every role (see the notes). |
| Status | Draft |

### DF-031-F006 · The vendor shell has no route to support

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-031 · DS-363 · UI-235 · DR-203 |
| Affected actor | Vendor |
| Preconditions | Signed in, in the vendor view |
| Reproduction steps | Not reproducible at runtime. Source: the vendor home tabs are Dashboard, My Shop and Settings. Settings lists Switch to user, Switch to delivery account (captains only), FAQs and Logout. |
| Expected behaviour | Designed: the flow's actor and DR-203's actor are "Customer or vendor", and the completion is "Phone or WhatsApp support is offered". The handoff names no vendor entry point; UI-235's navigation endpoint is unverified. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: Contact support opens only from Account, the customer drawer, captain screens and the delivery-person screen. The locker set-up alert opens the ticket form. The vendor shell and the FAQ screen have no support link (DF-031-E016). |
| Evidence IDs | DF-031-E003, DF-031-E016 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | Support entries were added to the customer and captain shells only. *Missing* is based on the completed search in DF-031-E016. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A vendor with an order, payout or shop problem must know to switch to the customer shell to find Contact support. |
| Business impact | Slower resolution for vendors, who are business partners (not measured). |
| Operational impact | None directly |
| Recommendation type | Implement |
| Recommended correction | Add Contact support to vendor settings. If Q-018 decides on a separate vendor channel, point the entry there. |
| Alternatives | Add a support link to the FAQ screen, which both shells use. |
| Acceptance criteria | A vendor reaches phone and WhatsApp support from the vendor shell, in both languages. |
| Retest requirements | A fictional vendor on the non-production backend, in both languages. |
| Shared reference | None |
| Status | Draft |

### DF-031-F007 · The language choice is not sent to the server

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-031 · DS-364 · UI-252 |
| Affected actor | Users of any role who choose Arabic in the app |
| Preconditions | The app language is set to Arabic, and an active notification template has Arabic copy |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Implemented (declared in the backend): push templates are rendered in the recipient's stored locale, and the profile update accepts a locale (DF-031-E013). Proposed: messages the server sends to a user use the language that user chose in the app. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: *Change Language* on Account and the language choice in Settings switch the app locale and record that a choice was made, on the device only. The profile update body has no locale. The `Accept-Language` header is read from a stored key that nothing sets, so it is always "en"; the server does not read it. The server's stored locale defaults to 'en' (DF-031-E013). |
| Evidence IDs | DF-031-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Language is treated as a device preference, and no profile update carries it. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Latent today. The server's default push copy is English and no migration seeds Arabic template text. Once Arabic templates are added and activated, users who chose Arabic will still receive English. |
| Business impact | Translation work on notification templates would not reach the users it is meant for. |
| Operational impact | A user's locale can be changed only through the admin user API. |
| Recommendation type | Correct |
| Recommended correction | Send the locale with the profile update when the language changes and after each sign-in. Set the `Accept-Language` header from the current app locale. |
| Alternatives | Have the server take the locale from the header on every authenticated request. |
| Acceptance criteria | After switching to Arabic, the user's stored locale is 'ar', and an active Arabic template is delivered in Arabic. |
| Retest requirements | On the non-production backend: switch the language, trigger a templated push, and check the stored locale. |
| Shared reference | None. Notification flows can cite this finding. |
| Status | Draft |

### DF-031-F008 · Account settings offer no account deletion

| Field | Value |
|---|---|
| Category | Missing Requirement |
| Affected flow, steps, screens and rules | DF-031 · DS-364 · UI-252 |
| Affected actor | Every registered user |
| Preconditions | A user wants their account and data removed |
| Reproduction steps | Not reproducible at runtime. |
| Expected behaviour | Proposed (platform baseline; no handoff statement): an app that lets users create an account also lets them start account deletion inside the app. Google Play's user data policy requires this for apps distributed there; the distribution channel is unverified. Implemented on the server: `DELETE /api/auth/account` (DF-031-E015). |
| Observed behaviour | Not observed at runtime. Binary: build 19 contains no `auth/account` path and no deletion text (DF-031-E006). |
| Source-derived behaviour | Implemented: there is no screen, translation or API client method for account deletion. The server endpoint is a soft delete: it deactivates the account, replaces the name, clears the image, timezone, locale, verification code and push token, and keeps the phone number and e-mail (DF-031-E015). |
| Evidence IDs | DF-031-E006, DF-031-E015 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The deletion endpoint was built on the server, but no app entry was added. *Missing* is based on the completed search in DF-031-E015. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A user cannot remove their account from the app and must find another channel. |
| Business impact | Possible store-policy enforcement against app updates, and a privacy-rights exposure. The server's deletion keeps the phone number and e-mail, so its scope also needs a privacy decision. |
| Operational impact | Deletion requests arrive through support and need manual handling. |
| Recommendation type | Implement |
| Recommended correction | Add *Delete account* to Account with a clear warning, re-authentication and confirmation. Call the existing endpoint, then sign out. Publish a matching web deletion link. Decide what the server deletion must erase or keep. |
| Alternatives | Start with a deletion request form that support processes, and a web link, while the full flow is built. |
| Acceptance criteria | A signed-in user can request deletion from Account. The account can no longer sign in, and the data handling matches the decided retention policy. |
| Retest requirements | A fictional account on the non-production backend: delete, try to sign in again, inspect the stored record. |
| Shared reference | None |
| Status | Draft |

The shared findings SYS-F001, SYS-F002 and SYS-F003 also apply to this flow's API calls and account data, as cited in section 6.

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-031-R01 | F. Improvement | Requires Product Decision | One support entry in every shell, with contacts served by the server, and locker reports that carry their context and create a trackable record | Addresses DF-031-F001, DF-031-F002 and DF-031-F006 together (DF-031-E002, DF-031-E005, DF-031-E008, DF-031-E009, DF-031-E016) | Yes: support owner and channels (Q-018) |
| DF-031-R02 | A. Business | Requires Product Decision | Decide the support hours and target response time per channel, then publish them once in both languages | The screen states two conflicting service levels (DF-031-E003, DF-031-E007; DF-031-F003) | Yes |

### DF-031-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: customers reach phone and WhatsApp from the locker sheet and the Contact support screen. The contacts are compiled in, and nothing is recorded. Vendors have no entry in their shell. The e-mail ticket form exists, but only the locker set-up alert uses it. |
| Intended behaviour | Designed: phone and WhatsApp support offered to a customer or vendor (DR-203); support receives contact through the selected channel. Ownership and response time are open (Q-018). |
| Identified problem | Reports arrive without context or a record, the contacts cannot be changed without a release, and vendors cannot find support in their shell. |
| Supporting evidence (IDs) | DF-031-E002, DF-031-E004, DF-031-E005, DF-031-E008, DF-031-E009, DF-031-E016 |
| Root cause | See DF-031-F001, DF-031-F002 and DF-031-F006 |
| User impact | Fewer repeated explanations, a reference to follow up, and help where vendors work. |
| Business impact | Hypothesis: faster resolution of locker faults and fewer repeat contacts. Not measured. |
| Operational impact | Support receives the locker context with each report, and locker faults become countable in the CMS. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: one support entry reachable from the customer shell, the vendor shell and the locker sheet. Contacts are served by the server, with the compiled value as an offline fallback. The WhatsApp message is prefilled with the location and locker code. A locker report also creates a ticket or locker-issue record, as Q-018 decides, visible in the CMS. |
| Alternatives, with advantages and disadvantages | (a) Prefill only: the smallest change, but no record. (b) Send locker reports through the existing ticket form: the context arrives by e-mail, but nothing is stored. (c) A customer-facing locker-issue endpoint that feeds the CMS workspace: tracked, but needs a backend change and an operating owner. (d) Reuse the Connect ticket model for customers and vendors: full tracking, but the largest change. |
| Dependencies and implementation considerations | Q-018 (owner per channel); a server contact setting and its CMS page; translations; DF-031-R02 for the service-level copy. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: a shorter time from report to resolution and fewer contacts per fault. Measure both from ticket or issue timestamps before and after the change. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-031-F001, DF-031-F002 and DF-031-F006 |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (support ownership and channels, Q-018) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Locker sheet or Contact support (customer shell only)"] --> a2["Dialler or WhatsApp, compiled number, no context"]
    a2 --> a3["Support, no record"]
    a4["Vendor shell"] -. "no entry" .-> a1
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Support entry in customer and vendor shells and on the locker sheet"] --> b2["Contacts from the server, fallback in app"]
    b2 --> b3["WhatsApp prefilled with location and locker"]
    b1 --> b4["Locker report creates a ticket or issue record"]
    b4 --> b5["CMS locker-support workspace, owner per Q-018"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-031 (whole flow) | Notes only | Unverified | Partially Collected | DF-031-E002, DF-031-E003, DF-031-E010, DF-031-E012, DF-031-E014 | The source offers phone and WhatsApp support to customers and the account role switch. Gift preferences are not reachable from Account, vendors have no support entry, and issue reports are not recorded. Build 19 was not observed past sign-in. The design verdict waits for Q-018 (support ownership and role-switch routing). |
| `DF-031/DS-362` | Approve | Unverified | Partially Collected | DF-031-E001, DF-031-E002, DF-031-E009 | In the source, *Status & issues* on Manage my lockers opens a contact sheet. What the sheet should show as status, and whether an issue is recorded, is open under Q-018. |
| `DF-031/DS-362/UI-246` | Approve | Unverified | Partially Collected | DF-031-E001 | Clear as the entry to Status & issues for a locker subscriber. Not observed in build 19. |
| `DF-031/DS-362/UI-247` | Notes only | Unverified | Partially Collected | DF-031-E002 | In the source, the sheet shows contacts only, with no status list. Its designed content is unverified (Figma unavailable), and issue handling is open under Q-018. |
| `DF-031/DS-363` | Notes only | Unverified | Partially Collected | DF-031-E002, DF-031-E003, DF-031-E004, DF-031-E006, DF-031-E008, DF-031-E016 | Phone and WhatsApp are offered in the source, from compiled contacts. Who owns each channel is open under Q-018. Vendors have no entry in their shell. |
| `DF-031/DS-363/UI-247` | Approve | Unverified | Partially Collected | DF-031-E002, DF-031-E004 | In the source, the sheet hands off directly to the dialler or WhatsApp and does not open the Contact support screen. The locker context is not passed on. |
| `DF-031/DS-363/UI-196` | Notes only | Unverified | Partially Collected | DF-031-E003, DF-031-E004, DF-031-E007 | In the source, the screen offers e-mail, phone and WhatsApp. The service-level copy (24/7 and one business day) needs a decision. |
| `DF-031/DS-364` | Notes only | Unverified | Partially Collected | DF-031-E010, DF-031-E011, DF-031-E012, DF-031-E013, DF-031-E014, DF-031-E015 | In the source, Account has *Switch to vendor account* but no Gift preferences. Switch destinations are open under Q-018. Sign-out does not end the server session. |
| `DF-031/DS-364/UI-252` | Notes only | Unverified | Partially Collected | DF-031-E010, DF-031-E012 | Gift preferences is missing from Account in the source, although the screen exists. There is no account deletion. |
| `DF-031/UI-235` | Notes only | Unverified | Partially Collected | DF-031-E011, DF-031-E016 | Vendor settings has *Switch to user* but no Contact support. Its place in the flow is unassigned in the handoff. |
| `DF-031/DR-203` | Approve | Unverified | Partially Collected | DF-031-E002, DF-031-E003, DF-031-E004, DF-031-E016 | Implemented in the source for customers on two surfaces. Request ownership per channel is open under Q-018. |
| `DF-031/DR-204` | Notes only | Unverified | Partially Collected | DF-031-E010, DF-031-E011, DF-031-E012 | Switch to vendor account is present in the source; Gift preferences is not. Switch routing is open under Q-018. |

## 15. Remaining limitations

- No DF-031 screen was reached in build 19. The app has no guest entry and the emulator has no backend or test account, so runtime stopped at sign-in (RTB-E014). Every assessment is source-derived and stays *Unverified* until a non-production backend and fictional accounts exist.
- Figma is unavailable (D06). The designed content of UI-246, UI-247, UI-252 and UI-235 is known only from handoff titles. The nodes are embedded screenshots, so no visual equivalence is claimed.
- The source declares build 16. The build 19 inspection (DF-031-E006) shows identical translation files and the same support constants, and corroborates the absence of the gift preferences label, account deletion and server logout paths. Code equivalence beyond those strings is not proven (D07).
- The hand-off behaviour with no dialler, without WhatsApp, or offline depends on the device and the installed apps. It was not exercised (NS-4 to NS-6).
- Server-side session lifetime, mail delivery configuration and support settings live in configuration files that were not opened. Their values are unknown.
- Whether the server refuses requests from a deactivated vendor who still has an approved review status was not traced (NS-12).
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
| Export check (exported count equals approved items) | 12 of 12 flow items and 1 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-031 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:34:07.672Z) |
| Native submission status | Submitted in the explorer and exported natively; 13 records in the flow export |
| Expected scoped decision items | 12 |
| Submitted scoped decision items | 12 |
| Approved count | 4 |
| Rejected count | 0 |
| Notes-only count | 8 |
| Linked questions answered | 1 (Q-018) |
| Linked conflicts answered | 0 |
| Missing review items | 0 |
| Pending management decisions | Q-018 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `7a74df9ef7157d170c3e903fc6ad94a85de778e4c6a07e410042da03e30edeb0`) |

### Submission summary

- **Overall engineering assessment.** The support and account journeys are partly designed. The support hand-over and the account entries are clear, while what the locker sheet shows as status, the support hours and the account-switch destinations remain open. The source implements most of the journey for customers; nothing was observed in build 19 beyond sign-in, although the build 19 package carries the same support strings and contact constants as the source. Four of the twelve items are approved and eight wait for Q-018.
- **Main strengths.** phone and WhatsApp support on both the locker sheet and the Contact support screen (AC-1, DR-203); a role switch that routes by shop status; expired sessions handled centrally.
- **Main concerns.** sign-out does not end the server session (DF-031-F005, High); Gift preferences cannot be opened from Account although its screen exists, so AC-2 is not met in source (DF-031-F004); locker issue reports create no record and drop the locker context (DF-031-F001); the vendor shell has no route to support (DF-031-F006); there is no account deletion (DF-031-F008); the contacts are compiled into the app (DF-031-F002); the screen states two service levels (DF-031-F003); the language choice stays on the device (DF-031-F007).
- **Remaining implementation risks.** runtime behaviour, the hand-offs to the dialler and WhatsApp, the Arabic layout and accessibility are unverified; code equivalence between build 19 and the build 16 source is unproven beyond the strings and constants compared.
- **Remaining business decisions.** Q-018, which must settle who owns each support channel, the support hours, whether issue reports are recorded, which roles may switch and where each switch leads.
- **Recommended improvements.** call the server sign-out and add the Gift preferences entry before release, add support to the vendor shell, decide Q-018 and the deletion scope, then retest on an isolated backend with fictional accounts. Evidence: source verified (build 16); runtime pending; business decision pending: Q-018.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 3 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-031/DS-362` | Notes only | Approve | The navigation from the overview to the sheet is clear under every Q-018 option; the open questions concern the sheet's status content and issue recording, which stay Notes only on the sheet at this step. |
| `DF-031/DS-363/UI-247` | Notes only | Approve | The sheet's hand-over to phone and WhatsApp is clear and required by AC-1 whoever owns the requests; the direct hand-off and the dropped context are implementation gaps, not design ambiguity. |
| `DF-031/DR-203` | Notes only | Approve | Request ownership under Q-018 does not change the phone and WhatsApp presentation that the rule and AC-1 require, so the rule can be approved; ownership is carried in the whole-flow note. |
