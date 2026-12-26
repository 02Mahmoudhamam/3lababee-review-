# DF-019 · Handle a pending locker purchase: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | When a customer starts a locker purchase while an earlier one still awaits approval, tell them, and let them either buy another locker or look at the earlier request. |
| Main users | Signed-in customers with a locker purchase awaiting administrator approval |
| Current implementation | Source-derived only. On opening the buy-locker screen, the app loads the customer's purchase requests and keeps those at the *Pending approval* stage. If any exist, a full-page prompt replaces the purchase flow, with two actions. *Yes, buy another locker* continues to the purchase flow (DF-027). *Follow the previous request* shows a tracking card for each pending request. No server rule limits the number of pending requests. |
| Main observations | Source-derived. Both designed actions exist in English and Arabic, and the prompt copy matches DR-003. The prompt is a full page under the app bar rather than the designed modal. The second action reads *Follow the previous request* instead of *View Previous Request*. A failed check blocks purchase until *Retry* succeeds. Neither the previous-request view nor Manage my lockers offers withdrawal to a customer who already holds a subscription (DF-019-F001). While pending, the customer sees no amount due and has no way to pay (DF-027-F001). There is no time-out. |
| Evidence limitations | Not observed in build 19. The flow needs sign-in, a backend and a fictional customer with a pending purchase. Runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06), so the modal is known only from the handoff text. Code equivalence with build 19 is not proven (D07). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 2 Approve, 0 Reject, 5 Notes only; whole flow Notes only. Draft before revalidation: Consistent with the design in the source but not verified at runtime, so every item is *Unverified* with *Partially Collected* evidence. Design: *Notes only* until Q-014 decides what a customer may do while a purchase is pending and where the two actions lead. UI-001 is proposed for approval. DR-001 waits for the rule's own product decision on the other Home entries (Q-018, Q-022). One Medium finding. DF-027-F001, DF-027-F003 and DF-027-F004 also apply. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 2/2 · screen-at-step items 3/3 · rules 2/2 · acceptance criteria 2/2 · linked Q 1 · linked CF 0 · findings 1 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-019 · Handle a pending locker purchase |
| Domain | Lockers and parcels |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-019 · `local/workbooks/DF-019.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-019) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Handle a pending locker purchase. |
| Business area | Lockers and parcels |
| Actors | Primary: Customer · others: none |
| Trigger | Choose Buy Your Locker from Home. |
| Preconditions | A previous locker purchase request is awaiting approval. |
| Inputs | Not stated in the ticket. Implemented: the choice between the two actions. |
| Outputs | Not stated in the ticket. Implemented: the purchase flow (DF-027), or a read-only view of the pending requests. No data changes in this flow. |
| Completion condition | Customer can select Buy Another Locker or View Previous Request. The two destination screens are unverified. |
| Upstream dependencies | None |
| Downstream handoffs | None |
| Blocking decision | Branch · Q-014 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-179 opens Locker Purchase Pending (UI-002). | Source-derived: when a request at *Pending approval* exists, the buy-locker screen shows the pending prompt instead of the purchase flow. It is a full page, not a modal. Not observed in build 19. | Partially Collected | DF-019-E001, DF-019-E004 |
| AC-2 | DS-180 exposes both purchase and previous-request actions. | Source-derived: *Yes, buy another locker* and *Follow the previous request* are both present, in English and Arabic. Not observed in build 19. | Partially Collected | DF-019-E001, DF-019-E002 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). The customer taps *Buy your locker* on Home. The buy-locker screen shows a spinner while it loads the customer's purchase requests. It keeps those whose stage is *Pending approval*, newest first. If the load fails, a message asks the customer to retry before starting another request, and purchase stays blocked. If no request is pending, the purchase flow of DF-027 opens. Otherwise a full-page card with an hourglass icon reads *Your previous locker purchase request is awaiting admin approval. Would you like to buy another locker?* It offers *Yes, buy another locker* and *Follow the previous request*. The first opens the purchase flow on the same screen. The second opens *Track Locker Order*, with one tracking card per pending request; Back returns to the prompt. Neither destination offers withdrawal or payment.

```mermaid
flowchart LR
  H["Home: Buy your locker"] --> C["Load my purchase requests"]
  C -- "load fails" --> E["Message and Retry; purchase blocked"]
  E -- Retry --> C
  C -- "none pending approval" --> F["Purchase flow (DF-027)"]
  C -- "one or more pending approval" --> P["Pending prompt (full page)"]
  P -- "Yes, buy another locker" --> F
  P -- "Follow the previous request" --> T["Track Locker Order: one card per pending request"]
  T -- Back --> P
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-179 · Buy Your Locker / Add New Locker

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Buy Your Locker / Add New Locker — A previous locker purchase request is awaiting admin approval (from the dialog text) |
| Expected system response (Designed) | Home → Pending locker purchase (Canvas annotation) |
| Observed in build 19 | Not observed. The entry is the Home *Buy your locker* tile, behind sign-in. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-019 row). |
| Source-derived behaviour (Implemented) | Implemented: the Home tile *Buy your locker* opens the buy-locker screen with the user ID (DF-019-E003). The screen calls `GET /api/v1/locker-subscriptions/requests/my`; the server takes the user from the token. The screen keeps requests whose stage is *Pending approval*, newest first (DF-019-E001, DF-019-E004, DF-019-E006). If one or more remain, it shows `PendingLockerPurchasePrompt`: a full-page card under the *Buy new lockers* app bar and its help button. The card holds the prompt text and the two actions (DF-019-E001, DF-019-E002). A code comment records that the prompt was built without a Figma or attachment source. |
| Source-derived reading | Partly consistent: the prompt, its trigger and its copy match the design. It is a full page rather than the designed modal. |
| Next state | The pending prompt (UI-002 role) |
| Alternative branches | No pending request: the purchase flow opens directly (DF-027, DS-223). An approved purchase not yet active is at stage *Approved*, so it does not trigger the prompt (DF-019-E004). |
| Error scenarios | The check fails: *We couldn't check your previous locker purchase. Retry before starting another request.* with *Retry*. Purchase is blocked until the check succeeds (DF-019-E001). No user ID: a fixed English *Invalid user* text (DF-019-E001). |
| Screens | UI-001, UI-002 |
| Rules | DR-001, DR-003 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-019-E001, DF-019-E002, DF-019-E003, DF-019-E004 |
| Findings | — |
| Outstanding questions | Q-014: what a customer may do while a purchase is pending, including whether a second purchase is allowed |

