# DF-010 · Manage the delivery team: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a vendor set up shared delivery with nearby stores and build the store's own team of delivery captains, inviting each captain by name and mobile number. |
| Main users | Vendors with an active shop, in vendor view. Invited captains receive the SMS and continue in DF-011. Administrators have an admin API for captains and delivery settings, with no CMS page. |
| Current implementation | Source-derived only. A *Delivery* card on the vendor dashboard opens a Delivery menu with four tiles. *Delivery Settings* stores a shared-delivery switch, a radius and a matching window per store. The server uses them when a captain is assigned, and a 30-second matcher adds other opted-in stores' orders to the captain's trip. *Delivery Team* lists the store's captains under Active and Pending tabs, refreshed every 10 seconds, with Resend and Remove. *Add Captain* takes a name, a Jordanian mobile number and a vehicle. For a new number the server stores a Pending Activation entry with a random invitation code and queues an SMS link after commit; the app shows *Invitation Sent!*. A number that already belongs to an activated captain is added as Active at once. |
| Main observations | The designed steps, the Pending Activation entry and the confirmation exist in the source in English and Arabic. The server scopes the roster and every roster action to the caller's own store. Seven findings: an activated captain is added to a store without the captain's acceptance (DF-010-F001, High); a store's re-invitation lifts an administrator's suspension (DF-010-F002, High); removal ignores orders the captain carries (DF-010-F003); the confirmation does not depend on the SMS (DF-010-F004); invitation SMS have no eligibility or rate controls (DF-010-F005); invitation links never expire (DF-010-F006); availability is written per team, so a busy captain reads as online to a second store (DF-010-F007). Operations have no CMS page for captains or delivery settings (SYS-F004). |
| Evidence limitations | Not observed in build 19: the entry needs sign-in, an active shop and a backend, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). SMS gateway configuration was not read. Captain-side effects are traced only as far as this flow needs them (DF-011, DF-012). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 14 Approve, 0 Reject, 22 Notes only; whole flow Notes only. Draft before revalidation: Every item is *Unverified* with *Partially Collected* evidence. Design: *Approve* proposed for DS-104, DS-106, UI-084 at both steps and UI-085. *Notes only* elsewhere until Q-012, CF-011, CF-014 and CF-016 are decided, and for the DF-011 screens and rules assessed there. Seven findings: two High, five Medium. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 7/7 · screen-at-step items 18/18 · rules 11/11 · acceptance criteria 3/3 · linked Q 3 · linked CF 3 · findings 7 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-010 · Manage the delivery team |
| Domain | Delivery operations |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-010 · `local/workbooks/DF-010.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-010) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Manage the delivery team. |
| Business area | Delivery operations |
| Actors | Primary: Vendor · others: none |
| Trigger | Open Deliveries on the vendor dashboard. |
| Preconditions | A vendor can access delivery settings or the team roster. |
| Inputs | Not stated in the ticket. Implemented: on Delivery Settings, the shared-delivery switch, a radius (1, 3, 5, 10, 15 or 20 km) and a matching window (3, 5, 10 or 15 minutes). On Add Captain, a name (letters only), a Jordanian mobile number (+962 7XXXXXXXX) and a vehicle (Scooter, Car or Van). On the roster, *Resend Invitation* and *Remove*. |
| Outputs | Not stated in the ticket. Implemented: the store's `vendor_delivery_settings` row. A `vendor_captains` row in PENDING_ACTIVATION with a single-use invitation code, and an SMS link queued after commit. For a number that already belongs to an activated captain, an ACTIVE row and an *added* SMS instead. The *Invitation Sent!* screen and the Pending roster entry. Removal marks the row DISABLED and revokes its link. |
| Completion condition | The invitation branch shows confirmation and a Pending Activation roster entry. The destination after Save Settings is open. Source-derived: UI-084 confirms the invitation, and the Pending tab lists the captain as *Pending Activation*. *Save Settings* keeps the vendor on the settings screen with *Delivery settings saved*. Not observed in build 19. |
| Upstream dependencies | None documented. Implementation dependency: an active shop registered in DF-028; vendor view opens only for an active shop (DF-029-E012). |
| Downstream handoffs | DF-011 (linking steps DS-105, DS-107). Implementation dependency IL-14: the roster feeds the captain picker of DF-009 and DF-018 and the captain shell of DF-012, and the shared-delivery settings open the matching window on assignment. IL-18: vendors also assign subscription service legs to these captains (DF-006). |
| Blocking decision | Branch · Q-012 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-101 shows shared-delivery radius and time window. | Source-derived: UI-081 shows the *Enable Shared Delivery* switch, a *Shared Delivery Radius* dropdown and a *Matching Time Window* dropdown, loaded from and saved to the store's settings. Met in the source; not observed in build 19. To verify: a fictional active vendor on the approved non-production backend, in English and Arabic. | Partially Collected | DF-010-E003, DF-010-E004 |
| AC-2 | DS-105 shows invitation confirmation. | Source-derived: for a new number, *Send Invitation* replaces the form with *Invitation Sent!*, the number entered and the SMS note. Not shown for a number that already belongs to an activated captain (DF-010-F001). Shown whether or not the SMS is sent (DF-010-F004). Met in the source for the designed case; not observed in build 19. To verify: invite a fictional number with SMS enabled and disabled. | Partially Collected | DF-010-E009, DF-010-E010, DF-010-E011 |
| AC-3 | DS-106 includes the pending captain in the roster. | Source-derived: *Done* returns to the team screen, which reloads; the Pending tab lists the captain with *Pending Activation* and *Invitation sent* and the time. The screen opens on the Active tab. Met in the source; not observed in build 19. | Partially Collected | DF-010-E007, DF-010-E008 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). Vendor view opens only for an active shop. Its bottom bar has three tabs (Dashboard, My Products, My Shop). The dashboard shows a *Delivery* card that opens the Delivery menu: Delivery Settings, Delivery Areas, Payment Details and Delivery Team. Delivery Settings loads the store's switch, radius and window (defaults: off, 5 km, 5 minutes). *Save Settings* stores them and stays on the screen with a confirmation message. Delivery Team lists the store's captains under *Active* and *Pending*. The list refreshes every 10 seconds while visible. *+ Add Captain* opens a form for a name, a +962 mobile number and a vehicle. The server then takes one of three branches. A number already on this team returns a conflict: the app offers *Resend Invitation* for a pending captain, or *View team*. A number that belongs to a captain activated on any team becomes an ACTIVE member at once, and the captain gets an *added* SMS. Any other number becomes a PENDING_ACTIVATION entry with an invitation code, and an SMS with the activation link is queued after commit; the app shows *Invitation Sent!*. *Done* returns to the team list, where the captain appears under *Pending*. The entry becomes Active when the captain completes the DF-011 wizard. *Remove* marks the entry DISABLED and revokes its link.

```mermaid
flowchart LR
  D["Vendor dashboard: Delivery card"] --> M["UI-080 Delivery menu: Settings, Areas, Payment Details, Team"]
  M -- "Delivery Settings" --> S["UI-081: switch, radius, window"]
  S -- "Save Settings: PUT" --> S2["Same screen: Delivery settings saved"]
  M -- "Delivery Team" --> T["UI-082: Active and Pending tabs, 10 s refresh"]
  T -- "+ Add Captain" --> A["UI-083: name, +962 mobile, vehicle"]
  A -- "Send Invitation: POST" --> V{"Server"}
  V -- "new number: PENDING row, SMS link after commit" --> I["UI-084 Invitation Sent!"]
  V -- "number activated on any team: ACTIVE row, added SMS" --> X["Back to team: captain is back on your team"]
  V -- "409: pending or active on this team" --> C["Dialog: Resend, or View team"]
  I -- "Done" --> T
  T -- "Remove: DELETE" --> R["Row DISABLED, link revoked"]
  T -. "captain completes DF-011" .-> T
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-100 · Open Deliveries

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open Deliveries |
| Expected system response (Designed) | Vendor delivery dashboard → Delivery menu (Canvas annotation) |
| Observed in build 19 | Not observed. The entry is in vendor view, behind sign-in and an active shop. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-010 row). |
| Source-derived behaviour (Implemented) | Implemented: vendor view opens only for an active shop (DF-029-E012). The vendor home has three bottom tabs, Dashboard, My Products and My Shop, and no Deliveries tab (DF-010-E001). The dashboard shows a *Delivery* card (*Manage delivery preferences*) after the availability card; a tap opens the *Delivery* menu (DF-010-E001). The menu lists four tiles: Delivery Settings, Delivery Areas, Payment Details and Delivery Team. Its class comment still declares two tiles (DF-010-E001). The rest of the dashboard is assessed under DR-034 (DF-010-E002). |
| Source-derived reading | Partly consistent: the Delivery menu exists and leads to both designed areas. The entry is a dashboard card rather than the fourth bottom tab of UI-060, and the menu has two more tiles than UI-080. |
| Next state | Delivery menu (UI-080) |
| Alternative branches | *Delivery Areas* (store delivery zones) and *Payment Details* (Vendor banking area) open screens outside this flow. |
| Error scenarios | A shop that is not active does not reach vendor view (DF-029-E012). The menu makes no network call. |
| Screens | UI-060, UI-080 |
| Rules | DR-034, DR-083 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-010-E001, DF-010-E002 |
| Findings | — |
| Outstanding questions | CF-011: the bottom tab bar and the counter names. Whether Delivery Areas and Payment Details belong in this menu needs product confirmation (DR-083). |

