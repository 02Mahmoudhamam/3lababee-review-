# 3lababee · Review Coverage

**Status:** internal review draft, awaiting Mahmoud Hamam's approval. Nothing has been submitted to the Flow Explorer.

This report states what the review covered, how deep the evidence goes, what it could not reach, and how its integrity was checked. Every count here can be recomputed with `tools/validate_workspace.py` and `tools/findings_register.py`.

## 1. Coverage against the design package

| Item | Covered | Note |
|---|---|---|
| Reviewable flows | 29 / 29 | Each has a review in `reviews/DF-xxx/REVIEW.md`; none is approved |
| Unique steps | 255 / 255 | 257 step occurrences, because two steps appear in two flows |
| Explorer decision items | 1,244 / 1,244 | Each has a draft design decision and implementation assessment |
| Design rules | 214 / 214 | 203 linked to flows; 11 reached only through Vendor banking |
| Acceptance criteria | 89 / 89 | Each flow review, section 2 |
| Open questions | 31 / 31 | 30 in the explorer and 1 found at runtime (Q-031); each has a drafted answer |
| Design conflicts | 25 / 25 | Each has a drafted answer |
| Vendor banking | Reviewed | [VENDOR_BANKING.md](../reviews/VENDOR_BANKING.md); its findings are SYS-F007 to SYS-F011 |
| Supporting references DF-023 and DF-030 | Cited as evidence | Not reviewable flows (SCOPE.md) |

### Screens

| Screen group | Count | Discussed in a review |
|---|---:|---:|
| Linked to one or more of the 29 flows | 250 | 250 |
| Vendor banking only (bank board) | 6 | 6 |
| Supporting references only (DF-023, DF-030) | 8 | 2 |
| Linked to no flow and no reference | 4 | 0 |
| **Total** | **268** | **258** |

The 10 screens not discussed are outside the flow scope. Six belong only to the supporting references, which are cited as evidence and not reviewed as flows: UI-155, UI-162, UI-165, UI-176, UI-193, UI-200. Four are linked to nothing in the package: UI-173, UI-215, UI-217, UI-261.

## 2. Depth of evidence

Coverage means that every item has a draft assessment. Depth means how far the evidence for that assessment goes. The two differ, because no authenticated journey could be run.

| Measure | Result |
|---|---|
| Design decisions (1,244 items) | *Approve* 351; *Notes only* 893, waiting for a question or conflict to be decided |
| Evidence status (1,244 items) | *Verified* 144; *Partially Collected* 1,100 |
| Implementation assessments (1,244 items) | *Unverified* 1,093; *Confirmed Mismatch* 86; *Missing* 41; *Partial Match* 13; *Verified Match* 11 |
| Findings (233) | Confidence *High* 6 (observed in build 19 and traced in source); *Medium* 227 (source-derived; about ten also with a partial offline observation) |

*Partially Collected* means the source was traced but the build 19 observation, which needs a backend, is missing. *Unverified* means the source reading exists but no runtime outcome was confirmed. Neither is a defect: the review never records inaccessible functionality as missing.

### Per flow

Counts follow the tracker in [SCOPE.md](../SCOPE.md). A step or assessment counts only when its evidence work is finished (*Verified*, *Conflicting* or *Unavailable*), so these columns measure evidence depth, not drafting progress. Implementation assessments exclude each flow's whole-flow decision item, so their total is 1,215 (1,244 minus 29).

