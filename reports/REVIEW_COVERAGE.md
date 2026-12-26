# 3lababee · Review Coverage

**Status:** internal review, awaiting Mahmoud Hamam's approval of the findings. On 2026-12-26, after a full revalidation, the engineering decisions and answers were submitted in the original Flow Explorer under the Mahmoud Hamam profile and exported natively ([submissions/README.md](../submissions/README.md)). A submitted engineering decision is not a management approval or a product decision.

This report states what the review covered, how deep the evidence goes, what it could not reach, and how its integrity was checked. Every count here can be recomputed with `tools/validate_workspace.py` and `tools/findings_register.py`.

## 1. Coverage against the design package

| Item | Covered | Note |
|---|---|---|
| Reviewable flows | 29 / 29 | Each has a review in `reviews/DF-xxx/REVIEW.md`; none is approved |
| Unique steps | 255 / 255 | 257 step occurrences, because two steps appear in two flows |
| Explorer decision items | 1,244 / 1,244 | Each has a submitted design decision and a draft implementation assessment |
| Design rules | 214 / 214 | 203 linked to flows; 11 reached only through Vendor banking |
| Acceptance criteria | 89 / 89 | Each flow review, section 2 |
| Open questions | 31 / 31 | 30 in the explorer and 1 added by the explorer at runtime (Q-031); each answered in the explorer with an engineering recommendation |
| Design conflicts | 25 / 25 | Each answered in the explorer with an engineering recommendation |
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
| Design decisions (1,244 items) | Submitted: *Approve* 516; *Reject* 9; *Notes only* 719. Drafts before revalidation: *Approve* 351; *Notes only* 893 |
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
- The open questions and conflicts are answered with engineering recommendations only. Items that depend on them stay *Notes only* until the decision owner decides.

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
| Native import validation (Phase 7) | The consolidated export and the 29 flow exports, each imported into a clean browser profile with the explorer's own importer, matched record for record after reload, and re-exported identically ([submissions/VALIDATION_REPORT.md](../submissions/VALIDATION_REPORT.md)) |
| Submission consistency (Phase 7) | Shared answers identical in every flow file; the flow files together equal the consolidated export; the workspace validator's submissions check passes |
| Source, handoff, explorer, manifest | Unchanged |
| Independent consistency check | A separate read-only pass compared these reports with the review records and found 16 discrepancies (wording beyond the evidence, three miscited findings, two undercounts, missing open items). Each was checked against the records before being corrected |

## 8. What was not done

- Until Phase 7, nothing was submitted to, imported into or exported from the Flow Explorer. The Phase 7 submission used only the explorer's own forms, Submit buttons, Export reviews and Import reviews, in a dedicated network-isolated browser profile; browser storage was never written directly and no exported file was edited.
- No report was sent to anyone during Phases 3 to 6. During those phases the only publication was Mahmoud's separately authorized private repository snapshot (2026-12-24), which held sprints S1 to S6 and the findings register as it stood then. The completed drafts, reports and review screenshots were published to the same private repository on 2026-12-26 under Mahmoud's publication directive (workspace README, section 9.5).
- No live service, production account, OTP, order, payment or locker was used.

## 9. Phase 7 revalidation

Before submission, every finding, design decision, answer and evidence citation was revalidated on 2026-12-26 under Mahmoud Hamam's Phase 7 authorization. Each finding was checked against twelve questions: do the cited files exist; are the line ranges right; does the evidence support the claim; is the expected behaviour a requirement; is an assumption presented as a requirement; is a proposal presented as a decision; does the claim apply to build 19 or only to the build 16 source; is the runtime evidence complete; is the severity justified; is it a duplicate; does the correction address the problem; is it suitable for management. Each decision was re-derived from the decision policy, never from severity and never by default.

### Findings by class

| Class | Findings |
|---|---|
| Supported by available evidence | 186 |
| Partially supported | 3 |
| Requires runtime confirmation | 0 |
| Requires business decision | 21 |
| Requires correction | 23 |
| Duplicate | 0 |
| Unsupported | 0 |
| **Total** | **233** |

No finding was unsupported or a duplicate. Findings outside the first class:

| Finding | Class | Assessment |
|---|---|---|
| DF-002-F004 | Requires business decision | The facts are confirmed in source. Whether they are a defect depends on Q-009, which the ticket names as governing the one-time and weekly terms, and DR-033 is itself subject to Q-009; the primary classification is therefore a business decision. No correction needed. |
| DF-002-F005 | Requires business decision | The absence is confirmed by a completed search. Allowances and paid extras are catalogue decisions under the open Q-016, so the gap is a defect only if Q-016 keeps them; classified as a business decision. No correction needed. |
| DF-002-F006 | Requires correction | The mechanism is confirmed in source, and the severity stands. One stated fact is inaccurate: the precondition says the start date may be today, but the app sets the earliest start two days ahead; only the server accepts any date that is not in the past. The late activation remains reachable because the default approval and payment windows (24 hours each) can together exceed the two-day lead. Section 14 also cites this defect and the shared acceptance defect under stale IDs (F006, F007, F008); the corrections replace them with the defined IDs. |
| DF-003-F001 | Requires business decision | Source check confirms the facts: the customer cancel service locks the row, checks ownership, maps the stage, releases scheduled cycles, writes CANCELLED in one transaction and pushes to customer and vendor; the admin status mapper declares the cancellation-pending state intentionally never produced; the vendor "Cancel Requests" tab lists CANCELLED items. The defect exists only relative to DR-025, which the open CF-003 disputes (the review itself proposes immediate cancellation as an option), so the primary classification is a business decision. No correction needed; severity should be read as conditional on the CF-003 outcome. |
| DF-003-F004 | Requires business decision | Confirmed in the source: pause skips every scheduled cycle whose slot starts after now, with no minimum notice, count or length; the only push goes to the customer; the completion and ending-soon jobs act on ACTIVE only. The finding is honest that there is nothing designed to compare against (assessment Not Applicable), so it is a policy gap for Q-009 rather than a demonstrated defect. |
| DF-004-F003 | Partially supported | Established: package validation refuses only negative prices and checks no scale, currency or description length; the currency is taken from the request when not blank; the price column has two decimals. Not established: that a third decimal produces a materially different quote (database rounding not run, impact at most 0.005 per delivery). The defect is real but its severity is driven by D02 rather than demonstrated impact. |
| DF-006-F003 | Requires business decision | Confirmed: marking a cycle failed stores the reason and releases the reservations; there is no customer push for a vendor-marked failure; the completion job treats failed cycles as not live and completes the subscription without extending it. The facts are established, but whether the missing make-up is a defect depends on Q-009. The notice part also overlaps DF-002-F007, which the finding acknowledges. |
| DF-007-F002 | Partially supported | Partially supported. The disclosure and the weak generator are established on exact source citations. The Critical rating depends on the legacy courier endpoint opening a real door, which depends on deployment and hardware and remains unverified; the finding already records the fallback to High. No text correction is needed; runtime confirmation in an isolated environment should decide the final rating. |
| DF-007-F004 | Requires correction | Substantially right, but the statement that the release service is called from vendor rejection and two admin actions is inaccurate, both in the finding and in the DF-007-E015 search note. Only vendor rejection calls it; the administrator release action cancels the reservation directly. The window part of the expiry behaviour is governed by Q-007. |
| DF-007-F005 | Requires correction | Substantially right. Three corrections: Q-007 already covers the window and is named on DR-064, so no new question is needed; locker orders always carry a chosen slot and therefore get 30 or 240 minutes by default, not 15; and the backend administrator configuration interface does accept the class windows, although the CMS settings page does not expose them. |
| DF-009-F001 | Requires correction | The claim is established in the build 16 source: the buyer of a standard or store-gift shop order passes the delivery-manager check, sees the assign button, can list the store's captains with phone numbers and can assign one. The stated root cause is inverted: relay orders are the ones excluded, and the helper admits the buyer of every other order. Severity High stands under D02. Who may assign remains a product decision under Q-012. |
| DF-009-F003 | Requires correction | Substantially supported: vendor accept, proof verification and replacement requests read the order without a lock while the expiry jobs lock it, so outcomes can interleave. One stated fact is wrong: the order does have a version column, but it is a plain column and not an optimistic-locking version. This is the per-flow instance of SYS-F015 and is not a duplicate. Medium stands. |
| DF-009-F007 | Requires correction | The claim is supported: the re-upload reason accepts 200 characters instead of the designed 300, and the server sets no limit. The root cause is unsupported as written, because the app has no reject dialog to copy from; the value matches the designed Reject Order allowance (DR-072). Low stands. |
| DF-009-F010 | Requires correction | Substantially supported: status pushes are duplicated and the status template is fixed in English. The duplication statement needs narrowing: a cash accept sends no delivery-flow push, only the status push reading "updated to CONFIRMED". Low stands. |
| DF-011-F005 | Requires business decision | The facts are source verified: submission activates the captain immediately and no tool shows the documents to any reviewer. Because the ticket itself leaves activation authority and timing open (Q-011), the defect exists only relative to a pending business decision. It should be presented to management as a decision needed before release. |
| DF-011-F008 | Partially supported | Partially supported. The sign-in redirect after a fresh activation is established in the source. That the captain should land on the dashboard instead is not established, because the design records an alternate unverified destination and the approval step after submission is open under Q-011. |
| DF-012-F001 | Requires business decision | The facts are verified: the package code follows a predictable pattern built from the order number and date, the captain's job data includes it, and the server accepts a submitted code that equals or merely contains it, so the check does not prove that the captain holds the parcel. Whether that is a defect depends on Q-004, which the finding names. Review of evidence quality only; no testing was performed. |
| DF-012-F004 | Requires business decision | The facts are verified: the delivery verification screen's own documentation states that a home customer is never given a QR, home orders go straight to the PIN and locker orders to the locker scan, and there is no method-choice screen. Whether the design or the build should change depends on Q-004. |
| DF-012-F007 | Requires business decision | The facts are verified: confirming delivery moves a cash-on-delivery order to paid externally with no collection prompt, amount or cash record, which matches the letter of DR-102 but leaves vendors unable to reconcile cash held by captains. The classification reflects that the record requirement is still the open Q-002 decision. |
| DF-012-F009 | Requires correction | Verified: captain steps read the assignment without the order row lock that vendor and administrator changes take, there is no optimistic version, and no unique live-assignment index exists. DF-018-F002 already cross-references this finding, but this record does not reference DF-018-F002, which risks double counting the delivery-versus-replacement race. The correction adds the reciprocal reference; the findings register's shared-reference column should be aligned in the same way. |
| DF-013-F001 | Requires correction | Verified. The earnings detail shows the fee as "Total Earnings", the customer's order total (final amount, else total amount) as "Order Earnings", and the fee again as "Order fees"; the three figures cannot add up under any reading. Severity High stands on the primary-path criterion. One wording correction: the business-impact sentence invoking the D02 floor should be replaced, because no money moves or is stored wrongly in this flow and DF-013-F008 explicitly declines D02 for an equivalent display-only figure. |
| DF-013-F002 | Requires business decision | The facts are verified: the build credits the shipping fee, else the delivery fee, else a fixed default, under a code comment that calls it the first earning model, and keeps no settlement record. Whether this is a defect depends on Q-018, which the finding names. The default amount itself sits in configuration that this review did not open. |
| DF-015-F008 | Requires business decision | The mismatch is established, but whether the build or the design should change depends on the courier credential decision under Q-005 (Q-004 is the more precise question but is not linked to this ticket). The design is itself inconsistent between the reused QR picture and DR-182. No correction to the review is needed. |
| DF-016-F005 | Requires correction | Substantially right, but the rating basis is incomplete. Before pickup, the recipient can release the sender courier and invite another, who would then open the sender pickup door. Whether the recipient may do so is a reassignment question under Q-004; if it is refused, that path is a physical-access defect that D02 places at High or above. The rating basis should state this. |
| DF-017-F001 | Requires business decision | The source confirms that an unregistered recipient does not stop and that the dispatch is created with no recipient destination. Whether this is a defect depends on Q-006, which asks whether such recipients stop, continue with an in-person hand-over or are invited. Some parts stand regardless of Q-006 and should be corrected in any case: a degraded locker check is treated like an unregistered recipient, the disclaimer copy names a location that does not exist, and the sender locker address is stored as the delivery address. |
| DF-020-F002 | Requires correction | The exposure is confirmed, but the severity is understated and the customer impact omits that a user ID, which is sequential, is enough to find a recipient. The rating should be Critical under README 29.2 (c), on the same basis as DF-015-F001 (SYS-F016). If Mahmoud accepts this, the README, the findings register and the report counts would need the same update. |
| DF-020-F004 | Requires correction | Substantially right, but the citation covers only the locker-gift staging function. The fixed store-gift body is written at store checkout by a separate function (evidence DF-020-E010), which should be cited beside DF-020-E011. |
| DF-021-F001 | Requires business decision | Confirmed in the source: particular doors cannot be chosen when sharing. The review correctly frames this as a gap only relative to DR-183, whose approval waits for Q-005; it becomes a defect only if Q-005 confirms door-level grants. |
| DF-021-F010 | Requires correction | Substantially right, but the sentence that lists the server access levels cites the CMS type, which declares different values. The server levels should be cited from the sharing enums (DF-021-E007), with the CMS type cited for its own two values. |
| DF-022-F003 | Requires business decision | The facts are verified: no return, exchange or refund record exists, no Returned status exists, and the contact leaves no trace. Whether this is a defect depends on CF-017 and Q-008, which are open; the finding correctly names them and presents option B as a proposal. Related to SYS-F004 (store settings editable only through the API). |
| DF-024-F007 | Requires correction | Both claims are supported, but the finding presents them on one evidence basis. Supervisory observation C is resolved by five minimal corrections that give each claim its own evidence, severity reasoning, correction and retest, without changing the title, category, severity or status. |
| DF-024-F008 | Requires business decision | Accurately describes missing messages for unregistered, inactive, locked and failed-delivery cases (SYS-F025 instance). The fix depends on the Q-011 decision on verification and error handling; the finding is correctly typed as a missing requirement. |
| DF-025-F001 | Requires correction | The bypass is confirmed at runtime (Back closes the sheet) and in source (no back guard; Skip marks completion without a language check). Supervisory observation D point 1: the mandatory choice is an assumption drawn from code intent, so the expected behaviour and acceptance criterion are corrected to state that the requirement depends on Q-018, while the inconsistency remains a Low implementation defect. |
| DF-025-F002 | Requires correction | The missing Next and Previous controls are a requirement-based defect confirmed at runtime and in source (navigation widget empty except on the last page). Supervisory observation D point 2: the recommendation overstates the design by requiring Skip on every slide and contains a factual error about Back; two minimal corrections restore the design basis. |
| DF-025-F003 | Requires correction | White status-bar icons on the light introduction and slides are confirmed at runtime and in source. Supervisory observation D point 3: this is a usability recommendation, not a requirement-based defect, so the category becomes UX Friction and the implementation assessment Not Applicable, matching DF-025-F004. |
| DF-026-F008 | Requires correction | The product-page claim is confirmed. The sentence stating that the reels feed behaves the same way is contradicted by the source, so one minimal correction limits the finding to the product page. |
| DF-027-F002 | Requires business decision | Confirmed in source: subscription creation at approval sets the start date to the approval time and the end date by billing cycle, and activation leaves the dates unchanged. Whether this is a defect depends on a decision that no open question covers; it should be added to Q-014 or raised as a new question. No text correction is needed. |
| DF-028-F007 | Requires business decision | The evidence establishes that vendors cannot upload rotation imagery. Whether that is a defect depends on the pending product decision on vendor rotation scope recorded under Q-016: the build deliberately reserves it to administrators while the design offers it to vendors. |
| DF-029-F002 | Requires correction | The claim is supported, but the Shared reference row states that DF-028 cites this finding for the product form hint. DF-028 does not cite it: it records the same hint as its own finding DF-028-F008. The row should state the overlap so that the product form hint is counted once. |
| DF-031-F001 | Requires business decision | The evidence supports the claim that issue reports leave no record and drop the locker context. Because no design or decision requires a record and the owner of locker issue requests is open under Q-018, whether this is a defect to fix depends on that business decision. |
| DF-031-F003 | Requires business decision | The two service-level strings are present in source and in build 19. The correction requires a business decision on support hours and response times per channel, tied to the Q-018 owner, so the finding cannot be closed by engineering alone. |
| SYS-F004 | Requires correction | The CMS gaps are supported. The stated reach of 19 flows is inconsistent with the finding's own list (20 flows) and omits DF-021, which the same block names as an instance. Corrections below fix the block and the summary table; the same figure appears in CROSS_FLOW_ANALYSIS.md (three places) and PRODUCT_AND_BUSINESS_REVIEW.md, and reports/FINDINGS_REGISTER.csv is regenerated from the summary table by tools/findings_register.py. Flow findings citing SYS-F004 (DF-011-F005, DF-015-F005, DF-016-F004, DF-021-F010, DF-022-F003, DF-027-F001) carry flow-specific impact; DF-007-F005 (a CMS field with no effect) and DF-031-F002 (support contacts, which SYS-F004 calls a different root cause) cite it as their shared reference, and DF-031-F001 cites it although DF-031 is excluded from the affected list; the DF-007 and DF-031 reviewers should reconcile these references, and if DF-031-F001 is confirmed as an instance the count rises to 22. No duplicate. |
| SYS-F007 | Requires business decision | Every source fact is verified, but whether immediate, unverified payout changes are a defect depends on CF-025 (verification and saved status), and the remaining controls are proposals. DF-013-F002 lists SYS-F007 in its shared reference only to state that it does not apply. Related to SYS-F008 (two copies), not a duplicate. |
| SYS-F009 | Requires business decision | The mismatch is exact, but it is a defect only if Q-017 confirms the board's rules. One part stands regardless of Q-017: the delivery holder name has no maximum while its column holds 120 characters, so an over-long name is expected to fail at save with a generic error. |
| SYS-F011 | Requires correction | Supported apart from a one-line citation error. No duplicate (DF-013-F002 cites SYS-F011 only to state that it does not apply). |
| SYS-F022 | Requires correction | The defect is real but the source-derived text overstates its scope: device-gateway refusals keep their code. Correction narrows the statement without changing severity. Not a duplicate of DF-015-F009, which carries the deposit-specific wording problem. |
| SYS-F024 | Requires correction | The defect is supported, but the recommended correction presents a drafted answer as a settled rule. Correction makes the dependency on Q-002 and Q-003 explicit. Root-cause record of DF-001-F001 and DF-008-F001; no duplicate. |