### DS-180 · "Yes, Buy Another Locker" or "View Previous Request"

| Field | Value |
|---|---|
| Actor | Customer |
| User action | "Yes, Buy Another Locker" or "View Previous Request" — Neither destination is drawn • Existing request pending |
| Expected system response (Designed) | Pending locker purchase → unverified destination • Alternate evidence: Pending locker purchase → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Yes, buy another locker* sets a flag and shows the purchase flow on the same screen (DF-027, DS-223) (DF-019-E001). *Follow the previous request* shows *Track Locker Order*, with one tracking card per pending request. Each card shows the stage, the timeline, the location, the billing cycle and the submission date; it has no withdraw action. Back returns to the prompt (DF-019-E001, DF-019-E004). The server accepts the new purchase whatever is pending (DF-019-E006, DF-019-E007). |
| Source-derived reading | Consistent: both designed actions exist and lead to sensible destinations, which the design does not draw. The second label differs (*Follow the previous request* against *View Previous Request*). |
| Next state | The purchase flow (DF-027, DS-223), or the *Track Locker Order* view |
| Alternative branches | System Back on the prompt leaves the screen. After *Yes, buy another locker*, Back on the location step also leaves the screen; it does not return to the prompt (DF-019-E001). |
| Error scenarios | Withdrawal is not offered here, nor in Manage my lockers when the customer already holds a subscription (DF-019-F001). Where the app does offer it, it checks only the status. So a pending request with a payment under review is shown as withdrawable, and the server refuses with WITHDRAW_AFTER_PAYMENT (DF-019-E005, DF-019-E006). Neither destination allows payment (DF-027-F001). |
| Screens | UI-002 |
| Rules | DR-003 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-019-E001, DF-019-E002, DF-019-E004, DF-019-E005, DF-019-E006, DF-019-E007 |
| Findings | DF-019-F001 |
| Outstanding questions | Q-014 and DR-003's product decision: where *Buy Another Locker* and *View Previous Request* lead, and whether a pending purchase may be cancelled from there |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-179 | UI-001 | Design 4192:523, Design 4278:1286 | Home: "Hi Maya! Your smart locker journey starts here". Smart Shops, Add New Locker / Buy Your Locker, My Orders And Lockers, My Gifts, Services, My Delivery. "!" info icons: Primary screen | Approve | Unverified | Partially Collected | DF-019-E003 | Home offers the *Buy your locker* tile that starts this step, among six entries matching DR-001's list. Q-014 does not affect the entry. The "!" markers belong to DR-002, outside this flow; in the source only *My Delivery* has one. No visual equivalence is claimed. |
| DS-179 | UI-002 | Design 5189:1145 | "Locker Purchase Pending … Would you like to buy another locker?" — "Yes, Buy Another Locker" / "View Previous Request": Modal (pasted image) | Notes only | Unverified | Partially Collected | DF-019-E001, DF-019-E002 | Implemented as a full-page card, not a modal, with no separate *Locker Purchase Pending* title; the app bar reads *Buy new lockers*. The copy matches; the second label differs. The actions and their destinations wait for Q-014. |
| DS-180 | UI-002 | Design 5189:1145 | "Locker Purchase Pending … Would you like to buy another locker?" — "Yes, Buy Another Locker" / "View Previous Request": Modal (pasted image) | Notes only | Unverified | Partially Collected | DF-019-E001, DF-019-E004, DF-019-E005 | Both actions are present. The previous-request view shows tracking cards without withdrawal (DF-019-F001). The destinations wait for Q-014. |