### DS-101 · Delivery Settings

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Delivery Settings |
| Expected system response (Designed) | Delivery menu → Shared-delivery settings (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the screen reads `GET /api/v1/vendor/delivery/settings`. With no stored row the server answers off, 5 km and 5 minutes (DF-010-E004). The screen shows the title *Delivery Setting*, an *Enable Shared Delivery* switch with *Allow orders to be matched with nearby vendors for shared delivery.*, a *Shared Delivery Radius* dropdown (1, 3, 5, 10, 15, 20 km) and a *Matching Time Window* dropdown (3, 5, 10, 15 minutes). A stored value outside the presets is added to its list. The dropdowns stay enabled while the switch is off (DF-010-E003). The values take effect only on the server, at assignment and in the matcher (DF-010-E005). |
| Source-derived reading | Consistent: every designed control exists. Values are fixed presets within server limits. |
| Next state | Save Settings (DS-102), or back to the menu |
| Alternative branches | Back without saving discards the changes without a prompt. |
| Error scenarios | A load failure shows the error and *Retry* (DF-010-E003). |
| Screens | UI-080, UI-081 |
| Rules | DR-083, DR-084, DR-162 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-010-E003, DF-010-E004, DF-010-E005 |
| Findings | — |
| Outstanding questions | Q-012: who may enable shared delivery; whether the pictured radius and window are defaults or limits (DR-162). |

### DS-102 · Save Settings

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Save Settings |
| Expected system response (Designed) | Shared-delivery settings → unverified destination (Control only) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Save Settings* sends `PUT /api/v1/vendor/delivery/settings` with the switch, radius and window, and the stored delivery radius unchanged. The button shows a loading state and ignores taps while busy (DF-010-E003). The server accepts a radius of 1 to 100 km and a window of 1 to 60 minutes, otherwise 400. It creates or updates the store's row and returns the request body, not the stored row (DF-010-E004). On success the screen stays open and shows *Delivery settings saved* (DF-010-E003). From the next assignment, a captain of a store with shared delivery on enters *waiting for shared order* for the window. The matcher then appends READY_FOR_DELIVERY orders of other opted-in stores whose shop lies within the smaller of the two radii (DF-010-E005). |
| Source-derived reading | Consistent: the designed control exists. The destination, open in the design, is implemented as staying on the screen with a confirmation message. |
| Next state | The settings screen, with *Delivery settings saved* |
| Alternative branches | Administrators can change the same settings through the admin API, with a window limit of 120 minutes; no CMS page calls it (DF-010-E006, DF-010-E018). |
| Error scenarios | Offline, timeout or server error: an error message, and the button is enabled again. A window above 60 minutes stored by an administrator appears in the list, and every later save from the app fails with 400. |
| Screens | UI-081 |
| Rules | DR-084, DR-162 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-010-E003, DF-010-E004, DF-010-E005, DF-010-E006 |
| Findings | — |
| Outstanding questions | Q-012: the destination after saving, and the meaning and limits of the radius and window. |

### DS-103 · Delivery Team

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Delivery Team |
| Expected system response (Designed) | Delivery menu → Delivery Team (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the screen reads `GET /api/v1/vendor/delivery/captains`. The server resolves the store from the signed-in user. It lists that store's captains in creation order, hides removed (DISABLED) rows, and first settles elapsed matching windows (DF-010-E008, DF-010-E020). Two tabs, *Active (n)* and *Pending (n)*, split ACTIVE and PENDING_ACTIVATION. Active rows show initials, name, phone, vehicle and an availability chip: *online* (AVAILABLE), *Busy*, *waiting for shared order* or *Offline*. Pending cards show name, phone, a *Pending Activation* chip and *Invitation sent* with the time, but no vehicle (DF-010-E007). The list refreshes silently every 10 seconds while visible and in the foreground. Each entry has a menu with *Resend Invitation* (pending only) and *Remove*; a long press on an active row also offers removal (DF-010-E007). |
| Source-derived reading | Partly consistent: the tabs, vehicle and status exist. The status words follow the team-list design (CF-016). Pending cards omit the vehicle. A captain on two teams can read as online while carrying the other store's order (DF-010-F007). |
| Next state | Add Captain (DS-104), or a Resend or Remove action |
| Alternative branches | Resend: the server checks ownership and pending status, then sends a *Reminder* SMS with the same link (DF-010-E010, DF-010-E013). If the number has meanwhile activated on another team, the membership opens as Active (DF-010-E014). Remove: a confirmation dialog, then `DELETE`; the server marks the row DISABLED and Offline and revokes the link, without checking orders on board (DF-010-E015, DF-010-F003). |
| Error scenarios | Load failure: the error and *Retry*; background refresh failures are silent. Another store's captain ID: refused with 401 rather than 403; an unknown ID: 400 (DF-010-E020). |
| Screens | UI-080, UI-082 |
| Rules | DR-083, DR-085 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-010-E007, DF-010-E008, DF-010-E015, DF-010-E016, DF-010-E020 |
| Findings | DF-010-F003, DF-010-F007 |
| Outstanding questions | CF-016 and Q-012: status words and their meaning for assignment. Q-007: what happens to orders on board when a captain leaves the team. |

### DS-104 · Add Captain

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Add Captain — Vendor roster |
| Expected system response (Designed) | Delivery Team → Add Captain (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the pinned *+ Add Captain* button opens the Add Captain form; on return the team list reloads (DF-010-E007). The form has *Captain Name*, *Mobile Number* and *Vehicle*. The number field has a country picker preset to Jordan (+962) and accepts up to 10 digits. The vehicle chips are Scooter, Car and Van, with no default. *Send Invitation* stays disabled until three conditions hold: the name contains letters only; the number is a Jordanian mobile (7XXXXXXXX, optional leading zero) with +962 selected; a vehicle is chosen. Inline messages say what is missing (DF-010-E009). |
| Source-derived reading | Partly consistent: the designed transition and fields exist. A required vehicle choice is added that UI-083 does not show. |
| Next state | Add Captain form (UI-083) |
| Alternative branches | Back returns to the team list, which reloads. |
| Error scenarios | None at this step; validation is local. |
| Screens | UI-082, UI-083 |
| Rules | DR-086, DR-163 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-010-E007, DF-010-E009 |
| Findings | — |
| Outstanding questions | — (CF-014 and CF-016 concern the screens' content, not this transition) |

### DS-105 · Send Invitation

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Send Invitation — Name and mobile number entered |
| Expected system response (Designed) | Add Captain → Invitation Sent (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Send Invitation* posts the name, the +962 number and the vehicle (DF-010-E009). The server validates the name, converts the number to +9627XXXXXXXX (DF-010-E010) and then takes one of three branches. (a) The number is already on this team: pending gives 409 `CAPTAIN_INVITE_PENDING`; active gives 409 `CAPTAIN_ALREADY_ACTIVE`; removed (DISABLED) is revived (DF-010-E010, DF-010-E014). (b) The number belongs to a captain who completed activation on any team: a new ACTIVE membership, no invitation, and an *added* SMS (DF-010-E014, DF-010-F001). (c) Otherwise: a PENDING_ACTIVATION row with a random invitation code; after commit, an SMS with the activation link (DF-010-E010, DF-010-E012, DF-010-E013). The app replaces the form with *Invitation Sent!* for (c). For (b) and a revived activated captain it returns to the team with *{name} is back on your delivery team.* For a 409 it shows a dialog: *Invitation already sent* with *Resend Invitation*, or *Already on your team* with *View team* (DF-010-E009). |
| Source-derived reading | Partly consistent: the designed invitation and confirmation exist for a new number. An activated captain is added without invitation (DF-010-F001). The confirmation appears before the SMS is attempted (DF-010-F004). |
| Next state | Invitation Sent (UI-084); or the team list for branch (b) |
| Alternative branches | Conflict dialogs as above. Resend from the pending dialog sends a reminder and opens UI-084. |
| Error scenarios | Offline or timeout: a message, and the button is enabled again. A timeout after the server committed: a retry gets the pending dialog. Two concurrent sends: the unique key refuses the second with a generic 409 message. A store that is not active is not refused (DF-010-F005). |
| Screens | UI-083, UI-084 |
| Rules | DR-086, DR-163 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-010-E009, DF-010-E010, DF-010-E011, DF-010-E012, DF-010-E013, DF-010-E014, DF-010-E017 |
| Findings | DF-010-F001, DF-010-F002, DF-010-F004, DF-010-F005, DF-010-F006 |
| Outstanding questions | Invitation policy: Q-011 in its DF-011 context (not linked to DF-010 in the matrix) and Q-012 (who may invite). CF-014: the country prefix. |

### DS-106 · Return to the team list

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Return to the team list — New captain listed as "Pending Activation" • Invitation sent |
| Expected system response (Designed) | Invitation Sent → Pending Activation roster (Depicted states • transition inferred) |
| Observed in build 19 | Not observed; runtime stopped at sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Done* closes UI-084 and returns to the team screen, which reloads (DF-010-E011, DF-010-E007). The new captain appears under *Pending (n)* with *Pending Activation* and *Invitation sent · Just now*. The screen opens on the Active tab, so the vendor must switch tabs to see the entry (DF-010-E007). The entry becomes Active when the captain completes the DF-011 wizard, and the 10-second refresh shows the change (DF-010-E007, DF-010-E008). |
| Source-derived reading | Consistent: the pending entry and its labels exist. The tab opened on return is not the Pending tab. |
| Next state | Delivery Team, Pending tab entry |
| Alternative branches | For an activated captain (DS-105 branch b) the entry is listed as Active instead (DF-010-F001). |
| Error scenarios | A reload failure shows the error and *Retry*. |
| Screens | UI-084, UI-085 |
| Rules | DR-085, DR-086, DR-163 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-010-E007, DF-010-E008, DF-010-E011 |
| Findings | DF-010-F001, DF-010-F004 |
| Outstanding questions | — |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-100 | UI-060 | Design 4607:1715 | Dashboard "Hi Raghad Restaurant" with a fourth bottom tab "Deliveries": Primary screen | Notes only | Unverified | Partially Collected | DF-010-E001, DF-010-E002 | Implemented as `VendorDashboardScreen` inside `VendorHomeScreen`. The bottom bar has three tabs (Dashboard, My Products, My Shop), not the designed fourth *Deliveries* tab. The delivery entry is a dashboard card. Dashboard content is assessed under DR-034, whose main context is DF-009 (DS-078). The verdict waits for CF-011. Visual equivalence is not claimed. |
| DS-100 | UI-080 | Design 4570:966 | "Delivery" menu: Delivery Settings / Delivery Team: Primary screen | Notes only | Unverified | Partially Collected | DF-010-E001 | Implemented as `VendorDeliveryMenuScreen`: header *Delivery* and four tiles (Delivery Settings, Delivery Areas, Payment Details, Delivery Team). UI-080 shows two. Whether the two added tiles belong here needs product confirmation (DR-083). |
| DS-101 | UI-080 | Design 4570:966 | "Delivery" menu: Delivery Settings / Delivery Team: Primary screen | Notes only | Unverified | Partially Collected | DF-010-E001 | The *Delivery Settings* tile opens UI-081. Same screen-level note as at DS-100. |
| DS-101 | UI-081 | Design 4570:1281 | "Delivery Setting": Enable Shared Delivery, radius, matching time window — Save Settings: Primary screen | Notes only | Unverified | Partially Collected | DF-010-E003 | Implemented as `VendorDeliverySettingsScreen`: title *Delivery Setting* (the menu tile says *Delivery Settings*), switch, description, radius and window dropdowns, and *Save Settings*. The options are presets; whether the pictured values are defaults or limits is open (DR-162, Q-012). The dropdowns stay enabled while the switch is off (DF-010-R04). |
| DS-102 | UI-081 | Design 4570:1281 | "Delivery Setting": Enable Shared Delivery, radius, matching time window — Save Settings: Primary screen | Notes only | Unverified | Partially Collected | DF-010-E003, DF-010-E004 | *Save Settings* keeps the vendor on the screen with *Delivery settings saved*. The designed destination is open (Q-012). |
| DS-103 | UI-080 | Design 4570:966 | "Delivery" menu: Delivery Settings / Delivery Team: Primary screen | Approve | Unverified | Partially Collected | DF-010-E001 | The *Delivery Team* tile opens UI-082. Same screen-level note as at DS-100. |
| DS-103 | UI-082 | Design 4570:1146 | "Delivery Team": tabs Active / Pending. Add Captain: Primary screen | Notes only | Unverified | Partially Collected | DF-010-E007 | Implemented as `VendorDeliveryTeamScreen`: *Delivery Team* header, *Active (n)* and *Pending (n)* tabs, rows with name, phone, vehicle and availability chip, and a pinned *+ Add Captain*. The words *online*, *Busy*, *waiting for shared order* and *Offline* follow the team-list design. The assign list says *Available* for the same state, and the code declares the difference deliberate (CF-016). The verdict waits for CF-016 and Q-012. |
| DS-104 | UI-082 | Design 4570:1146 | "Delivery Team": tabs Active / Pending. Add Captain: Primary screen | Approve | Unverified | Partially Collected | DF-010-E007 | *+ Add Captain* opens UI-083. The screen-level dependency on CF-016 remains. |
| DS-104 | UI-083 | Design 4570:1410 | "Add Captain": name, mobile — Send Invitation: Primary screen | Approve | Unverified | Partially Collected | DF-010-E009 | Implemented as `VendorAddCaptainScreen`: name, mobile with a Jordan (+962) picker, and a required vehicle choice (Scooter, Car, Van) that UI-083 does not show. *Send Invitation* stays disabled until the form is valid. CF-014: the design's sample number uses +971 where other designs use +962; the build accepts only +962. |
| DS-105 | UI-083 | Design 4570:1410 | "Add Captain": name, mobile — Send Invitation: Primary screen | Approve | Unverified | Partially Collected | DF-010-E009, DF-010-E010 | *Send Invitation* posts the form; validation and conflict dialogs as described at DS-105. The verdict waits for CF-014 and for acceptance of the added vehicle field. |
| DS-105 | UI-084 | Design 4570:1561 | "Invitation Sent!": Primary screen | Approve | Unverified | Partially Collected | DF-010-E011 | Implemented as `CaptainInviteSentScreen`: *Invitation Sent!*, *An invitation has been sent to*, the number entered (left to right), *The captain will receive an SMS with a link to his account to get started.* and *Done*. Arabic strings are present. CF-014 concerns only the design's sample number. Shown before the SMS is attempted (DF-010-F004), and not shown for an activated captain (DF-010-F001). Not observed in build 19. |
| DS-106 | UI-084 | Design 4570:1561 | "Invitation Sent!": Primary screen | Approve | Unverified | Partially Collected | DF-010-E011, DF-010-E007 | *Done* closes the screen and returns to the team list, which reloads. |
| DS-106 | UI-085 | Design 4570:1622 | Delivery Team with a "Pending Activation — Invitation sent" entry: State variant | Approve | Unverified | Partially Collected | DF-010-E007 | Implemented on the Pending tab: name, phone, *Pending Activation* chip, *Invitation sent* and the time. The vehicle chosen on UI-083 is not shown, and the screen opens on the Active tab (DF-010-R04). CF-016 concerns the active rows' availability words, not this entry. |
| — | UI-087 | Design 4576:601 | "Welcome to 3lababee! You have been invited to join as a Delivery Captain." — Get Started: Primary screen | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. Implemented as the welcome page of `CaptainActivationScreen` (*Welcome to 3lababee!*, *Get Started*), reached from the SMS link. |
| — | UI-088 | Design 4579:608 | "Step 1 of 3 — Verify your Number" (empty): Primary screen | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. Step 1 shows the masked number and four boxes for its last four digits. |
| — | UI-089 | Design 4584:601 | Same with four digits entered and "resend in 00:45": State variant | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. A 45-second countdown is shown. The four digits are the end of the invited number, not a sent code, and the resend control only restarts the timer (declared cosmetic in the code). |
| — | UI-092 | Design 4579:740 | "Step 2 of 3 · Create Password" (primary screen) | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. Password rules (8 characters, upper case, number, special character) are checked in the app and on the server. |
| — | UI-093 | Design 4573:653 | "Step 3 of 3 — Complete Your Profile": vehicle, plate, three required documents — Done: Primary screen | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. Vehicle, plate and three documents (driver's licence, vehicle licence, non-criminal certificate *Valid within the last 3 months*). The app requires the documents; the server does not. |

### Screen observations

No screenshot exists for this flow. The notes below are source-derived (Implemented) and unverified at runtime.

- **Language.** Every delivery string used by these screens has English and Arabic entries (DF-010-E003, DF-010-E007, DF-010-E009, DF-010-E011). The English settings title *Delivery Setting* differs from the menu tile *Delivery Settings*; Arabic uses one phrase for both. Status words mix case (*online*, *waiting for shared order* against *Busy*, *Offline*). The invitation, reminder and *added* SMS are hard-coded in English (DF-010-E010, DF-010-E014). Right-to-left layout was not observed.
- **Feedback and loading.** Loading states on Save Settings and Send Invitation, with repeat taps ignored. Errors appear as snackbars; first-load failures show *Retry*. The 10-second roster refresh never replaces the list with an error (DF-010-E007).
- **Navigation.** The Add Captain form is replaced by *Invitation Sent!*, so Back from the confirmation returns to the team list rather than the filled form. *Done* returns to the team list on the Active tab (DF-010-R04).
- **Roster detail.** The pending card's time comes from the original invitation and does not change after a reminder (DF-010-E007, DF-010-E010). The removal dialog asks *Are you sure you want to remove {name} from your delivery team?* and says nothing about orders on board (DF-010-F003).
- **Accessibility.** TalkBack, large text and contrast were not exercised.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-034 · The vendor dashboard shows four order counters, a My Services card ("Manage Services"), an Orders Summary (Delivered, Cancelled, Returned, Delivery Failed) and two promos.

| Field | Value |
|---|---|
| Requirement | The vendor dashboard shows four order counters, a My Services card ("Manage Services"), an Orders Summary (Delivered, Cancelled, Returned, Delivery Failed) and two promos. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens the dashboard |
| Enforced at | Client (dashboard layout) |
| Implementation behaviour | Implemented: under *Overview*, four counters: *Pending Orders*, *Preparing*, *Confirmed Orders*, *Out for Delivery*. Then *My Services*, the store availability card and the *Delivery* card, which the rule does not list. *Orders Summary* has *Delivered*, *Cancelled* and *Delivery failed*, and no *Returned* item. Two promos follow: AI Reels and Services (DF-010-E002, DF-010-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | None traced in this flow. |
| Consistency | Counter names follow the build's own vocabulary (*Preparing*), which CF-011 sets against *Packaging Orders*. The summary lacks *Returned*. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E002, DF-010-E001 |
| Rationale | In DF-010 the dashboard is only the entry. The rule is shared with DF-004, DF-006 and DF-009, and its main context is DF-009 (DS-078). The verdict here waits for CF-011. The missing *Returned* item is recorded for the DF-009 context. |
| Findings | — |

### DR-083 · The vendor's Delivery area has two parts: Delivery Settings and Delivery Team.

| Field | Value |
|---|---|
| Requirement | The vendor's Delivery area has two parts: Delivery Settings and Delivery Team. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens Deliveries |
| Enforced at | Client (menu) |
| Implementation behaviour | Implemented: four tiles: Delivery Settings, Delivery Areas, Payment Details, Delivery Team. The two added tiles carry code comments: delivery areas restrict where the store delivers, and payment details are required to accept bank-transfer orders (DF-010-E001). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | None |
| Consistency | Both designed parts exist; the class comment still describes two tiles. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E001 |
| Rationale | The two designed parts are built. The rule is linked to Q-012, and the build widens the area to four parts. Product should confirm the four-part menu before the rule is approved. |
| Findings | — |

### DR-084 · The vendor can enable shared delivery to match orders with nearby vendors.

| Field | Value |
|---|---|
| Requirement | The vendor can enable shared delivery to match orders with nearby vendors. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens shared-delivery settings |
| Enforced at | Client (switch); server (stored per store, read at assignment and by the matcher) |
| Implementation behaviour | Implemented: the switch is stored as `sharedDeliveryEnabled` (DF-010-E003, DF-010-E004). When this store assigns one of its captains with the switch on, the captain enters WAITING_SHARED until the window ends (DF-010-E005). Every 30 seconds by default, the matcher takes each waiting captain. It appends unassigned READY_FOR_DELIVERY orders of other stores that also have the switch on, when the two shop addresses lie within the smaller of the two radii. A matched order is assigned to the waiting captain as a shared assignment (DF-010-E005). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A store with no stored row counts as off. The matcher does not re-check the home store's switch while a window is open. Distance is measured between shops, not between delivery addresses. |
| Consistency | Client, server and matcher agree on the flag. The entity comment still calls matching "Phase 2" (stale). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E003, DF-010-E004, DF-010-E005 |
| Rationale | The capability is built and enforced on the server. Q-012 must still say who may enable it and that both stores must opt in, as built. |
| Findings | — |

### DR-085 · The delivery team is listed under Active and Pending with each captain's vehicle and status.

| Field | Value |
|---|---|
| Requirement | The delivery team is listed under Active and Pending with each captain's vehicle and status. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor opens Delivery Team |
| Enforced at | Client (tabs, chips); server (status and availability values, store scoping) |
| Implementation behaviour | Implemented: the tabs split ACTIVE and PENDING_ACTIVATION; DISABLED rows are hidden by the server. Active rows show vehicle and availability; pending cards show status and invitation time but not the vehicle (DF-010-E007, DF-010-E008). Assignable states on the server are AVAILABLE and WAITING_SHARED (DF-010-E005). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Availability is written per team row, so a captain carrying another store's order can read as *online* (DF-010-F007, DF-010-E016). |
| Consistency | The team list says *online* where the assign list says *Available* (CF-016). The handoff's decision text also links Q-022, which is not linked to DF-010. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E007, DF-010-E008, DF-010-E016 |
| Rationale | The decision text asks how roster status maps to assignable availability. That is Q-012 and CF-016, both undecided. |
| Findings | DF-010-F007 |

### DR-086 · The vendor invites a captain by name and mobile number. The confirmation describes an SMS link.

| Field | Value |
|---|---|
| Requirement | The vendor invites a captain by name and mobile number. The confirmation describes an SMS link. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Vendor sends invitation / Name and mobile number entered |
| Enforced at | Client (form validation, confirmation copy); server (validation, membership state, invitation code, SMS) |
| Implementation behaviour | Implemented: name, +962 mobile and vehicle. The server validates both fields and creates a PENDING_ACTIVATION entry with an invitation code of 32 hexadecimal characters drawn from a random UUID. The SMS *You've been invited to join {store}'s delivery team on 3lababee. Complete your account:* plus the activation link (the configured public base URL followed by `/activate/` and the code) is queued after commit (DF-010-E010, DF-010-E012, DF-010-E013). UI-084 states that the captain will receive an SMS with a link (DF-010-E011). Nobody reviews the captain before activation: completing the DF-011 wizard makes the entry ACTIVE (DF-010-E019). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | An activated captain is added without an invitation (DF-010-F001). A suspended captain can be re-added (DF-010-F002). A failed SMS is only logged (DF-010-F004). There are no eligibility or rate controls (DF-010-F005). Links never expire (DF-010-F006). |
| Consistency | Client and server apply the same Jordan-only rule. The SMS is English only, while the app is bilingual. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E009, DF-010-E010, DF-010-E011, DF-010-E012, DF-010-E013, DF-010-E014 |
| Rationale | The decision text asks who reviews invited captains and activates their accounts (Q-011, DF-011 context). The build answers "nobody; the captain's own completion activates", which needs a product decision. |
| Findings | DF-010-F001, DF-010-F002, DF-010-F004, DF-010-F005, DF-010-F006 |

### DR-091 · Step 1 asks for the last four digits of the mobile number the vendor registered, shown masked, with a resend timer.

| Field | Value |
|---|---|
| Requirement | Step 1 asks for the last four digits of the mobile number the vendor registered, shown masked, with a resend timer. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Invited captain opens the first verification step |
| Enforced at | Client (masked display, countdown); server (last-four check) |
| Implementation behaviour | Implemented: the activation info shows the number with its last four digits masked. The server compares the four digits typed with the end of the invited number, with no attempt limit. The 45-second timer only restarts itself (DF-010-E019). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Flow-level context only in DF-010. |
| Consistency | Assessed in DF-011. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E019 |
| Rationale | No DF-010 step uses this rule; it is assessed in DF-011. |
| Findings | — |

### DR-093 · The password needs at least 8 characters, one uppercase letter, one number and one special character, and must be confirmed.

| Field | Value |
|---|---|
| Requirement | The password needs at least 8 characters, one uppercase letter, one number and one special character, and must be confirmed. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Captain; when Captain creates and confirms a password |
| Enforced at | Client and server |
| Implementation behaviour | Implemented: the app checks the four rules before Step 2 can continue; the server's `validatePassword` applies the same four rules (DF-010-E019). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Flow-level context only in DF-010. |
| Consistency | Assessed in DF-011. The app tests ASCII letters while the server tests any Unicode letter, so a non-Latin letter counts as special only in the app. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E019 |
| Rationale | No DF-010 step uses this rule; it is assessed in DF-011. |
| Findings | — |

### DR-162 · The shared-delivery settings expose a radius and a matching time window. Sample values are not established limits.

| Field | Value |
|---|---|
| Requirement | The shared-delivery settings expose a radius and a matching time window. Sample values are not established limits. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor configures shared-delivery matching |
| Enforced at | Client (presets); server (limits on save, use at assignment and in the matcher) |
| Implementation behaviour | Implemented: app presets of 1, 3, 5, 10, 15 and 20 km, and 3, 5, 10 and 15 minutes. Server defaults are 5 km and 5 minutes. The vendor endpoint accepts 1 to 100 km and 1 to 60 minutes. The admin endpoint accepts 1 to 100 km and 1 to 120 minutes (DF-010-E003, DF-010-E004, DF-010-E006). The window is how long a captain keeps collecting partner orders after an assignment; the radius applies between shops, using the smaller of the two stores' values (DF-010-E005). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | An admin-set window above 60 minutes cannot be saved back from the app. The vendor endpoint does not bound the delivery radius it carries, while the admin endpoint limits it to 1 to 500 km. |
| Consistency | The limits differ between the vendor and admin endpoints. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E003, DF-010-E004, DF-010-E006 |
| Rationale | The decision text asks whether the pictured values are defaults or limits (Q-012). The build defines both, and they need product confirmation. |
| Findings | — |

### DR-163 · The roster displays Pending Activation after the invitation, pending completion.

| Field | Value |
|---|---|
| Requirement | The roster displays Pending Activation after the invitation, pending completion. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor sends invitation |
| Enforced at | Server (status PENDING_ACTIVATION); client (Pending tab and chip) |
| Implementation behaviour | Implemented: a new invitation creates PENDING_ACTIVATION. The captain's completion of the DF-011 wizard sets ACTIVE and clears the link. Administrator reactivation of a never-activated captain returns it to PENDING_ACTIVATION (DF-010-E008, DF-010-E013, DF-010-E006, DF-010-E019). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | A number already activated on any team is listed as Active at once, never Pending (DF-010-F001, DF-010-E014). |
| Consistency | The status values and the client tab filters agree. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E007, DF-010-E008, DF-010-E013, DF-010-E014, DF-010-E019 |
| Rationale | The decision text asks who changes Pending Activation after invitation (Q-011, DF-011 context). The build lets only the captain's completion change it, with no review, which needs a product decision. |
| Findings | DF-010-F001 |

### DR-165 · Driver and vehicle licence uploads are marked required.

| Field | Value |
|---|---|
| Requirement | Driver and vehicle licence uploads are marked required. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Captain; when Captain uploads licensing documents |
| Enforced at | Client only |
| Implementation behaviour | Implemented: the wizard lists the driver's licence, vehicle licence and non-criminal certificate, and enables *Done* only when all three are uploaded. The server stores documents only when they are sent and does not require them (DF-010-E019). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Flow-level context only in DF-010. |
| Consistency | Assessed in DF-011. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E019 |
| Rationale | No DF-010 step uses this rule; it is assessed in DF-011. |
| Findings | — |

### DR-166 · The captain upload form marks a non-criminal certificate as required and specifies validity within the last three months.

| Field | Value |
|---|---|
| Requirement | The captain upload form marks a non-criminal certificate as required and specifies validity within the last three months. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Captain; when Captain uploads the non-criminal certificate |
| Enforced at | Client (required upload, validity text) |
| Implementation behaviour | Implemented: the certificate card reads *Valid within the last 3 months*. No issue date is captured or checked (DF-010-E019). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Flow-level context only in DF-010. |
| Consistency | Assessed in DF-011. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-010-E019 |
| Rationale | No DF-010 step uses this rule; it is assessed in DF-011. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Stores can bring their own couriers and share trips with nearby stores, and re-adding a known captain avoids a second registration. Trust and legal position are weak in three places. A store can enlist another store's courier without the courier's agreement and see that courier's availability all day. A store can undo an operator's suspension. Invitation SMS carry a sender-chosen store name with no eligibility or rate control, at the platform's SMS cost. Neither design nor code in this flow states how a partner store's order, carried by another store's captain, is settled; the captain earnings flow (DF-013) was not traced here. | DF-010-E005, DF-010-E006, DF-010-E010, DF-010-E014, DF-010-E017 | DF-010-F001, DF-010-F002, DF-010-F005, DF-010-R01, Q-012 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The designed steps are built and extended: a four-tile menu, a required vehicle, conflict dialogs that offer the next step, a re-add path and live statuses. Missing: captain acceptance and a leave-team action; a vendor suspension distinct from removal; a defined invitation validity; one availability vocabulary across the team list, the assign list and the store's own availability card. Pending Activation changes only through the captain's own completion, with no review (Q-011). | DF-010-E001, DF-010-E007, DF-010-E009, DF-010-E014, DF-010-E019 | DF-010-F001, DF-010-F006, DF-010-R01, DF-010-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Validation is clear, with inline messages and a disabled button that says why. Conflicts lead to a useful action, and statuses update without a manual refresh. Friction: the return lands on the Active tab; the dropdowns stay enabled while shared delivery is off; the two settings titles differ; a reminder shows *Invitation Sent!* even when the SMS fails; the removal dialog does not mention orders on board; the pending time does not change after a reminder. The SMS is English only. Accessibility was not exercised. | DF-010-E003, DF-010-E007, DF-010-E009, DF-010-E011, DF-010-E012 | DF-010-F003, DF-010-F004, DF-010-R04, DF-010-R05 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Identity comes from the authenticated principal, and the store is resolved on the server. Resend and remove check that the captain belongs to one of the caller's stores. A guest principal is refused, so SYS-F013 does not apply here, consistent with the SYS-E024 census. Weaknesses: availability written per team row (F007); one DISABLED value for removal and suspension (F002); no link expiry (F006); no store-status or rate control (F005). A foreign captain gets 401 instead of 403, which makes the app refresh its session and retry. The vendor and admin limits differ, and the vendor endpoint does not bound the delivery radius. `updateSettings` returns the request rather than the stored row. The SMS dispatcher logs the full phone number on failure. `vendor_captains` has no index on the invitation code or the phone; impact at current scale is not measured. The `providers` table that V96 references is outside Flyway (SYS-F003); app traffic is subject to SYS-F001 and SYS-F002. | DF-010-E004, DF-010-E006, DF-010-E008, DF-010-E012, DF-010-E013, DF-010-E016, DF-010-E020 | DF-010-F002, DF-010-F005, DF-010-F006, DF-010-F007, SYS-F001, SYS-F002, SYS-F003 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The admin API can list captains, suspend, reactivate, reset availability and edit store delivery settings, with an audit table. No CMS page calls it (SYS-F004). SMS outcomes are kept only in logs, so support cannot answer "the captain did not receive the link". A captain removed with orders on board leaves orders that only reassignment (DF-018) can recover. | DF-010-E006, DF-010-E012, DF-010-E015, DF-010-E018 | SYS-F004, DF-010-F003, DF-010-F004, DF-010-R03 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Make team membership consented and time-bound: invitations that expire and rotate, acceptance for already activated captains, a leave action, suspension per person by operations, and removal that hands over live orders. Give operations a CMS page over the existing admin API. | DF-010-E006, DF-010-E013, DF-010-E014, DF-010-E015 | DF-010-R01, DF-010-R03 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The entry needs sign-in with an active vendor account and a backend; the isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-010). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Vendor view, dashboard *Delivery* card (active shop) → Delivery menu. |
| Evidence still needed | On the approved non-production backend, with a fictional active vendor, a second fictional vendor, fictional captain numbers and SMS sent to a test sink: settings load, save and an out-of-range value; the roster in both tabs in English and Arabic; an invitation with SMS enabled and disabled; each conflict branch; re-adding a removed captain; adding a captain activated on the other store; resend; removal with and without an assigned order; an administrator suspension followed by a vendor re-invitation; an inactive store calling the invite endpoint; the status shown to both stores while one store's order is assigned. |

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06). Nodes kept: 4607:1715, 4570:966, 4570:1281, 4570:1146, 4570:1410, 4570:1561, 4570:1622, note 4570:964; Delivery area nodes 4638:2678 and 4638:2694 (DR-083) | — | — | Transitions are inferred | — |
| All | APK | Unverified: not reachable without a backend and a vendor account; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-100 | Flutter | [`isActive` account_landing_route.dart:19-22](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/account_landing_route.dart#L19-L22) | `isActive` | 19-22 | Vendor view opens only for an active shop (cited from DF-029) | DF-029-E012 |
| DS-100 | Flutter | [`VendorBottomNavBar` vendor_home_screen.dart:60-86](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_home/vendor_home_screen.dart#L60-L86) | `VendorBottomNavBar` | 60-86 | Three pages and the bottom bar | DF-010-E001 |
| DS-100 | Flutter | [`NavBarItem` vendor_bottom_nav_bar.dart:43-68](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_home/widget/vendor_bottom_nav_bar.dart#L43-L68) | `NavBarItem` | 43-68 | Dashboard, My Products, My Shop; no Deliveries tab | DF-010-E001 |
| DS-100 | Flutter | [`OngoingOrdersGrid` vendor_dashboard_screen.dart:52-66](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart#L52-L66) | `OngoingOrdersGrid` | 52-66 | Dashboard card order, Delivery card after the availability card | DF-010-E002 |
| DS-100 | Flutter | [`_DeliveryEntryCard` vendor_dashboard_screen.dart:76-89](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart#L76-L89) | `_DeliveryEntryCard` | 76-89 | Card opens the Delivery menu; comment names the Figma *Deliveries* entry | DF-010-E001 |
| DS-100 | Flutter | [`preparing_orders` ongoing_orders_grid.dart:58-154](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/ongoing_orders_grid.dart#L58-L154) | `preparing_orders` | 58-154 | Four counters under *Overview* | DF-010-E002 |
| DS-100 | Flutter | [`failed_to_delivery` completed_orders_list.dart:43-149](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/widget/completed_orders_list.dart#L43-L149) | `failed_to_delivery` | 43-149 | Orders Summary: Delivered, Cancelled, Delivery failed; no Returned | DF-010-E002 |
| DS-100 | Flutter | [`VendorDeliveryMenuScreen` vendor_delivery_menu_screen.dart:9-67](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_menu_screen.dart#L9-L67) | `VendorDeliveryMenuScreen` | 9-67 | Comment declares two tiles; four are built | DF-010-E001 |
| All | Flutter | [`vendorDeliveryMenuScreen` app_router.dart:1360-1403](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1360-L1403) | `vendorDeliveryMenuScreen` | 1360-1403 | Routes of the seven delivery screens | DF-010-E001 |
| DS-101 | Flutter | [`VendorDeliverySettingsScreen` vendor_delivery_settings_screen.dart:13-16](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_settings_screen.dart#L13-L16) | `VendorDeliverySettingsScreen` | 13-16 | Declared scope and endpoints | DF-010-E003 |
| DS-101 | Flutter | [`_radiusOptionsKm` vendor_delivery_settings_screen.dart:26-29](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_settings_screen.dart#L26-L29) | `_radiusOptionsKm` | 26-29 | Radius and window presets; defaults 5 and 5 | DF-010-E003 |
| DS-101 | Flutter | [`_loadSettings` vendor_delivery_settings_screen.dart:50-74](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_settings_screen.dart#L50-L74) | `_loadSettings` | 50-74 | Load; keeps the delivery radius for the save | DF-010-E003 |
| DS-101 | Flutter | [`_withCurrent` vendor_delivery_settings_screen.dart:98-102](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_settings_screen.dart#L98-L102) | `_withCurrent` | 98-102 | A stored value outside the presets is added to the list | DF-010-E003 |
| DS-101 | Flutter | [`df_delivery_setting` vendor_delivery_settings_screen.dart:115](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_settings_screen.dart#L115) | `df_delivery_setting` | 115 | Title *Delivery Setting* | DF-010-E003 |
| DS-101 | Flutter | [`Switch` vendor_delivery_settings_screen.dart:166-214](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_settings_screen.dart#L166-L214) | `Switch` | 166-214 | Switch and dropdowns; dropdowns not tied to the switch | DF-010-E003 |
| DS-101 | Flutter | [`df_shared_radius` en.json:649-783](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L649-L783) | `df_shared_radius` | 649-783 | English delivery strings (same keys at the same lines in ar.json) | DF-010-E003 |
| DS-102 | Flutter | [`_saveSettings` vendor_delivery_settings_screen.dart:76-96](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_settings_screen.dart#L76-L96) | `_saveSettings` | 76-96 | Busy guard, PUT, success message, no navigation | DF-010-E003 |
| DS-101, DS-102 | API | [`getVendorDeliverySettings` alababee_api.dart:544-550](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L544-L550) | `getVendorDeliverySettings` | 544-550 | GET and PUT settings. Traffic subject to SYS-F001 and SYS-F002 | DF-010-E004 |
| DS-101, DS-102 | Backend | [`updateSettings` OrderDeliveryFlowControllers.kt:284-295](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L284-L295) | `updateSettings` | 284-295 | Settings handlers (GET at 273-282) | DF-010-E004 |
| DS-101 | Backend | [`getSettings` VendorDeliveryService.kt:67-77](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L67-L77) | `getSettings` | 67-77 | Defaults off, 5 km, 5 minutes | DF-010-E004 |
| DS-102 | Backend | [`updateSettings` VendorDeliveryService.kt:79-95](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L79-L95) | `updateSettings` | 79-95 | Limits 1-100 km and 1-60 minutes; upsert; returns the request | DF-010-E004 |
| DS-102 | Backend | [`VendorDeliverySettingsDto` DeliveryFlowDtos.kt:175-180](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/DeliveryFlowDtos.kt#L175-L180) | `VendorDeliverySettingsDto` | 175-180 | No bean constraints; delivery radius unbounded | DF-010-E004 |
| DS-102 | Backend | [`VendorDeliverySettings` DeliveryFlowEntities.kt:183-236](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L183-L236) | `VendorDeliverySettings` | 183-236 | Settings entity; stale "Phase 2" comment | DF-010-E004 |
| DS-102 | DB | [`vendor_delivery_settings` V96__delivery_flow_enhancement.sql:62-71](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L62-L71) | `vendor_delivery_settings` | 62-71 | One row per store; references `providers` (SYS-F003) | DF-010-E004 |
| DS-102 | Backend | [`ASSIGNABLE_AVAILABILITY` OrderDeliveryFlowService.kt:54-64](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L54-L64) | `ASSIGNABLE_AVAILABILITY` | 54-64 | AVAILABLE and WAITING_SHARED are assignable | DF-010-E005 |
| DS-102 | Backend | [`assignCaptain` OrderDeliveryFlowService.kt:114-171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L114-L171) | `assignCaptain` | 114-171 | Opens the window when shared delivery is on; saves only this team's row | DF-010-E005, DF-010-E016 |
| DS-102 | Backend | [`SharedDeliveryMatchingJob` SharedDeliveryMatchingJob.kt:31-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/SharedDeliveryMatchingJob.kt#L31-L50) | `SharedDeliveryMatchingJob` | 31-50 | Matcher every 30 s by default | DF-010-E005 |
| DS-102 | Backend | [`matchOne` SharedDeliveryMatchingJob.kt:89-111](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/SharedDeliveryMatchingJob.kt#L89-L111) | `matchOne` | 89-111 | Partner stores must opt in; shop distance within the smaller radius | DF-010-E005 |
| DS-102 | Backend | [`settle` CaptainWaitingWindowService.kt:71-83](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainWaitingWindowService.kt#L71-L83) | `settle` | 71-83 | Ends an elapsed window | DF-010-E005 |
| DS-102 | Backend | [`PreAuthorize` DeliveryAdminController.kt:72-73](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/api/DeliveryAdminController.kt#L72-L73) | `PreAuthorize` | 72-73 | Admin delivery API requires the ADMIN role | DF-010-E006 |
| DS-102 | Backend | [`updateVendorSettings` DeliveryAdminController.kt:276-282](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/api/DeliveryAdminController.kt#L276-L282) | `updateVendorSettings` | 276-282 | Admin edit of store delivery settings | DF-010-E006 |
| DS-102 | Backend | [`UpdateVendorDeliveryConfigRequest` DeliveryAdminDtos.kt:431-440](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/dto/DeliveryAdminDtos.kt#L431-L440) | `UpdateVendorDeliveryConfigRequest` | 431-440 | Admin limits: radius 1-100, window 1-120, delivery radius 1-500 | DF-010-E006 |
| DS-103 | Flutter | [`VendorDeliveryTeamScreen` vendor_delivery_team_screen.dart:16-22](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L16-L22) | `VendorDeliveryTeamScreen` | 16-22 | Declared scope; live chips | DF-010-E007 |
| DS-103 | Flutter | [`_pendingCaptains` vendor_delivery_team_screen.dart:40-46](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L40-L46) | `_pendingCaptains` | 40-46 | Tabs split ACTIVE and PENDING_ACTIVATION | DF-010-E007 |
| DS-103 | Flutter | [`_loadCaptains` vendor_delivery_team_screen.dart:69-94](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L69-L94) | `_loadCaptains` | 69-94 | Load; silent background reads | DF-010-E007 |
| DS-104, DS-106 | Flutter | [`_openAddCaptain` vendor_delivery_team_screen.dart:96-101](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L96-L101) | `_openAddCaptain` | 96-101 | Opens Add Captain; reloads on return | DF-010-E007 |
| DS-103 | Flutter | [`_resendInvite` vendor_delivery_team_screen.dart:103-114](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L103-L114) | `_resendInvite` | 103-114 | Reminder; *Invitation Sent!* snackbar on HTTP success | DF-010-E007 |
| DS-103 | Flutter | [`_confirmRemove` vendor_delivery_team_screen.dart:116-164](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L116-L164) | `_confirmRemove` | 116-164 | Removal dialog with no mention of orders | DF-010-E015 |
| DS-103 | Flutter | [`_ActiveCaptainRow` vendor_delivery_team_screen.dart:340-407](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L340-L407) | `_ActiveCaptainRow` | 340-407 | Name, phone, vehicle, *online* chip; long press removes | DF-010-E007 |
| DS-106 | Flutter | [`_PendingCaptainCard` vendor_delivery_team_screen.dart:411-526](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L411-L526) | `_PendingCaptainCard` | 411-526 | Pending Activation chip, *Invitation sent* and time; no vehicle | DF-010-E007 |
| DS-103 | Flutter | [`_CaptainMenu` vendor_delivery_team_screen.dart:528-563](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L528-L563) | `_CaptainMenu` | 528-563 | Resend (pending only) and Remove | DF-010-E007 |
| DS-103 | Flutter | [`kCaptainStatusPollInterval` captain_live_refresh.dart:7-8](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/captain_live_refresh.dart#L7-L8) | `kCaptainStatusPollInterval` | 7-8 | 10-second refresh | DF-010-E007 |
| DS-103 | Flutter | [`_refreshIfVisible` captain_live_refresh.dart:82-103](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/captain_live_refresh.dart#L82-L103) | `_refreshIfVisible` | 82-103 | Refresh only while visible and in the foreground | DF-010-E007 |
| DS-103 | Flutter | [`isCaptainAssignable` vendor_delivery_common.dart:129-143](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L129-L143) | `isCaptainAssignable` | 129-143 | Mirrors the server's assignable states | DF-010-E007 |
| DS-103 | Flutter | [`AvailabilityChip` vendor_delivery_common.dart:145-190](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart#L145-L190) | `AvailabilityChip` | 145-190 | Chip words; *online* on the team list, *Available* on the assign list, declared deliberate | DF-010-E007 |
| DS-103 | Flutter | [`getVendorCaptains` assign_captain_screen.dart:100-112](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart#L100-L112) | `getVendorCaptains` | 100-112 | The roster feeds the DF-009 and DF-018 picker (IL-14) | DF-010-E007 |
| DS-103 | API | [`getVendorCaptains` alababee_api.dart:590-604](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L590-L604) | `getVendorCaptains` | 590-604 | List, invite, resend, remove | DF-010-E008 |
| DS-103 | API | [`CaptainData` delivery_flow_responses.dart:358-404](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/delivery_flow/delivery_flow_responses.dart#L358-L404) | `CaptainData` | 358-404 | Roster fields: id, name, phone, vehicle, status, availability, invited and activated times | DF-010-E008 |
| DS-103 | Backend | [`requireUserId` OrderDeliveryFlowControllers.kt:43-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L43-L44) | `requireUserId` | 43-44 | User from the principal, else 401 | DF-010-E020 |
| DS-103 | Backend | [`VendorDeliveryController` OrderDeliveryFlowControllers.kt:266-271](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L266-L271) | `VendorDeliveryController` | 266-271 | `/api/v1/vendor/delivery`; no method-level role | DF-010-E020 |
| DS-103 | Backend | [`listCaptains` VendorDeliveryService.kt:182-189](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L182-L189) | `listCaptains` | 182-189 | Own store only; DISABLED hidden; windows settled | DF-010-E008 |
| DS-103 | Backend | [`requireProvider` VendorDeliveryService.kt:522-529](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L522-L529) | `requireProvider` | 522-529 | Store from the user; no status check | DF-010-E017, DF-010-E020 |
| DS-103 | Backend | [`loadOwnedCaptain` VendorDeliveryService.kt:531-546](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L531-L546) | `loadOwnedCaptain` | 531-546 | Ownership check; unknown 400, foreign 401 | DF-010-E020 |
| DS-103 | Backend | [`currentUserIdOrNull` SecurityUtils.kt:12-13](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityUtils.kt#L12-L13) | `currentUserIdOrNull` | 12-13 | Guests resolve to null | DF-010-E020 |
| DS-103 | Backend | [`VendorStoreSelection` VendorStoreSelection.kt:29-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/VendorStoreSelection.kt#L29-L60) | `VendorStoreSelection` | 30-60 | Acting store: requested and owned, else best ranked; inactive stores ranked last, not refused | DF-010-E017, DF-010-E020 |
| DS-103 | Backend | [`storeOwnedBy` ProviderOwnershipOperations.kt:76-94](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderOwnershipOperations.kt#L76-L94) | `storeOwnedBy` | 76-94 | Owned rows; no status filter | DF-010-E017, DF-010-E020 |
| DS-103 | Backend | [`handleUnauthorized` GlobalExceptionHandler.kt:292-305](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L292-L305) | `handleUnauthorized` | 292-305 | 401 *Access denied* | DF-010-E020 |
| DS-103 | Flutter | [`onError` auth_interceptor.dart:50-108](../../local/source/mobile-codex-release-feedback-20261025/lib/application/network/auth_interceptor.dart#L50-L108) | `onError` | 50-108 | A 401 triggers a session refresh and one retry | DF-010-E020 |
| DS-103 | Backend | [`CaptainStatus` DeliveryFlowEntities.kt:30-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L30-L34) | `CaptainStatus` | 30-34 | PENDING_ACTIVATION, ACTIVE, DISABLED; no suspended value | DF-010-E008 |
| DS-103 | Backend | [`CaptainAvailability` DeliveryFlowEntities.kt:73-78](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L73-L78) | `CaptainAvailability` | 73-78 | AVAILABLE, BUSY, OFFLINE, WAITING_SHARED | DF-010-E008 |
| DS-103 | Backend | [`VendorCaptain` DeliveryFlowEntities.kt:238-316](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L238-L316) | `VendorCaptain` | 238-316 | Membership row per store; no expiry field | DF-010-E008, DF-010-E013 |
| DS-103 | Backend | [`VendorCaptainRepository` DeliveryFlowRepositories.kt:55-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/repo/DeliveryFlowRepositories.kt#L55-L91) | `VendorCaptainRepository` | 55-91 | Lookups by store and phone, code, user and phone | DF-010-E008 |
| DS-103 | DB | [`vendor_captains` V96__delivery_flow_enhancement.sql:76-92](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L76-L92) | `vendor_captains` | 76-92 | Table; unique store and phone; index on store only | DF-010-E008 |
| DS-104 | Flutter | [`VendorAddCaptainScreen` vendor_add_captain_screen.dart:21-24](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L21-L24) | `VendorAddCaptainScreen` | 21-24 | Declared fields and endpoint | DF-010-E009 |
| DS-104 | Flutter | [`_selectedVehicleType` vendor_add_captain_screen.dart:37-42](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L37-L42) | `_selectedVehicleType` | 37-42 | +962 default; no vehicle default (comment on a BIKE fallback is stale) | DF-010-E009 |
| DS-104 | Flutter | [`_isPhoneValid` vendor_add_captain_screen.dart:65-68](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L65-L68) | `_isPhoneValid` | 65-68 | Only +962 Jordanian mobiles | DF-010-E009 |
| DS-104 | Flutter | [`_canSend` vendor_add_captain_screen.dart:82-86](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L82-L86) | `_canSend` | 82-86 | Button gate; vehicle message | DF-010-E009 |
| DS-104 | Flutter | [`CountryCodePicker` vendor_add_captain_screen.dart:272-277](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L272-L277) | `CountryCodePicker` | 272-277 | Picker preset to Jordan | DF-010-E009 |
| DS-104 | Flutter | [`kCaptainRegistrationVehicleTypes` vendor_add_captain_screen.dart:319-337](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L319-L337) | `kCaptainRegistrationVehicleTypes` | 319-337 | Vehicle chips | DF-010-E009 |
| DS-104 | Flutter | [`isValidJordanMobileDigits` captain_invite_validators.dart:15-27](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/captain_invite_validators.dart#L15-L27) | `isValidJordanMobileDigits` | 15-27 | Name pattern; 7 plus eight digits | DF-010-E009 |
| DS-104 | Flutter | [`kCaptainRegistrationVehicleTypes` captain_vehicle_type.dart:15-19](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/captain_vehicle_type.dart#L15-L19) | `kCaptainRegistrationVehicleTypes` | 15-19 | Scooter, Car, Van | DF-010-E009 |
| DS-105 | Flutter | [`_sendInvitation` vendor_add_captain_screen.dart:88-126](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L88-L126) | `_sendInvitation` | 88-126 | POST; ACTIVE answer returns with *back on your team*; conflicts; errors | DF-010-E009, DF-010-E014 |
| DS-105 | Flutter | [`_goToInviteSent` vendor_add_captain_screen.dart:128-134](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L128-L134) | `_goToInviteSent` | 128-134 | Replaces the form with UI-084 | DF-010-E009 |
| DS-105 | Flutter | [`_showConflictDialog` vendor_add_captain_screen.dart:140-189](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L140-L189) | `_showConflictDialog` | 140-189 | Pending: Resend; active: View team | DF-010-E009 |
| DS-105 | Flutter | [`captainInviteConflict` captain_invite_conflict.dart:28-41](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/captain_invite_conflict.dart#L28-L41) | `captainInviteConflict` | 28-41 | Only the two captain codes open the dialog | DF-010-E009 |
| DS-105 | Backend | [`inviteCaptain` OrderDeliveryFlowControllers.kt:384-395](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L384-L395) | `inviteCaptain` | 384-395 | Invite handler; message *Invitation sent* in every branch | DF-010-E010 |
| DS-105 | Backend | [`inviteCaptain` VendorDeliveryService.kt:191-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L191-L249) | `inviteCaptain` | 191-249 | Branches; new row with code; SMS after commit | DF-010-E010 |
| DS-105 | Backend | [`validatedJordanMobile` VendorDeliveryService.kt:472-495](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L472-L495) | `validatedJordanMobile` | 472-495 | Name and +9627 number validation | DF-010-E010 |
| DS-105 | Backend | [`persistCaptain` VendorDeliveryService.kt:404-415](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L404-L415) | `persistCaptain` | 404-415 | Unique-key violation becomes a 409 conflict | DF-010-E010 |
| DS-105 | Backend | [`InviteCaptainRequest` DeliveryFlowDtos.kt:225-240](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/DeliveryFlowDtos.kt#L225-L240) | `InviteCaptainRequest` | 225-240 | Vehicle nullable with no default | DF-010-E010 |
| DS-105 | Backend | [`resolveForInvite` CaptainVehicleTypeRules.kt:37-40](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/CaptainVehicleTypeRules.kt#L37-L40) | `resolveForInvite` | 37-40 | A fresh choice is required for a new captain | DF-010-E010 |
| DS-105 | Backend | [`CaptainAlreadyOnTeamException` CaptainInviteExceptions.kt:19-29](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/exception/CaptainInviteExceptions.kt#L19-L29) | `CaptainAlreadyOnTeamException` | 19-29 | Conflict carrying the existing captain | DF-010-E010 |
| DS-105 | Backend | [`handleAlreadyOnTeam` CaptainInviteExceptions.kt:82-94](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/exception/CaptainInviteExceptions.kt#L82-L94) | `handleAlreadyOnTeam` | 82-94 | 409 with the code and the captain | DF-010-E010 |
| DS-105 | DB | [`ux_vendor_captains_provider_phone` V96__delivery_flow_enhancement.sql:90](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L90) | `ux_vendor_captains_provider_phone` | 90 | One row per store and phone | DF-010-E010 |
| DS-105 | Backend | [`activatedCaptainProfile` VendorDeliveryService.kt:251-264](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L251-L264) | `activatedCaptainProfile` | 251-264 | Activated profile on any team, any status | DF-010-E014 |
| DS-105 | Backend | [`addKnownCaptainToTeam` VendorDeliveryService.kt:272-324](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L272-L324) | `addKnownCaptainToTeam` | 272-324 | New ACTIVE row, profile and availability copied, no code | DF-010-E014 |
| DS-103, DS-105 | Backend | [`openMembershipFromProfile` VendorDeliveryService.kt:326-349](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L326-L349) | `openMembershipFromProfile` | 326-349 | Pending row opened as ACTIVE | DF-010-E014 |
| DS-105 | Backend | [`announceTeamMembership` VendorDeliveryService.kt:351-357](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L351-L357) | `announceTeamMembership` | 351-357 | *Added* SMS in English | DF-010-E014 |
| DS-105 | Backend | [`reinviteRemovedCaptain` VendorDeliveryService.kt:359-402](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L359-L402) | `reinviteRemovedCaptain` | 359-402 | Any DISABLED row revived; activated rows reopen as ACTIVE | DF-010-E014 |
| DS-105, DS-106 | Flutter | [`CaptainInviteSentScreen` captain_invite_sent_screen.dart:9-82](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/captain_invite_sent_screen.dart#L9-L82) | `CaptainInviteSentScreen` | 9-82 | UI-084 content; *Done* pops | DF-010-E011 |
| DS-105 | Flutter | [`df_invitation_sms_note` en.json:672-675](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L672-L675) | `df_invitation_sms_note` | 672-675 | Confirmation copy (Arabic at the same lines of ar.json) | DF-010-E011 |
| DS-105 | External | [`sendInviteSmsAfterCommit` VendorDeliveryService.kt:497-512](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L497-L512) | `sendInviteSmsAfterCommit` | 497-512 | SMS queued after commit | DF-010-E012 |
| DS-105 | External | [`dispatch` CaptainInviteSmsDispatcher.kt:9-32](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainInviteSmsDispatcher.kt#L9-L32) | `dispatch` | 9-32 | Asynchronous; failure only logged, with the full number | DF-010-E012 |
| DS-105 | External | [`sendSms` UnifiedSmsService.kt:20-27](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UnifiedSmsService.kt#L20-L27) | `sendSms` | 20-27 | Returns false when SMS is not configured | DF-010-E012 |
| DS-105 | Backend | [`newInviteToken` VendorDeliveryService.kt:470](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L470) | `newInviteToken` | 470 | 32 hexadecimal characters from a random UUID | DF-010-E013 |
| DS-105 | Backend | [`activationLink` VendorDeliveryService.kt:514-520](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L514-L520) | `activationLink` | 514-520 | Configured public base URL plus `/activate/` and the code | DF-010-E013 |
| DS-103 | Backend | [`resendInvite` VendorDeliveryService.kt:417-449](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L417-L449) | `resendInvite` | 417-449 | Pending only; same code reused; reminder SMS | DF-010-E013, DF-010-E014 |
| DS-103 | Backend | [`removeCaptain` VendorDeliveryService.kt:451-464](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L451-L464) | `removeCaptain` | 451-464 | DISABLED, OFFLINE, code cleared; the code calls the link a credential that works for whoever holds it; no order check | DF-010-E013, DF-010-E015 |
| DS-105 | Backend | [`inviteToken` DeliveryFlowEntities.kt:268-277](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L268-L277) | `inviteToken` | 268-277 | Code and invitation time; no expiry | DF-010-E013 |
| DS-105 | DB | [`invite_token` V96__delivery_flow_enhancement.sql:84](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L84) | `invite_token` | 84 | Column without index or expiry | DF-010-E013 |
| DS-105 | Backend | [`inviteLink` CaptainActivationService.kt:66-90](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L66-L90) | `inviteLink` | 66-90 | Landing status; store and captain names for a valid code | DF-010-E013 |
| DS-105 | Backend | [`loadByToken` CaptainActivationService.kt:463-470](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L463-L470) | `loadByToken` | 463-470 | Refusal says *invalid or has expired*; no time check | DF-010-E013 |
| DS-105 | Backend | [`activate` CaptainActivationService.kt:208-270](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L208-L270) | `activate` | 208-270 | ACTIVE, code cleared (single use), name replaced, documents optional | DF-010-E013, DF-010-E019 |
| DS-105 | Backend | [`PublicCaptainActivationController` CaptainControllers.kt:55-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L55-L80) | `PublicCaptainActivationController` | 55-80 | Code-scoped public wizard endpoints | DF-010-E013 |
| DS-105 | Backend | [`inviteLandingPage` CaptainInviteLandingController.kt:34-48](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainInviteLandingController.kt#L34-L48) | `inviteLandingPage` | 34-48 | Public landing page for the SMS link | DF-010-E013 |
| DS-105 | Backend | [`requestMatchers` SecurityConfig.kt:174-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L174-L184) | `requestMatchers` | 174-184 | Activation and landing paths are public | DF-010-E013 |
| DS-103 | Backend | [`activeMemberships` CaptainOrderService.kt:955-979](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L955-L979) | `activeMemberships` | 955-979 | Captain endpoints use ACTIVE memberships; none gives 401 | DF-010-E015 |
| DS-103 | Backend | [`orders` CaptainOrderService.kt:170-193](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L170-L193) | `orders` | 170-193 | The removed store's orders leave the captain's lists | DF-010-E015 |
| DS-103 | Backend | [`assignedCaptainFor` OrderDeliveryFlowService.kt:500-519](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L500-L519) | `assignedCaptainFor` | 500-519 | Order still shows the removed captain | DF-010-E015 |
| DS-103 | Backend | [`reassignCaptain` OrderDeliveryFlowService.kt:262-341](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L262-L341) | `reassignCaptain` | 262-341 | Recovery through reassignment (DF-018) | DF-010-E015 |
| DS-103 | Backend | [`CaptainOrderDto` CaptainDtos.kt:160-198](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/CaptainDtos.kt#L160-L198) | `CaptainOrderDto` | 160-198 | Captains receive customer name, phone, address and package code | DF-010-E015 |
| DS-103 | Backend | [`releaseIfNothingOnBoard` OrderDeliveryFlowService.kt:586-610](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L586-L610) | `releaseIfNothingOnBoard` | 586-610 | Declares availability per person; writes all memberships | DF-010-E016 |
| DS-103 | Backend | [`hasLiveAssignment` CaptainWaitingWindowService.kt:96-128](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainWaitingWindowService.kt#L96-L128) | `hasLiveAssignment` | 96-128 | Counts the given row's assignments only | DF-010-E016 |
| DS-103 | Backend | [`updateAvailability` CaptainOrderService.kt:140-164](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L140-L164) | `updateAvailability` | 140-164 | Captain's toggle writes all memberships | DF-010-E016 |
| — | Backend | [`suspend` DeliveryAdminCaptainService.kt:125-140](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryAdminCaptainService.kt#L125-L140) | `suspend` | 125-140 | Refuses with live trips; sets DISABLED | DF-010-E006 |
| — | Backend | [`reactivate` DeliveryAdminCaptainService.kt:142-151](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryAdminCaptainService.kt#L142-L151) | `reactivate` | 142-151 | Only a suspended captain can be reactivated | DF-010-E006 |
| — | Backend | [`suspendCaptain` DeliveryAdminController.kt:221-229](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/api/DeliveryAdminController.kt#L221-L229) | `suspendCaptain` | 221-229 | Suspension per membership row | DF-010-E006 |
| — | DB | [`captain_admin_actions` V99__delivery_admin_actions.sql:33-48](../../local/source/3lababee-new/src/main/resources/db/migration/V99__delivery_admin_actions.sql#L33-L48) | `captain_admin_actions` | 33-48 | Audit of admin captain actions | DF-010-E006 |
| — | DB | [`dispatch_delivery_invitations` V113__dispatch_delivery_invitations.sql:29-52](../../local/source/3lababee-new/src/main/resources/db/migration/V113__dispatch_delivery_invitations.sql#L29-L52) | `dispatch_delivery_invitations` | 29-52 | Precedent: invitations with expiry, decline, SMS outcome and reminder count | DF-010-E013 |
| All | CMS | Searched `src` and `docs` for captain, vendor-settings, admin/delivery, delivery/captains, vendorCaptain, vendor_captains, delivery team, shared delivery, matching window, suspend and reactivate: no page calls the admin delivery captain or settings endpoints. Only hit: a *Captain share ratio* app setting. Cited as SYS-F004 | — | — | Search re-run | DF-010-E018 |
| — | Flutter | [`_kDocuments` captain_activation_screen.dart:75-94](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L75-L94) | `_kDocuments` | 75-94 | Three required documents (DF-011 context) | DF-010-E019 |
| — | Flutter | [`_startResendCountdown` captain_activation_screen.dart:310-335](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L310-L335) | `_startResendCountdown` | 310-335 | 45-second timer; cosmetic restart | DF-010-E019 |
| — | Backend | [`validatePassword` CaptainActivationService.kt:519-538](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L519-L538) | `validatePassword` | 519-538 | Server password rules; phone masking | DF-010-E019 |
| All | Device | Not applicable: no locker or device involvement | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Number already pending on this team | DS-105 | Duplicate | Source-derived | Refusal with a useful next step | 409 `CAPTAIN_INVITE_PENDING` carrying the captain; dialog *Invitation already sent* with *Resend Invitation*; the reminder reuses the same link and opens UI-084 | Partially Collected | DF-010-E009, DF-010-E010 | DF-010-F006 |
| NS-2 Number already active on this team | DS-105 | Duplicate | Source-derived | Refusal with a useful next step | 409 `CAPTAIN_ALREADY_ACTIVE`; dialog *Already on your team*; *View team* returns to the list | Partially Collected | DF-010-E009, DF-010-E010 | — |
| NS-3 Two sends for the same number at once | DS-105 | Concurrency | Source-derived | One entry | The busy flag blocks repeat taps. From two devices, the unique key refuses the second insert with a generic 409 message, not the dialog. Commit-time behaviour not traced | Partially Collected | DF-010-E009, DF-010-E010 | — |
| NS-4 Re-inviting a removed captain who never activated | DS-105 | State | Source-derived | A fresh invitation | Row revived as PENDING_ACTIVATION with a new code and SMS; UI-084 | Partially Collected | DF-010-E014 | — |
| NS-5 Re-inviting a removed captain who had activated, or one suspended by an administrator | DS-105 | Permission | Source-derived | Removal undone only with the captain's agreement; suspension lifted only by operations | Reopened as ACTIVE without invitation; *back on your delivery team*; an administrator suspension is reversed | Partially Collected | DF-010-E006, DF-010-E014 | DF-010-F002 |
| NS-6 Number of a captain activated on another store's team | DS-105 | Permission | Source-derived | Invitation the captain can accept or decline | Added as ACTIVE at once; *added* SMS; availability visible to the store | Partially Collected | DF-010-E014 | DF-010-F001 |
| NS-7 Number pending with another store | DS-105 | State | Source-derived | Separate invitations | A separate PENDING row and link for this store; each link stays valid until used or removed | Partially Collected | DF-010-E010, DF-010-E013 | DF-010-F006 |
| NS-8 Number of an existing customer or vendor account, not a captain | DS-105 | Account linking | Source-derived | Policy defined (Q-011) | The invitation does not check accounts. At activation DF-011 links an account with a password after that password is confirmed, sets the wizard password on a social-only account, or adopts a dormant one | Partially Collected | DF-010-E013, DF-010-E019 | — (DF-011) |
| NS-9 The vendor's own number | DS-105 | Validation | Source-derived | Not defined | Nothing prevents it; the vendor can become a captain of their own store | Partially Collected | DF-010-E010 | — |
| NS-10 Name with digits, or a non-Jordanian number | DS-104, DS-105 | Validation | Source-derived | Clear message, no request | Inline messages and a disabled button; the server also refuses with 400 | Partially Collected | DF-010-E009, DF-010-E010 | — |
| NS-11 Expired invitation | DS-105 | State | Source-derived | Refused as expired | No expiry exists; the link works until activation or removal | Partially Collected | DF-010-E013 | DF-010-F006 |
| NS-12 Removed captain opens the old link | DS-103 | Revocation | Source-derived | Refused | Code cleared on removal; the landing page shows an invalid link and the wizard endpoints refuse it | Partially Collected | DF-010-E013 | — |
| NS-13 Another store's captain ID on resend or remove | DS-103 | Permission | Source-derived | Refused with 403 | Refused and nothing changed, but with 401 *This captain belongs to another vendor*; the app refreshes its session and retries once. An unknown ID gives 400 | Partially Collected | DF-010-E020 | — |
| NS-14 No network or timeout on load, save or invite | DS-101 to DS-105 | Offline | Source-derived | Message and retry | Load shows *Retry*; save and invite show a message and re-enable the button. Not observed: the app requires sign-in first | Partially Collected | DF-010-E003, DF-010-E007, DF-010-E009 | — |
| NS-15 Timeout after the server committed an invitation | DS-105 | Recovery | Source-derived | No duplicate; clear state | The vendor sees an error; a retry gets the pending dialog with *Resend*. The first SMS was already queued | Partially Collected | DF-010-E009, DF-010-E010, DF-010-E012 | — |
| NS-16 SMS not configured or gateway failure | DS-105, DS-106 | Notification | Source-derived | The vendor learns the SMS was not sent | UI-084 and *Invitation sent* are shown; the failure is only logged | Partially Collected | DF-010-E011, DF-010-E012 | DF-010-F004 |
| NS-17 Store under review, rejected or deactivated | DS-105 | Permission | Source-derived | Refused | The app hides vendor view; the server sends the invitation anyway | Partially Collected | DF-010-E017 | DF-010-F005 |
| NS-18 Repeated *Resend Invitation* | DS-103 | Abuse | Source-derived | Limited | No cooldown or limit; one SMS per tap | Partially Collected | DF-010-E007, DF-010-E013, DF-010-E017 | DF-010-F005 |
| NS-19 Removing a captain who carries orders | DS-103 | State transition | Source-derived | Refused until reassigned, or handed over | Removed; the orders leave the captain's app; vendor and customer still see the captain | Partially Collected | DF-010-E015 | DF-010-F003 |
| NS-20 Captain on two teams, assigned by both | DS-103 | Concurrency | Source-derived | The second store sees the captain busy | The second store sees *online* and can assign | Partially Collected | DF-010-E016 | DF-010-F007 |
| NS-21 Window above 60 minutes set by an administrator | DS-102 | Validation | Source-derived | One limit everywhere | The value appears in the list; every save from the app then fails with 400 | Partially Collected | DF-010-E003, DF-010-E004, DF-010-E006 | — |
| NS-22 Arabic layout, large text and TalkBack on UI-080 to UI-085 | All | Accessibility | Unverified | Readable, mirrored, operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-010-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart:52-89`; `lib/presentation/screens/vendor_flow/vendor_home/vendor_home_screen.dart:60-86`; `lib/presentation/screens/vendor_flow/vendor_home/widget/vendor_bottom_nav_bar.dart:43-68`; `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_menu_screen.dart:9-67`; `lib/application/app_router.dart:1360-1403`; `lib/common/constants/routes.dart:126-135` | 2026-12-24 | Yes | DS-100, DS-101, DS-103, UI-060, UI-080, DR-034, DR-083, CF-011 |
| DF-010-E002 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart:52-66`; `lib/presentation/screens/vendor_flow/vendor_dashboard/widget/ongoing_orders_grid.dart:58-154`; `lib/presentation/screens/vendor_flow/vendor_dashboard/widget/completed_orders_list.dart:43-149` | 2026-12-24 | Yes | DS-100, UI-060, DR-034, CF-011 |
| DF-010-E003 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_settings_screen.dart:13-226`; `assets/translations/en.json:649-651, 659, 678, 689-690, 773, 781-783`; `assets/translations/ar.json` (same keys and lines) | 2026-12-24 | Yes | DS-101, DS-102, UI-081, DR-084, DR-162, AC-1, Q-023 |
| DF-010-E004 | Source citation | API, Backend, DB | mobile: `lib/data/api_services/alababee_api.dart:544-550`; backend: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:273-295`; `main/order/deliveryflow/service/VendorDeliveryService.kt:67-95`; `main/order/deliveryflow/dto/DeliveryFlowDtos.kt:175-180`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:183-236`; `main/order/deliveryflow/repo/DeliveryFlowRepositories.kt:48-53`; resources: `db/migration/V96__delivery_flow_enhancement.sql:62-71` | 2026-12-24 | Yes | DS-101, DS-102, DR-084, DR-162, AC-1 |
| DF-010-E005 | Source citation | Backend | backend: `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:54-64, 114-171`; `main/order/deliveryflow/jobs/SharedDeliveryMatchingJob.kt:31-50, 89-111`; `main/order/deliveryflow/service/CaptainWaitingWindowService.kt:36-135` | 2026-12-24 | Yes | DS-101, DS-102, DR-084, DR-085, DR-162, Q-012, CF-016 |
| DF-010-E006 | Source citation | Backend, DB | backend: `main/order/deliveryflow/admin/api/DeliveryAdminController.kt:72-73, 191-292`; `main/order/deliveryflow/admin/service/DeliveryAdminCaptainService.kt:125-198`; `main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt:61-75`; `main/order/deliveryflow/admin/dto/DeliveryAdminDtos.kt:431-440`; resources: `db/migration/V99__delivery_admin_actions.sql:33-48` | 2026-12-24 | Yes | DS-102, DR-162, DR-163, DF-010-F002, DF-010-F003, DF-010-R03, SYS-F004 |
| DF-010-E007 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart:16-563`; `lib/presentation/screens/vendor_flow/vendor_delivery/captain_live_refresh.dart:7-112`; `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_common.dart:38, 120-190, 295`; `lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart:100-112, 465`; `assets/translations/en.json:564, 575, 590, 696-703, 736-738, 761-766, 858`; `assets/translations/ar.json` (same keys and lines) | 2026-12-24 | Yes | DS-103, DS-104, DS-106, UI-082, UI-084, UI-085, DR-085, DR-163, AC-3, CF-016, DF-010-F004, DF-010-F007 |
| DF-010-E008 | Source citation | API, Backend, DB | mobile: `lib/data/api_services/alababee_api.dart:590-604`; `lib/data/models/responses/delivery_flow/delivery_flow_responses.dart:358-404`; backend: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:373-413`; `main/order/deliveryflow/service/VendorDeliveryService.kt:182-189, 548-557`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:30-34, 73-78, 238-316`; `main/order/deliveryflow/repo/DeliveryFlowRepositories.kt:55-91`; resources: `db/migration/V96__delivery_flow_enhancement.sql:76-92`; `db/migration/V97__captain_execution_phase2.sql:8-11` | 2026-12-24 | Yes | DS-103, DS-106, DR-085, DR-163, AC-3, DF-010-F001, DF-010-F002 |
| DF-010-E009 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart:21-351`; `lib/utils/captain_invite_validators.dart:15-27`; `lib/utils/captain_vehicle_type.dart:15-52`; `lib/utils/captain_invite_conflict.dart:5-41`; `assets/translations/en.json:593-601, 670-671, 692, 780, 853, 857`; `assets/translations/ar.json` (same keys and lines) | 2026-12-24 | Yes | DS-104, DS-105, UI-083, DR-086, AC-2, CF-014 |
| DF-010-E010 | Source citation | Backend, DB | backend: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:384-406`; `main/order/deliveryflow/service/VendorDeliveryService.kt:191-249, 404-449, 472-495`; `main/order/deliveryflow/dto/DeliveryFlowDtos.kt:225-240`; `main/order/deliveryflow/domain/CaptainVehicleTypeRules.kt:37-40`; `main/order/deliveryflow/exception/CaptainInviteExceptions.kt:19-102`; resources: `db/migration/V96__delivery_flow_enhancement.sql:90` | 2026-12-24 | Yes | DS-103, DS-105, DR-086, AC-2, DF-010-F001, DF-010-F005 |
| DF-010-E011 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/captain_invite_sent_screen.dart:9-82`; `assets/translations/en.json:672-675`; `assets/translations/ar.json:672-675` | 2026-12-24 | Yes | DS-105, DS-106, UI-084, DR-086, AC-2, DF-010-F004 |
| DF-010-E012 | Source citation | External | backend: `main/order/deliveryflow/service/VendorDeliveryService.kt:497-520`; `main/order/deliveryflow/service/CaptainInviteSmsDispatcher.kt:9-32`; `main/auth/service/UnifiedSmsService.kt:20-27`. SMS configuration not read | 2026-12-24 | Yes | DS-105, DR-086, DF-010-F004, DF-010-F005 |
| DF-010-E013 | Source citation | Backend, DB | backend: `main/order/deliveryflow/service/VendorDeliveryService.kt:232-247, 417-470, 514-520`; `main/order/deliveryflow/service/CaptainActivationService.kt:66-100, 208-270, 463-470`; `main/order/deliveryflow/api/CaptainControllers.kt:55-80`; `main/order/deliveryflow/api/CaptainInviteLandingController.kt:34-48`; `main/config/SecurityConfig.kt:174-184`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:268-277`; `main/order/deliveryflow/repo/DeliveryFlowRepositories.kt:60`; resources: `db/migration/V96__delivery_flow_enhancement.sql:84`; `db/migration/V113__dispatch_delivery_invitations.sql:29-52`; `db/migration/V122__dispatch_invitation_invite_token.sql:23-25` | 2026-12-24 | Yes | DS-103, DS-105, DR-086, DR-163, DF-010-F006 |
| DF-010-E014 | Source citation | Backend, Flutter | backend: `main/order/deliveryflow/service/VendorDeliveryService.kt:251-402, 417-449`; mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart:105-115` | 2026-12-24 | Yes | DS-103, DS-105, DR-086, DR-163, DF-010-F001, DF-010-F002 |
| DF-010-E015 | Source citation | Backend, Flutter | backend: `main/order/deliveryflow/service/VendorDeliveryService.kt:451-464`; `main/order/deliveryflow/service/CaptainOrderService.kt:170-193, 955-979`; `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:262-341, 500-519`; `main/order/deliveryflow/dto/CaptainDtos.kt:160-198`; mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart:116-164`; `assets/translations/en.json:761-763` | 2026-12-24 | Yes | DS-103, DF-010-F002, DF-010-F003, Q-007 |
| DF-010-E016 | Source citation | Backend | backend: `main/order/deliveryflow/service/OrderDeliveryFlowService.kt:114-171, 586-610`; `main/order/deliveryflow/service/CaptainWaitingWindowService.kt:96-128`; `main/order/deliveryflow/service/VendorDeliveryService.kt:272-285`; `main/order/deliveryflow/service/CaptainOrderService.kt:140-164` | 2026-12-24 | Yes | DS-103, DR-085, DF-010-F007, CF-016 |
| DF-010-E017 | Source citation and search | Backend | backend: `main/order/deliveryflow/service/VendorDeliveryService.kt:522-529`; `main/shops/repo/provider/ProviderOwnershipOperations.kt:76-94`; `main/shops/domain/provider/VendorStoreSelection.kt:30-60`. Search of `main/order/deliveryflow` for rate limiting: none (limiters exist only in the auth packages). Vendor-view gate cited from DF-029-E012 | 2026-12-24 | Yes | DS-105, DF-010-F005 |
| DF-010-E018 | Search | CMS | cms: `src` and `docs` searched for captain, vendor-settings, admin/delivery, delivery/captains, vendorCaptain, vendor_captains, delivery team, deliveryTeam, shared delivery, sharedDelivery, matching window, suspend, reactivate. Hits: `src/app/dashboard/settings/app-configs/page.tsx:335-345` (*Captain share ratio*), `src/core/entities/app-config.ts:57`, `src/infrastructure/services/delivery-ratings.service.ts:23`; suspend hits concern subscriptions and lockers only | 2026-12-24 | Yes | DS-102, DF-010-R03, SYS-F004 |
| DF-010-E019 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/captain_flow/captain_activation_screen.dart:38, 75-98, 310-335, 390-401, 466-468, 775-946`; backend: `main/order/deliveryflow/service/CaptainActivationService.kt:92-100, 208-270, 319-361, 519-538`; `main/order/deliveryflow/dto/CaptainDtos.kt:72-76, 113-119` | 2026-12-24 | Yes | UI-087, UI-088, UI-089, UI-092, UI-093, DR-086, DR-091, DR-093, DR-163, DR-165, DR-166 |
| DF-010-E020 | Source citation | Backend, Flutter | backend: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:43-44, 266-271`; `main/config/SecurityUtils.kt:12-13`; `main/config/SecurityConfig.kt:228-231`; `main/order/deliveryflow/service/VendorDeliveryService.kt:522-546`; `main/globalExceptions/GlobalExceptionHandler.kt:292-305`; mobile: `lib/application/network/auth_interceptor.dart:50-108` | 2026-12-24 | Yes | DS-103, DS-104, DS-105, DS-106 (roster scoping; SYS-F013 not applicable; SYS-F012 note) |

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-012 | DS-101, DS-102 (who may enable shared delivery; destination after saving); DR-083, DR-084, DR-162 (radius and window: defaults or limits); DS-103, DR-085 (status meanings and assignability); DS-105 (who may invite and remove captains) | DS-101, DS-102, DS-103, DS-105, UI-081, DR-083, DR-084, DR-085 and DR-162 stay *Notes only* until it is decided. DS-104, DS-106 and UI-085 do not depend on it. The DF-010 context is proposed for merging into the record whose main context is DF-009. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-012) | Drafted |
| Q-007 | DS-103 (removal of a captain who carries orders; the authorized actor for unassigning) | Contributes to the *Notes only* on DS-103. The order state machine itself is answered in DF-007, DF-008 and DF-009. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-007) | Drafted |
| Q-023 | UI-081 (*Delivery Setting* against *Delivery Settings*); UI-082 (status word case); UI-084 (gendered SMS note); invitation SMS language | Does not block any DF-010 decision on its own; informs DF-010-R05. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-023) | Drafted |
| CF-011 | DS-100, UI-060 (fourth *Deliveries* tab against three tabs; counter names); DR-034 | DS-100, UI-060 and DR-034 stay *Notes only* until it is decided. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-011) | Drafted |
| CF-014 | UI-083, UI-084 (+962 against +971 sample numbers in the captain invitation) | UI-083 stays *Notes only*. UI-084 is proposed for approval because the conflict concerns only its sample number. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-014) | Drafted |
| CF-016 | UI-082 (*online / Busy / Offline / waiting for shared order*) against the assign list (*Available / Busy / Offline*, UI-078); DR-085 | UI-082 and DR-085 stay *Notes only* until it is decided. UI-085 is not affected. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-016) | Drafted |

## 12. Findings

### DF-010-F001 · A vendor can add an already activated captain to the team as Active, without the captain's acceptance

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-010 · DS-105, DS-106, DS-103 (Resend) · UI-083, UI-084, UI-085 · DR-086, DR-163 |
| Affected actor | Captains who completed activation on any team; vendors; customers whose orders such a captain receives |
| Preconditions | The vendor knows the mobile number of a person who completed the captain wizard on any store's team. Any account with a store record. |
| Reproduction steps | Not reproducible at runtime: no backend or test accounts. Source-derived path: vendor B enters the number of vendor A's activated captain on Add Captain and sends. The server finds an activated profile for the number and creates an ACTIVE membership for vendor B. It copies the profile's vehicle, plate, photo, documents, account link and live availability, and sends the captain *You've been added to {store}'s delivery team on 3lababee. Open the app and go online to receive their orders.* The app returns to the team with *{name} is back on your delivery team.* The same happens when vendor B presses *Resend Invitation* on a pending entry after the captain has activated elsewhere. |
| Expected behaviour | Designed: an invited captain is listed as *Pending Activation* until completion (DR-163, UI-085), and the confirmation describes an SMS link to get started (DR-086, UI-084). Implemented (declared in the code) elsewhere in the product: dispatch courier invitations wait for the courier to accept or decline, and expire ([`dispatch_delivery_invitations` V113__dispatch_delivery_invitations.sql:29-52](../../local/source/3lababee-new/src/main/resources/db/migration/V113__dispatch_delivery_invitations.sql#L29-L52)). Proposed (security baseline): a work relationship with a store, and the store's view of a person's live availability, start only with that person's consent. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `inviteCaptain` looks for an activated profile before creating an invitation ([`inviteCaptain` VendorDeliveryService.kt:191-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L191-L249)). The lookup matches any row for the number with an activation time and a user, on every store's team and in any status ([`activatedCaptainProfile` VendorDeliveryService.kt:251-264](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L251-L264)). The new row is saved as ACTIVE with the profile's availability and no invitation code, and announced by SMS ([`addKnownCaptainToTeam` VendorDeliveryService.kt:272-324](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L272-L324), [`announceTeamMembership` VendorDeliveryService.kt:351-357](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L351-L357)). Resend does the same ([`resendInvite` VendorDeliveryService.kt:417-449](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L417-L449)). The roster then shows the captain's availability every 10 seconds (DF-010-E007), and the store can assign orders that carry customer names, phones and addresses ([`CaptainOrderDto` CaptainDtos.kt:160-198](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/CaptainDtos.kt#L160-L198)). No captain endpoint declines or leaves a team (search of the captain controllers). The code comment states the motive: activated couriers sent back through the wizard always dead-ended. |
| Evidence IDs | DF-010-E014, DF-010-E010, DF-010-E008, DF-010-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A fix for a real defect (registered couriers sent back through the wizard) made team membership follow the person and dropped the acceptance step. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A captain can start receiving orders and SMS from a store they never agreed to work for, with no way to leave. Customers of that store may get a courier who did not accept the work; delay or refusal is possible (not measured). |
| Business impact | A captain's work presence and vehicle are disclosed to a store without consent, and any store record can learn whether a number belongs to an activated captain. Rated High: a personal-data defect (README 29.2). Reach: any store owner who knows a captain's number; frequency unknown. |
| Operational impact | Support cannot take a captain off an unwanted team: the captain has no leave action and operations have no CMS page (SYS-F004). |
| Recommendation type | Requires Product Decision |
| Recommended correction | Proposed: for an activated captain, create a pending membership and ask the captain to accept in the app or by SMS. On acceptance, copy the profile and open the membership without the wizard. Give captains a leave action. Show the vendor only *Pending* until the captain accepts. Policy under Q-011 and Q-012 (DF-010-R01). |
| Alternatives | Keep the short-circuit, but hide availability and block assignment until the captain confirms in the app. |
| Acceptance criteria | Inviting an activated captain's number creates a pending entry; the vendor sees no availability and cannot assign until the captain accepts; the captain can decline and later leave; no SMS says *added* before acceptance. |
| Retest requirements | Two fictional stores and one fictional captain on the non-production backend: invite from the second store, resend, accept, decline, leave. |
| Shared reference | None. DF-011 cites this finding for the activated-captain short-circuit. |
| Status | Draft |

### DF-010-F002 · A vendor's re-invitation reverses an administrator's suspension, and another store can add a suspended captain

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-010 · DS-105 · UI-083 · DR-086, DR-163 |
| Affected actor | Administrators; vendors; captains suspended by an administrator; customers |
| Preconditions | An administrator suspended an activated captain's membership through the admin API (no CMS page, SYS-F004). |
| Reproduction steps | Not reproducible at runtime. Source-derived path: the administrator suspends the membership row (DISABLED, OFFLINE, recorded as an admin action). (a) The same vendor enters the number on Add Captain: the server takes the DISABLED row as a removed captain, and because it holds an activated profile, reopens it as ACTIVE. (b) Another vendor enters the number: the profile lookup ignores status, and the courier is added as ACTIVE. (c) The courier's other ACTIVE memberships are untouched by the suspension. |
| Expected behaviour | Implemented (declared in the code): suspension *Stops a captain from receiving further assignments* and is recorded ([`suspend` DeliveryAdminCaptainService.kt:125-140](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryAdminCaptainService.kt#L125-L140)); only an administrator reactivates a suspended captain ([`reactivate` DeliveryAdminCaptainService.kt:142-151](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryAdminCaptainService.kt#L142-L151)). Proposed (security baseline): a sanction applied by operations is lifted only by operations. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: suspension and vendor removal both set DISABLED, and the status set has no suspended value ([`CaptainStatus` DeliveryFlowEntities.kt:30-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L30-L34)). `inviteCaptain` revives every DISABLED row and reopens activated ones as ACTIVE ([`reinviteRemovedCaptain` VendorDeliveryService.kt:359-402](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L359-L402)). `activatedCaptainProfile` has no status filter (lines 251-264). Suspension acts on one membership row ([`suspendCaptain` DeliveryAdminController.kt:221-229](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/api/DeliveryAdminController.kt#L221-L229)). The reversal leaves no admin action record. |
| Evidence IDs | DF-010-E006, DF-010-E014, DF-010-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | One status value carries two meanings, store removal and operator sanction, and suspension applies to one team row rather than to the person. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A courier suspended by operations can again receive orders that carry customers' names, phone numbers and addresses (DF-010-E015). |
| Business impact | Operator sanctions cannot be relied on. Rated High: a personal-data and safety exposure (README 29.2). Priority P2 because it needs a prior suspension and a vendor action; frequency unknown. |
| Operational impact | The audit trail shows a suspension that is no longer in effect; nothing records who lifted it. |
| Recommendation type | Correct |
| Recommended correction | Add a distinct suspended state, held per person (all memberships) and set only by operations. Refuse vendor invitations and re-additions for a suspended person with a clear message. Record any lifting as an admin action. |
| Alternatives | Keep DISABLED but add a `suspendedByAdmin` flag that `inviteCaptain`, `reinviteRemovedCaptain` and `activatedCaptainProfile` respect. |
| Acceptance criteria | After a suspension, no vendor can re-add or invite the person; the person's other memberships are suspended too; only an administrator reactivation restores them. |
| Retest requirements | Non-production backend: suspend, then re-invite from the same store and from another store; reactivate as administrator. |
| Shared reference | None |
| Status | Draft |

### DF-010-F003 · Removing a captain does not check or hand over the orders the captain is carrying

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-010 · DS-103 (Remove on UI-082) · DR-085 |
| Affected actor | Vendor; removed captain; customers whose orders the captain carries |
| Preconditions | The captain has ASSIGNED or PICKED_UP orders of this store. |
| Reproduction steps | Not reproducible at runtime. Source-derived path: the vendor removes the captain. The server sets DISABLED and OFFLINE and clears the link, without checking assignments. The captain's order lists and order detail use active memberships only, so the store's orders leave the captain's app; with no other active team, captain endpoints answer 401. The vendor's order view and customer tracking still name the removed captain. The vendor can change the captain through reassignment (DF-018). The captain receives no notice, and the captain's app session is not revoked. |
| Expected behaviour | No design covers removal. Implemented (declared in the code): administrator suspension refuses while the captain carries orders: *Reassign them before suspending.* ([`suspend` DeliveryAdminCaptainService.kt:125-140](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryAdminCaptainService.kt#L125-L140)). Q-007 asks for the authorized actor for each order change. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`removeCaptain` VendorDeliveryService.kt:451-464](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L451-L464) has no assignment check. [`activeMemberships` CaptainOrderService.kt:955-979](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L955-L979) filters ACTIVE. [`assignedCaptainFor` OrderDeliveryFlowService.kt:500-519](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L500-L519) applies no captain status filter. The dialog text says nothing about orders ([`_confirmRemove` vendor_delivery_team_screen.dart:116-164](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L116-L164)). |
| Evidence IDs | DF-010-E015, DF-010-E006 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Vendor removal was written as a membership change only; the trip guard exists on the admin path but not here. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | An order already in the captain's hands may stall: the captain can no longer open it to mark it delivered or failed, while tracking still names that captain. |
| Business impact | Failed or delayed deliveries and disputes. Cash-on-delivery handling for such orders was not traced. Rated Medium: a workaround exists (reassign), and no data is exposed; frequency unknown. |
| Operational impact | Support sees orders assigned to a removed captain and has no tool to act (SYS-F004). |
| Recommendation type | Correct |
| Recommended correction | Refuse removal while the captain has live assignments for this store, with the count and a path to reassign, as the admin path does. Notify the captain when removed. |
| Alternatives | Allow removal but keep the captain's access to orders already on board until they are finished. |
| Acceptance criteria | Removal with an assigned or picked-up order is refused with a clear message; removal after reassignment succeeds; the captain is notified. |
| Retest requirements | Non-production backend: remove with an assigned order, with a picked-up order, and after reassignment. |
| Shared reference | None. DF-018 covers the reassignment recovery. |
| Status | Draft |

### DF-010-F004 · "Invitation Sent!" appears before the SMS is attempted, and a failed or unconfigured SMS is only logged

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-010 · DS-105, DS-106, DS-103 (Resend) · UI-084, UI-085 · DR-086 |
| Affected actor | Vendor; invited captain |
| Preconditions | SMS not configured, gateway failing, or a number that cannot receive SMS |
| Reproduction steps | Not reproducible at runtime. Source-derived path: the server commits the invitation and answers success. The SMS is handed to an asynchronous dispatcher after commit, and the app opens *Invitation Sent!* on the HTTP success. If the SMS service returns false (for example, SMS not configured) or throws, the dispatcher logs a warning; nothing is stored or returned. The roster shows *Invitation sent*. *Resend Invitation* shows the *Invitation Sent!* snackbar under the same conditions. |
| Expected behaviour | Designed: the confirmation says the captain will receive an SMS with a link (DR-086, UI-084). Implemented (declared in the code): *An unsent SMS never fails the invite — the vendor can resend it* ([`dispatch` CaptainInviteSmsDispatcher.kt:9-32](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainInviteSmsDispatcher.kt#L9-L32)), though the vendor cannot know the SMS was unsent. Dispatch invitations elsewhere record the SMS time and failure reason (V113:46-48). Proposed (platform practice): the sender can see whether a notification was delivered or failed. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`sendInviteSmsAfterCommit` VendorDeliveryService.kt:497-512](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L497-L512); [`sendSms` UnifiedSmsService.kt:20-27](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UnifiedSmsService.kt#L20-L27) returns false when SMS is not configured; [`_goToInviteSent` vendor_add_captain_screen.dart:128-134](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_add_captain_screen.dart#L128-L134); [`_resendInvite` vendor_delivery_team_screen.dart:103-114](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_team_screen.dart#L103-L114). |
| Evidence IDs | DF-010-E011, DF-010-E012, DF-010-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The SMS was moved off the request thread to avoid client time-outs, and its outcome is no longer recorded anywhere the vendor or support can see. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The captain never receives the link while the vendor believes it was sent. The vendor waits on a Pending entry that cannot progress, and may resend into the same failure. |
| Business impact | Captain onboarding stalls without notice. Rated Medium: no money, access or data exposure, but every invitation is affected while SMS is unconfigured or failing. |
| Operational impact | Support cannot answer *the captain did not receive it* without server logs. |
| Recommendation type | Correct |
| Recommended correction | Record the SMS outcome on the membership (sent time, failure reason, reminder count) and show it on the pending card (*SMS not delivered — resend*). Word UI-084 as *We are sending an SMS* or confirm after the gateway accepts. |
| Alternatives | Send synchronously with a short timeout and return the result to the app. |
| Acceptance criteria | A failed SMS is visible on the pending card within one refresh; a sent one shows its time. |
| Retest requirements | Non-production backend with SMS disabled, then enabled: invite and resend. |
| Shared reference | None |
| Status | Draft |

### DF-010-F005 · Invitation and reminder SMS have no abuse controls: any store record can send them, whatever its review status, without a rate limit

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-010 · DS-105, DS-103 (Resend) · DR-086 |
| Affected actor | Recipients of the SMS (any Jordanian mobile number); the platform (SMS cost and brand) |
| Preconditions | An account with a store record. Self-registration creates one for any signed-in user, inactive until approval (DF-028-E001). |
| Reproduction steps | Not reproducible at runtime. Source-derived path: the owner of a store under review, rejected or deactivated calls `POST /api/v1/vendor/delivery/captains/invite` directly; the app hides vendor view for such stores (DF-029-E012). The server sends the SMS with the store name the registrant typed. `resend-invite` sends another reminder on every call, and *Resend Invitation* in the app has no cooldown. |
| Expected behaviour | Implemented (declared in the code): vendor view, and with it the Delivery menu, opens only for an active shop (DF-029-E012). Proposed (security baseline): endpoints that send SMS to arbitrary numbers are restricted to eligible accounts and rate limited per sender and per recipient, as the sign-in and recovery SMS are (Q-011, DF-024 context). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the store is resolved from the user with no status check; inactive stores are ranked last, not refused ([`requireProvider` VendorDeliveryService.kt:522-529](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L522-L529), [`VendorStoreSelection` VendorStoreSelection.kt:29-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/VendorStoreSelection.kt#L29-L60)). The SMS text includes the store name (VendorDeliveryService.kt lines 242-247 and 442-447). A search of the delivery-flow package found no rate limiting (DF-010-E017). |
| Evidence IDs | DF-010-E017, DF-010-E010, DF-010-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Eligibility is enforced only by client navigation, and the invitation endpoints did not receive the throttling used on other SMS endpoints. Same pattern as [DF-029-F001](../DF-029/REVIEW.md#df-029-f001--the-server-accepts-an-ai-reels-application-from-a-shop-that-is-not-active). Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | People who never dealt with the store can receive repeated 3lababee-branded SMS carrying a link and a sender-chosen store name. |
| Business impact | SMS cost and brand misuse. Rated Medium: no customer money, physical access or personal data is exposed; it needs an account and direct API use for an inactive store, or an active store abusing Resend. The per-message SMS cost is unknown; the decision-maker may raise the rating if it is material. |
| Operational impact | Complaints about unsolicited SMS; sends are visible only in logs. |
| Recommendation type | Correct |
| Recommended correction | Refuse invite and resend unless the store is active and approved. Rate limit per store and per recipient number, for example a resend cooldown and a daily cap (values for product). Record reminder counts. |
| Alternatives | Keep the endpoints open but use a fixed SMS template without the free-text store name until the store is approved. |
| Acceptance criteria | Invite and resend from an inactive store are refused with a stable error; repeated sends beyond the limit are refused with a clear message. |
| Retest requirements | Non-production backend: active store, store under review, deactivated store; repeated resend. |
| Shared reference | SYS-F017 for the store eligibility part. Flow-specific impact: invitation and reminder SMS, which also lack a rate limit (a root cause specific to this flow) |
| Status | Draft |

### DF-010-F006 · Invitation links never expire, and a reminder resends the same link

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-010 · DS-105, DS-103 (Resend) · DR-086, DR-163 · consumer screens UI-087 to UI-093 (DF-011) |
| Affected actor | Invited captains; whoever holds the SMS |
| Preconditions | A pending invitation |
| Reproduction steps | Not reproducible at runtime. Source-derived path: the code is generated at invitation as 32 hexadecimal characters from a random UUID (about 122 random bits). It is stored with no expiry field, and reminders reuse it. The public landing page and the wizard endpoints accept it until activation or removal clears it. |
| Expected behaviour | Implemented (declared in the code): a code comment describes the SMS link as a credential that works for whoever holds it ([`removeCaptain` VendorDeliveryService.kt:451-464](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L451-L464)). The refusal message reads *This invitation link is invalid or has expired* ([`loadByToken` CaptainActivationService.kt:463-470](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L463-L470)), yet no expiry exists. Dispatch invitations carry a mandatory expiry (V113:38). Proposed (security baseline): bearer links that create or link accounts are time-limited and replaced on resend. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`newInviteToken` VendorDeliveryService.kt:470](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L470); [`inviteToken` DeliveryFlowEntities.kt:268-277](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L268-L277) (no expiry); [`resendInvite` VendorDeliveryService.kt:417-449](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L417-L449) reuses the stored code. Single use: [`activate` CaptainActivationService.kt:208-270](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L208-L270) clears it at line 257. Revocation: removal clears it, and DISABLED rows are refused. Public paths: [`requestMatchers` SecurityConfig.kt:174-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L174-L184). Entropy is adequate. |
| Evidence IDs | DF-010-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The invitation lifecycle defines single use and revocation but no validity period. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A link that is forwarded, left on a shared or sold phone, or seen by someone else stays usable for as long as the invitation is pending, with no end date. |
| Business impact | Whoever holds the link can start the activation of a pending captain; DF-011 records the account-linking consequences. Rated Medium: possession of the link is required, and single use and revocation limit exposure to pending invitations. |
| Operational impact | Old pending entries keep live links indefinitely; there is no expiry to clean them up. |
| Recommendation type | Correct |
| Recommended correction | Add an expiry time, set on invitation and on every resend, and issue a new code on resend. Refuse expired codes with an *expired* state on the landing page and in the app, and show *Invitation expired — resend* on the pending card. Validity period for product (Q-011). |
| Alternatives | Expire from the invitation time without a new column, updating that time and the code on resend. |
| Acceptance criteria | An expired link is refused with an expiry message; a resend issues a new link and invalidates the old one. |
| Retest requirements | Non-production backend with a short validity setting: open the link before and after expiry; resend and open the old link. |
| Shared reference | None. DF-011 cites this finding for the link lifecycle. |
| Status | Draft |

### DF-010-F007 · The team list shows a captain as online while the captain carries another store's order

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-010 · DS-103 · UI-082 · DR-085; feeds DF-009 and DF-018 through IL-14 |
| Affected actor | Vendors sharing a captain; the captain; customers |
| Preconditions | A captain is ACTIVE on two stores' teams (possible through DF-010-F001 or two accepted invitations). |
| Reproduction steps | Not reproducible at runtime. Source-derived path: store A assigns an order, and only A's membership row becomes BUSY or *waiting for shared order*. B's row stays AVAILABLE, so B's team list shows *online*, and B can assign an order. The live-assignment check counts only B's row's assignments. |
| Expected behaviour | Implemented (declared in the code): *Availability describes the person, not the team row … freeing them would let them be handed yet another order on top* ([`releaseIfNothingOnBoard` OrderDeliveryFlowService.kt:586-610](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L586-L610)); *a courier riding for one vendor must not read as idle to another* (VendorDeliveryService.kt lines 283-284). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: [`assignCaptain` OrderDeliveryFlowService.kt:114-171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderDeliveryFlowService.kt#L114-L171) saves only the assigned row. [`hasLiveAssignment` CaptainWaitingWindowService.kt:96-128](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainWaitingWindowService.kt#L96-L128) counts that row's assignments only. Release and the captain's own toggle write every membership ([`updateAvailability` CaptainOrderService.kt:140-164](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L140-L164)). |
| Evidence IDs | DF-010-E016, DF-010-E007 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Assignment writes availability per team row, while release and the captain's toggle write it per person. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A captain can be given a second store's order while carrying the first, delaying one of them. |
| Business impact | Misleading availability for stores that share couriers. Rated Medium: delivery quality, no data or money exposure; frequency depends on how many captains serve several stores (unknown). |
| Operational impact | Busy captains appear idle on one team, which complicates support. |
| Recommendation type | Correct |
| Recommended correction | On assignment, apply the availability change to every ACTIVE membership of the same user, as release already does; check live assignments across all of the person's memberships before allowing an assignment. |
| Alternatives | Derive availability per person at read time from live assignments on all memberships. |
| Acceptance criteria | While one store's order is assigned, every other store's team list shows the captain as busy or waiting, and the other stores cannot assign. |
| Retest requirements | Non-production backend: two stores, one shared captain; assign from one, read and assign from the other. |
| Shared reference | None. DF-009 may record the double-assignment impact; cross-reference only. |
| Status | Draft |

Shared findings that apply to this flow: [SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis) for the missing CMS page for captains and delivery settings, confirmed by the re-run search (DF-010-E018). [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) and [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) for the app's traffic. [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration) for the `providers` table that V96 references. [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts) applies only as a note: guests are refused here because the user is taken from the authenticated principal, and an unverified account would also need a store record. [SYS-F013](../SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) does not apply: identity comes from the principal and ownership is checked on the server (DF-010-E020).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-010-R01 | B. Product | Requires Product Decision | Define team membership as consented and time-bound: captain acceptance for every team, a leave action, invitation validity and rotation, suspension per person by operations, removal that hands over live orders | Membership currently starts without consent, links never expire and suspension is per row (DF-010-E006, DF-010-E013, DF-010-E014, DF-010-E015) | Yes: Q-011 (DF-011 context) and Q-012 |
| DF-010-R02 | B. Product | Requires Product Decision | One availability vocabulary for captains across the team list, the assign list and the captain app, and a distinct one for the store's own trading availability, which also uses Online, Busy and Offline | *online* and *Available* name the same state; the store availability card reuses the words for another concept (DF-010-E005, DF-010-E007) | Yes: CF-016, Q-012 |
| DF-010-R03 | E. Operational | Implement | A CMS page for captains (list, detail, suspend, reactivate, reset availability) and for store delivery settings, over the existing admin API | The admin API exists with an audit table but no client (DF-010-E006, DF-010-E018; SYS-F004) | No |
| DF-010-R04 | C. UI/UX | Simplify | Open the Pending tab after an invitation; disable radius and window while shared delivery is off; show the vehicle on pending cards; update the shown time after a reminder | Small changes that remove avoidable confusion (DF-010-E003, DF-010-E007) | No |
| DF-010-R05 | C. UI/UX | Requires Product Decision | Send the invitation, reminder and *added* SMS in Arabic or bilingually; align the settings title and status word case; reword the gendered SMS note | The SMS text is hard-coded in English while the app is bilingual (DF-010-E003, DF-010-E010, DF-010-E011, DF-010-E014) | Yes: Q-023 |

### DF-010-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: a new number gets a Pending Activation entry and a link with no expiry; reminders resend the same link. A number activated on any team is added as Active at once, without acceptance, and the captain cannot leave. Vendor removal and administrator suspension share one DISABLED value on one team row, and a vendor re-invitation reopens either. Removal ignores orders on board. |
| Intended behaviour | Designed: invited captains appear as *Pending Activation* until they complete activation (DR-163), and the confirmation describes an SMS link (DR-086). The handoff asks who reviews and activates invited captains and who changes Pending Activation (Q-011). No business statement covers consent, leaving, suspension or validity. |
| Identified problem | Membership can start without the captain's consent, sanctions can be undone by stores, links are valid indefinitely, and removal can strand orders (DF-010-F001, DF-010-F002, DF-010-F003, DF-010-F006). |
| Supporting evidence (IDs) | DF-010-E006, DF-010-E013, DF-010-E014, DF-010-E015 |
| Root cause | Unverified as a whole: each part was built to fix a specific operational complaint (re-registration dead ends, raw SQL errors on re-invite), without an overall membership policy. |
| User impact | Captains may receive work from stores they did not choose; stores may lose track of orders when they remove a captain. |
| Business impact | Hypothesis: disputes and complaints from captains and stores; exposure of captain presence. Not measured. |
| Operational impact | Operations cannot rely on suspensions and have no tool to manage teams. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: every team membership starts as Pending, with a time-limited invitation. A new captain accepts by completing activation; an activated captain accepts in the app without repeating the wizard. A captain can leave a team. Resend issues a new link and resets the validity. Suspension is a separate status, applied to the person on all teams and changed only by operations. Removal is refused while the captain carries the store's orders. The captain is notified of removal. |
| Alternatives, with advantages and disadvantages | (a) Smallest change: refuse adding activated captains of other stores, and keep the rest. It stops the consent problem but sends couriers back to the dead-end wizard. (b) Proposed To-Be: complete and consistent; needs product decisions and work in both apps and the backend. (c) Operations-managed teams, where only operations add captains to stores: strongest control, but slower for stores. |
| Dependencies and implementation considerations | Q-011 (DF-011 context) and Q-012; DF-011 wizard changes; DF-012 captain app (accept and leave); a schema change for expiry and suspension; DF-010-R03 for the operations side. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer unwanted memberships and stranded orders. Measure the share of invitations accepted, declined and expired, removals refused for live orders, and captains on several teams. |
| Acceptance and retest criteria | No membership becomes Active without the captain's action; expired links are refused; suspensions survive vendor invitations; removal with live orders is refused. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: consent model, validity period, suspension policy) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Vendor enters number"] --> a2{"Activated on any team?"}
    a2 -- "yes" --> a3["ACTIVE at once; added SMS; no leave action"]
    a2 -- "no" --> a4["PENDING; link with no expiry; reminder reuses link"]
    a5["Admin suspend or vendor remove: DISABLED on one row"] --> a6["Vendor re-invite reopens ACTIVE"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Vendor enters number"] --> b2["PENDING with expiry"]
    b2 --> b3{"Captain accepts?"}
    b3 -- "new captain: completes wizard" --> b4["ACTIVE"]
    b3 -- "activated captain: accepts in app" --> b4
    b3 -- "declines or expires" --> b5["Closed; vendor may resend with a new link"]
    b4 --> b6["Captain may leave; operations suspend the person on all teams"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-010 (whole flow) | Notes only | Unverified | Partially Collected | DF-010-E001, DF-010-E003, DF-010-E004, DF-010-E007, DF-010-E008, DF-010-E009, DF-010-E010, DF-010-E011, DF-010-E018 | In the source, settings, roster, invitation and confirmation are built in English and Arabic, and the server scopes the team to the vendor's store. Not yet observed in build 19 (no test vendor account or backend). Open: Q-012 (shared-delivery authority, limits, status meanings), CF-011, CF-014, CF-016. Membership consent, link expiry and suspension need correction; operations have no CMS page. |
| `DF-010/DS-100` | Approve | Unverified | Partially Collected | DF-010-E001, DF-010-E002 | The entry is a Delivery card on the dashboard, not a fourth bottom tab, and the menu has four tiles. Depends on CF-011. |
| `DF-010/DS-100/UI-060` | Notes only | Unverified | Partially Collected | DF-010-E001, DF-010-E002 | The build has three bottom tabs and a Delivery card instead of the Deliveries tab. Depends on CF-011; dashboard content is assessed with DF-009. |
| `DF-010/DS-100/UI-080` | Notes only | Unverified | Partially Collected | DF-010-E001 | The menu adds Delivery Areas and Payment Details to the two designed parts; product confirmation needed. |
| `DF-010/DS-101` | Notes only | Unverified | Partially Collected | DF-010-E003, DF-010-E004, DF-010-E005 | Switch, radius and window load from the store's settings. Who may enable shared delivery, and whether the values are defaults or limits, depend on Q-012. |
| `DF-010/DS-101/UI-080` | Notes only | Unverified | Partially Collected | DF-010-E001 | The Delivery Settings tile opens the settings screen; same menu note as at DS-100. |
| `DF-010/DS-101/UI-081` | Notes only | Unverified | Partially Collected | DF-010-E003 | All designed controls exist with preset values. Defaults and limits depend on Q-012; the dropdowns stay enabled while the switch is off. |
| `DF-010/DS-102` | Notes only | Unverified | Partially Collected | DF-010-E003, DF-010-E004, DF-010-E005, DF-010-E006 | Save stores the settings within server limits and stays on the screen with a confirmation. The designed destination is open (Q-012). |
| `DF-010/DS-102/UI-081` | Notes only | Unverified | Partially Collected | DF-010-E003, DF-010-E004 | Save keeps the vendor on the screen with *Delivery settings saved*; destination open under Q-012. |
| `DF-010/DS-103` | Approve | Unverified | Partially Collected | DF-010-E007, DF-010-E008, DF-010-E015, DF-010-E016, DF-010-E020 | Active and Pending tabs over the store's own captains, refreshed every 10 seconds, with Resend and Remove. Status words depend on CF-016 and Q-012. Removal ignores orders on board, and availability is per team. |
| `DF-010/DS-103/UI-080` | Approve | Unverified | Partially Collected | DF-010-E001 | The Delivery Team tile opens the roster; same menu note as at DS-100. |
| `DF-010/DS-103/UI-082` | Notes only | Unverified | Partially Collected | DF-010-E007 | Tabs, vehicle and status chips exist; the team list says *online* where the assign list says *Available* (CF-016). |
| `DF-010/DS-104` | Approve | Unverified | Partially Collected | DF-010-E007, DF-010-E009 | *+ Add Captain* opens the form as designed. Not yet observed in build 19. |
| `DF-010/DS-104/UI-082` | Approve | Unverified | Partially Collected | DF-010-E007 | The pinned button opens Add Captain; the screen's status words depend on CF-016. |
| `DF-010/DS-104/UI-083` | Approve | Unverified | Partially Collected | DF-010-E009 | Name and +962 mobile as designed, plus a required vehicle choice. The country prefix depends on CF-014. |
| `DF-010/DS-105` | Approve | Unverified | Partially Collected | DF-010-E009, DF-010-E010, DF-010-E011, DF-010-E012, DF-010-E013, DF-010-E014, DF-010-E017 | A new number gets a Pending entry, an SMS link and the confirmation. Activated captains are added without acceptance; the confirmation does not depend on the SMS; links never expire. The invitation policy depends on Q-011 and Q-012. |
| `DF-010/DS-105/UI-083` | Approve | Unverified | Partially Collected | DF-010-E009, DF-010-E010 | The form validates locally and on the server and offers Resend or View team on a duplicate. Depends on CF-014 and acceptance of the vehicle field. |
| `DF-010/DS-105/UI-084` | Approve | Unverified | Partially Collected | DF-010-E011 | Title, number, SMS note and Done as designed, in English and Arabic. CF-014 concerns only the design's sample number. |
| `DF-010/DS-106` | Approve | Unverified | Partially Collected | DF-010-E007, DF-010-E008, DF-010-E011 | Done returns to the roster, which lists the captain as Pending Activation with the invitation time. |
| `DF-010/DS-106/UI-084` | Approve | Unverified | Partially Collected | DF-010-E011, DF-010-E007 | Done closes the confirmation and reloads the roster. |
| `DF-010/DS-106/UI-085` | Approve | Unverified | Partially Collected | DF-010-E007 | The Pending tab shows the entry with *Pending Activation* and *Invitation sent*. The vehicle is not shown, and the roster opens on the Active tab. |
| `DF-010/UI-087` | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. |
| `DF-010/UI-088` | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. |
| `DF-010/UI-089` | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. |
| `DF-010/UI-092` | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. |
| `DF-010/UI-093` | Notes only | Unverified | Partially Collected | DF-010-E019 | No DF-010 step; assessed in DF-011. |
| `DF-010/DR-034` | Notes only | Unverified | Partially Collected | DF-010-E002, DF-010-E001 | Four counters, My Services, an Orders Summary without *Returned*, and two promos. Main context DF-009; depends on CF-011. |
| `DF-010/DR-083` | Notes only | Unverified | Partially Collected | DF-010-E001 | Both designed parts exist; the build adds two more. Product confirmation needed (Q-012). |
| `DF-010/DR-084` | Notes only | Unverified | Partially Collected | DF-010-E003, DF-010-E004, DF-010-E005 | Shared delivery is stored per store and enforced by the server at assignment and in the matcher; both stores must opt in. Who may enable it depends on Q-012. |
| `DF-010/DR-085` | Notes only | Unverified | Partially Collected | DF-010-E007, DF-010-E008, DF-010-E016 | Active and Pending lists with vehicle and status. The mapping of status to assignability depends on Q-012 and CF-016. |
| `DF-010/DR-086` | Approve | Unverified | Partially Collected | DF-010-E009, DF-010-E010, DF-010-E011, DF-010-E012, DF-010-E013, DF-010-E014 | Invitation by name and mobile with an SMS link. Who reviews and activates invited captains (Q-011) is open; the build lets the captain's own completion activate. |
| `DF-010/DR-091` | Notes only | Unverified | Partially Collected | DF-010-E019 | Flow-level context only; assessed in DF-011. |
| `DF-010/DR-093` | Notes only | Unverified | Partially Collected | DF-010-E019 | Flow-level context only; assessed in DF-011. |
| `DF-010/DR-162` | Notes only | Unverified | Partially Collected | DF-010-E003, DF-010-E004, DF-010-E006 | Presets 1 to 20 km and 3 to 15 minutes; server limits 1 to 100 km and 1 to 60 minutes (administrators up to 120). Defaults or limits depend on Q-012. |
| `DF-010/DR-163` | Approve | Unverified | Partially Collected | DF-010-E007, DF-010-E008, DF-010-E013, DF-010-E014, DF-010-E019 | Pending Activation after invitation, Active after the captain completes activation. Who changes Pending Activation (Q-011) is open. |
| `DF-010/DR-165` | Notes only | Unverified | Partially Collected | DF-010-E019 | Flow-level context only; assessed in DF-011. |
| `DF-010/DR-166` | Notes only | Unverified | Partially Collected | DF-010-E019 | Flow-level context only; assessed in DF-011. |

## 15. Remaining limitations

- No runtime evidence: the flow needs sign-in, an active vendor account and a backend. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19; equivalence is not assumed (D07). The seven findings rest on exact citations, with build 19 equivalence unproven.
- Figma is unavailable (D06). The nodes are known only from the handoff titles; no visual equivalence is claimed.
- SMS gateway configuration was not read, because configuration files may hold secrets. Whether invitation SMS are delivered in any environment is unverified.
- The captain app's behaviour after removal or suspension (DF-012) and the effect of removal on subscription service legs (IL-18) were not traced.
- Cash-on-delivery handling for orders carried by a removed captain was not traced.
- Whether a store under review can reach the invite endpoints in practice depends on how its owner obtains a session; only the server rule was read.
- The commit-time translation of a unique-key violation into the 409 answer (NS-3) was not traced.
- The CMS in use today may differ from the April 2026 snapshot (D08); a captain page may exist there.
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
| Export check (exported count equals approved items) | 37 of 37 flow items and 6 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-010 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:41.456Z) |
| Native submission status | Submitted in the explorer and exported natively; 43 records in the flow export |
| Expected scoped decision items | 37 |
| Submitted scoped decision items | 37 |
| Approved count | 14 |
| Rejected count | 0 |
| Notes-only count | 23 |
| Linked questions answered | 3 (Q-007, Q-012, Q-023) |
| Linked conflicts answered | 3 (CF-011, CF-014, CF-016) |
| Missing review items | 0 |
| Pending management decisions | CF-011, CF-014, CF-016, Q-007, Q-012, Q-023 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `1d93253e42ea844a8c584a4224d655713b867c9c5bcab9149b6a960c1e785eb0`) |

### Submission summary

- **Overall engineering assessment.** The designed delivery-team flow, from the dashboard Delivery entry to the shared-delivery settings and to inviting a captain who then appears as Pending Activation, is clear and is built in the supplied source in English and Arabic. It was not observed in build 19, because runtime inspection stopped at sign-in. The flow stays Notes only because shared-delivery authority and limits, roster status meanings and the dashboard entry depend on open decisions.
- **Main strengths.** The server scopes the roster to the signed-in vendor's store; the settings screen, the Add Captain form, "Invitation Sent!" and the Pending roster entry match the design; inputs are validated in the app and on the server; and the roster refreshes while visible.
- **Main concerns.** A vendor can add a captain already activated on another team as Active without the captain's acceptance (DF-010-F001, High), and a vendor's re-invitation reverses an administrator suspension (DF-010-F002, High). Removing a captain ignores orders on board (DF-010-F003). "Invitation Sent!" appears even when no SMS is sent (DF-010-F004). Invitation SMS have no eligibility check or rate limit (DF-010-F005), links never expire (DF-010-F006), and availability is tracked per team row (DF-010-F007).
- **Remaining implementation risks.** no CMS page for captain or settings operations, English-only SMS text, and no runtime evidence for any step.
- **Remaining business decisions.** Q-012 (who may enable shared delivery, radius and window limits, status meanings, who may invite), Q-011 (invitation and activation policy), Q-007 (orders on board when a captain is removed), CF-011 (dashboard entry), CF-014 (sample country prefix) and CF-016 (availability words).
- **Recommended improvements.** Require the captain's consent before joining another team, keep suspension separate from vendor removal, add a trip check to removal, record SMS outcomes, add expiry and rate limits to invitations, and track availability per person. The product owner should decide Q-012 and CF-016. Retest the flow on build 19 with test accounts in an isolated environment. Evidence: source verified (build 16); runtime pending; business decision pending: Q-012, Q-007, CF-016.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 9 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-010/DS-100` | Notes only | Approve | The step (opening the delivery area from the dashboard) is clear; CF-011 governs whether the entry is a tab or a card, which is judged on UI-060. |
| `DF-010/DS-103` | Notes only | Approve | Opening the team roster is clear and unaffected by the open status words, which are judged on UI-082 and DR-085; the removal and availability defects are implementation gaps. |
| `DF-010/DS-103/UI-080` | Notes only | Approve | At this step the menu tile only needs to open the roster, which is clear; the question about the extra tiles is carried at DS-100 and DR-083. |
| `DF-010/DS-104/UI-082` | Notes only | Approve | At this step the roster's role is to open Add Captain; CF-016 concerns the availability chips, not this control. |
| `DF-010/DS-104/UI-083` | Notes only | Approve | The designed form (name and mobile with Send Invitation) is clear; the "+971" sample is a mock leftover under CF-014 and the vehicle field is a build addition. |
| `DF-010/DS-105` | Notes only | Approve | Sending an invitation that produces a confirmation and a pending entry is clear and buildable; the consent, SMS-outcome, eligibility and expiry defects are implementation gaps. |
| `DF-010/DS-105/UI-083` | Notes only | Approve | The form's submission behaviour is clear; CF-014 concerns the sample number, and the vehicle field is a build addition noted at DS-104. |
| `DF-010/DR-086` | Notes only | Approve | Inviting by name and mobile with an SMS-link confirmation is explicit and buildable; who reviews and activates invited captains (Q-011) belongs to the DF-011 activation stage and does not change this rule. |
| `DF-010/DR-163` | Notes only | Approve | Showing Pending Activation after an invitation is clear and buildable; Q-011 decides who later changes the status, which does not alter this rule. |
