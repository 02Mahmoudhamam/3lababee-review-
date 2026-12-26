# Runtime evidence: emulator sessions and flow reachability

Status: W0 complete (2026-12-23). Internal draft for Mahmoud Hamam.

This record holds the runtime part of the review: how build 19 is run, what each session established, and how far each of the 29 flows can be followed without a backend. Flow reviews cite it instead of repeating it. The start-up procedure is in [README.md section 27.5](../README.md#275-android-emulator-baseline).

## Runtime environment (all sessions)

| Item | Value |
|---|---|
| Build | `alababee.app` 1.0.0 (19), APK SHA-256 prefix `2e09d6a8`, installed unmodified |
| Device | AVD `3lababee_Review_API36`, serial `emulator-5584`, Android 16 (API 36), x86_64, 1080 × 2400 at 420 dpi, no Google account |
| Backend | None. The emulator is network-isolated: airplane mode on, Wi-Fi and mobile data off, DNS disabled on the host side. |
| Actor | Unauthenticated visitor. No account, credential, OTP, order, payment or locker action was used or attempted. |
| Capture | `adb exec-out screencap` for screenshots, `uiautomator dump` for the accessibility tree of the same moment, both under `local/evidence/DF-xxx/` (`screenshots/` and `runtime/`), with a capture log (`runtime/capture-log.csv`) giving file name, time and focused window. Since 2026-12-26 each screenshot a review embeds also has a publication copy in `reviews/DF-xxx/screenshots/`: same name and image data, metadata removed, checked for personal data, codes and infrastructure details before publication |

## Sessions

| Session | Date and time (+03:00) | Isolation proof | Scope | Evidence |
|---|---|---|---|---|
| 1 (Phase 2) | 2026-12-23, 20:28–20:37 | RTB-E002: *Network is unreachable* before installation and launch, and at the end | Installation, first launch, onboarding, sign-in and sign-up entry, Arabic layout, rotation | RTB-E001 to RTB-E025 |
| 2 (W0, Phase 3) | 2026-12-23, 21:33–21:48 | RTB-E026: airplane mode on, Wi-Fi and data off, no active network, *Network is unreachable*, recorded before the first launch and again at the end | DF-025 in English and Arabic, the Skip path, persistence, font scale 130%; DF-024 entry screens, client validation, offline error, sign-up validation, Terms and Privacy pages; public deep links for DF-011, DF-016 and DF-026 | RTB-E026, RTB-E027 and 43 screenshots: 21 in DF-025, 19 in DF-024, 1 each in DF-011, DF-016 and DF-026 |

Session 2 reproduced the session 1 observations it repeated: the notification prompt over the splash and again on the next launch, the carousel without Next or Previous controls, Back on the carousel returning to the introduction, onboarding persistence, Arabic right-to-left layout, and the Firebase start-up exception (RT-19). Repeated observations raise evidence confidence under README section 29.2.

### Operating notes for session 2

These notes keep the evidence honest; none of them is a finding about the app.

- **Unexpected permission grant.** At 21:36:31 the log recorded a click on *Allow* in the notification dialog (RTB-E027). The review session sent no tap at that moment; its only attempted tap, on *Don't allow*, found no matching control. The emulator window was open on the host desktop, so a manual click on the window is the likely cause. The permission was revoked and its flags cleared at once, which restored the default state; Android stopped the app as it always does on revocation. No observation used the granted state.
- **Captures renamed or removed.** Every screenshot name describes what the image shows. One capture showed the notification prompt instead of the expected sign-in screen and was renamed accordingly. Two captures taken when a tap missed its target were deleted as duplicates and taken again. No image was edited.
- **App data cleared.** Before each first-launch run the app's own local data on this emulator was cleared (`pm clear`, the RTB-E025 procedure). No personal data exists on the emulator.
- **Log filter.** The sanitized log RTB-E027 kept only lines that name the app package. The header of the Firebase exception was transcribed into the file from the raw capture before the raw capture was deleted.
- **Font scale.** The system font scale was set to 130% for four captures and restored to 100% afterwards.

## Evidence naming

Screenshots are named `DF-xxx_DS-xxx_UI-xxx_NN_What-It-Shows.png`. `DS` and `UI` carry the step and screen the image shows, taken from the flow's handoff records. `UNMAPPED` replaces the UI ID when the screen has no verified UI record (for example the system notification dialog or a screen outside the flow), `PRE` replaces the DS ID for screens shown before the flow's first step, and `ENTRY` marks an entry-point attempt. The two-digit number gives the capture order within the flow. The language suffix is `EN` or `AR`. Each screenshot is registered once as evidence `DF-xxx-Ennn` in its flow review.

## Flow reachability without a backend

Build 19 has no guest or browse-without-account entry: the sign-in screen offers only phone sign-in, registration and Google sign-in (DF-024 evidence). Every flow whose entry sits behind sign-in therefore stops at the sign-in screen. That screen marks an access boundary; it is never presented as evidence of an authenticated flow. Entry points come from [review_matrix.csv](../review_matrix.csv) (layer `entry`).

| Flow | Entry point (source) | Runtime attempt | Furthest point reached | Needed to continue |
|---|---|---|---|---|
| DF-001 | Home *Services* tile, signed-in customer | Launch, onboarding, sign-in | Sign-in (access boundary) | Non-production backend; fictional customer account; a breakfast service offered by a test vendor |
| DF-002 | Services hub, dry-clean card, signed-in customer | As DF-001 | Sign-in (access boundary) | As DF-001, with a dry-clean service |
| DF-003 | Services hub, *My Active Subscriptions*, signed-in customer | As DF-001 | Sign-in (access boundary) | As DF-001, with an existing request or subscription |
| DF-004 | Vendor dashboard services promotion card | As DF-001 | Sign-in (access boundary) | Fictional vendor account with an approved shop |
| DF-005 | Vendor service chooser, dry-clean card | As DF-001 | Sign-in (access boundary) | As DF-004 |
| DF-006 | Vendor dashboard *My Services* card | As DF-001 | Sign-in (access boundary) | As DF-004, with a published service and requests |
| DF-007 | Cart *Go To Checkout*, signed-in customer | As DF-001 | Sign-in (access boundary) | Fictional customer with a locker subscription and a cart; a test shop with stock; no real payment |
| DF-008 | Cart *Go To Checkout*, signed-in customer | As DF-001 | Sign-in (access boundary) | Fictional customer with an address and a cart; a test shop |
| DF-009 | Vendor dashboard *Pending Orders* card | As DF-001 | Sign-in (access boundary) | Fictional vendor with a pending order; payable bank details for bank-transfer orders |
| DF-010 | Vendor dashboard *Deliveries* card | As DF-001 | Sign-in (access boundary) | Fictional vendor; test captain invitations |
| DF-011 | Captain activation link (public flow, deep link) | Activation link with a placeholder token | Activation screen in its offline error state (*Can't reach the server*, *Retry*) | Genuine invitation from a test vendor; backend to validate the token |
| DF-012 | Captain dashboard, signed-in captain | As DF-001 | Sign-in (access boundary) | Fictional active captain with an assigned test order |
| DF-013 | Captain bottom navigation, signed-in captain | As DF-001 | Sign-in (access boundary) | As DF-012, with history and earnings |
| DF-014 | Locker dashboard *Receive New Order*, locker owner | As DF-001 | Sign-in (access boundary) | Fictional locker owner; a locker simulator or an approved test locker; no door operation on a live board |
| DF-015 | Locker dashboard *Schedule order dispatch* | As DF-001 | Sign-in (access boundary) | As DF-014, with two test lockers |
| DF-016 | Dispatch invitation deep link for an external courier (the app's custom scheme; the https SMS link was not opened) | Dispatch link with a placeholder value, signed out | Sign-in with a back control: the app routes dispatch links to sign-in. The server's guest page, which needs no account, was not reached | Genuine test invitation; a courier account policy (see the DF-016 review) |
| DF-017 | As DF-015 | As DF-001 | Sign-in (access boundary) | As DF-015; the flow is blocked by Q-006 |
| DF-018 | Vendor order details, captain actions | As DF-001 | Sign-in (access boundary) | As DF-009, with an assigned captain |
| DF-019 | Home *Buy Your Locker* tile | As DF-001 | Sign-in (access boundary) | Fictional customer with a pending locker purchase |
| DF-020 | Dashboard *My Gifts* card | As DF-001 | Sign-in (access boundary) | Two fictional customers; a test locker |
| DF-021 | Locker dashboard *Manage my lockers* | As DF-001 | Sign-in (access boundary) | Two fictional customers sharing a test locker; the flow is blocked by Q-005 |
| DF-022 | Customer order details | As DF-001 | Sign-in (access boundary) | Fictional customer with a completed test order |
| DF-024 | Splash to sign-in | Launch, onboarding | Sign-in and sign-up screens, client validation, offline errors | Non-production backend and fictional accounts for sign-in, OTP and recovery |
| DF-025 | Splash to introduction on first launch | Full journey | Completed in English and Arabic | None for the client journey |
| DF-026 | Smart Shops list item; product share link | Product link with a placeholder ID, signed out | Introduction screen (onboarding not yet complete). The placeholder ID is not a valid product ID, so the app discarded it (`ProductDeepLink.parseProductId` accepts UUIDs only). Source-derived: a valid link is held, but not opened after sign-in ([DF-026-F006](DF-026/REVIEW.md#df-026-f006--a-product-link-opened-while-signed-out-is-not-opened-after-sign-in)) | Fictional customer; a test shop with products |
| DF-027 | Home *Buy Your Locker* tile | As DF-001 | Sign-in (access boundary) | Fictional customer; test locker locations and plans; no real payment |
| DF-028 | Profile *Switch to vendor* | As DF-001 | Sign-in (access boundary) | Fictional customer account |
| DF-029 | Vendor dashboard *AI Reels* promotion card | As DF-001 | Sign-in (access boundary) | Fictional vendor account |
| DF-031 | Locker dashboard and account settings | As DF-001 | Sign-in (access boundary): no support or settings entry exists before sign-in | Fictional customer account |

| Runtime journeys | Flows |
|---|---|
| Attempted | 29 |
| Completed (client journey) | 1: DF-025 |
| Partly observed (the flow's own screens reached) | 2: DF-024 (sign-in and sign-up), DF-011 (activation screen, offline state) |
| Entry behaviour observed, flow screens not reached | 2: DF-016 (the app routes the invitation deep link to sign-in), DF-026 (introduction screen; the placeholder product ID was discarded) |
| Stopped at the sign-in access boundary | 24 |