| Flow | Steps with finished evidence | Design decisions | Implementation assessments with finished evidence | Layers with verified evidence | Findings | Blocking decision |
|---|---|---|---|---|---|---|
| [DF-001](../reviews/DF-001/REVIEW.md) · Breakfast subscription request | 3 / 14 | 83 / 83 | 9 / 82 | Flutter, API, Backend, DB, CMS | 8 (2 High, 4 Medium, 2 Low) | Q-009 (Branch) |
| [DF-002](../reviews/DF-002/REVIEW.md) · Dry-clean subscription request | 1 / 12 | 79 / 79 | 12 / 78 | Flutter, API, Backend, DB, CMS, External | 8 (4 High, 3 Medium, 1 Low) | Q-010 (Branch) |
| [DF-003](../reviews/DF-003/REVIEW.md) · Manage subscriptions and requests | 3 / 11 | 41 / 41 | 17 / 40 | Flutter, API, Backend, DB, CMS, External | 7 (2 High, 3 Medium, 2 Low) | Q-008 (Branch) |
| [DF-004](../reviews/DF-004/REVIEW.md) · Offer a breakfast service | 1 / 6 | 45 / 45 | 5 / 44 | Flutter, API, Backend, DB, CMS, External | 9 (3 High, 6 Low) | Q-010 (Branch) |
| [DF-005](../reviews/DF-005/REVIEW.md) · Offer a dry-clean service | 0 / 5 | 41 / 41 | 5 / 40 | Flutter, API, Backend, DB, CMS, External | 2 (1 High, 1 Low) | Q-010 (Branch) |
| [DF-006](../reviews/DF-006/REVIEW.md) · Manage service requests and subscriptions | 0 / 12 | 46 / 46 | 3 / 45 | Flutter, API, Backend, DB, CMS, External | 6 (1 High, 2 Medium, 3 Low) | Q-003 (Branch) |
| [DF-007](../reviews/DF-007/REVIEW.md) · Check out to a locker | 1 / 15 | 93 / 93 | 2 / 92 | Flutter, API, Backend, DB, CMS | 6 (3 Critical, 1 High, 2 Medium) | Q-006 (Branch) |
| [DF-008](../reviews/DF-008/REVIEW.md) · Check out to an address | 1 / 11 | 83 / 83 | 4 / 82 | Flutter, API, Backend, DB, CMS | 5 (1 High, 4 Low) | Q-002 (Branch) |
| [DF-009](../reviews/DF-009/REVIEW.md) · Process a shop order | 5 / 22 | 102 / 102 | 16 / 101 | Flutter, API, Backend, DB, CMS | 10 (1 High, 3 Medium, 6 Low) | Q-003 (Branch) |
| [DF-010](../reviews/DF-010/REVIEW.md) · Manage the delivery team | 0 / 7 | 37 / 37 | 0 / 36 | Flutter, API, Backend, DB, CMS | 7 (2 High, 5 Medium) | Q-012 (Branch) |
| [DF-011](../reviews/DF-011/REVIEW.md) · Join by vendor invitation | 0 / 8 | 39 / 39 | 0 / 38 | APK, Flutter, API, Backend, DB, CMS | 8 (4 High, 2 Medium, 2 Low) | Q-011 (Branch) |
| [DF-012](../reviews/DF-012/REVIEW.md) · Pick up and deliver an order | 0 / 18 | 73 / 73 | 3 / 72 | Flutter, API, Backend, DB, CMS | 9 (1 Critical, 6 High, 1 Medium, 1 Low) | Q-004 (Branch) |
| [DF-013](../reviews/DF-013/REVIEW.md) · Review history, earnings and profile | 0 / 6 | 22 / 22 | 5 / 21 | Flutter, API, Backend, DB, CMS | 10 (2 High, 6 Medium, 2 Low) | Q-018 (Branch) |
| [DF-014](../reviews/DF-014/REVIEW.md) · Receive an external delivery | 3 / 19 | 91 / 91 | 19 / 90 | Flutter, API, Backend, DB, CMS | 8 (1 Critical, 4 High, 2 Medium, 1 Low) | Q-004 (Branch) |
| [DF-015](../reviews/DF-015/REVIEW.md) · Schedule a locker-to-locker dispatch | 1 / 14 | 62 / 62 | 6 / 61 | Flutter, API, Backend, DB, CMS, External | 9 (1 Critical, 2 High, 5 Medium, 1 Low) | Q-006 (Branch) |
| [DF-016](../reviews/DF-016/REVIEW.md) · Move a parcel between lockers | 1 / 14 | 52 / 52 | 3 / 51 | APK, Flutter, API, Backend, CMS, External | 5 (3 High, 2 Medium) | Q-004 (Branch) |
| [DF-017](../reviews/DF-017/REVIEW.md) · Route a dispatch by recipient status | 1 / 5 | 24 / 24 | 4 / 23 | Flutter, API, Backend, DB | 5 (1 High, 2 Medium, 2 Low) | Q-006 (Whole flow) |
| [DF-018](../reviews/DF-018/REVIEW.md) · Change an assigned captain | 0 / 5 | 26 / 26 | 0 / 25 | Flutter, API, Backend, DB, CMS | 3 (2 High, 1 Medium) | Q-012 (Branch) |
| [DF-019](../reviews/DF-019/REVIEW.md) · Handle a pending locker purchase | 0 / 2 | 8 / 8 | 0 / 7 | Flutter, API, Backend, DB, CMS | 1 (1 Medium) | Q-014 (Branch) |
| [DF-020](../reviews/DF-020/REVIEW.md) · Send or receive a gift | 0 / 15 | 55 / 55 | 0 / 54 | APK, Flutter, API, Backend, DB, CMS | 10 (3 High, 4 Medium, 3 Low) | Q-006 (Branch) |
| [DF-021](../reviews/DF-021/REVIEW.md) · Manage and share locker access | 0 / 2 | 8 / 8 | 0 / 7 | Flutter, API, Backend, DB, CMS, External | 10 (1 Critical, 5 High, 4 Medium) | Q-005 (Whole flow) |
| [DF-022](../reviews/DF-022/REVIEW.md) · Contact a vendor about a completed order | 0 / 2 | 8 / 8 | 0 / 7 | Flutter, API, Backend, DB, CMS | 6 (1 Critical, 1 High, 4 Medium) | Q-008 (Branch) |
| [DF-024](../reviews/DF-024/REVIEW.md) · Sign in or recover an account | 1 / 4 | 16 / 16 | 5 / 15 | APK, Flutter, API, Backend, DB, CMS | 15 (1 Critical, 6 High, 4 Medium, 4 Low) | Q-011 (Branch) |
| [DF-025](../reviews/DF-025/REVIEW.md) · Explore the introductory slides | 4 / 4 | 12 / 12 | 11 / 11 | APK, Flutter, CMS | 4 (4 Low) | Q-018 (Branch) |
| [DF-026](../reviews/DF-026/REVIEW.md) · Browse a store and add to cart | 0 / 4 | 21 / 21 | 0 / 20 | APK, Flutter, API, Backend, DB, CMS | 8 (2 High, 5 Medium, 1 Low) | Q-006 (Downstream checkout) |
| [DF-027](../reviews/DF-027/REVIEW.md) · Buy, schedule and track a locker | 3 / 6 | 22 / 22 | 7 / 21 | APK, Flutter, API, Backend, DB, CMS | 8 (1 Critical, 3 High, 2 Medium, 2 Low) | Q-014 (Branch) |
| [DF-028](../reviews/DF-028/REVIEW.md) · Register a shop and manage its catalogue | 0 / 10 | 38 / 38 | 2 / 37 | Flutter, API, Backend, DB, CMS | 10 (1 Critical, 2 High, 3 Medium, 4 Low) | Q-011 (Branch) |
| [DF-029](../reviews/DF-029/REVIEW.md) · Apply for AI Reels | 0 / 1 | 5 / 5 | 0 / 4 | Flutter, API, Backend, DB, CMS | 3 (1 Medium, 2 Low) | Q-018 (After submission) |
| [DF-031](../reviews/DF-031/REVIEW.md) · Open account settings or contact support | 0 / 3 | 12 / 12 | 0 / 11 | APK, Flutter, API, Backend, DB, CMS | 8 (1 High, 4 Medium, 3 Low) | Q-018 (Branch) |
| **Total** | **29 / 257** | **1,244 / 1,244** | **138 / 1,215** | — | **208** | — |