### Screen observations

- **Language.** The prompt, its actions, the load-failure message and the *Track Locker Order* title have English and Arabic keys (DF-019-E002). *Invalid user* is a fixed English string.
- **Presentation.** The prompt is centred, limited to 520 logical pixels wide and scrollable, so it adapts to small and large screens (DF-019-E001). Runtime layout, large text and TalkBack were not exercised.
- **Home.** The six tiles can be reordered by long press for the session; the order is not saved (DF-019-E003).
- Figma is unavailable, so no visual equivalence with the pasted modal is claimed.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-001 · Home offers these entries: Smart Shops, Add New Locker / Buy Your Locker, My Orders And Lockers, My Gifts, Services, My Delivery.

| Field | Value |
|---|---|
| Requirement | Home offers these entries: Smart Shops, Add New Locker / Buy Your Locker, My Orders And Lockers, My Gifts, Services, My Delivery. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens Home |
| Enforced at | Flutter Home: [`_order` main_dashboard_body.dart:57-65](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/main_dashboard_body.dart#L57-L65) and the tile widgets |
| Implementation behaviour | Implemented: six tiles in this order: *Buy your locker*, *Smart Shop*, *My Gifts*, *My Orders And Lockers*, *My Delivery*, *Services*. A long press reorders them for the session (DF-019-E003). |
| User-facing behaviour | Implemented: English and Arabic labels. *Smart Shop* is singular. Only the *Buy your locker* variant of the locker entry exists. *My Delivery* carries an info icon with a coming-soon note (scope under Q-018, DF-031). |
| Exceptions | None for the Buy entry used by this flow |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-019-E003 |
| Rationale | The rule's own product decision is open: "Which Home entries should open a destination in the release?" (Q-018, Q-022). That decides the other entries. The Buy entry this flow needs is present and not in doubt. Q-018's DR-001 context is drafted with DF-031. |
| Findings | — |

### DR-003 · The pending-purchase dialog offers buying another locker or viewing the previous request.

| Field | Value |
|---|---|
| Requirement | The pending-purchase dialog offers buying another locker or viewing the previous request. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Customer selects Buy Your Locker while a previous request awaits approval |
| Enforced at | Flutter only: [`PendingLockerPurchasePrompt` buy_locker_subscription_screen.dart:180-187](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L180-L187). The server does not enforce it. |
| Implementation behaviour | Implemented: the prompt appears when at least one request is at *Pending approval* and the customer has not chosen to buy another. It offers the two actions (DF-019-E001, DF-019-E004). |
| User-facing behaviour | Implemented: *Your previous locker purchase request is awaiting admin approval. Would you like to buy another locker?*, with *Yes, buy another locker* and *Follow the previous request* (DF-019-E002). |
| Exceptions | A failed check blocks purchase until *Retry* succeeds. An approved but inactive purchase does not trigger the prompt. The previous-request view offers no withdrawal (DF-019-F001). |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-019-E001, DF-019-E002, DF-019-E004 |
| Rationale | The rule's product decision ("Where should Buy Another Locker and View Previous Request lead?") is open under Q-014. The build's destinations are proposed in the Q-014 answer. |
| Findings | DF-019-F001 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The prompt reduces accidental duplicate purchases without blocking a deliberate second one. With no payment path and no time-out, pending requests can accumulate, and the prompt repeats for each new purchase. | DF-019-E001, DF-019-E007 | DF-027-F001, Q-014 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | It matches DR-003. Both destinations are reasonable and connect to DF-027 and Manage my lockers. Open under Q-014: whether several pending purchases are allowed, whether a customer may cancel, and what happens to unpaid requests. | DF-019-E001, DF-019-E006 | Q-014, DF-019-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Clear copy in both languages, a help button and a responsive card. Friction: no withdrawal for customers who already hold a locker, a different second label, a fixed English *Invalid user*, and a failed check that blocks purchase. | DF-019-E001, DF-019-E002, DF-019-E005 | DF-019-F001, DF-019-R01 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | The pending filter runs on the client, from the server stage. Identity comes from the token. A load race is guarded by a generation counter. The app ignores the server's `canWithdraw` and uses the status alone. The server accepts duplicates without an idempotency key (DF-027-F004). Shared: SYS-F001, SYS-F002 (transport) and SYS-F003 (tables). | DF-019-E001, DF-019-E004, DF-019-E005, DF-019-E006 | DF-019-F001, DF-027-F004, SYS-F001, SYS-F002, SYS-F003 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Operators see pending requests in the CMS and can approve or reject them. A customer who holds a locker and wants to cancel a pending purchase must contact support, who can only reject. No job expires stale requests. | DF-019-E005, DF-019-E007, DF-019-E008 | DF-019-F001, DF-027-F003 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Turn the prompt into a status point: show each pending request's payment state and next step, and allow withdrawal where the server permits it. | DF-019-E001, DF-019-E006 | DF-019-R01, DF-019-R02 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The entry needs sign-in, a backend and a pending purchase. The isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-019). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Home, *Buy your locker* tile (signed in, with a request at *Pending approval*) |
| Evidence still needed | Use the approved non-production backend with a fictional customer and one, then two, pending purchases. Capture the prompt in English and Arabic, both actions, Back from each destination, and a failed check with *Retry*. Repeat with a customer who already holds a subscription (withdrawal visibility), and with a request whose payment is under review (withdraw refused). Make no real payment. |

