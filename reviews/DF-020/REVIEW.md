# DF-020 · Send or receive a gift: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a customer send a gift to another 3lababee user's smart locker, either bought from a store or taken from the sender's own locker, and let the recipient see and collect it. |
| Main users | Gift sender and gift recipient (customers). Supporting actors: the store, which reviews the gift and verifies payment (DF-009); the store's captain (DF-012) or a courier invited through the relay (DF-016). |
| Current implementation | Implemented in the build 16 source. A My Gifts hub with *Sent* and *Received* tabs. Two origins. Store gift: cart, recipient lookup, gift checkout (time, occasion, message, recipient locker, size), store review, bank transfer, recipient notified on receipt confirmation, captain delivers to the recipient's locker. Locker gift: lookup, form (type, size, lockers, time, duration, note), availability check, creation with a hold in each locker, open own locker, confirm deposit, invite a courier. The recipient's gift is revealed after payment or deposit and is collected by opening the door and confirming. Gift screens call the API directly. Admin gift APIs exist, with no CMS page. |
| Main observations | Both origins are locker-only and follow the help text. The recipient lookup returns any account's user ID and name to any token holder (F001). The availability responses carry the recipient's locker addresses (F002). Creating a locker gift ignores the recipient's gift settings (F007). The store-gift message reaches only the store (F003). The recipient is told the gift has arrived before it is in the locker, and a store gift's arrival is not announced (F005). A locker gift is confirmed as deposited with no photo or courier (F008). |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). A read-only inspection of the build 19 package found the same gift API paths and strings as the source (DF-020-E019). Code equivalence is still not proven (D07). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 34 Approve, 0 Reject, 20 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for every item, because there is no runtime evidence. The source reading is consistent for the main sequence of both origins and partly consistent for DR-184, DR-186, DR-197 and DR-198. Design: *Approve* for 29 items, *Notes only* for 26 where Q-006, Q-002 or CF-020 blocks a verdict. Ten findings: three High, four Medium, three Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 15/15 · screen-at-step items 33/33 · rules 6/6 · acceptance criteria 4/4 · linked Q 2 · linked CF 1 · findings 10 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-020 · Send or receive a gift |
| Domain | Gifts |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-020 · `local/workbooks/DF-020.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-020) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Send or receive a gift. |
| Business area | Gifts |
| Actors | Primary: Gift sender · others: Gift recipient, System |
| Trigger | Choose Send As Gift, or open My Gifts as a recipient. |
| Preconditions | Sending requires a recipient lookup. The pictured locker delivery path requires an eligible recipient. |
| Inputs | Implemented. Sender: a recipient identifier (3lababee Style QR, mobile number, or a user ID in the phone sheet). Store gift: the cart, the recipient's locker when there are several, delivery time, occasion, optional gift message, locker size, then the transfer receipt (DF-008). Locker gift: gift type, size, sender and recipient lockers, time, duration, optional note, then the courier's phone. Recipient: open the locker and confirm collection. |
| Outputs | Implemented. A GIFT order (source STORE or PERSONAL_LOCKER) with a hold in the recipient's locker; for a locker gift, a second hold in the sender's locker and a courier invitation. A recipient gift row, hidden until payment or deposit is confirmed, then shown with a push. Collection completes the order. |
| Completion condition | A sender reaches place-order confirmation or deposit instructions. A received gift is shown to the recipient. |
| Upstream dependencies | None in the ticket. Implemented dependencies: DF-026 (cart), DF-027 (locker subscriptions of sender and recipient), DF-007 and DF-008 (checkout and transfer payment), DF-009 (store review). |
| Downstream handoffs | None in the ticket. Implemented handoffs: DF-012 (captain delivery of a store gift), DF-016 (courier relay of a locker gift), DF-022 (return card on gifts). |
| Blocking decision | Branch · Q-006 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-217 displays account not found on a lookup miss. | Source-derived: a miss returns an error that the app maps to "Recipient not found. Please check the number and try again." inside the phone sheet, or "No 3lababee account uses this number." when no message arrives. Build 19 bundles the same strings. Not observed at runtime (sign-in boundary). To verify: look up an unused fictional number on the non-production backend, in both languages. | Partially Collected | DF-020-E004, DF-020-E005, DF-020-E019 |
| AC-2 | DS-218 exposes gift type and timing on a match. | Source-derived: after a match the locker form shows gift type, size, date and time, and duration; the store form shows delivery time and occasion. To verify: complete a lookup with a fictional recipient and open both forms. | Partially Collected | DF-020-E007, DF-020-E012 |
| AC-3 | DS-221 exposes Cancel and Place Gift Order. | Source-derived: the store-gift confirm sheet ends with *Cancel* and *Place Gift Order*; build 19 bundles the same label. To verify: open the sheet with a fictional cart and recipient. | Partially Collected | DF-020-E007, DF-020-E019 |
| AC-4 | DS-213 displays the received-gift view. | Source-derived: a revealed gift appears on *Received* and opens a detail with sender, message, status and collection actions. To verify: reveal a gift to a second fictional customer and open My Gifts. | Partially Collected | DF-020-E001, DF-020-E015 |

### Current journey (As-Is)

Implemented (source snapshot). Nothing was observed in build 19 beyond sign-in. The dashboard *My Gifts* card opens the hub on *Sent*; when new gifts exist, a surprise page opens first and the hub then shows *Received*. A gift push opens *Received*. The send action asks for the source. A store gift can also start from the cart's *Send As Gift* or from scanning a style. Both origins pass a gift intro (style scan or phone lookup). The store origin continues to the gift checkout, a confirm sheet and order placement; the store reviews the order, the sender pays by transfer, the store confirms the receipt, the recipient is told, and the store's captain delivers. The locker origin continues to a form and an availability check, creates the gift with two holds, opens the sender's compartment, confirms the deposit, tells the recipient, and asks for a courier. The recipient opens the compartment from the gift detail and confirms collection.

```mermaid
flowchart LR
  D["Dashboard: My Gifts card"] --> H["My Gifts hub, Sent tab first (UI-175)"]
  H -- "new gifts" --> S["A surprise just arrived (UI-171)"]
  S --> R["Received tab (UI-178)"]
  P["Gift push"] --> R
  R --> RD["Gift detail: open locker, confirm collection"]
  H -- "Send" --> SRC{"Source sheet (UI-239)"}
  C["Cart: Send As Gift (UI-049)"] --> I
  SRC -- "From a store" --> I["Intro: scan style or find by phone (UI-202)"]
  SRC -- "From your locker" --> I
  I --> L["Lookup: style, phone or user ID (UI-203)"]
  L -- "miss" --> NF["Account not found (UI-218)"]
  L -- "store origin" --> SG["Gift checkout: time, occasion, message, locker, size (UI-237)"]
  SG -- "Verify" --> CS["Confirm sheet: Cancel or Place Gift Order (UI-238)"]
  CS -- "Place" --> VR["Store review (DF-009)"]
  VR --> PAY["Sender pays by transfer (DF-008)"]
  PAY --> REV1["Recipient told"]
  REV1 --> CAP["Captain delivers to recipient locker (DF-012)"]
  L -- "locker origin" --> LF["Locker form: type, size, lockers, time, duration (UI-240, UI-241)"]
  LF -- "Check availability" --> AV["Availability results (UI-242)"]
  AV -- "Continue" --> CR["Create: hold both compartments"]
  CR --> OP["Open own locker (UI-206)"]
  OP --> CF["Confirm deposit"]
  CF --> REV2["Recipient told"]
  CF --> CO["Courier page: phone, fee outside the app (DF-016)"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-213 · Show the received gift first

| Field | Value |
|---|---|
| Actor | Gift recipient |
| User action | Show the received gift first — User has received a gift |
| Expected system response (Designed) | off-screen or unverified → Gift arrival (Canvas annotation) |
| Observed in build 19 | Not observed: build 19 has no guest entry, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the dashboard *My Gifts* card opens the hub with no tab argument, so it starts on *Sent* ([`onGiftTap` dashboard_screen.dart:170-176](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/dashboard_screen.dart#L170-L176); [`MyGiftsScreen` my_gifts_screen.dart:66-74](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/my_gifts_screen.dart#L66-L74)). After loading, if the incoming summary reports new gifts, a full-screen *A surprise just arrived* page opens; its button marks all gifts read and the hub switches to *Received* ([`_maybeShowIncomingSurprise` my_gifts_screen.dart:137-167](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/my_gifts_screen.dart#L137-L167)). A gift push opens *Received* directly ([`_openGiftHub` notification_navigation.dart:208-213](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L208-L213)). A received gift stays hidden until it is revealed ([`getIncomingDetail` GiftInboxService.kt:143-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L143-L184)). The detail shows the sender's name, the message, the status, the collection code only while the gift is collectable, and a hand-over code when the captain hands it over in person. |
| Source-derived reading | Partly consistent |
| Next state | Received list (UI-178), then the gift detail, *open locker* and confirm collection, which completes the order ([`claimIncomingGift` GiftInboxService.kt:259-311](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L259-L311)). |
| Alternative branches | No new gifts: the hub opens on *Sent*. Gift push: *Received*. Captain hand-over: the detail shows the hand-over code. |
| Error scenarios | Offline: an offline state with retry; other errors are mapped to safe text. Not yet delivered: "Your gift is not in the locker yet." Access window over: collection is blocked and an incident is raised for administrators (NS-14). Three days after delivery, a daily job completes the order and collection is refused as already collected (DF-022-F004). |
| Screens | UI-171, UI-178, UI-205 |
| Rules | DR-197 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E001, DF-020-E015, DF-020-E016 |
| Findings | DF-020-F005 |
| Outstanding questions | — |

### DS-214 · Open send options

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Open send options — Sending a gift |
| Expected system response (Designed) | Sent gifts → Choose gift source (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: the hub's send action asks for the source first, *From your locker* or *From a store*, and opens the gift intro with the matching choice ([`_openSendFlow` my_gifts_screen.dart:349-369](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/my_gifts_screen.dart#L349-L369); [`GiftSendSource` gift_source_selection_sheet.dart:52-75](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_source_selection_sheet.dart#L52-L75)). The hub reloads when the send flow returns. |
| Source-derived reading | Consistent |
| Next state | Gift intro (UI-202) |
| Alternative branches | Dismissing the sheet returns to the hub. |
| Error scenarios | None specific to this step. |
| Screens | UI-175, UI-239 |
| Rules | DR-130 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E001, DF-020-E002 |
| Findings | — |
| Outstanding questions | — |

### DS-215 · Choose an existing item or shop for a gift

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Choose an existing item or shop for a gift — Origin branch |
| Expected system response (Designed) | Choose gift source → Gift recipient by style or number (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: *From your locker* leads to the intro, the recipient lookup and the locker form. *From a store* leads to the intro and lookup, then reloads the cart; an empty cart shows a notice and opens the shop ([`openGiftIntroAndShopFlow` gift_intro_navigation.dart:16-45](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_intro_navigation.dart#L16-L45); [`continueShopGiftWithRecipient` gift_intro_navigation.dart:95-131](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_intro_navigation.dart#L95-L131)). The locker origin needs the sender's own live locker subscription, checked at availability ([`checkGiftDepositChain` GiftLockerService.kt:136-262](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L136-L262)). Both origins deliver only to the recipient's locker. |
| Source-derived reading | Consistent |
| Next state | Gift recipient by style or number (UI-202) |
| Alternative branches | The cart's *Send As Gift* enters the store origin directly (DS-190). Scanning a style from the generic scanner starts a store gift. |
| Error scenarios | Empty cart: notice and the shop. No sender subscription: a buy-a-locker dialog at availability. |
| Screens | UI-239, UI-202 |
| Rules | DR-130 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E002, DF-020-E006 |
| Findings | — |
| Outstanding questions | [Q-006](../QUESTIONS_AND_CONFLICTS.md#q-006): which recipients each origin may serve (DR-130) |

### DS-190 · Choose Send As Gift and identify the recipient

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Choose Send As Gift and identify the recipient — Gift path |
| Expected system response (Designed) | Cart → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: on the cart, *Send As Gift* requires a signed-in user and a non-empty cart, then opens the gift intro for a store gift ([`_GiftCheckoutButton` cart_screen.dart:158-182](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L158-L182)). The intro offers *Scan Recipient's 3lababee QR* (camera or gallery) or *Or find them by phone number* ([`_onFindByPhone` gift_intro_cat_screen.dart:34-47](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_intro_cat_screen.dart#L34-L47)). Scanning a style anywhere in the app also starts a store gift ([`_openGhibliGiftRecipient` qr_scan_handler.dart:97-125](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/qr_scan_handler.dart#L97-L125)). The help (UI-149) is implemented as two FAQ entries in English and Arabic ([`CustomFaqItem` faq_bloc.dart:32-33](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/faq/bloc/faq_bloc.dart#L32-L33); [`faq_18_a` en.json:1135-1138](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1135-L1138)). |
| Source-derived reading | Consistent |
| Next state | Recipient lookup (UI-203), then the gift checkout (UI-237) |
| Alternative branches | Style scan, phone number, or a user ID typed in the phone sheet. |
| Error scenarios | Not signed in: a sign-in message. Empty cart: notice and the shop. |
| Screens | UI-049, UI-149 |
| Rules | DR-184 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E002, DF-020-E003 |
| Findings | — |
| Outstanding questions | — (CF-020 affects UI-149 only; it does not change how the sender starts a gift or identifies the recipient) |

### DS-216 · Enter a mobile number to look up the recipient

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Enter a mobile number to look up the recipient — Phone selected instead of style upload |
| Expected system response (Designed) | Gift recipient by style or number → Gift recipient lookup (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: the phone sheet takes a mobile number with a fixed dial code, or a user ID, and calls the resolve endpoint; a match shows the account's name ([`_search` gift_recipient_phone_sheet.dart:80-113](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_recipient_phone_sheet.dart#L80-L113); [`resolveGiftRecipient` gift_recipient_scan_helpers.dart:30-71](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_recipient_scan_helpers.dart#L30-L71)). The server reads a QR payload as a user ID, or tries the input as a numeric ID, an e-mail or exact name, then phone candidates. It returns the user ID and name with no caller check and no eligibility filter ([`resolveGiftRecipient` GiftLockerController.kt:539-551](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L539-L551); [`resolve` GiftRecipientResolutionService.kt:15-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientResolutionService.kt#L15-L38); [`findUserByIdentifier` GiftRecipientLookup.kt:28-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientLookup.kt#L28-L40)). The lookup does not check lockers; the DR-198 locker rule is applied at availability (DS-219). |
| Source-derived reading | Partly consistent |
| Next state | The origin's form: store gift checkout (UI-237) or locker form (UI-240, UI-241) |
| Alternative branches | Style scan; user ID. |
| Error scenarios | Miss: DS-217. Network or server error: a mapped message inside the sheet. |
| Screens | UI-202, UI-203 |
| Rules | DR-198 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E004, DF-020-E005, DF-020-E006 |
| Findings | DF-020-F001, DF-020-F002 |
| Outstanding questions | [CF-020](../QUESTIONS_AND_CONFLICTS.md#cf-020) (locker mandatory for both origins); [Q-006](../QUESTIONS_AND_CONFLICTS.md#q-006) (recipient eligibility) |

### DS-217 · Show account-not-found outcome

| Field | Value |
|---|---|
| Actor | System |
| User action | Show account-not-found outcome — Lookup misses |
| Expected system response (Designed) | Gift recipient lookup → Gift recipient account not found (Canvas annotation) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: a miss returns HTTP 400 with "No user found for this phone number" or "Recipient not found". The app maps both to "Recipient not found. Please check the number and try again." and shows it inside the sheet; with no message it shows "No 3lababee account uses this number." ([`gift_recipient_not_found` api_error_message.dart:393-396](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L393-L396); [`gift_phone_not_found` en.json:1394-1399](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1394-L1399)). Arabic text exists for both. |
| Source-derived reading | Consistent |
| Next state | The sender corrects the entry or leaves. |
| Alternative branches | None. There is no invitation for a non-user; the pending-gift endpoint has no app caller (DF-020-F010). |
| Error scenarios | A hit and a miss differ, so the response confirms whether an account exists (DF-020-F001). |
| Screens | UI-203, UI-218 |
| Rules | — |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E004, DF-020-E005 |
| Findings | DF-020-F001 |
| Outstanding questions | [Q-006](../QUESTIONS_AND_CONFLICTS.md#q-006): handling of unregistered recipients |

### DS-191 · Choose the gift, delivery time and occasion, then confirm

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Choose the gift, delivery time and occasion, then confirm — Store-to-locker gift |
| Expected system response (Designed) | إرسال هدية (English translation: "Send a gift") • gift help, store-origin gift instructions → select the gift, delivery time and occasion and review. The note has no separate screen for this step. (Canvas annotation) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: the store-gift screen asks for the delivery time (default two hours ahead), the occasion (default birthday), an optional gift message, the recipient's locker when there are several, and the locker size. It shows the order summary with the delivery fee. *Verify* reads gift settings, checks availability and opens the confirm sheet ([`_verifyPrefsAvailabilityThenConfirm` gift_cart_checkout_screen.dart:193-273](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L193-L273)). The message and occasion travel only in the store's instructions ([`_specialInstructions` gift_cart_checkout_screen.dart:165-172](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L165-L172)). FAQ 18 describes this path. |
| Source-derived reading | Consistent |
| Next state | Confirm sheet (DS-220) |
| Alternative branches | Several recipient lockers: a choice is required. |
| Error scenarios | No recipient locker or availability failure: a message. Service unavailable: a blocked state. |
| Screens | UI-149 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E003, DF-020-E007 |
| Findings | DF-020-F003 |
| Outstanding questions | [CF-020](../QUESTIONS_AND_CONFLICTS.md#cf-020) (UI-149 help, locker-only delivery) |

### DS-218 · Choose gift type, preferred time and duration

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Choose gift type, preferred time and duration — Recipient found |
| Expected system response (Designed) | Gift recipient lookup → Gift timing and locker duration (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented for the locker origin: gift type (eight English labels), size (required), date and time (default two hours ahead), duration of 30, 60, 120 or 180 min (default 60), a short note, and sender and recipient lockers ([`_kGiftTypes` gift_send_details_screen.dart:28-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L28-L37); [`_durationMinutes` gift_send_details_screen.dart:1135-1155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L1135-L1155)). The store origin has no gift type and sends a fixed 120-minute window ([`_executeCheckout` gift_cart_checkout_screen.dart:443-482](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L443-L482)). |
| Source-derived reading | Consistent |
| Next state | Availability check (DS-219) or, for a store gift, the confirm sheet (DS-220) |
| Alternative branches | Store origin: no type or duration choice. |
| Error scenarios | Size missing: a field error. |
| Screens | UI-203, UI-241, UI-240 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E007, DF-020-E012 |
| Findings | — |
| Outstanding questions | — |

### DS-220 · Review gift order and inspect confirmation

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Review gift order and inspect confirmation — Store gift |
| Expected system response (Designed) | Gift timing, occasion and message → Confirm gift order sheet (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: the confirm sheet lists recipient, items, total, delivery time, locker name, occasion and message. It shows payment *CliQ / Bank Transfer* with "Payment details will be shown after the vendor approves your order.", a gift-settings note and the return policy, then *Cancel* and *Place Gift Order* ([`_showGiftConfirmSheet` gift_cart_checkout_screen.dart:275-415](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L275-L415)). The settings note uses the sender's own settings, because the server ignores the recipient ID sent in the header ([`getUserGiftPreferences` GiftLockerController.kt:145-165](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L145-L165)). |
| Source-derived reading | Consistent |
| Next state | DS-221 |
| Alternative branches | If the settings read fails, the note is omitted. |
| Error scenarios | None specific to this step. |
| Screens | UI-237, UI-238, UI-169, UI-179, UI-236 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E007, DF-020-E008 |
| Findings | DF-020-F003, DF-020-F006 |
| Outstanding questions | [Q-002](../QUESTIONS_AND_CONFLICTS.md#q-002): method, when money is due, who pays which fee |

### DS-221 · Choose Cancel or Place Gift Order

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Choose Cancel or Place Gift Order — Review complete |
| Expected system response (Designed) | Confirm gift order sheet → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: *Cancel* closes the sheet. *Place Gift Order* sends smart checkout with BANK_TRANSFER, the recipient ID, the chosen locker and a 120-minute window. The server validates the recipient, creates a GIFT order, holds a compartment in the recipient's locker, submits the order to the store (PENDING_VENDOR_REVIEW) and stages a hidden recipient row ([`validateCartGiftRecipient` CheckoutService.kt:741-751](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L741-L751); [`linkOrderAfterGiftCheckout` CheckoutService.kt:315-321](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L315-L321)). Cash and home delivery are refused for gifts ([`CASH_ON_DELIVERY` CheckoutService.kt:630-652](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L630-L652)). The store's busy or closed state is not checked for gifts ([`requireVendorAcceptsDeliveryOrders` CheckoutService.kt:886-903](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L886-L903)). |
| Source-derived reading | Consistent |
| Next state | Order-confirmed screen; store review (DF-009) |
| Alternative branches | Cancel: back to the form. |
| Error scenarios | No locker, recipient refused, or a location the store does not serve: a server message. A failure to link the recipient row is only logged (NS-18). |
| Screens | UI-238 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E007, DF-020-E009 |
| Findings | DF-020-F009 |
| Outstanding questions | — |

### DS-192 · Pay after the store approves and wait for preparation

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Pay after the store approves and wait for preparation — Store-to-locker gift |
| Expected system response (Designed) | إرسال هدية (English translation: "Send a gift") • gift help, store-origin instructions → pay after approval and await preparation. Vendor review occurs off-screen. (Canvas annotation) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: when the store accepts a transfer-gated gift, the recipient is not told ([`notifyRecipientAfterVendorApprovalIfNeeded` OrderWorkflowService.kt:168-173](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L168-L173)). The sender's gift detail shows a payment card that opens the order payment screen of DF-008 ([`GiftPaymentCard` gift_outgoing_order_detail_screen.dart:269-288](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_outgoing_order_detail_screen.dart#L269-L288)). When the store confirms the receipt, the recipient's row is revealed and pushed ([`confirm` OrderPaymentGateService.kt:167-190](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L167-L190); [`notifyRecipientAfterVendorApprovalIfNeeded` GiftInboxService.kt:658-677](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L658-L677)). The store's captain then delivers to the recipient's locker (DF-012). |
| Source-derived reading | Consistent |
| Next state | Preparation and captain delivery (DF-012) |
| Alternative branches | The store asks for a new receipt (DF-008-F001 applies). |
| Error scenarios | Store timeout or payment expiry (DF-007-F004): the recipient is never told. |
| Screens | UI-149 |
| Rules | DR-185 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E003, DF-020-E009, DF-020-E010 |
| Findings | DF-020-F005 |
| Outstanding questions | [Q-002](../QUESTIONS_AND_CONFLICTS.md#q-002); [CF-020](../QUESTIONS_AND_CONFLICTS.md#cf-020) |

### DS-193 · Choose parcel size and recipient locker

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Choose parcel size and recipient locker — Locker-to-locker gift |
| Expected system response (Designed) | إرسال هدية (English translation: "Send a gift") • gift help, locker-origin instructions → sender selects size and recipient locker. No form transition is anchored by the note. (Canvas annotation) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: the locker form requires a size, a sender locker when the sender has several, and a recipient locker when the recipient has several ([`_runAvailabilityCheck` gift_send_details_screen.dart:219-312](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L219-L312)). Recipient lockers are shown by name only ([`_recipientLockerSection` gift_send_details_screen.dart:618-634](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L618-L634)), although the server response carries their addresses (DF-020-F002). FAQ 19 describes this path. |
| Source-derived reading | Consistent |
| Next state | Availability check (DS-219) |
| Alternative branches | A single locker is shown as a fact, not a picker. |
| Error scenarios | Missing choices: field errors. |
| Screens | UI-149 |
| Rules | DR-186 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E003, DF-020-E006, DF-020-E012 |
| Findings | DF-020-F002 |
| Outstanding questions | [CF-020](../QUESTIONS_AND_CONFLICTS.md#cf-020); [Q-006](../QUESTIONS_AND_CONFLICTS.md#q-006) |

### DS-219 · Check locker availability

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Check locker availability — Locker-to-locker gift |
| Expected system response (Designed) | Gift timing and locker duration → Gift locker availability results (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: *Check availability* calls deposit availability, which checks the recipient leg (eligibility, settings, locations, a receive probe) and the sender leg (subscription, a send probe) ([`checkGiftDepositChainAvailability` GiftLockerController.kt:101-134](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L101-L134); [`checkGiftLockerAvailability` GiftLockerService.kt:59-130](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L59-L130)). A summary card ticks or crosses each leg. A sender without a subscription gets a buy-a-locker dialog ([`_showSubscriptionRequiredDialog` gift_send_details_screen.dart:314-343](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L314-L343)). A recipient with no live subscription gets "Recipient has no accessible lockers", shown as the server sends it. |
| Source-derived reading | Consistent |
| Next state | *Continue* creates the gift (DS-194). |
| Alternative branches | Change the time, size or locker and check again. |
| Error scenarios | Service unavailable: a blocked state. Sender subscription missing: the dialog. |
| Screens | UI-241, UI-242 |
| Rules | DR-186 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E006, DF-020-E012 |
| Findings | DF-020-F002 |
| Outstanding questions | [Q-006](../QUESTIONS_AND_CONFLICTS.md#q-006): outcome and fallback when no recipient locker is available |

### DS-194 · Choose timing, place the gift and enter the carrier number

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Choose timing, place the gift and enter the carrier number — Locker-to-locker gift |
| Expected system response (Designed) | إرسال هدية (English translation: "Send a gift") • gift help, locker-origin instructions → deposit gift and enter carrier phone. Door closure and carrier notification are off-screen. (Canvas annotation) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). |
| Source-derived behaviour (Implemented) | Implemented: *Continue* creates the gift with an idempotency key; the server holds a compartment in each locker and stages the recipient's row ([`_createGiftAndOpenDeposit` gift_send_details_screen.dart:347-430](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L347-L430); [`create` PersonalGiftService.kt:90-251](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L90-L251)). The deposit screens open the sender's compartment, confirm the deposit with no request body, show a celebration, then ask for the carrier's phone with an acknowledgement that the fee is agreed outside 3lababee ([`_confirmDeposit` gift_deposit_flow_screen.dart:104-126](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_deposit_flow_screen.dart#L104-L126); [`_invite` dispatch_courier_sender_card.dart:155-185](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_sender_card.dart#L155-L185)). The server confirms without a photo or a named courier and reveals the gift to the recipient ([`confirmDeposit` PersonalGiftService.kt:291-331](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L291-L331)). |
| Source-derived reading | Partly consistent |
| Next state | The courier accepts and relays the gift (DF-016); the recipient collects it. |
| Alternative branches | The courier can be invited later from the gift detail. |
| Error scenarios | Open fails: a message, and the page stays. Confirm before open: refused. Creation fails: a message. |
| Screens | UI-149 |
| Rules | DR-186 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E003, DF-020-E013, DF-020-E014 |
| Findings | DF-020-F007, DF-020-F008 |
| Outstanding questions | [CF-020](../QUESTIONS_AND_CONFLICTS.md#cf-020) |

### DS-222 · Place gift inside locker

| Field | Value |
|---|---|
| Actor | Gift sender |
| User action | Place gift inside locker — Locker open |
| Expected system response (Designed) | Gift deposit instruction → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: runtime stopped at sign-in (RTB-E014). Lockers were not operated. |
| Source-derived behaviour (Implemented) | Implemented: the first deposit page calls open-sender-locker, which opens the sender's compartment through the locker client on the sender-deposit leg ([`_onPrimaryOpenLocker` gift_deposit_flow_screen.dart:62-102](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_deposit_flow_screen.dart#L62-L102); [`openSenderLocker` PersonalGiftService.kt:253-289](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L253-L289)). The next page asks the sender to confirm that the gift is inside. Door closure is not read. |
| Source-derived reading | Consistent |
| Next state | Confirm deposit (DS-194) |
| Alternative branches | Closing returns home; the deposit can be resumed from the gift detail. |
| Error scenarios | Hardware or access refusal: a message. |
| Screens | UI-206 |
| Rules | DR-186 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-020-E013, DF-020-E014 |
| Findings | DF-020-F008 |
| Outstanding questions | — |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-213 | UI-171 | Sites 437:1418 | Gift arrival: Screen | Approve | Unverified | Partially Collected | DF-020-E001 | In the source, *A surprise just arrived* with *Get My Gift*, shown once per session when new gifts exist. Its copy says the gift has arrived before it is in the locker (F005). Not observed in build 19. |
| DS-213 | UI-178 | Sites 491:1502 | Received gifts: Screen | Approve | Unverified | Partially Collected | DF-020-E001, DF-020-E015 | In the source, the *Received* tab lists revealed gifts with the sender's name and state. It comes first after the surprise page or from a push. |
| DS-213 | UI-205 | Sites 2352:1261 | Received gifts alternate: State / layout variant | Approve | Unverified | Partially Collected | DF-020-E001, DF-020-E015 | In the source, the gift detail shows status, message, the collection code when collectable, and a hand-over code when relevant. The visual variant is unverified (Figma unavailable). |
| DS-214 | UI-175 | Sites 458:1389 | Sent gifts: Screen | Approve | Unverified | Partially Collected | DF-020-E001 | In the source, the *Sent* tab with the send action; the default tab from the dashboard. |
| DS-214 | UI-239 | Sites 2352:1072 | Choose gift source: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E002 | Two source cards in the source: *From your locker*, *From a store*. |
| DS-215 | UI-239 | Sites 2352:1072 | Choose gift source: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E002 | The choice routes to the locker form or the store checkout. |
| DS-215 | UI-202 | Sites 2344:1094 | Gift recipient by style or number: Screen | Approve | Unverified | Partially Collected | DF-020-E002, DF-020-E004 | The intro offers a style scan or a phone lookup for both origins. |
| DS-190 | UI-049 | Design 4446:306 | "Cart": items, Sub-total, VAT, Shipping fee, Total. Go To Checkout / Send As Gift: Primary screen | Approve | Unverified | Partially Collected | DF-020-E002 | *Send As Gift* sits next to *Go To Checkout*; it needs sign-in and a non-empty cart. |
| DS-190 | UI-149 | Design 5305:1099 | "إرسال هدية" (send a gift), Arabic only: Help content | Notes only | Unverified | Partially Collected | DF-020-E003 | Implemented as FAQ entries 18 and 19 in English and Arabic, not as a dedicated help screen. Locker-only delivery is open under CF-020. |
| DS-216 | UI-202 | Sites 2344:1094 | Gift recipient by style or number: Screen | Approve | Unverified | Partially Collected | DF-020-E004 | The phone path is a peer of the style scan. |
| DS-216 | UI-203 | Sites 2346:1104 | Gift recipient lookup: Screen | Notes only | Unverified | Partially Collected | DF-020-E004, DF-020-E005 | Phone sheet with a fixed dial code and a user-ID field; a match shows the name. The locker requirement is open under CF-020. |
| DS-217 | UI-203 | Sites 2346:1104 | Gift recipient lookup: Screen | Notes only | Unverified | Partially Collected | DF-020-E004 | The miss text appears inside the sheet. Q-006 open for unregistered recipients. |
| DS-217 | UI-218 | Sites 2346:1215 | Gift recipient account not found: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-020-E004 | Implemented as a message in the sheet, not as a separate state. Q-006 open. |
| DS-191 | UI-149 | Design 5305:1099 | "إرسال هدية" (send a gift), Arabic only: Help content | Notes only | Unverified | Partially Collected | DF-020-E003 | FAQ 18 matches the store path. CF-020 open. |
| DS-218 | UI-203 | Sites 2346:1104 | Gift recipient lookup: Screen | Notes only | Unverified | Partially Collected | DF-020-E004 | After a match the flow continues to the origin's form. CF-020 open. |
| DS-218 | UI-241 | Sites 2352:1389 | Gift timing and locker duration: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E012 | Date, time and duration (30 to 180 minutes); the unit label "min" is not translated. |
| DS-218 | UI-240 | Sites 2352:1386 | Gift type and availability: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E012 | Gift type and size; the type labels are English in both languages. |
| DS-220 | UI-237 | Sites 2350:1041 | Gift timing, occasion and message: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E007 | Delivery time, occasion and *Gift message (optional)*; the message reaches only the store (F003). |
| DS-220 | UI-238 | Sites 2350:1047 | Confirm gift order sheet: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-020-E007 | The payment row depends on Q-002. The settings note uses the sender's own settings (F006). |
| DS-220 | UI-169 | Sites 433:757 | Gift checkout summary: Review screen | Notes only | Unverified | Partially Collected | DF-020-E007 | Summary with items, delivery fee and total. Who pays which fee is open under Q-002. |
| DS-220 | UI-179 | Sites 496:907 | Gift checkout summary variant: Review screen | Notes only | Unverified | Partially Collected | DF-020-E007 | Variant of the same summary in the source. Q-002 open. |
| DS-220 | UI-236 | Sites 2350:1038 | Gift order summary with locker size: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E007 | Locker size selection with a product size hint. |
| DS-221 | UI-238 | Sites 2350:1047 | Confirm gift order sheet: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E007 | *Cancel* and *Place Gift Order* are present. |
| DS-192 | UI-149 | Design 5305:1099 | "إرسال هدية" (send a gift), Arabic only: Help content | Notes only | Unverified | Partially Collected | DF-020-E003 | FAQ 18 states payment after store approval. Q-002 and CF-020 open. |
| DS-193 | UI-149 | Design 5305:1099 | "إرسال هدية" (send a gift), Arabic only: Help content | Notes only | Unverified | Partially Collected | DF-020-E003 | FAQ 19 states size, recipient locker and time. FAQ 19 puts the lookup before the origin choice; from My Gifts the app asks for the origin first. CF-020 open. |
| DS-219 | UI-241 | Sites 2352:1389 | Gift timing and locker duration: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E012 | The time and duration feed the availability request; changing either clears the last result. |
| DS-219 | UI-242 | Sites 2352:1392 | Gift locker availability results: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-020-E006, DF-020-E012 | A tick or cross per leg; server reasons appear in English. The no-locker outcome is open under Q-006. |
| DS-194 | UI-149 | Design 5305:1099 | "إرسال هدية" (send a gift), Arabic only: Help content | Notes only | Unverified | Partially Collected | DF-020-E003 | FAQ 19: place the gift and enter the carrier's phone. CF-020 open. |
| DS-222 | UI-206 | Sites 2397:1076 | Gift deposit instruction: Screen | Approve | Unverified | Partially Collected | DF-020-E014 | Open-locker page, then a confirm page; no door-closure check. |
| — | UI-172 | Sites 439:1817 | Creating a 3lababee style: Screen | Approve | Unverified | Partially Collected | DF-020-E002 | Style creation exists (*View my style*); a style QR identifies the user for gift lookup. Its link from this flow is unverified in the handoff. |
| — | UI-204 | Sites 2352:1074 | Sent gifts with send options: State / layout variant | Approve | Unverified | Partially Collected | DF-020-E001 | Matches the hub's send action and source sheet. |
| — | UI-243 | Sites 2359:1417 | Scan recipient or enter manually: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E004 | Scan source choice in the source: camera, gallery or phone. |
| — | UI-250 | Sites 2872:928 | Gift description field variant: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-020-E007, DF-020-E012 | Store gift: *Gift message (optional)*. Locker gift: *Short note (optional)*. |

### Screen observations

No screenshots exist for this flow, so there are no OBS entries. Runtime stopped at the sign-in screen (RTB-E014, access boundary only).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-130 · Gift help offers a store-to-recipient-locker path or sender-locker-to-recipient-locker path.

| Field | Value |
|---|---|
| Requirement | Gift help offers a store-to-recipient-locker path or sender-locker-to-recipient-locker path. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Gift sender; when Sender chooses the origin of a gift |
| Enforced at | The hub's source sheet and the intro choice (app); two server paths: smart checkout with a recipient, and personal-gift creation. |
| Implementation behaviour | Implemented: both origins exist, and both deliver only to the recipient's locker ([`GiftSendSource` gift_source_selection_sheet.dart:52-75](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_source_selection_sheet.dart#L52-L75); DF-020-E009, DF-020-E013). |
| User-facing behaviour | Implemented: *From your locker* and *From a store* cards; the cart offers the store origin only. FAQ 18 and 19 describe both paths. |
| Exceptions | A style scan from the generic scanner always starts a store gift. |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-020-E002, DF-020-E003 |
| Rationale | The two paths match the help. Which recipients each origin may serve, and any fallback, is open under Q-006, and the address route under CF-020. |
| Findings | — |

### DR-184 · Recipient lookup uses 3lababee Style or phone number.

| Field | Value |
|---|---|
| Requirement | Recipient lookup uses 3lababee Style or phone number. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Gift sender; when Gift sender looks up a recipient |
| Enforced at | Gift intro and phone sheet (app); resolve endpoint (server). |
| Implementation behaviour | Implemented: style QR from the camera or gallery, or a phone number. The sheet also accepts a user ID, and the server also resolves an e-mail or exact name ([`findUserByIdentifier` GiftRecipientLookup.kt:28-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientLookup.kt#L28-L40)). |
| User-facing behaviour | *Scan Recipient's 3lababee QR*; *Or find them by phone number*. |
| Exceptions | The user-ID field, and the server's extra identifiers (F001). |
| Consistency | Partly consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-020-E002, DF-020-E004, DF-020-E005 |
| Rationale | Style or phone is a clear lookup that does not ask the sender for internal identifiers. The extra identifiers are an implementation defect, not a design issue. |
| Findings | DF-020-F001 |

### DR-185 · The store path describes approval before payment, confirmation and delivery to the recipient locker.

| Field | Value |
|---|---|
| Requirement | The store path describes approval before payment, confirmation and delivery to the recipient locker. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Gift sender and vendor; when Store-to-locker gift |
| Enforced at | Order workflow (accept stays silent to the recipient for a gated gift), payment gate confirmation, the sender's gift-detail payment card. |
| Implementation behaviour | Implemented: the store accepts, the sender pays by transfer, the store confirms the receipt, the recipient is told, and the captain delivers (DF-020-E010). |
| User-facing behaviour | "Payment details will be shown after the vendor approves your order." on the confirm sheet, then the payment card on the gift detail. |
| Exceptions | The store's availability is not checked at placement (F009). |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-020-E009, DF-020-E010 |
| Rationale | The built sequence matches the rule. Methods, the due time and what makes the gift paid are open under Q-002. |
| Findings | DF-020-F005, DF-020-F009 |

### DR-186 · For a locker-origin gift the sender chooses size, recipient locker and time, deposits the item and supplies carrier phone. A choice is required when multiple recipient lockers are available.

| Field | Value |
|---|---|
| Requirement | For a locker-origin gift the sender chooses size, recipient locker and time, deposits the item and supplies carrier phone. A choice is required when multiple recipient lockers are available. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Gift sender; when Locker-to-locker gift |
| Enforced at | Locker form validation (app); creation re-checks size fit and location (server); the courier invite needs a phone and the fee acknowledgement. |
| Implementation behaviour | Implemented: size required; recipient locker required when several; time and duration chosen; deposit, then the carrier's phone. |
| User-facing behaviour | Field errors for a missing size or locker; the courier page after the celebration. |
| Exceptions | Deposit confirmation does not require the carrier's phone (F008). |
| Consistency | Partly consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-020-E012, DF-020-E013, DF-020-E014 |
| Rationale | The sequence is complete, and the multi-locker choice is explicit. |
| Findings | DF-020-F008 |

### DR-197 · The canvas note asks for the received-gift page to appear first.

| Field | Value |
|---|---|
| Requirement | The canvas note asks for the received-gift page to appear first. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Gift recipient; when User has received a gift |
| Enforced at | My Gifts hub. |
| Implementation behaviour | Implemented: *Received* comes first after the surprise page when new gifts exist, or from a gift push; otherwise the hub opens on *Sent* (DF-020-E001). |
| User-facing behaviour | Surprise page, then the *Received* tab. |
| Exceptions | Dashboard entry with no new gift opens *Sent*. |
| Consistency | Partly consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-020-E001 |
| Rationale | Showing a new gift first fits the arrival moment. Whether *Received* should also come first while a gift waits to be collected is a minor clarification (DF-020-R03). |
| Findings | — |

### DR-198 · Gift lookup says delivery is available only to users with an active locker.

| Field | Value |
|---|---|
| Requirement | Gift lookup says delivery is available only to users with an active locker. |
| Supporting evidence | Handoff: Explicit design text · Business policy · operational · Approval pending; actor Gift sender; when Sender looks up a recipient by mobile number |
| Enforced at | Availability for both origins, not the lookup. Checkout and creation re-check the recipient's locker. |
| Implementation behaviour | Implemented: recipient locations are live subscriptions within their term ([`getUserAccessibleLocations` LockerService.kt:1092-1109](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L1092-L1109)). None gives "Recipient has no accessible lockers". |
| User-facing behaviour | The server's English reason in the availability card or a notice; the lookup itself says nothing about lockers. |
| Exceptions | The server response also suggests a "direct delivery" option that does not exist; the app does not show it. |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-020-E005, DF-020-E006 |
| Rationale | Whether any gift may reach a recipient without an active locker is open under CF-020 and Q-006. |
| Findings | DF-020-F002 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Gifts give customers a reason to own a locker and to buy from stores. Implemented: a store gift is a locker shop order; the sender pays the goods and the delivery fee by transfer after the store accepts. A locker gift earns nothing in the app, and the courier fee is agreed outside it (DF-016). Trust is at risk from the lookup and address disclosures and from consent gaps. | DF-020-E005, DF-020-E006, DF-020-E009, DF-020-E010, DF-020-E014 | DF-020-F001, DF-020-F002, DF-020-F007, DF-020-F010; DF-020-R05 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Both origins are coherent with the DF-007 and DF-008 payment gate and the DF-015 and DF-016 relay. Gaps: no recipient decline; no end state for an uncollected gift (the DF-022-F004 job blocks collection after three days); the store-gift message is not delivered. Q-006, Q-002 and CF-020 are open. | DF-020-E003, DF-020-E010, DF-020-E015, DF-020-E016 | DF-020-F003, DF-020-F005; DF-020-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The sequence is clear and required choices are flagged on the field. Friction: gift types and the minutes label are untranslated English; server reasons appear raw in English; the surprise copy promises arrival; the confirm sheet states the sender's settings as the recipient's; the deposit celebration says "We'll move it" before the sender has named a courier. | DF-020-E001, DF-020-E007, DF-020-E012, DF-020-E014 | DF-020-F004, DF-020-F005, DF-020-F006, DF-020-F008; DF-020-R03 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Identity comes from the token. Creation is idempotent, holds are released on failure, and claim eligibility is re-checked before each mutation. Defects: the lookup and availability over-disclose; creation skips consent; the deposit lacks the dispatch checks; the store-gift exemption from store availability rests on a wrong premise. Gift screens call the API directly with setState, outside the app's use-case and Bloc layers, except the checkout call. | DF-020-E005, DF-020-E006, DF-020-E009, DF-020-E013 | DF-020-F001, DF-020-F002, DF-020-F007, DF-020-F008, DF-020-F009 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Admin APIs exist for gifts, timelines, allowed actions, incidents, configuration and resending the recipient notice. Reconciliation raises incidents for overdue store confirmation, invalid recipient legs and uncollected gifts. No CMS page uses any of them (SYS-F004). | DF-020-E016, DF-020-E018 | SYS-F004; DF-020-R04 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | A consent and privacy model for gifts: a minimal lookup answer, recipient lockers by name only, the recipient's setting enforced on every path, and a per-gift decline. | DF-020-E005, DF-020-E006, DF-020-E013, DF-020-E017 | DF-020-R01 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry; the dashboard *My Gifts* card leads to sign-in (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-020). No DF-020 screen was reached. |
| Entry point | DS-213 and DS-214: dashboard *My Gifts* card, or a gift push. DS-190: cart *Send As Gift*, or scanning a style. DS-215 to DS-222: from the hub's send action. |
| Evidence still needed | An approved non-production backend. Two fictional customers, each with an active locker subscription, and a test locker that is simulated, not live. A fictional store with an approved shop for the store gift. A fictional courier number. English and Arabic. No orders, payments, OTPs or locker operations against live services. |

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-213 | Figma | Unverified: Figma unavailable (D06); nodes Sites 437:1418, 491:1502 and 2352:1261 kept | — | — | — | — |
| DS-213 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-213 | Flutter | [`onGiftTap` dashboard_screen.dart:170-176](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/dashboard/dashboard_screen.dart#L170-L176) | `onGiftTap` | 170-176 | The My Gifts card opens the hub with no tab argument | DF-020-E001 |
| DS-213 | Flutter | [`MyGiftsScreen` my_gifts_screen.dart:66-74](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/my_gifts_screen.dart#L66-L74) | `MyGiftsScreen` | 66-74 | The default tab is *Sent* | DF-020-E001 |
| DS-213 | Flutter | [`_maybeShowIncomingSurprise` my_gifts_screen.dart:137-167](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/my_gifts_screen.dart#L137-L167) | `_maybeShowIncomingSurprise` | 137-167 | Surprise page for new gifts, then *Received* | DF-020-E001 |
| DS-213 | Flutter | [`_openGiftHub` notification_navigation.dart:208-213](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L208-L213) | `_openGiftHub` | 208-213 | A gift push opens *Received* | DF-020-E001 |
| DS-213 | Backend | [`getIncomingDetail` GiftInboxService.kt:143-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L143-L184) | `getIncomingDetail` | 143-184 | Hidden until revealed; the code only while collectable | DF-020-E015 |
| DS-213 | Backend | [`openIncomingGiftLocker` GiftInboxService.kt:190-256](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L190-L256) | `openIncomingGiftLocker` | 190-256 | The recipient's door opens on the collection leg | DF-020-E015 |
| DS-213 | Backend | [`claimIncomingGift` GiftInboxService.kt:259-311](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L259-L311) | `claimIncomingGift` | 259-311 | DELIVERED to COMPLETED; the hold is settled | DF-020-E015 |
| DS-213 | Backend | [`evaluate` GiftRecipientClaimEligibilityService.kt:106-145](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientClaimEligibilityService.kt#L106-L145) | `evaluate` | 106-145 | Gates: not delivered, already collected, cancelled | DF-020-E015 |
| DS-213 | Backend | [`evaluate` LockerReservationAccessWindowPolicy.kt:35-49](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerReservationAccessWindowPolicy.kt#L35-L49) | `evaluate` | 35-49 | Deadline: reservation end plus a configured grace | DF-020-E015 |
| DS-213 | Backend | [`autoCompleteOldDeliveredOrders` OrderScheduler.kt:171-190](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduler.kt#L171-L190) | `autoCompleteOldDeliveredOrders` | 171-190 | Delivered orders of every type are completed after three days (DF-022-F004) | DF-020-E016 |
| DS-213 | Backend | [`reconcile` GiftScheduledJobs.kt:50-113](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/admin/service/GiftScheduledJobs.kt#L50-L113) | `reconcile` | 50-113 | Incident for an uncollected gift | DF-020-E016 |
| DS-213 | Device | Locker door opening through the locker client; not exercised (lockers are never operated) | — | — | Unverified | — |
| DS-214 | Figma | Unverified: Figma unavailable (D06); nodes Sites 458:1389 and 2352:1072 kept | — | — | — | — |
| DS-214 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-214 | Flutter | [`_openSendFlow` my_gifts_screen.dart:349-369](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/my_gifts_screen.dart#L349-L369) | `_openSendFlow` | 349-369 | The send action asks for the source | DF-020-E001 |
| DS-214 | Flutter | [`GiftSendSource` gift_source_selection_sheet.dart:52-75](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_source_selection_sheet.dart#L52-L75) | `GiftSendSource` | 52-75 | Two source cards | DF-020-E002 |
| DS-215 | Figma | Unverified: Figma unavailable (D06); nodes Sites 2352:1072 and 2344:1094 kept | — | — | — | — |
| DS-215 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-215 | Flutter | [`openGiftIntroAndShopFlow` gift_intro_navigation.dart:16-45](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_intro_navigation.dart#L16-L45) | `openGiftIntroAndShopFlow` | 16-45 | Intro, then the deposit or shop branch | DF-020-E002 |
| DS-215 | Flutter | [`continueShopGiftWithRecipient` gift_intro_navigation.dart:95-131](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_intro_navigation.dart#L95-L131) | `continueShopGiftWithRecipient` | 95-131 | Cart reload; an empty cart opens the shop | DF-020-E002 |
| DS-215 | Backend | [`checkGiftDepositChain` GiftLockerService.kt:136-262](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L136-L262) | `checkGiftDepositChain` | 136-262 | The locker origin needs the sender's subscription | DF-020-E006 |
| DS-190 | Figma | Unverified: Figma unavailable (D06); nodes Design 4446:306 and 5305:1099 kept | — | — | — | — |
| DS-190 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-190 | Flutter | [`_GiftCheckoutButton` cart_screen.dart:158-182](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L158-L182) | `_GiftCheckoutButton` | 158-182 | *Send As Gift* needs sign-in and a non-empty cart | DF-020-E002 |
| DS-190 | Flutter | [`_onFindByPhone` gift_intro_cat_screen.dart:34-47](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_intro_cat_screen.dart#L34-L47) | `_onFindByPhone` | 34-47 | Style scan or phone lookup | DF-020-E002 |
| DS-190 | Flutter | [`_openGhibliGiftRecipient` qr_scan_handler.dart:97-125](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/qr_scan_handler.dart#L97-L125) | `_openGhibliGiftRecipient` | 97-125 | Scanning a style starts a store gift | DF-020-E002 |
| DS-190 | Flutter | [`CustomFaqItem` faq_bloc.dart:32-33](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/faq/bloc/faq_bloc.dart#L32-L33) | `CustomFaqItem` | 32-33 | Gift help as FAQ entries 18 and 19 | DF-020-E003 |
| DS-190 | Flutter | [`faq_18_a` en.json:1135-1138](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1135-L1138) | `faq_18_a` | 1135-1138 | Store and locker gift help text | DF-020-E003 |
| DS-216 | Figma | Unverified: Figma unavailable (D06); nodes Sites 2344:1094 and 2346:1104 kept | — | — | — | — |
| DS-216 | APK | Not observed at runtime (RTB-E014). Binary inspection only: the resolve path is present in build 19 | — | — | Corroborates the client path | DF-020-E019 |
| DS-216 | Flutter | [`_search` gift_recipient_phone_sheet.dart:80-113](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_recipient_phone_sheet.dart#L80-L113) | `_search` | 80-113 | Phone or user ID; errors shown inside the sheet | DF-020-E004 |
| DS-216 | Flutter | [`resolveGiftRecipient` gift_recipient_scan_helpers.dart:30-71](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_recipient_scan_helpers.dart#L30-L71) | `resolveGiftRecipient` | 30-71 | Builds the result from the user ID and name | DF-020-E004 |
| DS-216 | API | [`giftResolveRecipient` alababee_api.dart:1301-1302](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1301-L1302) | `giftResolveRecipient` | 1301-1302 | POST resolve | DF-020-E004 |
| DS-216 | Backend | [`resolveGiftRecipient` GiftLockerController.kt:539-551](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L539-L551) | `resolveGiftRecipient` | 539-551 | No caller parameter | DF-020-E005 |
| DS-216 | Backend | [`resolve` GiftRecipientResolutionService.kt:15-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientResolutionService.kt#L15-L38) | `resolve` | 15-38 | Returns user ID and name; no eligibility filter | DF-020-E005 |
| DS-216 | Backend | [`findUserByIdentifier` GiftRecipientLookup.kt:28-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientLookup.kt#L28-L40) | `findUserByIdentifier` | 28-40 | ID, then e-mail or name, then phone | DF-020-E005 |
| DS-216 | Persistence | [`findByEmailOrName` UserRepository.kt:87-88](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/repo/UserRepository.kt#L87-L88) | `findByEmailOrName` | 87-88 | Exact e-mail or name match | DF-020-E005 |
| DS-216 | Persistence | [`findByPhoneNumber` UserRepository.kt:1023-1031](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/repo/UserRepository.kt#L1023-L1031) | `findByPhoneNumber` | 1023-1031 | Phone match with no active filter | DF-020-E005 |
| DS-217 | Figma | Unverified: Figma unavailable (D06); nodes Sites 2346:1104 and 2346:1215 kept | — | — | — | — |
| DS-217 | APK | Not observed at runtime (RTB-E014). Binary inspection only: both miss strings bundled in build 19 | — | — | Corroborates the copy | DF-020-E019 |
| DS-217 | Flutter | [`gift_recipient_not_found` api_error_message.dart:393-396](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L393-L396) | `gift_recipient_not_found` | 393-396 | Server miss texts mapped to a localized message | DF-020-E004 |
| DS-217 | Flutter | [`gift_phone_not_found` en.json:1394-1399](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1394-L1399) | `gift_phone_not_found` | 1394-1399 | Phone sheet copy | DF-020-E004 |
| DS-217 | Backend | [`resolve` GiftRecipientResolutionService.kt:15-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientResolutionService.kt#L15-L38) | `resolve` | 15-38 | Distinct miss messages | DF-020-E005 |
| DS-191 | Figma | Unverified: Figma unavailable (D06); node Design 5305:1099 kept | — | — | — | — |
| DS-191 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-191 | Flutter | [`_verifyPrefsAvailabilityThenConfirm` gift_cart_checkout_screen.dart:193-273](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L193-L273) | `_verifyPrefsAvailabilityThenConfirm` | 193-273 | Locker choice required; settings and availability before the sheet | DF-020-E007 |
| DS-191 | Flutter | [`_specialInstructions` gift_cart_checkout_screen.dart:165-172](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L165-L172) | `_specialInstructions` | 165-172 | Message and occasion go to the store's instructions | DF-020-E007 |
| DS-191 | Flutter | [`faq_18_a` en.json:1135-1138](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1135-L1138) | `faq_18_a` | 1135-1138 | Store path help | DF-020-E003 |
| DS-218 | Figma | Unverified: Figma unavailable (D06); nodes Sites 2346:1104, 2352:1389 and 2352:1386 kept | — | — | — | — |
| DS-218 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-218 | Flutter | [`_kGiftTypes` gift_send_details_screen.dart:28-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L28-L37) | `_kGiftTypes` | 28-37 | Eight gift types, shown as English labels | DF-020-E012 |
| DS-218 | Flutter | [`_durationMinutes` gift_send_details_screen.dart:1135-1155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L1135-L1155) | `_durationMinutes` | 1135-1155 | Duration 30 to 180 minutes | DF-020-E012 |
| DS-218 | Flutter | [`_executeCheckout` gift_cart_checkout_screen.dart:443-482](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L443-L482) | `_executeCheckout` | 443-482 | Store gift fixed at 120 minutes | DF-020-E007 |
| DS-220 | Figma | Unverified: Figma unavailable (D06); nodes Sites 2350:1041, 2350:1047, 433:757, 496:907 and 2350:1038 kept | — | — | — | — |
| DS-220 | APK | Not observed at runtime (RTB-E014). Binary inspection only: the settings statement and the X-User-Id header name are in build 19 | — | — | Corroborates F006 | DF-020-E019 |
| DS-220 | Flutter | [`_showGiftConfirmSheet` gift_cart_checkout_screen.dart:275-415](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L275-L415) | `_showGiftConfirmSheet` | 275-415 | Rows, payment note, Cancel and Place Gift Order | DF-020-E007 |
| DS-220 | Flutter | [`gift_cart_prefs_receive_ok` en.json:1269-1270](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1269-L1270) | `gift_cart_prefs_receive_ok` | 1269-1270 | "Recipient settings allow receiving this gift at a locker." | DF-020-E007 |
| DS-220 | API | [`getGiftPreferences` alababee_api.dart:1356-1360](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1356-L1360) | `getGiftPreferences` | 1356-1360 | Identity sent in X-User-Id | DF-020-E008 |
| DS-220 | Backend | [`getUserGiftPreferences` GiftLockerController.kt:145-165](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L145-L165) | `getUserGiftPreferences` | 145-165 | Returns the caller's own settings | DF-020-E008 |
| DS-220 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | User taken from the token | DF-020-E008 |
| DS-221 | Figma | Unverified: Figma unavailable (D06); node Sites 2350:1047 kept | — | — | — | — |
| DS-221 | APK | Not observed at runtime (RTB-E014). Binary inspection only: *Place Gift Order* and BANK_TRANSFER present in build 19 | — | — | Corroborates the client | DF-020-E019 |
| DS-221 | Flutter | [`_executeCheckout` gift_cart_checkout_screen.dart:443-482](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L443-L482) | `_executeCheckout` | 443-482 | BANK_TRANSFER, recipient ID, 120 minutes | DF-020-E007 |
| DS-221 | Backend | [`validateCartGiftRecipient` CheckoutService.kt:741-751](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L741-L751) | `validateCartGiftRecipient` | 741-751 | Recipient checks at checkout | DF-020-E009 |
| DS-221 | Backend | [`lockerAccessCode` CheckoutService.kt:290-295](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L290-L295) | `lockerAccessCode` | 290-295 | The recipient's collection code is stored on the sender's order | DF-020-E009 |
| DS-221 | Backend | [`linkOrderAfterGiftCheckout` CheckoutService.kt:315-321](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L315-L321) | `linkOrderAfterGiftCheckout` | 315-321 | Recipient row staged; failure only logged | DF-020-E009 |
| DS-221 | Backend | [`CASH_ON_DELIVERY` CheckoutService.kt:630-652](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L630-L652) | `CASH_ON_DELIVERY` | 630-652 | No cash for lockers or gifts; no home delivery for gifts | DF-020-E009 |
| DS-221 | Backend | [`requireVendorAcceptsDeliveryOrders` CheckoutService.kt:886-903](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L886-L903) | `requireVendorAcceptsDeliveryOrders` | 886-903 | Gifts exempt from the store availability check | DF-020-E009 |
| DS-221 | Backend | [`isCourierRelayOrder` DispatchCourierService.kt:88-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L88-L104) | `isCourierRelayOrder` | 88-104 | A store gift is shipped by the store, not relayed | DF-020-E009 |
| DS-192 | Figma | Unverified: Figma unavailable (D06); node Design 5305:1099 kept | — | — | — | — |
| DS-192 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-192 | Backend | [`notifyRecipientAfterVendorApprovalIfNeeded` OrderWorkflowService.kt:168-173](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L168-L173) | `notifyRecipientAfterVendorApprovalIfNeeded` | 168-173 | Acceptance of a gated gift stays silent | DF-020-E010 |
| DS-192 | Backend | [`confirm` OrderPaymentGateService.kt:167-190](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L167-L190) | `confirm` | 167-190 | Receipt confirmation reveals the gift | DF-020-E010 |
| DS-192 | Backend | [`notifyRecipientAfterVendorApprovalIfNeeded` GiftInboxService.kt:658-677](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L658-L677) | `notifyRecipientAfterVendorApprovalIfNeeded` | 658-677 | The single reveal and push | DF-020-E010 |
| DS-192 | Flutter | [`GiftPaymentCard` gift_outgoing_order_detail_screen.dart:269-288](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_outgoing_order_detail_screen.dart#L269-L288) | `GiftPaymentCard` | 269-288 | The sender pays from the gift detail | DF-020-E010 |
| DS-193 | Figma | Unverified: Figma unavailable (D06); node Design 5305:1099 kept | — | — | — | — |
| DS-193 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-193 | Flutter | [`_runAvailabilityCheck` gift_send_details_screen.dart:219-312](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L219-L312) | `_runAvailabilityCheck` | 219-312 | Size and locker choices required | DF-020-E012 |
| DS-193 | Flutter | [`_recipientLockerSection` gift_send_details_screen.dart:618-634](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L618-L634) | `_recipientLockerSection` | 618-634 | Recipient locker by name only | DF-020-E006 |
| DS-193 | Flutter | [`faq_18_a` en.json:1135-1138](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1135-L1138) | `faq_18_a` | 1135-1138 | Includes FAQ 19 for the locker path | DF-020-E003 |
| DS-219 | Figma | Unverified: Figma unavailable (D06); nodes Sites 2352:1389 and 2352:1392 kept | — | — | — | — |
| DS-219 | APK | Not observed at runtime (RTB-E014). Binary inspection only: the deposit-availability path is present in build 19 | — | — | Corroborates the client path | DF-020-E019 |
| DS-219 | Flutter | [`_showSubscriptionRequiredDialog` gift_send_details_screen.dart:314-343](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L314-L343) | `_showSubscriptionRequiredDialog` | 314-343 | No sender subscription: buy-a-locker dialog | DF-020-E012 |
| DS-219 | Backend | [`checkGiftDepositChainAvailability` GiftLockerController.kt:101-134](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L101-L134) | `checkGiftDepositChainAvailability` | 101-134 | Deposit availability endpoint | DF-020-E006 |
| DS-219 | Backend | [`checkGiftLockerAvailability` GiftLockerService.kt:59-130](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L59-L130) | `checkGiftLockerAvailability` | 59-130 | Recipient leg: eligibility, settings, locations | DF-020-E006 |
| DS-219 | Backend | [`toGiftRecipientLocationDto` GiftLockerService.kt:275-283](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L275-L283) | `toGiftRecipientLocationDto` | 275-283 | Location mapped with its address | DF-020-E006 |
| DS-219 | Backend | [`resolveRecipientLegWithoutAvailability` GiftLockerService.kt:285-309](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L285-L309) | `resolveRecipientLegWithoutAvailability` | 285-309 | No-subscription path skips the active-account check | DF-020-E006 |
| DS-219 | Backend | [`GiftRecipientLocationDto` GiftLockerAvailabilityRequest.kt:100-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerAvailabilityRequest.kt#L100-L110) | `GiftRecipientLocationDto` | 100-110 | "Full address" field | DF-020-E006 |
| DS-219 | Backend | [`getUserAccessibleLocations` LockerService.kt:1092-1109](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L1092-L1109) | `getUserAccessibleLocations` | 1092-1109 | Live subscriptions within term | DF-020-E006 |
| DS-194 | Figma | Unverified: Figma unavailable (D06); node Design 5305:1099 kept | — | — | — | — |
| DS-194 | APK | Not observed at runtime (RTB-E014). Binary inspection only: create and confirm-deposit paths present | — | — | Corroborates the client path | DF-020-E019 |
| DS-194 | Flutter | [`_createGiftAndOpenDeposit` gift_send_details_screen.dart:347-430](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_send_details_screen.dart#L347-L430) | `_createGiftAndOpenDeposit` | 347-430 | Creation body and the deposit screens | DF-020-E012 |
| DS-194 | Backend | [`createPersonalGift` GiftLockerController.kt:467-475](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L467-L475) | `createPersonalGift` | 467-475 | Creation endpoint with an idempotency key | DF-020-E013 |
| DS-194 | Backend | [`create` PersonalGiftService.kt:90-251](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L90-L251) | `create` | 90-251 | Two holds; zero price; staged recipient row | DF-020-E013 |
| DS-194 | Flutter | [`_confirmDeposit` gift_deposit_flow_screen.dart:104-126](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_deposit_flow_screen.dart#L104-L126) | `_confirmDeposit` | 104-126 | Confirm with no body | DF-020-E014 |
| DS-194 | Backend | [`confirmDeposit` PersonalGiftService.kt:291-331](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L291-L331) | `confirmDeposit` | 291-331 | No photo or courier required; recipient revealed | DF-020-E013 |
| DS-194 | Backend | [`confirmDeposit` UserDispatchService.kt:394-441](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L394-L441) | `confirmDeposit` | 394-441 | Dispatch requires a photo and a delivery person | DF-020-E013 |
| DS-194 | Flutter | [`_buildCelebrationPage` gift_deposit_flow_screen.dart:388-484](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_deposit_flow_screen.dart#L388-L484) | `_buildCelebrationPage` | 388-484 | Celebration, then the courier page; can be closed | DF-020-E014 |
| DS-194 | Flutter | [`_invite` dispatch_courier_sender_card.dart:155-185](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_sender_card.dart#L155-L185) | `_invite` | 155-185 | Courier phone and fee acknowledgement | DF-020-E014 |
| DS-194 | Backend | [`inviteCourier` DispatchCourierService.kt:189-198](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L189-L198) | `inviteCourier` | 189-198 | Refused without the fee acknowledgement | DF-020-E014 |
| DS-194 | Flutter | [`DispatchCourierSenderCard` gift_outgoing_order_detail_screen.dart:312-324](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_outgoing_order_detail_screen.dart#L312-L324) | `DispatchCourierSenderCard` | 312-324 | Courier can be invited later from the detail | DF-020-E014 |
| DS-222 | Figma | Unverified: Figma unavailable (D06); node Sites 2397:1076 kept | — | — | — | — |
| DS-222 | APK | Not observed at runtime (RTB-E014). Binary inspection only: the open-sender-locker path is present | — | — | Corroborates the client path | DF-020-E019 |
| DS-222 | Flutter | [`_onPrimaryOpenLocker` gift_deposit_flow_screen.dart:62-102](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_deposit_flow_screen.dart#L62-L102) | `_onPrimaryOpenLocker` | 62-102 | Opens the sender's compartment, then the confirm page | DF-020-E014 |
| DS-222 | Backend | [`openPersonalGiftLocker` GiftLockerController.kt:481-488](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L481-L488) | `openPersonalGiftLocker` | 481-488 | Open endpoint | DF-020-E013 |
| DS-222 | Backend | [`openSenderLocker` PersonalGiftService.kt:253-289](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L253-L289) | `openSenderLocker` | 253-289 | Hardware open on the sender-deposit leg | DF-020-E013 |
| DS-222 | Device | Door opening through the locker client; door closure not read; not exercised | — | — | Unverified | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Lookup miss | DS-217 | Failure | Source-derived | Designed: account not found (DS-217) | A localized message inside the sheet; Arabic exists | Partially Collected | DF-020-E004, DF-020-E005 | — |
| NS-2 Deactivated or deleted recipient | DS-216 | Permission | Source-derived | Implemented (declared in the code): treated as not found | Resolve still returns the account by ID or phone; availability returns not found; locker-gift creation refuses an inactive account but not a deleted one | Verified | DF-020-E005, DF-020-E013 | DF-020-F001, DF-020-F007 |
| NS-3 Gift to self | DS-216 | Permission | Source-derived | Not designed | Refused at availability, checkout and creation | Partially Collected | DF-020-E006, DF-020-E013 | — |
| NS-4 Recipient without a live locker | DS-219 | Precondition | Source-derived | Designed: delivery only to users with an active locker (DR-198) | "Recipient has no accessible lockers"; the response's "direct delivery" suggestion is not shown; the alternatives list is always empty | Partially Collected | DF-020-E006 | — |
| NS-5 Recipient refuses gifts from strangers | DS-219 | Permission | Source-derived | Proposed (security baseline): refused on every path | Store path refused; locker-gift creation does not re-check | Verified | DF-020-E006, DF-020-E013 | DF-020-F007 |
| NS-6 Several recipient lockers, none chosen | DS-193 | Precondition | Source-derived | Designed: choice required (DR-186) | Field error on both forms | Partially Collected | DF-020-E007, DF-020-E012 | — |
| NS-7 Sender without a locker (locker origin) | DS-219 | Precondition | Source-derived | Not designed | Dialog offering to buy a locker | Partially Collected | DF-020-E012 | — |
| NS-8 Empty cart (store origin) | DS-215 | Precondition | Source-derived | Not designed | Notice, then the shop | Partially Collected | DF-020-E002 | — |
| NS-9 Store busy or closed | DS-221 | Precondition | Source-derived | Implemented (declared in the code): shop orders refused | The gift is accepted and waits for the store or the timeout | Verified | DF-020-E009 | DF-020-F009 |
| NS-10 Store rejects or does not respond | DS-192 | Timeout | Source-derived | Not designed | The recipient row stays hidden; the timeout jobs differ (DF-007-F004) | Partially Collected | DF-020-E010 | — |
| NS-11 Receipt rejected or payment window passes | DS-192 | Timeout | Source-derived | Proposed (Q-002): a new-receipt request reopens the window | DF-008-F001 applies; the recipient stays unaware | Partially Collected | DF-020-E010 | — |
| NS-12 Deposit confirmed with no courier | DS-194 | Failure | Source-derived | Designed: the carrier's phone is supplied (DR-186) | Confirmed; the recipient is told; the sender's hold is completed | Verified | DF-020-E013, DF-020-E014 | DF-020-F008 |
| NS-13 Courier never accepts or the relay fails | DS-194 | Timeout | Source-derived | Not designed | The gift stays ready for delivery with no deadline (DF-016-F004) | Partially Collected | DF-020-E014 | — |
| NS-14 Recipient does not collect in time | DS-213 | Timeout | Source-derived | Not designed (Q-006 proposal) | Access ends at the reservation end plus a configured grace; an incident is raised for administrators only; after three days the daily job completes the order and collection is refused (DF-022-F004) | Partially Collected | DF-020-E015, DF-020-E016, DF-020-E018 | — |
| NS-15 Door opened but collection not confirmed | DS-213 | Failure | Source-derived | Not designed | State "opened, awaiting confirmation"; confirming completes the order | Partially Collected | DF-020-E015 | — |
| NS-16 Sender tries to collect the gift | DS-213 | Permission | Source-derived | Implemented (declared in the code): the sender never receives the recipient's code | The gift APIs withhold the code and the generic collection path refuses gifts; the sender's store-gift order still stores the recipient's code (DF-007-F002) | Partially Collected | DF-020-E009, DF-020-E015 | — |
| NS-17 Hub load fails or the device is offline | DS-213 | Offline | Source-derived | The user can retry | Offline state or a mapped error | Partially Collected | DF-020-E001 | — |
| NS-18 Recipient row not linked at store checkout | DS-221 | Failure | Source-derived | Not designed | Only logged; the recipient is never told and cannot collect through My Gifts | Partially Collected | DF-020-E009 | — |
| NS-19 Sender abandons a locker gift after creation | DS-194 | Cancellation | Source-derived | Not designed | No sender cancel; both holds expire after the window and grace; the order remains | Partially Collected | DF-020-E013, DF-020-E016 | — |
| NS-20 Locker hardware | DS-222 | Hardware | Unverified | The door opens and closes | Open call only; closure not read; not exercised (no live lockers) | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-020-E001 | Source citation | Flutter | Mobile: `lib/presentation/screens/dashboard/dashboard_screen.dart:170-176`; `lib/application/app_router.dart:820-830`; `lib/presentation/screens/gift_flow/gift_flow_entry_screen.dart:65`; `lib/presentation/screens/gift_flow/my_gifts_screen.dart:66-74, 92, 105-167, 349-369`; `lib/application/notification_navigation.dart:208-213`; `lib/presentation/screens/gift_flow/gift_surprise_screen.dart:76-118`; `assets/translations/en.json:1539-1541` | 2026-12-24 | Yes | DS-213, DS-214, UI-171, UI-175, UI-178, UI-204, UI-205, DR-197, AC-4, DF-020-F005 |
| DF-020-E002 | Source citation | Flutter | Mobile: `lib/presentation/screens/gift_flow/gift_source_selection_sheet.dart:52-75`; `lib/presentation/screens/cart/cart_screen.dart:158-182`; `lib/presentation/screens/gift_flow/gift_intro_navigation.dart:16-45, 95-131, 135-157`; `lib/presentation/screens/gift_flow/gift_intro_cat_screen.dart:21, 34-47`; `lib/utils/qr_scan_handler.dart:97-125`; `lib/presentation/screens/create_avatar_style/create_avatar_style_screen.dart:241-244`; `lib/presentation/screens/dashboard/dashboard_screen.dart:98` | 2026-12-24 | Yes | DS-190, DS-214, DS-215, UI-049, UI-172, UI-202, UI-239, DR-130, DR-184 |
| DF-020-E003 | Source citation | Flutter | Mobile: `lib/presentation/screens/faq/bloc/faq_bloc.dart:32-33`; `assets/translations/en.json:1135-1138`; `assets/translations/ar.json:1135-1138` | 2026-12-24 | Yes | UI-149, DS-190, DS-191, DS-192, DS-193, DS-194, DR-130 |
| DF-020-E004 | Source citation | Flutter, API | Mobile: `lib/presentation/screens/gift_flow/gift_recipient_phone_sheet.dart:46-47, 80-113`; `lib/presentation/screens/gift_flow/gift_recipient_scan_helpers.dart:30-71, 115-135`; `lib/utils/api_error_message.dart:393-396`; `lib/data/api_services/alababee_api.dart:1301-1302`; `assets/translations/en.json:1394-1399, 1461` | 2026-12-24 | Yes | DS-215, DS-216, DS-217, DS-218, UI-202, UI-203, UI-218, UI-243, DR-184, AC-1, DF-020-F001 |
| DF-020-E005 | Source citation | Backend, Persistence | Backend: `main/gifts/GiftLockerController.kt:539-551`; `main/gifts/service/GiftRecipientResolutionService.kt:15-38`; `main/gifts/service/GiftRecipientLookup.kt:19-40`; `main/auth/repo/UserRepository.kt:87-88, 1023-1031`; `main/gifts/service/GiftLockerService.kt:66-69` | 2026-12-24 | Yes | DS-216, DS-217, DR-184, DR-198, AC-1, DF-020-F001 |
| DF-020-E006 | Source citation | Backend, Flutter | Backend: `main/gifts/GiftLockerController.kt:57-87, 101-134`; `main/gifts/service/GiftLockerService.kt:59-130, 136-262, 275-309, 329-348, 524-530, 554-563, 600-610`; `main/gifts/GiftLockerAvailabilityRequest.kt:100-110`; `main/locker/service/LockerService.kt:1092-1109`. Mobile: `lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart:175-191, 652-660`; `lib/presentation/screens/gift_flow/gift_send_details_screen.dart:618-634` | 2026-12-24 | Yes: no address values recorded | DS-215, DS-216, DS-193, DS-219, UI-242, DR-198, DF-020-F002, DF-020-F007, CF-020 |
| DF-020-E007 | Source citation | Flutter | Mobile: `lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart:50-75, 152-172, 193-273, 275-415, 443-482, 497-1039`; `assets/translations/en.json:611-612, 1249-1270, 1371` | 2026-12-24 | Yes | DS-191, DS-218, DS-220, DS-221, UI-169, UI-179, UI-236, UI-237, UI-238, UI-250, AC-2, AC-3, DF-020-F003, DF-020-F006 |
| DF-020-E008 | Source citation | API, Backend | Mobile: `lib/data/api_services/alababee_api.dart:1350-1365`. Backend: `main/gifts/GiftLockerController.kt:145-165`; `main/config/CurrentUserIdArgumentResolver.kt:18, 28-37` | 2026-12-24 | Yes | DS-220, DF-020-F006 |
| DF-020-E009 | Source citation | Backend | Backend: `main/order/service/CheckoutService.kt:179, 290-295, 313-321, 630-652, 741-751, 886-903`; `main/order/dispatch/courier/DispatchCourierService.kt:88-104` | 2026-12-24 | Yes | DS-221, DS-192, DR-185, DF-020-F007, DF-020-F009, CF-020, Q-002 |
| DF-020-E010 | Source citation | Backend, Flutter | Backend: `main/order/service/OrderWorkflowService.kt:168-173`; `main/order/deliveryflow/service/OrderPaymentGateService.kt:167-190`; `main/gifts/service/GiftInboxService.kt:604-629, 658-677`. Mobile: `lib/presentation/screens/gift_flow/gift_outgoing_order_detail_screen.dart:269-288` | 2026-12-24 | Yes | DS-192, DR-185, DF-020-F003, DF-020-F005, Q-002, Q-003 |
| DF-020-E011 | Source citation | Backend | Backend: `main/notifications/AppPushNotificationService.kt:98-125, 619-631`; `main/gifts/service/GiftInboxService.kt:636-652`; `main/order/deliveryflow/service/CaptainOrderService.kt:673-675, 865-882`; `main/order/dispatch/courier/DispatchCourierService.kt:1500-1512` | 2026-12-24 | Yes | DF-020-F004, DF-020-F005 |
| DF-020-E012 | Source citation | Flutter | Mobile: `lib/presentation/screens/gift_flow/gift_send_details_screen.dart:28-37, 54-66, 170-185, 219-312, 314-343, 347-430, 432-460, 1045-1155` | 2026-12-24 | Yes | DS-193, DS-218, DS-219, UI-240, UI-241, UI-242, UI-250, DR-186, AC-2 |
| DF-020-E013 | Source citation | Backend | Backend: `main/gifts/GiftLockerController.kt:467-503`; `main/gifts/service/PersonalGiftService.kt:90-251, 253-289, 291-331, 333-349`; `main/order/dispatch/UserDispatchService.kt:394-441` | 2026-12-24 | Yes | DS-194, DS-222, DR-186, DF-020-F007, DF-020-F008, Q-002 |
| DF-020-E014 | Source citation | Flutter, Backend | Mobile: `lib/presentation/screens/gift_flow/gift_deposit_flow_screen.dart:62-149, 323-386, 388-484`; `lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_sender_card.dart:155-185`; `lib/presentation/screens/gift_flow/gift_outgoing_order_detail_screen.dart:308-324`; `assets/translations/en.json:933, 1309, 1315`. Backend: `main/order/dispatch/courier/DispatchCourierService.kt:40-60, 189-198` | 2026-12-24 | Yes | DS-194, DS-222, UI-206, DR-186, DF-020-F008, Q-002 |
| DF-020-E015 | Source citation | Backend, Flutter | Backend: `main/gifts/GiftLockerController.kt:370-441`; `main/gifts/service/GiftInboxService.kt:143-184, 190-256, 259-311, 396-441`; `main/gifts/service/GiftRecipientClaimEligibilityService.kt:106-200`; `main/locker/access/LockerReservationAccessWindowPolicy.kt:35-49`; `main/order/pickup/LockerCollectionRules.kt:62-66`. Mobile: `lib/presentation/screens/gift_flow/gift_incoming_detail_screen.dart:176-200, 262-275, 318-345, 639-697` | 2026-12-24 | Yes | DS-213, UI-178, UI-205, AC-4, DF-020-F005 |
| DF-020-E016 | Source citation | Backend | Backend: `main/order/service/scheduled/OrderScheduler.kt:60-65, 171-190`; `main/gifts/admin/service/GiftScheduledJobs.kt:50-113`; `main/locker/service/LockerReservationExpiryJob.kt:12-43`; `main/gifts/service/GiftRecipientClaimEligibilityService.kt:125-130` | 2026-12-24 | Yes | DS-213, NS-14, NS-19 |
| DF-020-E017 | Source citation | Backend, API | Backend: `main/gifts/GiftLockerController.kt:601-615`; `main/gifts/service/GiftInboxService.kt:538-598, 604-616`; `main/notifications/AppPushNotificationService.kt:131-153`. Mobile: `lib/data/api_services/alababee_api.dart:1324-1325` | 2026-12-24 | Yes | DF-020-F010 |
| DF-020-E018 | Source citation and search | Backend, CMS | Backend: `main/gifts/admin/GiftAdminController.kt:52-177`; `main/gifts/admin/GiftIncidentController.kt:36-113`; `main/gifts/admin/GiftConfigController.kt:24-40`. CMS search of `src/` `.ts` and `.tsx` files for admin/gifts, gift-incidents and gift-configuration: no match; "gift" appears only in `src/app/dashboard/settings/app-configs/page.tsx` and `src/core/entities/app-config.ts` (the connect surcharge) | 2026-12-24 | Yes | Perspective E, NS-14, SYS-F004 |
| DF-020-E019 | Binary inspection of build 19 (read-only, in memory, nothing extracted) | APK | `local/originals/alababee-1.0.0-19-release.apk`, entries `lib/x86_64/libapp.so` and `assets/flutter_assets/assets/translations/en.json`. Present: the gift paths for resolve, personal create, open-sender-locker, confirm-deposit, deposit availability, availability and preferences; the `X-User-Id` header name; the store-gift text pieces "Gift order for " and "Occasion: "; `BANK_TRANSFER`; `alababee:user:`; `paymentArrangedOutsideApp`; `disclaimerAccepted`; `giftMessage`. Absent: `register-pending` and `proofImageUrl`. Six gift strings in en.json equal the source values. | 2026-12-24 | Yes: counts and comparisons only | AC-1, AC-3, DS-216, DS-217, DS-219, DS-220, DS-221, DS-194, DS-222, DF-020-F001, DF-020-F003, DF-020-F006, DF-020-F010 |

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-006 | DS-215, DS-216, DS-217, DS-219 and DS-193; UI-203, UI-218 and UI-242; DR-130 and DR-198. Covers recipient eligibility by origin and registration, the no-locker outcome, recipient decline and uncollected gifts. | Design *Notes only* for these items until answered; implementation assessments are unaffected. The proposed DF-020 context (options G6-A to G6-C) keeps gifts locker-only for both origins. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-006) | Drafted |
| Q-002 | DS-192 and DR-185; DS-220 at UI-238, UI-169 and UI-179. Covers method, when money is due, what makes it paid, and who pays the delivery and courier fees. | Design *Notes only* for those items. The proposed DF-020 context (G2-B) treats the store gift as a locker shop order and states the courier fee before deposit for a locker gift. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-002) | Drafted |
| CF-020 | DS-216 at UI-203; UI-149 at DS-190, DS-191, DS-192, DS-193 and DS-194; DR-198; Design 5319:1105 | Design *Notes only* for the UI-149 and UI-203 items and DR-198. Proposed C20-A: a recipient locker is mandatory for both origins, and the address route stays exclusive to parcels. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-020) | Drafted |

## 12. Findings

### DF-020-F001 · The recipient lookup returns any account's user ID and name to any token holder, including deactivated accounts

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-020 · DS-216, DS-217 · UI-202, UI-203, UI-218, UI-243 · DR-184 |
| Affected actor | Any holder of an access token, including a guest token (SYS-F012); every account holder is exposed |
| Preconditions | The caller holds any access token. |
| Reproduction steps | Not reproducible at runtime: no backend, and lookups against real accounts are out of scope. Source path: POST resolve with `qrPayload` set to a number, or `phoneNumber` set to a phone number, an e-mail or an exact name. |
| Expected behaviour | Designed: the lookup uses the 3lababee Style or the phone number (DR-184), and a miss shows account not found (DS-217). Implemented (declared in the code): "Deactivated/deleted recipients are treated as not found (don't reveal blocked accounts)" (`GiftLockerService.kt:66-69`). Proposed (security baseline): only a signed-in, verified customer may look up a recipient; only the designed identifiers are accepted; the answer contains no more than the recipient needs to be recognised; ineligible accounts look like a miss; requests are rate-limited. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the handler takes only the request body and has no caller parameter ([`resolveGiftRecipient` GiftLockerController.kt:539-551](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L539-L551)). `resolve` reads a QR payload as a user ID, in several accepted forms including a bare number, and returns that account ([`resolve` GiftRecipientResolutionService.kt:15-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientResolutionService.kt#L15-L38)). Otherwise `findUserByIdentifier` tries the input as a numeric ID, then as an e-mail or exact name, then as phone candidates through a query with no active filter ([`findUserByIdentifier` GiftRecipientLookup.kt:28-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftRecipientLookup.kt#L28-L40)). Both return the user ID and the account's name, with no active, deleted or settings check. A miss returns a distinct error. Sequential IDs allow every account's name to be listed. Build 19 calls the same path (DF-020-E019). |
| Evidence IDs | DF-020-E004, DF-020-E005, DF-020-E019 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The endpoint reuses the broad identifier helper shared with the dispatch lookups (DF-015-F001) and was added without a caller check or the eligibility filter used by availability. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Anyone with a token can confirm whether a phone number has an account and learn the holder's name, including for deactivated accounts. |
| Business impact | Personal-data exposure. The legal assessment is outside this review. |
| Operational impact | No request limit or audit was found in the source; a gateway limit was not traced. Abuse would not be visible. |
| Recommendation type | Correct |
| Recommended correction | Bind the endpoint to the signed-in customer. Accept only a style payload or a phone number. Apply the availability eligibility check and the recipient's settings, and answer an ineligible account like a miss. Return only a display form the recipient allows. Add a per-caller rate limit. |
| Alternatives | Return an opaque recipient reference and a masked name (for example, a first name and an initial). |
| Acceptance criteria | A guest token is refused. A numeric ID, an e-mail or a name in `phoneNumber` is not resolved. A deactivated or deleted account gets the miss response. Lookups beyond the limit are refused. |
| Retest requirements | On the non-production backend with fictional accounts: resolve by phone, by ID and by name, as a guest and as a customer, including a deactivated fictional account. |
| Shared reference | SYS-F016 (identifier lookups) and SYS-F012 (any authenticated caller, including a guest). Flow-specific impact: the gift resolve endpoint has no caller binding and returns deactivated accounts. Related: DF-024-F005 |
| Status | Draft |

### DF-020-F002 · The availability responses give any registered sender the recipient's locker addresses

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-020 · DS-216, DS-193, DS-219 · UI-242 · DR-186, DR-198 |
| Affected actor | Any registered customer who knows the recipient's phone number, user ID or exact name; the recipient is exposed |
| Preconditions | The recipient has a live locker subscription and has not turned off gifts from strangers (the default is on). |
| Reproduction steps | Not reproducible at runtime: no backend. Source path: POST availability or deposit availability with `recipientIdentifier`. |
| Expected behaviour | Implemented (declared in the code): "a sender sees the destination locker's public name and nothing more" (`gift_cart_checkout_screen.dart:652-660`, also 183-185); the locker form shows the recipient's locker by name only (`gift_send_details_screen.dart:618-634`). Designed: the sender chooses a recipient locker when several exist (DR-186), which needs a label, not an address. Proposed (security baseline): the server returns only an identifier and the public name. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: both availability endpoints load the recipient's live locations and return each as id, name and address, the address documented as "Full address" ([`checkGiftLockerAvailability` GiftLockerService.kt:59-130](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L59-L130); [`toGiftRecipientLocationDto` GiftLockerService.kt:275-283](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L275-L283); [`GiftRecipientLocationDto` GiftLockerAvailabilityRequest.kt:100-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerAvailabilityRequest.kt#L100-L110)). When the sender has no subscription, the same list is returned after only a self and settings check, without the active-account check ([`resolveRecipientLegWithoutAvailability` GiftLockerService.kt:285-309](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftLockerService.kt#L285-L309)). The recipient is found by the same broad helper as F001. The app hides the address, but the response carries it. A customer's locker can be installed at an address the customer chooses (DF-027), so the address can be a home. |
| Evidence IDs | DF-020-E006 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The location object carries an address for the sender's own locations, and the recipient side reuses it; the privacy rule exists only in the app. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A recipient's locker addresses, possibly their home, are available to any registered user who knows their number or user ID; because user IDs are sequential, every subscriber who has not turned off gifts from strangers can be listed. |
| Business impact | Rating basis: High under decision D02, which keeps personal-data defects at High or above. The Phase 7 revalidation recommends Critical under README 29.2 (c), the basis on which DF-015-F001 is rated Critical (SYS-F016): locker addresses, possibly homes, are exposed to another account at scale, with no preventive control other than a recipient setting that is on by default. The rating is Mahmoud's decision (reports/MANAGEMENT_DECISIONS.md, section 1.2). Personal-data exposure that undermines the privacy of locker delivery. The legal assessment is outside this review. |
| Operational impact | None specific. |
| Recommendation type | Correct |
| Recommended correction | Remove the address from every recipient-side location in the responses; keep the identifier and the public name. Apply the eligibility check on the no-subscription path. |
| Alternatives | Return a coarse area, such as the district, only when two sites share a name. |
| Acceptance criteria | No recipient-side response contains an address. A deactivated recipient gets the not-found response on both paths. |
| Retest requirements | On the non-production backend: a fictional recipient with two locker sites, checked by a sender with and without a subscription. |
| Shared reference | None (flow-specific). The dispatch lookup shows the same pattern (DF-015-F001). |
| Status | Draft |

### DF-020-F003 · The store-gift message and occasion go to the store and never reach the recipient

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-020 · DS-191, DS-220 · UI-237, UI-238 |
| Affected actor | Gift sender and recipient (store gift) |
| Preconditions | The sender types a gift message on the store-gift form. |
| Reproduction steps | Not reproducible at runtime: no backend. |
| Expected behaviour | Designed: UI-237 *Gift timing, occasion and message*. Implemented (declared in the code): the field is labelled "Gift message (optional)", and the confirm sheet repeats it under "Message" (`en.json:1254, 1267`); a locker gift's message becomes the recipient's gift text (`GiftInboxService.kt:636-652`). Proposed: the recipient sees the store-gift message when the gift is revealed; the store sees only what it needs to fulfil the order. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the message and occasion are folded into the store's instructions as "Gift order for <name> (user <id>). Occasion: <occasion>. Note: <message>" ([`_specialInstructions` gift_cart_checkout_screen.dart:165-172](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L165-L172)). The checkout request has no message field for the recipient. The recipient's gift text is a fixed sentence written at checkout ([`linkOrderAfterGiftCheckout` GiftInboxService.kt:604-629](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L604-L629)). Build 19 contains the same "Gift order for " and "Occasion: " text (DF-020-E019). |
| Evidence IDs | DF-020-E007, DF-020-E010, DF-020-E019 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The store-gift checkout reuses the shop-order request, whose only free-text field is the store's instructions. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The sender's words never reach the recipient. The store reads a personal message the sender did not address to it, together with the recipient's name and internal user ID. |
| Business impact | The store gift is a weaker experience than the locker gift. Hypothesis: complaints when recipients report no message. |
| Operational impact | Stores receive text that is not a packing instruction. |
| Recommendation type | Correct |
| Recommended correction | Add a gift-message field to the checkout request and the order, show it to the recipient on reveal, and keep the instructions for packing notes. Remove the internal user ID from the store text. |
| Alternatives | Keep the text with the store, relabel the field "Note to the store", and add a printed-card message only if product wants one. |
| Acceptance criteria | A message typed on the store-gift form appears in the recipient's gift view after payment confirmation and does not appear in the store's instructions. |
| Retest requirements | On the non-production backend with a fictional sender, recipient and store. |
| Shared reference | None |
| Status | Draft |

### DF-020-F004 · Gift notices to the recipient are fixed English text and bypass the notification templates

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-020 · DS-213, DS-192, DS-194 · UI-171, UI-178 |
| Affected actor | Gift recipients, notably those using Arabic |
| Preconditions | Gift pushes are enabled, and an active gift-received template exists. |
| Reproduction steps | Not reproducible at runtime: no backend. |
| Expected behaviour | Implemented (declared in the code): "A sender's custom gift message must win over any active template" (`AppPushNotificationService.kt:110-111`), so only a sender's own message should bypass templates. Proposed: system text uses the managed templates and the recipient's language. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the recipient's gift row is created with the fixed English title "You have a new gift!" and a fixed English body, at store checkout ([`linkOrderAfterGiftCheckout` GiftInboxService.kt:604-629](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L604-L629)) and at locker-gift creation, unless the sender gave a message ([`stagePersonalGiftInbox` GiftInboxService.kt:636-652](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L636-L652)). The reveal passes that title and body to the push as if they were a sender's message, so the template override is always off ([`notifyGiftRecipientAfterVendorApproval` AppPushNotificationService.kt:98-125](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L98-L125)). The same English text is the gift's title and body in the recipient's gift view. The store-gift body says "you'll be notified when the store confirms it", but it is shown only after the store has confirmed payment. |
| Evidence IDs | DF-020-E010, DF-020-E011 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Default text is stored as gift content, and the push cannot tell stored defaults from a sender's message. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Arabic users receive and read the gift notice in English, and the store-gift text is out of date when shown. |
| Business impact | Template changes made by operations do not reach gift notices. |
| Operational impact | None specific. |
| Recommendation type | Correct |
| Recommended correction | Store only the sender's own message; otherwise leave the title and body empty so that the template or a localized default applies. Correct the store-gift copy. |
| Alternatives | Write the stored defaults in the recipient's stored language at creation (depends on DF-031-F007). |
| Acceptance criteria | With no sender message, the recipient push uses the active template; with a message, the message is used. |
| Retest requirements | On the non-production backend, with the template on and off, in both languages after DF-031-F007. |
| Shared reference | None. Related: DF-031-F007 (the language choice is not sent to the server); the root cause here is separate. |
| Status | Draft |

### DF-020-F005 · The recipient is told the gift has arrived before it is in the locker, and a store gift's arrival is not announced

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-020 · DS-213, DS-192, DS-194 · UI-171 · DR-197 |
| Affected actor | Gift recipient |
| Preconditions | A store gift whose receipt the store has confirmed, or a locker gift whose deposit the sender has confirmed. |
| Reproduction steps | Not reproducible at runtime: no backend, and lockers are never operated. |
| Expected behaviour | Designed: UI-171 *Gift arrival*; the help says the store delivers the gift to the recipient's locker (UI-149, FAQ 18). Implemented (declared in the code): a relayed locker gift tells the recipient "Your gift is in your locker" on delivery (`DispatchCourierService.kt:1500-1512`), and the claim check says "Your gift is not in the locker yet" until delivery (`GiftRecipientClaimEligibilityService.kt:140-144`). Proposed: the recipient is told the gift is on its way when it is paid or deposited, and that it is ready, with the deadline, when it is in the locker. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the reveal happens when the store confirms the receipt or when the sender confirms the deposit (DF-020-E010; `PersonalGiftService.kt:323`). The next hub visit then shows "A surprise just arrived" and "open it from your locker" ([`_maybeShowIncomingSurprise` my_gifts_screen.dart:137-167](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/my_gifts_screen.dart#L137-L167); [`gift_surprise_body` en.json:1539-1541](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1539-L1541)). For a store gift, the captain's locker delivery notifies only the sender ([`ORDER_DELIVERED` CaptainOrderService.kt:673-675](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L673-L675)), so the recipient gets nothing at arrival. The collection window ends at the reservation end plus a configured grace ([`evaluate` LockerReservationAccessWindowPolicy.kt:35-49](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerReservationAccessWindowPolicy.kt#L35-L49)), so an unannounced arrival can expire. |
| Evidence IDs | DF-020-E001, DF-020-E010, DF-020-E011, DF-020-E015 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The single reveal was placed at payment or deposit, and the store-gift delivery reuses the shop-order notice to the buyer. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The recipient may go to the locker before the gift is there, and may not learn when a store gift arrives, missing the collection window. |
| Business impact | Uncollected store gifts lead to incidents and support contacts. |
| Operational impact | Uncollected gifts raise an incident after the window that only the admin API shows (SYS-F004). |
| Recommendation type | Correct |
| Recommended correction | Change the reveal copy to "on its way". Send the recipient a ready-for-collection notice, with the deadline, when a store gift is delivered to the locker. |
| Alternatives | Delay the reveal until delivery; this keeps the surprise, but the recipient learns nothing earlier. |
| Acceptance criteria | After payment confirmation the recipient sees an "on its way" message. After locker delivery the recipient receives a ready notice with the deadline, for both origins. |
| Retest requirements | On the non-production backend with a simulated locker, for both origins. |
| Shared reference | None |
| Status | Draft |

### DF-020-F006 · The confirm sheet shows the sender's own gift settings as the recipient's

| Field | Value |
|---|---|
| Category | API Contract Mismatch |
| Affected flow, steps, screens and rules | DF-020 · DS-220 · UI-238 |
| Affected actor | Gift sender (store gift) |
| Preconditions | The sender's gift settings differ from the recipient's. |
| Reproduction steps | Not reproducible at runtime: no backend. |
| Expected behaviour | Implemented (declared in the code): the sheet states "Recipient settings allow receiving this gift at a locker." (`en.json:1269`), and the code asks for the recipient's settings by sending the recipient's ID (`gift_cart_checkout_screen.dart:207-216`). The server takes the user from the token; the header it replaced is no longer trusted (`CurrentUserIdArgumentResolver.kt:18, 28-37`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the call sends the recipient's ID in `X-User-Id` ([`getGiftPreferences` alababee_api.dart:1356-1360](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1356-L1360)), and the server returns the caller's own settings ([`getUserGiftPreferences` GiftLockerController.kt:145-165](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L145-L165)). The sheet's note and its strangers and contacts flags therefore describe the sender ([`_showGiftConfirmSheet` gift_cart_checkout_screen.dart:275-415](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_cart_checkout_screen.dart#L275-L415)). Checkout and availability enforce the recipient's real settings, so no order goes through against them. |
| Evidence IDs | DF-020-E007, DF-020-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The client was written for the earlier header-based identity. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The sender sees a statement about the recipient that may be false. |
| Business impact | Minor loss of trust in the confirmation. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Remove the settings note, or show a recipient-safe "accepts this gift" flag taken from the availability response. |
| Alternatives | None needed. |
| Acceptance criteria | The sheet shows no settings statement unless it comes from a recipient-scoped server answer. |
| Retest requirements | On the non-production backend: a sender with gifts from strangers off and a recipient with them on. |
| Shared reference | None. The client-sent identity pattern is SYS-F013; here the server ignores it, so only the display is wrong. |
| Status | Draft |

### DF-020-F007 · Creating a locker-to-locker gift does not check the recipient's gift settings or deleted status

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-020 · DS-193, DS-194 · DR-130, DR-186 |
| Affected actor | A registered sender with a locker subscription; a recipient who turned off gifts from strangers or whose account is deleted |
| Preconditions | The sender calls the creation endpoint directly with the recipient's user ID and locker IDs; the app runs the availability check first. |
| Reproduction steps | Not reproducible at runtime: no backend, and lockers are never operated. |
| Expected behaviour | Implemented (declared in the code): the store path refuses self, missing, inactive or deleted recipients and those whose settings refuse the sender (`GiftLockerService.kt:39-53`, used at `CheckoutService.kt:741-751`); availability treats deactivated or deleted recipients as not found (`GiftLockerService.kt:66-69`). Proposed (security baseline): every path that books a recipient's compartment applies the same eligibility and consent check. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `create` checks the disclaimer, self, message length, that the recipient exists and that the account is active ([`isActive` PersonalGiftService.kt:114-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L114-L120)). It does not check the deleted flag or the recipient's settings. It then books a hold in the recipient's locker and one in the sender's, and stages the recipient's row ([`create` PersonalGiftService.kt:90-251](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L90-L251)). After deposit the recipient is notified, and a courier can deliver into the recipient's compartment. |
| Evidence IDs | DF-020-E006, DF-020-E009, DF-020-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The creation service validates its own fields and relies on the client having run the availability check. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A recipient who refused gifts from strangers can still have a compartment in their locker booked, be pushed, and have the compartment opened for a delivery from a stranger. |
| Business impact | The gift-settings promise is not kept; harassment risk. |
| Operational impact | None specific. |
| Recommendation type | Correct |
| Recommended correction | Run the shared recipient eligibility check in `create` before any hold is written. |
| Alternatives | Re-run the full availability check on the server inside `create`. |
| Acceptance criteria | Creation is refused, with no hold written, for a recipient whose settings refuse the sender and for a deleted or deactivated recipient. |
| Retest requirements | On the non-production backend with a simulated locker and fictional accounts. |
| Shared reference | None |
| Status | Draft |

### DF-020-F008 · A locker-to-locker gift is confirmed as deposited without a photo or a named courier, and the recipient is told at once

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-020 · DS-194, DS-222 · UI-206 · DR-186 |
| Affected actor | Gift sender, recipient and courier |
| Preconditions | The sender has opened their compartment through the app. |
| Reproduction steps | Not reproducible at runtime: no backend, and lockers are never operated. |
| Expected behaviour | Designed: the sender deposits the item and supplies the carrier's phone (DR-186; FAQ 19). Implemented (declared in the code): a locker gift is "the same physical job as a dispatch" (`DispatchCourierService.kt:91-98`). Dispatch refuses a deposit confirmation without a photo (`UserDispatchService.kt:400-402`) or without a named delivery person, because "A deposit confirmed with nobody named to carry the parcel is an order nothing can move" (`UserDispatchService.kt:406-412`). The locker-gift comment says the hold must stay while the gift is inside (`PersonalGiftService.kt:311-313`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `confirmDeposit` requires only the earlier open; the photo is optional, and the app sends none ([`confirmDeposit` PersonalGiftService.kt:291-331](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L291-L331); [`_confirmDeposit` gift_deposit_flow_screen.dart:104-126](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_deposit_flow_screen.dart#L104-L126)). It moves the order to ready for delivery. It completes the sender's hold whenever no courier has accepted, which is always the case in the app's sequence because the courier page follows confirmation. It reveals the gift to the recipient. The app then says "We'll move it to their locker for delivery" and shows a courier page that the sender can close ([`_buildCelebrationPage` gift_deposit_flow_screen.dart:388-484](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/gift_flow/gift_deposit_flow_screen.dart#L388-L484)). A courier can still be invited later from the gift detail. Not traced: whether occupancy tracking stops the compartment being rebooked after the hold completes. |
| Evidence IDs | DF-020-E013, DF-020-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The locker-gift confirmation follows an earlier dispatch rule and did not adopt the later photo and delivery-person checks; the app places the courier step after confirmation. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The recipient is told a gift is coming when nobody has been asked to carry it, and the sender may believe that 3lababee moves it. |
| Business impact | Stalled gifts, which have no deadline (DF-016-F004), generate support contacts. |
| Operational impact | No photo exists to settle a dispute about what was deposited. |
| Recommendation type | Correct |
| Recommended correction | Ask for the courier's phone and a photo before confirmation, as dispatch does, and require both on the server. Tell the recipient only after both. Keep the sender's hold until pickup. Correct the celebration copy. |
| Alternatives | Keep the current order, but delay the reveal and the hold completion until a courier accepts. |
| Acceptance criteria | Confirmation without a photo or a named courier is refused. The recipient is told only after both exist. The sender's hold stays active until pickup. |
| Retest requirements | On the non-production backend with a simulated locker; no live lockers. |
| Shared reference | None. The stall without a deadline is DF-016-F004; the relay's leg rules are DF-016-F001. |
| Status | Draft |

### DF-020-F009 · Store gifts skip the store's delivery availability check

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-020 · DS-221, DS-192 · DR-185 |
| Affected actor | Gift sender; store |
| Preconditions | The store has set itself busy or closed for delivery orders. |
| Reproduction steps | Not reproducible at runtime: no backend. |
| Expected behaviour | Implemented (declared in the code): "A store gift is not here: that one is shipped by the vendor" (`DispatchCourierService.kt:91-98`), and shop orders are refused while the store does not accept delivery orders (`CheckoutService.kt:886-903`). Designed: the store approves the gift before payment (DR-185). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the availability check returns early for any order with a recipient and cites a gift relay that store gifts do not use ([`requireVendorAcceptsDeliveryOrders` CheckoutService.kt:886-903](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L886-L903); [`isCourierRelayOrder` DispatchCourierService.kt:88-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L88-L104)). A store gift is placed with a busy or closed store and waits in review until the store responds or a timeout job expires it (DF-007-F004, DF-007-F005). |
| Evidence IDs | DF-020-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The exemption was written for the relay model, which excludes store gifts. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A gift for a date, such as a birthday, can be placed with a closed store, and the sender learns this only at the timeout. No money is taken before acceptance. |
| Business impact | Avoidable expired orders. |
| Operational impact | None specific. |
| Recommendation type | Correct |
| Recommended correction | Remove the exemption so that store gifts get the same busy or closed refusal and message as shop orders. |
| Alternatives | Accept the order but warn the sender that the store is closed and may not respond in time. |
| Acceptance criteria | Placing a store gift with a closed store is refused with the store's state. |
| Retest requirements | On the non-production backend with a fictional store set to closed. |
| Shared reference | None |
| Status | Draft |

### DF-020-F010 · Any registered user can send gift notices with free text to any user ID

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-020 · DS-213 · UI-171, UI-178 |
| Affected actor | Any registered customer as sender; any account holder as target |
| Preconditions | The caller knows or guesses a user ID. |
| Reproduction steps | Not reproducible at runtime: no backend. Source path: POST register-pending with a recipient ID, a hint and a message. |
| Expected behaviour | Implemented (declared in the code): the recipient's gift settings decide who may send gifts (`GiftLockerService.kt:332-348`). Proposed (security baseline): user-to-user notices check consent, cap the text and limit the rate. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the endpoint takes a recipient ID, a free-text hint and a message ([`registerPendingGiftForRecipient` GiftLockerController.kt:601-615](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/GiftLockerController.kt#L601-L615)). The service saves a gift row and pushes the recipient with the sender's title and body, without a settings, active or rate check ([`registerPendingGiftNotification` GiftInboxService.kt:538-598](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/GiftInboxService.kt#L538-L598); [`notifyGiftPending` AppPushNotificationService.kt:131-153](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L131-L153)). The app declares the client method but never calls it ([`giftRegisterPending` alababee_api.dart:1324-1325](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1324-L1325)), and build 19 contains no register-pending path (DF-020-E019). If the same sender later places a store gift to that recipient, the pending row becomes the gift's entry (`GiftInboxService.kt:604-616`). |
| Evidence IDs | DF-020-E017, DF-020-E019 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A pre-checkout notice endpoint was kept after the app stopped using it. Basis: Source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Unwanted push notices with arbitrary text under the platform's name. |
| Business impact | Hypothesis: an abuse and phishing channel through the platform's push notices; no incident is known. |
| Operational impact | No moderation or audit of these texts was found. |
| Recommendation type | Remove |
| Recommended correction | Remove the endpoint. If it is kept, restrict it to recipients whose settings accept the sender, and cap the text length and the rate. |
| Alternatives | Restrict it to the administrator role. |
| Acceptance criteria | The endpoint is absent, or it refuses a recipient who does not accept gifts from the caller, and refuses texts beyond the cap. |
| Retest requirements | On the non-production backend with fictional accounts. |
| Shared reference | None. Reachable by any authenticated caller (SYS-F012). |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-020-R01 | F. Improvement | Requires Product Decision | A consent and privacy model for gifts: a minimal lookup answer, recipient lockers by name only, the recipient's setting enforced on every path, and a per-gift decline | Addresses DF-020-F001, DF-020-F002, DF-020-F007 and DF-020-F010 together (DF-020-E005, DF-020-E006, DF-020-E013, DF-020-E017) | Yes: recipient decline and the lookup display (Q-006) |
| DF-020-R02 | B. Product | Requires Product Decision | Define the recipient's timeline: an on-the-way notice, a ready notice with the deadline, one reminder, and the end state for an uncollected gift | DF-020-F005 and the DF-022-F004 job leave uncollected gifts without an outcome (DF-020-E011, DF-020-E015, DF-020-E016) | Yes (Q-006, Q-008) |
| DF-020-R03 | C. UI/UX | Correct | Translate gift types, the minutes label and availability reasons; deliver the store-gift message; open *Received* first whenever a gift is new or waiting to be collected | DF-020-F003, DF-020-F004 (DF-020-E001, DF-020-E007, DF-020-E012) | No |
| DF-020-R04 | E. Operational | Implement | A CMS gift workspace over the existing admin APIs: gift list, timeline, incidents and resending the recipient notice | No CMS page uses the gift admin APIs (DF-020-E016, DF-020-E018; SYS-F004) | No |
| DF-020-R05 | A. Business | Requires Product Decision | Decide who pays the courier for a locker gift and say so before the sender deposits; stop labelling the locker gift as cash on delivery | The fee is acknowledged only on the courier page, after deposit (DF-020-E013, DF-020-E014) | Yes (Q-002) |

### DF-020-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: any token holder can resolve a phone number, ID, e-mail or name to a user ID and name. Availability returns the recipient's locker addresses. The store path enforces the recipient's gift settings, but locker-gift creation and the pending-notice endpoint do not. Recipients cannot decline a gift. |
| Intended behaviour | Designed: lookup by style or phone (DR-184), account not found on a miss (DS-217), a recipient locker chosen by the sender when several exist (DR-186). No consent or decline rule is designed. |
| Identified problem | Recipients' identity and locker addresses are exposed, and their gift settings are not enforced everywhere. |
| Supporting evidence (IDs) | DF-020-E005, DF-020-E006, DF-020-E013, DF-020-E017 |
| Root cause | See DF-020-F001, DF-020-F002, DF-020-F007 and DF-020-F010 |
| User impact | Recipients keep control over who can send them gifts and what senders learn about them. |
| Business impact | Hypothesis: fewer privacy complaints and more trust in locker delivery. Not measured. |
| Operational impact | Fewer abuse reports. A decline adds a state for operations to see. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the lookup answers only a signed-in customer, with a masked name or an opaque reference, and treats ineligible accounts as a miss. Recipient lockers are returned by name only. One server check of eligibility and settings runs before any hold or notice. A recipient may decline a revealed gift before delivery; the sender is told, and holds are released (store gifts follow Q-008). |
| Alternatives, with advantages and disadvantages | (a) Correct the four findings only: small and fast, but no decline. (b) Add the decline without changing the lookup: gives recipients control, but the disclosures remain. (c) Full model as proposed: complete, but needs a decline state and refund handling for store gifts. |
| Dependencies and implementation considerations | Q-006 (recipient decline and eligibility); Q-008 (refund on decline of a store gift); DF-031-F004 (gift settings must be reachable from account settings). |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer unwanted-gift and privacy contacts. Measure support tickets tagged to gifts, and declines per sender, before and after. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-020-F001, DF-020-F002, DF-020-F007 and DF-020-F010, plus a decline that releases both holds and tells the sender. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (decline and lookup display, Q-006) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Any caller resolves by phone, ID, e-mail or name"] --> a2["User ID and name returned"]
    a3["Availability"] --> a4["Recipient locker names and addresses"]
    a5["Locker-gift creation"] -. "no settings check" .-> a6["Hold in recipient locker, push"]
    a7["Register-pending"] -. "no settings check" .-> a8["Free-text push to any user"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Signed-in customer: style or phone only"] --> b2["Masked name or opaque reference; ineligible looks like a miss"]
    b3["Availability"] --> b4["Recipient locker names only"]
    b5["One eligibility and settings check"] --> b6["Holds and notices only after the check"]
    b6 --> b7["Recipient may decline before delivery"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-020 (whole flow) | Notes only | Unverified | Partially Collected | DF-020-E001, DF-020-E005, DF-020-E006, DF-020-E007, DF-020-E010, DF-020-E013, DF-020-E015 | Both origins are implemented in the source and deliver only to the recipient's locker. Not observed in build 19 (sign-in boundary). The design verdict waits for Q-006, Q-002 and CF-020. Draft findings cover lookup and address disclosure, consent on the locker path, the store-gift message, recipient notices and deposit checks. |
| `DF-020/DS-213` | Approve | Unverified | Partially Collected | DF-020-E001, DF-020-E015, DF-020-E016 | In the source, new gifts show a surprise page and then *Received*, and a gift push opens *Received*; otherwise the hub opens on *Sent*. Not observed in build 19. |
| `DF-020/DS-213/UI-171` | Approve | Unverified | Partially Collected | DF-020-E001 | The surprise page exists in the source; its copy says the gift has arrived before it is in the locker. |
| `DF-020/DS-213/UI-178` | Approve | Unverified | Partially Collected | DF-020-E001, DF-020-E015 | The *Received* tab lists revealed gifts with the sender and state. |
| `DF-020/DS-213/UI-205` | Approve | Unverified | Partially Collected | DF-020-E001, DF-020-E015 | The gift detail shows status, message and the collection code when collectable. Visual variant unverified. |
| `DF-020/DS-214` | Approve | Unverified | Partially Collected | DF-020-E001, DF-020-E002 | The send action asks for the gift source first, as designed. |
| `DF-020/DS-214/UI-175` | Approve | Unverified | Partially Collected | DF-020-E001 | *Sent* tab with the send action. |
| `DF-020/DS-214/UI-239` | Approve | Unverified | Partially Collected | DF-020-E002 | Two source cards: from your locker and from a store. |
| `DF-020/DS-215` | Approve | Unverified | Partially Collected | DF-020-E002, DF-020-E006 | Both origins are implemented and locker-only. Which recipients each origin may serve is open under Q-006. |
| `DF-020/DS-215/UI-239` | Approve | Unverified | Partially Collected | DF-020-E002 | The choice routes to the locker form or the store checkout. |
| `DF-020/DS-215/UI-202` | Approve | Unverified | Partially Collected | DF-020-E002, DF-020-E004 | The intro offers a style scan or a phone lookup. |
| `DF-020/DS-190` | Approve | Unverified | Partially Collected | DF-020-E002, DF-020-E003 | *Send As Gift* needs sign-in and a non-empty cart, then a style or phone lookup. |
| `DF-020/DS-190/UI-049` | Approve | Unverified | Partially Collected | DF-020-E002 | *Send As Gift* sits next to *Go To Checkout*. |
| `DF-020/DS-190/UI-149` | Notes only | Unverified | Partially Collected | DF-020-E003 | The help is implemented as FAQ entries 18 and 19. Whether gifts are locker-only for both origins is open under CF-020. |
| `DF-020/DS-216` | Approve | Unverified | Partially Collected | DF-020-E004, DF-020-E005, DF-020-E006 | Phone lookup works in the source; the locker rule is applied at availability, not at lookup. CF-020 and Q-006 are open. The lookup over-discloses (F001). |
| `DF-020/DS-216/UI-202` | Approve | Unverified | Partially Collected | DF-020-E004 | The phone lookup is a peer of the style scan. |
| `DF-020/DS-216/UI-203` | Notes only | Unverified | Partially Collected | DF-020-E004, DF-020-E005 | Phone sheet with a user-ID field. The locker requirement is open under CF-020. |
| `DF-020/DS-217` | Notes only | Unverified | Partially Collected | DF-020-E004, DF-020-E005 | A miss shows a localized not-found message in the sheet. Handling of unregistered recipients is open under Q-006. |
| `DF-020/DS-217/UI-203` | Notes only | Unverified | Partially Collected | DF-020-E004 | The miss text appears inside the sheet. Q-006 is open. |
| `DF-020/DS-217/UI-218` | Notes only | Unverified | Partially Collected | DF-020-E004 | Implemented as a message in the sheet, not as a separate state. Q-006 is open. |
| `DF-020/DS-191` | Approve | Unverified | Partially Collected | DF-020-E003, DF-020-E007 | The store-gift form has time, occasion, message, locker and size. The message reaches only the store (F003). CF-020 is open. |
| `DF-020/DS-191/UI-149` | Notes only | Unverified | Partially Collected | DF-020-E003 | FAQ 18 matches the store path. CF-020 is open. |
| `DF-020/DS-218` | Approve | Unverified | Partially Collected | DF-020-E007, DF-020-E012 | The locker origin offers type, size, time and duration; the store origin fixes 120 minutes. |
| `DF-020/DS-218/UI-203` | Notes only | Unverified | Partially Collected | DF-020-E004 | After a match the flow continues to the origin's form. CF-020 is open. |
| `DF-020/DS-218/UI-241` | Approve | Unverified | Partially Collected | DF-020-E012 | Date, time and duration; the minutes label is not translated. |
| `DF-020/DS-218/UI-240` | Approve | Unverified | Partially Collected | DF-020-E012 | Gift type and size; the type labels are English in both languages. |
| `DF-020/DS-220` | Approve | Unverified | Partially Collected | DF-020-E007, DF-020-E008 | The confirm sheet lists the order, payment by CliQ or transfer after store approval, and Cancel or Place Gift Order. Payment rules are open under Q-002. The settings note describes the sender (F006). |
| `DF-020/DS-220/UI-237` | Approve | Unverified | Partially Collected | DF-020-E007 | Time, occasion and gift message; the message should reach the recipient (F003). |
| `DF-020/DS-220/UI-238` | Notes only | Unverified | Partially Collected | DF-020-E007 | The payment row depends on Q-002; the settings note uses the sender's settings (F006). |
| `DF-020/DS-220/UI-169` | Notes only | Unverified | Partially Collected | DF-020-E007 | Summary with items, delivery fee and total. Who pays which fee is open under Q-002. |
| `DF-020/DS-220/UI-179` | Notes only | Unverified | Partially Collected | DF-020-E007 | Variant of the summary. Q-002 is open. |
| `DF-020/DS-220/UI-236` | Approve | Unverified | Partially Collected | DF-020-E007 | Locker size with a product size hint. |
| `DF-020/DS-221` | Approve | Unverified | Partially Collected | DF-020-E007, DF-020-E009 | *Place Gift Order* creates the gift and sends it to the store. The store's busy or closed state is not checked (F009). |
| `DF-020/DS-221/UI-238` | Approve | Unverified | Partially Collected | DF-020-E007 | *Cancel* and *Place Gift Order* are present. |
| `DF-020/DS-192` | Notes only | Unverified | Partially Collected | DF-020-E003, DF-020-E009, DF-020-E010 | Implemented: the sender pays by transfer after store approval, and the recipient is told once the store confirms the receipt. Q-002 is open. |
| `DF-020/DS-192/UI-149` | Notes only | Unverified | Partially Collected | DF-020-E003 | FAQ 18 states payment after approval. Q-002 and CF-020 are open. |
| `DF-020/DS-193` | Notes only | Unverified | Partially Collected | DF-020-E003, DF-020-E006, DF-020-E012 | Size and recipient locker are required, and lockers are shown by name, but the server sends their addresses (F002). CF-020 and Q-006 are open. |
| `DF-020/DS-193/UI-149` | Notes only | Unverified | Partially Collected | DF-020-E003 | FAQ 19 matches; its step order differs slightly from the app. CF-020 is open. |
| `DF-020/DS-219` | Notes only | Unverified | Partially Collected | DF-020-E006, DF-020-E012 | Availability checks both lockers. The no-locker outcome and fallback are open under Q-006. The response carries recipient addresses (F002). |
| `DF-020/DS-219/UI-241` | Approve | Unverified | Partially Collected | DF-020-E012 | The time and duration feed the availability check. |
| `DF-020/DS-219/UI-242` | Notes only | Unverified | Partially Collected | DF-020-E006, DF-020-E012 | A tick or cross per leg; server reasons appear in English. Q-006 is open. |
| `DF-020/DS-194` | Approve | Unverified | Partially Collected | DF-020-E003, DF-020-E013, DF-020-E014 | Deposit, then the carrier's phone, as described. The server confirms without a photo or courier and tells the recipient at once (F008). CF-020 is open. |
| `DF-020/DS-194/UI-149` | Notes only | Unverified | Partially Collected | DF-020-E003 | FAQ 19 matches. CF-020 is open. |
| `DF-020/DS-222` | Approve | Unverified | Partially Collected | DF-020-E013, DF-020-E014 | The app opens the sender's compartment, then asks for confirmation; door closure is not read. |
| `DF-020/DS-222/UI-206` | Approve | Unverified | Partially Collected | DF-020-E014 | Open-locker page, then a confirm page. |
| `DF-020/UI-172` | Approve | Unverified | Partially Collected | DF-020-E002 | A related view: style creation exists, and a style identifies the user for lookup. Its link from this flow is unverified in the handoff. |
| `DF-020/UI-204` | Approve | Unverified | Partially Collected | DF-020-E001 | *Sent* tab with send options, as in the hub. |
| `DF-020/UI-243` | Approve | Unverified | Partially Collected | DF-020-E004 | Scan source choice with camera, gallery and phone. |
| `DF-020/UI-250` | Approve | Unverified | Partially Collected | DF-020-E007, DF-020-E012 | Store-gift message field and locker-gift note field. |
| `DF-020/DR-130` | Notes only | Unverified | Partially Collected | DF-020-E002, DF-020-E003 | Both origins are built and locker-only. Eligibility per origin is open under Q-006 and CF-020. |
| `DF-020/DR-184` | Approve | Unverified | Partially Collected | DF-020-E002, DF-020-E004, DF-020-E005 | Style or phone, as designed. The implementation also accepts a user ID, e-mail or name (F001). |
| `DF-020/DR-185` | Notes only | Unverified | Partially Collected | DF-020-E009, DF-020-E010 | Implemented as approval, transfer, receipt confirmation, delivery. Q-002 is open. |
| `DF-020/DR-186` | Approve | Unverified | Partially Collected | DF-020-E012, DF-020-E013, DF-020-E014 | Implemented, except that the carrier's phone is not required before confirmation (F008). |
| `DF-020/DR-197` | Approve | Unverified | Partially Collected | DF-020-E001 | *Received* comes first for new gifts or from a push; otherwise *Sent*. |
| `DF-020/DR-198` | Notes only | Unverified | Partially Collected | DF-020-E005, DF-020-E006 | Applied at availability, not at lookup. Whether any gift may reach a recipient without a locker is open under CF-020 and Q-006. |

## 15. Remaining limitations

- No DF-020 screen was reached in build 19. The app has no guest entry, and the emulator has no backend or test accounts, so runtime stopped at sign-in (RTB-E014). Every assessment is source-derived and stays *Unverified* until a non-production backend, two fictional customers with active lockers and a simulated test locker exist.
- Figma is unavailable (D06). The designed content of every UI item is known only from handoff titles and node IDs; no visual equivalence is claimed.
- The source declares build 16. The read-only inspection of build 19 (DF-020-E019) found the same gift API paths, the same store-gift text pieces and the same six gift strings, and no register-pending path. Code equivalence beyond these strings is not proven (D07).
- Configuration was not opened: the collection grace period, push enablement for gifts, the gift job schedules and the gift configuration values are unknown.
- Locker hardware was not exercised: door opening and closure, occupancy after the sender's hold completes, and the courier's pickup and drop-off (NS-20).
- Not traced: whether occupancy tracking prevents rebooking a compartment that still holds a gift; whether the sender's own order list exposes the recipient's phone number stored on a locker gift; whether a soft-deleted account is also inactive; the store's view of gift orders (DF-009); captain delivery details for gifts (DF-012); the relay legs (DF-016).

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 55 of 55 flow items and 3 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-020 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:55.240Z) |
| Native submission status | Submitted in the explorer and exported natively; 58 records in the flow export |
| Expected scoped decision items | 55 |
| Submitted scoped decision items | 55 |
| Approved count | 34 |
| Rejected count | 0 |
| Notes-only count | 21 |
| Linked questions answered | 2 (Q-002, Q-006) |
| Linked conflicts answered | 1 (CF-020) |
| Missing review items | 0 |
| Pending management decisions | CF-020, Q-002, Q-006 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `71004a9bc03403e1dbf97998d88c68cc932727b3ade775c7a184da1123b208b1`) |

### Submission summary

- **Overall engineering assessment.** The gift flow is well defined for both origins. The sender opens My Gifts or chooses "Send As Gift" in the cart, identifies the recipient by style or phone, then either completes a store checkout that the store approves before payment, or deposits an item from their own locker and names a carrier; the recipient sees new gifts first. The build 16 source implements both origins and delivers only to the recipient's locker. The entry, lookup, form, review, placement and deposit steps are approved as designed; the items that depend on recipient eligibility, payment and the gift destination remain open.
- **Main strengths.** a clear origin choice, a peer lookup by style or phone, server refusal of cash and home delivery for gifts, an idempotency key on locker-gift creation and a received-first hub with a surprise reveal.
- **Main concerns.** the lookup returns any account's user ID and name, including deactivated accounts (DF-020-F001); the availability responses give any registered sender the recipient's locker addresses, which the review proposes to rate Critical (DF-020-F002); the store-gift message never reaches the recipient (DF-020-F003); recipient notices are fixed English text (DF-020-F004) and announce arrival before the gift is in the locker (DF-020-F005); the confirm sheet shows the sender's own gift settings (DF-020-F006); locker-gift creation skips the recipient's gift settings (DF-020-F007); a locker gift is confirmed without proof or courier (DF-020-F008); store gifts skip the store's availability check (DF-020-F009); and any user can send gift notices to any user ID (DF-020-F010).
- **Remaining implementation risks.** no gift screen was observed in build 19 beyond the sign-in boundary, build 19 equivalence is unproven, compartment occupancy after a confirmed deposit was not traced and stored notification templates were not read.
- **Remaining business decisions.** Q-006 (which recipients each origin may serve, unregistered recipients and the no-locker fallback), Q-002 (payment method, when money is due and who pays the delivery fee or the courier) and CF-020 (whether a recipient locker is mandatory for both origins).
- **Recommended improvements.** keep the flow at Notes only until Q-006, Q-002 and CF-020 are decided. Correct DF-020-F001, DF-020-F002 and DF-020-F007 before release, because they expose personal data or bypass the recipient's consent, and retest both origins with fictional accounts on a non-production backend.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 5 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-020/DS-215` | Notes only | Approve | The origin choice and its routing are clear and do not depend on Q-006, which governs recipient eligibility at the later lookup and availability steps. |
| `DF-020/DS-216` | Notes only | Approve | The phone lookup is clear and independent of the open eligibility questions, which act after the match; the over-disclosure is an implementation defect (DF-020-F001). |
| `DF-020/DS-191` | Notes only | Approve | The step is clearly designed and CF-020 governs only the related help content; the undelivered message is an implementation defect (DF-020-F003). |
| `DF-020/DS-220` | Notes only | Approve | A review before placing the order is needed under every Q-002 option; Q-002 governs the payment content on UI-238, UI-169 and UI-179, which stay Notes only. |
| `DF-020/DS-194` | Notes only | Approve | The deposit and carrier step is clear and already approved as DR-186; CF-020 governs the destination and the help text rather than this step, and the missing proof is an implementation defect (DF-020-F008). |
