# DF-022 · Contact a vendor about a completed order: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a customer who has received a shop order contact the store directly by phone or WhatsApp to arrange a return or exchange. The platform takes no part in the outcome (DR-029). |
| Main users | Signed-in customers whose shop order is completed. The store receives the external contact. |
| Current implementation | On Order Details, a completed order in customer view shows a *Returns & Exchanges* card. The card offers *WhatsApp Vendor* and *Call Vendor* with the store's published number. The server sends that number only to the buyer of a completed order. The buttons work only inside the store's window, 48 hours by default, counted from the completion record. A tap hands off to the dialler or WhatsApp. Nothing is recorded, and the order stays completed. |
| Main observations | Source-derived only; nothing was observed in build 19. AC-1 is partly met: there is no labelled request action, and the card itself is the entry. AC-2 is met in the source. The card also appears on completed orders that have no store (DF-022-F001). An order completed through the CMS manual override has no usable window (DF-022-F002). Return contacts and outcomes are neither recorded nor counted (DF-022-F003). A daily job completes locker orders that were never collected after three days. This starts the window and blocks collection (DF-022-F004). At checkout, customers agree to a vendor return policy that is never published (DF-022-F005). The customer order-list endpoint returns any user's orders to any caller (DF-022-F006, an instance of SYS-F013). The order details endpoint itself is bound to the caller. No captain data reaches the customer on a completed order. |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). The source declares build 16, and equivalence with build 19 is not assumed (D07). Configuration files were not opened: the configured technical store ID, the date serialisation and timeouts are unknown. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 2 Approve, 0 Reject, 5 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for every item. The source reading is partly consistent for both steps and for the rule. Design: *Notes only* for every item until Q-008 (eligibility and refund ownership) and CF-017 (who records a return) are decided. UI-166 also has no defined navigation endpoint. Six findings: one Critical (DF-022-F006, an SYS-F013 instance), one High (DF-022-F004) and four Medium. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 2/2 · screen-at-step items 4/4 · rules 1/1 · acceptance criteria 2/2 · linked Q 1 · linked CF 1 · findings 6 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-022 · Contact a vendor about a completed order |
| Domain | Shopping and orders |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-022 · `local/workbooks/DF-022.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-022) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Contact a vendor about a completed order. |
| Business area | Shopping and orders |
| Actors | Primary: Customer · others: none |
| Trigger | Choose Request Return or Exchange on a completed order. |
| Preconditions | The customer is viewing an order marked completed. |
| Inputs | The selected completed order (ID or order number). The store's published contact number and return window, read from the server. |
| Outputs | A hand-off to the phone dialler or WhatsApp with the store's number. Implemented: no record is created and the order status does not change. |
| Completion condition | Customer reaches phone or WhatsApp contact information. |
| Upstream dependencies | None (ticket). Implemented dependency: the order must first reach COMPLETED through a completion path owned by another flow. These are the DF-012 hand-over, locker collection, receipt confirmation and two scheduled jobs (DF-022-E010). |
| Downstream handoffs | None (ticket). The conversation and any return or exchange take place outside the system. |
| Blocking decision | Branch · Q-008 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-248 shows the request action on a completed order. | Source: the *Returns & Exchanges* card appears inline on Order Details for a COMPLETED order in customer view. There is no separately labelled *Request Return or Exchange* action or screen; the card is the request surface. Runtime: open a fictional completed order on a non-production backend. | Partially Collected | DF-022-E002, DF-022-E003, DF-022-E004 |
| AC-2 | DS-197 presents phone and WhatsApp choices (UI-156). | Source: the card offers *WhatsApp Vendor* and *Call Vendor*, both built from the store's published number. WhatsApp needs an international number, and both need an active window. Runtime: the same order, with stores that have an international number, a local-only number and no number. | Partially Collected | DF-022-E003, DF-022-E004, DF-022-E006 |

### Current journey (As-Is)

Implemented in the build 16 source; not observed in build 19.

1. The signed-in customer opens My Orders (tabs *Shop orders*, *Receive*, *Send*) or the *Completed* tile on the locker dashboard, then taps an order.
2. Order Details loads `GET /api/v1/orders/{orderId}/details` and refreshes every 15 seconds while visible.
3. If the order is COMPLETED and the view is the customer's, the *Returns & Exchanges* card appears. An info button opens the platform-role statement.
4. The card shows the store's window (for example "Store policy: 48 hours") and a countdown, and enables *WhatsApp Vendor* and *Call Vendor* when a usable number exists and the window is active.
5. A tap opens the dialler or WhatsApp outside the app. The outcome is agreed off-platform, and nothing is recorded.

```mermaid
flowchart TD
  A["My Orders or the dashboard Completed tile"] --> B["Order Details, customer view"]
  B -->|"status COMPLETED"| C["Returns & Exchanges card"]
  B -->|"other status or vendor view"| X["No card"]
  C -->|"number present and window active"| D{"Channel"}
  C -->|"no number, window ended or unknown"| E["Buttons disabled with an explanation"]
  D -->|"Call Vendor"| F["Phone dialler, external"]
  D -->|"WhatsApp Vendor, international number only"| G["WhatsApp chat, external"]
  F --> H["Outcome agreed off-platform; order stays COMPLETED; nothing recorded"]
  G --> H
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-248 · Select Request Return or Exchange

| Field | Value |
|---|---|
| Actor | Customer. Implemented: the signed-in buyer of the order, in customer view. |
| User action | Select Request Return or Exchange — Completed order |
| Expected system response (Designed) | Completed order returns → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: My Orders (tabs *Shop orders*, *Receive*, *Send*) and the dashboard *Completed* tile list the customer's orders. A tap opens Order Details in customer view, except for a confirmed dispatch awaiting deposit and a QR receive order with a reservation, which open their own screens. The screen loads the order through `GET /api/v1/orders/{orderId}/details` and polls every 15 seconds while visible. When the status is COMPLETED and the view is not the vendor's, the *Returns & Exchanges* card is inserted with the store number and window fields. The card is the only return entry. No *Request Return or Exchange* label, button or screen exists in the app or its translations (DF-022-E001, DF-022-E002, DF-022-E004). The server refuses viewers other than the buyer, the store owner, the assigned captain, the dispatch recipient and administrators (DF-022-E005). The visibility rule has no order-type condition (DF-022-F001). |
| Source-derived reading | Partly consistent |
| Next state | The card with its window line and the *WhatsApp Vendor* and *Call Vendor* actions (DS-197), on the same screen |
| Alternative branches | An order push notification opens the same screen in customer view (DF-022-E001). A DELIVERED locker order shows no card until it is collected (DF-022-E002). An order completed by the daily job without collection shows the card (DF-022-F004). An order completed by the CMS manual override shows the card with the window unconfirmed (DF-022-F002). |
| Error scenarios | Implemented: a first-load failure shows an error view with an offline icon and *Retry*. A failed silent refresh keeps the content shown. A missing order ID gives the error state. Another user receives 403, and a guest token receives 401 (DF-022-E002, DF-022-E005). |
| Screens | UI-201 |
| Rules | DR-029 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-022-E001, DF-022-E002, DF-022-E004, DF-022-E005, DF-022-E010 |
| Findings | DF-022-F001, DF-022-F002, DF-022-F004 |
| Outstanding questions | Q-008: which completed orders are eligible, and from when the window runs. CF-017: who records the outcome. |

