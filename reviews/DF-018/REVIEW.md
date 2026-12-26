# DF-018 · Change an assigned captain: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a vendor replace or remove the captain carrying a store order, keep the current captain, or contact the captain, without losing track of the order or the parcel. |
| Main users | Vendors (store owners) on the vendor Order Details screen. Captains are affected: the old captain is removed and the new one is notified. Customers see the change on the order timeline. Implemented: the buyer of a non-relay shop order also gets the change and unassign actions once the captain is revealed (DF-018-F001). |
| Current implementation | Source-derived only. On a live delivery leg (ASSIGNED_TO_DELIVERY or IN_TRANSIT), the latest status row on Order Details carries *Contact captain*, *Change captain* and *Unassign Captain*. Contact opens Call (when a phone exists), Chat and Cancel. Change asks *Change Delivery Captain?*; after pickup the text names the captain who holds the parcel. Keep, back and the barrier send nothing. *Unassign & Change Captain* opens the Assign Captain picker in reassign mode. It excludes the current captain and enables only Available or waiting captains. A pick sends one atomic reassign. The server locks the order row, closes the old assignment, opens a new one, sets the new captain Busy or waiting, writes a history row and pushes to both captains. The app then shows *Captain Assigned!*. After pickup, the new captain must collect the parcel from the previous one before he can deliver. |
| Main observations | Source-derived. Strong points: one server transaction under an order-row lock, a server rule for the states in which a captain can be changed, idempotent same-captain requests, a handover model after pickup, and a confirmation whose default keeps the captain. Defects: (1) The buyer of a non-relay shop order sees Change and Unassign once the captain is revealed. The buyer can replace or remove the store's captain while the parcel is on the road (DF-018-F001; same server check as DF-009-F001). (2) The captain's own steps (pickup, out for delivery, locker open, deliver) do not take the order lock, and the assignment has no version. A step that lands during a swap can overwrite it, so a removed captain can keep a live job and open the destination door (DF-018-F002). (3) Reassign carries no expected current captain, unlike unassign, so a stale screen replaces whoever is assigned now (DF-018-F003). Gaps recorded as recommendations: no reason is recorded, the customer and the vendor are not told of a change made by someone else, pushes use English default text (DF-031-F007), and a captain replaced after pickup earns nothing. |
| Evidence limitations | Not observed in build 19. The flow needs sign-in, a backend, a fictional vendor with two captains and an assigned order. Runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). The source declares build 16 (D07). Configuration was not read: whether the pickup photo is required (the code default is required) and the shared-delivery settings. No captain device, push service or locker was used. The races in DF-018-F002 rest on static analysis only. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 17 Approve, 0 Reject, 8 Notes only; whole flow Notes only. Draft before revalidation: Implementation: every item is *Unverified*; the source readings are mostly consistent with the design. Three findings: two High, one Medium. Design: 8 items are proposed for approval: the confirmation sheet, Keep, Contact with its Call/Cancel sheet, and the Captain Assigned screen. 18 items, including the whole flow, stay *Notes only* until Q-012 and CF-016 are decided. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 5/5 · screen-at-step items 15/15 · rules 5/5 · acceptance criteria 3/3 · linked Q 1 · linked CF 1 · findings 3 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-018 · Change an assigned captain |
| Domain | Delivery operations |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-018 · `local/workbooks/DF-018.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-018) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Change an assigned captain. |
| Business area | Delivery operations |
| Actors | Primary: Vendor · others: none |
| Trigger | Open the actions on an assigned order. |
| Preconditions | The order already has a captain. |
| Inputs | Not stated in the ticket. Implemented: the choice on the confirmation (*Unassign & Change Captain* or *Keep Current Captain*), the replacement captain from the picker, or *Unassign Captain* from the picker or the timeline. Contact: Call or Chat. The app sends a fixed 15-minute ETA with the reassign. No reason is collected. |
| Outputs | Not stated in the ticket. Implemented, on reassign: the old assignment CANCELLED; a new ASSIGNED assignment under the pickup-photo rule in force now; the order's delivery person set to the new captain; a history row *Captain {new} assigned (replacing {old})* with the order status unchanged; captain availability updated; pushes to the old and the new captain; the *Captain Assigned!* screen. On unassign: the assignment CANCELLED, and the order without a captain, back in READY_FOR_DELIVERY or still IN_TRANSIT if the parcel has left. |
| Completion condition | Keep returns to the assigned order. Change reaches the selection and assignment state. Contact opens a Call/Cancel sheet. |
| Upstream dependencies | DF-009 (linking steps DS-099, DS-174) |
| Downstream handoffs | None |
| Blocking decision | Branch · Q-012 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-174 shows the change confirmation. | Source-derived: met. *Change captain* on the latest timeline row opens the *Change Delivery Captain?* sheet with *Unassign & Change Captain* and *Keep Current Captain*. After pickup the body names the current captain and says the next captain collects the parcel from them. Build 19 not observed. | Partially Collected | DF-018-E001, DF-018-E002 |
| AC-2 | DS-177 retains the current captain. | Source-derived: met. Keep, the barrier, a drag-down and the system back all close the sheet without a request, so the captain stays. A picker closed without a selection also sends nothing. Build 19 not observed. | Partially Collected | DF-018-E002, DF-018-E004 |
| AC-3 | DS-175 opens a Call/Cancel choice (UI-263). | Source-derived: met, with one addition. *Contact captain* opens a sheet with Call (only when the captain has a phone), Chat and Cancel. Call opens the phone dialler; whether a call is placed was not observed. Build 19 not observed. | Partially Collected | DF-018-E003 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). The vendor opens an order whose captain is assigned (ASSIGNED_TO_DELIVERY) or on the road (IN_TRANSIT). The latest status row names the captain in the history note and shows *Contact captain*, *Change captain* and *Unassign Captain*. Change is enabled while the server says the captain can be changed, which is until delivery. Otherwise a note says the captain cannot be changed now but can still be contacted. *Contact captain* opens Call, Chat and Cancel. *Change captain* opens the confirmation. Keep closes it. *Unassign & Change Captain* opens the picker with the store's active captains except the current one; only Available and waiting captains can be selected. *Assign Captain* returns the choice, and Order Details sends one reassign request. The server swaps the captains in one transaction and pushes both captains. The app opens *Captain Assigned!*, whose *Done* returns to Order Details. After pickup, the new captain's job shows whom to collect the parcel from. He cannot open the destination locker or confirm delivery until he has collected the parcel and started the delivery himself. *Unassign Captain* removes the captain without a replacement.

```mermaid
flowchart TD
  O["Order Details: latest status row on a live delivery leg"] -- "Contact captain" --> C["Sheet: Call (if a phone exists), Chat, Cancel"]
  O -- "Change captain (server canReassign)" --> D{"Change Delivery Captain?"}
  D -- "Keep, back or barrier" --> O
  D -- "Unassign & Change Captain" --> P["Assign Captain picker: store captains, current one excluded"]
  P -- "Back without a pick" --> O
  P -- "Unassign Captain (app bar)" --> U["Captain removed; order without a captain"]
  P -- "Assign Captain" --> R["One reassign: old assignment closed, new one opened, both captains pushed"]
  R --> A["Captain Assigned: captain, vehicle, ETA, tracking number"]
  A -- "Done" --> O
  O -- "Unassign Captain" --> U
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-174 · change captain

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | change captain — Captain assigned |
| Expected system response (Designed) | Assigned captain actions → Change Delivery Captain? • Alternate evidence: Captain assigned and contact actions → Change Delivery Captain? (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: Order Details places the captain actions under the latest status row ([`StatusWidget` order_details_screen.dart:148-155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L148-L155)). The block shows when the server returned a live assignment and the order is ASSIGNED_TO_DELIVERY or IN_TRANSIT ([`showsAssignedCaptainCardOnOrderDetails` store_order_captain_reassign_gate.dart:24-32](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/store_order_captain_reassign_gate.dart#L24-L32)). *Change captain* is enabled only when the server's `canReassign` flag is true ([`canReassignStoreOrderCaptain` store_order_captain_reassign_gate.dart:5-14](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/store_order_captain_reassign_gate.dart#L5-L14)). The flag comes from the rule the reassign endpoint enforces: ASSIGNED_TO_DELIVERY or IN_TRANSIT with an ASSIGNED or PICKED_UP assignment ([`assignedCaptainFor` OrderDeliveryFlowService.kt:499-519](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L499-L519), [`REASSIGNABLE_ORDER_STATUSES` CaptainHandoverRules.kt:25-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainHandoverRules.kt#L25-L38)). The tap opens *Change Delivery Captain?* ([`_confirmChange` vendor_captain_timeline_actions.dart:129-191](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L129-L191)). Before pickup the body reads *The current captain will be unassigned from this order. You can then select another captain.* After pickup it names the captain and says the next captain collects the parcel from them ([`change_captain_title` en.json:2909-2916](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2909-L2916); the same keys exist in `ar.json`) (DF-018-E001, DF-018-E002). The block is also shown to the buyer once the captain is revealed (DF-018-F001). |
| Source-derived reading | Consistent |
| Next state | DS-176 (confirm) or DS-177 (keep) |
| Alternative branches | *Unassign Captain* on the row, or in the picker's app bar, removes the captain without a replacement after its own confirmation ([`_confirmUnassign` vendor_captain_timeline_actions.dart:79-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L79-L98)). Contact: DS-175. |
| Error scenarios | `canReassign` false (no live assignment, or the order is past IN_TRANSIT): Change is disabled with *This captain can't be changed right now — you can still contact them.* ([`assigned_captain_change_unavailable_note` vendor_captain_timeline_actions.dart:252-264](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L252-L264)). The supplementary read fails: the block is hidden without a message ([`_readAssignedCaptain` order_details_bloc.dart:441-470](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L441-L470)). |
| Screens | UI-142, UI-143, UI-153 |
| Rules | DR-087, DR-088 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-018-E001, DF-018-E002, DF-018-E007 |
| Findings | DF-018-F001 |
| Outstanding questions | Q-012: who may replace a captain and through which order state (DR-087 product decision). Built: the vendor, an administrator and the buyer of a non-relay order, until delivery. |

### DS-175 · Contact captain

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Contact captain — Captain assigned |
| Expected system response (Designed) | Assigned captain actions or Captain assigned and contact actions → Call or cancel after contacting the assigned captain, Call/Cancel sheet. Call placement is unverified. (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Contact captain* opens a sheet titled with the captain's name. It offers Call only when a phone is on file (otherwise *No phone on file*), Chat and Cancel ([`showCaptainContactSheet` vendor_captain_timeline_actions.dart:311-367](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L311-L367)). Call opens the phone dialler with a `tel:` link and reports a failure ([`launchCaptainCall` captain_common.dart:127-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_common.dart#L127-L142)). Chat opens the delivery chat on the vendor channel ([`_openChat` vendor_captain_timeline_actions.dart:109-127](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L109-L127)). The server admits the store and the captain of the live assignment to that chat ([`storeCaptainOf` DeliveryChatParticipantResolver.kt:229-236](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/deliverychat/service/DeliveryChatParticipantResolver.kt#L229-L236)) (DF-018-E003). |
| Source-derived reading | Partly consistent |
| Next state | The dialler, the delivery chat, or back to Order Details (Cancel) |
| Alternative branches | No phone on file: the sheet shows the note and offers Chat and Cancel. |
| Error scenarios | The dialler cannot open: the failure callback reports it (DF-018-E003). Chat after a swap: the old captain loses access because chat follows the live assignment. |
| Screens | UI-142, UI-153, UI-263 |
| Rules | DR-088 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-018-E003 |
| Findings | — |
| Outstanding questions | — (Q-012 and CF-016 do not affect contact. Chat is an addition to the designed Call/Cancel.) |

### DS-176 · Unassign & Change Captain

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Unassign & Change Captain — Change confirmed |
| Expected system response (Designed) | Change Delivery Captain? → Replacement list • Alternate evidence: Change Delivery Captain? → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: only the explicit confirm resolves true ([`showChangeDeliveryPersonDialog` change_delivery_person_dialog.dart:126-151](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/change_delivery_person_dialog.dart#L126-L151)). Confirm opens Assign Captain in reassign mode, excluding the current captain ([`_confirmChange` vendor_captain_timeline_actions.dart:129-191](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L129-L191), [`AssignCaptainScreen` assign_captain_screen.dart:26-57](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L26-L57)). No unassign is sent at this point: the swap happens only when a replacement is picked (DF-018-E002). The vendor's view loads the selected store's team ([`getVendorCaptains` alababee_api.dart:591-592](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L591-L592)). Another viewer loads the order's store team ([`availableCaptains` order_reassign_captain_api.dart:17-25](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/order_reassign_captain_api.dart#L17-L25)). The list keeps ACTIVE captains, removes the current one, refreshes live and clears a selection that stops being assignable ([`_loadCaptains` assign_captain_screen.dart:94-132](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L94-L132)). Each row shows name, vehicle, phone and an availability chip. Rows that cannot be assigned are shown at reduced opacity and cannot be selected ([`_CaptainRadioCard` assign_captain_screen.dart:389-475](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L389-L475), [`isCaptainAssignable` vendor_delivery_common.dart:135-143](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L135-L143)) (DF-018-E004). |
| Source-derived reading | Partly consistent |
| Next state | Replacement list (UI-144), then DS-178 |
| Alternative branches | Back without a pick: nothing is sent, and the captain stays. *Unassign Captain* in the app bar removes the captain without a replacement ([`unassignCaptainFromPicker` assign_captain_screen.dart:188-219](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L188-L219); server: [`unassignCaptain` OrderDeliveryFlowService.kt:343-391](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L343-L391)). |
| Error scenarios | The list fails to load: an error view with retry. No other active captain: an empty view ([`_buildBody` assign_captain_screen.dart:230-300](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L230-L300)). The order is no longer changeable: the order-scoped list returns 409 ([`availableCaptains` OrderDeliveryFlowService.kt:553-569](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L553-L569)). |
| Screens | UI-143, UI-153, UI-144 |
| Rules | DR-081, DR-087 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-018-E002, DF-018-E004, DF-018-E005, DF-018-E006 |
| Findings | DF-018-F001, DF-018-F003 |
| Outstanding questions | Q-012 (who may replace, through which state) and CF-016 (which availability words, and which states can be chosen). The confirmation text promises an unassign that the build defers to the pick (DF-018-R03). |

### DS-177 · Keep Current Captain

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Keep Current Captain — Dialog dismissed |
| Expected system response (Designed) | Change Delivery Captain? → Assigned captain actions • Alternate evidence: Change Delivery Captain? → Captain assigned and contact actions (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Keep Current Captain* pops the sheet with false ([`change_delivery_person_keep` change_delivery_person_dialog.dart:224-239](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/change_delivery_person_dialog.dart#L224-L239)). The barrier, a drag-down and the system back also resolve to false, because keeping the captain is declared the safe default ([`showChangeDeliveryPersonDialog` change_delivery_person_dialog.dart:126-151](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/change_delivery_person_dialog.dart#L126-L151)). `_confirmChange` then returns without a request (DF-018-E002). |
| Source-derived reading | Consistent |
| Next state | Order Details, unchanged (UI-142, UI-153) |
| Alternative branches | — |
| Error scenarios | None: no request is sent. |
| Screens | UI-143, UI-153, UI-142 |
| Rules | DR-087 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-018-E002 |
| Findings | — |
| Outstanding questions | — (Q-012 does not change what Keep does.) |

### DS-178 · Assign Captain

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Assign Captain |
| Expected system response (Designed) | Replacement list → Captain Assigned (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: in reassign mode *Assign Captain* returns the chosen ID without a request ([`_assignCaptain` assign_captain_screen.dart:134-170](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L134-L170)). Order Details sends the reassign with a fixed 15-minute ETA ([`kDefaultCaptainEtaMinutes` vendor_delivery_common.dart:17](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L17), [`reassignCaptain` order_details_bloc.dart:565-613](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L565-L613), [`reassignOrderCaptain` order_reassign_captain_api.dart:37-61](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/order_reassign_captain_api.dart#L37-L61)). The server locks the order row and checks the caller, the state and the live assignment. It treats the same captain as no change. It checks that the new captain belongs to the order's store, is ACTIVE and is AVAILABLE or WAITING_SHARED ([`reassignCaptain` OrderDeliveryFlowService.kt:261-341](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L261-L341)). In the same transaction it does the following ([`replaceCaptain` OrderDeliveryFlowService.kt:413-486](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L413-L486)). It cancels the old assignment and frees the old captain when nothing else is on board. It opens an ASSIGNED row under the pickup-photo rule in force now. It sets the new captain BUSY, or WAITING_SHARED when shared delivery is on and the order has not left. It points the order's delivery person at the new captain and writes a history row that keeps the status. It pushes CAPTAIN_ORDER_UNASSIGNED to the old captain and CAPTAIN_ORDER_ASSIGNED to the new one (DF-018-E006, DF-018-E010). The app opens *Captain Assigned!* with captain, vehicle, ETA and tracking number ([`CaptainReassignedState` order_details_screen.dart:222-240](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L222-L240), [`_DetailRow` captain_assigned_screen.dart:264-287](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/captain_assigned_screen.dart#L264-L287)) (DF-018-E005). After pickup, the new captain's job names the previous captain to collect from. Until he has collected the parcel and started the delivery, he cannot open the locker or confirm delivery ([`custodyHolder` CaptainHandoverRules.kt:63-98](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainHandoverRules.kt#L63-L98), [`isAwaitingHandover` CaptainHandoverRules.kt:40-61](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainHandoverRules.kt#L40-L61)) (DF-018-E009). |
| Source-derived reading | Consistent |
| Next state | Captain Assigned (UI-079). *Done* returns to Order Details, where the timeline names the new captain. The captain side continues in DF-012. |
| Alternative branches | The same captain: the ETA is updated, with no history row and no push. Shared delivery on: the new captain enters the waiting window. |
| Error scenarios | The new captain is busy or offline: 409 *This captain is currently busy* (or offline). The order is delivered, failed or cancelled meanwhile: 409. The captain belongs to another store: 401 instead of 403 (NS-11). Network failure: an error snackbar; a retry with the same captain is harmless. A captain step landing during the swap can overwrite it (DF-018-F002). A stale screen replaces whoever is current (DF-018-F003). |
| Screens | UI-144, UI-079 |
| Rules | DR-081, DR-082 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-018-E004, DF-018-E005, DF-018-E006, DF-018-E008 |
| Findings | DF-018-F001, DF-018-F002, DF-018-F003 |
| Outstanding questions | Q-012 and CF-016: which captains may receive the order (DR-081 product decision), and whether a captain may decline. No decline exists in the build. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-174 | UI-142 | Design 5138:1387, Design 5138:1354 | Order status card: "Ready for delivery → Assigned to delivery", "captain Ahmad assigned", "Contact captain" / "change captain": State variant (overlay on screenshot) | Approve | Unverified | Partially Collected | DF-018-E001, DF-018-E007, DF-018-E011 | Implemented: the latest status row shows the status badges, the actor, the history note naming the captain and *Contact captain* / *Change captain*, plus *Unassign Captain*. The actor is the raw code (VENDOR, or USER for a buyer) and the note is server English (DR-088). The block is also shown to the buyer after reveal (DF-018-F001). Which viewers get the actions is Q-012. No visual equivalence is claimed. |
| DS-174 | UI-143 | Design 5130:1118 | "Change Delivery Captain?" — Unassign & Change Captain / Keep Current Captain: Modal | Approve | Unverified | Partially Collected | DF-018-E002 | Implemented as a bottom sheet with the title, a body, *Unassign & Change Captain* and *Keep Current Captain*, in English and Arabic. A second body is used after pickup. The code declares it was built to node 5130:1118; no visual equivalence is claimed. |
| DS-174 | UI-153 | Design 5213:1116 | Captain assigned and contact actions: Screen | Approve | Unverified | Partially Collected | DF-018-E001 | Implemented as the Order Details screen with the captain actions on the latest status row. The handoff infers the actor (vendor or operator); the audience is Q-012. |
| DS-175 | UI-142 | Design 5138:1387, Design 5138:1354 | Order status card: "Ready for delivery → Assigned to delivery", "captain Ahmad assigned", "Contact captain" / "change captain": State variant (overlay on screenshot) | Approve | Unverified | Partially Collected | DF-018-E001, DF-018-E003 | *Contact captain* on the same row opens the contact sheet. The card's audience waits for Q-012. |
| DS-175 | UI-153 | Design 5213:1116 | Captain assigned and contact actions: Screen | Approve | Unverified | Partially Collected | DF-018-E001, DF-018-E003 | Contact entry on Order Details; audience as above (Q-012). |
| DS-175 | UI-263 | Design 5132:1133 | Call or cancel after contacting the assigned captain: Reference image / action sheet | Approve | Unverified | Partially Collected | DF-018-E003 | Implemented: Call (only with a phone on file), Chat and Cancel. The design shows Call and Cancel; Chat is an addition. Call opens the dialler; call placement is unverified, as in the handoff. |
| DS-176 | UI-143 | Design 5130:1118 | "Change Delivery Captain?" — Unassign & Change Captain / Keep Current Captain: Modal | Approve | Unverified | Partially Collected | DF-018-E002 | Confirm opens the picker. Nothing is unassigned until a replacement is picked, although the body says the captain will be unassigned (DF-018-R03). |
| DS-176 | UI-153 | Design 5213:1116 | Captain assigned and contact actions: Screen | Approve | Unverified | Partially Collected | DF-018-E001 | The flow leaves Order Details for the picker and returns to it. Audience: Q-012. |
| DS-176 | UI-144 | Design 5132:1137 | "Assign Captain" in a running build: three captains, one Offline and greyed: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-018-E004 | Implemented: Assign Captain in reassign mode. The store's active captains except the current one, with name, vehicle, phone and an availability chip. Rows that cannot be assigned are greyed and cannot be selected; Assign stays disabled until a pick; the app bar offers *Unassign Captain*. Chip words: *Available*, *Busy*, *Offline*, *waiting for shared order* (CF-016). |
| DS-177 | UI-143 | Design 5130:1118 | "Change Delivery Captain?" — Unassign & Change Captain / Keep Current Captain: Modal | Approve | Unverified | Partially Collected | DF-018-E002 | Keep, back, the barrier and a drag-down all keep the captain; no request is sent. |
| DS-177 | UI-153 | Design 5213:1116 | Captain assigned and contact actions: Screen | Approve | Unverified | Partially Collected | DF-018-E001 | Returns to the unchanged Order Details. Audience: Q-012. |
| DS-177 | UI-142 | Design 5138:1387, Design 5138:1354 | Order status card: "Ready for delivery → Assigned to delivery", "captain Ahmad assigned", "Contact captain" / "change captain": State variant (overlay on screenshot) | Approve | Unverified | Partially Collected | DF-018-E001 | The row and its actions are unchanged after Keep. Audience: Q-012. |
| DS-178 | UI-144 | Design 5132:1137 | "Assign Captain" in a running build: three captains, one Offline and greyed: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-018-E004 | *Assign Captain* returns the pick to Order Details, which sends the reassign. Which states can be chosen: CF-016, DR-081. |
| DS-178 | UI-079 | Design 4570:2035, Design 5132:1352 | "Captain Assigned!" — captain, vehicle, ETA, tracking number: Primary screen | Approve | Unverified | Partially Collected | DF-018-E005 | Implemented: the screen used after the first assignment, opened in reassign mode, with captain, vehicle, ETA and tracking number; *Done* returns to Order Details. The ETA is the fixed 15-minute value the app sends, not an estimate. |
| — | UI-145 | Design 5240:1133 | "Operations": day schedule in 30-minute windows. captain block with Chat / Call / Assign Another Captain. "Assign delivery agent": Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-018-E013 | Implemented separately, for subscription service cycles, not store orders. Today's cycles are grouped by slot. Each cycle offers *Assign delivery agent*, or Call/Chat, *Change Captain* and Unassign. Other days and 30-minute windows were not traced. |

### Screen observations

No screen of this flow was observed in build 19, so every row rests on source and handoff text. The confirmation sheet and its two bodies exist in English and Arabic. The Arabic copy was not reviewed by a native editor. Visual equivalence with the Figma nodes is not claimed (D06).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-081 · A ready order is assigned to one of the vendor's captains, chosen from a list showing vehicle and availability.

| Field | Value |
|---|---|
| Requirement | A ready order is assigned to one of the vendor's captains, chosen from a list showing vehicle and availability. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Order Ready For Delivery |
| Enforced at | App: the picker filter ([`isCaptainAssignable` vendor_delivery_common.dart:135-143](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L135-L143)). Backend: [`reassignCaptain` OrderDeliveryFlowService.kt:261-341](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L261-L341) (the captain belongs to the order's store, is ACTIVE, and is AVAILABLE or WAITING_SHARED). |
| Implementation behaviour | Implemented: in this flow the rule applies to the replacement. The list holds the store's ACTIVE captains except the current one. Only AVAILABLE and WAITING_SHARED can be chosen, in the app and on the server (DF-018-E004, DF-018-E006). |
| User-facing behaviour | Implemented: name, vehicle, phone and an availability chip per row; Busy and Offline rows are greyed (DF-018-E004). |
| Exceptions | A captain from another store is refused with 401 (NS-11). The buyer of a non-relay order can load the same list (DF-009-F001). |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-018-E004, DF-018-E006 |
| Rationale | The rule's own product decision, whether a busy or offline captain can receive an assignment, belongs to Q-012. The availability words are CF-016. |
| Findings | — (DF-009-F001) |

### DR-082 · After assignment the vendor sees the captain, vehicle, estimated time and a tracking number.

| Field | Value |
|---|---|
| Requirement | After assignment the vendor sees the captain, vehicle, estimated time and a tracking number. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Captain assigned |
| Enforced at | App: [`CaptainAssignedScreen` captain_assigned_screen.dart:11-39](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/captain_assigned_screen.dart#L11-L39) and [`_DetailRow` captain_assigned_screen.dart:264-287](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/captain_assigned_screen.dart#L264-L287). Backend: the reassign response carries name, vehicle, ETA and the package code as tracking number. |
| Implementation behaviour | Implemented: after a reassign the same screen opens in reassign mode with the four values (DF-018-E005). |
| User-facing behaviour | Implemented: captain, vehicle, ETA and tracking number; *Done* returns to Order Details (DF-018-E005). |
| Exceptions | The ETA is the fixed 15 minutes the app sends, not a computed estimate. |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-018-E005 |
| Rationale | The design is clear. Q-012 decides who may assign and what the states mean, not what the confirmation shows, so it does not affect this rule. |
| Findings | — |

### DR-087 · A vendor can unassign the current captain from an order and then choose another, after confirming.

| Field | Value |
|---|---|
| Requirement | A vendor can unassign the current captain from an order and then choose another, after confirming. |
| Supporting evidence | Handoff: Depicted example · Business policy · authorization or eligibility · Approval pending; actor Vendor; when Order assigned to a captain / Change confirmed |
| Enforced at | App: the confirmation and the picker (DF-018-E002, DF-018-E004). Backend: [`reassignCaptain` OrderDeliveryFlowControllers.kt:184-210](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L184-L210), [`unassignCaptain` OrderDeliveryFlowControllers.kt:212-220](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L212-L220), [`authorizeDeliveryManager` OrderDeliveryFlowService.kt:547-551](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L547-L551). |
| Implementation behaviour | Implemented: the store owner, an administrator and the buyer of a non-relay order may reassign or unassign. Both are allowed in ASSIGNED_TO_DELIVERY and IN_TRANSIT while an assignment is live, so until delivery. The swap is atomic; nothing is unassigned before a replacement is chosen (DF-018-E006, DF-018-E007). |
| User-facing behaviour | Implemented: confirmation first; Change is disabled with a note outside those states; after pickup the text explains the handover (DF-018-E002). |
| Exceptions | After pickup the replacement collects the parcel from the previous captain. Separate *Unassign Captain* actions remove the captain without a replacement. |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-018-E002, DF-018-E006, DF-018-E007 |
| Rationale | The rule's product decision, through which order state the vendor may replace the captain, is open under Q-012. Built answer: until delivered, with a handover after pickup. The extra actor is DF-018-F001. |
| Findings | DF-018-F001, DF-018-F002, DF-018-F003 |

### DR-088 · The order's status card shows the step from "Ready for delivery" to "Assigned to delivery", who acted ("Vendor"), the assigned captain, and the actions "Contact captain" and "change captain".

| Field | Value |
|---|---|
| Requirement | The order's status card shows the step from "Ready for delivery" to "Assigned to delivery", who acted ("Vendor"), the assigned captain, and the actions "Contact captain" and "change captain". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Captain assigned |
| Enforced at | App: [`oldStatus` status_widget.dart:96-104](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/status_widget.dart#L96-L104), [`actorType` status_widget.dart:105-113](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/status_widget.dart#L105-L113), [`changeReason` status_widget.dart:116-126](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/status_widget.dart#L116-L126), [`latestRowFooter` status_widget.dart:152-156](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/status_widget.dart#L152-L156). Backend: [`captainChangedNote` OrderDeliveryFlowService.kt:66-76](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L66-L76). |
| Implementation behaviour | Implemented: each row shows the old and new status badges (one badge when they are equal), the actor code, the history note and, on the latest row, the captain actions. A captain change keeps the status, so its row shows one badge and the note *Captain {new} assigned (replacing {old})* (DF-018-E011). |
| User-facing behaviour | Implemented: the actor is the raw code (VENDOR; USER when the buyer acted), not *Vendor*. In Arabic the actor code and the server note stay in English. The buyer receives the full status history, so a captain-change note names both captains before the reveal rule shows the captain (DF-018-E011, DF-018-E007). |
| Exceptions | The actions appear only on a live delivery leg with a live assignment (DF-018-E001). |
| Consistency | Partly consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-018-E001, DF-018-E011 |
| Rationale | Which viewers get *change captain* is part of Q-012. The raw actor and the English note affect every status row, not only this flow; they are proposed as a shared item, not a DF-018 finding. |
| Findings | — |

### DR-089 · The vendor's Operations view lists scheduled service deliveries per day in 30-minute windows. An assigned order shows the captain with Chat, Call and "Assign Another Captain". An unassigned one shows "Assign delivery agent".

| Field | Value |
|---|---|
| Requirement | The vendor's Operations view lists scheduled service deliveries per day in 30-minute windows. An assigned order shows the captain with Chat, Call and "Assign Another Captain". An unassigned one shows "Assign delivery agent". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens the Operations schedule |
| Enforced at | App: [`_assignAgent` vendor_operations_today_screen.dart:83-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/vendor_operations_today_screen.dart#L83-L96), [`_changeAgent` vendor_operations_today_screen.dart:98-116](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/vendor_operations_today_screen.dart#L98-L116), [`vendor_ops_assign_agent` operation_cycle_card.dart:370-381](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart#L370-L381), [`change_captain_action` operation_cycle_card.dart:703-731](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart#L703-L731). DB: one live agent per service-cycle leg ([`ux_scca_live_leg` V129__service_cycle_delivery_agents.sql:40-44](../../local/source/3lababee-new/src/main/resources/db/migration/V129__service_cycle_delivery_agents.sql#L40-L44)). |
| Implementation behaviour | Implemented: a today view of subscription service cycles, grouped by slot. An unassigned cycle shows *Assign delivery agent*. An assigned one shows the agent with Call/Chat, *Change Captain* (with the same confirmation) and Unassign. A change sends nothing until a replacement is picked (DF-018-E013). |
| User-facing behaviour | Implemented: as above. *Assign Another Captain* reads *Change Captain*. Other days and 30-minute windows were not traced. |
| Exceptions | This path serves service cycles, not store orders; it does not use the order reassign endpoint. |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-018-E013 |
| Rationale | The rule's product decision, which schedule and contact actions the vendor gets, is open under Q-012. Its board states are Q-022, which is not linked to this flow. The design's per-day windows were not confirmed. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Vendors can recover from a captain who cannot deliver, at any point before delivery, without cancelling the order. Gaps: a customer can change the store's captain (DF-018-F001); a captain replaced after pickup earns nothing for his part, and no rule says whether he should (DF-018-R02); no reason is kept for a change, which weakens dispute handling (DF-018-R01). | DF-018-E006, DF-018-E007, DF-018-E012 | DF-018-F001, DF-018-R01, DF-018-R02 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | All three branches (keep, change, contact) are built, and unassign without a replacement is added. Open decisions: who may replace and until when (Q-012), which availability states can be chosen and what they are called (CF-016), whether a captain may decline, and what the customer is told. The Operations screen of the design is built for service cycles, not store orders. | DF-018-E002, DF-018-E004, DF-018-E013 | Q-012, CF-016, DF-018-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Clear and safe: the default keeps the captain, the after-pickup text explains the handover, and greyed rows cannot be picked. Friction: the confirmation says the captain *will be unassigned* before a pick; a plain unassign sends the old captain a *reassigned to another captain* push; the timeline shows raw actor codes and English notes; pushes are English by default (DF-031-F007). The code declares that larger text scales were handled; accessibility was not exercised. | DF-018-E002, DF-018-E010, DF-018-E011 | DF-018-R03, DF-018-R01 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strong points: one transaction under the order-row lock, a shared server rule for when a captain can be changed, same-captain idempotency, an expected-captain guard on unassign, a handover model from timestamps and history, chat that follows the live assignment, and no captain location to revoke. Gaps: captain steps are not serialized with the swap, and there is no version or live-assignment constraint (DF-018-F002); reassign has no expected-captain guard (DF-018-F003); an ownership refusal returns 401 instead of 403 (DF-018-R04); the bloc calls a raw HTTP client with no use case or repository (matrix rows *missing*). Shared issues: SYS-F001, SYS-F002 and SYS-F003 (order status history). SYS-F012 applies at the authentication layer only; these handlers admit only the buyer, the store owner and administrators. | DF-018-E006, DF-018-E008, DF-018-E009, DF-018-E014, DF-018-E015 | DF-018-F002, DF-018-F003, DF-018-R04 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Vendors can recover on their own, and the history keeps who changed what. Support lacks the reason for a change, and the actor is a raw code. The admin reassign path has an idempotency key, a reason and a version check, but no CMS page (SYS-F004). A vendor is not told when the buyer or an administrator changes the captain. | DF-018-E006, DF-018-E011, DF-018-E014 | DF-018-R01 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Record who changed the captain and why, and tell the people affected: a reason on every change, a translated actor and reason on the timeline, a notice to the vendor when someone else changes the captain, and a notice to the customer when a revealed captain changes. | DF-018-E006, DF-018-E010, DF-018-E011 | DF-018-R01 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The flow needs sign-in, a backend, a fictional vendor with at least two active captains and an order with an assigned captain. The isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-018). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Vendor app: Order Details of an order in ASSIGNED_TO_DELIVERY or IN_TRANSIT, latest status row. Operations (UI-145): the vendor services Operations screen. |
| Evidence still needed | Use the approved non-production backend with a fictional vendor, three fictional captains (Available, Busy, Offline) and fictional customers. Capture, in English and Arabic: the status row before and after pickup, the confirmation (both bodies), Keep, the picker with greyed rows and the empty view, a swap before and after pickup, *Captain Assigned!*, a plain unassign, the old and new captain's job screens and pushes, and the buyer's view after reveal. Retest DF-018-F001 to DF-018-F003 with parallel sessions. Do not operate lockers or contact live boards. |

## 8. Source traceability

Roots: mobile `mobile-codex-release-feedback-20261025/`; backend `3lababee-new/src/main/kotlin/org/cyber/alababee/`; migrations `3lababee-new/src/main/resources/db/migration/`; cms `3lababee-cms-portal-only/`.

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06). Nodes kept: Design 5138:1387, 5138:1354, 5130:1118, 5213:1116, 5132:1133, 5132:1137, 4570:2035, 5132:1352, 5240:1133 | — | — | The designed transitions rest on handoff text | — |
| All | APK | Unverified: not reachable without sign-in and a backend; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| All | CMS | Not applicable: the vendor changes the captain in the app. The admin reassign API has no CMS page (SYS-F004) | — | — | — | DF-018-E014 |
| DS-174 | Flutter | [`StatusWidget` order_details_screen.dart:148-155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L148-L155) | `StatusWidget` | 148-155 | Captain actions on the latest status row; the comment says vendor only | DF-018-E001 |
| DS-174 | Flutter | [`VendorCaptainTimelineActions` vendor_captain_timeline_actions.dart:30-77](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L30-L77) | `VendorCaptainTimelineActions` | 30-77 | The block's gate and the change availability | DF-018-E001 |
| DS-174 | Flutter | [`canReassignStoreOrderCaptain` store_order_captain_reassign_gate.dart:5-14](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/store_order_captain_reassign_gate.dart#L5-L14) | `canReassignStoreOrderCaptain` | 5-14 | Server flag decides for "receiver and vendor"; the view mode is ignored | DF-018-E001, DF-018-E007 |
| DS-174 | Flutter | [`showsAssignedCaptainCardOnOrderDetails` store_order_captain_reassign_gate.dart:24-32](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/store_order_captain_reassign_gate.dart#L24-L32) | `showsAssignedCaptainCardOnOrderDetails` | 24-32 | Block shown on a live leg with a captain | DF-018-E001 |
| DS-174 | Flutter | [`assigned_captain_change_unavailable_note` vendor_captain_timeline_actions.dart:252-264](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L252-L264) | `assigned_captain_change_unavailable_note` | 252-264 | Note when the captain cannot be changed | DF-018-E001 |
| DS-174 | Flutter | [`_readAssignedCaptain` order_details_bloc.dart:441-470](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L441-L470) | `_readAssignedCaptain` | 441-470 | Captain read for any viewer on a live leg; failures hidden | DF-018-E001, DF-018-E007 |
| DS-174 | Flutter | [`_confirmChange` vendor_captain_timeline_actions.dart:129-191](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L129-L191) | `_confirmChange` | 129-191 | Confirmation, after-pickup copy, picker, reassign or unassign | DF-018-E002 |
| DS-174 | Flutter | [`ChangeDeliveryPersonCopy` change_delivery_person_dialog.dart:64-124](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/change_delivery_person_dialog.dart#L64-L124) | `ChangeDeliveryPersonCopy` | 64-124 | Copy sets before and after pickup | DF-018-E002 |
| DS-174 | Flutter | [`change_captain_title` en.json:2909-2916](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2909-L2916) | `change_captain_title` | 2909-2916 | Title, both bodies, confirm, keep, done | DF-018-E002 |
| DS-174 | API | [`fetchAssignedCaptain` order_reassign_captain_api.dart:63-78](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/order_reassign_captain_api.dart#L63-L78) | `fetchAssignedCaptain` | 63-78 | Second read of the order details for the captain block | DF-018-E001 |
| DS-174 | Backend | [`assignedCaptainFor` OrderDeliveryFlowService.kt:499-519](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L499-L519) | `assignedCaptainFor` | 499-519 | Live captain with phone and `canReassign` | DF-018-E001 |
| DS-174 | Backend | [`assignedCaptain` OrderService.kt:1277-1285](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1277-L1285) | `assignedCaptain` | 1277-1285 | Returned to store and admin, and to the buyer after reveal | DF-018-E007 |
| DS-174 | Backend | [`REASSIGNABLE_ORDER_STATUSES` CaptainHandoverRules.kt:25-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainHandoverRules.kt#L25-L38) | `REASSIGNABLE_ORDER_STATUSES` | 25-38 | States and assignment statuses that allow a change | DF-018-E006 |
| DS-174 | Flutter | [`actorType` status_widget.dart:105-113](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/status_widget.dart#L105-L113) | `actorType` | 105-113 | Raw actor code on each row | DF-018-E011 |
| DS-175 | Flutter | [`showCaptainContactSheet` vendor_captain_timeline_actions.dart:311-367](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L311-L367) | `showCaptainContactSheet` | 311-367 | Call (with a phone), Chat, Cancel | DF-018-E003 |
| DS-175 | Flutter | [`launchCaptainCall` captain_common.dart:127-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_common.dart#L127-L142) | `launchCaptainCall` | 127-142 | Dialler through `tel:`; failure callback | DF-018-E003 |
| DS-175 | Flutter | [`_openChat` vendor_captain_timeline_actions.dart:109-127](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L109-L127) | `_openChat` | 109-127 | Delivery chat, vendor channel | DF-018-E003 |
| DS-175 | Backend | [`storeCaptainOf` DeliveryChatParticipantResolver.kt:229-236](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/deliverychat/service/DeliveryChatParticipantResolver.kt#L229-L236) | `storeCaptainOf` | 229-236 | Chat participant is the live captain | DF-018-E003 |
| DS-176 | Flutter | [`showChangeDeliveryPersonDialog` change_delivery_person_dialog.dart:126-151](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/change_delivery_person_dialog.dart#L126-L151) | `showChangeDeliveryPersonDialog` | 126-151 | Only the explicit confirm resolves true | DF-018-E002 |
| DS-176 | Flutter | [`AssignCaptainScreen` assign_captain_screen.dart:26-57](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L26-L57) | `AssignCaptainScreen` | 26-57 | Reassign mode, exclusion, order-scoped list | DF-018-E004 |
| DS-176 | Flutter | [`_loadCaptains` assign_captain_screen.dart:94-132](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L94-L132) | `_loadCaptains` | 94-132 | List source, ACTIVE filter, current captain removed | DF-018-E004 |
| DS-176 | Flutter | [`_CaptainRadioCard` assign_captain_screen.dart:389-475](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L389-L475) | `_CaptainRadioCard` | 389-475 | Row content; greyed rows cannot be selected | DF-018-E004 |
| DS-176 | Flutter | [`AvailabilityChip` vendor_delivery_common.dart:145-185](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L145-L185) | `AvailabilityChip` | 145-185 | Availability words per list | DF-018-E004 |
| DS-176 | Flutter | [`unassignCaptainFromPicker` assign_captain_screen.dart:188-219](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L188-L219) | `unassignCaptainFromPicker` | 188-219 | App-bar unassign | DF-018-E004 |
| DS-176 | API | [`availableCaptains` order_reassign_captain_api.dart:17-25](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/order_reassign_captain_api.dart#L17-L25) | `availableCaptains` | 17-25 | Order-scoped roster call | DF-018-E004 |
| DS-176 | API | [`getVendorCaptains` alababee_api.dart:591-592](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L591-L592) | `getVendorCaptains` | 591-592 | Selected store's roster call | DF-018-E004 |
| DS-176 | Backend | [`availableCaptains` OrderDeliveryFlowControllers.kt:164-168](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L164-L168) | `availableCaptains` | 164-168 | Order-scoped roster endpoint | DF-018-E004 |
| DS-176 | Backend | [`availableCaptains` OrderDeliveryFlowService.kt:553-569](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L553-L569) | `availableCaptains` | 553-569 | ACTIVE captains with phone, for store or buyer | DF-018-E004, DF-018-E007 |
| DS-176 | Backend | [`listCaptains` VendorDeliveryService.kt:184-189](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L184-L189) | `listCaptains` | 184-189 | Team of the selected store | DF-018-E004 |
| DS-176 | Backend | [`unassignCaptain` OrderDeliveryFlowService.kt:343-391](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L343-L391) | `unassignCaptain` | 343-391 | Unassign with the expected-captain guard | DF-018-E006 |
| DS-177 | Flutter | [`change_delivery_person_keep` change_delivery_person_dialog.dart:224-239](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/change_delivery_person_dialog.dart#L224-L239) | `change_delivery_person_keep` | 224-239 | Keep pops false | DF-018-E002 |
| DS-177 | API | Not applicable: Keep sends no request | — | — | — | — |
| DS-178 | Flutter | [`_assignCaptain` assign_captain_screen.dart:134-170](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L134-L170) | `_assignCaptain` | 134-170 | Reassign mode returns the pick without a request | DF-018-E005 |
| DS-178 | Flutter | [`ReassignCaptainEvent` order_details_event.dart:75-97](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_event.dart#L75-L97) | `ReassignCaptainEvent` | 75-97 | Reassign and unassign events | DF-018-E005 |
| DS-178 | Flutter | [`reassignCaptain` order_details_bloc.dart:565-613](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L565-L613) | `reassignCaptain` | 565-613 | Double-tap guard, request, error snackbar | DF-018-E005 |
| DS-178 | Flutter | [`kDefaultCaptainEtaMinutes` vendor_delivery_common.dart:17](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L17) | `kDefaultCaptainEtaMinutes` | 17 | Fixed 15-minute ETA | DF-018-E005 |
| DS-178 | Flutter | [`CaptainReassignedState` order_details_screen.dart:222-240](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L222-L240) | `CaptainReassignedState` | 222-240 | Opens Captain Assigned in reassign mode | DF-018-E005 |
| DS-178 | Flutter | [`_DetailRow` captain_assigned_screen.dart:264-287](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/captain_assigned_screen.dart#L264-L287) | `_DetailRow` | 264-287 | Captain, vehicle, ETA, tracking number | DF-018-E005 |
| DS-178 | API | [`reassignOrderCaptain` order_reassign_captain_api.dart:37-61](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/order_reassign_captain_api.dart#L37-L61) | `reassignOrderCaptain` | 37-61 | One atomic request; declared never two-step | DF-018-E005 |
| DS-178 | Backend | [`reassignCaptain` OrderDeliveryFlowControllers.kt:184-210](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L184-L210) | `reassignCaptain` | 184-210 | Endpoint and its declared contract | DF-018-E006 |
| DS-178 | Backend | [`ReassignCaptainRequest` DeliveryFlowDtos.kt:262-277](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/DeliveryFlowDtos.kt#L262-L277) | `ReassignCaptainRequest` | 262-277 | captainId and ETA only; no expected captain, no reason | DF-018-E006 |
| DS-178 | Backend | [`reassignCaptain` OrderDeliveryFlowService.kt:261-341](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L261-L341) | `reassignCaptain` | 261-341 | Lock, caller, state, same captain, new-captain checks | DF-018-E006 |
| DS-178 | Backend | [`replaceCaptain` OrderDeliveryFlowService.kt:413-486](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L413-L486) | `replaceCaptain` | 413-486 | Swap, availability, history, both pushes | DF-018-E006, DF-018-E010 |
| DS-178 | Backend | [`authorizeDeliveryManager` OrderDeliveryFlowService.kt:547-551](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L547-L551) | `authorizeDeliveryManager` | 547-551 | Buyer of a non-relay order, else store owner or admin | DF-018-E007 |
| DS-178 | Backend | [`findByOrderIdForUpdate` OrdersRepo.kt:190-196](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/repository/OrdersRepo.kt#L190-L196) | `findByOrderIdForUpdate` | 190-196 | Order-row lock used by the swap | DF-018-E008 |
| DS-178 | Backend | [`verifyPickup` CaptainOrderService.kt:207-234](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L207-L234) | `verifyPickup` | 207-234 | Captain pickup with a plain read and save | DF-018-E008 |
| DS-178 | Backend | [`deliver` CaptainOrderService.kt:594-678](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L594-L678) | `deliver` | 594-678 | Delivery, cash marked paid, fee on the assignment | DF-018-E008, DF-018-E012 |
| DS-178 | Backend | [`custodyHolder` CaptainHandoverRules.kt:63-98](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainHandoverRules.kt#L63-L98) | `custodyHolder` | 63-98 | Who holds the parcel after a change | DF-018-E009 |
| DS-178 | Backend | [`CAPTAIN_ORDER_UNASSIGNED` AppPushEventType.kt:112-119](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushEventType.kt#L112-L119) | `CAPTAIN_ORDER_UNASSIGNED` | 112-119 | Captain push events and default text | DF-018-E010 |
| DS-178 | External | Unverified: push delivery depends on provider configuration that was not read. [`notifyOrderDeliveryFlowEvent` AppPushNotificationService.kt:742-761](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L742-L761) | `notifyOrderDeliveryFlowEvent` | 742-761 | Asynchronous push with default text | DF-018-E010 |
| DS-178 | DB | [`order_captain_assignments` V96__delivery_flow_enhancement.sql:94-107](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L94-L107) | `order_captain_assignments` | 94-107 | Assignment table with plain indexes only | DF-018-E008 |
| DS-178 | DB | [`addStatusHistory` OrdersEntity.kt:325-352](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L325-L352) | `addStatusHistory` | 325-352 | History row and status sequence | DF-018-E006, DF-018-E011 |
| — | Flutter | [`_changeAgent` vendor_operations_today_screen.dart:98-116](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/vendor_operations_today_screen.dart#L98-L116) | `_changeAgent` | 98-116 | Service-cycle agent change (UI-145, DR-089) | DF-018-E013 |
| — | Flutter | [`vendor_ops_assign_agent` operation_cycle_card.dart:370-381](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart#L370-L381) | `vendor_ops_assign_agent` | 370-381 | *Assign delivery agent* on an unassigned cycle | DF-018-E013 |
| — | DB | [`ux_scca_live_leg` V129__service_cycle_delivery_agents.sql:40-44](../../local/source/3lababee-new/src/main/resources/db/migration/V129__service_cycle_delivery_agents.sql#L40-L44) | `ux_scca_live_leg` | 40-44 | One live agent per service leg (no equivalent for orders) | DF-018-E013, DF-018-E008 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 The same captain is picked | DS-178 | Validation | Source-derived | No change | The picker excludes the current captain and the app ignores the same ID. The server returns the current assignment and only updates the ETA, with no push | Partially Collected | DF-018-E004, DF-018-E005, DF-018-E006 | — |
| NS-2 No assignable captain (all Busy or Offline) | DS-176 | Validation | Source-derived | Designed: Offline shown greyed (UI-144) | Greyed rows cannot be selected; Assign stays disabled. The vendor can go back (captain kept) or unassign | Partially Collected | DF-018-E004 | — (CF-016) |
| NS-3 No other active captain in the team | DS-176 | Validation | Source-derived | Proposed (platform practice): a clear empty state with a way back | Empty view; back keeps the captain | Partially Collected | DF-018-E004 | — |
| NS-4 The chosen captain becomes Busy or Offline before Assign | DS-178 | Concurrency | Source-derived | A clear refusal; the old captain stays | The live list clears the selection. If the request is already sent, the server settles the waiting window and refuses with 409 *This captain is currently busy*; the swap does not happen | Partially Collected | DF-018-E004, DF-018-E006 | — |
| NS-5 The new captain declines | DS-178 | Business rule | Source-derived | Undefined (Q-012) | No accept or decline exists for captains. A captain with live jobs cannot change his availability (*Finish your active deliveries before changing your status*) | Partially Collected | DF-018-E009 | — (Q-012, DF-018-R02) |
| NS-6 Network failure or timeout during reassign | DS-178 | Offline | Source-derived | Proposed (platform practice): a clear error and a safe retry | Error snackbar. The swap is one transaction, and a retry with the same captain is harmless | Partially Collected | DF-018-E005, DF-018-E006 | — |
| NS-7 The order is delivered, failed or cancelled while the picker is open | DS-178 | Concurrency | Source-derived | A clear refusal | 409 *This order is … and its captain can no longer be changed*, shown in a snackbar. Any token holder can cancel an order in transit (DF-007-F003) | Partially Collected | DF-018-E006 | — |
| NS-8 Someone else changed the captain after the screen loaded | DS-176, DS-178 | Concurrency | Source-derived | Implemented (declared in the code) for unassign: refuse and ask for a refresh | Reassign replaces whoever is current; unassign refuses with 409 | Verified | DF-018-E006 | DF-018-F003 |
| NS-9 A captain step lands during the swap (pickup, out for delivery, deliver) | DS-178 | Concurrency | Source-derived | Proposed (platform practice): one consistent outcome | The captain's write can overwrite the swap. A removed captain can keep a live job, go out for delivery and open the destination door | Verified | DF-018-E008 | DF-018-F002 |
| NS-10 The buyer opens the order after the captain is revealed | DS-174, DS-176, DS-178 | Permission | Source-derived | Designed: the vendor changes the captain | Change and Unassign appear for the buyer; the buyer can replace or remove the captain | Verified | DF-018-E007 | DF-018-F001 |
| NS-11 A captain from another store (multi-store vendor with another store selected) | DS-178 | Permission | Source-derived | Implemented (declared in the code): 403 for ownership checks | 401 *This captain belongs to another vendor*. The app refreshes the token, retries once and then shows the error. Whether a vendor can open another store's order while a different store is selected was not traced | Partially Collected | DF-018-E004, DF-018-E006, DF-018-E014 | — (DF-018-R04) |
| NS-12 Change after pickup | DS-176, DS-178 | State | Source-derived | Designed: not specified | The text names the holder. The new captain's job shows the previous captain's name and phone. He cannot open the locker or deliver until he has collected the parcel and started the delivery | Partially Collected | DF-018-E002, DF-018-E009 | — |
| NS-13 The vendor starts the delivery after a swap before departure | DS-178 | State | Unverified | The new captain proves custody before the order is on the road | Start Delivery marks the live assignment on the road. Whether this needs the new captain's pickup photo depends on configuration that was not read (code default: required) | Partially Collected | DF-018-E009 | — |
| NS-14 The old captain left the parcel in the locker but did not confirm, then was replaced | DS-178 | Hardware | Unverified | The new captain or operations can complete the delivery | The once-per-leg door rule is keyed by the reservation, not by the captain, and may block a second opening while the compartment is occupied. Not exercised | Partially Collected | DF-018-E009 | — |
| NS-15 The removed captain's view of the order | DS-178 | Privacy | Source-derived | Proposed (security baseline): only what a handover needs | His job reads *Unassigned* and its actions are hidden. The customer phone is withheld. The customer name, address and package code stay visible. Chat access ends | Partially Collected | DF-018-E009 | — (DF-018-R05) |
| NS-16 Push text for a plain unassign | DS-176 | Copy | Source-derived | Proposed (platform practice): text that matches the action | The same *reassigned to another captain … hand it to them* push is sent when nobody replaces him | Partially Collected | DF-018-E010 | — (DF-018-R03) |
| NS-17 An Arabic-speaking captain receives the push | DS-178 | Localization | Source-derived | Text in the captain's language | English default text, because the language is never sent to the server (DF-031-F007) | Partially Collected | DF-018-E010 | — |
| NS-18 The customer during a swap | DS-178 | Notification | Source-derived | Undefined | No customer push. The order card follows the live assignment on refresh. The status history, which the buyer receives, names both captains even before the reveal | Partially Collected | DF-018-E010, DF-018-E011 | — (DF-018-R01) |
| NS-19 Double tap on Assign | DS-178 | Retry | Source-derived | One change | The bloc ignores a second event while a reassign is running; the server is idempotent for the same captain | Partially Collected | DF-018-E005, DF-018-E006 | — |
| NS-20 The picker is closed without a selection | DS-176 | Cancellation | Source-derived | Designed: Keep returns to the assigned order | Nothing is sent and the captain stays | Partially Collected | DF-018-E002, DF-018-E004 | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-018-E001 | Source citation | Flutter, API, Backend | mobile: `lib/presentation/screens/order_details/order_details_screen.dart:148-155`; `lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart:30-77, 196-268`; `lib/utils/store_order_captain_reassign_gate.dart:1-32`; `lib/presentation/screens/order_details/bloc/order_details_bloc.dart:63-70, 441-470`; `lib/data/api_services/order_reassign_captain_api.dart:63-78`; `assets/translations/en.json:2886-2908` and the same keys in `ar.json`. backend: `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:488-519` | 2026-12-24 | Yes | DS-174, DS-175, DS-176, DS-177, UI-142, UI-153, DR-088, AC-1 |
| DF-018-E002 | Source citation | Flutter | mobile: `lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart:79-98, 129-191`; `lib/presentation/widgets/change_delivery_person_dialog.dart:1-17, 64-151, 224-239`; `lib/utils/store_order_captain_reassign_gate.dart:16-22`; `assets/translations/en.json:2909-2916, 3325-3329` and the same keys in `ar.json:2910-2914, 3325-3329` | 2026-12-24 | Yes | DS-174, DS-176, DS-177, UI-143, DR-087, AC-1, AC-2 |
| DF-018-E003 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart:100-127, 311-367`; `lib/presentation/screens/captain_flow/captain_common.dart:127-142`; `assets/translations/en.json:2886-2898`. backend: `main/deliverychat/service/DeliveryChatParticipantResolver.kt:92-125, 229-236` | 2026-12-24 | Yes | DS-175, UI-142, UI-153, UI-263, AC-3 |
| DF-018-E004 | Source citation | Flutter, API, Backend | mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart:26-57, 94-132, 188-219, 230-300, 389-475`; `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart:119-185`; `lib/data/api_services/order_reassign_captain_api.dart:17-25`; `lib/data/api_services/alababee_api.dart:591-592`; `assets/translations/en.json:575, 590, 696-697, 702-703, 858`. backend: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:164-168, 373-382`; `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:553-569`; `main/order/deliveryflow/service/VendorDeliveryService.kt:184-189, 527-529`; `main/shops/repo/provider/ProviderOwnershipOperations.kt:28-42` | 2026-12-24 | Yes | DS-176, DS-178, UI-144, DR-081, AC-2 |
| DF-018-E005 | Source citation | Flutter, API | mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart:134-170`; `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart:17`; `lib/presentation/screens/order_details/bloc/order_details_bloc.dart:51-57, 198-210, 565-640`; `lib/presentation/screens/order_details/bloc/order_details_event.dart:75-97`; `lib/data/api_services/order_reassign_captain_api.dart:27-61`; `lib/presentation/screens/order_details/order_details_screen.dart:222-245`; `lib/presentation/screens/vendor_flow/vendor_delivery/captain_assigned_screen.dart:11-39, 264-287`; `lib/application/app_router.dart:1335-1358`; `lib/common/constants/routes.dart:124-125` | 2026-12-24 | Yes | DS-176, DS-178, UI-079, DR-082 |
| DF-018-E006 | Source citation | API, Backend, DB | backend: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:184-220`; `main/order/deliveryflow/dto/DeliveryFlowDtos.kt:262-277`; `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:55-76, 247-341, 343-391, 393-486, 596-616`; `main/order/deliveryflow/service/CaptainHandoverRules.kt:25-38`; `main/order/domain/OrdersEntity.kt:325-352` | 2026-12-24 | Yes | DS-174, DS-176, DS-178, DR-081, DR-087 |
| DF-018-E007 | Source citation and cross-reference | Backend, Flutter | backend: `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:547-551, 553-569, 571-578`; `main/order/service/OrderService.kt:1209-1227, 1270-1316`; `main/order/deliveryflow/domain/DeliveryPartnerRevealRule.kt:7-29`; `main/order/dispatch/courier/DispatchCourierService.kt:99-103`. mobile: `lib/utils/store_order_captain_reassign_gate.dart:1-32`; `lib/presentation/screens/order_details/order_details_screen.dart:148-155`; `lib/presentation/screens/order_details/bloc/order_details_bloc.dart:63-70, 441-470`; `lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart:153-178`; `lib/presentation/screens/order_details/widgets/action_widget.dart:225-245`. Cross-reference: `local/evidence/shared/SYS-E024-authorization-sweep.md` (no class A or B entry for these handlers); DF-009-E012, DF-009-E013 | 2026-12-24 | Yes | DS-174, DS-176, DS-178, UI-142, DR-087, DR-088, DF-018-F001 |
| DF-018-E008 | Source citation, migration citation and search | Backend, DB | backend: `main/order/repository/OrdersRepo.kt:190-196`; `main/order/deliveryflow/service/CaptainOrderService.kt:207-234, 246-309, 311-323, 594-678, 1012-1046`; `main/order/deliveryflow/repo/DeliveryFlowRepositories.kt:93-108`; `main/order/domain/OrdersEntity.kt:285-309`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:239-345`. migrations: `V96__delivery_flow_enhancement.sql:76-107`; `V129__service_cycle_delivery_agents.sql:40-44`. Search 1: callers of `findByOrderIdForUpdate`: `OrderDeliveryFlowService.kt`, `DeliveryAdminActionService.kt`, `DeliveryFlowScheduledJobs.kt` (2), `LockerServiceClientImpl.kt`, `DispatchCourierService.kt` (3), `GiftAdminActionService.kt`, `GiftInboxService.kt`; none in `CaptainOrderService.kt`. Search 2: `@Version` and `DynamicUpdate` in `OrdersEntity.kt` and `DeliveryFlowEntities.kt`: no annotation (one comment, *Not a JPA @Version*). Search 3: callers of `lockCurrentForCaptain`: only `CaptainParcelProofService.kt:58` | 2026-12-24 | Yes | DS-178, DR-087, DF-018-F002 |
| DF-018-E009 | Source citation | Backend, Flutter | backend: `main/order/deliveryflow/service/CaptainHandoverRules.kt:40-98`; `main/order/deliveryflow/service/CaptainOrderService.kt:140-165, 1086-1133, 1166-1223`; `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:213-245`; `main/order/deliveryflow/service/CaptainParcelProofPolicy.kt:19-23`; `main/order/deliveryflow/service/CustomerDeliveryContactService.kt:69-86`; `main/locker/access/LockerDoorOpenOnceRules.kt:40-73`; `main/locker/access/LockerDoorOpening.kt:140-145`; `main/order/service/OrderService.kt:894-950`. mobile: `lib/presentation/screens/captain_flow/captain_order_details_screen.dart:349-352, 415, 466`; `lib/application/order_refresh_notifier.dart:53-66` | 2026-12-24 | Yes | DS-178, DR-087, DF-018-F002 |
| DF-018-E010 | Source citation and search | Backend, Flutter | backend: `main/notifications/AppPushEventType.kt:112-119`; `main/notifications/AppPushNotificationService.kt:742-761, 1043-1048`; `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:384-390, 467-484`. mobile: `lib/application/order_refresh_notifier.dart:53-66`. Search: push calls in `OrderDeliveryFlowService.kt` on a captain change: only CAPTAIN_ORDER_UNASSIGNED and CAPTAIN_ORDER_ASSIGNED to captains; none to the buyer or the vendor | 2026-12-24 | Yes | DS-178, DF-031-F007 context |
| DF-018-E011 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/order_details/widgets/status_widget.dart:75-160`. backend: `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:66-76, 459-467`; `main/order/domain/OrderStatusHistory.kt:106-115`; `main/order/domain/OrderEnums.kt:108-115`; `main/order/domain/OrdersEntity.kt:325-352`; `main/order/service/OrderService.kt:1314` | 2026-12-24 | Yes | DS-174, UI-142, DR-088 |
| DF-018-E012 | Source citation | Backend | backend: `main/order/deliveryflow/service/CaptainOrderService.kt:594-678, 908-916, 1139-1143` | 2026-12-24 | Yes | DS-178, DF-018-R02 |
| DF-018-E013 | Source and migration citation | Flutter, DB | mobile: `lib/presentation/screens/vendor_flow/vendor_services/operations/vendor_operations_today_screen.dart:18-116, 140-160`; `lib/presentation/screens/vendor_flow/vendor_services/operations/widgets/operation_cycle_card.dart:370-381, 682-683, 703-731`; `assets/translations/en.json:2874, 2909`. migrations: `V129__service_cycle_delivery_agents.sql:40-44` | 2026-12-24 | Yes | UI-145, DR-089 |
| DF-018-E014 | Source citation | Backend, Flutter | backend: `main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt:90-160`; `main/globalExceptions/handler/Exceptions.kt:188-199`; `main/globalExceptions/GlobalExceptionHandler.kt:292-304`; `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:128-131, 308-312`. mobile: `lib/application/network/auth_interceptor.dart:50-107` | 2026-12-24 | Yes | DS-178, DF-018-F003, DF-018-R04 |
| DF-018-E015 | Search record | Flutter, Backend | mobile `lib/`: search for `DeviceLocationService`, `getCurrentPosition` and `getPositionStream`: used only by map pickers (vendor store, service area, dispatch recipient, delivery address), the locker purchase map and select-locker; nothing in the captain flow. backend: search of the delivery-flow package for a captain location endpoint or column: none. A legacy live-location read (`main/order/service/OrderTrackingService.kt:77-114`) asks an external delivery service by order ID, not by captain; its configuration was not read. Consistent with TRC-G3. Result: nothing location-based to revoke after a change | 2026-12-24 | Yes | DS-178 |

Session evidence is cited, not registered: RTB-E014 marks the sign-in access boundary only ([RUNTIME.md](../RUNTIME.md)).

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-012 | DS-174 and DR-087 (who may replace, and through which state); DS-176, DS-178, UI-144 and DR-081 (which captains may receive the order; decline); UI-142, UI-153 and DR-088 (which viewers get the actions); UI-145 and DR-089 (schedule and contact actions). | These items and the whole flow stay *Notes only*. Built: the store owner, an administrator and the buyer of a non-relay order may replace or remove the captain, until delivery; only Available and waiting captains can receive it; captains cannot decline. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-012) | Drafted |
| CF-016 | DS-176 and DS-178 (UI-144 chips), DR-081 | UI-144 and DR-081 stay *Notes only*. Built: the assignment list reads *Available*, *Busy*, *Offline* and *waiting for shared order*; the same AVAILABLE state reads *online* in the team list; only AVAILABLE and WAITING_SHARED can be chosen. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-016) | Drafted |

## 12. Findings

### DF-018-F001 · The buyer of a shop order sees Change and Unassign once the captain is revealed, and can replace or remove the store's captain while the parcel is on the road

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-018 · DS-174, DS-176, DS-178 · UI-142, UI-143, UI-144 · DR-087, DR-088 |
| Affected actor | The vendor and the store's captains; the buyer |
| Preconditions | A signed-in buyer of a standard store order that has been out for delivery for more than five minutes, or of a store gift order once a captain is assigned. Non-relay orders only. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend and fictional accounts. Static path: 1. The buyer opens the order. 2. The server returns the assigned captain with `canReassign`. 3. The latest status row shows *Contact captain*, *Change captain* and *Unassign Captain*. 4. *Change captain*, confirm, pick one of the store's captains: the reassign succeeds. Or *Unassign Captain* removes the captain. |
| Expected behaviour | Designed: the vendor changes the captain (ticket actors: Vendor, others none; DR-087). Who else may do so is open under Q-012. Implemented (declared in the code), and contradictory: the screen comment says the actions *self-gate on isVendorView*, the bloc says the captain block is *Null on the customer's view*, and the order service says *The buyer's own view leaves this null*. The gate helper says `canReassign` is authoritative *for both receiver and vendor*. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the order details return the assigned captain to the buyer once the reveal rule passes ([`assignedCaptain` OrderService.kt:1277-1285](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1277-L1285), [`isRevealedToOwner` DeliveryPartnerRevealRule.kt:7-29](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryPartnerRevealRule.kt#L7-L29)). The app reads it for any viewer ([`_readAssignedCaptain` order_details_bloc.dart:441-470](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L441-L470)), and the gate ignores the view mode ([`canReassignStoreOrderCaptain` store_order_captain_reassign_gate.dart:5-14](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/store_order_captain_reassign_gate.dart#L5-L14)). For a non-vendor view, `_confirmChange` opens a picker scoped to the order's store ([`_confirmChange` vendor_captain_timeline_actions.dart:129-191](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/vendor_captain_timeline_actions.dart#L129-L191)). The reassign and unassign endpoints admit the buyer of any non-relay order in ASSIGNED_TO_DELIVERY and IN_TRANSIT through [`authorizeDeliveryManager` OrderDeliveryFlowService.kt:547-551](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L547-L551), with no reveal check. The history records the actor USER. No push goes to the vendor ([`replaceCaptain` OrderDeliveryFlowService.kt:413-486](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L413-L486)). After an unassign in transit, the buyer's *Assign a Captain* button returns (DF-009-F001). |
| Evidence IDs | DF-018-E001, DF-018-E006, DF-018-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The delivery-management check that serves courier relay orders also admits buyers of shop orders (DF-009-F001, cited, not restated). The order details and the mobile gate were then extended to show the change actions to the buyer after reveal. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A buyer can take the captain off his own parcel while it is on the road, or swap him, without the store knowing. The parcel then waits for a handover between captains, which delays delivery. |
| Business impact | Rating basis: README 29.2 High (b). It is a permission and goods-custody defect, contained because only a signed-in buyer acting on his own live order can trigger it. Not Critical: the parcel stays with the store's own captains, and the vendor can reassign. The store roster with phone numbers in the picker is DF-009-F001's exposure (same endpoint); it is not counted again here. |
| Operational impact | Vendors learn of the change only from the timeline. Captains receive instructions the vendor did not give. Support can tell a buyer's change from a vendor's change only by the raw actor code. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Until Q-012 decides otherwise: limit reassign and unassign on shop orders to the store owner and administrators; return the assigned captain to the buyer without `canReassign`; show the timeline actions on the vendor view only. If the product wants buyer input, give the buyer a request to the vendor instead of direct control. |
| Alternatives | Keep buyer control for store gifts only, where the sender coordinates with the captain, and notify the vendor of every buyer change. |
| Acceptance criteria | A buyer of a standard or gift shop order receives 403 on reassign, unassign and the order-scoped roster. The buyer's timeline shows no Change or Unassign. The vendor flow is unchanged. Relay orders keep their current behaviour. |
| Retest requirements | Non-production backend: buyer and vendor tokens on a standard order before and after reveal, a store gift and a dispatch order. |
| Shared reference | [DF-009-F001](../DF-009/REVIEW.md#df-009-f001--the-buyer-of-a-shop-order-can-see-the-stores-captains-with-their-phone-numbers-and-assign-one) (the same authorization helper, first confirmed in DF-009); this record keeps the change and unassign impact and the after-reveal timeline gate, which come from DF-018's own code |
| Status | Draft |

### DF-018-F002 · Captain actions are not serialized with a captain change, so a step that lands during a swap can overwrite it

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-018 · DS-178 (consequences on the captain side, DF-012) · UI-079 · DR-087 |
| Affected actor | The old and the new captain; the vendor; the customer |
| Preconditions | The old captain verifies pickup, starts the delivery or confirms delivery while the vendor's reassign on the same order is in progress. |
| Reproduction steps | Not reproducible here: race condition, static analysis only. |
| Expected behaviour | Implemented (declared in the code): the swap is atomic, and *the assignment table is the source of truth*. The order lock exists to *Serialize administrative and captain assignment changes on an order*. Proposed (platform practice): every change to an order's assignment, including the captain's own steps, is serialized, so a removed captain cannot complete a step after his removal. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the reassign takes the order-row lock ([`findByOrderIdForUpdate` OrdersRepo.kt:190-196](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/repository/OrdersRepo.kt#L190-L196)). Pickup, out for delivery, locker open and deliver read the assignment and the order with plain queries ([`findAssignment` CaptainOrderService.kt:1012-1046](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1012-L1046)) and save them ([`verifyPickup` CaptainOrderService.kt:207-234](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L207-L234), [`outForDelivery` CaptainOrderService.kt:246-309](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L246-L309), [`deliver` CaptainOrderService.kt:594-678](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L594-L678)). Only the parcel-photo upload locks the assignment row ([`lockCurrentForCaptain` DeliveryFlowRepositories.kt:93-108](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/repo/DeliveryFlowRepositories.kt#L93-L108)). Neither the order nor the assignment has an optimistic version: the order's `version` and `statusVersion` columns are not JPA versions ([`statusVersion` OrdersEntity.kt:285-309](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L285-L309), [`OrderCaptainAssignment` DeliveryFlowEntities.kt:319-345](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L319-L345)). A save writes every column (framework default). The schema allows two live assignments for one order ([`order_captain_assignments` V96__delivery_flow_enhancement.sql:94-107](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L94-L107)); service-cycle legs have such a constraint ([`ux_scca_live_leg` V129__service_cycle_delivery_agents.sql:40-44](../../local/source/3lababee-new/src/main/resources/db/migration/V129__service_cycle_delivery_agents.sql#L40-L44)). Consequence 1: a pickup that read ASSIGNED before the swap writes PICKED_UP over CANCELLED after it. The old captain then keeps a live job beside the new one. His out for delivery points the order's delivery person back to him, and his locker open passes the assignee and IN_TRANSIT checks ([`openLocker` CaptainOrderService.kt:311-323](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L311-L323)). Consequence 2: a delivery that read the old assignment writes COMPLETED and the old delivery person over the swap. The new ASSIGNED row stays open on a delivered order. |
| Evidence IDs | DF-018-E006, DF-018-E008, DF-018-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Locking covers the vendor, administrator and job paths that change the assignment, but not the captain's own transitions, and no optimistic version or uniqueness constraint backs them. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Rare. The vendor's chosen captain may be sent to collect a parcel that is already on the road with the removed captain. A captain the vendor removed may confirm the delivery. |
| Business impact | Rating basis: README 29.2. A confirmed physical-access defect is never below High (D02): the destination door can open for a captain the vendor removed. Not Critical: it needs a request inside the swap's short window (an unusual chain of events), and the door opens only for the captain who holds the parcel. The records also misstate who carries the order and which assignment earns the fee. |
| Operational impact | Assignment rows need engineering repair. Whether the orphaned row keeps the new captain Busy depends on the waiting-window service, which was not traced. |
| Recommendation type | Correct |
| Recommended correction | Read the captain's assignment and the order with a locking read in pickup, out for delivery, locker open, deliver and fail, and re-check under the lock that the assignment is still live. Add an optimistic version to the assignment. |
| Alternatives | A partial unique index allowing one live assignment per order, as for service-cycle legs (a migration). |
| Acceptance criteria | Parallel reassign and captain steps on one order end in one consistent outcome: either the step completes first and the swap re-evaluates, or the step is refused with *not assigned to you*. |
| Retest requirements | Non-production backend with fictional captains and parallel requests. No live locker; a test compartment only with operations' approval. |
| Shared reference | [SYS-F015](../SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised) (the same root cause in DF-009-F003, DF-012-F009 and DF-027-F004); this record keeps the captain-change impact, including a door opening for a removed captain |
| Status | Draft |

### DF-018-F003 · Reassign carries no expected current captain, so a stale screen replaces whoever is assigned now

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-018 · DS-176, DS-178 · UI-143, UI-144 · DR-087 |
| Affected actor | The vendor; the old and the new captain |
| Preconditions | The captain changed after the vendor's screen loaded: another device, an administrator, or the buyer (DF-018-F001). |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: two sessions on one order; session B changes the captain; session A, still showing the first captain, confirms a change. |
| Expected behaviour | Implemented (declared in the code): unassign carries the expected captain so that *an old screen or retry* cannot remove a newer assignment, and the admin path checks an expected order version. Proposed (platform practice): the same precondition on reassign. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the request holds only the captain ID and the ETA ([`ReassignCaptainRequest` DeliveryFlowDtos.kt:262-277](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/DeliveryFlowDtos.kt#L262-L277)). The service replaces the current live assignment, whoever it belongs to ([`reassignCaptain` OrderDeliveryFlowService.kt:261-341](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L261-L341)). Unassign refuses with 409 when the captain differs ([`unassignCaptain` OrderDeliveryFlowService.kt:343-391](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L343-L391)). The confirmation names the captain the vendor saw. After pickup it tells the vendor that the new captain collects from that person, while the server's handover points to the real previous captain (DF-018-E002, DF-018-E009). The vendor and captain paths do not raise the order version that the admin check reads ([`expectedVersion` DeliveryAdminActionService.kt:96-118](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt#L96-L118)). |
| Evidence IDs | DF-018-E002, DF-018-E006, DF-018-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The expected-captain guard was added to unassign only. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None directly. |
| Business impact | Rating basis: README 29.2 Medium: a secondary path behaves wrongly, reach is limited, and money, door access and privacy are unaffected. |
| Operational impact | A vendor may remove a captain he never saw assigned and give the new captain wrong handover instructions. |
| Recommendation type | Correct |
| Recommended correction | Add the expected current captain to the reassign request. Refuse with 409 and the refresh message when it differs, as unassign does. |
| Alternatives | Send the order's status version and refuse on a mismatch. |
| Acceptance criteria | A reassign that names a captain who is no longer current returns 409; the app refreshes and shows the current captain. |
| Retest requirements | Two sessions on one order, as in the reproduction steps, in English and Arabic. |
| Shared reference | None. Related to [SYS-F015](../SHARED_FINDINGS.md#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised): the administrator path's expected-version check is the model for the stale-write refusal |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-018-R01 | E. Operational | Implement | Record who changed the captain and why. Require a reason on vendor reassign and unassign, as the admin path does. Show a translated actor and reason on the timeline. Notify the vendor when someone else changes the captain, and the customer when a captain already shown to them changes. | DF-018-E006, DF-018-E010, DF-018-E011, DF-018-E014 | Yes: Q-012 (reason list; who is told) |
| DF-018-R02 | A. Business | Requires Product Decision | Decide pay and duties for partial legs: whether a captain replaced after pickup is paid for his part, whether a captain may decline an assignment, and what he must do with a parcel he holds. | DF-018-E009, DF-018-E012 | Yes: Q-012 |
| DF-018-R03 | C. UI/UX | Clarify | Align the confirmation text with the atomic swap (for example, *{name} stays assigned until you choose a replacement*), and give a plain unassign its own push text. | DF-018-E002, DF-018-E010 | No |
| DF-018-R04 | D. Technical | Correct | Refuse a captain from another store with 403, not 401, and load the vendor's picker from the order's store, so a multi-store vendor is neither refused nor sent through a token refresh. | DF-018-E004, DF-018-E006, DF-018-E014 | No |
| DF-018-R05 | D. Technical | Correct | After an unassign, show the removed captain only what a handover needs; hide the customer's name and address once the parcel has been handed over, or at once if he never collected it. Proposed (security baseline). | DF-018-E009 | Yes: how long captains keep job history |

### DF-018-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented (source-derived): the vendor confirms and picks a captain; no reason is asked. The history row holds the raw actor code and an English note naming both captains. The old and new captains are pushed in English by default. The vendor is not told when the buyer or an administrator changes the captain. The customer is not told; the card follows the live assignment on refresh. |
| Intended behaviour | Not stated in the handoff. DR-088 shows the actor as *Vendor*. Q-012 asks who may replace a captain. |
| Identified problem | Support and vendors cannot see why a captain was changed. Parties affected by a change made by someone else are not told. |
| Supporting evidence (IDs) | DF-018-E006, DF-018-E010, DF-018-E011, DF-018-E014 |
| Root cause | No reason field in the vendor request; notifications go to captains only. |
| User impact | Vendors and customers learn of a change only by opening the order. |
| Business impact | Hypothesis: disputes about late or failed deliveries are easier to settle with a recorded reason. Not measured. |
| Operational impact | Support can answer *why was my captain changed* from the history. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the confirmation asks for a reason from a short list (captain unavailable, vehicle problem, customer request, other with text). The server stores the reason and the actor. The timeline shows a translated actor and reason. The vendor is notified when the buyer or an administrator changes the captain. The customer is notified when a captain already shown to them changes. Pushes use the recipient's language once DF-031-F007 is corrected. |
| Alternatives, with advantages and disadvantages | (a) Optional free text: small change, but inconsistent data. (b) Reason list plus optional text: consistent, more copy to translate. (c) No reason, notices only: closes the notice gap, not the audit gap. |
| Dependencies and implementation considerations | Q-012 answered (reason list; who may change). DF-031-F007 for the language. The admin path already requires a reason and can share the list. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer support contacts about captain changes. Measure the contacts that mention a captain change before and after. |
| Acceptance and retest criteria | Every change records a reason and an actor; the timeline shows them in English and Arabic; the vendor receives a notice for a change made by someone else; the customer receives one after reveal. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: Q-012) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (source-derived)"]
    a1["Confirm"] --> a2["Pick captain"] --> a3["Swap: raw actor, English note"]
    a3 --> a4["Pushes to old and new captain only"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Confirm with a reason"] --> b2["Pick captain"] --> b3["Swap: actor and reason stored and translated"]
    b3 --> b4["Pushes to both captains in their language"]
    b3 --> b5["Notice to the vendor if someone else acted"]
    b3 --> b6["Notice to the customer after reveal"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-018 (whole flow) | Notes only | Unverified | Partially Collected | DF-018-E001, DF-018-E002, DF-018-E004, DF-018-E006, DF-018-E007, DF-018-E008 | In the source, keep, change and contact are built, with one atomic server swap and a handover after pickup. Not yet observed in build 19 (no test account or backend). The buyer can also change the captain; captain steps are not serialized with a change; reassign has no stale-screen check. Decisions wait for Q-012 and CF-016. |
| `DF-018/DS-174` | Approve | Unverified | Partially Collected | DF-018-E001, DF-018-E002, DF-018-E007 | Change captain on the latest status row opens the confirmation while the captain can still be changed (until delivery). Who may change, and until when, waits for Q-012. |
| `DF-018/DS-174/UI-142` | Approve | Unverified | Partially Collected | DF-018-E001, DF-018-E007, DF-018-E011 | The status row shows the captain and Contact and Change; the actor is a raw code. Which viewers get the actions waits for Q-012. |
| `DF-018/DS-174/UI-143` | Approve | Unverified | Partially Collected | DF-018-E002 | The confirmation is built as designed, with a second text after pickup. |
| `DF-018/DS-174/UI-153` | Approve | Unverified | Partially Collected | DF-018-E001 | Order Details carries the captain actions; the actor is inferred in the handoff (Q-012). |
| `DF-018/DS-175` | Approve | Unverified | Partially Collected | DF-018-E003 | Contact captain opens Call, Chat and Cancel; Call opens the dialler. |
| `DF-018/DS-175/UI-142` | Approve | Unverified | Partially Collected | DF-018-E001, DF-018-E003 | Contact is on the status row; the audience waits for Q-012. |
| `DF-018/DS-175/UI-153` | Approve | Unverified | Partially Collected | DF-018-E001, DF-018-E003 | Contact entry on Order Details; the audience waits for Q-012. |
| `DF-018/DS-175/UI-263` | Approve | Unverified | Partially Collected | DF-018-E003 | Call and Cancel are present, plus Chat. Call placement not observed. |
| `DF-018/DS-176` | Notes only | Unverified | Partially Collected | DF-018-E002, DF-018-E004, DF-018-E005, DF-018-E006 | Confirm opens the replacement list without unassigning; the swap happens at the pick. Waits for Q-012 and CF-016. |
| `DF-018/DS-176/UI-143` | Approve | Unverified | Partially Collected | DF-018-E002 | Confirm leads to the list. The text should say the captain stays until a replacement is chosen. |
| `DF-018/DS-176/UI-153` | Approve | Unverified | Partially Collected | DF-018-E001 | The flow returns to Order Details; the audience waits for Q-012. |
| `DF-018/DS-176/UI-144` | Notes only | Unverified | Partially Collected | DF-018-E004 | The list excludes the current captain and greys Busy and Offline. Words and choosable states wait for CF-016. |
| `DF-018/DS-177` | Approve | Unverified | Partially Collected | DF-018-E002 | Keep, back and the barrier keep the captain; nothing is sent. |
| `DF-018/DS-177/UI-143` | Approve | Unverified | Partially Collected | DF-018-E002 | Keep Current Captain closes the sheet without a change. |
| `DF-018/DS-177/UI-153` | Approve | Unverified | Partially Collected | DF-018-E001 | Returns to the unchanged order; the audience waits for Q-012. |
| `DF-018/DS-177/UI-142` | Approve | Unverified | Partially Collected | DF-018-E001 | The status row is unchanged after Keep; the audience waits for Q-012. |
| `DF-018/DS-178` | Notes only | Unverified | Partially Collected | DF-018-E004, DF-018-E005, DF-018-E006, DF-018-E008 | Assign sends one atomic change and both captains are notified. Which captains may receive it, and whether they may decline, waits for Q-012 and CF-016. |
| `DF-018/DS-178/UI-144` | Notes only | Unverified | Partially Collected | DF-018-E004 | Assign returns the pick to the order. Choosable states wait for CF-016. |
| `DF-018/DS-178/UI-079` | Approve | Unverified | Partially Collected | DF-018-E005 | Captain Assigned shows captain, vehicle, ETA and tracking number; the ETA is a fixed 15 minutes. |
| `DF-018/UI-145` | Notes only | Unverified | Partially Collected | DF-018-E013 | Built for subscription service cycles (today, by slot), with assign, change, unassign, call and chat. 30-minute windows not confirmed (Q-012). |
| `DF-018/DR-081` | Notes only | Unverified | Partially Collected | DF-018-E004, DF-018-E006 | Only Available and waiting captains can be chosen. Busy and Offline wait for Q-012 and CF-016. |
| `DF-018/DR-082` | Approve | Unverified | Partially Collected | DF-018-E005 | Captain, vehicle, ETA and tracking number are shown after the change. |
| `DF-018/DR-087` | Notes only | Unverified | Partially Collected | DF-018-E002, DF-018-E006, DF-018-E007 | Change is confirmed first and allowed until delivery; the buyer can also do it. Who and until when wait for Q-012. |
| `DF-018/DR-088` | Approve | Unverified | Partially Collected | DF-018-E001, DF-018-E011 | The row shows status, a raw actor code, an English note and the actions. The audience waits for Q-012. |
| `DF-018/DR-089` | Notes only | Unverified | Partially Collected | DF-018-E013 | Built for service cycles: Assign delivery agent, Change Captain, Unassign, Call and Chat. Days and windows not confirmed (Q-012). |

## 15. Remaining limitations

- No runtime evidence: the flow needs sign-in, a backend, a fictional vendor with captains and an assigned order. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19 (D07). No string census of build 19 was taken for this flow.
- Figma is unavailable (D06). Node content is known only from the handoff titles; no visual equivalence is claimed.
- Configuration was not read, because it may hold secrets. As a result, these are unknown: whether the pickup photo is required (NS-13), the shared-delivery settings and matching window, and the push provider set-up.
- The races in DF-018-F002 and DF-018-F003 rest on static analysis. Whether the waiting-window service clears an orphaned assignment was not traced.
- No captain device and no locker were used. The door behaviour in NS-14 is unverified.
- Whether a multi-store vendor can open one store's order while another store is selected was not traced (NS-11).
- The captain side after a change (job screen, pushes, handover) was read only as far as this flow needs; DF-012 owns it.
- The Operations screen was read for its actions only; the service-cycle endpoints and other days were not traced.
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
| Export check (exported count equals approved items) | 26 of 26 flow items and 2 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-018 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:52.489Z) |
| Native submission status | Submitted in the explorer and exported natively; 28 records in the flow export |
| Expected scoped decision items | 26 |
| Submitted scoped decision items | 26 |
| Approved count | 17 |
| Rejected count | 0 |
| Notes-only count | 9 |
| Linked questions answered | 1 (Q-012) |
| Linked conflicts answered | 1 (CF-016) |
| Missing review items | 0 |
| Pending management decisions | CF-016, Q-012 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `c9b5d447ee5683bf5acafcb858efeacee49c0a8b978a81c2823ab904d2366d5e`) |

### Submission summary

- **Overall engineering assessment.** the designed vendor journey, keep, change or contact the assigned captain from the order's status card, is clear and the confirmation, contact sheet and Captain Assigned screen are built in the source. The flow as a whole stays at Notes only because the replacement eligibility, the order state up to which a captain may be replaced, and the availability vocabulary remain open under Q-012 and CF-016. Nothing was observed in build 19.
- **Main strengths.** keeping the captain is the safe default on every dismissal path; the server swaps captains in one locked transaction, checks store membership and availability, notifies both captains, and after pickup requires the new captain to collect the parcel from the previous one before locker access or delivery.
- **Main concerns.** the buyer of a shop order sees "Change captain" and can replace or remove the store's captain once the captain is revealed (DF-018-F001); captain steps are not serialized with a change, so a step landing during a swap can overwrite it (DF-018-F002); a stale screen replaces whoever is currently assigned (DF-018-F003).
- **Remaining implementation risks.** the estimated time shown after a change is a fixed fifteen minutes; the status row shows a raw actor code and an English-only note; the Operations board was built for service cycles only and its 30-minute windows were not traced.
- **Remaining business decisions.** Q-012 (who may replace, through which order state, which captains are eligible, whether a captain may decline) and CF-016 (availability words and the assignable set).
- **Recommended improvements.** the buyer's access to the change actions and the missing serialization should be corrected before release regardless of the open decisions; the product owner should then decide Q-012 and CF-016, and the team should retest replacement before and after pickup in a non-production environment.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 9 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-018/DS-174` | Notes only | Approve | The depicted trigger is the Assigned-to-delivery state, where every Q-012 option permits a vendor change; the open limit after pickup belongs to DR-087, so the step can be approved. |
| `DF-018/DS-174/UI-142` | Notes only | Approve | The status card is vendor-facing in the design and unchanged under every Q-012 option; the buyer's access is an implementation defect recorded in DF-018-F001. |
| `DF-018/DS-174/UI-153` | Notes only | Approve | Order Details as the vendor's entry to the captain actions is clear; the actor is inferred in the handoff as the vendor, consistent with DR-087, and Q-012 does not change the vendor's screen. |
| `DF-018/DS-175/UI-142` | Notes only | Approve | The contact entry on the vendor's status card is clear and does not depend on the open captain-replacement policy. |
| `DF-018/DS-175/UI-153` | Notes only | Approve | Order Details as the vendor's entry to the contact action is clear and unaffected by Q-012. |
| `DF-018/DS-176/UI-153` | Notes only | Approve | Order Details as the vendor's context for the change is clear; the vendor-facing behaviour is unchanged under every Q-012 option. |
| `DF-018/DS-177/UI-153` | Notes only | Approve | Returning to the unchanged Order Details after Keep is clear and independent of the open replacement policy. |
| `DF-018/DS-177/UI-142` | Notes only | Approve | The unchanged status card after Keep is clear and does not depend on Q-012. |
| `DF-018/DR-088` | Notes only | Approve | The status card's content is fully specified by the rule and is vendor-facing; Q-012 concerns which other actors see the actions, which does not change the vendor's card. |