### Design decisions submitted

1,255 items were revalidated (1,244 flow-bound items and 11 Vendor banking rule-library rules); 184 decisions changed from the drafts. The usual reason: an open question that governs one element of a screen or rule had held back items that do not use that element. Each change and its reason is listed in the flow review under *Flow Explorer Submission*. 6 of the 56 answers were rewritten from a corrected position to remove contradictions between answers.

| Flow | Items | Changed | Approve | Reject | Notes only | Whole flow |
|---|---|---|---|---|---|---|
| [DF-001](../reviews/DF-001/REVIEW.md#flow-explorer-submission) | 83 | 12 | 39 | 0 | 44 | Notes only |
| [DF-002](../reviews/DF-002/REVIEW.md#flow-explorer-submission) | 79 | 5 | 26 | 0 | 53 | Notes only |
| [DF-003](../reviews/DF-003/REVIEW.md#flow-explorer-submission) | 41 | 18 | 26 | 0 | 15 | Notes only |
| [DF-004](../reviews/DF-004/REVIEW.md#flow-explorer-submission) | 45 | 13 | 23 | 2 | 20 | Notes only |
| [DF-005](../reviews/DF-005/REVIEW.md#flow-explorer-submission) | 41 | 13 | 20 | 2 | 19 | Notes only |
| [DF-006](../reviews/DF-006/REVIEW.md#flow-explorer-submission) | 46 | 12 | 31 | 0 | 15 | Notes only |
| [DF-007](../reviews/DF-007/REVIEW.md#flow-explorer-submission) | 93 | 6 | 29 | 0 | 64 | Notes only |
| [DF-008](../reviews/DF-008/REVIEW.md#flow-explorer-submission) | 83 | 15 | 17 | 2 | 64 | Notes only |
| [DF-009](../reviews/DF-009/REVIEW.md#flow-explorer-submission) | 102 | 12 | 47 | 1 | 54 | Notes only |
| [DF-010](../reviews/DF-010/REVIEW.md#flow-explorer-submission) | 37 | 9 | 14 | 0 | 23 | Notes only |
| [DF-011](../reviews/DF-011/REVIEW.md#flow-explorer-submission) | 39 | 7 | 14 | 0 | 25 | Notes only |
| [DF-012](../reviews/DF-012/REVIEW.md#flow-explorer-submission) | 73 | 5 | 23 | 1 | 49 | Notes only |
| [DF-013](../reviews/DF-013/REVIEW.md#flow-explorer-submission) | 22 | 3 | 12 | 0 | 10 | Notes only |
| [DF-014](../reviews/DF-014/REVIEW.md#flow-explorer-submission) | 91 | 6 | 16 | 0 | 75 | Notes only |
| [DF-015](../reviews/DF-015/REVIEW.md#flow-explorer-submission) | 62 | 1 | 30 | 0 | 32 | Notes only |
| [DF-016](../reviews/DF-016/REVIEW.md#flow-explorer-submission) | 52 | 7 | 16 | 1 | 35 | Notes only |
| [DF-017](../reviews/DF-017/REVIEW.md#flow-explorer-submission) | 24 | 5 | 6 | 0 | 18 | Notes only |
| [DF-018](../reviews/DF-018/REVIEW.md#flow-explorer-submission) | 26 | 9 | 17 | 0 | 9 | Notes only |
| [DF-019](../reviews/DF-019/REVIEW.md#flow-explorer-submission) | 8 | 1 | 2 | 0 | 6 | Notes only |
| [DF-020](../reviews/DF-020/REVIEW.md#flow-explorer-submission) | 55 | 5 | 34 | 0 | 21 | Notes only |
| [DF-021](../reviews/DF-021/REVIEW.md#flow-explorer-submission) | 8 | 2 | 2 | 0 | 6 | Notes only |
| [DF-022](../reviews/DF-022/REVIEW.md#flow-explorer-submission) | 8 | 2 | 2 | 0 | 6 | Notes only |
| [DF-024](../reviews/DF-024/REVIEW.md#flow-explorer-submission) | 16 | 0 | 13 | 0 | 3 | Notes only |
| [DF-025](../reviews/DF-025/REVIEW.md#flow-explorer-submission) | 12 | 2 | 9 | 0 | 3 | Notes only |
| [DF-026](../reviews/DF-026/REVIEW.md#flow-explorer-submission) | 21 | 0 | 9 | 0 | 12 | Notes only |
| [DF-027](../reviews/DF-027/REVIEW.md#flow-explorer-submission) | 22 | 3 | 9 | 0 | 13 | Notes only |
| [DF-028](../reviews/DF-028/REVIEW.md#flow-explorer-submission) | 38 | 6 | 22 | 0 | 16 | Notes only |
| [DF-029](../reviews/DF-029/REVIEW.md#flow-explorer-submission) | 5 | 2 | 4 | 0 | 1 | Notes only |
| [DF-031](../reviews/DF-031/REVIEW.md#flow-explorer-submission) | 12 | 3 | 4 | 0 | 8 | Notes only |
| Vendor banking | 11 | 0 | 3 | 0 | 8 | — |

Rules, steps and flow screens that appear in several flows were checked for consistency: 88 carry one decision in every flow. Eight differ by design. The flow that owns the step decides it and the other flows record *Notes only* with a reference to it: DR-074, DR-076, DR-079, DR-080, DR-160 and DR-161 are decided in DF-009, and DR-127 in DF-017. DR-062 is approved for locker orders in DF-007 and rejected for address orders in DF-008, which need an address variant. DR-172 and DR-173 had received opposite reasoning in DF-014 and DF-016; both were aligned on *Approve* in both flows, because the open decisions (CF-010, Q-004) set only their parameters.

### Supervisory observations

| ID | Observation | Resolution |
|---|---|---|
| A | Executive summary distinguished source-derived findings from build 19 observations | Applied: [EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md) states that 16 of 233 findings rest wholly or partly on build 19 observations and that 217, including all 16 Critical, are source-derived; conclusions carry source qualifiers |
| B | DF-020: reconcile the inconsistent review status wording between the individual review (reviews/DF-020/REVIEW.md) and the central review index (reviews/README.md, the flow index and sprint 7 summary). | Applied: the draft status in reviews/DF-020/REVIEW.md now matches the template value used by the other reviews and by the central index, which was already correct |
| C | DF-024-F007: separate the evidence about visible placeholder legal content from the claims about recording user acceptance. | Applied: DF-024-F007 now separates the placeholder Terms of use and Privacy policy pages, observed at runtime (English only) and confirmed in the source, from the absence of an acceptance record, which is source-derived and needs a non-production backend to confirm; the High rating rests on the observed claim |
| D | DF-025: reassess mandatory language selection, the missing Next and Previous controls, status-bar visibility, notification permission timing and the pending Q-018 decision. | Applied: DF-025-F001 labels a mandatory language choice as an engineering proposal pending Q-018, while the inconsistency between Get Started and Back or Skip stays a Low defect; DF-025-F002 asks for the designed Next and Done controls, treats Skip on every slide as a proposal and corrects the statement about Back; DF-025-F003 is reclassified as UX friction (implementation assessment Not Applicable); notification timing (DF-025-F004) is unchanged; the Q-018 record marks the language choice as a proposal |
| E | SYS-E026: provide a sanitized explanation of the private evidence reference where needed, without exposing private material. | Applied: the SYS-E026 register row describes the private record (a read-only search of the build 16 source for literal fallback messages, 41 occurrences in 18 files), why it stays private and which records cite it; the two report links now point to the shared evidence register |
| F | Evidence terminology and confidence versus severity | Applied: the executive summary defines *Runtime observed*, *Source verified*, *Partially observed*, *Runtime pending* and *Business decision pending*; every explorer note closes with one of them; confidence is never presented as severity |

### Correction audit trail

Every correction replaced one exact passage that occurred once in its file; the previous text is preserved in the repository history. Evidence citation DF-001-E020 was corrected from lines 34-49 to 34-36 of `CurrentUserIdArgumentResolver.kt`, which has 38 lines.

| ID | File | Origin | Reason | Status |
|---|---|---|---|---|
| P7-C01 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation QC-STRUCTURE | Remove the misplaced heading above Q-025. | Applied |
| P7-C02 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation QC-STRUCTURE | Place the heading above the first design conflict. | Applied |
| P7-C03 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-006 | The proposed answer lacks the DF-017 and DF-020 segments, although the DF-015 segment refers to "U-A for DF-017" and the Draft explorer response and Rationale already carry a DF-020 answer. The added text restates those positions (DF-017 review section 11 and DF-017-F001; DF-020 review section 11, DF-020-R01 and DF-020-R02; CF-020) without new policy. | Applied |
| P7-C04 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-013 | The Q-013 text proposes a decline action, while the Q-012 DF-018 segment states that captains cannot decline in this release. The correction removes the contradiction and points the open choice to Q-012 and DF-018-R02. | Applied |
| P7-C05 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-014 | The Q-002 DF-027 segment makes money due only after approval (option B, chosen to avoid taking money for purchases that may be rejected), while this text let the customer pay while the purchase is still pending. The pending prompt of DF-019 appears while a request awaits approval, so the two answers conflicted. | Applied |
| P7-C06 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-014 | Same reason as the proposed-answer correction: the draft explorer response must match the Q-002 DF-027 payment timing (pay after approval). | Applied |
| P7-C07 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-016 | The DF-004 and DF-005 reviews cite Q-016 for the price basis, required package fields and who may change prices, and the explorer card asks the question "by product or service". Declaring services outside Q-016 contradicts those flow readings; the replacement keeps the same substance (owner-only prices, edits for new requests) and adds the price basis already proposed under Q-009. | Applied |
| P7-C08 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-016 | DF-004 and DF-005 are integrated and drafted; the context note still said their contexts would be added later. | Applied |
| P7-C09 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-018 | DF-013 was not observed past the sign-in boundary (RTB-E014; the Source and runtime evidence field of this record says so). The build 19 qualifier is an unsupported runtime claim; the same qualifier is correct for the DF-025 segment, which was observed. | Applied |
| P7-C10 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-021 | The option applied the breakfast meaning of One-Time (one week) to dry cleaning, while Q-009 (DF-002 answer D2-B, DF-005 answer D5-A) makes dry-clean One-Time exactly one drop-off, and CF-001 (D5-B, D2-A) groups dry-clean plans as One-Time Service and Weekly Subscription. | Applied |
| P7-C11 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation Q-021 | Same reason as the option B correction: the draft explorer response must match Q-009 and CF-001 for dry cleaning. | Applied |
| P7-C12 | `reviews/DF-001/REVIEW.md` | finding DF-001-F001 | The cited file has 38 lines, so lines 34-49 do not exist. Lines 34 to 36 hold the principal resolution that the row relies on, and section 8 of the same review cites 34-36. | Applied |
| P7-C13 | `reviews/DF-002/REVIEW.md` | finding DF-002-F006 | The app enforces a two-day lead time on the start date, so "may be today" is true only of the server; the defect remains reachable through the default windows. | Applied |
| P7-C14 | `reviews/DF-002/REVIEW.md` | finding DF-002-F006 | The defect described is DF-001-F002; DF-002-F006 is the late-activation shift. | Applied |
| P7-C15 | `reviews/DF-002/REVIEW.md` | finding DF-002-F006 | Stale IDs: proof expiry is DF-001-F001 and the late-activation shift is DF-002-F006. | Applied |
| P7-C16 | `reviews/DF-002/REVIEW.md` | finding DF-002-F007 | Stale finding IDs from an earlier numbering; the defined IDs are DF-001-F001, DF-002-F006 and DF-002-F007. | Applied |
| P7-C17 | `reviews/DF-002/REVIEW.md` | finding DF-002-F007 | Stale finding ID; the missing notices are DF-002-F007. | Applied |
| P7-C18 | `reviews/DF-002/REVIEW.md` | finding DF-002-F008 | Stale finding IDs; the defined IDs are DF-002-F008 and DF-001-F002. | Applied |
| P7-C19 | `reviews/DF-002/REVIEW.md` | finding DF-002-F008 | Stale finding ID; the missing collection window is DF-002-F008. | Applied |
| P7-C20 | `reviews/DF-007/REVIEW.md` | finding DF-007-F004 | The release service has a single call site (vendor rejection); the administrator action dispatches to its own private method that cancels the reservation directly. | Applied |
| P7-C21 | `reviews/DF-007/REVIEW.md` | finding DF-007-F004 | The cited administrator lines dispatch to a private method of the same name that calls the locker service, not the release service. | Applied |
| P7-C22 | `reviews/DF-007/REVIEW.md` | finding DF-007-F005 | DR-064 names Q-007 for the expiry rule; Q-007 already lists DF-007-F005. | Applied |
| P7-C23 | `reviews/DF-007/REVIEW.md` | finding DF-007-F005 | An existing question covers the decision. | Applied |
| P7-C24 | `reviews/DF-007/REVIEW.md` | finding DF-007-F005 | An existing question covers the decision. | Applied |
| P7-C25 | `reviews/DF-007/REVIEW.md` | finding DF-007-F005 | An existing question covers the decision. | Applied |
| P7-C26 | `reviews/DF-007/REVIEW.md` | finding DF-007-F005 | An existing question covers the decision. | Applied |
| P7-C27 | `reviews/DF-007/REVIEW.md` | finding DF-007-F005 | The approval class is instant only when there is no scheduled slot; locker checkout always schedules a slot. | Applied |
| P7-C28 | `reviews/DF-007/REVIEW.md` | finding DF-007-F005 | The application configuration service and its administrator update endpoint read and write the three class windows; only the CMS page lacks them. | Applied |
| P7-C29 | `reviews/DF-009/REVIEW.md` | finding DF-009-F001 | The cited check returns early for the buyer when the order is not a courier relay; the current text says the buyer manages delivery on relay orders, which is the reverse of the code. | Applied |
| P7-C30 | `reviews/DF-009/REVIEW.md` | finding DF-009-F003 | The entity declares a version column without optimistic-locking semantics; saying there is no version column misstates the cited source. | Applied |
| P7-C31 | `reviews/DF-009/REVIEW.md` | finding DF-009-F004 | Line 178 is the CMS accept call; the start-preparation and mark-ready calls that use the second server path are at lines 219 to 228. | Applied |
| P7-C32 | `reviews/DF-009/REVIEW.md` | finding DF-009-F007 | The source contains no reject dialog, so the stated origin of the limit cannot be source-derived. | Applied |
| P7-C33 | `reviews/DF-009/REVIEW.md` | finding DF-009-F010 | The payment-required push is sent only for bank-transfer orders; the cited status notification is sent for every change, so a cash accept produces one push, not two. | Applied |
| P7-C34 | `reviews/DF-012/REVIEW.md` | finding DF-012-F009 | Reciprocal cross-reference: DF-018-F002 cites this finding for the same root cause, and the omission here risks counting the replacement race twice in management totals. | Applied |
| P7-C35 | `reviews/DF-013/REVIEW.md` | finding DF-013-F001 | Consistency of severity reasoning within the review: DF-013-F002 and DF-013-F008 treat display-only earnings figures as outside the D02 floor; the High rating is already justified on the primary-path criterion. | Applied |
| P7-C36 | `reviews/DF-016/REVIEW.md` | finding DF-016-F005 | The rating basis states that no door opens for a new party, but the source lets the recipient replace the courier before pickup, and that courier opens the sender pickup door. The basis must reflect this path and its dependence on Q-004. | Applied |
| P7-C37 | `reviews/DF-020/REVIEW.md` | finding DF-020-F002 | Locker addresses, possibly homes, are personal data exposed to another account at scale; README 29.2 places this at Critical (c), the basis already applied to DF-015-F001 (SYS-F016). | Deferred: severity change recorded for mahmoud's decision in reports/management_decisions.md section 1.2 |
| P7-C38 | `reviews/DF-020/REVIEW.md` | finding DF-020-F002 | The recipient is resolved by the broad identifier helper, so a sequential user ID is sufficient; the impact must state the scale of the exposure. | Applied |
| P7-C39 | `reviews/DF-020/REVIEW.md` | finding DF-020-F002 | The finding records no rating basis; stating it keeps the severity traceable and consistent with SYS-F016. Coordinator: the factual correction and the rating basis are applied; the severity stays High pending Mahmoud's decision. | Applied |
| P7-C40 | `reviews/DF-020/REVIEW.md` | finding DF-020-F004 | The store-checkout writer of the fixed gift text is recorded under DF-020-E010. | Applied |
| P7-C41 | `reviews/DF-020/REVIEW.md` | finding DF-020-F004 | The store-gift row is written by the checkout linking function, not by the locker-gift staging function cited for both cases. | Applied |
| P7-C42 | `reviews/DF-020/REVIEW.md` | observation B | The individual review omits three status values that the template, the other reviews, the central index and the runtime log (sign-in boundary only) all support. | Applied |
| P7-C43 | `reviews/DF-021/REVIEW.md` | finding DF-021-F010 | The cited CMS type declares BASIC_ACCESS and FULL_ACCESS only; the three server levels are defined in the server sharing enums. The citation must point to the file that supports the statement. | Applied |
| P7-C44 | `reviews/DF-024/REVIEW.md` | finding DF-024-F007 | Observation C: the observed-behaviour row must state which claim was observed at runtime, in which language, and that the acceptance claim has no runtime observation. | Applied |
| P7-C45 | `reviews/DF-024/REVIEW.md` | finding DF-024-F007 | Observation C: gives each claim its own evidence basis and states that the acceptance claim rests on the build 16 source snapshot only, not on the deployed server. | Applied |
| P7-C46 | `reviews/DF-024/REVIEW.md` | finding DF-024-F007 | Observation C: the severity must rest on the runtime-observed claim, with the source-only claim shown as independent and unconfirmed on the deployed server. | Applied |
| P7-C47 | `reviews/DF-024/REVIEW.md` | finding DF-024-F007 | Observation C: separates the correction for each claim and labels re-acceptance on a version change as a proposal for the Q-015 decision rather than a requirement. | Applied |
| P7-C48 | `reviews/DF-024/REVIEW.md` | finding DF-024-F007 | Observation C: claim 1 can be retested offline, while claim 2 needs the non-production backend; the retest must cover each claim separately. | Applied |
| P7-C49 | `reviews/DF-025/REVIEW.md` | finding DF-025-F001 | Observation D point 1: the expected behaviour must not read as an approved requirement; it is code intent, and the target state belongs to the Q-018 decision. | Applied |
| P7-C50 | `reviews/DF-025/REVIEW.md` | finding DF-025-F001 | Observation D point 1: labels the acceptance criterion as a proposal pending Q-018 and keeps a decision-independent minimum that fixes the confirmed inconsistency. | Applied |
| P7-C51 | `reviews/DF-025/REVIEW.md` | finding DF-025-F002 | Observation D point 2: separates the controls named by the design from the Skip proposal, and corrects the statement that Back returns to the previous slide, which contradicts the reproduction steps. | Applied |
| P7-C52 | `reviews/DF-025/REVIEW.md` | finding DF-025-F002 | Observation D point 2: the acceptance criteria must test the designed controls and label the way to leave as a proposal. | Applied |
| P7-C53 | `reviews/DF-025/REVIEW.md` | finding DF-025-F003 | Observation D point 3: there is no design statement to be partially implemented; the finding is usability friction. After applying, regenerate reports/FINDINGS_REGISTER.csv with the register tool so the register matches the review. | Applied |
| P7-C54 | `reviews/DF-025/REVIEW.md` | finding DF-025-F003 | Observation D point 3: Partial Match requires a designed behaviour; Not Applicable with an explanation matches the evidence. After applying, regenerate reports/FINDINGS_REGISTER.csv with the register tool so the register matches the review. | Applied |
| P7-C55 | `reviews/QUESTIONS_AND_CONFLICTS.md` | observation D | Observation D points 1 and 5: the proposed answer cites DF-025-F001 as if it established a mandatory language step; the citation must show that the language step is part of the proposal for the decision-maker. | Applied |
| P7-C56 | `reviews/DF-026/REVIEW.md` | finding DF-026-F002 | The stated containment argument covers only phone numbers and does not limit the exposure of the other fields; the severity basis must cite the README 29.2 criteria consistently with SYS-F012. | Applied |
| P7-C57 | `reviews/DF-026/REVIEW.md` | finding DF-026-F008 | Source check: the reels bloc emits the adding state before calling the add, and the reels screen listener shows a masked loader and dismisses it on success or failure. The claim must match the source. | Applied |
| P7-C58 | `reviews/DF-027/REVIEW.md` | finding DF-027-F001 | Consistency: DF-027-E020 and the traceability row record a saved census, which contradicts this sentence. | Applied |
| P7-C59 | `reviews/DF-027/REVIEW.md` | finding DF-027-F001 | Consistency with DF-027-E020 and the corrected DF-027-E006 record. | Applied |
| P7-C60 | `reviews/DF-029/REVIEW.md` | finding DF-029-F002 | DF-028 does not cite DF-029-F002; it defines its own finding (DF-028-F008) for the same product form hint, so the overlap must be stated accurately to avoid double counting. | Applied |
| P7-C61 | `reviews/SHARED_FINDINGS.md` | finding SYS-F004 | DF-021 is named as an instance in the same block (DF-021-F010, DF-021-E013) but is missing from the Affected flows list. | Applied |
| P7-C62 | `reviews/SHARED_FINDINGS.md` | finding SYS-F004 | The list names 20 flows, and DF-021 is the 21st; 19 is the number of review_matrix.csv rows, which include the Vendor banking area. | Applied |
| P7-C63 | `reviews/SHARED_FINDINGS.md` | finding SYS-F004 | Summary table aligned with the corrected count; the findings register is generated from this cell. | Applied |
| P7-C64 | `reports/CROSS_FLOW_ANALYSIS.md` | finding SYS-F004 | Same corrected count of SYS-F004 reach. | Applied |
| P7-C65 | `reports/CROSS_FLOW_ANALYSIS.md` | finding SYS-F004 | Same corrected count of SYS-F004 reach. | Applied |
| P7-C66 | `reports/CROSS_FLOW_ANALYSIS.md` | finding SYS-F004 | Same corrected count of SYS-F004 reach. | Applied |
| P7-C67 | `reports/PRODUCT_AND_BUSINESS_REVIEW.md` | finding SYS-F004 | Same corrected count of SYS-F004 reach. | Applied |
| P7-C68 | `reviews/SHARED_FINDINGS.md` | finding SYS-F011 | The quoted comment is on line 123 of the snapshot; line 122 is blank. The Vendor banking review already cites 123-128. | Applied |
| P7-C69 | `reviews/SHARED_FINDINGS.md` | finding SYS-F013 | Editorial: a missing full stop runs two sentences together in a management-facing record; no change to the finding. | Applied |
| P7-C70 | `reviews/SHARED_FINDINGS.md` | finding SYS-F021 | The code declares an audit trail for the override; stating that none is written, and how this was established, keeps the record consistent with DF-021-F008 and pre-empts the obvious engineering objection. | Applied |
| P7-C71 | `reviews/SHARED_FINDINGS.md` | finding SYS-F022 | The device-gateway failure path sets the error code, so the unqualified statement overstates the scope of the defect. | Applied |
| P7-C72 | `reviews/SHARED_FINDINGS.md` | finding SYS-F024 | Q-003 is drafted, not decided; the recommendation must not read as an approved requirement. | Applied |
| P7-C73 | `reviews/SHARED_FINDINGS.md` | observation E | Repository readers cannot open local/; the row must say what the record is, what it supports and why it is private, without reproducing its content. | Applied |
| P7-C74 | `reports/TECHNICAL_REVIEW.md` | observation E | The link points into the untracked local/ folder and is dead for repository readers; the register row carries the sanitized description. | Applied |
| P7-C75 | `reports/IMPROVEMENT_ROADMAP.md` | observation E | Same dead link into local/; these are the only two report links into the private evidence folder. | Applied |
| P7-C76 | `reports/MANAGEMENT_DECISIONS.md` | finding DF-020-F002 | The revalidation of DF-020 recommends Critical for DF-020-F002 and finds Critical arguable for DF-020-F001; severity is Mahmoud's decision, so both are recorded as alternatives instead of being applied. | Applied |