## 3. Runtime inspection

| Session | Scope | Isolation |
|---|---|---|
| 1 (Phase 2) | Installation, first launch, onboarding, sign-in and sign-up entry, Arabic layout, rotation | *Network is unreachable* confirmed before installation and launch, and at the end |
| 2 (Phase 3) | DF-025 in English and Arabic, persistence, 130 % font size; DF-024 entry screens and client validation; public deep links for DF-011, DF-016 and DF-026 | Airplane mode on, Wi-Fi and data off, *Network is unreachable*, confirmed before the first launch and at the end |

Both sessions used build 19, installed unmodified, on the dedicated emulator, with no account, credential, OTP, order, payment or locker action. Full detail is in [RUNTIME.md](../reviews/RUNTIME.md).

**Screenshots.** 43 screenshots are linked from the reviews: DF-025 (21), DF-024 (19), DF-011, DF-016 and DF-026 (one each). Another 20 runtime-baseline and 5 scope-verification captures are kept as private evidence. All are genuine captures, named after what they show. A sign-in screenshot is cited only as an access boundary, never as evidence of an authenticated flow. Since 2026-12-26 the 43 review screenshots are also published as tracked copies in `reviews/DF-xxx/screenshots/`. Each copy has the raw capture's name and image data; the captures carried no metadata, so the copies are byte-identical. Each was checked for personal data, codes and infrastructure details first. The raw captures, the 20 runtime-baseline captures and the 5 scope-verification captures stay under `local/`.