## 8. Source traceability

Roots: mobile `mobile-codex-release-feedback-20261025/`; backend `3lababee-new/src/main/kotlin/org/cyber/alababee/`; cms `3lababee-cms-portal-only/`.

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06); nodes Design 4192:523, 4278:1286 (UI-001) and 5189:1145 (UI-002) kept | — | — | The modal is known from the handoff text only | — |
| All | APK | Unverified: not reachable without sign-in and a backend; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-179 | Flutter | [`onAddTap` dashboard_screen.dart:161-168](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/dashboard_screen.dart#L161-L168) | `onAddTap` | 161-168 | The Home tile opens the buy-locker route | DF-019-E003 |
| DS-179 | Flutter | [`_order` main_dashboard_body.dart:57-65](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/main_dashboard_body.dart#L57-L65) | `_order` | 57-65 | Six Home entries (DR-001) | DF-019-E003 |
| DS-179 | Flutter | [`ReorderableWrap` main_dashboard_body.dart:132-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/main_dashboard_body.dart#L132-L142) | `ReorderableWrap` | 132-142 | Long-press reorder, kept in memory only | DF-019-E003 |
| DS-179 | Flutter | [`book_a_locker` add_view.dart:44-49](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/add_view.dart#L44-L49) | `book_a_locker` | 44-49 | Tile label *Buy your locker* | DF-019-E003 |
| DS-179 | Flutter | [`info_outline` my_delivery.dart:42-47](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/widgets/my_delivery.dart#L42-L47) | `info_outline` | 42-47 | The only Home info icon, with a coming-soon note | DF-019-E003 |
| DS-179 | Flutter | [`buyLockerSubscriptionScreen` app_router.dart:798-802](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L798-L802) | `buyLockerSubscriptionScreen` | 798-802 | Router case | DF-019-E003 |
| DS-179 | Flutter | [`_buyAnotherConfirmed` buy_locker_subscription_screen.dart:53-60](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L53-L60) | `_buyAnotherConfirmed` | 53-60 | Screen flags for the prompt; no bloc | DF-019-E001 |
| DS-179 | Flutter | [`_loadPendingRequests` buy_locker_subscription_screen.dart:86-130](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L86-L130) | `_loadPendingRequests` | 86-130 | Loads requests, keeps *Pending approval*, newest first; failure flag | DF-019-E001 |
| DS-179 | Flutter | [`build` buy_locker_subscription_screen.dart:133-146](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L133-L146) | `build` | 133-146 | No user ID: fixed English *Invalid user* | DF-019-E001 |
| DS-179 | Flutter | [`locker_pending_request_load_failed` buy_locker_subscription_screen.dart:148-178](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L148-L178) | `locker_pending_request_load_failed` | 148-178 | Spinner; failure message with *Retry* | DF-019-E001 |
| DS-179 | Flutter | [`PendingLockerPurchasePrompt` buy_locker_subscription_screen.dart:180-187](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L180-L187) | `PendingLockerPurchasePrompt` | 180-187 | Prompt shown while pending requests exist | DF-019-E001 |
| DS-179 | Flutter | [`_buyLockerAppBar` buy_locker_subscription_screen.dart:295-301](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L295-L301) | `_buyLockerAppBar` | 295-301 | App bar with the help button | DF-019-E001 |
| DS-179 | Flutter | [`PendingLockerPurchasePrompt` buy_locker_subscription_screen.dart:303-376](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L303-L376) | `PendingLockerPurchasePrompt` | 303-376 | Full-page card; comment: no Figma source; the two action keys | DF-019-E001 |
| DS-179 | Flutter | [`locker_follow_previous_action` en.json:1638-1640](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1638-L1640) | `locker_follow_previous_action` | 1638-1640 | Second action label, failure message, prompt text | DF-019-E002 |
| DS-179 | Flutter | [`lockerOrderStageOf` locker_request_tracking.dart:109-124](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locker_request_tracking.dart#L109-L124) | `lockerOrderStageOf` | 109-124 | Server stage, else status; default *Pending approval* | DF-019-E004 |
| DS-179 | API | [`getMySubscriptionRequests` alababee_api.dart:436-439](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L436-L439) | `getMySubscriptionRequests` | 436-439 | `GET v1/locker-subscriptions/requests/my` | DF-019-E004 |
| DS-179 | Backend | [`getMyRequests` LockerSubscriptionRequestController.kt:49-62](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt#L49-L62) | `getMyRequests` | 49-62 | The caller's requests with stage and timeline | DF-019-E006 |
| DS-180 | Flutter | [`locker_buy_another_action` en.json:1603](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1603) | `locker_buy_another_action` | 1603 | *Yes, buy another locker* | DF-019-E002 |
| DS-180 | Flutter | [`_previousRequestDetails` buy_locker_subscription_screen.dart:270-292](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart#L270-L292) | `_previousRequestDetails` | 270-292 | *Track Locker Order*: cards without a withdraw callback; Back to the prompt | DF-019-E001 |
| DS-180 | Flutter | [`_goBack` buy_locker_subscription_map_flow.dart:566-582](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_map_flow.dart#L566-L582) | `_goBack` | 566-582 | Back on the location step leaves the screen | DF-019-E001 |
| DS-180 | Flutter | [`LockerOrderTrackingCard` locker_order_tracking_card.dart:17-71](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/widgets/locker_order_tracking_card.dart#L17-L71) | `LockerOrderTrackingCard` | 17-71 | Card content; *Withdraw* only when a callback is given | DF-019-E004 |
| DS-180 | Flutter | [`NoSubscriptionLockersView` manage_my_lockers_screen.dart:185-192](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L185-L192) | `NoSubscriptionLockersView` | 185-192 | Withdrawal wired only when the customer has no subscription | DF-019-E005 |
| DS-180 | Flutter | [`onWithdraw` no_subscription_lockers_view.dart:42-51](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/no_subscription_lockers_view.dart#L42-L51) | `onWithdraw` | 42-51 | Offered when the status is PENDING; the server's `canWithdraw` is not read | DF-019-E005 |
| DS-180 | Flutter | [`LockerOrderTrackingCard` manage_my_lockers_content.dart:92-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L92-L96) | `LockerOrderTrackingCard` | 92-96 | With a subscription: cards without withdrawal | DF-019-E005 |
| DS-180 | API | [`withdrawSubscriptionRequest` alababee_api.dart:441-445](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L441-L445) | `withdrawSubscriptionRequest` | 441-445 | Withdraw call | DF-019-E004 |
| DS-180 | Backend | [`createRequest` LockerSubscriptionRequestService.kt:56-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt#L56-L121) | `createRequest` | 56-121 | No check for an existing pending request | DF-019-E006, DF-019-E007 |
| DS-180 | Backend | [`withdrawByUser` LockerSubscriptionRequestService.kt:251-272](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt#L251-L272) | `withdrawByUser` | 251-272 | Owner, PENDING, no money in flight; otherwise *contact support* | DF-019-E006 |
| DS-180 | Backend | [`canWithdraw` LockerRequestPaymentRules.kt:48-49](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/payment/LockerRequestPaymentRules.kt#L48-L49) | `canWithdraw` | 48-49 | Server rule sent to the app as `canWithdraw` | DF-019-E006 |
| All | CMS | [`listPendingSubscriptionRequests` locker-subscription.service.ts:384-399](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/locker-subscription.service.ts#L384-L399) | `listPendingSubscriptionRequests` | 384-399 | The admin approval the prompt refers to; approve and reject at 401-445 | DF-019-E008 |
| All | External | [`notifyLockerRequestStageChanged` AppPushNotificationService.kt:772-799](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L772-L799) | `notifyLockerRequestStageChanged` | 772-799 | The approval or rejection push that ends the pending state | DF-019-E009 |
| All | Backend | Searched: no scheduled job or expiry for purchase requests | — | — | Search record | DF-019-E007 |
| All | Device | Not applicable: no door or gateway action in a purchase prompt | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 The check fails (offline or server error) | DS-179 | Offline | Source-derived | A message and a retry | Message and *Retry*; purchase blocked until the check succeeds | Partially Collected | DF-019-E001 | — |
| NS-2 Two or more pending requests | DS-179, DS-180 | Duplicate | Source-derived | Open under Q-014 | All are listed, newest first; the server accepts any number | Partially Collected | DF-019-E001, DF-019-E006, DF-019-E007 | — (Q-014) |
| NS-3 A customer who holds a locker wants to cancel the pending purchase | DS-180 | Cancellation | Source-derived | Implemented (declared in the code): *Withdraw* is offered while the request can still be withdrawn | Not offered in the previous-request view or in Manage my lockers | Partially Collected | DF-019-E001, DF-019-E004, DF-019-E005, DF-019-E006 | DF-019-F001 |
| NS-4 Withdraw while a payment is under review | DS-180 | State transition | Source-derived | A clear refusal | The app offers it on any PENDING request; the server refuses with WITHDRAW_AFTER_PAYMENT; the message shown is unverified | Partially Collected | DF-019-E005, DF-019-E006 | — |
| NS-5 A pending request is never reviewed | DS-179 | Timeout | Source-derived | Proposed (platform practice): an expiry or a reminder | No scheduled job; the prompt repeats indefinitely | Partially Collected | DF-019-E007 | — (Q-014) |
| NS-6 The request is approved while the prompt is open | DS-180 | State | Source-derived | The current state is shown | Requests are loaded once per screen opening; the view is stale until reopened. A push announces the approval when push is enabled | Partially Collected | DF-019-E001, DF-019-E009 | — |
| NS-7 No user ID | DS-179 | Validation | Source-derived | A localized message | Fixed English *Invalid user* | Partially Collected | DF-019-E001 | — |
| NS-8 Retry after a timeout on the new purchase | DS-180 | Idempotency | Source-derived | One request | A duplicate request is possible (DF-027) | Partially Collected | DF-019-E006 | DF-027-F004 |
| NS-9 Arabic layout, large text and TalkBack | DS-179, DS-180 | Accessibility | Unverified | Readable, mirrored, operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-019-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/lockers_flow/buy_locker_subscription/buy_locker_subscription_screen.dart:53-60, 86-130, 133-188, 190-217, 270-292, 295-376`; `.../buy_locker_subscription/buy_locker_subscription_map_flow.dart:566-582` | 2026-12-23 | Yes | DS-179, DS-180, UI-002, DR-003, AC-1, AC-2, DF-019-F001 |
| DF-019-E002 | Source citation | Flutter | mobile: `assets/translations/en.json:117, 1188, 1603, 1638-1640, 2712` and the same keys in `ar.json` | 2026-12-23 | Yes | DS-179, DS-180, UI-002, DR-003, AC-2 |
| DF-019-E003 | Source citation | Flutter | mobile: `lib/presentation/screens/dashboard/dashboard_screen.dart:161-168`; `lib/presentation/screens/dashboard/widgets/main_dashboard_body.dart:57-76, 132-142`; `lib/presentation/screens/dashboard/widgets/add_view.dart:44-49`; `lib/presentation/screens/dashboard/widgets/my_delivery.dart:42-47`; `lib/application/app_router.dart:798-802`; `lib/common/constants/routes.dart:57`; `assets/translations/en.json:112, 1738, 1741, 1748, 1750, 2438` | 2026-12-23 | Yes | DS-179, UI-001, DR-001 |
| DF-019-E004 | Source citation | Flutter | mobile: `lib/utils/locker_request_tracking.dart:9-33, 109-134`; `lib/presentation/screens/lockers_flow/widgets/locker_order_tracking_card.dart:17-71, 182-190`; `lib/data/repository/locker_dashboard_repository_imp.dart:217-226`; `lib/data/api_services/alababee_api.dart:436-445`; `lib/data/models/responses/locker_subscription/subscription_request_item.dart:28-89` | 2026-12-23 | Yes | DS-179, DS-180, AC-1, DR-003 |
| DF-019-E005 | Source citation | Flutter | mobile: `lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart:185-192`; `.../manage_my_lockers/widgets/no_subscription_lockers_view.dart:28-51`; `.../manage_my_lockers/widgets/manage_my_lockers_content.dart:92-96`; `.../manage_my_lockers/bloc/manage_my_lockers_bloc.dart:97-120` | 2026-12-23 | Yes | DS-180, DF-019-F001 |
| DF-019-E006 | Source citation | Backend | backend: `main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt:33-62, 146-160`; `main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt:56-121, 251-272`; `main/locker/subscriptionrequest/payment/LockerRequestPaymentRules.kt:22-26, 48-49`; `main/locker/subscriptionrequest/dto/SubscriptionRequestDtos.kt:204-208` | 2026-12-23 | Yes | DS-179, DS-180, DF-019-F001 |
| DF-019-E007 | Search record | Backend | backend: `main/locker/LockerSubscriptionScheduler.kt:8-28` (no request job). The request repository is referenced only by the request service, the payment service and itself. `createRequest` (`LockerSubscriptionRequestService.kt:56-121`) has no existing-request check. | 2026-12-23 | Yes | DS-180, NS-2, NS-5 |
| DF-019-E008 | Source citation | CMS | cms: `src/infrastructure/services/locker-subscription.service.ts:384-445`; `src/presentation/components/lockers/LockerManagementDashboard.tsx:230-245, 1124-1150`; `src/app/dashboard/locker-subscriptions/page.tsx:4-7` | 2026-12-23 | Yes | DR-003 (admin approval), section 6 (E) |
| DF-019-E009 | Source citation | External | backend: `main/notifications/AppPushNotificationService.kt:772-799`; `main/locker/subscriptionrequest/LockerSubscriptionRequestService.kt:340-368` | 2026-12-23 | Yes | NS-6 |

Session evidence is cited, not registered: RTB-E014 marks the sign-in access boundary only ([RUNTIME.md](../RUNTIME.md)).

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-014 | DS-179 (what a customer may do while a purchase is pending; a second purchase); DS-180 and DR-003 (where the two actions lead; cancellation from the previous-request view); UI-002 | DS-179, DS-180, both UI-002 items, DR-003 and the whole flow stay *Notes only* until it is decided. UI-001 is proposed for approval, because Q-014 does not change the Home entry. Shared with DF-027, where the same record covers approval, delivery and activation authority. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-014) | Drafted |

## 12. Findings

### DF-019-F001 · A customer who already holds a locker cannot withdraw a pending purchase in the app

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-019 · DS-180 · UI-002 · DR-003 |
| Affected actor | Customer with at least one subscription and a purchase awaiting approval |
| Preconditions | The customer holds a subscription and has a request at PENDING with no money in flight |
| Reproduction steps | Not reproducible at runtime. Static. 1. Open *Buy your locker* and choose *Follow the previous request*: the cards have no *Withdraw*. 2. Open Manage my lockers: with a subscription, the cards are built without a withdraw callback. |
| Expected behaviour | Implemented (declared in the code): the card offers *Withdraw* "only while the request can still be withdrawn". The server allows withdrawal of any own PENDING request with no money in flight and sends `canWithdraw` to the app. Whether a customer may cancel while pending is open under Q-014. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: *Withdraw* is wired only in the view for customers with no subscription, and only when the status is PENDING. The previous-request view and the Manage my lockers content for subscribers build the card without the callback (DF-019-E001, DF-019-E005). The server would accept the withdrawal (DF-019-E006). The app does not read `canWithdraw` (DF-019-E004). |
| Evidence IDs | DF-019-E001, DF-019-E004, DF-019-E005, DF-019-E006 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Withdrawal was added to the no-subscription view only. The tracking card was reused elsewhere without the callback. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A second-locker buyer who changes their mind must contact support. Support can only have the request rejected. |
| Business impact | Stale pending requests and support contacts. No money is involved before payment. |
| Operational impact | Support and operators handle cancellations by rejection. |
| Recommendation type | Correct |
| Recommended correction | Pass a withdraw callback to every pending card, in the previous-request view and in Manage my lockers. Base its visibility on the server's `canWithdraw`, and refresh the list afterwards. |
| Alternatives | Show a *Contact support to cancel* action when `canWithdraw` is false because money is in flight. |
| Acceptance criteria | Every pending card whose request the server allows to be withdrawn offers *Withdraw*, whether or not the customer holds a subscription. A request with money in flight shows the support route instead. |
| Retest requirements | Non-production: customers with and without a subscription; a request with a payment under review. |
| Shared reference | Q-014 |
| Status | Draft |

The payment, refund and concurrency gaps that a pending purchase also faces are recorded once in DF-027: DF-027-F001 (no way to pay in the app), DF-027-F003 (rejection and refund ignore money already sent) and DF-027-F004 (no idempotency on create). Transport and schema risks are [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http), [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) and [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-019-R01 | C. UI/UX | Correct | Offer *Withdraw request* on every pending card the server allows to be withdrawn, using `canWithdraw`, in the previous-request view and in Manage my lockers | DF-019-F001 (DF-019-E001, DF-019-E005, DF-019-E006) | Yes: Q-014 confirms that a customer may cancel while pending |
| DF-019-R02 | B. Product | Requires Product Decision | Decide whether the prompt also shows each pending request's payment state and next step, once DF-027-R01 exists. Also decide whether unpaid requests expire. | DF-027-F001; no expiry job (DF-019-E004, DF-019-E007) | Yes: Q-014 (pending behaviour), Q-002 (payment timing) |

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-019 (whole flow) | Notes only | Unverified | Partially Collected | DF-019-E001, DF-019-E002, DF-019-E004, DF-019-E006 | In the source, the pending-purchase prompt and both actions are built in English and Arabic. Not yet observed in build 19 (no test account or backend). It is a full page rather than a modal. Pending behaviour and destinations wait for Q-014. |
| `DF-019/DS-179` | Approve | Unverified | Partially Collected | DF-019-E001, DF-019-E002, DF-019-E003, DF-019-E004 | *Buy your locker* checks for requests awaiting approval and shows the prompt if any exist. A failed check blocks purchase until Retry. |
| `DF-019/DS-179/UI-001` | Approve | Unverified | Partially Collected | DF-019-E003 | Home offers the *Buy your locker* tile among the six entries. |
| `DF-019/DS-179/UI-002` | Notes only | Unverified | Partially Collected | DF-019-E001, DF-019-E002 | A full-page prompt with the designed copy. The second action reads *Follow the previous request*. |
| `DF-019/DS-180` | Notes only | Unverified | Partially Collected | DF-019-E001, DF-019-E002, DF-019-E004, DF-019-E005, DF-019-E006, DF-019-E007 | Buy another opens the purchase flow. Follow the previous request shows its tracking card, without withdrawal for customers who already hold a locker. |
| `DF-019/DS-180/UI-002` | Notes only | Unverified | Partially Collected | DF-019-E001, DF-019-E004, DF-019-E005 | Both actions are present. Their destinations wait for Q-014. |
| `DF-019/DR-001` | Notes only | Unverified | Partially Collected | DF-019-E003 | All six Home entries are present. Which entries open a destination in the release waits for Q-018 and Q-022. |
| `DF-019/DR-003` | Notes only | Unverified | Partially Collected | DF-019-E001, DF-019-E002, DF-019-E004 | The prompt offers buying another locker or following the previous request. Where each leads waits for Q-014. |

## 15. Remaining limitations

- No runtime evidence: the flow needs sign-in, a backend and a pending purchase. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19; equivalence is not assumed (D07).
- Figma is unavailable (D06). The modal is known only from the handoff text, and the code comment says the prompt was built without a Figma source. No visual equivalence is claimed.
- How the app shows the server's WITHDRAW_AFTER_PAYMENT refusal (NS-4) was not traced.
- Push configuration was not read, so whether the approval or rejection push arrives is unverified.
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
| Export check (exported count equals approved items) | 8 of 8 flow items and 1 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-019 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:53.856Z) |
| Native submission status | Submitted in the explorer and exported natively; 9 records in the flow export |
| Expected scoped decision items | 8 |
| Submitted scoped decision items | 8 |
| Approved count | 2 |
| Rejected count | 0 |
| Notes-only count | 6 |
| Linked questions answered | 1 (Q-014) |
| Linked conflicts answered | 0 |
| Missing review items | 0 |
| Pending management decisions | Q-014 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `382473f70be6a995a6006c9ae99fa146c84dd18c409b3b3d1793f1fd6cdda767`) |

### Submission summary

- **Overall engineering assessment.** the designed flow, a pending-purchase prompt reached from the Home locker tile with two choices, is clear and is built in the source in English and Arabic, but where both choices lead and whether a second purchase is allowed while one is pending remain open under Q-014, so the flow as a whole cannot receive a verdict yet. Nothing was observed in build 19, which stopped at the sign-in boundary.
- **Main strengths.** the Home entry and the pending check are implemented as designed; a failed check blocks purchase until "Retry" rather than letting a duplicate through; the prompt copy matches the design.
- **Main concerns.** the prompt is a full page, not the designed modal, and the second action reads "Follow the previous request" rather than "View Previous Request". A customer who already holds a locker cannot withdraw a pending purchase in the app, although the server would accept it (DF-019-F001). Neither destination lets the customer pay (DF-027-F001).
- **Remaining implementation risks.** the server accepts a new purchase whatever is pending, so the prompt is the only guard; payment, refund and duplicate-creation gaps recorded in DF-027 also reach this flow.
- **Remaining business decisions.** Q-014 (repeat purchase while one is pending, and the destination and actions of the previous-request view). Q-018 and Q-022 govern which Home entries are live in the release.
- **Recommended improvements.** the product owner should decide Q-014 first; then the team should align the previous-request view with that decision, offer withdrawal on every pending card the server allows to be withdrawn, and retest with and without an existing subscription in a non-production environment.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 1 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-019/DS-179` | Notes only | Approve | The step itself, checking for a pending request and showing the notice before purchase, is clear and appropriate under every answer to Q-014; the open question governs the choices at DS-180, not this step. |