### DS-197 · Contact vendor via WhatsApp or phone

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Contact vendor via WhatsApp or phone — Return or exchange |
| Expected system response (Designed) | My Order and vendor contact completed-order context → Vendor returns contact panel contact options. The subsequent call or WhatsApp conversation is external. (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: both actions use only `vendorContactPhone`. The server fills it only for the buyer of a COMPLETED order, from the store's `contactPhone`. Implemented (declared in the code): "no account or support fallback", in contrast to DF-026-F007. A call needs 5 to 15 digits. WhatsApp needs a "+" international number and opens a `wa.me` link with no message text. Both buttons are enabled only while the window is active. The window length comes from the store (1 to 8760 hours, 48 by default since migration V159), counted from the first status-history entry whose `toStatus` is COMPLETED. The client counts down from the server's evaluation by monotonic time, not the device clock. A tap calls `launchUrl` in an external application, and a failure shows a snackbar. No API call is made and nothing is recorded (DF-022-E003, DF-022-E005, DF-022-E006, DF-022-E012). The number is never shown as visible text; it appears only in the tooltip and the screen-reader label. |
| Source-derived reading | Partly consistent |
| Next state | The external dialler or WhatsApp. The app stays on Order Details, and the order stays COMPLETED. |
| Alternative branches | No store number: "The store's contact number is currently unavailable", and both buttons disabled. Local-only number: call only, with "WhatsApp needs an international store number". Window ended: "The store's return or exchange contact window has ended", and both buttons disabled. Window unknown: "cannot be confirmed right now", and both buttons disabled. The info button opens the platform-role statement (DF-022-E003, DF-022-E004). |
| Error scenarios | Implemented: no dialler gives "Could not open the phone app"; WhatsApp missing gives "Could not open WhatsApp". A double tap is ignored while a launch is in progress. Unverified: offline behaviour after the hand-off belongs to the external app (DF-022-E003). |
| Screens | UI-156, UI-027 |
| Rules | DR-029 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-022-E003, DF-022-E004, DF-022-E005, DF-022-E006, DF-022-E012 |
| Findings | DF-022-F002, DF-022-F003, DF-022-F005 |
| Outstanding questions | Q-008: who decides and communicates the return, exchange or refund, and whether the window is a product rule. CF-017: who records the outcome after the contact. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-248 | UI-201 | Sites 2321:1024 | Completed order returns: Screen | Notes only | Unverified | Partially Collected | DF-022-E002, DF-022-E003 | Source-derived: no separate screen exists. The *Returns & Exchanges* card on Order Details is the return surface for a completed order. The handoff marks this transition as off-screen or unverified (Canvas annotation, note 2321:1133). Eligibility is open under Q-008. The node was not viewed (D06). |
| DS-197 | UI-156 | Design 5255:1222 | Vendor returns contact panel: Standalone action panel | Approve | Unverified | Partially Collected | DF-022-E003, DF-022-E004 | Source-derived: an inline card, not a standalone panel. It shows a title with an info button, the body "For returns or exchanges, please contact the vendor directly via WhatsApp or phone", the window line with a countdown in a live region, an explanation line when a channel is unavailable, and two full-width buttons. The window and its states are not in the handoff text. The design verdict waits for Q-008 and CF-017. |
| DS-197 | UI-027 | Design 5164:1097 | "My Order": tabs Shop orders / Receive / Send. order cards. "For returns or exchanges, please contact the vendor directly…": Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-022-E001, DF-022-E004 | Source-derived: My Orders has the tabs *Shop orders*, *Receive* and *Send*. The return text appears on Order Details for a completed order, not on the list or its cards. Whether the design means the list or the detail cannot be checked, because the reference image was not viewed (D06). |
| — | UI-166 | Sites 413:1444 | My orders list: Screen | Notes only | Unverified | Partially Collected | DF-022-E001 | No step or rule, and the handoff marks the navigation endpoint unverified. Source-derived: the customer list calls `/api/v1/users/{userId}/orders` (and `/by-statuses`). The server takes the user ID from the path with no caller check. Each item carries delivery addresses and recipient phone numbers (DF-022-F006; SYS-F013). The locker code, courier details and PIN in the other order-list endpoints are covered by DF-007-F002 and DF-008-E015. |

### Screen observations

No DF-022 screen was observed in build 19, so this review makes no visual or runtime claim. Source-derived points for the runtime pass:

- **Language.** Every card string exists in English and Arabic under the same keys (DF-022-E004).
- **Accessibility.** The window status is announced through a live region. The buttons carry the label and the number for screen readers. The number is not visible text and cannot be copied, so a customer on a device without telephony cannot read it (Unverified). Whether the tooltip shows on a disabled button is unverified.
- **Order reference.** The WhatsApp link opens a chat with no text, so the store must ask which order is meant (DF-022-E003; DF-022-R01).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-029 · For returns or exchanges on shop orders the customer contacts the vendor directly by WhatsApp or phone.

| Field | Value |
|---|---|
| Requirement | For returns or exchanges on shop orders the customer contacts the vendor directly by WhatsApp or phone. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Customer and vendor; when Customer wants to return or exchange a completed shop order |
| Enforced at | Client: card visibility, channel availability and window gating. Server: the store number and window are sent only to the buyer of a COMPLETED order. |
| Implementation behaviour | Implemented: phone and WhatsApp contact with the store's published number, inside a store window (48 hours by default) counted from the completion record. There is no compiled fallback. The card states that 3LABABEE "is not responsible for or involved in the return or exchange process". Nothing is recorded (DF-022-E003, DF-022-E005, DF-022-E006). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | The vendor view never shows the card. A store without a number, a local-only number, and an ended or unknown window disable one or both channels. Implemented without a design basis: completed orders that have no store also show the card (DF-022-F001). |
| Consistency | Consistent with the payment model. Money goes from the customer to the store directly, and the code declares that the platform "holds no funds and will not issue refunds" for externally settled payments (DF-022-E008). Partly consistent with "shop orders" (DF-022-F001). In conflict with the *Returned* counter designed for the vendor dashboard (CF-017; DF-009 DR-034). The checkout note promises a vendor policy that is never shown (DF-022-F005). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-022-E003, DF-022-E005, DF-022-E006, DF-022-E008, DF-022-E013 |
| Rationale | The rule's own product decision, which completed orders are eligible, is open under Q-008. CF-017 leaves undecided who records the outcome. Until both are decided, the rule cannot be approved. |
| Findings | DF-022-F001, DF-022-F003, DF-022-F005 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Intended (DR-029): the store owns returns. Implemented: this matches the direct-payment model and the platform-role statement on the card. Implemented (declared in the code): the 48-hour default is "the approved 48-hour policy" (V159, Trello #508); whether the decision-maker approved it is unverified. At checkout, customers agree to "the vendor's return & refund policy", which no store can publish, and the *Refund policy* page holds filler text. Returns are not counted, so store quality is invisible to the business. | DF-022-E006, DF-022-E008, DF-022-E013 | DF-022-F003, DF-022-F005, DF-022-R02 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | It depends on completion paths owned by DF-012 and the locker collection flow. One of them completes locker orders without collection (DF-022-F004). The card is not limited to shop orders (DF-022-F001). The vendor dashboard has no *Returned* row while the design has one (CF-017; DF-009 DR-034). Refunds before completion have no state (DF-007-F003, DF-008-F001; Q-007). Designed: the return text is on My Order (UI-027); Implemented: it is on Order Details. | DF-022-E001, DF-022-E002, DF-022-E008, DF-022-E010, DF-022-E011 | DF-022-F001, DF-022-F004 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Implemented: one card with explicit states (active with countdown, ended, unconfirmed, no number, local-only number), bilingual strings, and a live region for the countdown. Friction: there is no visible or copyable number, the WhatsApp chat starts without the order reference, and nothing confirms afterwards that the store was contacted. | DF-022-E003, DF-022-E004 | DF-022-R01 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Implemented: the details endpoint is bound to the caller (401 and 403). The window is server-owned and monotonic on the client. The number is sent only to the buyer of a completed order, and no captain data appears once the assignment is closed. Defects: the legacy admin status tools bypass the terminal guard and write wrong history (DF-022-F002). The 2 AM job ignores locker collection (DF-022-F004). The order list trusts the path user ID (DF-022-F006; SYS-F013). The server still returns the number after the window ends, so the client enforces the window. The bare `GET /api/v1/orders/{id}` has no viewer check (SYS-F013), but the app does not call it and it carries no store number. | DF-022-E001, DF-022-E005, DF-022-E006, DF-022-E009, DF-022-E010 | DF-022-F002, DF-022-F004, DF-022-F006 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | No record of contacts or outcomes exists (DF-022-F003). The window is editable only through the API, with no CMS page and nothing in the vendor app (SYS-F004 already lists DF-022). A store's number change is not reviewed. The CMS can edit the number and has a "Refund processing (days)" setting and a REFUNDED badge, but no refund action. The deactivated or rejected state of a store does not hide its number. | DF-022-E006, DF-022-E007, DF-022-E008, DF-022-E012 | DF-022-F003, DF-022-R01 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Proposed: a vendor-recorded outcome on the completed order, counted as *Returned* and visible in the CMS, plus a WhatsApp message prefilled with the order number. Proposed: publish each store's return policy before purchase and on the card. | DF-022-E003, DF-022-E012, DF-022-E013 | DF-022-R01, DF-022-R02 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry, so runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-022). Customer order details sit behind sign-in, and no DF-022 screen was reached. |
| Entry point | Signed-in customer → My Orders (*Shop orders* tab) or the locker dashboard *Completed* tile → a completed order → Order Details → *Returns & Exchanges* card. Also from an order push notification. |
| Evidence still needed | An approved non-production backend. A fictional customer with completed test orders of each kind: shop order handed over, shop order collected from a locker, store gift, dispatch, QR receive. Fictional stores with an international number, a local-only number and no number. On test data only: one order completed through the CMS manual override and one left uncollected in a locker past three days. A device without WhatsApp and one without telephony. English and Arabic, and a screen-reader pass. No call or message to any real number. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-248 | Figma | Unverified: Figma unavailable (D06); node Sites 2321:1024 and note 2321:1133 kept | — | — | — | — |
| DS-248 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-248 | Flutter | [`onCompletedTap` locker_dashboard_screen.dart:375-388](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L375-L388) | `onCompletedTap` | 375-388 | The *Completed* tile opens the order list filtered to COMPLETED | DF-022-E001 |
| DS-248 | Flutter | [`_MyOrdersFilterTabs` vendor_orders_screen.dart:285-296](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/vendor_orders_screen.dart#L285-L296) | `_MyOrdersFilterTabs` | 285-296 | My Orders tabs: Shop orders, Receive, Send | DF-022-E001 |
| DS-248 | Flutter | [`kShopOrderTypes` my_orders_tabs.dart:12-23](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/my_orders_tabs.dart#L12-L23) | `kShopOrderTypes` | 12-23 | Shop types STANDARD, EXPRESS, GIFT, SCHEDULED; Receive LOCKER_QR; Send USER_LOCKER_DISPATCH | DF-022-E001 |
| DS-248 | Flutter | [`openOrderTile` order_widget.dart:41-152](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_orders/widget/order_widget.dart#L41-L152) | `openOrderTile` | 41-152 | Tile routing: deposit and QR screens for two cases, Order Details otherwise | DF-022-E001 |
| DS-248 | Flutter | [`openCustomerOrderDetail` customer_order_flow.dart:125-186](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/customer_order_flow.dart#L125-L186) | `openCustomerOrderDetail` | 125-186 | Dashboard tiles open details in customer view | DF-022-E001 |
| DS-248 | Flutter | [`_openOrderDetail` notification_navigation.dart:451-462](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L451-L462) | `_openOrderDetail` | 451-462 | A push opens Order Details in customer view | DF-022-E001 |
| DS-248 | Flutter | [`orderDetailsScreen` app_router.dart:703-719](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L703-L719) | `orderDetailsScreen` | 703-719 | Route builds the bloc and the screen | DF-022-E001 |
| DS-248 | Flutter | [`_onInitOrderDetails` order_details_bloc.dart:220-241](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L220-L241) | `_onInitOrderDetails` | 220-241 | UUID or order number; a missing ID gives the error state | DF-022-E002 |
| DS-248 | Flutter | [`_readOrder` order_details_bloc.dart:324-408](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L324-L408) | `_readOrder` | 324-408 | Load; offline detection; a silent refresh failure keeps the content | DF-022-E002 |
| DS-248 | Flutter | [`_pollInterval` order_details_screen.dart:269-297](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L269-L297) | `_pollInterval` | 269-297 | 15-second refresh while visible | DF-022-E002 |
| DS-248 | Flutter | [`showsReturnExchangeDisclaimer` order_details_screen.dart:159-171](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L159-L171) | `showsReturnExchangeDisclaimer` | 159-171 | Card inserted with the number and window fields | DF-022-E002 |
| DS-248 | Flutter | [`showsReturnExchangeDisclaimer` order_return_disclaimer.dart:8-14](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/order_return_disclaimer.dart#L8-L14) | `showsReturnExchangeDisclaimer` | 8-14 | Customer view and COMPLETED only; no order-type check | DF-022-E002 |
| DS-248 | Flutter | [`DELIVERED` order_return_disclaimer.dart:1-7](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/order_return_disclaimer.dart#L1-L7) | `DELIVERED` | 1-7 | Declared: a DELIVERED locker order is still waiting to be collected | DF-022-E002 |
| DS-248 | Flutter | [`_OrderDetailsErrorView` order_details_screen.dart:368-418](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L368-L418) | `_OrderDetailsErrorView` | 368-418 | Error view with an offline icon and *Retry* | DF-022-E002 |
| DS-248 | API | [`getOrderById` alababee_api.dart:931-934](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L931-L934) | `getOrderById` | 931-934 | `GET v1/orders/{orderId}/details` | DF-022-E002 |
| DS-248 | Backend | [`getOrderDetails` OrderController.kt:248-278](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L248-L278) | `getOrderDetails` | 248-278 | Viewer taken from the token; admin from authorities | DF-022-E005 |
| DS-248 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | 401 for a guest or non-user principal | DF-022-E005 |
| DS-248 | Backend | [`ForbiddenException` OrderService.kt:1223-1227](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1223-L1227) | `ForbiddenException` | 1223-1227 | Only admin, buyer, store owner, captain or recipient may read | DF-022-E005 |
| DS-248 | Backend | [`autoCompleteDeliveredOrders` OrderScheduler.kt:60-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduler.kt#L60-L65) | `autoCompleteDeliveredOrders` | 60-65 | Daily job at 2 AM | DF-022-E010 |
| DS-248 | Backend | [`autoCompleteOldDeliveredOrders` OrderScheduler.kt:171-190](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduler.kt#L171-L190) | `autoCompleteOldDeliveredOrders` | 171-190 | Completes every DELIVERED order older than 3 days; no collection check | DF-022-E010 |
| DS-248 | Backend | [`requiresCollection` OrderScheduledJobs.kt:138-143](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduledJobs.kt#L138-L143) | `requiresCollection` | 138-143 | The other backstop skips locker orders and declares why | DF-022-E010 |
| DS-248 | Backend | [`isCompletedOnHandover` CaptainOrderService.kt:651-659](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L651-L659) | `isCompletedOnHandover` | 651-659 | A locker delivery stops at DELIVERED; a hand-over completes | DF-022-E010 |
| DS-248 | Backend | [`ORDER_ALREADY_COLLECTED` LockerCollectionRules.kt:89-95](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/LockerCollectionRules.kt#L89-L95) | `ORDER_ALREADY_COLLECTED` | 89-95 | Collection refused once the order is COMPLETED | DF-022-E010 |
| DS-248 | Backend | [`complete` OrderCompletionRules.kt:52-56](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/OrderCompletionRules.kt#L52-L56) | `complete` | 52-56 | Shared completion writes `completedAt` and a history row | DF-022-E010 |
| DS-248 | Backend | [`userConfirmReceipt` OrderWorkflowService.kt:599-631](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L599-L631) | `userConfirmReceipt` | 599-631 | Customer receipt confirmation completes the order | DF-022-E010 |
| DS-248 | Backend | [`recordCollection` OrderLockerPickupService.kt:160-166](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/OrderLockerPickupService.kt#L160-L166) | `recordCollection` | 160-166 | Collection completes the hold, which cascades the order to COMPLETED | DF-022-E010 |
| DS-248 | Backend | [`lockerQrVendorId` UserDispatchService.kt:53](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L53) | `lockerQrVendorId` | 53 | Dispatch orders carry a configured technical store ID | DF-022-E011 |
| DS-248 | Backend | [`lockerQrVendorId` PersonalGiftService.kt:57](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/gifts/service/PersonalGiftService.kt#L57) | `lockerQrVendorId` | 57 | Personal gifts carry the same configured ID | DF-022-E011 |
| DS-248 | Backend | [`lockerQrVendorId` QrOrderService.kt:86](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/recieveOrder/service/QrOrderService.kt#L86) | `lockerQrVendorId` | 86 | QR receive orders carry the same configured ID | DF-022-E011 |
| DS-197 | Figma | Unverified: Figma unavailable (D06); nodes Design 5255:1222 and Design 5164:1097 kept | — | — | — | — |
| DS-197 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-197 | Flutter | [`ReturnExchangeCard` return_exchange_card.dart:16-38](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/return_exchange_card.dart#L16-L38) | `ReturnExchangeCard` | 16-38 | Card inputs: number, window hours, expiry, evaluation time, availability | DF-022-E003 |
| DS-197 | Flutter | [`vendorReturnWhatsAppUri` return_exchange_card.dart:148-209](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/return_exchange_card.dart#L148-L209) | `vendorReturnWhatsAppUri` | 148-209 | Each button needs its link, no launch in progress and an active window | DF-022-E003 |
| DS-197 | Flutter | [`launchUrl` return_exchange_card.dart:108-130](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/return_exchange_card.dart#L108-L130) | `launchUrl` | 108-130 | External launch; snackbar on failure; no API call | DF-022-E003 |
| DS-197 | Flutter | [`_showPolicy` return_exchange_card.dart:132-146](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/return_exchange_card.dart#L132-L146) | `_showPolicy` | 132-146 | Info dialog with the platform-role statement | DF-022-E003 |
| DS-197 | Flutter | [`order_return_contact_missing` return_exchange_card.dart:274-292](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/return_exchange_card.dart#L274-L292) | `order_return_contact_missing` | 274-292 | Explanation line for no number or a local-only number | DF-022-E003 |
| DS-197 | Flutter | [`liveRegion` return_exchange_card.dart:303-330](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/return_exchange_card.dart#L303-L330) | `liveRegion` | 303-330 | Window line announced as a live region | DF-022-E003 |
| DS-197 | Flutter | [`_policyLabel` return_exchange_card.dart:370-388](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/return_exchange_card.dart#L370-L388) | `_policyLabel` | 370-388 | Active, ended and unconfirmed states | DF-022-E003 |
| DS-197 | Flutter | [`excludeSemantics` return_exchange_card.dart:420-427](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/return_exchange_card.dart#L420-L427) | `excludeSemantics` | 420-427 | Number only in the tooltip and screen-reader label | DF-022-E003 |
| DS-197 | Flutter | [`vendorReturnCallUri` vendor_return_contact.dart:3-23](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_return_contact.dart#L3-L23) | `vendorReturnCallUri` | 3-23 | Published number only, no fallback; 5 to 15 digits; WhatsApp needs "+" | DF-022-E003 |
| DS-197 | Flutter | [`availability` return_exchange_policy.dart:1-51](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/return_exchange_policy.dart#L1-L51) | `availability` | 1-51 | Server instants; monotonic countdown; no device clock | DF-022-E003 |
| DS-197 | Flutter | [`vendorContactPhone` order_response.dart:132-138](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/order/order_response.dart#L132-L138) | `vendorContactPhone` | 132-138 | Client model for the number and window fields | DF-022-E002 |
| DS-197 | Flutter | [`order_return_exchange_body` en.json:3339-3340](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3339-L3340) | `order_return_exchange_body` | 3339-3340 | Title and platform-role statement | DF-022-E004 |
| DS-197 | Flutter | [`order_return_contact_missing` en.json:3381-3391](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3381-L3391) | `order_return_contact_missing` | 3381-3391 | Card body, buttons and state messages | DF-022-E004 |
| DS-197 | Backend | [`vendorContactPhone` OrderService.kt:1251-1258](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1251-L1258) | `vendorContactPhone` | 1251-1258 | Number and window only for the buyer of a COMPLETED order | DF-022-E005 |
| DS-197 | Backend | [`vendorContactPhone` OrdersDto.kt:264-277](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dto/OrdersDto.kt#L264-L277) | `vendorContactPhone` | 264-277 | Declared: public store contact, never an owner's personal phone | DF-022-E005 |
| DS-197 | Backend | [`CLOSED_STATUSES` CustomerDeliveryContactService.kt:106-117](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CustomerDeliveryContactService.kt#L106-L117) | `CLOSED_STATUSES` | 106-117 | No delivery-partner contact after completion | DF-022-E005 |
| DS-197 | Backend | [`evaluate` OrderReturnExchangePolicy.kt:11-39](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderReturnExchangePolicy.kt#L11-L39) | `evaluate` | 11-39 | Window from the first `toStatus` COMPLETED row plus the store's hours | DF-022-E006 |
| DS-197 | Backend | [`returnExchangeWindowHours` Product.kt:281-282](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L281-L282) | `returnExchangeWindowHours` | 281-282 | Store window field | DF-022-E006 |
| DS-197 | Backend | [`contactPhone` Product.kt:194](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L194) | `contactPhone` | 194 | Store contact number, nullable | DF-022-E006 |
| DS-197 | Migration | [`return_exchange_window_hours` V159__provider_return_exchange_window.sql:1-7](../../local/source/3lababee-new/src/main/resources/db/migration/V159__provider_return_exchange_window.sql#L1-L7) | `return_exchange_window_hours` | 1-7 | Default 48, range 1 to 8760; declared as the approved policy | DF-022-E006 |
| DS-197 | Backend | [`returnExchangeWindowHours` ProviderService.kt:373-374](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L373-L374) | `returnExchangeWindowHours` | 373-374 | Store update sets the number and the window | DF-022-E006 |
| DS-197 | Backend | [`requiresAdminReview` ProviderSensitiveFieldPolicy.kt:14-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderSensitiveFieldPolicy.kt#L14-L37) | `requiresAdminReview` | 14-37 | A number change does not trigger review | DF-022-E006 |
| DS-197 | Backend | [`findProviderById` ProviderRepository.kt:216-221](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderRepository.kt#L216-L221) | `findProviderById` | 216-221 | No active-store filter | DF-022-E006 |
| DS-197 | Flutter | [`phoneController` basic_information_view.dart:195-205](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/views/basic_information_view.dart#L195-L205) | `phoneController` | 195-205 | Vendor registration collects a generic "phone number" | DF-022-E006 |
| DS-197 | CMS | [`updateProvider` shop-admin.service.ts:337-345](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/shop-admin.service.ts#L337-L345) | `updateProvider` | 337-345 | CMS store edit saves through `PUT /api/v1/providers/{id}` | DF-022-E007 |
| — | Backend | [`getUserOrdersByStatuses` UserOrderListController.kt:177-232](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/UserOrderListController.kt#L177-L232) | `getUserOrdersByStatuses` | 177-232 | UI-166 list: user ID from the path, no caller check | DF-022-E001 |
| — | Backend | [`mapToOrderSummary` UserOrderListService.kt:140-183](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/UserOrderListService.kt#L140-L183) | `mapToOrderSummary` | 140-183 | List items carry address, recipient name and phone | DF-022-E001 |
| — | Backend | [`getOrder` OrderController.kt:222-246](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L222-L246) | `getOrder` | 222-246 | Bare read with no viewer check (SYS-F013); not called by the app | DF-022-E005 |
| — | Backend | [`addStatusHistory` OrdersEntity.kt:325-350](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L325-L350) | `addStatusHistory` | 325-350 | Central terminal guard; declares that no path, admin included, may reactivate | DF-022-E008 |
| — | Backend | [`isTerminal` OrderEnums.kt:60-69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrderEnums.kt#L60-L69) | `isTerminal` | 60-69 | COMPLETED is terminal; no RETURNED status | DF-022-E008 |
| — | Backend | [`PAYMENT_CONFIRMED_EXTERNALLY` OrderEnums.kt:143-153](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrderEnums.kt#L143-L153) | `PAYMENT_CONFIRMED_EXTERNALLY` | 143-153 | Declared: the platform holds no funds and will not refund | DF-022-E008 |
| — | Backend | [`refundPayment` PaymentService.kt:114-123](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/payment/PaymentService.kt#L114-L123) | `refundPayment` | 114-123 | Refund stub with no callers | DF-022-E008 |
| — | Flutter | [`TIMED_OUT` vendor_dashboard_bloc.dart:138-149](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/bloc/vendor_dashboard_bloc.dart#L138-L149) | `TIMED_OUT` | 138-149 | Dashboard counts delivered, cancelled and failed; no returned | DF-022-E008 |
| — | Backend | [`updateOrderStatusManually` OrderAdminService.kt:45-107](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderAdminService.kt#L45-L107) | `updateOrderStatusManually` | 45-107 | History `fromStatus` and `toStatus` both CANCELLED; status copied past the guard | DF-022-E009 |
| — | Backend | [`updateOrderStatusManually` OrderAdminController.kt:60-89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderAdminController.kt#L60-L89) | `updateOrderStatusManually` | 60-89 | Admin-only; the admin ID comes from the request | DF-022-E009 |
| — | CMS | [`manualStatusUpdate` orders.service.ts:411-423](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/orders.service.ts#L411-L423) | `manualStatusUpdate` | 411-423 | CMS force-cancel and manual override calls | DF-022-E009 |
| — | CMS | [`ORDER_STATUSES` page.tsx:1532-1550](../../local/source/3lababee-cms-portal-only/src/app/dashboard/admin/orders/page.tsx#L1532-L1550) | `ORDER_STATUSES` | 1532-1550 | *Manual override* offers every status | DF-022-E009 |
| — | Flutter | [`OrderReturnPolicyNote` order_return_policy_note.dart:6-13](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/order_return_policy_note.dart#L6-L13) | `OrderReturnPolicyNote` | 6-13 | Checkout note: the customer agrees to the vendor's policy | DF-022-E013 |
| — | Flutter | [`Lorem` refund_policy_screen.dart:24-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/refund_policy/refund_policy_screen.dart#L24-L37) | `Lorem` | 24-37 | *Refund policy* page holds filler text | DF-022-E013 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Locker order delivered but not yet collected | DS-248 | Precondition | Source-derived | Not designed. Implemented (declared in the code): nothing can be returned before receipt | No card while DELIVERED; it appears once collection completes the order | Partially Collected | DF-022-E002, DF-022-E010 | — |
| NS-2 Locker order left uncollected for three days | DS-248 | State transition | Source-derived | Implemented (declared in the code): only collection completes a locker order | The 2 AM job completes it. Collection is refused, the card appears and the window starts | Verified | DF-022-E010 | DF-022-F004 |
| NS-3 The store opens the same order | DS-248 | Permission | Source-derived | Not designed | No card in vendor view | Partially Collected | DF-022-E002 | — |
| NS-4 Another signed-in user opens the order details | DS-248 | Permission | Source-derived | Proposed (security baseline): refused | 403 from the viewer check | Partially Collected | DF-022-E005 | — |
| NS-5 Guest token on the details endpoint | DS-248 | Permission | Source-derived | Proposed (security baseline): refused | 401 from the argument resolver | Partially Collected | DF-022-E005 | — |
| NS-6 Any token on the bare order read | — | Permission | Source-derived | Proposed (security baseline): refused | Returned without a viewer check, but without the store number; the app does not call it (SYS-F013) | Partially Collected | DF-022-E005 | — |
| NS-7 Any token lists another user's orders (UI-166) | — | Permission | Source-derived | Proposed (security baseline): refused | Summaries with addresses and recipient phones are returned | Verified | DF-022-E001 | DF-022-F006 |
| NS-8 Load fails or the device is offline | DS-248 | Offline | Source-derived | The user can retry | Error view with an offline icon and *Retry*; a silent refresh failure keeps the content | Partially Collected | DF-022-E002 | — |
| NS-9 Request times out | DS-248 | Timeout | Source-derived | The user can retry | The same error branch; the timeout value lives in configuration that was not read | Partially Collected | DF-022-E002 | — |
| NS-10 Order completed through the CMS manual override | DS-248 | Data integrity | Source-derived | Designed (DR-029): contact is available on a completed order | "Window cannot be confirmed"; both buttons disabled | Verified | DF-022-E006, DF-022-E009 | DF-022-F002 |
| NS-11 Completed order with no store (dispatch, personal gift, QR receive) | DS-248 | Precondition | Source-derived | Designed (DR-029): shop orders only | Card shown; the number is the technical store's, if any (configuration not read) | Verified | DF-022-E002, DF-022-E011 | DF-022-F001 |
| NS-12 Store has no contact number | DS-197 | Data | Source-derived | Not designed | "The store's contact number is currently unavailable"; both buttons disabled; no fallback | Partially Collected | DF-022-E003, DF-022-E004 | — |
| NS-13 Store number is local-only | DS-197 | Validation | Source-derived | Not designed | Call enabled; WhatsApp disabled with an explanation | Partially Collected | DF-022-E003 | — |
| NS-14 Window has ended | DS-197 | Timing | Source-derived | Not designed: the window is not in the handoff | Message shown and both buttons disabled; the number is still in the response | Partially Collected | DF-022-E003, DF-022-E006 | — |
| NS-15 Store deactivated or rejected after the order | DS-197 | Data | Source-derived | Not designed | Number still shown: the store lookup has no active filter | Partially Collected | DF-022-E006 | — |
| NS-16 Store record removed | DS-197 | Data | Source-derived | Not designed | No number and no window: "cannot be confirmed", buttons disabled. Whether stores are ever deleted is unverified | Partially Collected | DF-022-E006 | — |
| NS-17 No dialler, or WhatsApp not installed | DS-197 | Device | Source-derived | Not designed | Snackbar "Could not open the phone app" or "Could not open WhatsApp" | Partially Collected | DF-022-E003, DF-022-E004 | — |
| NS-18 Device offline at the hand-off | DS-197 | Offline | Unverified | Not designed | The external app handles it; the card does nothing further | Partially Collected | DF-022-E003 | — |
| NS-19 Double tap on a button | DS-197 | Concurrency | Source-derived | One launch | A second tap is ignored while a launch is in progress | Partially Collected | DF-022-E003 | — |
| NS-20 Device clock changed | DS-197 | Timing | Source-derived | Not designed | Countdown unaffected: server instants and monotonic elapsed time | Partially Collected | DF-022-E003 | — |
| NS-21 Store changes its number after the order | DS-197 | Data | Source-derived | Not designed | The next load shows the new number; the change is not reviewed | Partially Collected | DF-022-E006 | — |
| NS-22 Customer wants to cancel or get a refund after completion | DS-197 | Business rule | Source-derived | Open (Q-008) | No customer path: COMPLETED is terminal and there is no RETURNED status. The refund stub is uncalled. Admin force-cancel can still cancel a completed order with no refund record | Verified | DF-022-E008, DF-022-E009 | DF-022-F003 |

## 10. Evidence register

RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and cited above as the access boundary only.

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-022-E001 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart:375-388`; `lib/presentation/screens/vendor_flow/vendor_orders/vendor_orders_screen.dart:285-296`; `lib/utils/my_orders_tabs.dart:12-23`; `lib/presentation/screens/vendor_flow/vendor_orders/widget/order_widget.dart:41-152`; `lib/utils/customer_order_flow.dart:16-17, 125-186`; `lib/application/notification_navigation.dart:451-462`; `lib/application/app_router.dart:670-719`; `lib/data/api_services/alababee_api.dart:964-979`. Backend: `main/order/controller/UserOrderListController.kt:18, 177-232`; `main/order/service/UserOrderListService.kt:140-183` | 2026-12-24 | Yes | DS-248, UI-027, UI-166, DF-022-F006 |
| DF-022-E002 | Source citation | Flutter, API | Mobile: `lib/presentation/screens/order_details/order_details_screen.dart:93-106, 159-171, 269-297, 368-418`; `lib/utils/order_return_disclaimer.dart:1-14`; `lib/presentation/screens/order_details/bloc/order_details_bloc.dart:220-241, 324-408`; `lib/domain/usecases/order/get_order_use_case.dart:8-16`; `lib/data/repository/order/order_repository_imp.dart:22-31`; `lib/data/api_services/alababee_api.dart:931-934`; `lib/data/models/responses/order/order_response.dart:132-138`; `lib/data/models/responses/order/order_response.g.dart:112-113` | 2026-12-24 | Yes | DS-248, UI-201, AC-1, DF-022-F001 |
| DF-022-E003 | Source citation | Flutter, device | Mobile: `lib/presentation/screens/order_details/widgets/return_exchange_card.dart:16-38, 108-146, 148-209, 274-292, 303-330, 370-388, 420-427`; `lib/utils/vendor_return_contact.dart:3-23`; `lib/utils/delivery_contact.dart:12-28, 50-68`; `lib/utils/return_exchange_policy.dart:1-51` | 2026-12-24 | Yes | DS-197, UI-156, UI-201, DR-029, AC-1, AC-2, DF-022-F002, DF-022-F003 |
| DF-022-E004 | Source citation and search | Flutter | Mobile: `assets/translations/en.json:474, 1161, 3339-3340, 3381-3391`, with the same keys in `assets/translations/ar.json`. Search: no *Request Return or Exchange* label or action in `lib` or the English translations | 2026-12-24 | Yes | DS-248, DS-197, UI-156, UI-027, AC-1, AC-2 |
| DF-022-E005 | Source citation | Backend | Backend: `main/order/controller/OrderController.kt:222-278`; `main/config/CurrentUserIdArgumentResolver.kt:28-37`; `main/order/service/OrderService.kt:1189-1192, 1209-1316`; `main/order/dto/OrdersDto.kt:212-213, 264-277`; `main/order/dto/OrderStatusHistoryDto.kt:11-20`; `main/order/deliveryflow/service/CaptainHandoverRules.kt:31-35`; `main/order/deliveryflow/service/CustomerDeliveryContactService.kt:106-117` | 2026-12-24 | Yes | DS-248, DS-197, DR-029, DF-022-F001 |
| DF-022-E006 | Source citation | Backend, migration, Flutter | Backend: `main/order/service/OrderReturnExchangePolicy.kt:11-39`; `main/shops/domain/product/entity/Product.kt:194, 281-282, 316-317`; `main/shops/services/provider/ProviderService.kt:373-374`; `main/shops/domain/provider/dto/ProviderCrudDto.kt:183-186`; `main/shops/services/provider/ProviderSensitiveFieldPolicy.kt:14-37`; `main/shops/repo/provider/ProviderRepository.kt:216-221`. Resources: `db/migration/V159__provider_return_exchange_window.sql:1-7`. Mobile: `lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart:469`; `.../complete_profile/views/basic_information_view.dart:195-205`; `.../update_profile/bloc/update_profile_bloc.dart:304-306` | 2026-12-24 | Yes: no contact value recorded | DS-197, UI-156, DR-029, AC-2, DF-022-F002 |
| DF-022-E007 | Source citation and search | CMS | CMS: the store edit page under `src/app/dashboard/shop/providers/` (provider ID segment) `edit/page.tsx:21-44, 52-93`; `src/infrastructure/services/shop-admin.service.ts:98-99, 337-345`. Search: CMS `src` for `returnExchange`, `return_exchange` and `returnWindow` found nothing | 2026-12-24 | Yes | DS-197, DR-029 |
| DF-022-E008 | Source citation and search | Backend, Flutter, CMS | Backend: `main/order/domain/OrderEnums.kt:49-50, 60-69, 133-154`; `main/order/domain/OrdersEntity.kt:325-350`; `main/order/service/payment/PaymentService.kt:114-123`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:104-107`; `main/order/config/OrderProperties.kt:123`. Mobile: `lib/presentation/screens/vendor_flow/vendor_dashboard/bloc/vendor_dashboard_bloc.dart:138-149`; `.../vendor_dashboard/widget/completed_orders_list.dart:103-150`. CMS: `src/app/dashboard/settings/app-configs/page.tsx:382`. Search: no caller of `refundPayment`; no RETURNED order status | 2026-12-24 | Yes | DR-029, DF-022-F003 |
| DF-022-E009 | Source citation | Backend, CMS | Backend: `main/order/controller/OrderAdminController.kt:32-57, 60-89`; `main/order/service/OrderAdminService.kt:45-73, 78-107`; `main/order/domain/OrderStatusHistory.kt:34-47`. CMS: `src/infrastructure/services/orders.service.ts:55, 411-423`; `src/app/dashboard/admin/orders/page.tsx:229-232, 445-466, 1358-1388, 1532-1550` | 2026-12-24 | Yes | DS-248, DS-197, DF-022-F002 |
| DF-022-E010 | Source citation | Backend | Backend: `main/order/service/scheduled/OrderScheduler.kt:60-65, 171-190`; `main/order/repository/OrdersRepo.kt:460-463`; `main/order/service/scheduled/OrderScheduledJobs.kt:116-150`; `main/order/deliveryflow/service/CaptainOrderService.kt:638-659`; `main/order/pickup/OrderCompletionRules.kt:52-56`; `main/order/service/OrderWorkflowService.kt:599-631`; `main/order/pickup/OrderLockerPickupService.kt:160-184`; `main/order/pickup/LockerCollectionRules.kt:89-95`; `main/order/deliveryflow/admin/service/DeliveryExceptionSpecifications.kt:73` | 2026-12-24 | Yes | DS-248, DF-022-F004 |
| DF-022-E011 | Source citation | Backend | Backend: `main/order/dispatch/UserDispatchService.kt:53, 196`; `main/gifts/service/PersonalGiftService.kt:57, 195`; `main/order/recieveOrder/service/QrOrderService.kt:86, 1394` (configured technical store ID; value not read) | 2026-12-24 | Yes: no configuration value recorded | DS-248, DF-022-F001 |
| DF-022-E012 | Search | Flutter, API, Backend, migration, CMS | Terms (case-sensitive in backend): `returnExchange`, `ReturnRequest`, `return_request`, `RETURNED`, `ExchangeRequest`; mobile `returnExchange`, `return_exchange`, `order_return`, `requestReturn`; CMS `returnExchange`, `return_exchange`, `returnWindow`. Results: only the window fields (`OrdersDto.kt:272-277`, `OrderReturnExchangePolicy.kt`), migration V159, the card files, and an unrelated dispatch guest step (`DispatchGuestPageRenderer.kt:85`). No return or exchange entity, endpoint, status or CMS page. The card makes no API call | 2026-12-24 | Yes | DS-197, DF-022-F003 |
| DF-022-E013 | Source citation and search | Flutter, Backend, CMS | Mobile: `lib/presentation/widgets/order_return_policy_note.dart:6-60`; `lib/presentation/screens/select_locker/select_locker_screen.dart:606`; `lib/presentation/screens/checkout_flow/checkout_summary_screen.dart:487`; `assets/translations/en.json:767-768, 2566`; `lib/presentation/screens/refund_policy/refund_policy_screen.dart:14-121`; `lib/presentation/screens/account/account_screen.dart:137-140`; `lib/presentation/screens/vendor_flow/vendor_settings/vendor_settings_screen.dart:179`. Search: no `returnPolicy`, `refundPolicy` or `return_policy` field in the backend, migrations or CMS; `Product.kt` holds only the window | 2026-12-24 | Yes | DR-029, DF-022-F005 |

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-008 | DS-248 (UI-201) and DR-029: which completed orders are eligible to contact the store, and from when the window runs. DS-197 (UI-156, UI-027): who decides a return, exchange or refund afterwards, who tells the customer, and whether the 48-hour window is a product rule. | Every item and the whole flow stay *Notes only*. The build implements store-owned returns with a per-store window and records nothing. DF-022-F001, DF-022-F003 and DF-022-F005 depend on the answer. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-008) | Drafted |
| CF-017 | DS-197 (UI-027, UI-156) and DR-029, against the *Returned* counter on the vendor dashboard (DF-009 DR-034, UI-028). Who changes the return or cancellation status after the customer contacts the store. | DS-197, DR-029 and the whole flow stay *Notes only*. DF-022-F003 and DF-022-R01 follow the answer. The only tools that change a completed order today are the CMS overrides (DF-022-F002). | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-017) | Drafted |

## 12. Findings

### DF-022-F001 · The return and exchange card appears on completed orders that have no store

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-022 · DS-248, DS-197 · UI-201, UI-156 · DR-029 |
| Affected actor | Customer who sent a dispatch, sent a personal locker gift or received a QR order |
| Preconditions | A completed USER_LOCKER_DISPATCH order, personal gift or LOCKER_QR order, viewed in Order Details by its buyer |
| Reproduction steps | Not reproducible at runtime: the screen is behind sign-in (RTB-E014). Source path: My Orders → *Send* or *Receive* → a completed order → Order Details. |
| Expected behaviour | Designed (DR-029): the vendor-contact rule covers returns or exchanges on shop orders. Implemented (declared in the code): the app's shop order types are STANDARD, EXPRESS, GIFT and SCHEDULED (`my_orders_tabs.dart:12-23`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the visibility rule checks only the view and the COMPLETED status (`order_return_disclaimer.dart:8-14`). The server fills the number and the window for the buyer of any COMPLETED order (`OrderService.kt:1251-1258`). Dispatch, personal-gift and QR receive orders carry a configured technical store ID (DF-022-E011). For those orders, the card invites the customer to "contact the vendor" through that store record's number. If the record has no number, it shows "contact number unavailable"; the configuration was not read. Implemented (declared in the code): collection completes the order through its hold (`OrderLockerPickupService.kt:160-166`); the cascade was not traced. Personal gifts share the GIFT type with store gifts, so a type check alone would not separate them. |
| Evidence IDs | DF-022-E002, DF-022-E005, DF-022-E011 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The card's condition was written for status only, and neither layer distinguishes orders that have a real store. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A customer who sent their own parcel is told to contact "the vendor", possibly through a number that belongs to the platform's technical store record. |
| Business impact | It blurs the platform-role statement and may route return requests for non-shop services to the platform's own number. |
| Operational impact | Unverified: whoever answers the technical store's number would receive misdirected return contacts. |
| Recommendation type | Correct |
| Recommended correction | Show the card, and send the number and window, only for shop orders with a real store. That means a shop order type and a store other than the configured technical store, decided on the server and mirrored by the client. |
| Alternatives | Hide it in the client only (the smallest change, but the server would still send the fields). |
| Acceptance criteria | A completed dispatch, personal gift or QR receive order shows no card, and its details response carries no store number or window. A completed shop order is unchanged. |
| Retest requirements | On the non-production backend, open one completed order of each type as its buyer. |
| Shared reference | None |
| Status | Draft |

### DF-022-F002 · An order completed through the CMS manual override shows the return contact as unavailable

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-022 · DS-248, DS-197 · UI-156 · DR-029 |
| Affected actor | Customer; operations staff who use the CMS order tools |
| Preconditions | An administrator sets an order to COMPLETED with the CMS *Manual override*, for example after a hand-over recorded outside the app |
| Reproduction steps | Not reproducible at runtime: no backend, and admin tools are never used against a live service. Source path: CMS Orders → order → *Manual override* → COMPLETED → the customer opens Order Details. |
| Expected behaviour | Designed (DR-029): a customer with a completed shop order can contact the store. Implemented (declared in the code): "once terminal, no path (workflow, scheduler, gift claim, dispatch, admin) may reactivate the order" (`OrdersEntity.kt:328-330`). "The completion audit is the receipt evidence" for the window (`OrderReturnExchangePolicy.kt:11`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the legacy admin service saves a history row whose `fromStatus` and `toStatus` are both CANCELLED for any change, with `oldStatus` and `newStatus` set correctly. It then saves `order.copy(status = newStatus)` without the guarded `addStatusHistory` (`OrderAdminService.kt:78-107`). The window reads `toStatus == COMPLETED` (`OrderReturnExchangePolicy.kt:24-27`), so no completion time is found and the expiry is null. The card then shows "The store's return or exchange window cannot be confirmed right now", and both buttons stay disabled (`return_exchange_policy.dart:19-38`; `return_exchange_card.dart:148-209`). The CMS history shows `newStatus`, so the CMS looks correct while the server misreads the record (`page.tsx:1358-1388`). The same tools can move a COMPLETED order to any status, which removes the card. Force-cancel writes the same wrong `fromStatus` (`OrderAdminService.kt:45-73`). The admin ID comes from the request (`OrderAdminController.kt:60-89`). |
| Evidence IDs | DF-022-E006, DF-022-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The legacy admin status service predates the terminal guard and the `fromStatus`/`toStatus` columns, and it was never moved onto `addStatusHistory`. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer cannot use the card for that order and must find the store's number another way. |
| Business impact | Status history becomes unreliable for every reader of `toStatus`, including reports and audits. |
| Operational impact | Support must give the customer the store's contact for each such order. |
| Recommendation type | Correct |
| Recommended correction | Route the manual override and force-cancel through `addStatusHistory` so that the history values are correct and the terminal guard applies. Take the admin ID from the authenticated principal. |
| Alternatives | Keep the tools for non-terminal orders only, and refuse terminal ones with a clear message. |
| Acceptance criteria | A manual completion writes `toStatus` COMPLETED, and the card offers contact within the window. A terminal order cannot be moved to another status by these tools. |
| Retest requirements | On the non-production backend, complete a test order by the manual override and open it as the buyer. Try to move a completed order and confirm the refusal. |
| Shared reference | None. A shared finding for the legacy administrator status tools, which bypass the terminal guard and write wrong history, is held for sprint 9 (reviews README) |
| Status | Draft |

### DF-022-F003 · Return and exchange contacts and their outcomes leave no record, so returns cannot be counted

| Field | Value |
|---|---|
| Category | Operational Gap |
| Affected flow, steps, screens and rules | DF-022 · DS-197 · UI-156, UI-027 · DR-029 |
| Affected actor | Customer; store; operations and support |
| Preconditions | A completed shop order inside the store's window |
| Reproduction steps | Not reproducible at runtime: the screen is behind sign-in (RTB-E014). Source path: Order Details → *WhatsApp Vendor* or *Call Vendor*. |
| Expected behaviour | Designed: the call or conversation is external (DS-197), and "An in-app refund decision or transfer is unverified". DF-009 DR-034 designs a *Returned* counter on the vendor dashboard, and CF-017 records the conflict. No design statement requires a record. Proposed (operational baseline): a return or exchange agreed with the store leaves an attributable record on the order, so the counter and support have a source. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the card calls `launchUrl` and nothing else. The WhatsApp link carries no order reference (DF-022-E003). No return or exchange entity, endpoint, status, migration or CMS page exists (DF-022-E012). COMPLETED is terminal, and there is no RETURNED status. `refundPayment` is an uncalled stub (DF-022-E008). The vendor dashboard has no *Returned* row (DF-022-E008; DF-009 DR-034). |
| Evidence IDs | DF-022-E003, DF-022-E008, DF-022-E012 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | Returns were scoped as an external contact only, and the dashboard design was not reconciled with that scope (CF-017). *Not Applicable*: no designed behaviour requires a record; the gap is operational. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The customer has no in-app reference that a return was requested or agreed, and no basis for a later complaint. |
| Business impact | Return rates per store and per product cannot be measured, and the designed *Returned* counter has no source. |
| Operational impact | Support cannot see whether a customer contacted the store or what was agreed, so every dispute starts from nothing. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Once CF-017 and Q-008 are decided: first prefill the WhatsApp message with the order number (smallest change). Then let the store record the outcome on the completed order and show it in the vendor dashboard and the CMS (DF-022-R01). |
| Alternatives | Keep returns off-platform and remove the *Returned* counter (CF-017 option A). |
| Acceptance criteria | A store can record a return or exchange outcome on a completed order. The outcome is counted as *Returned* and visible in the CMS, and the order status does not change. |
| Retest requirements | On the non-production backend, record an outcome as a test store and check the vendor dashboard, the CMS and the customer's order. |
| Shared reference | None. SYS-F004 does not apply, because there is no admin API to surface. |
| Status | Draft |

### DF-022-F004 · A daily job completes locker orders that were never collected, which starts the return window and blocks collection

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-022 · DS-248, DS-197 · UI-201, UI-156 · DR-029 |
| Affected actor | Customer whose shop order was delivered to a locker |
| Preconditions | The order is DELIVERED to a locker with `deliveredAt` set, and still uncollected more than three days later when the 2 AM job runs |
| Reproduction steps | Not reproducible at runtime: no backend, and lockers are never operated. Source path: captain delivers to a locker → the order stays DELIVERED → the daily job runs after three days. |
| Expected behaviour | Implemented (declared in the code): "A locker order is completed by the customer opening the door and by nothing else ... An uncollected parcel stays DELIVERED" (`OrderScheduledJobs.kt:138-143`). "A locker delivery deliberately stops at DELIVERED" (`CaptainOrderService.kt:651-654`). "Placing a parcel in a locker is not receipt" (`OrderReturnExchangePolicy.kt:11`). The app hides the card while a locker order is "still waiting to be collected" (`order_return_disclaimer.dart:1-7`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `OrderScheduler.autoCompleteDeliveredOrders` runs daily at 2 AM and calls `autoCompleteOldDeliveredOrders`. That method selects every DELIVERED order with `deliveredAt` older than three days and adds COMPLETED with no collection check (`OrderScheduler.kt:60-65, 171-190`; `OrdersRepo.kt:460-463`). Collection is then refused with ORDER_ALREADY_COLLECTED (`LockerCollectionRules.kt:89-95`). The admin "uncollected in locker" queue selects DELIVERED orders, so the order also leaves it (`DeliveryExceptionSpecifications.kt:73`). In this flow, the card appears and the window starts at the job's time, before receipt. |
| Evidence IDs | DF-022-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | An older auto-complete job was kept after the collection-aware backstop in `OrderScheduledJobs` was added, and it does not apply `requiresCollection`. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer cannot open the locker for goods they paid for. The app shows the order as completed with a return window running, and the only path offered is to contact the store. |
| Business impact | Paid goods are stranded behind a door, and the order record claims a receipt that never happened. |
| Operational impact | Support is needed for every occurrence (README 29.2 High, c). The order leaves the queue built to surface it. The stranded-parcel harm may deserve a higher rating in the flow that owns locker collection. |
| Recommendation type | Correct |
| Recommended correction | Apply the `requiresCollection` exclusion in `OrderTimeoutService.autoCompleteOldDeliveredOrders`, or remove that job and keep `OrderScheduledJobs` as the single backstop. |
| Alternatives | Keep the job but limit it to hand-over orders by type and destination. |
| Acceptance criteria | A locker order left uncollected stays DELIVERED, remains collectable and stays in the uncollected queue. No return window starts before collection. |
| Retest requirements | On the non-production backend with test data, age a delivered locker order past three days, run the job, and check status, collection and the card. |
| Shared reference | None. First confirmed in DF-022; the locker collection flows cite this finding, which records the stranded-parcel impact so that the root cause is counted once. Sprint 9: the same job also completes uncollected locker gifts after three days, after which the recipient is told the gift was already collected (DF-020 review notes) |
| Status | Draft |

### DF-022-F005 · Customers agree at checkout to a vendor return and refund policy that is never shown

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-022 · DS-197 · UI-156 · DR-029 |
| Affected actor | Customer; store |
| Preconditions | A shop order placed through checkout or locker selection, then completed |
| Reproduction steps | Not reproducible at runtime: checkout and the card are behind sign-in (RTB-E014). Source path: checkout summary or locker selection → the policy note → after completion, the card and its info dialog. |
| Expected behaviour | Designed: DR-029 sends returns to the store. The handoff designs a store return and refund policy pop-up for service requests only, not for shop orders. Implemented (declared in the code): "By confirming this order you agree to the vendor's return & refund policy" (`en.json:767`), and the FAQ says returns follow "the store's policy" (`en.json:1161`). Proposed (platform practice): a policy that the customer is said to accept can be read before purchase and at the return step. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the store record holds only a window in hours. No policy text field exists in the backend, migrations, CMS or app (DF-022-E013). The card shows "Store policy: {hours} hours" and the platform-role statement, never the store's terms. The *Refund policy* page linked from Account and vendor Settings shows hard-coded filler text (`refund_policy_screen.dart:24-37`), the same class of defect as DF-024-F007. |
| Evidence IDs | DF-022-E004, DF-022-E006, DF-022-E013 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The checkout disclosure was added without a place for stores to publish their policy, and the platform refund page was never written. *Not Applicable*: no design defines how a shop order's policy is displayed. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The customer accepts terms they cannot read, and learns only the window length after receipt. |
| Business impact | Consumer-protection and dispute exposure: neither the platform nor the store can show which return terms applied. |
| Operational impact | Disputes about return terms go to support with no reference text. |
| Recommendation type | Requires Product Decision |
| Recommended correction | After Q-008: let each store publish a short return policy (both languages), shown at checkout and on the card. Replace the filler *Refund policy* page with approved text (DF-024-F007). |
| Alternatives | Publish one platform-wide minimum policy that stores may extend. |
| Acceptance criteria | Checkout and the card show the store's published policy, and the *Refund policy* page shows approved text in both languages. |
| Retest requirements | On the non-production backend, set a test store policy, place a test order and check checkout, the card and the page. |
| Shared reference | SYS-F020. Flow-specific impact: checkout of shop orders. The filler *Refund policy* page shares the root cause of DF-024-F007 |
| Status | Draft |

### DF-022-F006 · Any signed-in or guest caller can read another customer's order list, with delivery addresses and recipient phone numbers

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-022 · UI-166 (the list that leads to DS-248) |
| Affected actor | Every customer; the people they send gifts or parcels to |
| Preconditions | Any authenticated token, including an anonymous guest token (SYS-F012), and another customer's numeric user ID |
| Reproduction steps | Not reproducible at runtime: no backend, and never against a live service. Source path: `GET /api/v1/users/{userId}/orders/by-statuses` (or the base and `/active` handlers) with another user's ID. |
| Expected behaviour | Implemented (declared in the code): the single order read refuses anyone who is not the buyer, the store owner, the assigned captain, the dispatch recipient or an administrator (`OrderService.kt:1223-1227`). Proposed (security baseline): a customer's order list goes only to that customer or an administrator. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the controller maps `/api/v1/users/{userId}/orders`. It takes `userId` from the path and has no caller check or role annotation (`UserOrderListController.kt:18, 177-232`). Each item carries the user ID, store, status, totals, payment method, delivery address, locker ID, recipient display name and recipient phone (`UserOrderListService.kt:140-183`). The app uses these handlers for My Orders (`alababee_api.dart:964-979`). The census `SYS-E024` lists the controller as class B (read). |
| Evidence IDs | DF-022-E001, DF-022-E005 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The list trusts the identity in the path (SYS-F013), unlike the details endpoint, which resolves the viewer from the token. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Another party can learn a customer's addresses, what and where they buy, and the names and phone numbers of the people they send to (README 29.2 Critical, c). |
| Business impact | A personal-data breach affecting customers and third parties, with regulatory and trust consequences. |
| Operational impact | Incident handling and notification if it is exploited. Nothing records who read which list. |
| Recommendation type | Correct |
| Recommended correction | Resolve the user from the token (`@CurrentUserId`) and refuse a path ID that differs unless the caller is an administrator. Reject guest tokens (SYS-F012). |
| Alternatives | Drop the path parameter and serve `/api/v1/me/orders`. |
| Acceptance criteria | A request for another user's list returns 403, and a guest token returns 401. The owner's list is unchanged. |
| Retest requirements | On the non-production backend with two fictional customers, request each other's lists, and also with a guest token. |
| Shared reference | [SYS-F013](../SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) is the root cause across the backend; this finding records the DF-022 instance (UI-166) |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-022-R01 | E. Operational | Requires Product Decision | The store records each return or exchange outcome on the completed order. The outcome is counted as *Returned* on the vendor dashboard and visible in the CMS. The WhatsApp message is prefilled with the order number. | Addresses DF-022-F003 and CF-017 (DF-022-E003, DF-022-E008, DF-022-E012) | Yes: CF-017 and Q-008 |
| DF-022-R02 | A. Business | Requires Product Decision | Approve the platform-role statement and the FAQ wording. Publish each store's return policy at checkout and on the card. Replace the filler *Refund policy* page. Tell vendors that their shop number is shown to buyers of completed orders. | DF-022-F005 and DF-024-F007 (DF-022-E004, DF-022-E006, DF-022-E013). The vendor registration asks for a generic "phone number" with no notice of its use (DF-022-E006) | Yes: Q-008 |

### DF-022-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the customer contacts the store from the card by phone or WhatsApp, with no order reference. Nothing is recorded. The order stays COMPLETED, and the vendor dashboard has no *Returned* count. |
| Intended behaviour | Intended (DR-029): the customer contacts the store directly for returns or exchanges on shop orders. Designed (DR-034): the vendor dashboard counts *Returned* orders. Who records a return is open (CF-017). |
| Identified problem | No record exists, so the counter, support and the business have no source (DF-022-F003). |
| Supporting evidence (IDs) | DF-022-E003, DF-022-E008, DF-022-E012 |
| Root cause | Returns were scoped as an external contact, and the dashboard design was not reconciled (CF-017). |
| User impact | The customer has no reference that a return was agreed. |
| Business impact | Return rates are invisible, and disputes have no record. |
| Operational impact | Support starts each dispute without facts. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the WhatsApp message opens prefilled with the order number. The store records an outcome on the completed order (return accepted, exchange, declined, with any refund the store reports and a note). The customer is notified and sees the outcome on Order Details. The vendor dashboard counts recorded returns as *Returned*, and the CMS shows the outcome. The order status does not change. |
| Alternatives, with advantages and disadvantages | CF-017 option A (remove *Returned*): no work, no visibility. Option C (a RETURNED status): matches the counter literally, but reopens terminal orders and touches every status consumer and report. |
| Dependencies and implementation considerations | CF-017 and Q-008 decisions. A new outcome record with actor and time. A vendor action and CMS view (otherwise SYS-F004). A customer notification. No change to the terminal guard. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: recorded outcomes make returns countable and shorten disputes. Proposed measurement: the share of support return disputes that have a recorded outcome, and returns per store per month, both from the new record. |
| Acceptance and retest criteria | A test store records an outcome. The dashboard count, the CMS view and the customer's order show it, and the status stays COMPLETED. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product or commercial) |

As-Is:

```mermaid
flowchart LR
  A["Card: WhatsApp or Call"] --> B["External conversation, no order reference"]
  B --> C["Outcome known only to customer and store"]
  C --> D["Order stays COMPLETED; nothing recorded; no Returned count"]
```

To-Be (Proposed):

```mermaid
flowchart LR
  A["Card: WhatsApp prefilled with the order number, or Call"] --> B["External conversation"]
  B --> C["Store records the outcome on the order"]
  C --> D["Customer notified; outcome on Order Details"]
  C --> E["Counted as Returned on the vendor dashboard"]
  C --> F["Visible in the CMS"]
  D --> G["Order status unchanged: COMPLETED"]
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-022 (whole flow) | Notes only | Unverified | Partially Collected | DF-022-E002, DF-022-E003, DF-022-E005, DF-022-E006, DF-022-E008 | In the source, a completed order shows a returns card with phone and WhatsApp to the store's published number, inside a per-store window, and records nothing. Build 19 was not observed past sign-in. The design verdict waits for Q-008 (eligibility and refund ownership) and CF-017 (who records a return). |
| `DF-022/DS-248` | Notes only | Unverified | Partially Collected | DF-022-E001, DF-022-E002, DF-022-E004, DF-022-E005, DF-022-E010 | In the source, the card appears inline on a completed order in customer view; there is no separate request action. Which completed orders are eligible is open under Q-008. |
| `DF-022/DS-248/UI-201` | Notes only | Unverified | Partially Collected | DF-022-E002, DF-022-E003 | No separate screen exists in the source; the Order Details card is the return surface. The design marks this transition unverified, and eligibility is open under Q-008. |
| `DF-022/DS-197` | Approve | Unverified | Partially Collected | DF-022-E003, DF-022-E004, DF-022-E005, DF-022-E006, DF-022-E012 | In the source, phone and WhatsApp use the store's published number, with no fallback, inside a store window of 48 hours by default. Nothing is recorded. Waits for Q-008 and CF-017. |
| `DF-022/DS-197/UI-156` | Approve | Unverified | Partially Collected | DF-022-E003, DF-022-E004 | The source builds an inline card with a window line and two buttons, not a standalone panel. The window states are not in the design. Waits for Q-008 and CF-017. |
| `DF-022/DS-197/UI-027` | Notes only | Unverified | Partially Collected | DF-022-E001, DF-022-E004 | My Orders has the designed tabs. The return text is on Order Details, not on the list. Whether the design means the list or the detail needs confirmation. |
| `DF-022/UI-166` | Notes only | Unverified | Partially Collected | DF-022-E001 | Related list with no step; its navigation endpoint is undefined in the design. In the source, the list endpoint returns any user's orders to any caller (DF-022-F006). |
| `DF-022/DR-029` | Notes only | Unverified | Partially Collected | DF-022-E003, DF-022-E005, DF-022-E006, DF-022-E008, DF-022-E013 | The source applies the rule through the store's published number and window. It also applies to orders without a store, and nothing is recorded. Eligibility (Q-008) and outcome ownership (CF-017) are open. |

## 15. Remaining limitations

- No DF-022 screen was reached in build 19. The app has no guest entry and the emulator has no backend or test account, so runtime stopped at sign-in (RTB-E014). Every assessment is source-derived and stays *Unverified* until a non-production backend and fictional accounts exist.
- Figma is unavailable (D06). UI-201, UI-156 and UI-027 are known only from handoff titles and descriptions; the UI-027 reference image was not viewed. No visual equivalence is claimed.
- The source declares build 16, and equivalence with build 19 is not assumed (D07). The build 19 package was not inspected for this flow.
- Configuration files were not opened. The configured technical store ID, whether that store has a number, how dates are serialised (the client expects ISO strings ending in Z or an offset), and request timeouts are unknown.
- Not traced: whether dispatch, personal-gift and QR receive orders reach COMPLETED in practice (the reservation cascade in `LockerService.completeReservation`), and whether a captain assignment closes on completion.
- The hand-off with no dialler, without WhatsApp or offline depends on the device and installed apps; it was not exercised (NS-17, NS-18). Whether a tooltip shows on a disabled button is unverified.
- What happens after the hand-off (the conversation, any return, exchange or refund) is outside the system and cannot be assessed here.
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
| Export check (exported count equals approved items) | 8 of 8 flow items and 2 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-022 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:58.005Z) |
| Native submission status | Submitted in the explorer and exported natively; 10 records in the flow export |
| Expected scoped decision items | 8 |
| Submitted scoped decision items | 8 |
| Approved count | 2 |
| Rejected count | 0 |
| Notes-only count | 6 |
| Linked questions answered | 1 (Q-008) |
| Linked conflicts answered | 1 (CF-017) |
| Missing review items | 0 |
| Pending management decisions | CF-017, Q-008 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `b0888ebda6c11627e977e022a4fe471ad881016eab249a0b403e3730a216956f`) |

### Submission summary

- **Overall engineering assessment.** the designed contact step, phone or WhatsApp to the store from a completed shop order, is clear and is built in the source, but which completed orders are eligible and who owns the return or refund afterwards remain open under Q-008 and CF-017, so the flow as a whole cannot receive a verdict. Nothing was observed in build 19 beyond the sign-in boundary.
- **Main strengths.** the returns card uses the store's published number with clear unavailable, ended and unconfirmed states, a server-evaluated window and screen-reader labels; all card strings exist in English and Arabic.
- **Main concerns.** the card appears on completed orders that have no store (DF-022-F001); orders completed by the CMS override show the contact as unconfirmed (DF-022-F002); nothing records a contact or outcome, so returns cannot be counted (DF-022-F003); the nightly job completes uncollected locker orders, starting the window and blocking collection (DF-022-F004); checkout asks customers to accept a vendor policy that is never shown (DF-022-F005, SYS-F020); and the customer order list can be read for any user (DF-022-F006, SYS-F013).
- **Remaining implementation risks.** the window length and default come from store settings editable only through the API; the WhatsApp chat opens with no order reference.
- **Remaining business decisions.** Q-008 (eligible orders, window and refund ownership) and CF-017 (who records the outcome).
- **Recommended improvements.** the order-list exposure and the locker auto-completion should be corrected first regardless of the open decisions. The product owner should decide Q-008 and CF-017; the reviewer's proposal is store-owned returns under a published policy, with the outcome recorded on the order. Retest in a non-production environment afterwards.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 2 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-022/DS-197` | Notes only | Approve | The contact step itself, phone or WhatsApp to the store as DR-029 states, is clear and holds under every option in Q-008 and CF-017, which govern eligibility and what happens after the contact. |
| `DF-022/DS-197/UI-156` | Notes only | Approve | The panel's content, the store contact options for a return or exchange, is clear and appropriate under every pending option; the open decisions concern eligibility and outcome ownership, not the panel. |