**Reachability.** Build 19 offers no guest entry. Every flow whose entry sits behind sign-in stops at the sign-in screen. The flows observed beyond that point are DF-025 (end to end), DF-024 (entry screens), DF-011 (the activation screen in its offline state), and the signed-out deep-link behaviour of DF-016 and DF-026.

## 4. Evidence limits

| Limit | Effect | What would lift it |
|---|---|---|
| No backend and no test accounts | No authenticated runtime outcome; 227 findings have *Medium* confidence, most resting on source alone | An approved, isolated test backend with fictional accounts |
| Build 16 source against build 19 runtime | Source statements are not proven to describe the release (decision D07) | The release baseline of Q-028 |
| Figma unavailable | Node references kept; visual equivalence never claimed (decision D06). No flow was downgraded for this reason alone | Access to the approved design versions |
| CMS snapshot older than the other components | CMS gaps (SYS-F004) are stated against the snapshot (decision D08) | The CMS revision in use |
| Configuration not read | Push, SMS, actuator, device-gateway and parcel-proof behaviour depend on unknown values | Owner confirmation ([MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md), section 3) |
| No locker hardware | Door behaviour is source-derived | A locker simulator or a test board |

## 5. Blockers

- **DF-017** is blocked as a whole by [Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006), and **DF-021** by [Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005). Both reviews are complete as drafts; their design decisions stay *Notes only* until the question is answered.
- Every authenticated flow is *Evidence Blocked* until a test environment exists.
- Explorer submission (Phase 7) waits for Mahmoud Hamam's approval of the drafts and a separate approval of the submission.

## 6. Reference corrections

