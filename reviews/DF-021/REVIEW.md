# DF-021 · Manage and share locker access: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Intended (ticket scope): "Present locker status and implement the approved door or full-access sharing behavior." A locker holder sees their lockers and doors and opens their own doors from the app. They can also share the locker by phone with family or neighbours. Designed (DR-183): the holder selects particular doors or Full Access. |
| Main users | Locker holders. Invited members, Limited or Full. Implemented (declared in the code): operators act for residential cabinets "where nobody in the building holds the subscription in their own name". |
| Current implementation | Implemented in the build 16 source; not observed in build 19. *Manage My Lockers* lists each location's doors with a door panel decided by the server. The holder, Full members and managers can open idle doors; Limited members cannot. *Share Lockers* opens the members screen. The holder enters a phone number and chooses *Limited*, a number of doors at a time, or *Full*, any free door. The server needs a registered account and checks the plan's member limit and the cabinet's door budget. It stores a pending invitation for seven days and notifies the invitee, who accepts or declines. The holder can change a member's doors or remove them. Removal stops idle-door control and new bookings at once and keeps existing bookings. |
| Main observations | **Blocked by Q-005.** Door-level and full-access grants, their enforcement and revocation are not authorized. Source-derived: the build grants a number of doors or the whole cabinet. The designed choice of particular doors does not exist (DF-021-F001, completed search). At the door, Manage My Lockers enforces the role and the door's contents. The older subscription open endpoint does not, so a Limited member can open an idle dedicated door (DF-021-F002). Any registered account can cancel the subscription or change its plan without payment (DF-021-F003; SYS-F013). A manager can write any membership status (DF-021-F004). A manager who is not the holder can grant elevated access (DF-021-F005). The dashboard returns e-mail addresses of invitees, including people who declined or were removed, and the holder's e-mail to members (DF-021-F006). A removed Full member cannot collect stored items, although the dialog says they can (DF-021-F007). Self-service openings leave no durable record (DF-021-F008). *Share Lockers* opens only the first owned locker (DF-021-F009). The CMS share form cannot add a member for an operator (DF-021-F010). |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). No backend, test account or locker simulator exists. Locker operations are excluded (D09). Figma is unavailable (D06). The source declares build 16, and equivalence with build 19 is not assumed (D07). Configuration, plan data and deployed cabinet data were not read. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 2 Approve, 0 Reject, 5 Notes only; whole flow Notes only. Draft before revalidation: Design: *Notes only* for every item, and for the whole flow, until Q-005 is decided; CF-010 also affects UI-147. Implementation: *Partial Match* for DR-183 and *Unverified* elsewhere; the source reading is partly consistent for both steps. Ten findings: one Critical (DF-021-F003, an SYS-F013 instance), five High (F002, F004, F005, F006, F007) and four Medium (F001, F008, F009, F010). |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 2/2 · screen-at-step items 3/3 · rules 2/2 · acceptance criteria 2/2 · linked Q 2 · linked CF 1 · findings 10 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-021 · Manage and share locker access |
| Domain | Lockers and parcels |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-021 · `local/workbooks/DF-021.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-021) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Manage and share locker access. |
| Business area | Lockers and parcels |
| Actors | Primary: Locker owner · others: none |
| Trigger | Open My Lockers. |
| Preconditions | An owner has a locker and the delegate’s phone number when sharing. |
| Inputs | Not stated in the ticket. Implemented: door taps (*Open*, *Close*, *Check door*); the other person's phone number with a country code; the access choice, *Limited* with a door count from 1 to the cabinet's doors, or *Full*; the invitee's *Accept* or *Decline*; the holder's door changes and removals. |
| Outputs | Not stated in the ticket. Implemented: an unlock request to the locker controller and a personal-storage record when the door is closed. A pending membership row with a seven-day expiry, and a push to the invitee. On acceptance, an active membership and a push to the inviter. On removal, a revoked membership and a push to the member. |
| Completion condition | Owner can choose a phone recipient and the intended access level described in help. |
| Upstream dependencies | None (ticket). Implemented: an active, unexpired locker subscription created through DF-027 (IL-06). Every door opening goes through the shared locker client (IL-10). |
| Downstream handoffs | None (ticket). Implemented: the invitee's *Locker invitations* screen. A member's bookings go through the locker checkout (DF-007, DF-020), because membership feeds the accessible-subscription lookup. |
| Blocking decision | Whole flow · Q-005 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-195 describes locker status and available door actions in the My Lockers help region. | Source: the *Manage My Lockers* help sheet (info button) states the purpose, what is needed and the steps: choose a location to see its doors and which are in use, tap *Open* on your own door, push it closed, or tap *Close* and then *Check door*. The screen shows location cards with door rows and a door panel decided by the server. Runtime: open the help and a test cabinet on a non-production backend in English and Arabic. | Partially Collected | DF-021-E001, DF-021-E002, DF-021-E004 |
| AC-2 | DS-196 distinguishes selected doors from Full Access (DR-183). | Source: the invite sheet distinguishes *Limited*, a number of doors at a time, from *Full*. No layer lets the holder select particular doors (completed search). Not met as worded. Runtime: the invite sheet with two fictional customers. | Partially Collected | DF-021-E003, DF-021-E007 |

### Current journey (As-Is)

Implemented in the build 16 source; not observed in build 19.

1. The signed-in holder opens *My Orders And Lockers* and taps *Manage My Lockers*. The screen loads the dashboard for the signed-in user; the server ignores the user ID in the path.
2. Each location card lists its doors. Each door row loads a panel from the server. For the holder, a Full member or a manager, a free door offers *Open*. After opening, the panel waits for the door to close. *Close* and *Check door* confirm closure, and the server records personal storage when something is inside. Limited members see the shared cabinet without idle-door actions; they open reserved doors through the order flow.
3. *Share Lockers*, or the dashboard *Shared access* tile, opens the members screen for the first owned subscription. The screen shows members with masked phones, their status, their doors and the seats left. Join requests are shown to managers.
4. *Add a resident* opens a sheet: phone number, then *Limited* with a door count, or *Full*. *Send invitation* calls the server. The server refuses an unregistered number, the holder's own number, an existing member or invitation, a full member list and an exceeded door budget. Otherwise it stores a pending invitation and pushes it to the invitee.
5. The invitee opens *Locker invitations* from the push or the dashboard. *Accept* makes the membership active; *Decline* revokes it. The inviter is notified either way. Unanswered invitations expire after seven days; a daily job at 02:00 marks them.
6. The holder can change a member's doors (a Full member becomes Limited) or remove them. Removal revokes the membership, keeps existing bookings and pushes "Your access to the locker has ended."

```mermaid
flowchart TD
  A["My Orders And Lockers"] --> B["Manage My Lockers"]
  B --> C["Location cards and door rows"]
  C -->|"holder, Full member or manager"| D["Door panel: Open, Close, Check door"]
  C -->|"Limited member"| E["No idle-door actions; reserved doors open through the order flow"]
  B -->|"Share Lockers: first owned locker"| F["Members screen"]
  F --> G["Add a resident: phone, Limited N doors or Full"]
  G -->|"no account, already a member, limit or door budget"| H["Refusal message"]
  G -->|"accepted by the server"| I["Invitation PENDING; push to invitee"]
  I -->|"Accept"| J["Member ACTIVE; push to inviter"]
  I -->|"Decline"| K["REVOKED; push to inviter"]
  I -->|"7 days unanswered"| L["Expired by the daily job"]
  J --> M["Change doors or Remove"]
  M -->|"Remove"| N["REVOKED; bookings kept; push: access has ended"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-195 · View locker status, orders and available door actions

| Field | Value |
|---|---|
| Actor | Locker owner. Implemented: the holder. On a shared cabinet, an active Full member or manager gets the same door actions; a Limited member sees the cabinet without idle-door actions. |
| User action | View locker status, orders and available door actions — My Lockers |
| Expected system response (Designed) | My Orders & Lockers help, section “04 — My Lockers” → inspect status, orders and door actions. The help alone supplies no physical door result. (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the *Manage My Lockers* tile pushes the screen ([`onManageMyLockers` locker_dashboard_screen.dart:920-923](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L920-L923), [`onManageMyLockers` locker_dashboard_screen.dart:431-437](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L431-L437)). The info button opens the help topic ([`manageLockers` manage_my_lockers_screen.dart:144-149](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L144-L149)). The content shows an overview strip, the *Share Lockers* action, all lockers by location and the cabinets shared with the user ([`build` manage_my_lockers_content.dart:66-140](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L66-L140)). The dashboard is built for the caller ([`getUserLockerDashboard` UserLockerDashboardController.kt:25-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/UserLockerDashboardController.kt#L25-L50)). Each door row asks the server for its actions. The server allows the holder and an active member whose type is OWNER or whose level is MANAGE_SHARING or FULL_OWNER ([`canControlIdleDoors` PersonalLockerDoorAccessPolicy.kt:8-15](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorAccessPolicy.kt#L8-L15)). In order, it refuses: a subscription that is not live; an inactive, unavailable or maintenance door; a booking by someone else; the caller's own booking; contents that are not personal storage; another user's personal storage; an active order. A board state of UNKNOWN gives no *Open* ([`decide` PersonalLockerDoorControlService.kt:265-332](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L265-L332)). *Open* sends a per-tap idempotency key. The server serialises the door, re-checks the entitlement and unlocks with an Unrestricted scope, then writes a log line ([`open` PersonalLockerDoorControlService.kt:150-208](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L150-L208)). Orders are shown on the *My Orders And Lockers* dashboard (*Upcoming Orders*), not in this screen. |
| Source-derived reading | Partly consistent |
| Next state | The door panel moves to *open, waiting for close*, then to *ready*, with or without the caller's own items. *Share Lockers* leads to DS-196. |
| Alternative branches | A Limited member sees a shared cabinet with no idle-door rows (DF-021-E004). The *Status & issues* sheet is reviewed in DF-031 (DS-362). The older subscription open endpoint opens idle dedicated doors without the role and contents checks (DF-021-F002). Implemented without a design basis: any registered user can look up a location's locker and ask to join (DF-021-E009). |
| Error scenarios | Implemented: a refused open shows the sentence for its blocker; a 403 shows "not permitted"; a dropped connection shows the API wording ([`personalLockerRefusalMessage` personal_locker_door_control.dart:106-119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/personal_locker_door_control.dart#L106-L119)). A repeated key within two minutes returns the stored result instead of a second unlock (DF-021-E004). Unverified: real board behaviour (D09). |
| Screens | UI-147 |
| Rules | DR-129 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-021-E001, DF-021-E002, DF-021-E004, DF-021-E005, DF-021-E011 |
| Findings | DF-021-F002, DF-021-F008 |
| Outstanding questions | Q-005: who may open which doors from the app, and which record proves an opening. CF-010: the driver-link and code wording on the same help canvas (UI-147). |

### DS-196 · Enter the other person’s phone and choose access level

| Field | Value |
|---|---|
| Actor | Locker owner. Implemented: the holder, an operator, or an active member with MANAGE_SHARING or FULL_OWNER. The app never creates such a member. |
| User action | Enter the other person’s phone and choose access level — Sharing |
| Expected system response (Designed) | My Orders & Lockers help, section “04 — My Lockers” → enter phone and select particular doors or Full Access. Recipient acceptance and execution are off-screen. (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Share Lockers* opens the members screen for the first owned subscription only ([`onShareLockers` manage_my_lockers_screen.dart:231-245](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L231-L245); DF-021-F009). The sheet takes a phone number with a country code and an access choice: *Limited*, "They can use a set number of doors at a time", with a stepper up to the cabinet's doors; or *Full*, "Same access as you, limited only by the locker itself" ([`showInviteMemberSheet` invite_member_sheet.dart:27-83](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_members/widgets/invite_member_sheet.dart#L27-L83)). The app sends BASIC with a door count or OWNER, always with access level BASIC_ACCESS ([`BASIC_ACCESS` locker_members_use_cases.dart:19-48](../../local/source/mobile-codex-release-feedback-20261025/lib/domain/usecases/locker_dashboard/locker_members_use_cases.dart#L19-L48)). The server checks that the caller can manage members, then resolves the invitee by phone or e-mail ([`inviteMember` LockerMembershipService.kt:229-256](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L229-L256)). It refuses the holder, an existing member or invitation, a full member list (the plan's `maxSharedUsers`, counting active and pending rows) and a Limited count that exceeds the usable doors. It then stores a PENDING row with a seven-day expiry ([`createSharing` LockerMembershipService.kt:263-339](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L263-L339)). The invitee accepts (ACTIVE) or declines (REVOKED) ([`acceptInvitation` LockerMembershipService.kt:345-413](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L345-L413)). At the door, a Limited member holds up to N doors at a time, chosen at booking, and opens only reserved doors through the order flow. A Full member may open any idle usable door ([`MemberDoorBudget` MemberDoorBudget.kt:7-42](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/capacity/MemberDoorBudget.kt#L7-L42)). The membership row has no door list ([`LockerSharing` LockerSubscriptionPlan.kt:87-150](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerSubscriptionPlan.kt#L87-L150)). |
| Source-derived reading | Partly consistent |
| Next state | The person appears as *Invited* in the members list and, after acceptance, as *Active*. |
| Alternative branches | *Change doors*: a Full member becomes Limited; only the holder or an operator may limit a co-owner. *Remove* revokes the membership after a dialog ([`removeMember` LockerMembershipService.kt:648-672](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L648-L672)). Implemented without a design basis: join requests approved by a manager become active at once; invitations by e-mail through the API and the CMS. A member may remove themselves through the API, but the app has no *Leave* action. |
| Error scenarios | Implemented: phone required or invalid in the sheet. Server refusals carry a code and a sentence, for example "No 3lababee account uses this number. Ask them to sign up first." ([`resolveInvitee` LockerMembershipService.kt:702-718](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L702-L718)). *Add* is hidden when no seats remain. Unverified: how the bloc shows a timeout (configuration not read). |
| Screens | UI-147 |
| Rules | DR-183 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-021-E001, DF-021-E003, DF-021-E006, DF-021-E007, DF-021-E008, DF-021-E009, DF-021-E010, DF-021-E012, DF-021-E013, DF-021-E014, DF-021-E015 |
| Findings | DF-021-F001, DF-021-F003, DF-021-F004, DF-021-F005, DF-021-F006, DF-021-F007, DF-021-F009, DF-021-F010 |
| Outstanding questions | Q-005: the grant types, who may grant, enforcement at the door, revocation, expiry and audit. Q-004: shared members' credentials (issue, renewal, invalidation on removal). CF-010: help wording on UI-147. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-195 | UI-147 | Design 5334:1096, Design 5417:1096 | "My Orders & Lockers": My Orders, Receive, Dispatch, My Lockers (Arabic. two versions): Help content | Notes only | Unverified | Partially Collected | DF-021-E001, DF-021-E002 | Source-derived: the designed single help canvas with a section "04 — My Lockers" is built as two feature help sheets. The dashboard help covers orders and *Open locker*. The *Manage My Lockers* help covers doors, *Open*, *Close* and *Check door*. The text is consistent with DR-129. Q-005 decides which door actions each role gets, and CF-010 concerns other wording on the same canvas. The nodes were not viewed (D06). |
| DS-196 | UI-147 | Design 5334:1096, Design 5417:1096 | "My Orders & Lockers": My Orders, Receive, Dispatch, My Lockers (Arabic. two versions): Help content | Notes only | Unverified | Partially Collected | DF-021-E001, DF-021-E003, DF-021-E007 | Source-derived: the help steps say "add a family member or neighbour by phone number, and choose how many doors they can use", which matches the build but not "particular doors" in DR-183 (DF-021-F001). The verdict waits for Q-005. |
| — | UI-214 | Sites 407:1095 | My smart locker overview: Unframed state / label anchor | Approve | Unverified | Partially Collected | DF-021-E002, DF-021-E004 | No step or rule, and the handoff marks the navigation endpoint unverified. Source-derived: the closest implementation is the *Manage My Lockers* overview: overview strip, location cards with door chips and shared cabinets. DF-031 reviews the same overview as UI-246. No visual claim (D06). |

### Screen observations

No DF-021 screen was observed in build 19, so this review makes no visual or runtime claim. Source-derived points for the runtime pass:

- **Language.** Every membership and help string exists in English and Arabic under the same keys (DF-021-E001, DF-021-E003). The membership pushes are composed in English on the server unless an active template exists for the member's stored locale, and the app does not send the language (DF-031-F007; DF-021-E012).
- **Copy.** The *Full* hint "Same access as you" overstates the grant: a Full member created in the app cannot invite or remove members (DF-021-E006). The removal dialog promises "Anything already in a locker stays theirs to collect", which the server does not honour for items stored behind idle doors (DF-021-F007).
- **Privacy on screen.** The members list masks phone numbers (DF-021-E006). The dashboard response behind the same screens carries full e-mail addresses (DF-021-F006).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-183 · The owner can share by phone, selecting specific doors or Full Access.

| Field | Value |
|---|---|
| Requirement | The owner can share by phone, selecting specific doors or Full Access. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization or eligibility · Approval pending; actor Locker owner; when Sharing |
| Enforced at | Client: the invite sheet (phone, *Limited* count or *Full*). Server: the invite (manager check, member limit, door budget); bookings (per-member door budget); Manage My Lockers door control (idle doors for Full members and managers only). Not enforced: the older subscription open endpoint (DF-021-F002). |
| Implementation behaviour | Implemented: sharing by phone, or by e-mail through the API, with a door count (*Limited*) or the whole cabinet (*Full*). No particular doors can be selected; the completed search found no per-member door list (DF-021-E007). |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | Implemented without a design basis: join requests; e-mail invitations; elevated levels set through the API. A manager who is not the holder can grant elevated access on invite (DF-021-F005). |
| Consistency | Partly consistent. The phone recipient and Full Access match. "Specific doors" is replaced by a number of doors. The app's own help describes the build, not DR-183 (DF-021-F001). |
| Design decision | Notes only |
| Implementation assessment | Partial Match |
| Evidence status | Partially Collected |
| Evidence IDs | DF-021-E003, DF-021-E004, DF-021-E005, DF-021-E006, DF-021-E007 |
| Rationale | The rule's approval is pending, and Q-005 must decide the grant model, who may grant, enforcement, revocation and audit. The build implements part of the rule as written. |
| Findings | DF-021-F001, DF-021-F002, DF-021-F005 |

### DR-129 · The My Lockers help describes opening doors from the app.

| Field | Value |
|---|---|
| Requirement | The My Lockers help describes opening doors from the app. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Locker owner; when Owner opens the My Lockers help section |
| Enforced at | Client: help text ([`manageLockers` feature_help_button.dart:40-58](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/feature_help_button.dart#L40-L58)). Server: door control decides the actions actually offered (DF-021-E004). |
| Implementation behaviour | Implemented: the help steps say "To use one of your own doors, tap “Open” next to it. When you finish, push the door firmly closed — the app notices on its own. If it does not, tap “Close”, then “Check door”" ([`feature_help_manage_lockers_steps` en.json:1199-1206](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1199-L1206)). The dashboard help describes *Open locker* to collect a parcel. |
| User-facing behaviour | Unverified: not observed in build 19. |
| Exceptions | The help does not say that Limited members cannot open idle doors or that a door holding someone else's items is refused. |
| Consistency | Consistent with DS-195: the help describes the actions and does not itself open a door. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-021-E001, DF-021-E002, DF-021-E004 |
| Rationale | The help wording depends on who may open which doors from the app (Q-005); it cannot be approved before that answer. |
| Findings | None for the rule text; DS-195 carries DF-021-F002 and DF-021-F008 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Intended: sharing lets a household or building use one locker. The plan's member limit is a commercial lever. A plan can be changed without payment by any registered account (DF-021-F003), and status writes bypass the limit (DF-021-F004). The code declares a residential model in which operators manage cabinets, but the CMS snapshot cannot add a member (DF-021-F010). | DF-021-E006, DF-021-E008, DF-021-E013 | DF-021-F003, DF-021-F004, DF-021-F010, DF-021-R01 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Designed: particular doors or Full Access. Implemented: a door count or the whole cabinet (DF-021-F001). Join requests and e-mail invitations exist without design. Revocation and expiry rules are undefined (DF-021-R05). Subscription states are owned by DF-027; the checkout resolver treats a subscription as live on status alone (DF-007-F006). *Share Lockers* handles one locker only (DF-021-F009). | DF-021-E003, DF-021-E007, DF-021-E009 | DF-021-F001, DF-021-F009, DF-021-R01, DF-021-R05 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Implemented: a clear *Limited* or *Full* choice, masked phones, acceptance by the invitee, bilingual strings and specific refusal sentences. Friction: no *Leave* action for a member; the *Full* hint overstates; the removal dialog promise fails for stored items (DF-021-F007); pushes in English unless a template exists (DF-031-F007). | DF-021-E003, DF-021-E012, DF-021-E014 | DF-021-F007, DF-021-R05, DF-021-R06 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Implemented: one write path for memberships with the limit and the door budget; the caller is always bound in the membership and dashboard controllers; door control serialises, re-checks entitlement and is idempotent. Defects sit in older or secondary paths: the older open endpoint (DF-021-F002), cancel and upgrade (DF-021-F003, SYS-F013), the free status field (DF-021-F004), elevated invites (DF-021-F005) and the dashboard data (DF-021-F006). The member limit check and insert are not serialised (SYS-F015). | DF-021-E004, DF-021-E005, DF-021-E006, DF-021-E008, DF-021-E010 | DF-021-F002, DF-021-F003, DF-021-F004, DF-021-F005, DF-021-F006, DF-021-R02, DF-021-R03 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Self-service openings leave only a log line (DF-021-F008). The CMS has no member list, removal or door history (SYS-F004), and its share form fails for operators (DF-021-F010). Invitations expire through a daily job; the billing reminder job is an empty stub. The `locker_sharing` base table is not created in Flyway (SYS-F003). | DF-021-E011, DF-021-E013, DF-021-E015 | DF-021-F008, DF-021-F010, DF-021-R04 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Proposed: a door history visible to the holder; one door policy on every endpoint; a share entry on each location card and a *Leave this locker* action for members. | DF-021-E001, DF-021-E003, DF-021-E011 | DF-021-R04, DF-021-R06 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Build 19 has no guest entry, so runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-021). No DF-021 screen was reached. The flow is also blocked by Q-005. |
| Entry point | Signed-in holder → *My Orders And Lockers* → *Manage My Lockers* → *Share Lockers*, or the dashboard *Shared access* tile. Invitees arrive through a membership push or *Locker invitations*. |
| Evidence still needed | An approved non-production backend. Two fictional customers sharing a test locker, plus a third without an account. A test cabinet with a simulated board; no live board and no locker operation (D09). Invite as Limited and Full, accept, decline, let an invitation expire, change doors and remove, in English and Arabic. The members list, the invitation screen, the help sheets and the pushes on a test device. No OTP, payment or real data. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-195 | Figma | Unverified: Figma unavailable (D06); nodes Design 5334:1096 and Design 5417:1096 kept | — | — | — | — |
| DS-195 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-195 | Flutter | [`onManageMyLockers` locker_dashboard_screen.dart:920-923](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L920-L923) | `onManageMyLockers` | 920-923 | *Manage My Lockers* tile on the dashboard | DF-021-E001 |
| DS-195 | Flutter | [`onManageMyLockers` locker_dashboard_screen.dart:431-437](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L431-L437) | `onManageMyLockers` | 431-437 | Pushes the Manage My Lockers route | DF-021-E001 |
| DS-195 | Flutter | [`lockerMembersScreen` app_router.dart:771-796](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L771-L796) | `lockerMembersScreen` | 771-796 | Router cases for the members and Manage My Lockers screens | DF-021-E001 |
| DS-195 | Flutter | [`manageLockers` manage_my_lockers_screen.dart:144-149](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L144-L149) | `manageLockers` | 144-149 | Help button for the screen | DF-021-E001 |
| DS-195 | Flutter | [`manageLockers` feature_help_button.dart:40-58](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/feature_help_button.dart#L40-L58) | `manageLockers` | 40-58 | Help topic keys (purpose, needs, steps) | DF-021-E001 |
| DS-195 | Flutter | [`build` manage_my_lockers_content.dart:66-140](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L66-L140) | `build` | 66-140 | Overview, actions, lockers by location, shared cabinets | DF-021-E002 |
| DS-195 | Flutter | [`_AllLockersSection` manage_my_lockers_content.dart:664-700](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L664-L700) | `_AllLockersSection` | 664-700 | Location cards with door rows | DF-021-E002 |
| DS-195 | Flutter | [`PersonalLockerDoorControlPanel` manage_my_lockers_content.dart:1035-1050](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L1035-L1050) | `PersonalLockerDoorControlPanel` | 1035-1050 | Server-decided door panel on each row | DF-021-E002 |
| DS-195 | Flutter | [`_SharedCabinetCard` manage_my_lockers_content.dart:1400-1487](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart#L1400-L1487) | `_SharedCabinetCard` | 1400-1487 | Cabinet shared with the user, door rows only when allowed | DF-021-E002 |
| DS-195 | Flutter | [`personalLockerRefusalMessage` personal_locker_door_control.dart:106-119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/personal_locker_door_control.dart#L106-L119) | `personalLockerRefusalMessage` | 106-119 | Refusal sentences by blocker, 403 and network error | DF-021-E002 |
| DS-195 | Flutter | [`_open` personal_locker_door_control.dart:261-299](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/personal_locker_door_control.dart#L261-L299) | `_open` | 261-299 | Open with a per-tap idempotency key | DF-021-E002 |
| DS-195 | API | [`openPersonalLockerDoor` alababee_api.dart:308-329](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L308-L329) | `openPersonalLockerDoor` | 308-329 | Dashboard, door-control, open and confirm-closed calls | DF-021-E002 |
| DS-195 | Backend | [`getUserLockerDashboard` UserLockerDashboardController.kt:25-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/UserLockerDashboardController.kt#L25-L50) | `getUserLockerDashboard` | 25-50 | Dashboard for the caller; the path ID is not used | DF-021-E004 |
| DS-195 | Backend | [`openPersonalDoor` UserLockerDashboardController.kt:87-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/UserLockerDashboardController.kt#L87-L135) | `openPersonalDoor` | 87-135 | Door-control read, open and confirm-closed, caller-bound | DF-021-E004 |
| DS-195 | Backend | [`getUserLockerDashboard` UserLockerDashboardService.kt:38-105](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/UserLockerDashboardService.kt#L38-L105) | `getUserLockerDashboard` | 38-105 | Owned and shared cabinets, reservations, family members | DF-021-E004 |
| DS-195 | Backend | [`canControlIdleDoors` PersonalLockerDoorAccessPolicy.kt:8-15](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorAccessPolicy.kt#L8-L15) | `canControlIdleDoors` | 8-15 | Idle-door rule: active, and OWNER type or an elevated level | DF-021-E004 |
| DS-195 | Backend | [`roleOf` PersonalLockerDoorControlService.kt:341-386](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L341-L386) | `roleOf` | 341-386 | Entitlement: dedicated door or the cabinet at the location; holder or allowed member | DF-021-E004 |
| DS-195 | Backend | [`decide` PersonalLockerDoorControlService.kt:265-332](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L265-L332) | `decide` | 265-332 | Blockers in order; no Open on an unknown board state | DF-021-E004 |
| DS-195 | Backend | [`open` PersonalLockerDoorControlService.kt:150-208](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L150-L208) | `open` | 150-208 | Lock, re-check, Unrestricted unlock, log line | DF-021-E004 |
| DS-195 | Backend | [`openLockerForSubscriptionUser` LockerController.kt:535-566](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L535-L566) | `openLockerForSubscriptionUser` | 535-566 | Older subscription open endpoint, caller-bound | DF-021-E005 |
| DS-195 | Backend | [`requireOpenAccess` LockerCompartmentAccessService.kt:55-101](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerCompartmentAccessService.kt#L55-L101) | `requireOpenAccess` | 55-101 | Holds first, then the compartment-owner grant | DF-021-E005 |
| DS-195 | Backend | [`ownSubscriptionIdFor` LockerCompartmentAccessService.kt:168-174](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerCompartmentAccessService.kt#L168-L174) | `ownSubscriptionIdFor` | 168-174 | Any accessible subscription matches; no type, level or contents check | DF-021-E005 |
| DS-195 | Backend | [`doorOpenScopeFor` LockerService.kt:1132-1171](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerService.kt#L1132-L1171) | `doorOpenScopeFor` | 1132-1171 | Unrestricted scope for an own-subscription door | DF-021-E005 |
| DS-195 | DB | [`findActiveAccessibleSubscriptions` LockerSharingRepo.kt:96-121](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/repo/LockerSharingRepo.kt#L96-L121) | `findActiveAccessibleSubscriptions` | 96-121 | Holder or any active share, live and unexpired | DF-021-E005 |
| DS-195 | External | [`openLocker` LockerServiceClientImpl.kt:87-127](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L87-L127) | `openLocker` | 87-127 | Single unlock entry to the device gateway or board | DF-021-E005 |
| DS-195 | Backend | [`claim` LockerDoorOpenGuard.kt:68-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpenGuard.kt#L68-L91) | `claim` | 68-91 | Unrestricted opens return before any record is written | DF-021-E011 |
| DS-195 | DB | [`locker_door_openings` V138__locker_door_openings.sql:35-63](../../local/source/3lababee-new/src/main/resources/db/migration/V138__locker_door_openings.sql#L35-L63) | `locker_door_openings` | 35-63 | Opening table keyed by delivery leg only | DF-021-E011 |
| DS-195 | CMS | No CMS page shows member door openings (search in DF-021-E011; SYS-F004) | — | — | — | DF-021-E011 |
| DS-196 | Figma | Unverified: Figma unavailable (D06); nodes Design 5334:1096 and Design 5417:1096 kept | — | — | — | — |
| DS-196 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-196 | Flutter | [`onShareLockers` manage_my_lockers_screen.dart:231-245](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L231-L245) | `onShareLockers` | 231-245 | First owned subscription only | DF-021-E001 |
| DS-196 | Flutter | [`onSharedAccessTap` locker_dashboard_screen.dart:393-408](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L393-L408) | `onSharedAccessTap` | 393-408 | Dashboard entry: members of the first owned locker, else invitations | DF-021-E001 |
| DS-196 | Flutter | [`_MembersView` locker_members_screen.dart:124-176](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_members/locker_members_screen.dart#L124-L176) | `_MembersView` | 124-176 | Members, seats and the door stepper limit | DF-021-E003 |
| DS-196 | Flutter | [`showInviteMemberSheet` invite_member_sheet.dart:27-83](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_members/widgets/invite_member_sheet.dart#L27-L83) | `showInviteMemberSheet` | 27-83 | Phone with country code; *Limited* with N doors, or *Full* | DF-021-E003 |
| DS-196 | Flutter | [`_AccessChoice` invite_member_sheet.dart:194-218](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_members/widgets/invite_member_sheet.dart#L194-L218) | `_AccessChoice` | 194-218 | Two access choices; no door selection | DF-021-E003 |
| DS-196 | Flutter | [`hasFullCabinetAccess` locker_membership.dart:9-64](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locker_membership.dart#L9-L64) | `hasFullCabinetAccess` | 9-64 | Client membership rules read from the server | DF-021-E003 |
| DS-196 | Flutter | [`InviteLockerMemberEvent` locker_members_bloc.dart:52-111](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_members/bloc/locker_members_bloc.dart#L52-L111) | `InviteLockerMemberEvent` | 52-111 | Invite, update and remove handling | DF-021-E003 |
| DS-196 | Flutter | [`BASIC_ACCESS` locker_members_use_cases.dart:19-48](../../local/source/mobile-codex-release-feedback-20261025/lib/domain/usecases/locker_dashboard/locker_members_use_cases.dart#L19-L48) | `BASIC_ACCESS` | 19-48 | Always BASIC_ACCESS; updates send the door count only | DF-021-E003 |
| DS-196 | Flutter | [`inviteMember` locker_members_repository_imp.dart:29-77](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/lockers/locker_members_repository_imp.dart#L29-L77) | `inviteMember` | 29-77 | Repository calls | DF-021-E003 |
| DS-196 | Flutter | [`_confirmRemove` locker_members_screen.dart:380-405](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_members/locker_members_screen.dart#L380-L405) | `_confirmRemove` | 380-405 | Removal dialog | DF-021-E014 |
| DS-196 | Flutter | [`_answer` locker_invitations_screen.dart:74-90](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_invitations/locker_invitations_screen.dart#L74-L90) | `_answer` | 74-90 | Invitee accepts or declines | DF-021-E003 |
| DS-196 | Flutter | [`_openLockerMembers` notification_navigation.dart:295-318](../../local/source/mobile-codex-release-feedback-20261025/lib/application/notification_navigation.dart#L295-L318) | `_openLockerMembers` | 295-318 | Membership pushes open members or invitations | DF-021-E003 |
| DS-196 | API | [`inviteLockerMember` alababee_api.dart:346-385](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L346-L385) | `inviteLockerMember` | 346-385 | Members, invite, update, remove, invitations, join requests | DF-021-E003 |
| DS-196 | Backend | [`inviteMember` LockerMembershipController.kt:59-81](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipController.kt#L59-L81) | `inviteMember` | 59-81 | Invite endpoint, caller-bound | DF-021-E006 |
| DS-196 | Backend | [`InviteLockerMemberBody` LockerMembershipController.kt:271-295](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipController.kt#L271-L295) | `InviteLockerMemberBody` | 271-295 | Invite and update bodies; the update accepts any status | DF-021-E006 |
| DS-196 | Backend | [`canManageMembers` LockerMembershipAccess.kt:27-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipAccess.kt#L27-L65) | `canManageMembers` | 27-65 | Operator, holder or active elevated member | DF-021-E006 |
| DS-196 | Backend | [`inviteMember` LockerMembershipService.kt:229-256](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L229-L256) | `inviteMember` | 229-256 | Manager check, invitee lookup, row, push | DF-021-E006 |
| DS-196 | Backend | [`createSharing` LockerMembershipService.kt:263-339](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L263-L339) | `createSharing` | 263-339 | Refusals, member limit, door budget, PENDING for seven days | DF-021-E006 |
| DS-196 | Backend | [`resolveInvitee` LockerMembershipService.kt:702-718](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L702-L718) | `resolveInvitee` | 702-718 | Registered account required, by phone or e-mail | DF-021-E006 |
| DS-196 | Backend | [`acceptInvitation` LockerMembershipService.kt:345-413](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L345-L413) | `acceptInvitation` | 345-413 | Accept, decline, invitee and expiry checks | DF-021-E006 |
| DS-196 | Backend | [`updateMember` LockerMembershipService.kt:559-646](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L559-L646) | `updateMember` | 559-646 | Door count, holder-only elevation, free status write | DF-021-E006 |
| DS-196 | Backend | [`removeMember` LockerMembershipService.kt:648-672](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L648-L672) | `removeMember` | 648-672 | Revoke; bookings deliberately kept | DF-021-E014 |
| DS-196 | Backend | [`AccessLevel` SharingLockerEnums.kt:27-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/SharingLockerEnums.kt#L27-L44) | `AccessLevel` | 27-44 | Sharing types, statuses and levels | DF-021-E007 |
| DS-196 | Backend | [`MemberDoorBudget` MemberDoorBudget.kt:7-42](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/capacity/MemberDoorBudget.kt#L7-L42) | `MemberDoorBudget` | 7-42 | Door budget per person at booking | DF-021-E007 |
| DS-196 | DB | [`LockerSharing` LockerSubscriptionPlan.kt:87-150](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerSubscriptionPlan.kt#L87-L150) | `LockerSharing` | 87-150 | Membership entity; no door list | DF-021-E007 |
| DS-196 | DB | [`locker_sharing` V51__locker_sharing_sharing_status_string.sql:20-34](../../local/source/3lababee-new/src/main/resources/db/migration/V51__locker_sharing_sharing_status_string.sql#L20-L34) | `locker_sharing` | 20-34 | Status column altered; base table not created in Flyway (SYS-F003) | DF-021-E007 |
| DS-196 | Backend | [`getFamilyMembers` UserLockerDashboardService.kt:409-438](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/UserLockerDashboardService.kt#L409-L438) | `getFamilyMembers` | 409-438 | Every row in any status with the member's e-mail | DF-021-E010 |
| DS-196 | Backend | [`getSharedSubscriptions` UserLockerDashboardService.kt:219-266](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/UserLockerDashboardService.kt#L219-L266) | `getSharedSubscriptions` | 219-266 | Holder's e-mail and the subscription ID to members | DF-021-E010 |
| DS-196 | Backend | [`cancelSubscription` EnhancedLockerSubscriptionController.kt:132-166](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/EnhancedLockerSubscriptionController.kt#L132-L166) | `cancelSubscription` | 132-166 | Upgrade and cancel ignore the caller | DF-021-E008 |
| DS-196 | Backend | [`cancelSubscription` EnhancedLockerSubscriptionServiceImpl.kt:213-254](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt#L213-L254) | `cancelSubscription` | 213-254 | Revokes active shares, CANCELLED, end date now | DF-021-E008 |
| DS-196 | Backend | [`cancelUserActiveReservations` EnhancedLockerSubscriptionServiceImpl.kt:659-687](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt#L659-L687) | `cancelUserActiveReservations` | 659-687 | Reads the usage table, which no live path writes | DF-021-E008 |
| DS-196 | Backend | [`describeJoinable` LockerMembershipService.kt:169-223](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L169-L223) | `describeJoinable` | 169-223 | Subscription ID and holder name for any location | DF-021-E009 |
| DS-196 | Backend | [`getAll` LockerLocationController.kt:34-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/locations/LockerLocationController.kt#L34-L55) | `getAll` | 34-55 | Location reads open to any signed-in user | DF-021-E009 |
| DS-196 | External | [`notifyRevoked` LockerMembershipNotifier.kt:16-97](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipNotifier.kt#L16-L97) | `notifyRevoked` | 16-97 | Pushes after commit to invitee, inviter, member or managers | DF-021-E012 |
| DS-196 | External | [`notifyLockerMembership` AppPushNotificationService.kt:974-1022](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L974-L1022) | `notifyLockerMembership` | 974-1022 | English bodies; template override by stored locale | DF-021-E012 |
| DS-196 | Backend | [`cleanupExpiredInvitations` LockerSubscriptionScheduler.kt:13-28](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/LockerSubscriptionScheduler.kt#L13-L28) | `cleanupExpiredInvitations` | 13-28 | Daily 02:00 expiry; billing reminder stub | DF-021-E015 |
| DS-196 | CMS | [`handleShareSubscription` LockerManagementDashboard.tsx:853-919](../../local/source/3lababee-cms-portal-only/src/presentation/components/lockers/LockerManagementDashboard.tsx#L853-L919) | `handleShareSubscription` | 853-919 | E-mail only; FULL_ACCESS for OWNER | DF-021-E013 |
| DS-196 | CMS | [`shareSubscription` locker-subscription.service.ts:229-247](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/locker-subscription.service.ts#L229-L247) | `shareSubscription` | 229-247 | Posts to the owner-only share path | DF-021-E013 |
| DS-196 | Backend | [`shareSubscription` EnhancedLockerSubscriptionServiceImpl.kt:260-291](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt#L260-L291) | `shareSubscription` | 260-291 | Not admin-aware; delegates to the membership service | DF-021-E013 |
| All | Backend | [`unlockLockerHardware` AdminLockerServiceImpl.kt:386-399](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/AdminLockerServiceImpl.kt#L386-L399) | `unlockLockerHardware` | 386-399 | Operator override, also Unrestricted | DF-021-E011 |
| All | Backend | [`changeStatus` UserSubscriptionController.kt:86-95](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/userSubscriptions/UserSubscriptionController.kt#L86-L95) | `changeStatus` | 86-95 | Admin-only status change, the only restore path after a cancel | DF-021-E008 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Invitee has no account | DS-196 | Validation | Source-derived | Not designed: acceptance is off-screen in the design | Refused with "No 3lababee account uses this number. Ask them to sign up first."; nothing stored or sent | Partially Collected | DF-021-E006 | — |
| NS-2 Invitee is already a member or has a pending invitation | DS-196 | Validation | Source-derived | Not designed | Refused, with "Change their doors from the members list instead" | Partially Collected | DF-021-E006 | — |
| NS-3 Holder enters their own number | DS-196 | Validation | Source-derived | Not designed | Refused: "This person already holds this locker." | Partially Collected | DF-021-E006 | — |
| NS-4 Invitee is a member of another locker | DS-196 | Business rule | Source-derived | Open (Q-005) | Allowed: membership is per subscription, with no cross-locker limit | Partially Collected | DF-021-E006 | — |
| NS-5 Member limit reached | DS-196 | Business rule | Source-derived | Not designed | Refused; *Add* hidden when no seats remain; a pending invitation holds a seat | Partially Collected | DF-021-E003, DF-021-E006 | — |
| NS-6 Two invitations at the same time near the limit | DS-196 | Concurrency | Source-derived | Proposed (platform practice): the limit holds | Count and insert run without a lock, so both can pass (SYS-F015). The unique key on subscription and person, not created in Flyway, would stop only a duplicate of the same person | Partially Collected | DF-021-E006 | — |
| NS-7 Limited door count exceeds the cabinet | DS-196 | Validation | Source-derived | Not designed | Refused: "This locker has N doors and M are already shared out." | Partially Collected | DF-021-E006, DF-021-E007 | — |
| NS-8 Invitation unanswered for seven days | DS-196 | Timing | Source-derived | Not designed | Acceptance refused after expiry; the daily 02:00 job marks it; the seat is held until then | Partially Collected | DF-021-E015 | — |
| NS-9 Invitation while the subscription is not live | DS-196 | State | Source-derived | Proposed (security baseline): refused | Allowed: the invite has no live check, while a join request has one; door control blocks later | Partially Collected | DF-021-E006 | — |
| NS-10 Member removed while holding bookings | DS-196 | Revocation | Source-derived | Open (Q-005, Q-004) | Revoked at once for idle doors and new bookings; existing bookings and their codes kept (declared in the code); the push says access "has ended" | Partially Collected | DF-021-E006, DF-021-E012, DF-021-E014 | — |
| NS-11 Full member removed with items behind an idle door | DS-196 | Revocation | Source-derived | Implemented (app copy): "Anything already in a locker stays theirs to collect" | The ex-member has no role; the holder is refused because the items are another user's personal storage | Verified | DF-021-E004, DF-021-E014 | DF-021-F007 |
| NS-12 Holder tries to remove themselves | DS-196 | Permission | Source-derived | Not designed | Not possible: the holder has no membership row and the app hides *Remove*; ending access means cancelling the subscription | Partially Collected | DF-021-E003, DF-021-E008 | — |
| NS-13 Member wants to leave | DS-196 | UX | Source-derived | Not designed | The API allows self-removal; the app has no action | Partially Collected | DF-021-E003, DF-021-E006 | — |
| NS-14 Another registered account cancels or upgrades the subscription | DS-196 | Permission | Source-derived | Proposed (security baseline): holder or operator only | Accepted: shares revoked, CANCELLED with end date now; or the plan changed without payment | Verified | DF-021-E008, DF-021-E009 | DF-021-F003 |
| NS-15 Limited member opens an idle dedicated door through the older endpoint | DS-195 | Permission | Source-derived | Implemented (declared in the code): Limited members never open idle doors | Opened when the door is dedicated to the subscription and has no booking; no contents check | Verified | DF-021-E004, DF-021-E005 | DF-021-F002 |
| NS-16 Manager reactivates a declined, removed or expired membership | DS-196 | State transition | Source-derived | Implemented (declared in the code): only acceptance activates an invitation | Any status written; limit and door budget not re-checked | Verified | DF-021-E006, DF-021-E008 | DF-021-F004 |
| NS-17 Manager who is not the holder invites at an elevated level | DS-196 | Permission | Source-derived | Implemented (declared in the code): only the holder grants elevated access | Accepted on invite; refused only on update | Verified | DF-021-E006 | DF-021-F005 |
| NS-18 Pending elevated invitee uses the older sharing endpoints | DS-196 | Permission | Source-derived | Proposed (security baseline): an unaccepted invitation grants nothing | The older permission check counts PENDING rows, so the invitee can update statuses or revoke members before accepting | Verified | DF-021-E008 | DF-021-F004 |
| NS-19 Holder invites any registered number and reads the dashboard | DS-196 | Privacy | Source-derived | Proposed (security baseline): masked, as in the members list | Name and full e-mail returned for pending, declined and removed rows | Verified | DF-021-E010 | DF-021-F006 |
| NS-20 Subscription lapses while members hold bookings or stored items | DS-195 | Expiry | Source-derived | Open (Q-005) | Door control blocks everyone, including the holder's own stored items; existing bookings not cancelled; no job expires subscriptions (DF-007-F006) | Partially Collected | DF-021-E004, DF-007-E023 | — |
| NS-21 Connection lost during *Open* | DS-195 | Offline | Source-derived | The user can retry without a second unlock | Per-tap idempotency key; a repeat within two minutes returns the stored result; the API wording is shown | Partially Collected | DF-021-E002, DF-021-E004 | — |
| NS-22 Two people tap *Open* on the same door | DS-195 | Concurrency | Source-derived | One unlock | The door is serialised by an advisory lock; the second request sees the open state | Partially Collected | DF-021-E004 | — |
| NS-23 Board reports an unknown door state | DS-195 | Hardware | Unverified | Not designed | No *Open* action; "could not confirm" message; real boards not exercised (D09) | Partially Collected | DF-021-E004 | — |
| NS-24 Member's notification language | DS-196 | Localisation | Source-derived | Proposed (platform practice): the member's language | English unless an active template exists for the stored locale; the app does not send the language (DF-031-F007) | Partially Collected | DF-021-E012 | — |
| NS-25 Any registered user asks about a location | DS-196 | Privacy | Source-derived | Not designed | Returns the subscription ID, the holder's name, the address and the member count for any location | Partially Collected | DF-021-E009 | — |
| NS-26 Operator shares from the CMS | DS-196 | Permission | Source-derived | Implemented (declared in the code): operators may act wherever a holder can | The CMS posts to the owner-only share path with an e-mail; FULL_ACCESS is not a server value | Verified | DF-021-E013 | DF-021-F010 |
| NS-27 Holder has lockers at two locations | DS-196 | Navigation | Source-derived | Not designed | *Share Lockers* opens the first owned subscription, which can be an ended one | Verified | DF-021-E001, DF-021-E004 | DF-021-F009 |

## 10. Evidence register

RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and cited above as the access boundary only.

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-021-E001 | Source citation | Flutter | Mobile: `lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart:393-408, 431-437, 920-923`; `lib/application/app_router.dart:771-796`; `lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart:144-149, 231-245`; `lib/presentation/widgets/feature_help_button.dart:40-58`; `assets/translations/en.json:1199-1206`, with the same keys in `assets/translations/ar.json` | 2026-12-24 | Yes | DS-195, DS-196, UI-147, DR-129, AC-1, DF-021-F009 |
| DF-021-E002 | Source citation | Flutter, API | Mobile: `lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/manage_my_lockers_content.dart:66-140, 145, 263-312, 664-700, 1035-1050, 1400-1487`; `lib/presentation/screens/lockers_flow/manage_my_lockers/widgets/personal_locker_door_control.dart:106-119, 225-258, 261-299`; `lib/data/api_services/alababee_api.dart:308-329` | 2026-12-24 | Yes | DS-195, UI-147, UI-214, DR-129, AC-1 |
| DF-021-E003 | Source citation | Flutter, API | Mobile: `lib/presentation/screens/lockers_flow/locker_members/locker_members_screen.dart:124-176`; `lib/presentation/screens/lockers_flow/locker_members/widgets/invite_member_sheet.dart:27-83, 194-218`; `lib/utils/locker_membership.dart:9-64`; `lib/presentation/screens/lockers_flow/locker_members/bloc/locker_members_bloc.dart:52-111`; `lib/domain/usecases/locker_dashboard/locker_members_use_cases.dart:19-48`; `lib/data/repository/lockers/locker_members_repository_imp.dart:29-77`; `lib/presentation/screens/lockers_flow/locker_invitations/locker_invitations_screen.dart:74-90, 159-206`; `lib/application/notification_navigation.dart:295-318`; `lib/data/api_services/alababee_api.dart:346-385`; `assets/translations/en.json:3258-3311` | 2026-12-24 | Yes | DS-196, UI-147, DR-183, AC-2, DF-021-F001 |
| DF-021-E004 | Source citation | Backend | Backend: `main/locker/UserLockerDashboardController.kt:25-50, 87-135`; `main/locker/service/UserLockerDashboardService.kt:38-105, 132-206, 209-217, 268-308`; `main/locker/access/PersonalLockerDoorControlService.kt:85-124, 150-208, 216-263, 265-332, 341-386, 453-462`; `main/locker/access/PersonalLockerDoorAccessPolicy.kt:8-15`; `main/locker/access/PersonalLockerDoorSessions.kt:10-83` | 2026-12-24 | Yes | DS-195, UI-214, DR-129, DR-183, DF-021-F002, DF-021-F007, DF-021-F009 |
| DF-021-E005 | Source citation | Backend, Flutter, device | Backend: `main/shops/controller/other/LockerController.kt:535-566`; `main/locker/service/LockerService.kt:1132-1171`; `main/locker/access/LockerCompartmentAccessService.kt:55-101, 168-174`; `main/locker/repo/LockerSharingRepo.kt:96-121`; `main/order/client/LockerServiceClientImpl.kt:87-127, 140-141, 261-270`. Mobile: `lib/data/api_services/alababee_api.dart:1041-1042`, called from the gift deposit, QR unlock and gift outgoing screens | 2026-12-24 | Yes | DS-195, DR-183, DF-021-F002 |
| DF-021-E006 | Source citation | Backend | Backend: `main/locker/membership/LockerMembershipController.kt:24-33, 45-178, 267-295`; `main/locker/membership/LockerMembershipAccess.kt:27-65`; `main/locker/membership/LockerMembershipService.kt:25-45, 60-65, 71-111, 229-256, 263-339, 345-413, 419-457, 467-515, 559-646, 648-672, 702-718, 725-740, 745-779`; `main/locker/repo/LockerSharingRepo.kt:143-152, 172-196` | 2026-12-24 | Yes | DS-196, DR-183, DF-021-F004, DF-021-F005, DF-021-F006 |
| DF-021-E007 | Source citation and search | Backend, migration, Flutter, CMS | Backend: `main/locker/service/SharingLockerEnums.kt:27-44`; `main/locker/service/LockerSubscriptionPlan.kt:87-150`; `main/locker/capacity/MemberDoorBudget.kt:7-42`. Resources: `db/migration/V51__locker_sharing_sharing_status_string.sql:20-34`. Search: terms `allowedLocker`, `allowedDoor`, `selectedDoor`, `doorIds`, `lockerIds`, `compartmentIds`, `sharedLockerIds`, `sharing_lockers`, `locker_sharing_doors`, `specific_doors`, across backend Kotlin and migrations, mobile `lib` and CMS `src`. Hits only in purchase, capacity, occupancy, admin and reporting code; none in the membership entity, DTOs, invite sheet or door-control policy | 2026-12-24 | Yes | DS-196, UI-147, DR-183, AC-2, DF-021-F001 |
| DF-021-E008 | Source citation and search | Backend, CMS | Backend: `main/locker/EnhancedLockerSubscriptionController.kt:132-166, 172-289, 360-378`; `main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt:143-171, 173-211, 213-254, 293-413, 497-508, 557-602, 623-626, 659-687`; `main/locker/userSubscriptions/UserSubscriptionController.kt:23-24, 86-95`; `main/locker/userSubscriptions/service/UserSubscriptionService.kt:100-117`. Search: `trackLockerUsage` is declared (`EnhancedLockerSubscriptionService.kt:38`) and implemented (`EnhancedLockerSubscriptionServiceImpl.kt:589`) with no caller; no other code creates a `LockerUsageTracking` row. CMS: `src/app/dashboard/user-subscriptions/page.tsx` with its status-change modal | 2026-12-24 | Yes | DS-196, DF-021-F003, DF-021-F004 |
| DF-021-E009 | Source citation | Backend, migration | Backend: `main/locker/membership/LockerMembershipService.kt:169-223, 419-457, 467-515`; `main/locker/membership/LockerMembershipController.kt:167-264`; `main/locker/locations/LockerLocationController.kt:22-55`. Resources: `db/migration/V142__locker_membership_join_requests.sql` | 2026-12-24 | Yes | DS-196, DF-021-F003 |
| DF-021-E010 | Source citation | Backend | Backend: `main/locker/service/UserLockerDashboardService.kt:209-266, 409-438`; `main/locker/dto/LockerDtoDashboard.kt:243-250, 342-350`; for contrast, the masked membership view in `main/locker/membership/LockerMembershipService.kt:71-111, 745-779` | 2026-12-24 | Yes: no personal value recorded | DS-195, DS-196, UI-214, DF-021-F006 |
| DF-021-E011 | Source citation and search | Backend, migration, CMS | Backend: `main/locker/access/LockerDoorOpenGuard.kt:68-91`; `main/locker/access/LockerDoorOpening.kt:162-238`; `main/locker/access/PersonalLockerDoorControlService.kt:180, 194-197`; `main/locker/service/LockerService.kt:1161-1171`; `main/locker/service/AdminLockerServiceImpl.kt:386-399`. Resources: `db/migration/V138__locker_door_openings.sql:35-63`. Search: `accesslog`, `access_log`, `LockerAudit`, `doorOpenHistory`, `LockerActivity` in backend and migrations found nothing. CMS `src` uses only share, upgrade, cancel and usage for subscriptions; it has no member list, removal or door history | 2026-12-24 | Yes | DS-195, DR-129, DF-021-F008 |
| DF-021-E012 | Source citation | Backend | Backend: `main/locker/membership/LockerMembershipNotifier.kt:16-97`; `main/notifications/AppPushNotificationService.kt:974-1022, 1041-1050`; `main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt:228-233` | 2026-12-24 | Yes | DS-196 |
| DF-021-E013 | Source citation | CMS, Backend | CMS: `src/presentation/components/lockers/LockerManagementDashboard.tsx:853-919`; `src/infrastructure/services/locker-subscription.service.ts:229-247`; `src/core/entities/locker-subscription.ts:39-41`. Backend: `main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt:260-291`; `main/locker/dto/SharingLockerDto.kt:247-280` | 2026-12-24 | Yes | DS-196, DR-183, DF-021-F010 |
| DF-021-E014 | Source citation | Backend, Flutter | Backend: `main/locker/membership/LockerMembershipService.kt:648-672`; `main/locker/occupancy/CompartmentReleaseService.kt:17-90`; `main/locker/access/PersonalLockerDoorControlService.kt:265-332`. Mobile: `lib/presentation/screens/lockers_flow/locker_members/locker_members_screen.dart:380-405`; `assets/translations/en.json:3283` | 2026-12-24 | Yes | DS-196, DF-021-F007 |
| DF-021-E015 | Source citation | Backend | Backend: `main/locker/LockerSubscriptionScheduler.kt:13-28`; `main/locker/repo/LockerSharingRepo.kt:212-221`; `main/locker/membership/LockerMembershipService.kt:60-65, 378-413, 731-735` | 2026-12-24 | Yes | DS-196 |

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-005 | Whole flow (blocking). DS-195 (UI-147; DR-129): who may open which doors from the app and what records an opening. DS-196 (UI-147; DR-183): the grant types, who may grant, acceptance, enforcement at the door, revocation, expiry and audit. UI-214. | Every item and the whole flow stay *Notes only*. DF-021-F001, DF-021-F007 and DF-021-F008 depend on the answer. DF-021-F002 and DF-021-F005 contradict rules declared in the code and stand whatever the answer. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-005) | Drafted |
| Q-004 | DS-196 (UI-147; DR-183): credentials of shared members, meaning invitation codes, booking access codes and door access, and what happens to them on removal or expiry. | DS-196 stays *Notes only*. The removal behaviour (bookings and codes kept) follows the answer (DF-021-R05). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-004) | Drafted |
| CF-010 | UI-147 at DS-195 and DS-196: the same help canvas carries the conflicting driver-link and code wording. | Both UI-147 items stay *Notes only*. The sharing decision itself does not depend on it. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-010) | Drafted |

## 12. Findings

### DF-021-F001 · Sharing grants a number of doors or the whole cabinet; the designed choice of particular doors does not exist

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-021 · DS-196 · UI-147 · DR-183 |
| Affected actor | Locker owner; invited member |
| Preconditions | A holder with a subscription opens *Share Lockers* |
| Reproduction steps | Not reproducible at runtime: runtime stops at sign-in (RTB-E014). Source path: *Share Lockers* → *Add a resident* → *Access*. |
| Expected behaviour | Designed (DR-183; DS-196 annotation): "enter phone and select particular doors or Full Access". Approval is pending under Q-005. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the sheet offers *Limited*, a door count from 1 to the cabinet's doors, or *Full*. The app sends BASIC with the count or OWNER. The membership row has no door list. A Limited member holds up to N doors at a time, chosen at booking; a Full member may open any idle usable door. Implemented (declared in the code): "Doors are budgeted per person". The app's own help says "choose how many doors they can use". The completed search found no per-member door list in any layer (DF-021-E007). |
| Evidence IDs | DF-021-E003, DF-021-E006, DF-021-E007 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | A count-based model was built while DR-183 awaits approval under Q-005, so the build and the design text disagree. This is not a defect until Q-005 confirms door-level grants. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | A holder who wants to give a neighbour one particular door cannot; a Limited member may book any free door. |
| Business impact | The offer in the design differs from the product; material based on DR-183 would mislead. |
| Operational impact | Support explains the difference. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide under Q-005 whether door-level grants are needed. If not, update DR-183, the UI-147 help and DS-196 to "a number of doors or full access". If so, add a per-member door list enforced at booking and in door control. |
| Alternatives | Keep count-based grants and add an optional dedicated door per member (Q-005 option D21-O-C). |
| Acceptance criteria | The design text, the help and the build describe the same grant model. If door-level grants are approved, a member can neither book nor open a door outside their list on any endpoint. |
| Retest requirements | On a non-production backend with two fictional customers and a simulated cabinet: grant, booking and door-control attempts per grant type. |
| Shared reference | None |
| Status | Draft |

### DF-021-F002 · The older subscription door-open endpoint lets any accepted member open an idle dedicated door, skipping the role and contents checks of Manage My Lockers

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-021 · DS-195, DS-196 · UI-147 · DR-183, DR-129 |
| Affected actor | A Limited member (actor); the holder and other members whose items are behind the door |
| Preconditions | An active membership. A compartment dedicated to the subscription (its `subscriptionId` is set) with no active booking. A live subscription. Whether deployed cabinets use dedicated compartments is unverified. |
| Reproduction steps | Not reproducible: no backend, and no locker operation (D09). Source path: the older subscription open endpoint on `LockerController` (`/users/{userId}/lockers/{lockerId}/open`) → `requireOpenAccess` → `ownSubscriptionIdFor`. |
| Expected behaviour | Implemented (declared in the code): "Basic members open their reserved doors through the order flow, never idle cabinet doors" (`PersonalLockerDoorAccessPolicy.kt:8`). Manage My Lockers also refuses a door holding another user's personal items or a parcel, and a door with an active order. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the older endpoint uses the caller and checks bookings first: an own live booking opens, and another party's booking refuses. With no booking, `ownSubscriptionIdFor` grants the door when its subscription is among those returned by `findActiveAccessibleSubscriptions`, which covers the holder and every active share. It checks neither the sharing type, the access level, the contents nor the occupancy. The unlock uses an Unrestricted scope, so nothing is counted or recorded. The app calls this endpoint from the gift deposit, QR unlock and gift outgoing screens. A parcel whose locker order the daily job completed has no active booking any more (DF-022-F004). |
| Evidence IDs | DF-021-E004, DF-021-E005 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Two door rules: the personal door policy lives in the new door-control service, and the older compartment check was not aligned with it. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A member the holder limited to bookings can open a dedicated door holding the holder's or another member's items. |
| Business impact | Rating basis: Physical access, so never below High. Contained: the actor must be an accepted member of the subscription, and only dedicated doors are reachable (README 29.2 High b). Door access contradicts the holder's grant; disputes over missing items. |
| Operational impact | No durable record shows who opened the door (DF-021-F008), so disputes cannot be settled from data. |
| Recommendation type | Correct |
| Recommended correction | Apply `PersonalLockerDoorAccessPolicy` and the contents and active-order checks in `ownSubscriptionIdFor`, or send every idle-door open through the door-control service and remove the compartment-owner branch from the older endpoint. |
| Alternatives | Keep the older endpoint for live bookings only. |
| Acceptance criteria | A Limited member is refused on every endpoint for an idle door. A door with another user's personal storage or a parcel is refused to anyone without the booking. |
| Retest requirements | On a non-production backend with a simulated board: holder, Full and Limited attempts on idle, stored and parcel doors through both endpoints. |
| Shared reference | None. The same endpoint serves gift and QR unlock screens (DF-014, DF-015, DF-020); this finding covers only the idle dedicated-door branch for members, and sprint 9 checks those flows for the same branch (reviews README) |
| Status | Draft |

### DF-021-F003 · Subscription cancel and upgrade accept any registered account, so a stranger can end access for the holder and every member, or change the plan without payment

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-021 · DS-195, DS-196 · UI-147 · DR-183 |
| Affected actor | The holder and every member; any registered account as the actor |
| Preconditions | A registered (non-guest) account and the subscription ID. Members receive the ID in the dashboard. `joinable` returns it for any location, and location IDs are listed to any signed-in user. |
| Reproduction steps | Not reproducible: it needs an approved backend. Source path: list locations → `joinable` for a location → `DELETE /api/v1/locker-subscriptions/{subscriptionId}`, or `PUT .../{subscriptionId}/upgrade`. |
| Expected behaviour | Proposed (security baseline): only the holder or an operator may cancel or change the plan, and a plan change follows payment (DF-027 context of Q-002). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: both handlers receive the caller and do not pass it on. Cancel revokes every active share, but not pending invitations, and sends each member a revoked notice from "System". It sets the subscription CANCELLED with the end date now. Door control then refuses everyone, and new bookings stop. The booking cancellation reads a usage table that no live path writes, so existing bookings stay. Upgrade moves the subscription to any plan with a larger capacity without payment, and its response carries the members' names. An operator can restore the status through the admin-only status API (CMS *User Subscriptions*). Revoked members must then be invited and must accept again. |
| Evidence IDs | DF-021-E008, DF-021-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The older controller handlers were never bound to the caller (SYS-F013). |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The holder and members lose door control and booking without warning, apart from a notice from "System". Items behind idle doors are stranded until an operator restores the subscription. |
| Business impact | Rating basis: The plan changes with no payment and no preventive control (README 29.2 Critical b). Cancellation denies locker access to the holder and every member, is reachable by any registered account without an unusual chain, and is only partly recoverable by an operator. Lost plan revenue and lost trust; every subscription at every location can be cancelled. |
| Operational impact | Each occurrence needs an operator to restore the status and end date, and every member to be re-invited. |
| Recommendation type | Correct |
| Recommended correction | Bind both handlers to the caller and allow only the holder, with operators on admin routes. Make a plan change wait for confirmed payment. Stop returning member names. |
| Alternatives | Retire the older handlers in favour of the request-based lifecycle of DF-027. |
| Acceptance criteria | A non-holder receives 403. A holder's plan change takes effect only after payment. |
| Retest requirements | Two fictional customers and an operator on a non-production backend: cross-account cancel and upgrade attempts. |
| Shared reference | SYS-F013 |
| Status | Draft |

### DF-021-F004 · A manager can write any membership status, activating a pending, declined or removed membership without acceptance and bypassing the member limit and door budget

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-021 · DS-196 · UI-147 · DR-183 |
| Affected actor | The holder or an elevated member (actor); the invited person (affected) |
| Preconditions | The actor can manage members; a membership row exists in any status |
| Reproduction steps | Not reproducible. Source path: `PATCH /api/v1/locker-subscriptions/members/{sharingId}` with `sharingStatus` ACTIVE, or the older sharing update. |
| Expected behaviour | Implemented (declared in the code): an invitation becomes active through the invitee's acceptance, and seats and doors are granted within the member limit and door budget (`createSharing`, `acceptInvitation`). Proposed (platform practice): an explicit transition table. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `updateMember` writes the requested status with no transition rule and no re-check of the limit or the budget ([`sharingStatus` LockerMembershipService.kt:641](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L641)). The older `updateSharing` does the same. Its permission check counts a pending invitee with an elevated level as a manager ([`hasManageSharingPermission` EnhancedLockerSubscriptionServiceImpl.kt:623-626](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/EnhancedLockerSubscriptionServiceImpl.kt#L623-L626)). A revoked, expired or declined row set to ACTIVE becomes a member who never accepted, with no acceptance time. The app never sends a status, so this needs a direct API call. |
| Evidence IDs | DF-021-E006, DF-021-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The update body exposes the status as a free field, and no state machine exists. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A person who declined or was removed can be made a member without consent; they receive only "Your access to the locker was updated." |
| Business impact | Rating basis: An access and consent defect, contained to an authenticated actor managing their own subscription (README 29.2 High b); it also bypasses the plan's member limit. The plan's member limit, a paid entitlement, can be exceeded. |
| Operational impact | Rows no longer reflect consent; support cannot tell whether a member accepted. |
| Recommendation type | Correct |
| Recommended correction | Remove the status from the update body, or allow only suspend and resume by the holder with the limit and budget re-checked. Count only active rows in `hasManageSharingPermission`. |
| Alternatives | Separate suspend and resume actions with their own rules. |
| Acceptance criteria | Setting ACTIVE on a pending, revoked or expired row is refused. A pending invitee cannot manage members. |
| Retest requirements | Non-production backend: status writes from the holder, a manager and a pending invitee. |
| Shared reference | None |
| Status | Draft |

### DF-021-F005 · A manager who is not the holder can invite at elevated access, contrary to the declared rule that only the holder grants it

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-021 · DS-196 · UI-147 · DR-183 |
| Affected actor | An active member with MANAGE_SHARING or FULL_OWNER (actor); the holder |
| Preconditions | Such a member exists. Only the holder or an operator can create one, through the API; the app never does. |
| Reproduction steps | Not reproducible. Source path: `POST /api/v1/locker-subscriptions/{subscriptionId}/members` with level FULL_OWNER or MANAGE_SHARING, or type OWNER. |
| Expected behaviour | Implemented (declared in the code): "Only the holder (or an operator) may promote someone to manage the cabinet — a manager must not be able to mint peers" (`LockerMembershipService.kt:630-631`). The same rule guards limiting a co-owner (lines 581-582). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `inviteMember` checks only that the caller can manage members, and `createSharing` stores the requested level and type unchanged. A manager can therefore create co-managers, who can invite and remove, and Full members, who control idle doors. The same elevation is refused on update. |
| Evidence IDs | DF-021-E006 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The holder-only rule exists in `updateMember` but not on the invite path. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The holder loses control over who may open idle doors and manage members. |
| Business impact | Rating basis: Physical access, so never below High. Contained: an elevated member must exist first (README 29.2 High b). Membership grows beyond the holder's intent, within the plan limit. |
| Operational impact | Support cannot tell from the data who authorised a grant. |
| Recommendation type | Correct |
| Recommended correction | On invite, apply the holder-or-operator rule to any level other than BASIC_ACCESS and to type OWNER. |
| Alternatives | Let managers invite Limited members only. |
| Acceptance criteria | A non-holder manager inviting at an elevated level or as OWNER is refused. |
| Retest requirements | Non-production backend: invites by the holder, a manager and an operator at each level. |
| Shared reference | None |
| Status | Draft |

### DF-021-F006 · The locker dashboard returns e-mail addresses across the membership, including people who declined or were removed, and members receive the holder's e-mail

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-021 · DS-195, DS-196 · UI-147, UI-214 · DR-183 |
| Affected actor | Invited people and members (data subjects); holders and members (recipients) |
| Preconditions | A holder, with a subscription in any status, invites a number that belongs to a registered account |
| Reproduction steps | Not reproducible. Source path: invite a registered number → `GET /api/v1/locker-dashboard/user/{id}` → `familyMembers`. |
| Expected behaviour | Proposed (security baseline): the dashboard returns only what the screens need, as the members list does. Implemented (declared in the code): the membership view masks phone numbers. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `getFamilyMembers` returns every membership row of every subscription the caller owns, in any status, with the person's name and full e-mail. `getSharedSubscriptions` returns the holder's name and e-mail to each active member. An invitation needs no live subscription, and any signed-in user can create a subscription (DF-027-F005). A phone number can therefore be turned into a name and an e-mail address. The target receives an invitation push, and a declined or removed row keeps the e-mail visible. |
| Evidence IDs | DF-021-E006, DF-021-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The dashboard data predates the masked membership view and was not reduced. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | People who declined or were removed stay exposed to the holder, and every member receives the holder's e-mail. |
| Business impact | Rating basis: Personal data across accounts, so never below High. One level below Critical: the lookup needs a holder acting within their own subscription, is throttled by the member limit and notifies the target. Privacy exposure; the legal position was not assessed. |
| Operational impact | None directly. |
| Recommendation type | Correct |
| Recommended correction | Remove or mask e-mail in both responses, and return only pending and active rows. |
| Alternatives | Show e-mail to operators only. |
| Acceptance criteria | No dashboard response carries another person's full e-mail. Declined and removed people disappear from the holder's view. |
| Retest requirements | Two fictional customers on a non-production backend: invite, decline, remove, and inspect both dashboards. |
| Shared reference | None |
| Status | Draft |

### DF-021-F007 · A removed Full member cannot collect items they stored, although the removal dialog says they can, and the holder is refused too

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-021 · DS-195, DS-196 · UI-147 |
| Affected actor | A removed Full member; the holder |
| Preconditions | An active Full member opened an idle door and left items, so the door recorded personal storage for them. The holder then removes the member. |
| Reproduction steps | Not reproducible: no locker operations (D09). |
| Expected behaviour | Implemented (app copy): "{name} will no longer be able to book a door here. Anything already in a locker stays theirs to collect." ([`locker_member_remove_body` en.json:3283](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3283)). Implemented (declared in the code): removal keeps bookings so that a parcel is not stranded. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: after removal the person has no role, so door control refuses them. The holder is refused with HELD_BY_ANOTHER_USER because the contents are another user's personal storage ([`decide` PersonalLockerDoorControlService.kt:265-332](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/PersonalLockerDoorControlService.kt#L265-L332)). Items in booked doors stay collectable through the order flow; items behind idle doors do not. A manager can mark the door empty ([`releaseForUser` CompartmentReleaseService.kt:17-90](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/occupancy/CompartmentReleaseService.kt#L17-L90)), and an operator can open it from the console. |
| Evidence IDs | DF-021-E004, DF-021-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Revocation was designed around bookings; personal storage behind idle doors was not considered. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The removed member is told their items stay theirs but cannot open the door. |
| Business impact | Rating basis: The door fails to open for the right party. Recovery needs the holder's release or an operator (README 29.2 High c). Disputes between neighbours, with the platform in the middle. |
| Operational impact | Each case needs the holder or an operator. |
| Recommendation type | Correct |
| Recommended correction | Give a removed member collection-only access to doors holding their own stored items for a grace period set by product (Q-005), and align the dialog copy. |
| Alternatives | Block removal until the member's stored items are collected, or hand the items to the holder's custody with a notice. |
| Acceptance criteria | A removed member can open only doors holding their own items, within the grace period. The dialog describes the actual rule. |
| Retest requirements | Simulated cabinet on a non-production backend: store, remove, then collection attempts by the ex-member and the holder. |
| Shared reference | None |
| Status | Draft |

### DF-021-F008 · Self-service door openings by holders and members leave no durable record

| Field | Value |
|---|---|
| Category | Operational Gap |
| Affected flow, steps, screens and rules | DF-021 · DS-195 · UI-147 · DR-129 |
| Affected actor | Holder, members, support and operations |
| Preconditions | A door is opened through Manage My Lockers, or through the older endpoint for a dedicated door |
| Reproduction steps | Not reproducible: no locker operations (D09). |
| Expected behaviour | Not designed: Q-005 asks which proof confirms deposit, collection and transfer. Proposed (security baseline): each opening records who, when, which door, through which path and with which result. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: both paths open with an Unrestricted scope. The door-opening guard returns without writing `locker_door_openings`, which records delivery legs only ([`claim` LockerDoorOpenGuard.kt:68-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpenGuard.kt#L68-L91)). The only trace is an application log line. The opened-by marker lives in memory for 30 minutes. The completed search found no other access log (DF-021-E011). Implemented (declared in the code): the operator override is "audited on its own trail"; this was not verified. |
| Evidence IDs | DF-021-E011 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The opening record was built for once-per-leg delivery control. Self-service opens were excluded from counting, and therefore from recording. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A holder cannot see who opened a shared door. |
| Business impact | Disputes about missing items cannot be resolved from data. |
| Operational impact | Support depends on application logs, whose retention is configured and was not read. |
| Recommendation type | Implement |
| Recommended correction | Record Unrestricted openings (actor, role, path, time, result) in the opening table or a sibling, and show a door history to the holder and in the CMS. |
| Alternatives | Structured log shipping with a set retention. |
| Acceptance criteria | Every successful or refused self-service open has a record, and the holder sees their cabinet's history. |
| Retest requirements | Simulated cabinet: opens by the holder and a Full member, then the history check. |
| Shared reference | SYS-F021. Flow-specific impact: self-service openings by holders and members of shared lockers |
| Status | Draft |

### DF-021-F009 · *Share Lockers* opens only the first owned locker

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-021 · DS-196 · UI-147 |
| Affected actor | A holder with lockers at more than one location |
| Preconditions | Two or more owned subscriptions, one per location |
| Reproduction steps | Not reproducible: runtime stops at sign-in (RTB-E014). |
| Expected behaviour | Not designed. Proposed: the holder chooses which locker to share. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: both entries take the first owned subscription ([`onShareLockers` manage_my_lockers_screen.dart:231-245](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/manage_my_lockers/manage_my_lockers_screen.dart#L231-L245); [`onSharedAccessTap` locker_dashboard_screen.dart:393-408](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/lockers_flow/locker_dashboard/locker_dashboard_screen.dart#L393-L408)). The dashboard returns every owned subscription in any status, in repository order, so the first may be an ended one. |
| Evidence IDs | DF-021-E001, DF-021-E004 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The entry assumes one locker per holder. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A holder cannot share their second locker from the app. |
| Business impact | Limited to holders with several lockers. |
| Operational impact | Support requests from multi-locker holders. |
| Recommendation type | Correct |
| Recommended correction | Put a share entry on each location card, or show a locker picker. |
| Alternatives | Open the most recent live subscription. |
| Acceptance criteria | Each owned live locker can be shared from the app. |
| Retest requirements | A fictional holder with two test lockers. |
| Shared reference | None |
| Status | Draft |

### DF-021-F010 · The CMS share form cannot add a member for an operator

| Field | Value |
|---|---|
| Category | API Contract Mismatch |
| Affected flow, steps, screens and rules | DF-021 · DS-196 · DR-183 |
| Affected actor | Operations administrator |
| Preconditions | An operator uses the locker management dashboard in the CMS snapshot |
| Reproduction steps | Not reproducible: no CMS or backend environment. |
| Expected behaviour | Implemented (declared in the code): operators may act wherever a holder can, because in a residential deployment nobody in the building holds the subscription in their own name (`LockerMembershipController.kt:24-33`). The share path notes that "the admin console posts to `/{id}/members`" (`EnhancedLockerSubscriptionServiceImpl.kt:267`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the CMS requires an e-mail and has no phone field. It posts to `/{id}/share` and sets the level `FULL_ACCESS` for OWNER sharing ([`handleShareSubscription` LockerManagementDashboard.tsx:853-919](../../local/source/3lababee-cms-portal-only/src/presentation/components/lockers/LockerManagementDashboard.tsx#L853-L919)). The share path treats the caller as an ordinary user, so an operator who does not hold the subscription is refused. `FULL_ACCESS` is not a server level; the server's levels are BASIC_ACCESS, MANAGE_SHARING and FULL_OWNER ([`AccessLevel` SharingLockerEnums.kt:40-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/SharingLockerEnums.kt#L40-L44), DF-021-E007), while the CMS type declares only BASIC_ACCESS and FULL_ACCESS ([`AccessLevel` locker-subscription.ts:39-41](../../local/source/3lababee-cms-portal-only/src/core/entities/locker-subscription.ts#L39-L41)). The CMS status type includes ACCEPTED and REJECTED, which the server does not use. The CMS has no member list, removal or door history (SYS-F004). |
| Evidence IDs | DF-021-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The CMS snapshot (D08) predates the membership API. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Residents of operator-held cabinets cannot be added from the console. |
| Business impact | The declared residential model cannot be run from the CMS. |
| Operational impact | Operators need direct API access. |
| Recommendation type | Correct |
| Recommended correction | Point the CMS at `/{id}/members` with phone or e-mail and the server's values, and add member list and removal pages. |
| Alternatives | Retire the CMS share form until the membership pages exist. |
| Acceptance criteria | An operator adds, lists and removes members of an operator-held cabinet from the CMS. |
| Retest requirements | A test operator on a non-production CMS and backend. |
| Shared reference | SYS-F004 (absent pages) |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-021-R01 | B. Product | Requires Product Decision | Decide the grant model under Q-005. Proposed for the first release: *Limited* is N doors at a time and *Full* is idle doors without member management; only the holder grants; acceptance is required. Decide whether join requests and e-mail invitations stay. | DF-021-F001, DF-021-F005 (DF-021-E003, DF-021-E006, DF-021-E007, DF-021-E009) | Yes: Q-005 |
| DF-021-R02 | D. Technical | Correct | One idle-door policy on every endpoint; remove the compartment-owner branch from the older open endpoint. | DF-021-F002 (DF-021-E004, DF-021-E005) | No |
| DF-021-R03 | D. Technical | Correct | Bind cancel and upgrade to the holder; add a membership state machine; apply grant rules on invite; reduce the dashboard data. | DF-021-F003, DF-021-F004, DF-021-F005, DF-021-F006 (DF-021-E006, DF-021-E008, DF-021-E010) | No |
| DF-021-R04 | E. Operational | Implement | Record every self-service opening and show a door history to the holder; add a CMS membership page on the admin-aware API. | DF-021-F008, DF-021-F010 (DF-021-E011, DF-021-E013) | No |
| DF-021-R05 | C. UI/UX | Requires Product Decision | Revocation and expiry policy: what ends at once, what becomes collection-only and for how long, and what happens to bookings with and without a parcel. Align the dialog and push copy, in the member's language. | DF-021-F007, NS-10, NS-20 (DF-021-E004, DF-021-E012, DF-021-E014) | Yes: Q-005, Q-004 |
| DF-021-R06 | F. Improvement | Correct | A share entry per locker, and a *Leave this locker* action for members, which the API already allows. | DF-021-F009, NS-13 (DF-021-E001, DF-021-E003, DF-021-E006) | No |

### DF-021-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the holder shares by phone as *Limited* (N doors at a time) or *Full* (any idle door). Elevated levels exist through the API, and a manager can grant them. Join requests are approved without the holder. Idle doors are guarded by two different rules. Openings leave no record. Removal keeps bookings and strands stored items. |
| Intended behaviour | Designed (DR-183): share by phone, selecting particular doors or Full Access. Recipient acceptance is off-screen. Q-005 is open. |
| Identified problem | The grant model, its enforcement and its revocation are not authorized, and the build diverges from DR-183 and from its own declared rules (DF-021-F001, F002, F004, F005, F007, F008). |
| Supporting evidence (IDs) | DF-021-E003, DF-021-E004, DF-021-E005, DF-021-E006, DF-021-E007, DF-021-E011, DF-021-E014 |
| Root cause | Sharing was built ahead of the product decision, and older paths were not aligned. |
| User impact | Holders cannot rely on the grant they chose; removed members may lose access to their own items. |
| Business impact | Live access cannot be assigned until the model is approved (the flow is blocked). |
| Operational impact | Disputes cannot be resolved without opening records. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: *Limited* means N doors at a time, chosen at booking. *Full* means any idle usable door, without member management. Only the holder or an operator grants *Full* or management. Every grant needs the invitee's acceptance. One door policy applies on every endpoint. Removal and expiry end idle-door control and new bookings at once and cancel bookings without a parcel. Doors holding a parcel or the person's stored items stay collection-only for a grace period set by product. Every opening is recorded and visible to the holder and operations. Notices use the member's language. |
| Alternatives, with advantages and disadvantages | Door-level grants (Q-005 option D21-O-B): match DR-183 literally; large change across data, booking, door control and UI; less flexible use of doors. An optional dedicated door per member (D21-O-C): privacy where needed; moderate change. |
| Dependencies and implementation considerations | Q-005 and Q-004 decisions. DF-021-R02 and R03 corrections first. A grace period value from product. CMS pages (SYS-F004). |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: one approved model with enforcement and records lets access be assigned live and reduces access disputes. Proposed measurement: support contacts about shared-locker access per month, and the share of disputes resolved from opening records. |
| Acceptance and retest criteria | Each grant type behaves identically on every endpoint in a simulated cabinet. Removal and expiry follow the approved rule. Every opening has a record. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product or commercial) |

As-Is:

```mermaid
flowchart LR
  A["Holder: phone + Limited N or Full"] --> B["Invite accepted or join approved"]
  B --> C["Manage My Lockers: role and contents checked"]
  B --> D["Older open endpoint: any member, no contents check"]
  C --> E["Opening: log line only"]
  D --> E
  B --> F["Removal: bookings kept; stored items stranded"]
```

To-Be (Proposed):

```mermaid
flowchart LR
  A["Holder grants Limited N or Full; only holder grants Full"] --> B["Invitee accepts"]
  B --> C["One door policy on every endpoint"]
  C --> D["Opening recorded; history for holder and operations"]
  B --> E["Removal or expiry"]
  E --> F["Idle doors and new bookings end at once"]
  E --> G["Empty bookings cancelled"]
  E --> H["Parcel or own items: collection-only for a grace period"]
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-021 (whole flow) | Notes only | Unverified | Partially Collected | DF-021-E001, DF-021-E003, DF-021-E004, DF-021-E006, DF-021-E007 | Blocked by Q-005: authorize door-level and full-access grants, enforcement and revocation before assigning live access. In the source, an owner shares by phone with a number of doors (*Limited*) or the whole cabinet (*Full*); particular doors cannot be chosen. Build 19 was not observed past sign-in. |
| `DF-021/DS-195` | Approve | Unverified | Partially Collected | DF-021-E001, DF-021-E002, DF-021-E004, DF-021-E005, DF-021-E011 | In the source, Manage My Lockers shows each door with actions decided by the server. The holder and Full members can open idle doors; Limited members cannot. An older endpoint skips these checks, and openings are not recorded. Waits for Q-005. |
| `DF-021/DS-195/UI-147` | Notes only | Unverified | Partially Collected | DF-021-E001, DF-021-E002 | The help is built as two help sheets, the dashboard and Manage My Lockers; the door text matches DR-129. Waits for Q-005 and CF-010. |
| `DF-021/DS-196` | Notes only | Unverified | Partially Collected | DF-021-E001, DF-021-E003, DF-021-E006, DF-021-E007, DF-021-E008, DF-021-E009, DF-021-E010, DF-021-E012, DF-021-E013, DF-021-E014, DF-021-E015 | In the source, the owner enters a registered phone number and chooses *Limited* (N doors) or *Full*. The invitee must accept within seven days. Removal keeps existing bookings. Grants, revocation and credentials wait for Q-005 and Q-004. |
| `DF-021/DS-196/UI-147` | Notes only | Unverified | Partially Collected | DF-021-E001, DF-021-E003, DF-021-E007 | The help says "choose how many doors they can use", which matches the build but not "particular doors". Waits for Q-005. |
| `DF-021/UI-214` | Approve | Unverified | Partially Collected | DF-021-E002, DF-021-E004 | Related overview with no step; its navigation endpoint is undefined in the design. The closest implementation is the Manage My Lockers overview. No visual comparison (Figma unavailable). |
| `DF-021/DR-183` | Notes only | Partial Match | Partially Collected | DF-021-E003, DF-021-E004, DF-021-E005, DF-021-E006, DF-021-E007 | Sharing by phone and Full Access exist in the source. "Specific doors" is replaced by a number of doors. The rule's approval waits for Q-005. |
| `DF-021/DR-129` | Notes only | Unverified | Partially Collected | DF-021-E001, DF-021-E002, DF-021-E004 | The Manage My Lockers help describes *Open*, *Close* and *Check door*. Who may open which doors is open under Q-005. |

## 15. Remaining limitations

- No DF-021 screen was reached in build 19. The app has no guest entry, and the emulator has no backend or test account, so runtime stopped at sign-in (RTB-E014). Every assessment is source-derived and stays *Unverified* until a non-production backend and fictional accounts exist.
- Locker operations are excluded (D09). Door control, the older open endpoint, personal storage and board states were read in the source only; no hardware behaviour is claimed.
- Figma is unavailable (D06). UI-147 and UI-214 are known only from handoff titles and descriptions; no visual equivalence is claimed.
- The source declares build 16, and equivalence with build 19 is not assumed (D07).
- Configuration, plan data and deployed data were not read. Unknown: the plans' member limits and capacities, whether cabinets use dedicated compartments, push templates per locale, log retention, request timeouts, and whether the unique key on `locker_sharing` exists (the base table is not created in Flyway, SYS-F003).
- Not traced: how bookings made by members are completed or cancelled after removal or expiry in the reservation lifecycle (DF-007), and the device gateway's own logging.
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
| Export check (exported count equals approved items) | 8 of 8 flow items and 3 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-021 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:56.622Z) |
| Native submission status | Submitted in the explorer and exported natively; 11 records in the flow export |
| Expected scoped decision items | 8 |
| Submitted scoped decision items | 8 |
| Approved count | 2 |
| Rejected count | 0 |
| Notes-only count | 6 |
| Linked questions answered | 2 (Q-004, Q-005) |
| Linked conflicts answered | 1 (CF-010) |
| Missing review items | 0 |
| Pending management decisions | CF-010, Q-004, Q-005 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `fcff38d4d1a94db3a4b3c3128a6b48e58c3262a676e31b19628aa39b09274f12`) |

### Submission summary

- **Overall engineering assessment.** DF-021 lets a locker owner view status, orders and door actions, and share access with another person by phone, either for particular doors or with Full Access. The build 16 source presents locker status in Manage My Lockers and shares by phone with a number of doors ("Limited") or the whole cabinet ("Full"), with acceptance required within seven days. Viewing status and the locker overview are approved as designed; every sharing and door-authority item waits for Q-005.
- **Main strengths.** door actions are decided by the server for each role, the member limit and door budget are enforced on invitation, and Limited members cannot open idle doors from Manage My Lockers.
- **Main concerns.** particular doors cannot be chosen (DF-021-F001); an older door-open endpoint skips the role and contents checks (DF-021-F002); subscription cancel and upgrade accept any registered account (DF-021-F003, Critical); a manager can write any membership status (DF-021-F004), and a manager who is not the holder can invite at elevated access (DF-021-F005); the dashboard returns e-mail addresses across the membership (DF-021-F006); a removed Full member cannot collect stored items (DF-021-F007); self-service openings leave no durable record (DF-021-F008); "Share Lockers" opens only the first owned locker (DF-021-F009); and the CMS share form cannot add a member for an operator (DF-021-F010).
- **Remaining implementation risks.** nothing past sign-in was observed in build 19, build 19 equivalence is unproven, and the deployment of dedicated compartments was not verified.
- **Remaining business decisions.** Q-005 governs the whole flow: grant types, who may grant, enforcement at the door, revocation, expiry and audit. Q-004 covers shared members' credentials, and CF-010 the wording on the shared help canvas.
- **Recommended improvements.** keep the flow at Notes only until Q-005 is decided. Correct DF-021-F003 immediately, and DF-021-F002, DF-021-F004, DF-021-F005 and DF-021-F006 before any live sharing, whatever Q-005 decides; then retest with fictional holder and member accounts on a non-production backend.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 2 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-021/DS-195` | Notes only | Approve | Presenting status, orders and the server-decided actions does not depend on Q-005, which sets the action set per role; the door-control defects are implementation gaps. |
| `DF-021/UI-214` | Notes only | Approve | Presenting locker status is within the ticket scope and does not depend on Q-005, and the same overview is approved in DF-031 as UI-246, so a verdict on the screen role is possible. |
