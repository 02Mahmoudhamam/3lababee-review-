# DF-013 · Review history, earnings and profile: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a captain see the deliveries they completed or failed, what each delivery earned, and their own profile. From the profile the captain can move to the customer shell or sign out. |
| Main users | Captains who are ACTIVE members of at least one vendor's delivery team (DF-011). The same account also uses the customer shell. |
| Current implementation | One Flutter shell, `CaptainHomeScreen`, with four tabs. History is a chip inside the Orders tab and reads `GET /api/v1/captain/orders?bucket=HISTORY`. Earnings reads `GET /api/v1/captain/earnings`, with optional delivery-date and order-number filters, and opens a detail screen built from the list row. Profile reads `GET /api/v1/captain/me` and offers *Switch to user account* and *Logout*. The server takes the captain from the session on all three calls. Each earning is the fee recorded on the assignment at delivery: the order's shipping fee, else its delivery fee, else a configured default. Nothing records a settlement or payout, and no vendor, operator or CMS view of captain earnings exists. |
| Main observations | Source-derived only; nothing was observed in build 19. The history filters (AC-1) and the account switch (AC-3) are implemented. The earnings detail shows the customer's order total as *Order Earnings*, and its *Total Earnings* equals the fee (AC-2 met in form, wrong in content). Shared orders are not tagged. The profile has no *Contact support*. *Switch* and *Logout* disappear while the profile fails to load. History keeps every past customer's phone, address and call action, with no time limit. The dashboard's daily earnings count deliveries by assignment date, unlike the Earnings list. The handoff does not define the earnings model: who settles it, or how cash collected is accounted for. A verified change of the account phone does not reach the captain record. |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). There is no backend, test captain or delivery history. Figma is unavailable (D06). The build 19 package was not inspected for this flow, and equivalence with the build 16 source is not proven (D07). Server configuration (the default captain fee value and the server time zone) was not read. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 12 Approve, 0 Reject, 9 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for 17 items. *Confirmed Mismatch*, source-derived, for five: UI-112 at DS-131, UI-113 at DS-132, UI-114 at DS-134, DR-105 and DR-106. Design: *Approve* for history, the tab entries and the Done return (9 items). *Notes only* for 13 items until Q-018 settles three things: the switch destination, the owner of captain support, and who settles earnings. Ten findings: two High, six Medium, two Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 6/6 · screen-at-step items 11/11 · rules 4/4 · acceptance criteria 3/3 · linked Q 1 · linked CF 0 · findings 10 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-013 · Review history, earnings and profile |
| Domain | Delivery operations |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-013 · `local/workbooks/DF-013.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-013) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Review history, earnings and profile. |
| Business area | Delivery operations |
| Actors | Primary: Captain · others: none |
| Trigger | Open the relevant dashboard tab. |
| Preconditions | Captain can access the dashboard. Implemented: the account has at least one ACTIVE vendor-captain membership; otherwise every captain endpoint answers 401 (DF-013-E015). |
| Inputs | Not stated in the ticket. Implemented: tab taps; the *Order History* chip and its All, Delivered and Failed tabs; an optional delivery-date range and order number in the earnings filter sheet; taps on an earning row, *Done*, *Switch to user account* and *Logout*. |
| Outputs | Not stated in the ticket. Implemented: a list of the captain's delivered and failed orders; a list of completed deliveries with their fees and a total; an earnings detail; the captain profile; a shopper-shell view stored and remembered on the device; a device session cleared at logout. |
| Completion condition | The chosen tab opens and an earnings detail can return to the earnings list. Source-derived: met. *Done* pops the detail back to the unchanged list. |
| Upstream dependencies | DF-012 (linking steps DS-125, DS-130). Implementation: delivery in DF-012 writes the fee and moves the order into history. The captain enters the shell through *Switch to delivery account* on Account (DF-031) or a remembered preference. |
| Downstream handoffs | None (ticket). Implementation: *Switch to user account* opens the customer dashboard; *Logout* opens sign-in (DF-024). |
| Blocking decision | Branch · Q-018 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-130 exposes All, Delivered and Failed filters. | Source-derived: the *Order History* chip in the Orders tab shows All, Delivered and Failed tabs. They filter the server's history on the device. Not observed at runtime (sign-in boundary). To verify: a fictional captain with delivered and failed test orders on the non-production backend. | Partially Collected | DF-013-E002, DF-013-E003 |
| AC-2 | DS-132 displays order earnings and fees. | Source-derived: the detail shows *Total Earnings*, *Order Date*, *Order Earnings* and *Order fees*. *Order Earnings* carries the customer's order total, and *Total Earnings* repeats the fee (DF-013-F001). To verify: open a delivered order's earning with a known delivery fee and order total. | Partially Collected | DF-013-E007 |
| AC-3 | DS-134 exposes the account-switch action. | Source-derived: *Switch to user account* is on the profile once the profile has loaded. It is hidden while the profile is loading or after a failed load (DF-013-F007). To verify: open Profile online and offline. | Partially Collected | DF-013-E011, DF-013-E013 |

### Current journey (As-Is)

Implemented (source snapshot). Nothing was observed in build 19 beyond sign-in. The captain shell opens on the Dashboard tab and loads the profile, today's figures and today's orders.

- **Orders tab.** It shows four chips. The fourth, *Order History*, lists delivered and failed orders, with All, Delivered and Failed tabs, and each row opens the order details.
- **Earnings tab.** It lists completed deliveries with their fee and a total of the rows shown. A filter sheet narrows the list by delivery date or order number. A row opens the earnings detail, and *Done* returns to the list.
- **Profile tab.** It shows the photo, name, phone, vendor and vehicle. *Switch to user account* opens the customer dashboard and is remembered for the next sign-in. *Logout* asks for confirmation and opens sign-in.

```mermaid
flowchart TD
  D["Captain dashboard UI-094"] -- Orders --> O["Orders tab: Assigned, Picked Up, Out for Delivery, Order History"]
  O -- "Order History chip" --> H["Order History UI-111: All, Delivered, Failed"]
  H -- row --> OD["Order details (DF-012 screen), customer contact still shown"]
  D -- Earnings --> E["Earnings UI-112: fee per delivery, total of rows shown, filter sheet"]
  E -- row --> ED["Earnings detail UI-113: Total = fee, Order Earnings = order total, Order fees = fee"]
  ED -- Done --> E
  D -- Profile --> P["Profile UI-114: phone, vendor, vehicle, Switch, Logout (no Contact support)"]
  P -- "Switch to user account" --> C["Customer dashboard, remembered for next sign-in"]
  P -- Logout --> L["Confirmation, device sign-out, sign-in screen"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-130 · Orders tab

| Field | Value |
|---|---|
| Actor | Captain (handoff). Implemented: an account with at least one ACTIVE vendor-captain membership. |
| User action | Orders tab |
| Expected system response (Designed) | Captain dashboard → Order History (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The captain shell sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | The Orders tab shows four chips: Assigned, Picked Up, Out for Delivery and Order History. History, the fourth chip, loads on first selection through `GET /api/v1/captain/orders?bucket=HISTORY`. The server takes the captain from the session and gathers the assignments of every ACTIVE membership. It returns the orders whose captain status is DELIVERED or FAILED, newest assignment first, with no paging. Below the chip, All, Delivered and Failed tabs filter the loaded list on the device. Each row shows the order number, vendor, delivery or failure time, a status chip and, for a delivered order, the fee. A row opens the captain order details. For a past order, that screen still shows the customer's name, phone, call and chat actions, address, map and driver note (DF-013-F004) (DF-013-E002, DF-013-E003, DF-013-E004). |
| Source-derived reading | Partly consistent |
| Next state | Order History list (UI-111), inside the Orders tab rather than as a separate destination |
| Alternative branches | Pull to refresh reloads the bucket. A row opens the order details (a DF-012 screen) with no action buttons for delivered or failed orders. Orders reassigned to another captain (status UNASSIGNED) appear in no bucket (DF-013-E003). |
| Error scenarios | Implemented: a failed first load shows the message with *Retry*. A failed reload keeps the old list without notice (DF-013-F008). An empty history, or an empty Delivered or Failed tab, shows "No orders assigned today yet" (DF-013-F009). A captain removed from a team loses that team's history (DF-013-E003). |
| Screens | UI-094, UI-111 |
| Rules | DR-095, DR-104 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-013-E001, DF-013-E002, DF-013-E003, DF-013-E004 |
| Findings | DF-013-F004, DF-013-F008, DF-013-F009 |
| Outstanding questions | — (Q-018's DF-013 branch concerns the switch destination, the support owner and earnings settlement, not the history entry or its filters) |

### DS-131 · Earnings tab

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Earnings tab |
| Expected system response (Designed) | Captain dashboard → Earnings (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The captain shell sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | The Earnings tab loads `GET /api/v1/captain/earnings` on first open. The server returns the captain's COMPLETED assignments across ACTIVE memberships, newest delivery first, with no paging. Each item has the order number, vendor, recorded fee, order total and delivery time, and the response carries the total of the fees returned. The filter sheet sends an optional delivery-date range and order number, and the server and the app apply the same rule. The header reads "{amount} shown". The app computes that figure itself from the rows on screen and ignores the server total. Each row shows the vendor initial, order number, vendor, delivery time and fee, with no shared-order tag (DF-013-F005). The fee is written once, when the captain records delivery in DF-012: the shipping fee, else the delivery fee, else a configured default (DF-013-F002) (DF-013-E005, DF-013-E006, DF-013-E009). |
| Source-derived reading | Partly consistent |
| Next state | Earnings list (UI-112) |
| Alternative branches | The filter sheet (no Figma counterpart) takes a date range and an order-number search. It adds a summary line with *Clear* (DF-013-E005). Pull to refresh reloads. |
| Error scenarios | Implemented: a failed first load shows the message with *Retry*. A failed reload after a filter change keeps the previous rows, re-filters and totals them, and shows no error (DF-013-F008). The sheet refuses an inverted date range, with the server's 400 as a backstop. With no deliveries: "No earnings yet — completed deliveries appear here". With no match: "No earnings match this filter", with *Clear*. |
| Screens | UI-094, UI-112 |
| Rules | DR-095, DR-105 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-013-E001, DF-013-E005, DF-013-E006, DF-013-E009 |
| Findings | DF-013-F002, DF-013-F005, DF-013-F008 |
| Outstanding questions | Q-018: who settles the captain's earnings (DR-105's product decision) and what the captain earns per delivery (see the DF-013 segment) |

### DS-132 · Open an earning

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Open an earning |
| Expected system response (Designed) | Earnings → Earnings detail (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The captain shell sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Tapping a row opens the earnings detail. The row's data travels as the route argument, and no API call is made. The detail shows four things: the fee in large type as *Total Earnings*; *Order Date*, which is the delivery date; *Order Earnings*, which is the customer's order total (final amount, else total amount); and *Order fees*, which is the fee again. A *Done* button follows (DF-013-F001) (DF-013-E005, DF-013-E007). |
| Source-derived reading | Partly consistent |
| Next state | Earnings detail (UI-113) |
| Alternative branches | None |
| Error scenarios | Implemented: without a route argument, the screen shows the Earnings header and "Something went wrong", without *Done*. Offline has no effect, because the detail uses data already loaded. |
| Screens | UI-112, UI-113 |
| Rules | DR-105 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-013-E005, DF-013-E006, DF-013-E007 |
| Findings | DF-013-F001 |
| Outstanding questions | Q-018: what *Order Earnings* and *Order fees* mean, and how they make up *Total Earnings* |

### DS-133 · Done

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Done |
| Expected system response (Designed) | Earnings detail → Earnings (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The captain shell sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | *Done* pops the detail. The Earnings tab is kept in the shell's indexed stack with its rows and filter, so it is shown again without a reload. System Back does the same (DF-013-E001, DF-013-E007). |
| Source-derived reading | Consistent |
| Next state | Earnings list (UI-112), unchanged |
| Alternative branches | System Back |
| Error scenarios | None specific to this step |
| Screens | UI-113, UI-112 |
| Rules | DR-105 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-013-E001, DF-013-E007 |
| Findings | — |
| Outstanding questions | — (the return navigation does not depend on Q-018) |

### DS-134 · Profile tab

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Profile tab |
| Expected system response (Designed) | Captain dashboard → Captain profile (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The captain shell sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | The Profile tab shows the profile loaded at shell start, and again on each resume, from `GET /api/v1/captain/me`. It shows the photo, name, phone, vendor, and vehicle type with plate number, then *Switch to user account* and *Logout*. The phone, vehicle and vendor come from the newest ACTIVE membership, so a captain on two teams sees one vendor. Nothing is editable. There is no *Contact support* (DF-013-F006), no documents view and no account deletion (DF-031-F008). The phone is the vendor-captain record's copy from the invitation, which a verified change of the account phone does not update (DF-013-F010) (DF-013-E011, DF-013-E012, DF-013-E014). |
| Source-derived reading | Partly consistent |
| Next state | Captain profile (UI-114) |
| Alternative branches | *Switch to user account* (DS-135). *Logout* asks for confirmation, runs the shared sign-out and opens sign-in. It does not revoke the server session (DF-031-F005) (DF-013-E013). |
| Error scenarios | Implemented: until the profile loads, the tab shows a spinner. After a failure it shows only the message and *Retry*, without *Switch* or *Logout* (DF-013-F007). For a captain removed from every team, each captain call answers 401. The app refreshes the token, retries once and shows the error. The next start opens the shopper shell (DF-013-E015). |
| Screens | UI-094, UI-114 |
| Rules | DR-095, DR-106 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-013-E001, DF-013-E011, DF-013-E012, DF-013-E013, DF-013-E014, DF-013-E015 |
| Findings | DF-013-F006, DF-013-F007, DF-013-F010 |
| Outstanding questions | Q-018: who owns captain support requests, and where *Switch to user account* leads |

### DS-135 · Switch to user account

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Switch to user account |
| Expected system response (Designed) | Captain profile → unverified destination (Control only) |
| Observed in build 19 | Not observed. The captain shell sits behind sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | The control writes the shopper view to the device and remembers it as this account's preferred shell for the next sign-in. It then replaces the navigation stack with the customer dashboard. Leaving the shell sends an OFFLINE availability update and does not wait for it. The server refuses that update while the captain still carries a parcel, so the captain stays busy (DF-013-E013). The captain returns through *Switch to delivery account* on Account (DF-031-E011). |
| Source-derived reading | Consistent |
| Next state | Customer dashboard (the design leaves the destination unverified) |
| Alternative branches | None in this shell. Because the choice is remembered, the next sign-in opens the shopper shell. |
| Error scenarios | Implemented: offline, the availability update fails silently and the server keeps the captain's last availability (NS-14). The control is hidden while the profile fails to load (DF-013-F007). |
| Screens | UI-114 |
| Rules | DR-106 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-013-E011, DF-013-E013 |
| Findings | DF-013-F007 |
| Outstanding questions | Q-018: the destination of *Switch to user account* (the ticket's branch) |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-130 | UI-094 | Design 4505:916 | Dashboard: Online, Today Overview, Today's Orders, "Scan to Pick Up". tabs Dashboard / Orders / Earnings / Profile: Primary screen | Approve | Unverified | Partially Collected | DF-013-E001 | Source-derived: the bottom bar reads Dashboard, Orders, Earnings, Profile, and Orders opens the Orders tab. The approval covers the screen's role as the entry to Orders. The dashboard content is judged under DR-095 and in DF-012. |
| DS-130 | UI-111 | Design 4505:2378 | "Order History": All / Delivered / Failed: Primary screen | Approve | Unverified | Partially Collected | DF-013-E002 | Source-derived: the *Order History* chip with All, Delivered and Failed tabs, and rows with order number, vendor, time, status and fee. History is a chip in the Orders tab, not a separate screen. The empty-state copy is wrong for history (DF-013-F009). |
| DS-131 | UI-094 | Design 4505:916 | Dashboard: Online, Today Overview, Today's Orders, "Scan to Pick Up". tabs Dashboard / Orders / Earnings / Profile: Primary screen | Approve | Unverified | Partially Collected | DF-013-E001 | Source-derived: *Earnings* in the bottom bar opens the Earnings tab and loads it once. The approval covers the entry. |
| DS-131 | UI-112 | Design 4568:691 | "Earnings" list with a "Shared order" tag: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-013-E005, DF-013-E008 | Source-derived: an *Earnings* title, the total of the rows shown, a filter button, and one row per completed delivery with its fee. No row carries a *Shared order* tag, and no layer provides one (DF-013-F005). Basis: source-derived; build 19 equivalence unproven. What each row's amount should be is open under Q-018. |
| DS-132 | UI-112 | Design 4568:691 | "Earnings" list with a "Shared order" tag: Primary screen | Approve | Unverified | Partially Collected | DF-013-E005 | Source-derived: a row tap opens the detail with the row's data. The row content, including the missing tag, is assessed at DS-131. |
| DS-132 | UI-113 | Design 4568:559 | Earnings detail: Total Earnings, Order Earnings, Order fees — Done: Primary screen | Notes only | Confirmed Mismatch | Verified | DF-013-E007 | Source-derived: *Total Earnings* shows the fee. *Order Earnings* shows the customer's order total. *Order fees* shows the fee again, and *Order Date* shows the delivery date (DF-013-F001). Basis: source-derived; build 19 equivalence unproven. What the three designed amounts mean is open under Q-018. |
| DS-133 | UI-113 | Design 4568:559 | Earnings detail: Total Earnings, Order Earnings, Order fees — Done: Primary screen | Approve | Unverified | Partially Collected | DF-013-E007 | The approval covers the *Done* control returning to the list. The amounts are judged at DS-132. |
| DS-133 | UI-112 | Design 4568:691 | "Earnings" list with a "Shared order" tag: Primary screen | Approve | Unverified | Partially Collected | DF-013-E005 | The approval covers the list as the destination of *Done*, kept with its filter. The row content is judged at DS-131. |
| DS-134 | UI-094 | Design 4505:916 | Dashboard: Online, Today Overview, Today's Orders, "Scan to Pick Up". tabs Dashboard / Orders / Earnings / Profile: Primary screen | Approve | Unverified | Partially Collected | DF-013-E001 | Source-derived: *Profile* in the bottom bar opens the Profile tab. The approval covers the entry. |
| DS-134 | UI-114 | Design 5306:1096 | Profile: phone, vendor, vehicle type. "Switch to user account", Contact support, Logout: Reference image (pasted screenshot) | Approve | Confirmed Mismatch | Verified | DF-013-E011, DF-013-E012 | Source-derived: photo, name, phone, vendor, and vehicle with plate, then *Switch to user account* and *Logout*. *Contact support* is absent (DF-013-F006), and the actions are hidden after a failed load (DF-013-F007). Basis: source-derived; build 19 equivalence unproven. The node is a pasted reference image that could not be viewed (D06). |
| DS-135 | UI-114 | Design 5306:1096 | Profile: phone, vendor, vehicle type. "Switch to user account", Contact support, Logout: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-013-E011, DF-013-E013 | Source-derived: *Switch to user account* opens the customer dashboard and is remembered for the next sign-in. The destination is open under Q-018. |

### Screen observations

No DF-013 screen was observed in build 19, so this review makes no visual or runtime claim. Source-derived points for the runtime pass:

- **Language.** Every captain string used here exists in English and Arabic (`cap_*` keys in `en.json` and `ar.json`). Money is shown as the amount with two decimals and the localized currency word. Vehicle types are labelled rather than shown as server enum names (DF-013-E011).
- **Labels.** *Order Date* on the detail shows the delivery date, and *Order Earnings* shows the order total (DF-013-F001).
- **Empty, loading and error states.** Each tab has a spinner on first load, an inline error with *Retry*, and an empty state. Earnings tells "no earnings" apart from "nothing matches this filter". History reuses the dashboard's "No orders assigned today yet" (DF-013-F009). Reload failures are silent (DF-013-F008).
- **Navigation.** History is reached in two taps (Orders, then *Order History*), not one as the inferred design transition suggests. The bottom bar keeps each tab's state.
- **Accessibility.** The earnings filter is an icon button with a tooltip. Earnings rows are whole-row tap targets. Unverified at runtime.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-095 · The captain dashboard shows online status, today's counts (Assigned, Picked Up, Out for Delivery), earnings in JOD, today's orders and "Scan to Pick Up". The tab bar is Dashboard / Orders / Earnings / Profile.

| Field | Value |
|---|---|
| Requirement | The captain dashboard shows online status, today's counts (Assigned, Picked Up, Out for Delivery), earnings in JOD, today's orders and "Scan to Pick Up". The tab bar is Dashboard / Orders / Earnings / Profile. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain opens the dashboard |
| Enforced at | Client presentation. The server computes today's counts and earnings. |
| Implementation behaviour | Implemented: the tab bar is Dashboard / Orders / Earnings / Profile. The header carries the availability pill. *Today Overview* shows Assigned, Picked Up, Out for Delivery and *Earnings (JOD)*. The server computes these for assignments made on its current date. Today's orders follow, with *Scan to Pick Up* on each assigned row (DF-013-E001, DF-013-E010). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Today's earnings add up only deliveries that were assigned on the server's current date. A delivery assigned before midnight and made after it therefore appears in no daily figure (DF-013-F003). The three counts use the same date basis; that part belongs to DF-012. |
| Consistency | The Earnings list dates each row by delivery, so the dashboard figure and a "today" filter on the Earnings list can differ (DF-013-F003). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-013-E001, DF-013-E010 |
| Rationale | For this flow the tab bar is clear and built. The rule's attached product decision ("How does a captain change online status?") and Q-018 are open, and the handoff does not say what "today's earnings" covers. The dashboard counts are assessed in DF-012. |
| Findings | DF-013-F003 |

### DR-104 · Order history can be filtered by All, Delivered and Failed.

| Field | Value |
|---|---|
| Requirement | Order history can be filtered by All, Delivered and Failed. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain opens Order History |
| Enforced at | Server: the HISTORY bucket holds DELIVERED and FAILED orders. Client: the three tabs filter that list. |
| Implementation behaviour | Implemented: All shows both statuses. Delivered and Failed filter on the captain status of each loaded order (DF-013-E002, DF-013-E003). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | A delivery handed over in person after a failed attempt counts as Delivered. A parcel still held after a failed attempt stays in Out for Delivery until it is resolved (DF-013-E003). |
| Consistency | The history list has no date or search filter, unlike Earnings. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-013-E002, DF-013-E003 |
| Rationale | The rule is a clear presentation rule. Q-018, linked by the handoff, concerns which entries are in scope and who operates them. It does not change which filters history offers, and history is in scope by design. |
| Findings | — |

### DR-105 · Earnings are listed per order, with shared orders tagged. An order's detail shows total earnings, order earnings and order fees.

| Field | Value |
|---|---|
| Requirement | Earnings are listed per order, with shared orders tagged. An order's detail shows total earnings, order earnings and order fees. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain opens Earnings or an order’s earnings detail |
| Enforced at | Server: the fee is recorded at delivery, and the list and total are computed there. Client: the labels and the total shown. |
| Implementation behaviour | Implemented: one row per completed delivery with its fee. No shared tag exists in any layer (DF-013-F005). The detail maps the fee to *Total Earnings* and to *Order fees*, and the customer's order total to *Order Earnings* (DF-013-F001). The fee is the shipping fee, else the delivery fee, else a configured default, written once at delivery (DF-013-E005 to DF-013-E008). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Failed, returned and reassigned jobs record no fee. An order without a delivery fee is credited the default (DF-013-F002). Earnings from a team the captain has left disappear from the list. |
| Consistency | The CMS *Captain share ratio* (default 70%) applies to Connect drivers only. Vendor captains are credited the whole delivery fee, and nothing reconciles the fee with cash collected (DF-013-E009). |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-013-E005, DF-013-E006, DF-013-E007, DF-013-E008 |
| Rationale | Two parts of the rule are contradicted in the source. Shared orders are not tagged. *Order Earnings* shows an amount that is not an earning under the system's own model, which defines earnings as the fee. Basis: source-derived; build 19 equivalence unproven. The design verdict waits for the earnings model and DR-105's product decision ("Who settles the captain's earnings?"), both open under Q-018. |
| Findings | DF-013-F001, DF-013-F002, DF-013-F005 |

### DR-106 · The captain profile shows phone, vendor and vehicle type and offers "Switch to user account", "Contact support" and "Logout".

| Field | Value |
|---|---|
| Requirement | The captain profile shows phone, vendor and vehicle type and offers "Switch to user account", "Contact support" and "Logout". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain opens Profile |
| Enforced at | Client presentation; the profile data comes from the vendor-captain record on the server. |
| Implementation behaviour | Implemented: phone, vendor, and vehicle type with plate; *Switch to user account* and *Logout*. *Contact support* is absent (DF-013-F006). The two actions appear only after the profile has loaded (DF-013-F007) (DF-013-E011, DF-013-E012, DF-013-E013). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | A captain on several teams sees the newest team's vendor only. The phone shown is the invitation copy, which a verified account phone change does not update (DF-013-F010). |
| Consistency | Captain screens open Contact support only inside delivery-problem contexts (failure resolution, delivery verification, the failure report, service jobs) (DF-013-E012). Logout uses the shared sign-out, which does not revoke the server session (DF-031-F005). |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-013-E011, DF-013-E012, DF-013-E013 |
| Rationale | *Contact support* is missing (completed search, DF-013-E012), and the actions are hidden after a failed load. Basis: source-derived; build 19 equivalence unproven. The rule's product decision (which account and destination *Switch* opens) and the owner of captain support are open under Q-018. |
| Findings | DF-013-F006, DF-013-F007, DF-013-F010 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Captains get a per-delivery record of what the app says they earned. That record has no agreed commercial basis. The handoff defines no earnings model or settlement party. The build credits the whole delivery fee, or a default when the order has none. No vendor, operator or payout record matches what captains are shown, and cash collected is not shown at all. The detail labels the customer's order total as the captain's *Order Earnings*. Together these invite disputes over pay. Customer phone numbers and addresses stay available to past captains indefinitely, which is a privacy exposure. | DF-013-E004, DF-013-E006, DF-013-E007, DF-013-E009 | DF-013-F001, DF-013-F002, DF-013-F004, DF-013-R01 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The flow fits DF-012 (the delivery writes the fee and moves the order into history) and DF-031 (*Switch to delivery account* leads in). Three gaps against the design: no shared tag, no *Contact support* on the profile, and history placed inside Orders. The switch destination, the support owner and earnings settlement wait for Q-018. Captain profile data is a copy kept by each vendor team, so it can diverge from the account (phone). | DF-013-E002, DF-013-E008, DF-013-E012, DF-013-E014 | DF-013-F005, DF-013-F006, DF-013-F010, Q-018 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Tabs, filters, empty states and *Retry* are well handled. The earnings filter tells "nothing earned" apart from "nothing matches". Friction and error: the detail's amounts do not add up, history says "today", and reload failures are silent. Offline, the profile offers no way to switch or sign out. | DF-013-E002, DF-013-E005, DF-013-E007, DF-013-E011 | DF-013-F001, DF-013-F007, DF-013-F008, DF-013-F009, DF-013-R03 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | The server takes the captain from the session on all three endpoints. A guest principal yields no user ID and is refused, so SYS-F012 and SYS-F013 have no DF-013 instance (SYS-E024 lists no captain endpoint in classes A or B). The app and the server apply one filter rule, and stale earnings answers are dropped. Weaknesses: the daily figure uses a different date basis; the app recomputes the total from whatever rows it holds; history and earnings load the whole record with one order lookup per assignment, and the dashboard repeats that three times per refresh. SYS-F001 and SYS-F002 apply to every call. The captain tables are created by migrations V96 and V97, so SYS-F003 does not affect them. | DF-013-E003, DF-013-E005, DF-013-E006, DF-013-E010 | DF-013-F003, DF-013-F008, DF-013-R02, SYS-F001, SYS-F002 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | No operator or vendor can see what a captain has been credited. The fee is read only by the captain endpoints, and the CMS has no captain earnings or payout page. Settlement, if any, happens outside the system. The CMS *Captain share ratio* looks as if it governs captain pay but affects Connect drivers only. Captains have no general support entry in their shell. A captain who leaves a team loses its earnings record, which is when it is needed most. | DF-013-E009, DF-013-E012 | DF-013-F002, DF-013-F006, DF-013-R01 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One decided earnings model and one earnings statement, visible to the captain and the paying party, kept after the captain leaves a team. Correct labels, cash collected, and any shared-order rule should be part of it. | DF-013-E006, DF-013-E007, DF-013-E009 | DF-013-R01 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry, so runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-013). No captain screen was reached. |
| Entry point | Signed-in captain: *Switch to delivery account* on Account, or a remembered captain preference at start-up. DS-130: bottom bar → Orders → *Order History* chip. DS-131 to DS-133: bottom bar → Earnings → row → *Done*. DS-134 and DS-135: bottom bar → Profile. |
| Evidence still needed | An approved non-production backend. A fictional ACTIVE captain on one team, and one on two teams, with delivered and failed test orders. Include a test order without a delivery fee and a delivery that crosses midnight. Then a removed captain, an offline run, a verified phone change on the test account, and both languages. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-130 | Figma | Unverified: Figma unavailable (D06); nodes Design 4505:916 and 4505:2378 kept | — | — | — | — |
| DS-130 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-130 | Flutter | [`CaptainHomeScreen` captain_home_screen.dart:36-42](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L36-L42) | `CaptainHomeScreen` | 36-42 | The captain shell with four tabs | DF-013-E001 |
| DS-130 | Flutter | [`BottomNavigationBar` captain_home_screen.dart:422-465](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L422-L465) | `BottomNavigationBar` | 422-465 | Indexed stack of tabs; Dashboard, Orders, Earnings, Profile | DF-013-E001 |
| DS-130 | Flutter | [`_onNavTap` captain_home_screen.dart:467-480](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L467-L480) | `_onNavTap` | 467-480 | Orders loads the selected bucket; Earnings loads once | DF-013-E001 |
| DS-130 | Flutter | [`captainHomeScreen` app_router.dart:1419-1422](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1419-L1422) | `captainHomeScreen` | 1419-1422 | The shell route | DF-013-E001 |
| DS-130 | Flutter | [`_buildOrdersTab` captain_home_screen.dart:1082-1107](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1082-L1107) | `_buildOrdersTab` | 1082-1107 | Four chips; Order History is the fourth | DF-013-E002 |
| DS-130 | Flutter | [`_historyFilterTabs` captain_home_screen.dart:1139-1171](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1139-L1171) | `_historyFilterTabs` | 1139-1171 | All, Delivered, Failed | DF-013-E002 |
| DS-130 | Flutter | [`_bucketList` captain_home_screen.dart:1173-1232](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1173-L1232) | `_bucketList` | 1173-1232 | Client-side status filter; error shown only without cached rows; "today" empty copy | DF-013-E002 |
| DS-130 | Flutter | [`_historyRow` captain_home_screen.dart:1234-1325](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1234-L1325) | `_historyRow` | 1234-1325 | Row content; fee for delivered orders; opens order details | DF-013-E002 |
| DS-130 | Flutter | [`_loadBucket` captain_home_screen.dart:251-270](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L251-L270) | `_loadBucket` | 251-270 | Bucket load; the error is stored but hidden while rows exist | DF-013-E002 |
| DS-130 | Flutter | [`cap_no_orders_today` en.json:257](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L257) | `cap_no_orders_today` | 257 | "No orders assigned today yet"; same key in `ar.json` | DF-013-E002 |
| DS-130 | API | [`getCaptainOrders` alababee_api.dart:657-660](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L657-L660) | `getCaptainOrders` | 657-660 | `GET /api/v1/captain/orders?bucket=` | DF-013-E002 |
| DS-130 | Backend | [`requireUserId` CaptainControllers.kt:52-53](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L52-L53) | `requireUserId` | 52-53 | The captain comes from the session | DF-013-E003 |
| DS-130 | Backend | [`orders` CaptainControllers.kt:217-237](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L217-L237) | `orders` | 217-237 | Bucket list and single-order endpoints | DF-013-E003 |
| DS-130 | Backend | [`currentUserIdOrNull` SecurityUtils.kt:12-13](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityUtils.kt#L12-L13) | `currentUserIdOrNull` | 12-13 | A guest principal yields no user ID, so the call is refused | DF-013-E003 |
| DS-130 | Backend | [`orders` CaptainOrderService.kt:170-193](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L170-L193) | `orders` | 170-193 | HISTORY = DELIVERED or FAILED; single order also for completed and cancelled jobs | DF-013-E003 |
| DS-130 | Backend | [`activeMemberships` CaptainOrderService.kt:965-979](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L965-L979) | `activeMemberships` | 965-979 | ACTIVE memberships only; none gives 401 | DF-013-E003 |
| DS-130 | Backend | [`assignmentsOf` CaptainOrderService.kt:998-1004](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L998-L1004) | `assignmentsOf` | 998-1004 | Every assignment of every active team, no paging | DF-013-E003 |
| DS-130 | Backend | [`captainStatusOf` CaptainOrderService.kt:1118-1133](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1118-L1133) | `captainStatusOf` | 1118-1133 | Captain status mapping | DF-013-E003 |
| DS-130 | Backend | [`toDto` CaptainOrderService.kt:1166-1223](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1166-L1223) | `toDto` | 1166-1223 | Customer name, phone (withheld only when unassigned), address, coordinates, note, package code | DF-013-E004 |
| DS-130 | Flutter | [`isUnassigned` captain_order_details_screen.dart:349-352](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L349-L352) | `isUnassigned` | 349-352 | Contact is hidden only for an unassigned job | DF-013-E004 |
| DS-130 | Flutter | [`DeliveryContactActions` captain_order_details_screen.dart:431-475](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L431-L475) | `DeliveryContactActions` | 431-475 | Customer name, phone, call and chat on past orders | DF-013-E004 |
| DS-130 | Flutter | [`DeliveryLocationMap` captain_order_details_screen.dart:479-520](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L479-L520) | `DeliveryLocationMap` | 479-520 | Address, driver note and map on past orders | DF-013-E004 |
| DS-130 | Flutter | [`CaptainOrderData` captain_responses.dart:384-420](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/captain/captain_responses.dart#L384-L420) | `CaptainOrderData` | 384-420 | Customer fields carried by every history row | DF-013-E004 |
| DS-130 | DB | [`order_captain_assignments` V96__delivery_flow_enhancement.sql:97-107](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L97-L107) | `order_captain_assignments` | 97-107 | The assignment table that feeds history and earnings | DF-013-E006 |
| DS-131 | Figma | Unverified: Figma unavailable (D06); node Design 4568:691 kept | — | — | — | — |
| DS-131 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-131 | Flutter | [`_loadEarnings` captain_home_screen.dart:272-299](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L272-L299) | `_loadEarnings` | 272-299 | Load with filter; stale answers dropped; error stored | DF-013-E005 |
| DS-131 | Flutter | [`_buildEarningsTab` captain_home_screen.dart:1331-1384](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1331-L1384) | `_buildEarningsTab` | 1331-1384 | Title, "{amount} shown", filter button, summary | DF-013-E005 |
| DS-131 | Flutter | [`_shownEarningsTotal` captain_home_screen.dart:1464-1481](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1464-L1481) | `_shownEarningsTotal` | 1464-1481 | Rows re-filtered on the device; total summed in the app | DF-013-E005 |
| DS-131 | Flutter | [`_earningsList` captain_home_screen.dart:1483-1538](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1483-L1538) | `_earningsList` | 1483-1538 | Error shown only when no rows were ever loaded; two empty states | DF-013-E005 |
| DS-131 | Flutter | [`_earningRow` captain_home_screen.dart:1540-1627](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1540-L1627) | `_earningRow` | 1540-1627 | Row without a shared tag; opens the detail with the row data | DF-013-E005 |
| DS-131 | Flutter | [`CaptainEarningsFilter` captain_earnings_filter.dart:22-128](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/captain_earnings_filter.dart#L22-L128) | `CaptainEarningsFilter` | 22-128 | The client copy of the server's filter rule | DF-013-E005 |
| DS-131 | Flutter | [`showCaptainEarningsFilterSheet` captain_earnings_filter_sheet.dart:15-27](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/widgets/captain_earnings_filter_sheet.dart#L15-L27) | `showCaptainEarningsFilterSheet` | 15-27 | Date range and order-number sheet (no Figma counterpart) | DF-013-E005 |
| DS-131 | Flutter | [`_todayOverviewCard` captain_home_screen.dart:913-964](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L913-L964) | `_todayOverviewCard` | 913-964 | Dashboard *Earnings (JOD)* from the server's today stats | DF-013-E010 |
| DS-131 | API | [`getCaptainEarnings` alababee_api.dart:745-753](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L745-L753) | `getCaptainEarnings` | 745-753 | `GET /api/v1/captain/earnings` with optional `from`, `to`, `orderNumber` | DF-013-E005 |
| DS-131 | Backend | [`earnings` CaptainControllers.kt:429-457](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L429-L457) | `earnings` | 429-457 | Earnings endpoint; captain from the session | DF-013-E006 |
| DS-131 | Backend | [`earnings` CaptainOrderService.kt:893-949](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L893-L949) | `earnings` | 893-949 | COMPLETED assignments only; total of the items returned | DF-013-E006 |
| DS-131 | Backend | [`CaptainEarningsFilter` CaptainEarningsFilter.kt:24-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/CaptainEarningsFilter.kt#L24-L67) | `CaptainEarningsFilter` | 24-67 | The server's filter rule | DF-013-E006 |
| DS-131 | Backend | [`CaptainEarningItemDto` CaptainDtos.kt:417-429](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/CaptainDtos.kt#L417-L429) | `CaptainEarningItemDto` | 417-429 | Item fields; no shared flag | DF-013-E008 |
| DS-131 | Backend | [`captainFeeFor` CaptainOrderService.kt:1135-1143](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L1135-L1143) | `captainFeeFor` | 1135-1143 | "v1 earning model": shipping fee, else delivery fee, else the configured default | DF-013-E006 |
| DS-131 | Backend | [`captainFeeFor` CaptainOrderService.kt:666-669](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L666-L669) | `captainFeeFor` | 666-669 | The fee is written only when delivery is recorded (DF-012) | DF-013-E006 |
| DS-131 | Backend | [`fee` DeliveryFlowEntities.kt:346-349](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L346-L349) | `fee` | 346-349 | "Captain earning for this order (v1: the order's delivery/shipping fee)" | DF-013-E006 |
| DS-131 | Backend | [`shippingFee` OrderService.kt:159-171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L159-L171) | `shippingFee` | 159-171 | The shipping fee is the customer's delivery fee at checkout | DF-013-E006 |
| DS-131 | Backend | [`me` CaptainOrderService.kt:100-138](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L100-L138) | `me` | 100-138 | Today's figures for assignments made on the server's current date | DF-013-E010 |
| DS-131 | Backend | [`driverSharePercent` DriverMobileService.kt:70-72](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/connect/drivers/service/mobile/DriverMobileService.kt#L70-L72) | `driverSharePercent` | 70-72 | Connect driver share (default 0.70); not used for vendor captains | DF-013-E009 |
| DS-131 | Backend | [`driverShare` DriverMobileService.kt:484-509](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/connect/drivers/service/mobile/DriverMobileService.kt#L484-L509) | `driverShare` | 484-509 | Connect records a driver and company share per completed leg | DF-013-E009 |
| DS-131 | DB | [`fee` V97__captain_execution_phase2.sql:21-25](../../local/source/3lababee-new/src/main/resources/db/migration/V97__captain_execution_phase2.sql#L21-L25) | `fee` | 21-25 | Fee and delivery timestamps on the assignment | DF-013-E006 |
| DS-131 | CMS | [`driverShareRatio` page.tsx:335-347](../../local/source/3lababee-cms-portal-only/src/app/dashboard/settings/app-configs/page.tsx#L335-L347) | `driverShareRatio` | 335-347 | *Captain share ratio* setting; its note names Connect tables only | DF-013-E009 |
| DS-131 | CMS | No captain earnings or payout page: completed search recorded in `review_matrix.csv` (DF-013, layer `cms`, status `missing`) | — | — | No operator view of captain earnings | DF-013-E009 |
| DS-132 | Figma | Unverified: Figma unavailable (D06); node Design 4568:559 kept | — | — | — | — |
| DS-132 | Flutter | [`captainEarningDetailScreen` app_router.dart:1492-1495](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1492-L1495) | `captainEarningDetailScreen` | 1492-1495 | The detail route | DF-013-E007 |
| DS-132 | Flutter | [`CaptainEarningDetailScreen` captain_earning_detail_screen.dart:12-42](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_earning_detail_screen.dart#L12-L42) | `CaptainEarningDetailScreen` | 12-42 | Built from the row's data; missing-argument view | DF-013-E007 |
| DS-132 | Flutter | [`cap_order_earnings` captain_earning_detail_screen.dart:65-104](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_earning_detail_screen.dart#L65-L104) | `cap_order_earnings` | 65-104 | Total = fee; Order Date = delivery date; Order Earnings = order total; Order fees = fee | DF-013-E007 |
| DS-132 | Flutter | [`cap_order_earnings` en.json:265-270](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L265-L270) | `cap_order_earnings` | 265-270 | Detail labels; same keys in `ar.json` | DF-013-E007 |
| DS-132 | Flutter | [`cap_total_earnings` en.json:361](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L361) | `cap_total_earnings` | 361 | "Total Earnings" | DF-013-E007 |
| DS-132 | Flutter | [`CaptainEarningItem` captain_responses.dart:539-561](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/captain/captain_responses.dart#L539-L561) | `CaptainEarningItem` | 539-561 | Item model: fee and order total; no shared flag | DF-013-E008 |
| DS-132 | Backend | [`finalAmount` OrdersEntity.kt:84-96](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L84-L96) | `finalAmount` | 84-96 | The order total is the customer's grand total | DF-013-E007 |
| DS-132 | API | Not applicable: the detail makes no call | — | — | — | — |
| DS-133 | Flutter | [`CustomButton` captain_earning_detail_screen.dart:97-101](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_earning_detail_screen.dart#L97-L101) | `CustomButton` | 97-101 | *Done* pops the detail | DF-013-E007 |
| DS-133 | Flutter | [`BottomNavigationBar` captain_home_screen.dart:422-465](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L422-L465) | `BottomNavigationBar` | 422-465 | The indexed stack keeps the Earnings tab and its filter | DF-013-E001 |
| DS-134 | Figma | Unverified: Figma unavailable (D06); node Design 5306:1096 (pasted reference image) kept | — | — | — | — |
| DS-134 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-134 | Flutter | [`_loadMe` captain_home_screen.dart:166-191](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L166-L191) | `_loadMe` | 166-191 | Profile load at start and on resume | DF-013-E011 |
| DS-134 | Flutter | [`_inlineError` captain_home_screen.dart:1633-1644](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1633-L1644) | `_inlineError` | 1633-1644 | Loading and failure layouts: spinner, or message and *Retry* only | DF-013-E011 |
| DS-134 | Flutter | [`_buildProfileTab` captain_home_screen.dart:1633-1767](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1633-L1767) | `_buildProfileTab` | 1633-1767 | Photo, name, phone, vendor, vehicle; *Switch*; *Logout*; no support | DF-013-E011, DF-013-E012 |
| DS-134 | Flutter | [`CaptainMeData` captain_responses.dart:171-206](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/captain/captain_responses.dart#L171-L206) | `CaptainMeData` | 171-206 | Profile fields and today's stats | DF-013-E011 |
| DS-134 | API | [`getCaptainMe` alababee_api.dart:649-650](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L649-L650) | `getCaptainMe` | 649-650 | `GET /api/v1/captain/me` | DF-013-E011 |
| DS-134 | Backend | [`CaptainController` CaptainControllers.kt:190-206](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L190-L206) | `CaptainController` | 190-206 | Profile endpoint; no profile-edit endpoint in this controller | DF-013-E011 |
| DS-134 | Backend | [`CaptainMeDto` CaptainDtos.kt:132-151](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/CaptainDtos.kt#L132-L151) | `CaptainMeDto` | 132-151 | Profile response | DF-013-E011 |
| DS-134 | Backend | [`VendorCaptain` DeliveryFlowEntities.kt:241-262](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L241-L262) | `VendorCaptain` | 241-262 | One record per team: phone, vehicle, status; no payout fields | DF-013-E011, DF-013-E009 |
| DS-134 | DB | [`vendor_captains` V96__delivery_flow_enhancement.sql:76-92](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L76-L92) | `vendor_captains` | 76-92 | Unique per vendor and phone | DF-013-E014 |
| DS-134 | Flutter | [`contactSupportScreen` captain_order_details_screen.dart:245](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_order_details_screen.dart#L245) | `contactSupportScreen` | 245 | Support from the failure-resolution panel only | DF-013-E012 |
| DS-134 | Flutter | [`contactSupportScreen` captain_fail_delivery_screen.dart:194](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_fail_delivery_screen.dart#L194) | `contactSupportScreen` | 194 | Support from the failure report | DF-013-E012 |
| DS-134 | Flutter | [`contactSupportScreen` captain_deliver_verify_screen.dart:160](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_deliver_verify_screen.dart#L160) | `contactSupportScreen` | 160 | Support from delivery verification | DF-013-E012 |
| DS-134 | Backend | [`phone` DeliveryFlowEntities.kt:253-254](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L253-L254) | `phone` | 253-254 | The captain phone of record; never reassigned after creation | DF-013-E014 |
| DS-134 | Backend | [`inviteCaptain` VendorDeliveryService.kt:202-246](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L202-L246) | `inviteCaptain` | 202-246 | The phone is set from the vendor's invitation | DF-013-E014 |
| DS-134 | Backend | [`verifyChangePhoneOtp` UserManagementService.kt:371-397](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserManagementService.kt#L371-L397) | `verifyChangePhoneOtp` | 371-397 | A verified phone change updates the account only | DF-013-E014 |
| DS-134 | Backend | [`DeliveryPartnerDto` CustomerDeliveryContactService.kt:74-82](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CustomerDeliveryContactService.kt#L74-L82) | `DeliveryPartnerDto` | 74-82 | Customers are given the same copy of the captain phone | DF-013-E014 |
| DS-134 | Backend | [`handleUnauthorized` GlobalExceptionHandler.kt:292-305](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L292-L305) | `handleUnauthorized` | 292-305 | An inactive captain receives 401 "Access denied" | DF-013-E015 |
| DS-134 | Flutter | [`onError` auth_interceptor.dart:51-107](../../local/source/mobile-codex-release-feedback-20261025/lib/application/network/auth_interceptor.dart#L51-L107) | `onError` | 51-107 | 401: refresh, retry once, then pass the error on without sign-out | DF-013-E015 |
| DS-134 | Backend | [`captainSummaryFor` UserManagementService.kt:596-618](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserManagementService.kt#L596-L618) | `captainSummaryFor` | 596-618 | No captain block once every membership is disabled | DF-013-E015 |
| DS-134 | Flutter | [`captainLandingRoute` captain_landing_route.dart:12-17](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/captain_landing_route.dart#L12-L17) | `captainLandingRoute` | 12-17 | Without a captain block, start-up keeps the shopper shell | DF-013-E015 |
| DS-135 | Flutter | [`switchToUserAccount` captain_home_screen.dart:1703-1730](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L1703-L1730) | `switchToUserAccount` | 1703-1730 | The profile control | DF-013-E013 |
| DS-135 | Flutter | [`switchToUserAccount` account_switch.dart:33-46](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/account_switch.dart#L33-L46) | `switchToUserAccount` | 33-46 | Stores and remembers the shopper view; opens the customer dashboard | DF-013-E013 |
| DS-135 | Flutter | [`_sendPresence` captain_home_screen.dart:126-138](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L126-L138) | `_sendPresence` | 126-138 | Leaving the shell sends OFFLINE without waiting | DF-013-E013 |
| DS-135 | Flutter | [`_logout` captain_home_screen.dart:401-415](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L401-L415) | `_logout` | 401-415 | Logout dialog; shared sign-out not awaited; sign-in opened | DF-013-E013 |
| All | External | Not applicable: history, earnings and profile call only the backend; no maps, push, SMS or device step | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 No deliveries yet: empty history | DS-130 | Empty state | Source-derived | Not designed | "No orders assigned today yet", also on an empty Delivered or Failed tab | Verified | DF-013-E002 | DF-013-F009 |
| NS-2 No deliveries yet: empty earnings | DS-131 | Empty state | Source-derived | Not designed | "No earnings yet — completed deliveries appear here" | Partially Collected | DF-013-E005 | — |
| NS-3 Earnings filter matches nothing | DS-131 | Empty state | Source-derived | Not designed | "No earnings match this filter" with *Clear*; header total 0.00 | Partially Collected | DF-013-E005 | — |
| NS-4 First load fails offline or times out (history, earnings, profile) | DS-130, DS-131, DS-134 | Offline | Source-derived | Proposed: the failure is shown with a retry (compare DF-026-F005) | An inline error with *Retry*: the network message offline, a server-error message on a timeout | Partially Collected | DF-013-E002, DF-013-E005, DF-013-E011 | — |
| NS-5 Reload fails after rows are shown, or after a filter change | DS-130, DS-131 | Partial load failure | Source-derived | Proposed: the failure is told apart from data | The old rows stay without notice. In Earnings, the previous filter's rows are re-filtered and totalled under the new filter. | Verified | DF-013-E002, DF-013-E005 | DF-013-F008 |
| NS-6 One of the dashboard's three bucket loads fails | DS-130 | Partial load failure | Source-derived | Not designed | Today's orders show an error for all three. The Orders tab buckets load separately, so history is unaffected. | Partially Collected | DF-013-E002 | — |
| NS-7 Profile load fails | DS-134, DS-135 | Offline | Source-derived | Designed: *Switch* and *Logout* offered | Only the message and *Retry*; no *Switch* or *Logout* | Verified | DF-013-E011 | DF-013-F007 |
| NS-8 Captain removed from one team, or from every team | DS-130, DS-131, DS-134 | Permission | Source-derived | Not designed | One team: its history and earnings disappear. Every team: each call answers 401; the app refreshes, retries once and shows the error; the next start opens the shopper shell. | Partially Collected | DF-013-E003, DF-013-E015 | DF-013-F002 |
| NS-9 Delivery assigned before midnight, made after it | DS-131 | Data consistency | Source-derived | Designed: today's earnings in JOD | Missing from the dashboard's daily figure; present in the Earnings list for the delivery date | Verified | DF-013-E010 | DF-013-F003 |
| NS-10 Order without a delivery fee | DS-131, DS-132 | Money | Source-derived | Undefined (Q-018) | The configured default fee is credited | Partially Collected | DF-013-E006 | DF-013-F002 |
| NS-11 Failed, returned or reassigned delivery | DS-131 | Money | Source-derived | Undefined (Q-018) | No fee is recorded; no row appears in Earnings | Partially Collected | DF-013-E006 | DF-013-F002 |
| NS-12 Cash on delivery collected by the captain | DS-131, DS-132 | Money | Source-derived | Undefined; Q-002 records cash as paid when the captain records delivery | The earnings screens show no cash collected or owed | Partially Collected | DF-013-E006, DF-013-E009 | DF-013-F002 |
| NS-13 Another party reads a captain's history or earnings | DS-130, DS-131 | Permission | Source-derived | Proposed (security baseline): only the captain | The captain comes from the session; guests are refused; no vendor, admin or CMS endpoint returns the fee. No SYS-F012 or SYS-F013 instance. | Partially Collected | DF-013-E003, DF-013-E009 | — |
| NS-14 Logout or switch while offline | DS-134, DS-135 | Offline | Source-derived | Proposed: the server stops treating the captain as available | The OFFLINE update fails silently and is never retried, so the last availability stays on the server. The server session is not revoked (DF-031-F005). | Partially Collected | DF-013-E013 | — |
| NS-15 Switch to user account with a parcel on board | DS-135 | State | Source-derived | Undefined (Q-018) | The server refuses OFFLINE, so the captain stays busy; the return path is *Switch to delivery account* on Account | Partially Collected | DF-013-E013 | — |
| NS-16 Verified change of the account phone | DS-134 | Data integrity | Source-derived | Proposed: the profile shows the phone of record | The profile, the vendor and customers keep the invitation phone | Verified | DF-013-E014 | DF-013-F010 |
| NS-17 Inverted date range in the earnings filter | DS-131 | Validation | Source-derived | Not designed | The sheet refuses it; the server answers 400 as a backstop | Partially Collected | DF-013-E005, DF-013-E006 | — |
| NS-18 Long-serving captain with a large history | DS-130, DS-131 | Performance | Unverified | Proposed (platform practice): bounded responses | Every history and dashboard request reads all assignments and one order per assignment, with no paging; runtime cost not measured | Partially Collected | DF-013-E003, DF-013-E006 | DF-013-R02 |
| NS-19 Customer contact after delivery | DS-130 | Privacy | Source-derived | Proposed (security baseline): contact ends with the job | Phone, call and chat, address and map remain on every past order | Verified | DF-013-E004 | DF-013-F004 |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-013-E001 | Source citation | Flutter | Mobile: `lib/presentation/screens/captain_flow/captain_home_screen.dart:36-42, 422-480`; `lib/application/app_router.dart:1419-1422, 1492-1495`; `lib/common/constants/routes.dart:139, 151-152` | 2026-12-24 | Yes | DS-130, DS-131, DS-133, DS-134, UI-094, DR-095 |
| DF-013-E002 | Source citation | Flutter, API | Mobile: `captain_home_screen.dart:216-219, 251-270, 1082-1107, 1109-1137, 1139-1171, 1173-1232, 1234-1325`; `lib/data/api_services/alababee_api.dart:657-660`; `assets/translations/en.json:130, 156, 214, 257, 270` and the same keys in `ar.json` | 2026-12-24 | Yes | DS-130, UI-111, DR-104, DF-013-F008, DF-013-F009 |
| DF-013-E003 | Source citation and census check | Backend | Backend: `main/order/deliveryflow/api/CaptainControllers.kt:52-53, 190-237`; `main/config/SecurityUtils.kt:12-13`; `main/order/deliveryflow/service/CaptainOrderService.kt:170-193, 965-1004, 1019-1029, 1118-1133`. Census SYS-E024: no `/api/v1/captain` handler in class A or B. | 2026-12-24 | Yes | DS-130, DR-104, NS-13 |
| DF-013-E004 | Source citation | Backend, Flutter | Backend: `CaptainOrderService.kt:1166-1223`. Mobile: `lib/data/models/responses/captain/captain_responses.dart:384-420`; `lib/presentation/screens/captain_flow/captain_order_details_screen.dart:349-352, 431-475, 479-520` | 2026-12-24 | Yes: no personal data recorded | DS-130, UI-111, DF-013-F004 |
| DF-013-E005 | Source citation | Flutter, API | Mobile: `captain_home_screen.dart:272-309, 1331-1384, 1388-1462, 1464-1481, 1483-1538, 1540-1627`; `lib/utils/captain_earnings_filter.dart:22-128`; `lib/presentation/screens/captain_flow/widgets/captain_earnings_filter_sheet.dart:15-27, 88`; `alababee_api.dart:745-753`; `captain_responses.dart:511-561`; `en.json:204-205, 256` | 2026-12-24 | Yes | DS-131, DS-132, DS-133, UI-112, DR-105, DF-013-F008 |
| DF-013-E006 | Source citation | Backend, DB | Backend: `CaptainControllers.kt:429-457`; `CaptainOrderService.kt:69-72, 666-669, 893-949, 1135-1143`; `main/order/deliveryflow/domain/CaptainEarningsFilter.kt:24-67`; `main/order/deliveryflow/dto/CaptainDtos.kt:417-429`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:318-349`; `main/order/service/OrderService.kt:159-171`. Resources: `db/migration/V96__delivery_flow_enhancement.sql:97-107`; `db/migration/V97__captain_execution_phase2.sql:21-25`. The configured default fee value was not read; only the code default is cited. | 2026-12-24 | Yes | DS-131, DS-132, DR-105, DF-013-F002, DF-013-F003 |
| DF-013-E007 | Source citation | Flutter, Backend | Mobile: `lib/presentation/screens/captain_flow/captain_earning_detail_screen.dart:12-104`; `en.json:265, 268, 269, 361` and the same keys in `ar.json`. Backend: `main/order/domain/OrdersEntity.kt:84-96, 275-277`; `CaptainOrderService.kt:936-943` | 2026-12-24 | Yes | DS-132, DS-133, UI-113, DR-105, DF-013-F001 |
| DF-013-E008 | Source search | Backend, Flutter | `CaptainDtos.kt:422-429` and `captain_responses.dart:539-561` carry no shared flag. Search for `shared` and `isShared` in `lib/` (generated files excluded), `captain_home_screen.dart`, `captain_earning_detail_screen.dart` and `en.json`: `isShared` is parsed only in `CaptainOrderData` and rendered nowhere, and no "shared order" tag string exists. | 2026-12-24 | Yes | DS-131, UI-112, DR-105, DF-013-F005 |
| DF-013-E009 | Source search and citation | Backend, CMS, DB | Search of `main/order/deliveryflow/` (admin included): the assignment fee is written only in `deliver` and read only by `CaptainOrderService`. No bank, wallet, payout or settlement field or table exists for vendor captains (`DeliveryFlowEntities.kt:241-298`; migrations V96, V97, V99, V108, V109, V129). Backend: `CaptainOrderService.kt:965-979`; `connect/drivers/service/mobile/DriverMobileService.kt:70-72, 484-509`. CMS: `src/app/dashboard/settings/app-configs/page.tsx:335-347`; `review_matrix.csv` DF-013 `cms` rows (missing; unverified share ratio). | 2026-12-24 | Yes | DS-131, DR-105, DF-013-F002 |
| DF-013-E010 | Source citation | Backend, Flutter | Backend: `CaptainOrderService.kt:100-138`. Mobile: `captain_home_screen.dart:913-964`; `en.json:206` | 2026-12-24 | Yes | UI-094, DR-095, DF-013-F003 |
| DF-013-E011 | Source citation | Flutter, API, Backend | Mobile: `captain_home_screen.dart:166-191, 1633-1767`; `alababee_api.dart:649-650`; `captain_responses.dart:171-206`; `en.json:282, 371, 373`. Backend: `CaptainControllers.kt:190-206` and the controller's endpoint list (no profile or document edit); `CaptainOrderService.kt:100-138`; `CaptainDtos.kt:132-151`; `DeliveryFlowEntities.kt:241-262, 297-298` | 2026-12-24 | Yes | DS-134, DS-135, UI-114, DR-106, DF-013-F007 |
| DF-013-E012 | Source search | Flutter | `captain_home_screen.dart` contains no support or contact entry. Callers of `contactSupportScreen` in `lib/presentation/screens/captain_flow/`: `captain_order_details_screen.dart:245` (failure resolution), `captain_fail_delivery_screen.dart:194`, `captain_deliver_verify_screen.dart:160`, `captain_service_jobs_screen.dart:559`. | 2026-12-24 | Yes | DS-134, UI-114, DR-106, DF-013-F006 |
| DF-013-E013 | Source citation | Flutter | Mobile: `lib/utils/account_switch.dart:33-46`; `captain_home_screen.dart:126-138, 325-341, 401-415, 1703-1765`. The shared sign-out is cited as DF-031-E014. | 2026-12-24 | Yes | DS-134, DS-135, UI-114, DR-106 |
| DF-013-E014 | Source citation and search | Backend, DB | Backend: `DeliveryFlowEntities.kt:253-254`; `main/order/deliveryflow/service/VendorDeliveryService.kt:202-246`; `main/auth/service/UserManagementService.kt:72-96, 371-397`; `main/order/deliveryflow/service/CustomerDeliveryContactService.kt:74-82`; `CaptainOrderService.kt:128`. Resources: `V96__delivery_flow_enhancement.sql:76-92`. Search: no assignment to a captain's `phone` after construction in `main/order/deliveryflow/` or in the other users of `VendorCaptainRepository` (auth, subscription-service delivery, delivery chat). | 2026-12-24 | Yes: no phone value recorded | DS-134, UI-114, DR-106, DF-013-F010 |
| DF-013-E015 | Source citation | Backend, Flutter | Backend: `CaptainOrderService.kt:965-979`; `main/globalExceptions/GlobalExceptionHandler.kt:292-305`; `UserManagementService.kt:596-618`. Mobile: `lib/application/network/auth_interceptor.dart:51-107`; `lib/utils/captain_landing_route.dart:12-17` | 2026-12-24 | Yes | DS-134, NS-8 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-018 | DS-135 (UI-114, DR-106): the destination of *Switch to user account*, which is the ticket's branch. DS-134 (UI-114, DR-106): who owns captain support requests. DS-131 and DS-132 (UI-112, UI-113, DR-105): who settles the captain's earnings, and the earnings model the handoff leaves undefined (what a delivery earns, what *Order Earnings* and *Order fees* mean, failed, reassigned and no-fee deliveries, cash collected). DR-095: how a captain changes online status. | DS-131, DS-132, DS-134, DS-135, UI-112 at DS-131 and DS-132, UI-113 at DS-132, UI-114 at both steps, DR-095, DR-105, DR-106 and the whole flow stay *Notes only* until it is decided. The build opens the customer dashboard on switch, has no captain support entry, and credits the delivery fee with no settlement record. | [Q-018](../QUESTIONS_AND_CONFLICTS.md#q-018) | Drafted |

## 12. Findings

### DF-013-F001 · The earnings detail shows the customer's order total as "Order Earnings", and its "Total Earnings" equals the fee alone

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-013 · DS-132 · UI-113 · DR-105 |
| Affected actor | Captain |
| Preconditions | A completed delivery is listed in Earnings |
| Reproduction steps | Not reproducible at runtime: the screen is behind sign-in (RTB-E014). Source path: Earnings → a row → the earnings detail. |
| Expected behaviour | Designed: the detail shows total earnings, order earnings and order fees (DR-105, UI-113, AC-2). The handoff does not define the three amounts; that is open under Q-018. Implemented (declared in the code): the captain's earning is the fee ("Earnings v1 = order shipping/delivery fee"; "v1 earning model"), and the server's total is the sum of fees (DF-013-E006). Proposed: every amount labelled as an earning is money the captain earns under the decided model, and the parts add up to the total. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the detail shows the fee as *Total Earnings*. It shows the order's final amount, else its total amount, as *Order Earnings*. That is the customer's grand total, goods included. It shows the fee again as *Order fees*, and labels the delivery date *Order Date* (DF-013-E007). For an order with a 25.00 total and a 2.00 fee, the screen reads Total Earnings 2.00, Order Earnings 25.00, Order fees 2.00, which do not add up under any reading. |
| Evidence IDs | DF-013-E006, DF-013-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The detail maps the two amounts the list item carries (fee and order total) onto three labels without a defined earnings model. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Every earnings detail tells the captain they earned the order's full value, next to a smaller total. Captains may expect pay they will not receive, or distrust every figure. |
| Business impact | A money figure presented wrongly for every delivery, which invites pay disputes with vendors and the platform. Rated High under README 29.2 High (a): the primary path of DS-132 gives a wrong result for the common case, and the damage is recoverable through support. The stored fee is correct and no money moves in this flow, so the rating rests on that criterion rather than on the D02 floor (consistent with DF-013-F008). |
| Operational impact | Support and vendors must explain the screen to captains. |
| Recommendation type | Correct |
| Recommended correction | Smallest change now: show only the fee, labelled as the delivery fee earned, plus the delivery date labelled as such. Once Q-018 sets the model, show the decided components (for example delivery fee, deductions, cash collected) so that they add up to the total. Never show the order total as an earning. |
| Alternatives | Keep the order total, relabelled "Order value" and visually separated from earnings. |
| Acceptance criteria | No amount labelled as an earning differs from the decided model. The detail's components add up to its total, in English and Arabic. |
| Retest requirements | Open the detail for test orders with a shipping fee, with only a delivery fee, and with neither, in both languages. |
| Shared reference | None |
| Status | Draft |

### DF-013-F002 · The captain earnings model is undefined, and the build credits the whole delivery fee or a fixed default, with no settlement record

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-013 · DS-131, DS-132 · UI-112, UI-113 · DR-105, DR-095 |
| Affected actor | Captain; the vendor whose team the captain belongs to; operations |
| Preconditions | Any completed delivery |
| Reproduction steps | Not reproducible at runtime. Static reading only. |
| Expected behaviour | Designed: earnings listed per order with a three-part detail (DR-105). The handoff asks "Who settles the captain's earnings?" (DR-105, Q-018) and states no earnings model, settlement party or cash treatment. No business statement exists. Proposed: the business decides the model (what a delivery earns, who pays, the treatment of failed, reassigned and no-fee deliveries, and cash collected), and the app's figures and a record visible to the paying party follow it. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the fee is written once, at delivery: the order's shipping fee (the customer's delivery fee), else its delivery fee, else a configured default (code default 2.20; the configured value was not read). Failed, returned and reassigned jobs earn nothing. Only the captain endpoints read the fee: no vendor, admin or CMS view exists. No settlement, payout, bank or wallet record exists for vendor captains. Earnings are shown only for teams where the captain is ACTIVE, so a captain who leaves a team loses its record. The CMS *Captain share ratio* (default 0.70) feeds the Connect driver model only. The screens show no cash collected, although Q-002 records cash as paid when the captain records delivery (DF-013-E005, DF-013-E006, DF-013-E009). |
| Evidence IDs | DF-013-E005, DF-013-E006, DF-013-E009 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | A "v1" model was chosen in code without a commercial decision, and settlement was left outside the system. *Not Applicable*: no designed or decided model exists to compare against. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Captains see a running "Earnings (JOD)" figure that no paying party has agreed to or can see. A captain removed from a team loses the record of what that team owes. |
| Business impact | Unclear pay obligations and possible disputes. Medium rather than High because this flow moves and records no money, and the stored fee follows the rule the code declares. If the decision-maker confirms that captains are paid the figures shown, an incorrect credit (for example the default on an order without a delivery fee) becomes a money defect rated at least High under D02. |
| Operational impact | Any settlement must be reconstructed by hand outside the system. Operators may believe the CMS share ratio governs vendor captains' pay. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide the model under Q-018 (DF-013 segment, options H-A to H-C). Then align the fee rule, the labels (DF-013-F001) and a statement that the captain and the paying party can both see. Keep it available after the captain leaves a team. Rename the CMS setting to show that it applies to Connect drivers. |
| Alternatives | Until a decision is made, label the figure "Delivery fee (reference)" and state that pay is agreed with the vendor. |
| Acceptance criteria | The decided model is recorded in the decision log. Each credited amount follows it, including no-fee, failed and reassigned cases. The paying party can see the same figures. |
| Retest requirements | Test orders covering each case on the non-production backend; compare the captain's list with the paying party's view. |
| Shared reference | None. The Vendor banking findings SYS-F007 to SYS-F011 concern vendor payout accounts; no captain payout account exists to compare. |
| Status | Draft |

### DF-013-F003 · Today's earnings on the dashboard count deliveries by assignment date, while the Earnings list dates them by delivery

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-013 · DS-131 · UI-094 · DR-095 |
| Affected actor | Captain |
| Preconditions | A delivery assigned on one day and delivered on the next, by the server's clock |
| Reproduction steps | Not reproducible at runtime. Static reading only. |
| Expected behaviour | Designed: the dashboard shows today's earnings in JOD (DR-095, UI-094); "today" is not defined. Implemented (declared in the code): earnings rows are dated by delivery, "the date the row itself renders" (DF-013-E006). Proposed: the daily figure uses the same date basis as the Earnings list. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the profile call keeps only assignments whose assignment date is the server's current date, then adds up the fees of the delivered ones (DF-013-E010). A delivery assigned before midnight and made after it is never in a daily figure. The Earnings list filtered to the delivery date includes it. "Today" follows the server clock; the configured time zone was not read. |
| Evidence IDs | DF-013-E006, DF-013-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The daily earnings reuse the date filter written for today's order counts. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Captains who work late see a lower daily figure than the Earnings list for the same day. |
| Business impact | Two app figures for the same money disagree, which weakens trust in both. No money is recorded wrongly; the stored fees are unaffected. |
| Operational impact | Support questions about missing earnings. |
| Recommendation type | Correct |
| Recommended correction | Compute today's earnings from completed assignments whose delivery date is today, in the business time zone, using the same rule as the Earnings filter. |
| Alternatives | Label the tile "Earnings from today's assignments". |
| Acceptance criteria | The dashboard figure equals the Earnings total filtered to today, including deliveries assigned the day before. |
| Retest requirements | A test delivery assigned before and delivered after midnight; compare both screens. |
| Shared reference | None |
| Status | Draft |

### DF-013-F004 · Order history keeps every past customer's phone, address and call actions with no time limit

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-013 · DS-130 · UI-111 |
| Affected actor | Customers whose orders a captain delivered or failed to deliver |
| Preconditions | A captain with an ACTIVE membership and past assignments |
| Reproduction steps | Not reproducible at runtime. Source path: Orders → *Order History* → any row → order details. |
| Expected behaviour | No design statement or decision governs how long a captain keeps customer contact data after a job. Implemented (declared in the code): "A captain taken off the job keeps no way to reach the customer", applied only to unassigned jobs (DF-013-E004). Proposed (security baseline: data minimisation): customer phone, exact address and contact actions end when the job ends, while the captain keeps the order number, vendor, date, outcome and fee. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: every history row carries the customer's name, phone, address, building, apartment, coordinates, driver note and package code. This holds for all delivered and failed orders of every active team, with no age limit. The order details screen shows the name and phone with call and chat actions, the address, the note and a map, and hides contact only for an unassigned job (DF-013-E004). Removal from a team ends access to that team's history (DF-013-E003). |
| Evidence IDs | DF-013-E003, DF-013-E004 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | History reuses the live-job response and screen unchanged. *Not Applicable*: no designed or decided retention rule exists; the finding rests on a proposed security baseline. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A courier who delivered once can call or message the customer, or find their home, months later. |
| Business impact | Personal-data exposure beyond need, and a trust and compliance risk. Rated High under README 29.2 High (b): contained because it needs an authenticated captain acting within assignments they were legitimately given. The D02 floor for personal-data defects applies. |
| Operational impact | Complaints about contact after delivery cannot be prevented, only handled. |
| Recommendation type | Correct |
| Recommended correction | For DELIVERED and FAILED jobs, have the server omit the customer phone, exact address, coordinates and note, after a short grace period if operations need one. Have the app hide contact actions for those statuses. Keep the order number, vendor, outcome, date and fee. |
| Alternatives | Mask the phone and show only the area, and route any later contact through support or masked in-app chat. |
| Acceptance criteria | A history row and its details show no customer phone, exact address or contact action once the job is closed (after any decided grace period). |
| Retest requirements | A fictional customer and captain on the non-production backend: deliver, then open history and the details; replay the API call and inspect the response. |
| Shared reference | None. Not SYS-F013: the server takes the captain from the session and checks the assignment. |
| Status | Draft |

### DF-013-F005 · Shared orders are not tagged in the earnings list

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-013 · DS-131 · UI-112 · DR-105 |
| Affected actor | Captain |
| Preconditions | A completed delivery that was part of a shared match (DF-012) |
| Reproduction steps | Not reproducible at runtime. Static reading only. |
| Expected behaviour | Designed: "Earnings are listed per order, with shared orders tagged" (DR-105); UI-112 is the "Earnings" list with a "Shared order" tag. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the assignment records whether it was shared, but the earnings item has no such field on the server or in the app, and the row renders no tag. No translation exists for a shared-order tag. The order response's shared flag is parsed but rendered nowhere (DF-013-E005, DF-013-E008). |
| Evidence IDs | DF-013-E005, DF-013-E008 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The earnings item was built without the shared flag. *Missing* is based on the completed search in DF-013-E008. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The captain cannot tell which earnings came from shared deliveries. Whether shared deliveries earn differently is undefined (Q-018). |
| Business impact | Minor; it matters more if shared deliveries are paid differently. |
| Operational impact | None |
| Recommendation type | Implement |
| Recommended correction | Add the assignment's shared flag to the earnings item and show a translated *Shared order* tag on the row and the detail. |
| Alternatives | None |
| Acceptance criteria | Shared deliveries carry the tag in both languages; others do not. |
| Retest requirements | One shared and one single test delivery. |
| Shared reference | None |
| Status | Draft |

### DF-013-F006 · The captain profile has no Contact support

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-013 · DS-134 · UI-114 · DR-106 |
| Affected actor | Captain |
| Preconditions | The captain needs help outside a delivery problem, for example about earnings or the account |
| Reproduction steps | Not reproducible at runtime. Source: the profile lists the details, *Switch to user account* and *Logout* only. |
| Expected behaviour | Designed: the captain profile offers "Contact support" (DR-106, UI-114). Who owns captain support is open under Q-018. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the captain shell has no support or contact entry. Captain screens open Contact support only inside delivery-problem contexts: the failure-resolution panel, the failure report, delivery verification and service jobs (DF-013-E012). |
| Evidence IDs | DF-013-E011, DF-013-E012 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | Support entries were added to delivery-problem screens only. *Missing* is based on the completed search in DF-013-E012. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A captain with an earnings, account or vendor question must switch to the customer shell to find support. |
| Business impact | Slower resolution for the people who carry orders (not measured). |
| Operational impact | None directly |
| Recommendation type | Implement |
| Recommended correction | Add *Contact support* to the captain profile, opening the existing Contact support screen, or the channel Q-018 assigns to captains. Same remedy as DF-031-F006 for the vendor shell. |
| Alternatives | A support icon in the captain dashboard header. |
| Acceptance criteria | The profile offers Contact support in both languages, and it opens the decided channel. |
| Retest requirements | A fictional captain, both languages, with and without network. |
| Shared reference | None |
| Status | Draft |

### DF-013-F007 · Switch to user account and Logout are hidden whenever the profile fails to load

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-013 · DS-134, DS-135 · UI-114 · DR-106 |
| Affected actor | Captain |
| Preconditions | `GET /api/v1/captain/me` fails or has not answered: offline at start, a timeout, or a captain removed from every team |
| Reproduction steps | Not reproducible at runtime. Source path: open the captain shell offline, then the Profile tab. |
| Expected behaviour | Designed: the profile offers *Switch to user account* and *Logout* (DR-106, AC-3). Proposed (platform practice): local actions that need no server data stay available. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the Profile tab shows a spinner while loading, and only the error message with *Retry* when the load failed and no profile is held. The two actions render only in the loaded layout. Neither needs the profile data, and they are the only ways out of the captain shell, which is the root route (DF-013-E011, DF-013-E013). |
| Evidence IDs | DF-013-E011, DF-013-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The actions were placed inside the loaded-profile layout. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Offline, or after removal from every team, the captain cannot reach the shopper shell or sign out until the network returns or the app restarts online. |
| Business impact | Minor; a dead end on a shared device is also a privacy concern. |
| Operational impact | Support calls from captains who cannot leave the shell. |
| Recommendation type | Correct |
| Recommended correction | Render *Switch to user account*, *Logout* and *Contact support* in every profile state, under the error or spinner. |
| Alternatives | Offer the two actions in the error block. |
| Acceptance criteria | With the network off, the Profile tab offers both actions, and both work. |
| Retest requirements | Airplane mode on a fictional captain account; also a captain removed from every team. |
| Shared reference | None |
| Status | Draft |

### DF-013-F008 · A failed reload keeps the previous rows without notice; in Earnings the old rows are re-filtered and totalled under the new filter

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-013 · DS-130, DS-131 · UI-111, UI-112 · DR-105 |
| Affected actor | Captain |
| Preconditions | Rows were loaded once; a later reload or filter change fails (offline, timeout or server error) |
| Reproduction steps | Not reproducible at runtime. Source path: load Earnings, filter by an order number, go offline, change the filter to a date range. |
| Expected behaviour | Implemented (declared in the code): a filtered list must not show something other than the answer to the filter (the comments call that "a confident lie"), and the header total is the total of the rows shown. Proposed (platform practice): a failed load is told apart from data, as DF-026-F005 proposes for the catalogue. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `_loadEarnings` stores the error, but the list shows it only when no rows were ever loaded. `_shownEarnings` re-applies the new filter to the rows the server returned for the previous filter, and the header sums them. Offline after the change above, the tab shows only that order within the new range and its fee as the total, or "No earnings match this filter". History reload failures likewise keep the old list silently (DF-013-E002, DF-013-E005). |
| Evidence IDs | DF-013-E002, DF-013-E005 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The error state is checked only for the first load, and the client re-filter assumes the held rows answer the current filter. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | In an edge path, a captain can read an understated total for a period, or "no earnings", while offline, with no sign that the load failed. |
| Business impact | A wrong earnings total on screen. Stored fees and the server total are unaffected, and pull to refresh recovers, so D02's floor is not applied. |
| Operational impact | Occasional support questions |
| Recommendation type | Correct |
| Recommended correction | Show a failure banner with *Retry* whenever the last load failed. On a filter change, clear the held rows, or keep them under a banner that says they belong to the previous filter. |
| Alternatives | Disable filter changes while offline. |
| Acceptance criteria | After a failed reload, the screen says so. No total is shown for a filter the server has not answered. |
| Retest requirements | Change filters offline and online; drop the network during a history refresh. |
| Shared reference | None (compare DF-026-F005) |
| Status | Draft |

### DF-013-F009 · An empty history says "No orders assigned today yet"

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-013 · DS-130 · UI-111 · DR-104 |
| Affected actor | Captain |
| Preconditions | No delivered or failed orders, or none in the chosen Delivered or Failed tab |
| Reproduction steps | Not reproducible at runtime. Source: Orders → *Order History* with no past orders. |
| Expected behaviour | Not designed: the handoff has no empty state for history. Proposed: copy that fits history and the selected filter. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: every empty bucket, history included, shows `cap_no_orders_today`, "No orders assigned today yet" (Arabic equivalent likewise) (DF-013-E002). |
| Evidence IDs | DF-013-E002 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | One empty-state string serves all four buckets. *Not Applicable*: no empty state is designed. |
| Severity (proposed) | Low |
| Business priority (proposed) | P4 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A captain whose past deliveries are all delivered sees "today" wording on the Failed tab and may think records are missing. |
| Business impact | None |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Add history-specific empty copy per tab ("No past deliveries", "No delivered orders", "No failed deliveries") in both languages. |
| Alternatives | None |
| Acceptance criteria | Each empty history tab shows its own copy in both languages. |
| Retest requirements | A new captain account; one with only delivered orders. |
| Shared reference | None |
| Status | Draft |

### DF-013-F010 · A verified change of the account phone does not reach the captain record, so the profile keeps showing the old number

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-013 · DS-134 · UI-114 · DR-106 |
| Affected actor | Captain; customers and vendors who call the captain |
| Preconditions | The captain changes the account phone through the customer shell's verified phone change |
| Reproduction steps | Not reproducible at runtime. Static reading only. |
| Expected behaviour | Designed: the profile shows the captain's phone (DR-106); which phone is not stated. Proposed (data integrity baseline): one phone of record per person, or a profile that names the number on record and how to change it. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the profile shows the vendor-captain record's phone. That phone is copied from the vendor's invitation and is never reassigned. The verified phone change updates the account only. The same copy is what customers see as the delivery partner's phone and what vendors use (DF-013-E011, DF-013-E014). |
| Evidence IDs | DF-013-E011, DF-013-E014 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | Each team membership keeps its own phone copy, and no synchronisation exists. *Not Applicable*: no design states which phone is authoritative. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | In this flow, the captain sees an outdated number and has no way to correct it. Elsewhere, customers and vendors may call a number the captain no longer holds. |
| Business impact | Failed contacts during deliveries; possibly a former number's new holder receives calls about orders. |
| Operational impact | Vendors must re-invite or ask support to correct the record. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide whether the captain phone follows the verified account phone. If so, update every membership after a verified change (and notify the vendors). If not, label the profile phone as the team phone and give the vendor an edit path. |
| Alternatives | Read the phone from the account at response time instead of storing a copy. |
| Acceptance criteria | After a verified phone change, the profile, the vendor's roster and the customer's delivery partner card show the decided number. |
| Retest requirements | A fictional captain on two teams: change the phone with the test OTP, then check all three views. |
| Shared reference | None. First confirmed in DF-013. Other screens that show the captain's phone from the same per-team copy (DF-010 roster, DF-012 and DF-018 contact actions, the customer tracking card) are affected through the same field; sprint 9 decides whether a shared record replaces this one (reviews README) |
| Status | Draft |

The shared findings SYS-F001 and SYS-F002 also apply to this flow's API calls. Logout here uses the shared sign-out of DF-031-F005, and the app offers no account deletion (DF-031-F008).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-013-R01 | F. Improvement | Requires Product Decision | One decided earnings model and one earnings statement that the captain and the paying party both see, kept after the captain leaves a team, with correct labels, cash collected and any shared-order rule | Addresses DF-013-F001, DF-013-F002 and DF-013-F005 together (DF-013-E006, DF-013-E007, DF-013-E009) | Yes: Q-018 (who settles, what a delivery earns) |
| DF-013-R02 | D. Technical | Implement | Page the history and earnings responses, filter buckets in the query rather than in memory, and batch the order, customer and vendor lookups. The dashboard should stop re-reading the whole history three times per refresh. | Every history, bucket and earnings request loads all assignments of all active teams with one order lookup each (DF-013-E003, DF-013-E006); runtime cost unmeasured | No |
| DF-013-R03 | C. UI/UX | Correct | Make the profile a reliable exit and help point: *Switch*, *Logout* and *Contact support* available in every state | DF-013-F006, DF-013-F007 (DF-013-E011, DF-013-E012) | Yes: the support owner (Q-018) |

### DF-013-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: each completed delivery credits the order's delivery fee, or a configured default. Only the captain sees it. The detail labels the order total as *Order Earnings*. Shared deliveries are not marked, cash collected is not shown, and the record disappears when the captain leaves a team. |
| Intended behaviour | Designed: earnings per order, shared orders tagged, and a detail with total earnings, order earnings and order fees (DR-105). Who settles is open (Q-018). |
| Identified problem | The figures have no agreed basis, are labelled inconsistently, and no paying party can see or reconcile them. |
| Supporting evidence (IDs) | DF-013-E005, DF-013-E006, DF-013-E007, DF-013-E008, DF-013-E009 |
| Root cause | See DF-013-F001, DF-013-F002 and DF-013-F005 |
| User impact | Captains know what they are owed and by whom, and can check it against their cash and their pay. |
| Business impact | Hypothesis: fewer pay disputes and a defensible record. Not measured. |
| Operational impact | The paying party settles from the same statement instead of reconstructing it. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: after the Q-018 decision, every completed delivery creates an earnings line by the decided rule. The line shows the delivery fee earned, any deductions, cash collected and whether it was shared. The captain sees the lines and period totals; the paying party (vendor, or operations if the platform settles) sees the same lines per captain and can mark them settled. Lines stay visible to the captain after leaving a team. |
| Alternatives, with advantages and disadvantages | (a) Labels only, model stated as vendor-settled (H-A): smallest change, but no shared record. (b) A shared statement without platform payouts (H-B): a common record for vendor and captain; needs a vendor view and a settled flag. (c) Platform-settled earnings with a share ratio and payout records, like Connect drivers (H-C): full control, but needs captain payout details, which brings in the Vendor banking concerns (SYS-F007 to SYS-F011) for captains, and the largest change. |
| Dependencies and implementation considerations | Q-018 (settlement party and model); Q-002 and DF-012 for cash handling; translations; the CMS if operations settle. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer earnings-related support contacts and disputes. Measure the number of captain support contacts tagged "earnings" before and after. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-013-F001, DF-013-F002 and DF-013-F005, plus: the paying party's view equals the captain's for the same period. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (earnings model and settlement, Q-018) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Delivery recorded (DF-012)"] --> a2["Fee = delivery fee or default, on the assignment"]
    a2 --> a3["Captain Earnings tab only; Order Earnings = order total"]
    a4["Vendor, operations, CMS"] -. "no view" .-> a2
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Delivery recorded"] --> b2["Earnings line by the decided rule: fee, deductions, cash, shared"]
    b2 --> b3["Captain statement, kept after leaving a team"]
    b2 --> b4["Paying party's statement, settled flag"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-013 (whole flow) | Notes only | Unverified | Partially Collected | DF-013-E002, DF-013-E004, DF-013-E006, DF-013-E007, DF-013-E009, DF-013-E011, DF-013-E012 | In the source, history with its filters, earnings with a detail, and the profile with the account switch are built. The earnings detail shows the order total as Order Earnings, shared orders are untagged, and the profile has no Contact support. Build 19 was not observed past sign-in. The design verdict waits for Q-018: switch destination, captain support owner, and who settles earnings. |
| `DF-013/DS-130` | Approve | Unverified | Partially Collected | DF-013-E001, DF-013-E002, DF-013-E003, DF-013-E004 | Clear. In the source, history is the fourth chip in the Orders tab. Past orders still show customer contact. Not observed in build 19. |
| `DF-013/DS-130/UI-094` | Approve | Unverified | Partially Collected | DF-013-E001 | Clear as the entry to Orders. Not observed in build 19. |
| `DF-013/DS-130/UI-111` | Approve | Unverified | Partially Collected | DF-013-E002 | Clear. All, Delivered and Failed are built in the source; the empty-state copy needs correcting. Not observed in build 19. |
| `DF-013/DS-131` | Notes only | Unverified | Partially Collected | DF-013-E001, DF-013-E005, DF-013-E006, DF-013-E009 | Built in the source, with a date and order-number filter. What a delivery earns and who settles it are open under Q-018. |
| `DF-013/DS-131/UI-094` | Approve | Unverified | Partially Collected | DF-013-E001 | Clear as the entry to Earnings. Not observed in build 19. |
| `DF-013/DS-131/UI-112` | Notes only | Confirmed Mismatch | Verified | DF-013-E005, DF-013-E008 | In the source, no row carries the Shared order tag. The per-row amount depends on the earnings model (Q-018). |
| `DF-013/DS-132` | Notes only | Unverified | Partially Collected | DF-013-E005, DF-013-E006, DF-013-E007 | A row opens the detail in the source. The meaning of the detail's amounts is open under Q-018. |
| `DF-013/DS-132/UI-112` | Approve | Unverified | Partially Collected | DF-013-E005 | The row tap is built in the source; the row content is assessed at DS-131. |
| `DF-013/DS-132/UI-113` | Notes only | Confirmed Mismatch | Verified | DF-013-E007 | In the source, Order Earnings shows the customer's order total, and Total Earnings repeats the fee. The amounts need definition under Q-018. |
| `DF-013/DS-133` | Approve | Unverified | Partially Collected | DF-013-E001, DF-013-E007 | Clear. Done returns to the unchanged list in the source. Not observed in build 19. |
| `DF-013/DS-133/UI-113` | Approve | Unverified | Partially Collected | DF-013-E007 | Clear for the Done control; the amounts are judged at DS-132. |
| `DF-013/DS-133/UI-112` | Approve | Unverified | Partially Collected | DF-013-E005 | Clear as the destination of Done; the row content is judged at DS-131. |
| `DF-013/DS-134` | Approve | Unverified | Partially Collected | DF-013-E001, DF-013-E011, DF-013-E012, DF-013-E013, DF-013-E014, DF-013-E015 | The profile is read-only in the source, with no Contact support. Its actions are hidden when the profile fails to load. The support owner is open under Q-018. |
| `DF-013/DS-134/UI-094` | Approve | Unverified | Partially Collected | DF-013-E001 | Clear as the entry to Profile. Not observed in build 19. |
| `DF-013/DS-134/UI-114` | Approve | Confirmed Mismatch | Verified | DF-013-E011, DF-013-E012 | In the source, phone, vendor and vehicle are shown, with Switch and Logout but no Contact support. The phone shown is the invitation copy. |
| `DF-013/DS-135` | Notes only | Unverified | Partially Collected | DF-013-E011, DF-013-E013 | In the source, the switch opens the customer dashboard and is remembered for the next sign-in. The destination is the ticket's open branch (Q-018). |
| `DF-013/DS-135/UI-114` | Notes only | Unverified | Partially Collected | DF-013-E011, DF-013-E013 | The switch control exists in the source; its destination is open under Q-018. |
| `DF-013/DR-095` | Notes only | Unverified | Partially Collected | DF-013-E001, DF-013-E010 | The tab bar is built in the source. Today's earnings count deliveries by assignment date. The online-status decision and Q-018 are open. |
| `DF-013/DR-104` | Approve | Unverified | Partially Collected | DF-013-E002, DF-013-E003 | Clear and built in the source. Not observed in build 19. |
| `DF-013/DR-105` | Notes only | Confirmed Mismatch | Verified | DF-013-E005, DF-013-E006, DF-013-E007, DF-013-E008 | In the source, shared orders are untagged and Order Earnings is not an earning. The earnings model and settlement are open under Q-018. |
| `DF-013/DR-106` | Notes only | Confirmed Mismatch | Verified | DF-013-E011, DF-013-E012, DF-013-E013 | In the source, Contact support is missing, and Switch and Logout are hidden after a failed profile load. The switch destination and support owner are open under Q-018. |

## 15. Remaining limitations

- No DF-013 screen was reached in build 19. The app has no guest entry, and the emulator has no backend or test captain, so runtime stopped at sign-in (RTB-E014). Every assessment is source-derived. The five *Confirmed Mismatch* items rest on exact source citations, with build 19 equivalence unproven.
- The build 19 package was not inspected for this flow, so the captain strings and screens in build 19 are not confirmed (D07).
- Figma is unavailable (D06). The designed meaning of *Order Earnings* and *Order fees* (UI-113) and the profile layout (UI-114, a pasted reference image) are known only from handoff titles.
- The configured default captain fee, the server time zone and the payout arrangements between vendors and captains live in configuration or outside the system and were not read. Their values are unknown.
- Whether a delivery later cancelled or refunded keeps its fee was not traced.
- The behaviour of the shell when offline at start-up with a remembered captain preference was not traced beyond the profile tab.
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
| Export check (exported count equals approved items) | 22 of 22 flow items and 1 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-013 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:45.589Z) |
| Native submission status | Submitted in the explorer and exported natively; 23 records in the flow export |
| Expected scoped decision items | 22 |
| Submitted scoped decision items | 22 |
| Approved count | 12 |
| Rejected count | 0 |
| Notes-only count | 10 |
| Linked questions answered | 1 (Q-018) |
| Linked conflicts answered | 0 |
| Missing review items | 0 |
| Pending management decisions | Q-018 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `013be6e05ca98127ccd040e08d94de8a02bedde810b9d4e6b6fa3149cef0edf4`) |

### Submission summary

- **Overall engineering assessment.** the captain can reach Order History, Earnings with a per-order detail, and Profile from the tab bar as designed, and the navigation is clear and built in the source. The flow as a whole stays at Notes only because the earnings model, who settles earnings and where "Switch to user account" leads remain open under Q-018, and the earnings screens present money figures that do not mean what their labels say. Nothing was observed in build 19.
- **Main strengths.** history offers the designed All, Delivered and Failed filters; Earnings adds date and order-number filters; Done returns from the detail to the unchanged list; the profile shows phone, vendor and vehicle type.
- **Main concerns.** the earnings detail shows the customer's order total as "Order Earnings" beside a smaller "Total Earnings" (DF-013-F001); the build's earning rule is undefined in the design (DF-013-F002); today's earnings use the assignment date while the list uses the delivery date (DF-013-F003); history keeps past customers' phones, addresses and call actions without limit (DF-013-F004); shared orders are untagged (DF-013-F005); "Contact support" is missing (DF-013-F006); Switch and Logout disappear when the profile fails to load (DF-013-F007).
- **Remaining implementation risks.** failed reloads keep old rows without notice and re-total them under a new filter (DF-013-F008); the empty history text refers to today (DF-013-F009); the profile phone can be stale after a verified change (DF-013-F010).
- **Remaining business decisions.** Q-018 (earnings model and settlement, captain support owner, switch destination, and how a captain changes online status).
- **Recommended improvements.** the earnings detail labels and the retention of customer contact data should be corrected first; the product owner should decide Q-018, after which the earnings figures, support entry and switch destination should be aligned and retested with a test captain account in a non-production environment.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 3 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-013/DS-132/UI-112` | Notes only | Approve | Tapping an earnings row to open its detail is clear and independent of the earnings model; the row content is judged at DS-131 and the amounts at UI-113. |
| `DF-013/DS-134` | Notes only | Approve | Opening the captain profile from the tab bar is clear and holds under any answer to Q-018, which governs the switch destination and support owner rather than the profile step; the implementation gaps are recorded separately. |
| `DF-013/DS-134/UI-114` | Notes only | Approve | The profile content (phone, vendor, vehicle type and the three actions) is clear in the design; Q-018 decides where the switch and support lead, which is judged at DS-135 and DR-106. |
