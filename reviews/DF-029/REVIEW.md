# DF-029 · Apply for AI Reels: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a vendor ask the platform to promote the shop's products with AI-generated short videos (reels), and confirm that the request is under review. |
| Main users | Vendors with an active shop, in vendor view. Administrators review the request, outside the designed steps. |
| Current implementation | Source-derived only. A status-aware *AI Reels* card on the vendor dashboard, and a note in the media section of the product form, open an information screen. *Apply for AI Reels* sends a request with no form data. The backend stores a PENDING application, refuses a second one while one is pending or approved, and pushes an alert to administrator accounts. The confirmation says the request is under review. An admin API approves or rejects the application and pushes the outcome to the vendor. |
| Main observations | The designed step (DS-249), both screens and DR-202 are implemented in the source in English and Arabic. After submission, the reviewer has no CMS page (SYS-F004). The server does not check that the shop is active (DF-029-F001). The approved state tells the vendor to add a promo video, but the app has no video upload (DF-029-F002). Leaving the confirmation does not return the vendor to where they started, and from the product form *Got It* discards the unsaved product (DF-029-F003). Neither design nor code states any charge or commercial terms. |
| Evidence limitations | Not observed in build 19: the entry needs sign-in, an active vendor account and a backend, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). Push configuration was not read. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 4 Approve, 0 Reject, 0 Notes only; whole flow Notes only. Draft before revalidation: Consistent with the design in the source but not verified at runtime, so every item is *Unverified* with *Partially Collected* evidence. Design: *Notes only* for the step, the apply screen and the whole flow until Q-018 settles the reviewer, how the outcome reaches the vendor, eligibility and any commercial terms. The confirmation screen and DR-202 are proposed for approval. Three findings (one Medium, two Low); SYS-F004 applies to the reviewer side. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 1/1 · screen-at-step items 2/2 · rules 1/1 · acceptance criteria 1/1 · linked Q 1 · linked CF 0 · findings 3 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-029 · Apply for AI Reels |
| Domain | Merchant tools |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-029 · `local/workbooks/DF-029.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-029) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Apply for AI Reels. |
| Business area | Merchant tools |
| Actors | Primary: Vendor · others: none |
| Trigger | Open the AI Reels promotion and choose Apply. |
| Preconditions | Vendor can access the promotion. |
| Inputs | Not stated in the ticket. Implemented: a tap on *Apply Now* (dashboard card) or *Apply to AI Reels* (product form note), then *Apply for AI Reels*. No form fields. The shop's provider ID is read from the cached profile. |
| Outputs | Not stated in the ticket. Implemented: a PENDING application record, a push to administrator accounts, the confirmation (UI-213) and the card state *Under review*. |
| Completion condition | The application-under-review confirmation is visible. Source-derived: UI-213 says *Your request is under review*; not observed in build 19. |
| Upstream dependencies | None documented. Implementation dependency IL-04: an active shop registered in DF-028; the media section of the DF-028 product form is a second entry. |
| Downstream handoffs | None documented. Administrator review follows, with no designed step (Q-018). |
| Blocking decision | After submission · Q-018 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-249 links the promotion to the design’s application confirmation. DR-202 displays under review. | Source-derived: the dashboard card opens UI-212; *Apply for AI Reels* posts the request; on success UI-213 opens and says the request is under review in English and Arabic. Met in the source; not observed in build 19. To verify: a fictional active vendor on the approved non-production backend, in both languages. | Partially Collected | DF-029-E001, DF-029-E003, DF-029-E004 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). Vendor view opens only for an active shop. There, the dashboard shows an *AI Reels* card that reads the shop's latest application. With no application, or after a rejection, the card shows the promotion and *Apply Now*. While an application is pending it shows *Under review*; after approval it shows *Approved*. A second entry sits in the media section of the product create and edit forms (DF-028). Either entry opens the information screen (UI-212). Its *Apply for AI Reels* button sends the request with no form data. On success the confirmation (UI-213) says the request is under review, and *Got It* returns to the vendor home. If an application is already pending or approved, the server answers 409; the app says *You have already applied* and goes back. The server stores a PENDING application and pushes an alert to administrator accounts. An administrator approves or rejects through the admin API, for which the CMS snapshot has no page. The vendor receives a push, and the card changes at its next refresh.

```mermaid
flowchart LR
  D["Vendor dashboard: AI Reels card"] -- "Apply Now (no application, or last one rejected)" --> I["UI-212 information screen"]
  P["Product form media note (DF-028)"] -- "Apply to AI Reels" --> I
  I -- "Apply: POST, no body" --> S{"Server"}
  S -- "201 PENDING" --> C["UI-213 Application Submitted: under review"]
  S -- "409 pending or approved" --> X["Message: already applied; back to opener"]
  C -- "Got It" --> H["Vendor home; card Under review"]
  C -. "system Back" .-> I
  S -. "push to ADMIN accounts" .-> A["Admin API approve or reject (no CMS page)"]
  A -. "push to vendor; card refresh" .-> H
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-249 · Apply to use AI Reels

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Apply to use AI Reels — Application submitted |
| Expected system response (Designed) | Apply for AI Reels → AI Reels application submitted (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The entry is in vendor view, behind sign-in and an active vendor account. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-029 row). |
| Source-derived behaviour (Implemented) | Implemented: the dashboard card reads `GET /api/v1/providers/{providerId}/ai-reel-applications/current` and offers *Apply Now* only when there is no application or the latest one is REJECTED (DF-029-E001). UI-212 ignores taps while a request is in flight, reads the provider ID from the cached profile and sends `POST /api/v1/providers/{providerId}/ai-reel-applications` with no body (DF-029-E003, DF-029-E005). The server checks that the caller owns the provider and that no PENDING or APPROVED application exists, saves a PENDING row and pushes an alert to ADMIN accounts (DF-029-E006, DF-029-E007, DF-029-E010). On 201 the app opens UI-213, whose text says the request is under review (DF-029-E004). |
| Source-derived reading | Consistent |
| Next state | UI-213 confirmation. *Got It* returns to the vendor home, where the card shows *Under review*. |
| Alternative branches | Second entry from the media section of the product form (DF-028), shown only while the vendor may apply (DF-029-E002). Card in the *Under review* or *Approved* state offers no Apply. After a rejection the card offers *Apply Now* again; the server accepts a new application (DF-029-E001, DF-029-E007). |
| Error scenarios | No provider in the cached profile: *We couldn't find this store.* and no request. Duplicate (409): *You have already applied for AI Reels...* and back to the opener. Offline, timeout or server error: a message, Apply enabled again, no confirmation (DF-029-E003, DF-029-E008). The server accepts a shop that is not active (DF-029-F001). Leaving the confirmation is wrong (DF-029-F003). |
| Screens | UI-212, UI-213 |
| Rules | DR-202 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-029-E001, DF-029-E002, DF-029-E003, DF-029-E004, DF-029-E005, DF-029-E006, DF-029-E007, DF-029-E008, DF-029-E009, DF-029-E010 |
| Findings | DF-029-F001, DF-029-F002, DF-029-F003 |
| Outstanding questions | Q-018: who reviews, how the vendor learns the outcome, which shops may apply, and whether any charge or terms apply before Apply |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-249 | UI-212 | Sites 584:1932 | Apply for AI Reels: Screen or state | Approve | Unverified | Partially Collected | DF-029-E003, DF-029-E015 | Implemented as `AiReelsInfoScreen`: headline, sub-headline, a *Before* and *AI Generated* image pair, four benefits and one *Apply for AI Reels* button with a loading label. No form field, price or terms (DF-029-E015). The design verdict waits for Q-018: if AI Reels carries a charge or terms, they belong here before Apply. DF-030 DS-342 records the node's button binding (Sites 584:2006) without a usable destination. Visual equivalence with the node is not claimed. |
| DS-249 | UI-213 | Sites 584:2194 | AI Reels application submitted: Screen or state | Approve | Unverified | Partially Collected | DF-029-E004 | Implemented as `AiReelsApplicationSubmittedScreen`: an image, *Application Submitted!*, *Your request is under review. We'll get in touch with you as soon as possible.* and *Got It* (Arabic strings present). The content fits the designed role; Q-018 does not change it. Its exits are wrong (DF-029-F003). Not observed in build 19. |