The review found 43 errors in the references it worked from. `review_matrix.csv` and the handoff are protected and stay unchanged. `TRACEABILITY.md` was corrected once (the DF-029 controller name, as the table notes); later corrections left it unchanged, because it mirrors the protected matrix. Each correction is recorded below, as in [reviews/README.md](../reviews/README.md#reference-corrections-found-during-review).

| Reference | Entry | Correction | Found in |
|---|---|---|---|
| `review_matrix.csv` | DF-031, `locker_dashboard_screen.dart:340` | Line 340 is the order-tracking card; the *Manage my lockers* tile is at line 436, inside 431-444 | [DF-031](../reviews/DF-031/REVIEW.md) |
| `review_matrix.csv` | DF-031, `UserLockerDashboardController` lines 25-30 | The method spans lines 25-48 | [DF-031](../reviews/DF-031/REVIEW.md) |
| `review_matrix.csv` | DF-029, `ai_reels_info_screen.dart` line 49, "replaces with the submitted screen" | The code pushes the confirmation (`pushNamed`); it does not replace UI-212 | [DF-029](../reviews/DF-029/REVIEW.md) |
| `review_matrix.csv` | DF-029 admin controller named `ProviderAiReelApplicationController` | That is the file name; the class is `AdminAiReelApplicationController`. Corrected in `TRACEABILITY.md`, which is a review-layer file | [DF-029](../reviews/DF-029/REVIEW.md) |
| `review_matrix.csv` | DF-027, `_LocationStep` line 705 ("map pin / existing location") and `getLockerLocations` 332-334 ("DS-223 existing locations") | The buy flow never offers catalogue locations: the bloc sets `locations: []` at line 59, and the location selection events are never dispatched | [DF-027](../reviews/DF-027/REVIEW.md) |
| `review_matrix.csv` | DF-027, `_onSubmitSubscriptionRequest` 280-316 | The function spans lines 281-332 | [DF-027](../reviews/DF-027/REVIEW.md) |
| `review_matrix.csv` | DF-019 and DF-027, `createRequest` 57-124 | The function spans lines 57-121; lines 122-124 begin the next method | [DF-027](../reviews/DF-027/REVIEW.md), [DF-019](../reviews/DF-019/REVIEW.md) |
| `review_matrix.csv` | DF-019, `locker_follow_previous` 360-364, detail "View previous request" | The shipped label is *Follow the previous request* | [DF-019](../reviews/DF-019/REVIEW.md) |
| `TRACEABILITY.md` and `review_matrix.csv` | DF-026, CMS catalogue row marked *probable* and CMS catalogue writes "not traced" | Traced in DF-026: `useShop.ts:96-104, 321-325, 515`, `shop-admin.service.ts:270, 491, 606, 680-727`, cart policy in `settings/app-configs/page.tsx:181-183, 422-424`. The row can be read as confirmed. `TRACEABILITY.md` mirrors the protected matrix, so it is left unchanged | [DF-026](../reviews/DF-026/REVIEW.md) |
| `reviews/RUNTIME.md` | DF-026 reachability row: "the product opens only after sign-in" | The placeholder ID is not a UUID, so `ProductDeepLink.parseProductId` discarded it and nothing was held. A valid link is held but not opened after sign-in (DF-026-F006). Corrected in `RUNTIME.md` | [DF-026](../reviews/DF-026/REVIEW.md) |
| Handoff `SCREEN_INDEX.md` (protected) | UI-197 canvas frame name "My Orders - Ongoing - Empty" | The title is *Product size and color choices*; the frame name is probably a reused layer name. Recorded only; UI-197 was assessed on its title | [DF-026](../reviews/DF-026/REVIEW.md) |
| `review_matrix.csv` | DF-007 and DF-008, CMS `settings/app-configs/page.tsx` line 372, `responseDeadlineHours` "read by VendorApprovalWindowResolver via AppConfigService" | The resolver reads the per-class windows (`approvalMinutesInstant`, `approvalMinutesSameDay`, `approvalMinutesScheduled`); `responseDeadlineHours` no longer sets the deadline (`OrderProperties.kt:80-89`), and the CMS snapshot has no fields for the per-class windows. This also settles the traceability gap "CMS vendor-deadline save path not traced" (DF-007-F005) | [DF-007](../reviews/DF-007/REVIEW.md), [DF-008](../reviews/DF-008/REVIEW.md) |
| `local/evidence/traceability/TRC-G2-notes.md` line 68 | "Reject or expiry releases the reservation via OrderLockerReservationReleaseService.kt:25" | Only rejection (and admin actions) use that service. The one-minute and hourly expiry jobs cancel the reservation directly, and the five-minute job and payment expiry do not release it (DF-007-F004). The evidence note is kept as captured | [DF-007](../reviews/DF-007/REVIEW.md) |
| `local/evidence/traceability/` TRC-G2 note, vendor-timeout job "active one not determined" | — | All three jobs are active: every minute, hourly behind a flag, and every five minutes by default (DF-007-F004, DF-008-E010) | [DF-008](../reviews/DF-008/REVIEW.md) |
| `reviews/SHARED_FINDINGS.md` SYS-F013 | `smartCheckout` cited as lines 69-120 | The handler spans lines 105-128. Corrected | [DF-008](../reviews/DF-008/REVIEW.md) |
| `review_matrix.csv` | DF-010, `DeliveryAdminController` marked *probable* | It is a definite administrator controller (`@PreAuthorize` with the ADMIN role at lines 72-73); vendor settings are at lines 256-292 and captain actions at 191-246 | [DF-010](../reviews/DF-010/REVIEW.md) |
| `TRACEABILITY.md` | DF-010 *Mobile* row lists `VendorDeliverySettingsRepository` and `VendorCaptainRepository` | These are backend repositories; the mobile screens call the API client directly, as the row's *Gaps* entry says. `TRACEABILITY.md` mirrors the protected matrix, so it is left unchanged | [DF-010](../reviews/DF-010/REVIEW.md) |
| `reviews/QUESTIONS_AND_CONFLICTS.md` CF-011 | The DF-009 context listed the vendor tabs as dashboard, shop and settings | The tabs are Dashboard, My Products and My Shop (`vendor_bottom_nav_bar.dart`). Corrected | [DF-010](../reviews/DF-010/REVIEW.md) |
| `TRACEABILITY.md` | DF-011 *Runtime resources*: "Build 19: not observable offline beyond the sign-in screen" | The activation screen itself was reached offline from the link (DF-011-E001; `RUNTIME.md` reachability row); sign-in is not the boundary for this public flow. Left unchanged because it mirrors the protected matrix | [DF-011](../reviews/DF-011/REVIEW.md) |
| `reviews/SHARED_FINDINGS.md` SYS-F012 and `local/evidence/shared/SYS-E024-authorization-sweep.md` | `DocumentTypeController` mapped to DF-028 and DF-011 | The captain wizard uses hard-coded document types and never calls `/api/v1/document-types`; DF-011 was removed from the SYS-F012 mapping. The evidence file is kept as captured. The same file lists DF-011 among users of the generic upload; DF-011 uses its own token-scoped upload, which stores files under the same public origin (DF-011-F003) | [DF-011](../reviews/DF-011/REVIEW.md) |
| `TRACEABILITY.md` line 73 and `local/evidence/shared/SYS-E024-authorization-sweep.md` line 72 | DF-012 listed among the users of the generic upload `POST /api/v1/files/upload` | DF-012's proof photos use `POST /api/v1/captain/orders/{id}/proofs/{stage}` (`CaptainControllers.kt:329-345`), stored under `captain-proofs/`; the only generic-upload use in `captain_flow` is captain activation (DF-011). SYS-F014 has no DF-012 instance. Both files are left unchanged (protected mirror and captured evidence) | [DF-012](../reviews/DF-012/REVIEW.md) |
| `review_matrix.csv` | DF-012, `_closeExpiredWindow` cited as `captain_waiting_shared_screen.dart:82-97` | The function is defined at lines 95-104; lines 82-97 are mostly `_startTicker`, where it is only called (line 88) | [DF-012](../reviews/DF-012/REVIEW.md) |
| `review_matrix.csv` | DF-012, `_deliver` cited as `captain_deliver_verify_screen.dart:275-287` | The function spans lines 275-330; the start line is correct | [DF-012](../reviews/DF-012/REVIEW.md) |
| `reviews/DF-027/REVIEW.md` DF-027-F004 and DF-027-E012 | "`@Version` is used by the order, product and subscription-service entities" | The main order entity has no JPA version (`statusVersion` is documented as not one, `OrdersEntity.kt:300-309`); versions are used by the product, product-attribute, subscription-service, dispatch-invitation and chat-draft entities. Corrected | [DF-012](../reviews/DF-012/REVIEW.md) |
| `review_matrix.csv` | DF-022 `cms` row marked *probable*: "Save path to backend not traced" | Traced: the CMS store edit saves through `updateProvider` (`shop-admin.service.ts:337-345`) to `PUT /api/v1/providers/{id}`, which sets the contact phone (`ProviderService.kt:373-374`) | [DF-022](../reviews/DF-022/REVIEW.md) |
| `review_matrix.csv` | DF-022 has no row for UI-166 (My Orders) or `UserOrderListController` | The order list endpoint serves UI-166 and is the DF-022-F006 instance of SYS-F013 | [DF-022](../reviews/DF-022/REVIEW.md) |
| `local/evidence/traceability/TRC-G2-notes.md`, DF-022 section | "`GET /api/v1/orders/{id}` goes to `OrderService.getOrderDetails`"; the auto-complete job listed as a completion path | The details call is `GET /api/v1/orders/{orderIdOrNumber}/details`; the bare `GET /api/v1/orders/{id}` goes to `getOrder`. The auto-complete job ignores locker collection (DF-022-F004). The evidence note is kept as captured | [DF-022](../reviews/DF-022/REVIEW.md) |
| `review_matrix.csv` | DF-014 screen row for `DeliveryUnlockService.unlockPageHtml`: "UI-118/UI-119/UI-124–UI-127 equivalent" | The service row for `DeliverySecurityCodeService.consume` states that the UI-119 code entry is not wired; the page is the UI-118 and UI-124 to UI-127 equivalent, with UI-119 replaced by an SMS code entry (DF-014-F003) | [DF-014](../reviews/DF-014/REVIEW.md) |
| `local/evidence/shared/SYS-E024-authorization-sweep.md` | `QrOrderController.kt:97-118` for the driver list | The method ends at line 119. The evidence file is kept as captured | [DF-014](../reviews/DF-014/REVIEW.md) |
| `review_matrix.csv` line 1042 | DF-015 device row for `LockerServiceClientImpl.kt:587`: the mapping error text is "returned as errorMessage and shown by the deposit banner" | `failureResult` (lines 795-804) maps the failure through `LockerHardwareErrorMapper` (lines 24-29) to a generic sentence that suggests another locker, and drops the code; the banner shows the mapped sentence, not the line-587 text (DF-015-F009) | [DF-015](../reviews/DF-015/REVIEW.md) |
| `review_matrix.csv` line 967 | DF-015 entry row cites `order_widget.dart:64-80` | The dispatch block runs to line 84 (minor) | [DF-015](../reviews/DF-015/REVIEW.md) |
| `reviews/RUNTIME.md`, DF-016 row and the observation summary | "Dispatch invitation link (SMS)"; "the courier screen requires an account" | The session opened the app's custom-scheme dispatch link (RTB-E027, the `app_links` intent at 21:47:28), not the https SMS link, which normally opens the server's guest page in a browser without an account. The row was corrected in place | [DF-016](../reviews/DF-016/REVIEW.md) |
| `review_matrix.csv` line 1045 | DF-016 entry row: "consumePendingDispatchInvitation opens the courier screen (login first if needed)" | Signed out, the link is dropped and not reopened after sign-in (`splash_screen.dart:180-194`, `product_deep_link_handler.dart:292-297`); signed in, the link does not select the invitation (DF-016-F003) | [DF-016](../reviews/DF-016/REVIEW.md) |
| `review_matrix.csv` line 1092 and `local/evidence/traceability/TRC-G4-notes.md` line 282 | `guestVerifiedAt` "used for both legs" | True only within the verification window (30 minutes by code default); after it, the second door needs a new code | [DF-016](../reviews/DF-016/REVIEW.md) |
| `review_matrix.csv` lines 1459 and 1449; `TRACEABILITY.md` line 592 | DF-021 device row for `LockerServiceClientImpl.openLocker`: "success persisted as door-opening record"; entity row: `locker_door_openings` as a "door-open ledger"; DF-021 persistence lists `locker_door_openings` (V138) | For the flow's own openings (unrestricted scope), `LockerDoorOpenGuard.claim` returns before anything is recorded (`LockerDoorOpenGuard.kt:83-90`); the table records delivery legs only, and DF-021 does not write it (DF-021-F008) | [DF-021](../reviews/DF-021/REVIEW.md) |
| `local/evidence/shared/SYS-E024-authorization-sweep.md` line 51 | `EnhancedLockerSubscriptionController`: "cancel revokes all shares and reservations, usage lists members" | Cancel revokes active shares only; pending invitations stay. The reservation cancellation and the usage endpoint read `locker_usage_tracking`, which no live path writes (`trackLockerUsage` has no caller), so no reservation is cancelled and usage returns an empty list. The upgrade response does return member names. The evidence file is kept as captured; SYS-F013 is corrected | [DF-021](../reviews/DF-021/REVIEW.md) |
| `reviews/VENDOR_BANKING.md`, DR-150 block | "The learn-more help says customers pay by bank transfer to the vendor's account and the vendor confirms receipt"; *Consistency*: consistent for the help text | The learn-more screen reads only the headline and body entries; no Dart file reads the `_point` entries that mention bank transfer. The block was corrected in place: the help shown does not mention bank details, and the reading is partly consistent | [DF-004](../reviews/DF-004/REVIEW.md) |
| `local/evidence/traceability/TRC-G1-notes.md` line 218 | The learn-more help says customers pay by bank transfer, through `vendor_learn_breakfast_point3` and `vendor_learn_dry_point3` built from the prefix in `vendor_service_learn_more_screen.dart` | Only the headline and body entries and the step entries are built from that prefix; no Dart file reads the `_point` entries, so the help shown does not mention bank transfer (the same error as the VENDOR_BANKING DR-150 block above) | [DF-005](../reviews/DF-005/REVIEW.md) |
| `review_matrix.csv` line 246 | DF-005, `DryCleanReturnConfig`: "Estimated return hours (24/48/72/custom)" | The presets are 24, 48, 72 and 96 hours, plus a custom value from 1 to 720 (`kTurnaroundPresetHours` in `lib/utils/dry_clean_turnaround.dart:9`) | [DF-005](../reviews/DF-005/REVIEW.md) |
| `review_matrix.csv` line 4 | DF-001, `notification_navigation.dart:44` cited as the navigation to the subscription detail | Line 44 maps the `service_subscription` notification to its label (`notification_view_subscription`); the navigation to the subscription detail is at lines 222-232 | [DF-001](../reviews/DF-001/REVIEW.md) |
| `review_matrix.csv` line 130 | DF-002, layer `device`, *probable*: the DS-184 drop-off reaches the door through the SERVICE_RETURN hold, opened as a sender deposit | The server rule exists, but a completed search found no app screen that opens the drop-off leg: service-leg holds open the subscription detail, where only a DELIVERED cycle can be unlocked (DF-002-E015). The customer drop-off is missing in the app (DF-002-F001) | [DF-002](../reviews/DF-002/REVIEW.md) |
| `local/evidence/traceability/TRC-G5-notes.md` line 38 | `SubscriptionStateMachine` cited at `main/subscriptionservices/service/SubscriptionStateMachine.kt:10` | The file is `main/subscriptionservices/domain/SubscriptionStateMachine.kt`; the `review_matrix.csv` row for DF-003 gives the correct path | [DF-003](../reviews/DF-003/REVIEW.md) |
| `local/evidence/traceability/TRC-G5-notes.md` | Every subscription-services call is described as authenticated by an `X-User-Id` header | The backend resolves the user from the signed-in token (`CurrentUserIdArgumentResolver.kt`, lines 34-36); the header is sent by the app but not trusted | [DF-001](../reviews/DF-001/REVIEW.md), [DF-003](../reviews/DF-003/REVIEW.md) |

## 7. Integrity and validation

| Check | Result |
|---|---|
| `tools/verify.py` | 3,992 references, none missing or changed |
| Release APK | SHA-256 unchanged; never modified, rebuilt or re-signed |
| Integrity baseline captured at the start of Phase 3 | Only review-layer files changed, plus `.gitignore` and `.git` from the separately authorized repository publication. The baseline was not regenerated |
| `tools/validate_workspace.py` | All checks pass except a standing warning: possible IPv4 addresses in private runtime evidence under `local/` |
| `tools/test_validate_workspace.py` | Every seeded defect is caught |
| `tools/redact.py` | Every report and new evidence file passes unchanged |
| Source, handoff, explorer, manifest | Unchanged |
| Independent consistency check | A separate read-only pass compared these reports with the review records and found 16 discrepancies (wording beyond the evidence, three miscited findings, two undercounts, missing open items). Each was checked against the records before being corrected |

## 8. What was not done

- Nothing was submitted to, imported into or exported from the Flow Explorer.
- No report was sent to anyone during Phases 3 to 6. During those phases the only publication was Mahmoud's separately authorized private repository snapshot (2026-12-24), which held sprints S1 to S6 and the findings register as it stood then. The completed drafts, reports and review screenshots were published to the same private repository on 2026-12-26 under Mahmoud's publication directive (workspace README, section 9.5).
- No live service, production account, OTP, order, payment or locker was used.