### Screen observations

No screenshot exists for this flow. The notes below are source-derived (Implemented) and unverified at runtime.

- **Language.** Every AI Reels string has an English and an Arabic entry (DF-029-E004). Right-to-left layout and text fit were not observed.
- **Feedback and loading.** The Apply button shows *Loading...* and ignores taps while busy. Errors appear as snackbars. The dashboard card shows a spinner only on its first load and keeps its last known state if a later read fails (DF-029-E001, DF-029-E003).
- **Navigation.** UI-212 has an app bar with a back control. UI-213 has none, so only system Back or *Got It* leave it (DF-029-F003).
- **Outcome states.** The card has *Under review* and *Approved* states but no rejected state; after a rejection it shows the promotion again. The reviewer's note is received by the app but shown nowhere (DF-029-E005, DF-029-R02).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-202 · The confirmation says the application is under review.

| Field | Value |
|---|---|
| Requirement | The confirmation says the application is under review. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Vendor; when Application submitted. Figma nodes Sites 584:1932 and 584:2194 (unavailable). |
| Enforced at | Client (confirmation copy). The server state that the copy reflects is PENDING. |
| Implementation behaviour | Implemented: UI-213 opens only after a successful submit and shows *Application Submitted!* and *Your request is under review...*; Arabic *تم تقديم الطلب!* and *طلبك قيد المراجعة...* (DF-029-E004). The server stores the application as PENDING (DF-029-E007). The dashboard card then shows the *Under review* badge (DF-029-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A duplicate (409), a network failure or a server error shows a message and no confirmation (DF-029-E003). |
| Consistency | The confirmation, the card badge, the duplicate message and the server status all say *under review* or PENDING. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-029-E001, DF-029-E004, DF-029-E007 |
| Rationale | The rule is clear and suits the step. Q-018 decides who reviews and how the outcome is communicated; it does not change that the confirmation states *under review*. The source is consistent with the rule; a build 19 observation is needed to verify it. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The flow gives vendors a simple way to request a promotion feature. Commercial position is undefined: neither design nor code states a price, fee, commission, production limit or terms, and the information screen lists benefits only. Approval grants nothing in the system; reels are added by administrators through the CMS promo-video field. If AI Reels has a cost to the business or the vendor, applying without terms creates an open commitment. | DF-029-E003, DF-029-E013, DF-029-E014, DF-029-E015 | Q-018, DF-029-R01 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The designed step is built and extended with status-aware entries (*Under review*, *Approved*) and a second entry in the DF-028 product form, which the design does not show. Open: eligibility, a rejected state, what approval gives the vendor. The approved card asks for a vendor action that DF-028 does not offer. | DF-029-E001, DF-029-E002, DF-029-E013 | DF-029-F002, Q-018 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | One action, a loading state and a plain confirmation in both languages. Effort and error arise where the vendor leaves the confirmation: Back shows Apply again, and *Got It* from the product form discards the unsaved product. A rejection is not shown on the card, and the reviewer's note reaches the vendor only through the push or inbox. The 409 message tells an already approved vendor *We'll let you know once it's reviewed*. Accessibility was not exercised. | DF-029-E001, DF-029-E002, DF-029-E003, DF-029-E004, DF-029-E005 | DF-029-F003, DF-029-R02 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Client and server agree on the contract (POST with no body; statuses PENDING, APPROVED, REJECTED). Duplicates are blocked three times: by the card, by the service check and by partial unique indexes (V68, V119). Weaknesses: eligibility is enforced only by client navigation; the admin alert is queued before the transaction commits, unlike the vendor push; a provider the caller does not own gets 400 rather than 403; an already reviewed application gives a 500. The app's traffic is subject to SYS-F001 and SYS-F002; the `providers` table referenced by V68 is outside Flyway (SYS-F003). | DF-029-E005, DF-029-E006, DF-029-E007, DF-029-E008, DF-029-E009, DF-029-E012 | DF-029-F001, SYS-F001, SYS-F002, SYS-F003 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The reviewer has no CMS page: listing and deciding need direct calls to the admin API (SYS-F004). The new-application alert goes only to active ADMIN accounts with a mobile push token; the CMS snapshot registers no push token and has no inbox, so reviewers may receive no alert. The admin list shows the shop name but not its status. The vendor push depends on push configuration (not read); its copy is English unless an Arabic template is activated, and the CMS snapshot has no template page. | DF-029-E006, DF-029-E010, DF-029-E014 | SYS-F004, DF-029-R01 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Define and equip the after-submission process: a named reviewing team, a CMS queue with decisions and notes, eligibility enforced on the server, any terms shown before Apply, and the outcome with its reason on the vendor's card. | DF-029-E001, DF-029-E007, DF-029-E014 | DF-029-R01, DF-029-R02 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The entry needs sign-in with an active vendor account and a backend; the isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-029). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Vendor view, dashboard *AI Reels* promotion card (active shop). Second entry: the *Apply to AI Reels* note in the media section of the product create and edit forms (DF-028). |
| Evidence still needed | On the approved non-production backend, with a fictional active vendor and a fictional administrator: the card in each state; UI-212 and UI-213 in English and Arabic; a duplicate attempt; Back and *Got It* from both entries, including the product form with unsaved data; an application from an inactive shop through the API; an admin approval and a rejection with a note, and the vendor push, inbox entry and card refresh that follow. |

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-249 | Figma | Unverified: Figma unavailable (D06); nodes Sites 584:1932 (UI-212) and 584:2194 (UI-213) kept. DF-030 DS-342 records the UI-212 button binding (Sites 584:2006) without a usable destination | — | — | The designed transition is inferred | — |
| DS-249 | APK | Unverified: not reachable without a backend and a vendor account; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-249 | Flutter | [`AiReelsPromoCard` vendor_dashboard_screen.dart:64](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart#L64) | `AiReelsPromoCard` | 64 | The AI Reels card sits on the vendor dashboard | DF-029-E001 |
| DS-249 | Flutter | [`AiReelsPromoCard` ai_reels_promo_card.dart:15-21](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/widget/ai_reels_promo_card.dart#L15-L21) | `AiReelsPromoCard` | 15-21 | Declared intent: *Apply Now* only while applying is allowed | DF-029-E001 |
| DS-249 | Flutter | [`didChangeAppLifecycleState` ai_reels_promo_card.dart:54-58](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/widget/ai_reels_promo_card.dart#L54-L58) | `didChangeAppLifecycleState` | 54-58 | Re-reads the status when the app resumes | DF-029-E001 |
| DS-249 | Flutter | [`_load` ai_reels_promo_card.dart:60-92](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/widget/ai_reels_promo_card.dart#L60-L92) | `_load` | 60-92 | Reads the latest application; on error keeps the last known state | DF-029-E001 |
| DS-249 | Flutter | [`_openInfo` ai_reels_promo_card.dart:94-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/widget/ai_reels_promo_card.dart#L94-L98) | `_openInfo` | 94-98 | Opens UI-212 and re-reads the status when control returns | DF-029-E001 |
| DS-249 | Flutter | [`aiReelsCardStateFor` ai_reels_promo_card.dart:100-126](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/widget/ai_reels_promo_card.dart#L100-L126) | `aiReelsCardStateFor` | 100-126 | Promotion, *Under review* or *Approved* card | DF-029-E001 |
| DS-249 | Flutter | [`aiReelsCardStateFor` ai_reels_card_state.dart:24-38](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_card_state.dart#L24-L38) | `aiReelsCardStateFor` | 24-38 | No application or REJECTED gives the promotion; PENDING and APPROVED hide Apply | DF-029-E001 |
| DS-249 | Flutter | [`VendorAdminVideoNotice` vendor_admin_video_notice.dart:14-21](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart#L14-L21) | `VendorAdminVideoNotice` | 14-21 | Second entry in the product form; declares that videos are made by administrators and that the vendor is never sent into the apply flow to be refused | DF-029-E002 |
| DS-249 | Flutter | [`_openAiReels` vendor_admin_video_notice.dart:78-81](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart#L78-L81) | `_openAiReels` | 78-81 | Opens UI-212 and expects control to return to the form | DF-029-E002 |
| DS-249 | Flutter | [`cms_hint` vendor_admin_video_notice.dart:116-117](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart#L116-L117) | `cms_hint` | 116-117 | The note shows the *Upload a short promo clip* hint | DF-029-E002 |
| DS-249 | Flutter | [`canApplyForAiReels` vendor_admin_video_notice.dart:129-133](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart#L129-L133) | `canApplyForAiReels` | 129-133 | The call to action appears only while applying is allowed | DF-029-E002 |
| DS-249 | Flutter | [`createProductScreen` vendor_shop_screen.dart:363](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_shop/vendor_shop_screen.dart#L363) | `createProductScreen` | 363 | The product form is pushed above the vendor home | DF-029-E002 |
| DS-249 | Flutter | [`CreateProductBloc` app_router.dart:624-637](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L624-L637) | `CreateProductBloc` | 624-637 | The form's unsaved state lives in its route | DF-029-E002 |
| DS-249 | Flutter | [`aiReelsInfoScreen` app_router.dart:551-560](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L551-L560) | `aiReelsInfoScreen` | 551-560 | Routes for UI-212 and UI-213 | DF-029-E003 |
| DS-249 | Flutter | [`_apply` ai_reels_info_screen.dart:31-64](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_info_screen.dart#L31-L64) | `_apply` | 31-64 | Busy guard; provider from the cached profile; submit; 409 gives a message and goes back; other errors give a message | DF-029-E003 |
| DS-249 | Flutter | [`pushNamed` ai_reels_info_screen.dart:47-50](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_info_screen.dart#L47-L50) | `pushNamed` | 47-50 | The confirmation is pushed above UI-212 instead of replacing it | DF-029-E003 |
| DS-249 | Flutter | [`ProviderFlowCtaButton` ai_reels_info_screen.dart:78-90](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_info_screen.dart#L78-L90) | `ProviderFlowCtaButton` | 78-90 | Loading label; taps ignored while busy | DF-029-E003 |
| DS-249 | Flutter | [`_BenefitItem` ai_reels_info_screen.dart:155-172](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_info_screen.dart#L155-L172) | `_BenefitItem` | 155-172 | Four benefits; no price, terms or form field | DF-029-E003 |
| DS-249 | Flutter | [`apiErrorMessage` api_error_message.dart:60-106](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L60-L106) | `apiErrorMessage` | 60-106 | Offline, server-down and API error messages | DF-029-E003 |
| DS-249 | Flutter | [`_onGotIt` ai_reels_application_submitted_screen.dart:12-17](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_application_submitted_screen.dart#L12-L17) | `_onGotIt` | 12-17 | *Got It* pops every route down to the vendor home | DF-029-E004 |
| DS-249 | Flutter | [`ai_reels_submitted_body` ai_reels_application_submitted_screen.dart:54-73](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_application_submitted_screen.dart#L54-L73) | `ai_reels_submitted_body` | 54-73 | Title and body of UI-213 | DF-029-E004 |
| DS-249 | Flutter | [`ai_reels_submitted_body` en.json:65](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L65) | `ai_reels_submitted_body` | 65 | *Your request is under review...* | DF-029-E004 |
| DS-249 | Flutter | [`ai_reels_submitted_body` ar.json:65](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/ar.json#L65) | `ai_reels_submitted_body` | 65 | *طلبك قيد المراجعة...* (English translation: "Your request is under review...") | DF-029-E004 |
| DS-249 | Flutter | [`ai_reels_status_approved_body` en.json:59-64](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L59-L64) | `ai_reels_status_approved_body` | 59-64 | Card status copy; the approved body asks the vendor to add a promo video | DF-029-E013 |
| DS-249 | Flutter | [`PickProductVideoEvent` create_product_bloc.dart:380-382](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L380-L382) | `PickProductVideoEvent` | 380-382 | Video pick does nothing: *Promo videos are admin-managed* | DF-029-E013 |
| DS-249 | Flutter | [`ProductVideoUploadSection` product_video_upload_section.dart:11-19](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/product_video_upload_section.dart#L11-L19) | `ProductVideoUploadSection` | 11-19 | Upload widget defined but used by no screen | DF-029-E013 |
| DS-249 | Flutter | [`submitAiReelApplication` vendor_profile_repository_imp.dart:35-62](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/vendor/vendor_profile_repository_imp.dart#L35-L62) | `submitAiReelApplication` | 35-62 | Repository wraps both calls; Dio failures return as errors | DF-029-E005 |
| DS-249 | Flutter | [`adminNotes` ai_reel_application_status_response.dart:24-46](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/ai_reel_application/ai_reel_application_status_response.dart#L24-L46) | `adminNotes` | 24-46 | The status model carries the reviewer's note; no screen shows it | DF-029-E005 |
| DS-249 | Flutter | [`isActive` account_landing_route.dart:19-22](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/account_landing_route.dart#L19-L22) | `isActive` | 19-22 | Vendor view opens only for an active shop | DF-029-E012 |
| — | Flutter | [`canHandleFcmData` notification_navigation.dart:95-130](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L95-L130) | `canHandleFcmData` | 95-130 | `provider_dashboard` pushes are navigable | DF-029-E011 |
| — | Flutter | [`provider_dashboard` notification_navigation.dart:186-204](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L186-L204) | `provider_dashboard` | 186-204 | A tap on the outcome push opens the vendor home | DF-029-E011 |
| DS-249 | API | [`submitAiReelApplication` alababee_api.dart:913-921](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L913-L921) | `submitAiReelApplication` | 913-921 | POST with no body; GET current. The response models match the backend envelope (`data.application`, `data`). Traffic is subject to SYS-F001 and SYS-F002 | DF-029-E005 |
| DS-249 | Backend | [`submitAiReelApplication` ProviderController.kt:500-516](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L500-L516) | `submitAiReelApplication` | 500-516 | 201 with the application | DF-029-E006 |
| DS-249 | Backend | [`getCurrentAiReelApplication` ProviderController.kt:537-554](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L537-L554) | `getCurrentAiReelApplication` | 537-554 | Latest application whatever its status, or null | DF-029-E006 |
| DS-249 | Backend | [`hasRole` SecurityConfig.kt:227-231](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L227-L231) | `hasRole` | 227-231 | Admin paths need the ADMIN role; provider paths need a session | DF-029-E006 |
| — | Backend | [`listApplications` ProviderAiReelApplicationController.kt:15-35](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderAiReelApplicationController.kt#L15-L35) | `listApplications` | 15-35 | Admin list, filterable by status (class `AdminAiReelApplicationController`) | DF-029-E006 |
| — | Backend | [`reviewApplication` ProviderAiReelApplicationController.kt:37-51](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderAiReelApplicationController.kt#L37-L51) | `reviewApplication` | 37-51 | Admin approve or reject with an optional note | DF-029-E006 |
| DS-249 | Backend | [`submitApplication` AiReelApplicationService.kt:33-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/AiReelApplicationService.kt#L33-L67) | `submitApplication` | 33-67 | Ownership, duplicate check, PENDING save, admin push queued inside the transaction | DF-029-E007 |
| DS-249 | Backend | [`getCurrentForProvider` AiReelApplicationService.kt:77-88](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/AiReelApplicationService.kt#L77-L88) | `getCurrentForProvider` | 77-88 | Latest application by creation time | DF-029-E007 |
| — | Backend | [`reviewApplication` AiReelApplicationService.kt:103-145](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/AiReelApplicationService.kt#L103-L145) | `reviewApplication` | 103-145 | Only PENDING can be reviewed; sets APPROVED or REJECTED, note, time and reviewer | DF-029-E007 |
| — | Backend | [`notifyVendorAfterCommit` AiReelApplicationService.kt:147-173](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/AiReelApplicationService.kt#L147-L173) | `notifyVendorAfterCommit` | 147-173 | The vendor push is sent after commit | DF-029-E007 |
| DS-249 | Backend | [`requireOwnedProvider` AiReelApplicationService.kt:175-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/AiReelApplicationService.kt#L175-L184) | `requireOwnedProvider` | 175-184 | Checks ownership only; the shop's status is not read | DF-029-E007 |
| DS-249 | Backend | [`handleDuplicateResource` GlobalExceptionHandler.kt:634-647](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L634-L647) | `handleDuplicateResource` | 634-647 | Duplicate gives 409 | DF-029-E008 |
| DS-249 | Backend | [`handleIllegalArgument` GlobalExceptionHandler.kt:649-658](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L649-L658) | `handleIllegalArgument` | 649-658 | Another user's provider gives 400 | DF-029-E008 |
| DS-249 | Backend | [`handleDataIntegrityViolation` GlobalExceptionHandler.kt:486-501](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L486-L501) | `handleDataIntegrityViolation` | 486-501 | A unique-index violation gives 409 | DF-029-E008 |
| — | Backend | [`handleGenericException` GlobalExceptionHandler.kt:508-512](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L508-L512) | `handleGenericException` | 508-512 | An already reviewed application (`IllegalStateException`) gives 500 | DF-029-E008 |
| DS-249 | Backend | [`ProviderAiReelApplication` ProviderAiReelApplication.kt:7-41](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/entity/ProviderAiReelApplication.kt#L7-L41) | `ProviderAiReelApplication` | 7-41 | Entity with PENDING, APPROVED and REJECTED; no request payload | DF-029-E009 |
| DS-249 | Backend | [`isActive` Product.kt:241](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L241) | `isActive` | 241 | Provider active flag, not read by the application service | DF-029-E012 |
| DS-249 | Backend | [`reviewStatus` Product.kt:261](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L261) | `reviewStatus` | 261 | Provider review status, not read by the application service | DF-029-E012 |
| DS-249 | DB | [`uq_ai_reel_pending_per_provider` V68__provider_ai_reel_applications.sql:1-17](../../local/source/3lababee-new/src/main/resources/db/migration/V68__provider_ai_reel_applications.sql#L1-L17) | `uq_ai_reel_pending_per_provider` | 1-17 | Creates the table; one PENDING row per provider. Its `providers` reference points to a table outside Flyway (SYS-F003) | DF-029-E009 |
| DS-249 | DB | [`uq_ai_reel_approved_per_provider` V119__ai_reel_application_single_approval.sql:11-23](../../local/source/3lababee-new/src/main/resources/db/migration/V119__ai_reel_application_single_approval.sql#L11-L23) | `uq_ai_reel_approved_per_provider` | 11-23 | Removes later duplicate approvals; one APPROVED row per provider | DF-029-E009 |
| — | DB | [`ai_reel_approved` V120__ai_reel_review_notification_templates.sql:1-18](../../local/source/3lababee-new/src/main/resources/db/migration/V120__ai_reel_review_notification_templates.sql#L1-L18) | `ai_reel_approved` | 1-18 | Outcome templates seeded inactive, English only | DF-029-E010 |
| All | CMS | Searched: no CMS page, component or route calls `/api/v1/admin/ai-reel-applications`. Confirms the recorded search; cited as SYS-F004 | — | — | Recorded search, re-run | DF-029-E014 |
| — | CMS | [`immersive_video` EnhancedProductForm.tsx:1459](../../local/source/3lababee-cms-portal-only/src/presentation/components/shop/EnhancedProductForm.tsx#L1459) | `immersive_video` | 1459 | Administrators add a promo video on the CMS product form | DF-029-E014 |
| DS-249 | External | [`notifyAiReelApplicationSubmitted` AppPushNotificationService.kt:445-468](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L445-L468) | `notifyAiReelApplicationSubmitted` | 445-468 | Push to the ADMIN role, route `notifications` | DF-029-E010 |
| DS-249 | External | [`findActiveUsersWithFcmTokensFiltered` UserRepository.kt:481-488](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/repo/UserRepository.kt#L481-L488) | `findActiveUsersWithFcmTokensFiltered` | 481-488 | Recipients: active ADMIN accounts with a push token | DF-029-E010 |
| — | External | [`notifyAiReelApplicationReviewed` AppPushNotificationService.kt:470-515](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L470-L515) | `notifyAiReelApplicationReviewed` | 470-515 | Vendor push with the outcome and the note | DF-029-E010 |
| — | External | [`AI_REEL_APPROVED` AppPushEventType.kt:58-77](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L58-L77) | `AI_REEL_APPROVED` | 58-77 | Event keys; outcome pushes use route `provider_dashboard` | DF-029-E010 |
| — | External | [`sendToUserDetailed` PushNotificationServiceImpl.kt:86-127](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/PushNotificationServiceImpl.kt#L86-L127) | `sendToUserDetailed` | 86-127 | Inbox record, except when push is not configured | DF-029-E010 |
| All | Device | Not applicable: no locker or device involvement | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Double tap on Apply | DS-249 | Concurrency | Source-derived | One request | The busy flag ignores taps while a request is in flight; the button shows *Loading...* | Partially Collected | DF-029-E003 | — |
| NS-2 Second application while one is pending | DS-249 | Duplicate | Source-derived | Refused with a clear message | The card hides Apply. If reached, the server answers 409; the app says *You have already applied...* and goes back. Nothing is stored | Partially Collected | DF-029-E001, DF-029-E003, DF-029-E007, DF-029-E008 | — |
| NS-3 Application after approval | DS-249 | Duplicate | Source-derived | Refused with a message that fits the state | Refused with 409. The app shows the pending-state message (*We'll let you know once it's reviewed*). Reachable only when the card's status read failed | Partially Collected | DF-029-E003, DF-029-E007 | — |
| NS-4 Re-application after a rejection | DS-249 | State | Source-derived | The vendor knows the outcome and its reason before re-applying | Allowed. The card shows the promotion again with no mention of the rejection; the reviewer's note is in the push and inbox only (DF-029-R02) | Partially Collected | DF-029-E001, DF-029-E005, DF-029-E007 | — |
| NS-5 Two devices submit at once | DS-249 | Concurrency | Source-derived | One application | The PENDING unique index makes one insert fail, answered 409 by the integrity handler (exception translation at commit unverified). The admin alert for the failed attempt is already queued, because it is sent inside the transaction | Partially Collected | DF-029-E007, DF-029-E008, DF-029-E009 | — |
| NS-6 System Back on the confirmation | DS-249 | Navigation | Source-derived | Return to where the application started | Returns to UI-212 with Apply active; a second tap gives the 409 message and goes back | Partially Collected | DF-029-E003, DF-029-E004 | DF-029-F003 |
| NS-7 *Got It* after applying from the product form | DS-249 | Navigation | Source-derived | Return to the product form with its data | Pops to the vendor home; the unsaved product form is discarded | Partially Collected | DF-029-E002, DF-029-E004 | DF-029-F003 |
| NS-8 Shop not active (under review, rejected, deactivated) | DS-249 | Permission | Source-derived | Refused | The app hides vendor view for an inactive shop; the server checks ownership only and stores the application | Partially Collected | DF-029-E007, DF-029-E012 | DF-029-F001 |
| NS-9 Another user's provider ID | DS-249 | Permission | Source-derived | Refused | Refused and nothing stored; status 400 (*You can only access AI Reel applications for your own provider*) rather than 403 | Partially Collected | DF-029-E007, DF-029-E008 | — |
| NS-10 No provider in the cached profile | DS-249 | Validation | Source-derived | Clear message, no request | *We couldn't find this store.*; no request sent | Partially Collected | DF-029-E003 | — |
| NS-11 No network or timeout | DS-249 | Offline | Source-derived | Message, no confirmation, retry possible | Network or server message; Apply enabled again. The card keeps its last known state when its read fails. Not observed: the app requires sign-in first | Partially Collected | DF-029-E001, DF-029-E003 | — |
| NS-12 Administrator reviews an application already reviewed | — | State transition | Source-derived | Clear refusal | Refused, but as a 500 *unexpected error* because the exception is not mapped; no CMS page exists (SYS-F004) | Partially Collected | DF-029-E007, DF-029-E008 | — |
| NS-13 Push disabled, permission denied or no push token | — | Notification | Source-derived | The vendor still learns the outcome | The card re-reads the status on resume and on return. With no token the inbox record is still written; if push is not configured, neither push nor inbox record is created. Configuration not read | Partially Collected | DF-029-E001, DF-029-E010 | — |
| NS-14 Arabic layout, large text and TalkBack on UI-212 and UI-213 | DS-249 | Accessibility | Unverified | Readable, mirrored, operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-029-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart:64`; `lib/presentation/screens/vendor_flow/ai_reels/widget/ai_reels_promo_card.dart:15-126`; `lib/presentation/screens/vendor_flow/ai_reels/ai_reels_card_state.dart:8-38` | 2026-12-23 | Yes | DS-249, UI-212, DR-202, AC-1, DF-029-F003 |
| DF-029-E002 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart:14-149`; `lib/presentation/screens/vendor_flow/create_product/views/product_images_view.dart:56`; `lib/presentation/screens/vendor_flow/edit_product/views/edit_product_images_view.dart:53`; `lib/presentation/screens/vendor_flow/vendor_shop/vendor_shop_screen.dart:363, 468, 484`; `lib/application/app_router.dart:624-648` | 2026-12-23 | Yes | DS-249, DF-029-F002, DF-029-F003 |
| DF-029-E003 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/ai_reels/ai_reels_info_screen.dart:16-178`; `lib/application/app_router.dart:551-560`; `lib/common/constants/routes.dart:72-74`; `lib/utils/api_error_message.dart:60-106` | 2026-12-23 | Yes | DS-249, UI-212, AC-1, DF-029-F003 |
| DF-029-E004 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/ai_reels/ai_reels_application_submitted_screen.dart:9-80`; `assets/translations/en.json:42-67`; `assets/translations/ar.json:43-66` | 2026-12-23 | Yes | DS-249, UI-213, DR-202, AC-1, DF-029-F003 |
| DF-029-E005 | Source citation | Flutter | mobile: `lib/domain/usecases/vendor/submit_ai_reel_application_use_case.dart:6-17`; `lib/data/repository/vendor/vendor_profile_repository_imp.dart:35-62`; `lib/data/api_services/alababee_api.dart:913-921`; `lib/data/models/responses/ai_reel_application/ai_reel_application_response.dart:5-44`; `lib/data/models/responses/ai_reel_application/ai_reel_application_status_response.dart:9-46`; `lib/common/enums/ai_reel_application_status.dart:2-20` | 2026-12-23 | Yes | DS-249, DF-029-R02 |
| DF-029-E006 | Source citation | Backend | backend: `main/shops/controller/provider/ProviderController.kt:500-554`; `main/shops/controller/provider/ProviderAiReelApplicationController.kt:15-51`; `main/config/SecurityConfig.kt:227-231` | 2026-12-23 | Yes | DS-249, Q-018 |
| DF-029-E007 | Source citation | Backend | backend: `main/shops/services/provider/AiReelApplicationService.kt:33-199`; `main/shops/repo/provider/ProviderAiReelApplicationRepository.kt:11-31`; `main/shops/domain/provider/dto/AiReelApplicationDto.kt:9-32` | 2026-12-23 | Yes | DS-249, DR-202, DF-029-F001, Q-018 |
| DF-029-E008 | Source citation | Backend | backend: `main/globalExceptions/GlobalExceptionHandler.kt:486-512, 634-658` | 2026-12-23 | Yes | DS-249 |
| DF-029-E009 | Source citation | Backend, DB | backend: `main/shops/domain/provider/entity/ProviderAiReelApplication.kt:7-41`; resources: `db/migration/V68__provider_ai_reel_applications.sql:1-17`, `db/migration/V119__ai_reel_application_single_approval.sql:1-23` | 2026-12-23 | Yes | DS-249 |
| DF-029-E010 | Source citation | External, DB | backend: `main/notifications/AppPushNotificationService.kt:445-515, 935-963, 1024-1095`; `main/notifications/AppPushEventType.kt:58-77`; `main/auth/service/PushNotificationServiceImpl.kt:86-127`; `main/auth/repo/UserRepository.kt:481-488`; resources: `db/migration/V120__ai_reel_review_notification_templates.sql:1-18` | 2026-12-23 | Yes | DS-249, Q-018 |
| DF-029-E011 | Source citation | Flutter | mobile: `lib/application/notification_navigation.dart:95-130, 186-204`; `lib/application/fcm_push_navigation.dart:17-23` | 2026-12-23 | Yes | Q-018 |
| DF-029-E012 | Source citation | Flutter, Backend | mobile: `lib/utils/account_landing_route.dart:12-41`; backend: `main/shops/domain/product/entity/Product.kt:241, 261`; `main/shops/services/provider/ProviderService.kt:166` | 2026-12-23 | Yes | DF-029-F001 |
| DF-029-E013 | Source citation and search | Flutter, Backend | mobile: `lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart:380-382`; `lib/presentation/screens/vendor_flow/widgets/product_video_upload_section.dart:11-19`; `assets/translations/en.json:59-64, 2111-2129`; `assets/translations/ar.json:60, 2116`. Search: `ProductVideoUploadSection` is instantiated by no screen and `PickProductVideoEvent` is dispatched nowhere in `lib`; in the backend, no code outside `AiReelApplicationService` and its repository reads `AiReelApplicationStatus` | 2026-12-23 | Yes | DF-029-F002, Q-018 |
| DF-029-E014 | Recorded CMS search (re-run) | CMS | `review_matrix.csv`, row DF-029, layer `cms`. Re-run on cms `src` and `docs`, case-insensitive: `ai-reel`, `aireel`, `ai_reel`, `ai reel`, `reel`, `ai-reel-applications`, `admin/ai`, `fcm`, `template`. Hits: only the promo-video option (`src/presentation/components/shop/EnhancedProductForm.tsx:1453, 1459, 1821`) and a push-token status display (`src/infrastructure/services/admin.service.ts:43`, `src/presentation/components/users/UserDetailsDrawer.tsx:117`). The generic `/api/v1` proxy route could forward the admin call, but no page uses it | 2026-12-23 | Yes | SYS-F004, Q-018 |
| DF-029-E015 | Search record (commercial terms) | Flutter, Backend, DB | Terms `price`, `fee`, `commission`, `terms`, `payment`, `charge`, `cost` in mobile `lib/presentation/screens/vendor_flow/ai_reels/` and `assets/translations/en.json:42-67`; backend `AiReelApplicationService.kt`, `ProviderAiReelApplication.kt`, `AiReelApplicationDto.kt`; resources V68, V119, V120. No hit except the word *feed* | 2026-12-23 | Yes | UI-212, Q-018 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and its baseline log, and is cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-018 | DS-249 (after submission: who reviews, how the vendor learns the outcome, which shops may apply, any charge or terms); UI-212 (terms before Apply); DR-202 (product decision on who reviews and communicates the result) | DS-249, UI-212 and the whole flow stay *Notes only* until it is decided. UI-213 and DR-202 are proposed for approval because Q-018 does not change the under-review acknowledgement. The DF-029 context is proposed for merging into the shared record. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-018) | Drafted |

## 12. Findings

### DF-029-F001 · The server accepts an AI Reels application from a shop that is not active

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-029 · DS-249 · UI-212 |
| Affected actor | Vendor whose shop is under review, rejected or deactivated; reviewers |
| Preconditions | The user owns a provider record that is not active and holds a valid session |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: a vendor whose shop is deactivated while vendor view is open (the cached profile still shows it active), or any owner calling the endpoint directly, sends `POST /api/v1/providers/{providerId}/ai-reel-applications`. The server stores a PENDING application and returns 201. |
| Expected behaviour | Implemented (declared in the code): the app opens vendor view, where both AI Reels entries sit, only for an active shop ([`isActive` account_landing_route.dart:19-22](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/account_landing_route.dart#L19-L22)). No design or business statement defines eligibility; Q-018 carries it. Proposed (engineering baseline, README 24.3 rule 5): the server enforces the eligibility that the client presents. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `submitApplication` checks only that the caller owns the provider and that no PENDING or APPROVED application exists ([`requireOwnedProvider` AiReelApplicationService.kt:175-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/AiReelApplicationService.kt#L175-L184)). It never reads the provider's `isActive` or `reviewStatus`; a new shop starts inactive until approval (DF-029-E012). The admin list returns the shop name but not its status (DF-029-E007). |
| Evidence IDs | DF-029-E007, DF-029-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Eligibility is enforced only by client navigation; the service checks ownership and duplicates only. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None for eligible vendors. A vendor with an inactive shop can be told the request is under review for a shop that customers cannot see. |
| Business impact | A reviewer may approve, and the team may produce reels for, a shop that is not live. By impact domain a role acts beyond the client's rule (Medium); lowered one level because it needs a stale cached profile or a direct API call, and an administrator's decision stands before anything is granted. No money, access or personal data is affected. |
| Operational impact | Extra queue entries; reviewers must check the shop status elsewhere. |
| Recommendation type | Correct |
| Recommended correction | Refuse the submission, with a stable error code, when the provider is not active or not approved, applying the eligibility rule decided under Q-018. Add the shop status to the admin list. |
| Alternatives | Keep the server open and show the shop status on the reviewer page built under SYS-F004, so reviewers reject such applications. |
| Acceptance criteria | The server refuses an application for an inactive or unapproved shop with a clear message; the admin list shows each shop's status. |
| Retest requirements | On the non-production backend: apply with an active shop (201), a deactivated shop and a shop under review through a direct call (both refused). |
| Shared reference | SYS-F017. Flow-specific impact: AI Reels applications from inactive shops |
| Status | Draft |

### DF-029-F002 · The approved state tells the vendor to add a promo video, which the app does not allow

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-029 · DS-249 (dashboard card in the approved state; product form note) · no UI record |
| Affected actor | Vendor with an approved application; vendor on the media section of the product form |
| Preconditions | The latest application is APPROVED, or the vendor is creating or editing a product |
| Reproduction steps | Not reproducible at runtime. Source-derived: the approved card shows the approved body text; the product form's *AI / Promo Video* section shows the hint under an administrator icon. |
| Expected behaviour | Implemented (declared in the code): promo and AI reel videos are created by administrators and vendors cannot upload them ([`PickProductVideoEvent` create_product_bloc.dart:380-382](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L380-L382), *Promo videos are admin-managed*; the class comment of `VendorAdminVideoNotice`). No design statement covers the approved state. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the approved card says *AI Reels is active for your store. Add a promo video to your products to appear in the reels feed.* (Arabic equivalent). The product form note says *Upload a short promo clip for your product...* ([`cms_hint` en.json:2116](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2116)). No vendor screen offers a video upload: `ProductVideoUploadSection` is used by no screen and `PickProductVideoEvent` is dispatched nowhere. Approval changes nothing else in the system: no other code reads the application status (DF-029-E013). |
| Evidence IDs | DF-029-E002, DF-029-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Copy written for a vendor video upload was kept after videos became admin-managed. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | An approved vendor looks for a video upload that does not exist and may conclude that the feature does not work. |
| Business impact | The value of approval is unclear to the vendor. |
| Operational impact | Likely support contacts asking how to add the video; not measured. |
| Recommendation type | Correct |
| Recommended correction | Replace the approved body with the next step decided under Q-018 (for example, that the 3lababee team prepares reels for selected products), in both languages. Change the product form hint to say videos are added by the 3lababee team. |
| Alternatives | If product decides that vendors may upload videos, route the existing unused upload section instead of changing the copy. |
| Acceptance criteria | No vendor-facing text asks the vendor to upload a video unless an upload control exists. |
| Retest requirements | Approved application, English and Arabic: read the card; open the media section of the product create and edit forms. |
| Shared reference | None. The product form hint is also recorded in DF-028-F008, which counts it; this finding adds the approved AI Reels card copy. |
| Status | Draft |

### DF-029-F003 · Leaving the confirmation does not return the vendor to where the application started

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-029 · DS-249 · UI-212, UI-213 |
| Affected actor | Vendor |
| Preconditions | An application was submitted successfully |
| Reproduction steps | Not reproducible at runtime. Source-derived: (a) start creating or editing a product, open *Apply to AI Reels* in the media section, apply, tap *Got It*: the vendor home opens and the product form with its unsaved data is gone. (b) From either entry, apply, then press system Back on the confirmation: UI-212 returns with *Apply for AI Reels* active; a tap gives *You have already applied* and goes back. |
| Expected behaviour | No design statement covers the exits: the transition to UI-213 is inferred and the product form entry is not designed. Implemented (declared in the code): both entries await the apply flow and re-read the status when control returns to them, and they are meant never to send the vendor into the apply flow only to be refused as a duplicate (DF-029-E001, DF-029-E002). Proposed (platform practice): a finished side task returns to the screen that opened it, without discarding unsaved input. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: UI-212 pushes the confirmation above itself instead of replacing it, then clears its busy flag ([`pushNamed` ai_reels_info_screen.dart:47-50](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_info_screen.dart#L47-L50)). UI-213 has no back handling, and *Got It* pops every route down to the vendor home ([`_onGotIt` ai_reels_application_submitted_screen.dart:12-17](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/ai_reels/ai_reels_application_submitted_screen.dart#L12-L17)). The product create and edit forms are routes above the vendor home, and their unsaved state lives in the route (DF-029-E002). |
| Evidence IDs | DF-029-E001, DF-029-E002, DF-029-E003, DF-029-E004 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The confirmation's exits were written for the dashboard entry only: the confirmation is pushed rather than swapped for UI-212, and *Got It* targets the vendor home rather than the screen that opened the flow. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A vendor who applies while creating or editing a product loses the details, variants and photos entered so far and must enter them again. Back from the confirmation offers Apply again and ends in a refusal message. |
| Business impact | Friction in catalogue building; possibly fewer products completed; not measured. Rated Medium: a secondary path loses the vendor's unsaved input; money, access and privacy are unaffected; workaround: save the product first, or apply from the dashboard. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Replace UI-212 with the confirmation (`pushReplacementNamed`) and make *Got It* a single pop, so control returns to whichever entry opened the flow. |
| Alternatives | Let UI-212 await the confirmation and close itself when the confirmation closes. |
| Acceptance criteria | From the dashboard, *Got It* and Back both return to the dashboard with the card showing *Under review*. From the product form, both return to the form with its data intact. |
| Retest requirements | Both entries, English and Arabic; Back and *Got It*; the product form with unsaved data. |
| Shared reference | None |
| Status | Draft |

Shared findings that apply to this flow: [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) and [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) for the app's traffic; [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration) for the `providers` table that V68 references; [SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis) for the missing CMS reviewer page, confirmed by the re-run search (DF-029-E014).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-029-R01 | E. Operational | Requires Product Decision | Define and equip the after-submission process: a named reviewing team, a CMS queue and decision page over the existing admin API, eligibility, any charge or terms, and the expected response time stated on the confirmation | No reviewer tool or reliable alert exists, and terms are undefined (DF-029-E006, DF-029-E010, DF-029-E014, DF-029-E015; SYS-F004) | Yes: Q-018 |
| DF-029-R02 | C. UI/UX | Requires Product Decision | Show the outcome on the AI Reels card: a *Declined* state with the reviewer's note and a re-apply option, and an *Approved* state that states the next step | The app receives the status and the note but shows neither for a rejection (DF-029-E001, DF-029-E005, DF-029-E007, DF-029-E010) | Yes: how the vendor learns the outcome (Q-018) |

### DF-029-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the application is stored as PENDING and an alert is pushed to active ADMIN accounts with a mobile push token. Reviewers have no CMS page; a decision needs a direct `PATCH` to the admin API. The vendor learns the outcome by push, an inbox record if push is configured, and the card at its next refresh. No eligibility rule on the server, no terms. |
| Intended behaviour | Designed: *A reviewer receives the application. The design leaves the review role and subsequent decision unspecified.* No business statement exists. |
| Identified problem | After submission the operating role, tool, alert, outcome channel, eligibility and commercial terms are undefined, and the reviewer side cannot be operated from the CMS snapshot. |
| Supporting evidence (IDs) | DF-029-E006, DF-029-E007, DF-029-E010, DF-029-E014, DF-029-E015 |
| Root cause | Unverified: the feature was built ahead of a product decision on its operation; the CMS snapshot predates or omits the reviewer page (SYS-F004). |
| User impact | Vendors may wait without a known time frame; a rejected vendor sees no reason on the card. |
| Business impact | Hypothesis: applications can sit unreviewed, and a paid or limited service could be committed without terms. Not measured. |
| Operational impact | Reviews need engineering-level API access; no audit view of decisions in a tool. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the decision-maker names the reviewing team and states whether AI Reels carries any charge or terms. Only active, approved shops can apply, enforced on the server. If terms apply, UI-212 shows them and Apply records acceptance. A CMS page lists applications with the shop's status, and records approve or reject with a note. New applications are visible as a CMS queue. The vendor receives a push and inbox entry in their language, and the card shows *Under review*, *Approved* with the next step, or *Declined* with the note. |
| Alternatives, with advantages and disadvantages | (a) Keep the admin API and add only a CMS page: smallest change, but terms and eligibility stay undefined. (b) Full process as proposed: clearest for vendors and operators; needs a product decision and two layers of work. (c) Replace the in-app application with a contact request to the commercial team: no reviewer page needed, but loses the in-app status. |
| Dependencies and implementation considerations | Q-018; SYS-F004 (CMS page); DF-029-F001 (server eligibility); DF-029-F002 (approved copy); Arabic notification templates or translated default copy. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: applications are decided within an agreed time and vendors understand the outcome. Measure the time from submission to decision, and the share of re-applications after a rejection, from the application table. |
| Acceptance and retest criteria | An operator can list, approve and reject applications in the CMS with a note; the vendor sees the outcome on the card in both languages; an inactive shop cannot apply; any terms appear before Apply. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product and commercial: reviewer role, eligibility, charge and terms) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Vendor applies"] --> a2["PENDING row"] --> a3["Push to ADMIN accounts with a mobile token"]
    a3 --> a4["Direct admin API call, no CMS page"] --> a5["Vendor push; card refresh; rejection not shown"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Eligible shop sees terms, if any, and applies"] --> b2["PENDING row"] --> b3["CMS queue for the named team"]
    b3 --> b4["Approve or reject with note in CMS"] --> b5["Vendor push and inbox; card shows outcome and note"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-029 (whole flow) | Notes only | Unverified | Partially Collected | DF-029-E001, DF-029-E003, DF-029-E004, DF-029-E007, DF-029-E014 | In the source, the apply screen, the request and the under-review confirmation are built in English and Arabic. Not yet observed in build 19 (no test vendor account or backend). After submission, reviewers have no CMS page; reviewer, outcome channel, eligibility and any terms remain open under Q-018. |
| `DF-029/DS-249` | Approve | Unverified | Partially Collected | DF-029-E001, DF-029-E003, DF-029-E004, DF-029-E005, DF-029-E007 | Apply sends the request and opens the under-review confirmation; duplicates are refused. Eligibility and any terms before Apply depend on Q-018. The exits from the confirmation need correction. |
| `DF-029/DS-249/UI-212` | Approve | Unverified | Partially Collected | DF-029-E003, DF-029-E015 | An information screen with benefits and one Apply button; no form fields, price or terms. If AI Reels carries a charge or terms (Q-018), they belong on this screen before Apply. |
| `DF-029/DS-249/UI-213` | Approve | Unverified | Partially Collected | DF-029-E004 | The confirmation says the request is under review, as designed. Not yet observed in build 19. |
| `DF-029/DR-202` | Approve | Unverified | Partially Collected | DF-029-E001, DF-029-E004, DF-029-E007 | The confirmation text says the request is under review in both languages. Who reviews, and how the vendor is told, is open under Q-018 and does not change this rule. |

## 15. Remaining limitations

- No runtime evidence: the flow needs sign-in, an active vendor account and a backend. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19; equivalence is not assumed (D07). The three findings rest on exact citations, with build 19 equivalence unproven.
- Figma is unavailable (D06). The content of nodes 584:1932 and 584:2194 is known only from the handoff titles; no visual equivalence is claimed.
- Push and inbox configuration (push enabled, inbox persistence, FCM set-up) was not read, because configuration files may hold secrets. Whether vendors and administrators actually receive the pushes is unverified.
- Whether any administrator uses the mobile app, and so receives the new-application alert, is unknown.
- The commit-time translation of a unique-index violation into the 409 answer (NS-5) was not traced.
- The CMS in use today may differ from the April 2026 snapshot (D08); the reviewer page may exist there.
- Arabic copy was not reviewed by a native editor; accessibility (TalkBack, large text) was not exercised.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 5 of 5 flow items and 1 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-029 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:34:06.289Z) |
| Native submission status | Submitted in the explorer and exported natively; 6 records in the flow export |
| Expected scoped decision items | 5 |
| Submitted scoped decision items | 5 |
| Approved count | 4 |
| Rejected count | 0 |
| Notes-only count | 1 |
| Linked questions answered | 1 (Q-018) |
| Linked conflicts answered | 0 |
| Missing review items | 0 |
| Pending management decisions | Q-018 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `f012ed4fe178a3b9cb608a920870baaf2f6954483e2d134c45bcce8c40584810`) |

### Submission summary

- **Overall engineering assessment.** The application journey is designed clearly and the supplied source implements it end to end in English and Arabic; nothing was observed in build 19 because the flow sits behind sign-in and no isolated test backend exists. Four of the five items are approved; the whole flow stays Notes only because the process after submission is undefined.
- **Main strengths.** one tap from the promotion to the application, duplicate applications refused by the server, a pending record with an administrator alert, and a confirmation that states the request is under review (DR-202).
- **Main concerns.** reviewers have no CMS page, so applications can be decided only through the administrator API (SYS-F004); the server accepts applications from shops that are not active (DF-029-F001); the approved card asks vendors to add a promo video the app does not let them upload (DF-029-F002); leaving the confirmation does not return the vendor to the starting screen, and from the product form it discards unsaved data (DF-029-F003). After a rejection the card offers Apply Now again without the reviewer's note.
- **Remaining implementation risks.** push delivery, the card refresh after a decision, the Arabic layout and accessibility are unverified; build 19 equivalence with the build 16 source is unproven.
- **Remaining business decisions.** Q-018, which must name the reviewing team, how and when the vendor learns the outcome, which shops may apply, and whether any charge or terms apply.
- **Recommended improvements.** decide Q-018, then give reviewers a CMS queue over the existing administrator API, enforce eligibility on the server, correct the approved-card copy and the confirmation exits, and retest on an isolated backend with fictional accounts. Evidence: source verified (build 16); runtime pending; business decision pending: Q-018.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 2 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-029/DS-249` | Notes only | Approve | The ticket says the application and acknowledgement can be assigned now and scopes Q-018 to the process after submission, so the designed path to the under-review confirmation can be decided; the post-submission questions are carried in the whole-flow note. |
| `DF-029/DS-249/UI-212` | Notes only | Approve | The draft held the screen for possible commercial terms under Q-018, but no charge appears in the design or the code and the ticket says the application can be assigned now; terms decided later would be added before Apply without changing the designed screen. |
