# DF-011 · Join by vendor invitation: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a person whom a vendor invited become that vendor's delivery captain. The person verifies the invited number, creates a password, and submits a profile and the required documents. |
| Main users | Invited captains: people with no account, or with an existing customer or vendor account. The inviting vendor sees the result in DF-010. |
| Current implementation | The SMS carries a web link to a landing page, which opens an app deep link. The app runs a four-page wizard: welcome, verify digits, password, and profile with documents. The wizard calls public endpoints whose only credential is the invitation token. The account is created at step 2, submission activates the captain at once, and files go to the public uploads area. |
| Main observations | Observed: build 19 opens the wizard straight from the link, before onboarding or sign-in. Offline, it shows only a network message and *Retry*. Source-derived: the server does not require the phone check, the link never expires, and the link can re-set the new account's password until submission. Required documents are enforced only by the app, nobody reviews them, and they are publicly served. Activation also re-enables an account that an administrator deactivated. |
| Evidence limitations | Only the offline entry state was observed: one screenshot, in English. Token validation, the four steps and activation need an approved non-production backend and a genuine test invitation. Figma is unavailable (D06). The source declares build 16; equivalence with build 19 is not assumed (D07). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 14 Approve, 0 Reject, 24 Notes only; whole flow Notes only. Draft before revalidation: Built end to end in the source and reachable from the link. Implementation: Partial Match. The app follows the designed steps, but the server enforces neither the step order nor the required documents, and a fresh activation ends at sign-in. Design: Notes only until Q-011 (review and activation authority), Q-024 and CF-013 are decided. Eight findings: four High (F002, F003, F005, F006), two Medium (F001, F004) and two Low (F007, F008). |
| Draft status | Review Draft Complete, Static Assessment Complete, Runtime Partially Verified, Awaiting Mahmoud Approval |
| Coverage | Steps 8/8 · screen-at-step items 20/20 · rules 10/10 · acceptance criteria 3/3 · linked Q 2 · linked CF 1 · findings 8 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-011 · Join by vendor invitation |
| Domain | Delivery operations |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-011 · `local/workbooks/DF-011.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-011) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Join by vendor invitation. |
| Business area | Delivery operations |
| Actors | Primary: Captain · others: none |
| Trigger | Open the vendor invitation link. |
| Preconditions | The vendor has registered the invited mobile number. |
| Inputs | Not stated in the ticket. Implemented: the invitation link and its token, the last four digits of the invited number, a new password with confirmation (or the existing account's password), a profile photo, a full name, a vehicle type, a plate number and photos of three documents. |
| Outputs | Not stated in the ticket. Implemented: an app account with phone sign-in (created, linked or revived), an ACTIVE captain membership on the inviting vendor's team, stored profile and document files, and the vendor's roster entry changing from Pending Activation to Active. |
| Completion condition | The captain submits the profile and documents. Activation authority and its timing require a decision. Implemented: submission activates the captain immediately, with no review (DF-011-F005). |
| Upstream dependencies | DF-010 (linking steps DS-105, DS-107). This review relies on DF-010, drafted in parallel, for how the token is created, sent, re-sent and revoked. Here the token is described from the accepting side. |
| Downstream handoffs | None. Implemented: after activation and sign-in, the captain lands in the captain shell used by DF-012 and DF-013. |
| Blocking decision | Branch · Q-011 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-108 presents a masked phone number and four input positions. | Source: step 1 shows the registered number, masked by the server, and four single-digit boxes. Not observed: offline, build 19 stopped at the load error before the welcome screen. To verify: open a genuine test invitation on the non-production backend. | Partially Collected | DF-011-E005, DF-011-E010 |
| AC-2 | DS-110 has an inline failure message. | Source: a failed check shows *Failed to Verify please try again* under the boxes on the same screen. Not observed. To verify: enter wrong digits for a test invitation. | Partially Collected | DF-011-E005 |
| AC-3 | DS-113–DS-114 present profile and required document fields. | Source: step 3 has photo, name, masked phone, vehicle type, plate and three document cards marked *Required*. *Done* waits for the three documents and a vehicle type. Not observed. To verify: reach step 3 with a test invitation. | Partially Collected | DF-011-E007 |

### Current journey (As-Is)

The SMS link opens a landing page, which hands the token to the app. *Observed*: the app opens the activation wizard ahead of onboarding and sign-in. *Implemented*: the wizard loads the invitation, and the welcome page names the vendor. *Get Started* opens step 1, where the captain types the last four digits of the invited number. A success banner then moves the wizard to step 2. At step 2 the captain creates a password, or confirms the existing account's password, and the server creates or links the account. Step 3 takes the profile and three documents, and *Done* activates the captain at once. A fresh wizard then opens sign-in. A captain who stopped after step 2 can sign in and resume at step 3.

```mermaid
flowchart LR
  L["SMS web link /activate/{token}"] --> P["Landing page (format check)"]
  P --> D["App deep link"]
  D --> E{"Invitation loads?"}
  E -- "no: offline, invalid or used" --> X["Error view: message + Retry only (Observed offline)"]
  E -- yes --> W["Welcome UI-087"]
  W -- "Get Started" --> V["Step 1: last 4 digits UI-088/089"]
  V -- "wrong" --> VF["Inline: Failed to Verify UI-090"]
  V -- "right" --> VS["Banner: Phone Verified UI-091"] --> PW["Step 2: password UI-092 (account created)"]
  PW --> PR["Step 3: profile + documents UI-093"]
  PR -- Done --> A["ACTIVE at once, no review"]
  A -- "fresh wizard" --> S["Sign-in"] --> H["Captain dashboard UI-094"]
  A -- "resumed wizard" --> H
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-107 · Open the link in the invitation

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Open the link in the invitation |
| Expected system response (Designed) | Invitation message → Captain welcome (Depicted states • transition inferred) |
| Observed in build 19 | Observed in session 2, in English with the network isolated. A cold start through the custom-scheme activation link, carrying a placeholder token, opened the activation screen directly. No introduction, language sheet or sign-in screen appeared above it. The screen showed *Can't reach the server. Check your connection and try again.* and *Retry* (DF-011-E001). The welcome screen was not reached, because it needs the invitation from the server. RTB-E027 records the view intent, and shows that the app-links plugin wrote the full link to the device log. |
| Source-derived behaviour (Implemented) | Implemented: the SMS from DF-010 carries `{public base}/activate/{token}`. The landing page checks the token format and redirects to the custom-scheme link. Android routes the custom schemes and the `/activate` path to the app. The handler extracts the token and keeps it in memory. A signed-out cold start puts sign-in underneath and pushes the wizard, whether or not onboarding is complete. A running app pushes the wizard directly and ignores a repeat tap while the same wizard is open. The wizard loads the vendor name, captain name, masked phone and status from a public endpoint (DF-011-E003, DF-011-E004, DF-011-E009). |
| Source-derived reading | Consistent |
| Next state | Welcome (UI-087) once the invitation loads; the error view if loading fails |
| Alternative branches | Implemented: a courier already active on another team is added by the second vendor directly, with no link (DF-010). A pending invitation whose number was later activated elsewhere shows a single *Join* confirmation instead of the steps. A signed-in captain with an unfinished profile resumes at step 3 from sign-in. |
| Error scenarios | Offline: observed, *Retry* is the only action (DF-011-F007). Source-derived: an invalid, used or withdrawn link gives the same view, with the server's English message *This invitation link is invalid or has expired* and *Retry* (DF-011-F007). The link has no expiry (DF-011-F002). |
| Screens | UI-086, UI-087 |
| Rules | DR-090 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-011-E001, DF-011-E002, DF-011-E003, DF-011-E004, DF-011-E009 |
| Findings | DF-011-F002, DF-011-F007 |
| Outstanding questions | Q-011: which entry routes are allowed for captains (DR-090). Q-024: invitation content and lifetime. |

### DS-108 · Get Started

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Get Started — Invited captain |
| Expected system response (Designed) | Captain welcome → Verify your Number (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: offline, the wizard stopped at the load error |
| Source-derived behaviour (Implemented) | Implemented: *Get Started* moves to step 1 and starts a 45-second countdown. Step 1 shows *Step 1 of 3* and the instruction *Enter the last 4 digits of the mobile number registered by your vendor*. It also shows the registered number, masked by the server, and four digit boxes kept left to right in Arabic too (DF-011-E005). The server mask shows the country code and every digit except the last four (DF-011-E010). |
| Source-derived reading | Consistent |
| Next state | Step 1, empty (UI-088) |
| Alternative branches | The back chevron returns to the welcome page. System Back on the welcome page leaves to the sign-in screen underneath (not observed). |
| Error scenarios | None at this step: no network call |
| Screens | UI-087, UI-088 |
| Rules | DR-090, DR-091 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-011-E004, DF-011-E005, DF-011-E010 |
| Findings | — |
| Outstanding questions | CF-013: registered digits or a new code. Q-024: how much of the number to mask. |

### DS-109 · Enter the four digits

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Enter the four digits — Step 1 |
| Expected system response (Designed) | Verify your Number → Four digits entered (Depicted states • transition inferred) |
| Observed in build 19 | Not observed |
| Source-derived behaviour (Implemented) | Implemented: the boxes accept digits only and move focus as the captain types. *Continue* is enabled at four digits. Under the boxes, *Didn't receive the code?* counts down *resend in 00:45*, then offers a *Retry* text button. That button clears the boxes and restarts the countdown; no code is sent and no API is called (DF-011-E005). |
| Source-derived reading | Partly consistent |
| Next state | Four digits entered (UI-089) |
| Alternative branches | None |
| Error scenarios | None at this step. The resend control suggests a code that does not exist (CF-013). |
| Screens | UI-088, UI-089 |
| Rules | DR-091 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-011-E005 |
| Findings | — |
| Outstanding questions | CF-013 |

### DS-110 · Continue

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Continue — Verification fails — message on the same screen |
| Expected system response (Designed) | Four digits entered → Failed to Verify (Canvas annotation) |
| Observed in build 19 | Not observed |
| Source-derived behaviour (Implemented) | Implemented: *Continue* posts the digits. Any failure shows the inline banner *Failed to Verify please try again* and keeps the captain on step 1, and editing a box clears the banner. The failure may be wrong digits, an invalid link, a server error or a network error (DF-011-E005). Server: wrong digits return 400 with the same text. Nothing limits the number of attempts (DF-011-E009, DF-011-E010). |
| Source-derived reading | Consistent |
| Next state | Step 1 with the failure message (UI-090); the captain may retry |
| Alternative branches | Retry with other digits |
| Error scenarios | A lost connection is also reported as a failed verification. There is no attempt limit, and the four digits have 10,000 combinations (DF-011-F001). |
| Screens | UI-089, UI-090 |
| Rules | DR-092, DR-164 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-011-E005, DF-011-E009, DF-011-E010 |
| Findings | DF-011-F001 |
| Outstanding questions | Q-011: retry limits for the inline message (DR-092) |

### DS-111 · Continue

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Continue — Verified — sent as a notification |
| Expected system response (Designed) | Four digits entered → Phone Verified (Canvas annotation) |
| Observed in build 19 | Not observed |
| Source-derived behaviour (Implemented) | Implemented: on success, the banner *Phone Verified! Your phone number has been successfully verified.* shows for 0.9 seconds and the wizard moves on by itself. No push, SMS or in-app notification is sent; the search is recorded in DF-011-E017 (DF-011-E005). |
| Source-derived reading | Partly consistent |
| Next state | Step 2 (UI-092), without a tap |
| Alternative branches | None |
| Error scenarios | None |
| Screens | UI-089, UI-091 |
| Rules | DR-092, DR-164 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-011-E005, DF-011-E017 |
| Findings | — |
| Outstanding questions | Q-024: whether "sent as a notification" means the in-screen message or a push (DR-164) |

### DS-112 · Proceed

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Proceed — Verified • Verification succeeds |
| Expected system response (Designed) | Four digits entered → Create Password (Depicted states • transition inferred) |
| Observed in build 19 | Not observed |
| Source-derived behaviour (Implemented) | Implemented in the app: the password step opens only after a successful check, automatically, with no *Proceed* tap (DF-011-E005, DF-011-E006). Implemented on the server: verify-phone stores no result. The set-password and complete calls accept the token alone, so the step order is enforced only by the app (DF-011-E010, DF-011-E011). |
| Source-derived reading | Partly consistent |
| Next state | Step 2, Create Password (UI-092) |
| Alternative branches | The back chevron returns to step 1 |
| Error scenarios | A direct call can create the account without step 1 (DF-011-F001) |
| Screens | UI-089, UI-092 |
| Rules | DR-093 |
| Design decision | Approve |
| Implementation assessment | Partial Match |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-011-E005, DF-011-E006, DF-011-E010, DF-011-E011 |
| Findings | DF-011-F001 |
| Outstanding questions | — (CF-013 affects the UI-089 resend control only, not this transition) |

### DS-113 · Continue

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Continue — Step 2 completed |
| Expected system response (Designed) | Create Password → Complete Your Profile (Depicted states • transition inferred) |
| Observed in build 19 | Not observed |
| Source-derived behaviour (Implemented) | Implemented: step 2 has password and confirmation fields with four rule rows (8 characters, an uppercase letter, a number, a special character). *Continue* stays blocked until every rule passes and the two fields match. The set-password call creates or links the app account before step 3, so a captain who stops can sign in and resume. If the number already has an account its owner can sign into with a password, step 2 asks for that account's existing password instead. Those confirmations allow 5 wrong tries per 15 minutes per invitation, held in memory. A social-sign-in-only account receives the new password. An account its owner cannot sign into is revived. The server repeats the rule check (DF-011-E006, DF-011-E011). |
| Source-derived reading | Consistent |
| Next state | Step 3, Complete Your Profile (UI-093) |
| Alternative branches | Existing-account confirmation (not designed). A dialog appears if an account appeared between loading and *Continue*. |
| Error scenarios | The app and server rules differ at the edges. The app counts any character outside A–Z, a–z and 0–9 as special, so an Arabic letter passes. The server counts only non-letters, and trims surrounding spaces before checking. A password the app accepts can therefore be refused, with an English message, as in DF-024-F003. The link can re-set this account's password until step 3 (DF-011-F002). A deactivated account is re-enabled (DF-011-F006). |
| Screens | UI-092, UI-093 |
| Rules | DR-093, DR-094, DR-165, DR-166 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-011-E006, DF-011-E011 |
| Findings | DF-011-F002, DF-011-F006 |
| Outstanding questions | Q-011: who reviews the documents requested on the next screen (DR-094, DR-165, DR-166) |

### DS-114 · Done

| Field | Value |
|---|---|
| Actor | Captain |
| User action | Done — Approval step, if any, unknown • Step 3 |
| Expected system response (Designed) | Complete Your Profile → Captain dashboard • Alternate evidence: Complete Your Profile → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed |
| Source-derived behaviour (Implemented) | Implemented: step 3 asks for a profile photo, the full name (prefilled), the phone (masked, read-only), the vehicle type (Scooter, Car or Van) and the plate. It has three document cards: driver's licence, vehicle licence, and a non-criminal certificate captioned *Valid within the last 3 months*. Each file goes through the invitation's public upload endpoint. *Done* is enabled once the three documents are uploaded and a vehicle type is chosen. The complete call sets the captain ACTIVE and OFFLINE at once, records the time, clears the token and stores the documents; there is no review state. A fresh wizard then shows *Your captain account is ready! Log in to start delivering.* and opens sign-in, having booked the captain shell for that sign-in. A resumed wizard opens the captain home (DF-011-E007, DF-011-E012). On the server, the documents are optional and the vehicle type is required (DF-011-E012). Nobody can view the documents in any tool (DF-011-E016). |
| Source-derived reading | Partly consistent |
| Next state | Fresh wizard: sign-in, then the captain dashboard (UI-094). Resumed wizard: the dashboard. The vendor's Pending Activation entry becomes Active (DF-010). |
| Alternative branches | A captain already active on another team gets a one-tap *Join* that reuses the profile and documents on file |
| Error scenarios | File too large, unsupported or failed upload: a message with a code (source). Missing documents through a direct call: activated anyway (DF-011-F004). Documents are publicly served (DF-011-F003). |
| Screens | UI-093, UI-094 |
| Rules | DR-094, DR-095, DR-165, DR-166 |
| Design decision | Notes only |
| Implementation assessment | Partial Match |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-011-E007, DF-011-E012, DF-011-E016 |
| Findings | DF-011-F003, DF-011-F004, DF-011-F005, DF-011-F008 |
| Outstanding questions | Q-011: approval after submission and who releases the captain to work. Q-024: completion feedback. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-107 | UI-086 | Design 4455:260 | Chat-style message: "…has added you as a delivery captain. Complete your account using the link below": Reference image (mock) | Notes only | Unverified | Partially Collected | DF-011-E014 | The SMS text (DF-010) reads *You've been invited to join {store}'s delivery team on 3lababee. Complete your account: {link}*. It is sent in English only. Its wording and lifetime wait for Q-024. |
| DS-107 | UI-087 | Design 4576:601 | "Welcome to 3lababee! You have been invited to join as a Delivery Captain." — Get Started: Primary screen | Approve | Unverified | Partially Collected | DF-011-E001, DF-011-E004 | Implemented: logo, illustration, *Welcome*, the vendor's name, *as a Delivery Captain*, a note to verify and complete the profile, and *Get Started*. Not reached in build 19: the screen needs the invitation, and the offline run stopped at the error view (OBS-1). |
| DS-108 | UI-087 | Design 4576:601 | "Welcome to 3lababee! You have been invited to join as a Delivery Captain." — Get Started: Primary screen | Approve | Unverified | Partially Collected | DF-011-E004 | *Get Started* opens step 1, as designed. |
| DS-108 | UI-088 | Design 4579:608 | "Step 1 of 3 — Verify your Number" (empty): Primary screen | Notes only | Unverified | Partially Collected | DF-011-E005, DF-011-E010 | *Step 1 of 3*, instruction, masked number and four boxes are implemented. The mask leaves every digit except the four asked visible. Digits versus a code is open (CF-013). |
| DS-109 | UI-088 | Design 4579:608 | "Step 1 of 3 — Verify your Number" (empty): Primary screen | Notes only | Unverified | Partially Collected | DF-011-E005 | As above |
| DS-109 | UI-089 | Design 4584:601 | Same with four digits entered and "resend in 00:45": State variant | Notes only | Unverified | Partially Collected | DF-011-E005 | A 45-second countdown, then *Retry*, which only clears the boxes. *Didn't receive the code?* refers to a code that is never sent (CF-013). |
| DS-110 | UI-089 | Design 4584:601 | Same with four digits entered and "resend in 00:45": State variant | Notes only | Unverified | Partially Collected | DF-011-E005 | As above |
| DS-110 | UI-090 | Design 4583:1510 | "Failed to Verify please try again": Message state (error) | Approve | Unverified | Partially Collected | DF-011-E005 | An inline banner with the designed text, on the same screen (AC-2). It also appears for network errors. |
| DS-111 | UI-089 | Design 4584:601 | Same with four digits entered and "resend in 00:45": State variant | Notes only | Unverified | Partially Collected | DF-011-E005 | As above |
| DS-111 | UI-091 | Design 4583:1517 | "Phone Verified! Your phone number has been successfully verified.": Message state (success) | Notes only | Unverified | Partially Collected | DF-011-E005, DF-011-E017 | An in-screen banner with the designed text, shown for 0.9 seconds. No other notification is sent; the channel meant by "sent as a notification" is open (DR-164, Q-024). |
| DS-112 | UI-089 | Design 4584:601 | Same with four digits entered and "resend in 00:45": State variant | Notes only | Unverified | Partially Collected | DF-011-E005 | As above |
| DS-112 | UI-092 | Design 4579:740 | "Step 2 of 3 · Create Password" (primary screen) | Approve | Unverified | Partially Collected | DF-011-E006 | Password and confirmation fields with four live rule rows and a mismatch message. An undesigned variant asks for an existing account's password. |
| DS-113 | UI-092 | Design 4579:740 | "Step 2 of 3 · Create Password" (primary screen) | Approve | Unverified | Partially Collected | DF-011-E006 | *Continue* saves the password and creates the account before step 3. |
| DS-113 | UI-093 | Design 4573:653 | "Step 3 of 3 — Complete Your Profile": vehicle, plate, three required documents — Done: Primary screen | Approve | Unverified | Partially Collected | DF-011-E007 | Photo, name, masked phone, vehicle type, plate, and three document cards with *Required* or *Uploaded* chips (AC-3). Who reviews the documents is open (Q-011). |
| DS-114 | UI-093 | Design 4573:653 | "Step 3 of 3 — Complete Your Profile": vehicle, plate, three required documents — Done: Primary screen | Notes only | Unverified | Partially Collected | DF-011-E007, DF-011-E012 | *Done* waits for the three documents and a vehicle type. The server does not repeat the document requirement (DF-011-F004). |
| DS-114 | UI-094 | Design 4505:916 | Dashboard: Online, Today Overview, Today's Orders, "Scan to Pick Up". tabs Dashboard / Orders / Earnings / Profile: Primary screen | Notes only | Unverified | Partially Collected | DF-011-E007, DF-011-E018 | Reached after sign-in on a fresh activation (DF-011-F008), or directly on resume. Its content is assessed in DF-012 and DF-013. Whether a new captain may reach it before review is open (Q-011). |
| — | UI-082 | Design 4570:1146 | "Delivery Team": tabs Active / Pending. Add Captain: Primary screen | Notes only | Unverified | Partially Collected | DF-011-E014 | Vendor screen, assessed in DF-010. Here it matters only as the place where the activation result appears. |
| — | UI-083 | Design 4570:1410 | "Add Captain": name, mobile — Send Invitation: Primary screen | Notes only | Unverified | Partially Collected | DF-011-E014 | Vendor screen (DF-010). The server invite needs a name, a Jordanian mobile and a vehicle type, and it creates the token that this flow consumes. |
| — | UI-084 | Design 4570:1561 | "Invitation Sent!": Primary screen | Notes only | Unverified | Partially Collected | DF-011-E014 | Vendor screen (DF-010). The SMS goes out after the invite is saved, asynchronously. |
| — | UI-085 | Design 4570:1622 | Delivery Team with a "Pending Activation — Invitation sent" entry: State variant | Notes only | Unverified | Partially Collected | DF-011-E014, DF-011-E015 | Vendor screen (DF-010). The entry is a PENDING_ACTIVATION row, which this flow's completion turns ACTIVE. |

### Screen observations

- **Error state (observed).** Offline, the wizard shows an error icon, *Can't reach the server. Check your connection and try again.* and a *Retry* button centred on an otherwise empty page. The UI hierarchy exposes these two elements only, both with accessible labels. There is no app bar, title, back control or alternative action (DF-011-E001). No error or offline state is designed for this flow.
- **Error copy (source-derived).** The same view serves every load failure. For an invalid, used or withdrawn link it shows the server's English message, untranslated in Arabic, and the same *Retry* (DF-011-F007).
- **Language and layout.** Only English was observed. The wizard keys exist in `ar.json`, and the digit boxes are forced left to right (source). TalkBack, font scaling and Arabic were not exercised for this flow.
- **Status and progress.** Step pages carry a back chevron and *Step n of 3* (source).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-086 · The vendor invites a captain by name and mobile number. The confirmation describes an SMS link.

| Field | Value |
|---|---|
| Requirement | The vendor invites a captain by name and mobile number. The confirmation describes an SMS link. |
| Supporting evidence | Handoff: Explicit design text · Business policy · service behavior · Approval pending; actor Vendor; when Vendor sends invitation / Name and mobile number entered |
| Enforced at | Server (DF-010 invite service) |
| Implementation behaviour | Implemented: the invite validates the name (letters only) and a Jordanian mobile, requires a vehicle type for a first registration, stores a random token, and sends the SMS with the link after the save commits (DF-011-E014). |
| User-facing behaviour | Assessed in DF-010 |
| Exceptions | A number already active as a captain elsewhere is added at once, with no link and no invitation (DF-010) |
| Consistency | Consistent with the rule. The vehicle type is an extra required input (DF-010). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E014 |
| Rationale | In this flow the rule only supplies the link. Its product decision (*Who reviews invited captains and activates their accounts?*) is Q-011, which is open. The vendor-side verdict belongs to DF-010. |
| Findings | — |

### DR-090 · The depicted captain onboarding path begins with a vendor invitation link.

| Field | Value |
|---|---|
| Requirement | The depicted captain onboarding path begins with a vendor invitation link. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain receives an invitation link |
| Enforced at | Client and server |
| Implementation behaviour | Implemented: the link opens the wizard from any app state, and the public endpoints accept only a token that a vendor's invitation created (DF-011-E003, DF-011-E009). This review found no captain self-registration. |
| User-facing behaviour | Observed: the link opens the activation screen directly on a cold start (DF-011-E001) |
| Exceptions | An already active captain joins a second team without a link (DF-010); a resumed wizard opens from sign-in |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E003, DF-011-E009, DF-011-E014 |
| Rationale | The rule's product decision (*Which entry routes are allowed for captains?*) is part of Q-011, which is open |
| Findings | — |

### DR-091 · Step 1 asks for the last four digits of the mobile number the vendor registered, shown masked, with a resend timer.

| Field | Value |
|---|---|
| Requirement | Step 1 asks for the last four digits of the mobile number the vendor registered, shown masked, with a resend timer. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Invited captain opens the first verification step |
| Enforced at | Client (presentation); server (digit comparison) |
| Implementation behaviour | Implemented: the server compares the typed digits with the end of the invited number; the mask hides only those four digits. The 45-second timer leads to a control that resends nothing (DF-011-E005, DF-011-E010). |
| User-facing behaviour | As designed in the source; not observed |
| Exceptions | None |
| Consistency | Consistent with the rule as written. The resend meaning is the CF-013 conflict, and the server does not require the check afterwards (DF-011-F001). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E005, DF-011-E010 |
| Rationale | CF-013 (digits or a code) and Q-024 (masking, timers) are open |
| Findings | DF-011-F001 |

### DR-092 · A verification annotation describes an inline failure message. The applicable transaction remains open.

| Field | Value |
|---|---|
| Requirement | A verification annotation describes an inline failure message. The applicable transaction remains open. |
| Supporting evidence | Handoff: Uncertain interpretation · UI presentation · Approval pending; actor Captain; when Verification result / Verification fails |
| Enforced at | Client (message); server (400 response) |
| Implementation behaviour | Implemented: the inline banner, with step 1 left open for another try. Any failure shows the same banner. The server has no attempt limit (DF-011-E005, DF-011-E010). |
| User-facing behaviour | Not observed |
| Exceptions | Network errors show the verification failure text |
| Consistency | Partly consistent: the message matches; retry limits are undefined in the design and absent in the code |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E005, DF-011-E010 |
| Rationale | The rule's product decision (attempts and retry limits) is open under Q-011 |
| Findings | DF-011-F001 |

### DR-093 · The password needs at least 8 characters, one uppercase letter, one number and one special character, and must be confirmed.

| Field | Value |
|---|---|
| Requirement | The password needs at least 8 characters, one uppercase letter, one number and one special character, and must be confirmed. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Captain; when Captain creates and confirms a password |
| Enforced at | Client (rules and confirmation); server (rules) |
| Implementation behaviour | Implemented: the app shows the four rules live and requires a matching confirmation. The server re-checks length, uppercase, digit and special character on every path that sets a password (DF-011-E006, DF-011-E011). |
| User-facing behaviour | Not observed |
| Exceptions | An existing account confirms its current password instead, and the rules are not applied to it. The edge differences in "special" and "uppercase", and server-side trimming, are noted at DS-113. |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E006, DF-011-E011 |
| Rationale | Explicit, clear and suitable. The linked Q-011 (eligibility, verification, review) does not change the password rule. The proposed Q-024 answer keeps this rule for the password fields. |
| Findings | — |

### DR-094 · The profile screen requests photo, full name, phone, vehicle type and plate number. Requiredness is only assigned where the design marks it.

| Field | Value |
|---|---|
| Requirement | The profile screen requests photo, full name, phone, vehicle type and plate number. Requiredness is only assigned where the design marks it. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain enters the onboarding profile |
| Enforced at | Client; server for the vehicle type |
| Implementation behaviour | Implemented: the five fields are present, with the phone masked and read-only. Only the vehicle type and the documents block *Done*. The server requires a vehicle type for a first registration and keeps the other fields optional (DF-011-E007, DF-011-E012). |
| User-facing behaviour | Not observed |
| Exceptions | A captain already active elsewhere sees no profile form, only *Join* |
| Consistency | Consistent. Whether the design marks the vehicle type as required cannot be checked without Figma. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E007, DF-011-E012 |
| Rationale | The rule's product decision (*Who reviews the documents and when may the captain start work?*) is Q-011, which is open |
| Findings | — |

### DR-095 · The captain dashboard shows online status, today's counts (Assigned, Picked Up, Out for Delivery), earnings in JOD, today's orders and "Scan to Pick Up". The tab bar is Dashboard / Orders / Earnings / Profile.

| Field | Value |
|---|---|
| Requirement | The captain dashboard shows online status, today's counts (Assigned, Picked Up, Out for Delivery), earnings in JOD, today's orders and "Scan to Pick Up". The tab bar is Dashboard / Orders / Earnings / Profile. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Captain; when Captain opens the dashboard |
| Enforced at | Client |
| Implementation behaviour | Implemented: an online or offline pill; a today overview with Assigned, Picked Up, Out for Delivery and earnings in JOD; today's orders, with *Scan to Pick Up* on the order rows; tabs Dashboard, Orders, Earnings and Profile (DF-011-E018) |
| User-facing behaviour | Not observed |
| Exceptions | A captain whose activation is unfinished is sent back to the wizard instead |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E018 |
| Rationale | The dashboard content is assessed in DF-012 and DF-013. In this flow, the open point is whether a newly activated captain may reach it before any review (Q-011). |
| Findings | — |

### DR-164 · The verification-success note calls for a notification to the captain.

| Field | Value |
|---|---|
| Requirement | The verification-success note calls for a notification to the captain. |
| Supporting evidence | Handoff: Explicit design text · Business policy · operational notification · Approval pending; actor Captain; when Invited captain passes verification |
| Enforced at | Client (in-screen banner) |
| Implementation behaviour | Implemented: an in-screen success banner. No push or SMS is sent on verification; the search is recorded (DF-011-E005, DF-011-E017). |
| User-facing behaviour | Not observed |
| Exceptions | None |
| Consistency | Partly consistent: it depends on whether the note means an in-app message or a delivered notification. At that moment the captain has no account and no push registration. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E005, DF-011-E017 |
| Rationale | The rule's product decision (*What happens when the verification notification cannot be delivered?*) presumes a delivered notification. The proposed Q-024 answer reads it as the in-screen message. |
| Findings | — |

### DR-165 · Driver and vehicle licence uploads are marked required.

| Field | Value |
|---|---|
| Requirement | Driver and vehicle licence uploads are marked required. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Captain; when Captain uploads licensing documents |
| Enforced at | Client only |
| Implementation behaviour | Implemented: both licence cards carry *Required* and block *Done* until uploaded. The server accepts an empty or partial document list, checks neither type nor URL, and activates (DF-011-E007, DF-011-E012). |
| User-facing behaviour | Not observed |
| Exceptions | A captain joining a second team reuses the documents on file |
| Consistency | Partly consistent: presented and enforced in the app; not enforced by the server, which governs (README 24.3) |
| Design decision | Approve |
| Implementation assessment | Partial Match |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E007, DF-011-E012 |
| Rationale | The rule's product decision (*Who reviews the licence uploads and how are corrections requested?*) is Q-011, which is open |
| Findings | DF-011-F004, DF-011-F005 |

### DR-166 · The captain upload form marks a non-criminal certificate as required and specifies validity within the last three months.

| Field | Value |
|---|---|
| Requirement | The captain upload form marks a non-criminal certificate as required and specifies validity within the last three months. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Captain; when Captain uploads the non-criminal certificate |
| Enforced at | Client only (required); not enforced anywhere (validity) |
| Implementation behaviour | Implemented: the card is required in the app and captioned *Valid within the last 3 months*. The document record holds only a type and an image URL, so no issue date is captured. Nothing checks validity, and no tool shows the certificate to a reviewer (DF-011-E007, DF-011-E012, DF-011-E016). |
| User-facing behaviour | Not observed |
| Exceptions | As DR-165 |
| Consistency | Partly consistent: the certificate is required in the app; validity is copy only |
| Design decision | Notes only |
| Implementation assessment | Partial Match |
| Evidence status | Partially Collected |
| Evidence IDs | DF-011-E007, DF-011-E012, DF-011-E016 |
| Rationale | The rule's product decision (*Who checks the certificate date and accepts the document?*) is Q-011, which is open |
| Findings | DF-011-F004, DF-011-F005 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Captain onboarding gives vendors delivery capacity with little effort, and the build supports it end to end. The trust and legal position is weak. Captains handle customer addresses, delivery PINs and parcels, yet the build activates them without anyone looking at the licences or the criminal-record certificate that the design collects. It also stores those documents where anyone with the link can download them. | DF-011-E012, DF-011-E013, DF-011-E016 | DF-011-F003, DF-011-F005, DF-011-R02 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Coherent with DF-010 (Pending Activation becomes Active) and with the captain shell of DF-012 and DF-013. Three decisions are open: activation authority (Q-011), digits or a code (CF-013), and feedback definitions (Q-024). Useful undesigned behaviours are built: existing-account confirmation, a one-tap join for active captains, and resume after sign-in. On the DF-010 side, a second vendor can add an active captain without the captain's acceptance. | DF-011-E007, DF-011-E011, DF-011-E014 | DF-011-F005, DF-011-F008, DF-011-R04 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Four short steps with clear progress, live password rules and inline banners. Friction points: *Didn't receive the code?* with nothing to resend; offline and invalid-link states that offer only *Retry*; a lost connection reported as a failed verification; a sign-in immediately after activation; and English server messages in Arabic. | DF-011-E001, DF-011-E004, DF-011-E005, DF-011-E007 | DF-011-F007, DF-011-F008, DF-011-R03 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Entry handling is careful: the link is held until the splash routes, repeat taps are ignored, and a cold-start crash is avoided. Public endpoints are scoped by token. The resume endpoints use the caller's own ID, so guests get no user and SYS-F012 and SYS-F013 have no instance here. The vehicle type is enforced on the server. Weaknesses: stateless steps (F001), the token's unbounded lifetime (F002), unvalidated documents (F004), dormant-account revival (F006) and public storage (F003). The plugin writes the link with its token to the device log (RTB-E027). | DF-011-E003, DF-011-E009, DF-011-E010, DF-011-E011, DF-011-E012, DF-011-E013 | DF-011-F001, DF-011-F002, DF-011-F003, DF-011-F004, DF-011-F006, DF-011-R01 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | No CMS page or administrator view shows captain documents. The delivery admin API can suspend a captain but has no CMS page (SYS-F004). Activation logs record captain IDs, not who used the link. A failed SMS leaves the invitation pending, and the vendor can resend it (DF-010). | DF-011-E012, DF-011-E014, DF-011-E016 | DF-011-F005, DF-011-R02 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Treat the invitation as a short-lived, verified credential, and add a review step with private document storage before a captain is released to work. | DF-011-E010, DF-011-E012, DF-011-E013 | DF-011-R01, DF-011-R02 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Partly observed: the entry only. In session 2 (W0, 2026-12-23, network isolated per RTB-E026, app log RTB-E027), a captain activation link with a placeholder token was opened on a cold start. Navigation stopped at the activation screen's load error, before the welcome screen. Token validation, the four steps, account creation and activation were not reached: there is no backend and no genuine invitation. |
| Entry point | DS-107: the SMS web link `/activate/{token}`, then the landing page, then the `alababee://captain/activate/{token}` deep link, then the activation wizard. The session used the custom-scheme link directly. |
| Evidence still needed | An approved non-production backend. A fictional vendor and a genuine test invitation to a test number, received without real SMS where possible. Runs for: wrong digits, a used link, a withdrawn link, an existing live account, a social-only account, step 2 then sign-in and resume, document upload errors, completion, and the vendor's Pending to Active change. Arabic and TalkBack. The HTTPS SMS link and the landing page in a browser. |

#### OBS-1 · Activation link opened offline: network error with Retry only

<img src="screenshots/DF-011_ENTRY_UNMAPPED_01_Captain-Activation-Link-Offline-Error.png" width="200" alt="Activation screen with an error icon, the message Can't reach the server. Check your connection and try again., and a Retry button">

- **Evidence** DF-011-E001 (screenshot and UI hierarchy), DF-011-E002 (capture log) · entry before DS-107 (UI-087 not reached; no UI record exists for the error state) · English
- **Action** Cold start through the custom-scheme captain activation link with a placeholder token, network isolated (RTB-E026). RTB-E027 records the view intent and the link handed to the app-links plugin.
- **Expected** Designed: the invitation opens *Welcome to 3lababee!* (UI-087). No offline or invalid-link state is designed. Proposed (platform practice): a network message, a retry and a way to leave.
- **Observed** The activation screen opens directly, without the introduction, language sheet or sign-in above it. It shows an error icon, *Can't reach the server. Check your connection and try again.* and *Retry*. The UI hierarchy exposes only these two elements; there is no app bar, back control or alternative action. Captured at 21:47:11 (+03:00). RTB-E027 also shows the app-links plugin writing the full link, including the placeholder token, to the device log at debug level.
- **Establishes** Build 19 accepts the activation deep link on a cold start, routes it to the wizard ahead of onboarding and sign-in, and requests the invitation. The network failure is reported as such (DF-011-E004). *Retry* is the only on-screen action (DF-011-F007). The token is kept for *Retry*, because it lives in the screen and the link handler.
- **Limitations** The placeholder token never reached a server, so token validation, the welcome screen and the four steps are not observed. The HTTPS SMS link and the landing page were not used. The capture log does not record whether onboarding had been completed before this start; the DF-026 entry captured in the same session a minute later still showed the introduction. System Back was not tried. The log also records the notification permission prompt during this start (DF-025-F004).

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-107 | Figma | Unverified: Figma unavailable (D06); nodes Design 4455:260 and 4576:601 kept | — | — | — | — |
| DS-107 | APK | Build 19 observation OBS-1 | — | — | Cold-start link opens the wizard; offline error with *Retry* only | DF-011-E001, DF-011-E002 |
| DS-107 | Flutter | [`pathPrefix` AndroidManifest.xml:96-113](../../local/source/mobile-codex-release-feedback-20261025/android/app/src/main/AndroidManifest.xml#L96-L113) | `pathPrefix` | 96-113 | Intent filters for the two custom schemes and for the `/activate` path over https and http (hosts and ports not reproduced). No App Links verification is declared. | DF-011-E003 |
| DS-107 | Flutter | [`parseActivationToken` product_deep_link_handler.dart:110-126](../../local/source/mobile-codex-release-feedback-20261025/lib/application/product_deep_link_handler.dart#L110-L126) | `parseActivationToken` | 110-126 | Token taken from the path segment after `activate` | DF-011-E003 |
| DS-107 | Flutter | [`storeFromUri` product_deep_link_handler.dart:166-182](../../local/source/mobile-codex-release-feedback-20261025/lib/application/product_deep_link_handler.dart#L166-L182) | `storeFromUri` | 166-182 | The token is held in memory only | DF-011-E003 |
| DS-107 | Flutter | [`consumePendingCaptainActivation` product_deep_link_handler.dart:233-258](../../local/source/mobile-codex-release-feedback-20261025/lib/application/product_deep_link_handler.dart#L233-L258) | `consumePendingCaptainActivation` | 233-258 | Running app: pushes the wizard; ignores a repeat tap while the same wizard is open | DF-011-E003 |
| DS-107 | Flutter | [`invitedCaptain` splash_screen.dart:125-143](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L125-L143) | `invitedCaptain` | 125-143 | Signed-out start with a pending invite: sign-in underneath, not the introduction | DF-011-E003 |
| DS-107 | Flutter | [`_openPendingCaptainActivation` splash_screen.dart:150-177](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L150-L177) | `_openPendingCaptainActivation` | 150-177 | Cold start: the splash pushes the wizard from its own context | DF-011-E003 |
| DS-107 | Flutter | [`captainActivationScreen` app_router.dart:1409-1417](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1409-L1417) | `captainActivationScreen` | 1409-1417 | Route builds the wizard with the token | DF-011-E003 |
| DS-107 | Flutter | [`_loadActivationInfo` captain_activation_screen.dart:192-222](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L192-L222) | `_loadActivationInfo` | 192-222 | Loads the invitation; any failure sets the error phase | DF-011-E004 |
| DS-107 | Flutter | [`_errorView` captain_activation_screen.dart:644-716](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L644-L716) | `_errorView` | 644-716 | Message and *Retry*; a second action exists only for a resumed wizard | DF-011-E004 |
| DS-107 | Flutter | [`apiErrorMessage` api_error_message.dart:60-66](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/api_error_message.dart#L60-L66) | `apiErrorMessage` | 60-66 | Offline errors map to the network message | DF-011-E004 |
| DS-107 | Flutter | [`network_error_message` en.json:1771](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1771) | `network_error_message` | 1771 | The observed text | DF-011-E004 |
| DS-107 | Flutter | [`_welcomePage` captain_activation_screen.dart:765-870](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L765-L870) | `_welcomePage` | 765-870 | UI-087 with the vendor name and *Get Started* | DF-011-E004 |
| DS-107 | API | [`getCaptainActivationInfo` alababee_api.dart:611-642](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L611-L642) | `getCaptainActivationInfo` | 611-642 | Client for the public info, verify-phone, set-password and complete calls (token in the path), and for the signed-in resume calls | DF-011-E008 |
| DS-107 | Backend | [`permitAll` SecurityConfig.kt:175-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L175-L176) | `permitAll` | 175-176 | `/api/v1/public/captains/activation/**` needs no authentication | DF-011-E009 |
| DS-107 | Backend | [`permitAll` SecurityConfig.kt:183-184](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L183-L184) | `permitAll` | 183-184 | `/activate/**` landing page is public | DF-011-E009 |
| DS-107 | Backend | [`inviteLandingPage` CaptainInviteLandingController.kt:34-48](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainInviteLandingController.kt#L34-L48) | `inviteLandingPage` | 34-48 | HTML page per token. The class comment calls it "a one-off invite token". | DF-011-E009 |
| DS-107 | Backend | [`TOKEN_PATTERN` CaptainInvitePageRenderer.kt:30-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainInvitePageRenderer.kt#L30-L44) | `TOKEN_PATTERN` | 30-44 | 32-hex format check; the deep link is built only for a pending invite | DF-011-E009 |
| DS-107 | Backend | [`PublicCaptainActivationController` CaptainControllers.kt:58-133](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L58-L133) | `PublicCaptainActivationController` | 58-133 | Info, verify-phone, uploads, set-password and complete, all scoped by the token | DF-011-E009 |
| DS-107 | Backend | [`loadByToken` CaptainActivationService.kt:458-470](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L458-L470) | `loadByToken` | 458-470 | Token lookup refuses unknown and DISABLED rows only; no age check | DF-011-E010 |
| DS-107 | Backend | [`toInfoDto` CaptainActivationService.kt:489-506](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L489-L506) | `toInfoDto` | 489-506 | Vendor, captain name, masked phone, status, prefill and documents; flags for an existing account and an activated profile | DF-011-E010 |
| DS-107 | Backend | [`findFirstByInviteToken` DeliveryFlowRepositories.kt:55-60](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/repo/DeliveryFlowRepositories.kt#L55-L60) | `findFirstByInviteToken` | 55-60 | Lookup by token | DF-011-E010 |
| DS-107 | Backend | [`handleBadRequest` CaptainInviteExceptions.kt:122-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/exception/CaptainInviteExceptions.kt#L122-L135) | `handleBadRequest` | 122-135 | Invalid link and wrong digits return 400 with the English message | DF-011-E009 |
| DS-107 | External | SMS gateway and OS link delivery. The token is created and sent in DF-010 (rows below). RTB-E027 shows the app-links plugin logging the full link at debug level. | — | — | How the token reaches the app | DF-011-E014 |
| DS-108 | Backend | [`maskPhone` CaptainActivationService.kt:519-537](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L519-L537) | `maskPhone` | 519-537 | Masks only the last four digits; the password rule check is in the same range | DF-011-E010 |
| DS-108 | Flutter | [`_verifyNumberPage` captain_activation_screen.dart:876-981](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L876-L981) | `_verifyNumberPage` | 876-981 | Step 1: instruction, masked number, four boxes, banners, resend card | DF-011-E005 |
| DS-108 | Flutter | [`cap_verify_number_sub` en.json:376](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L376) | `cap_verify_number_sub` | 376 | *Enter the last 4 digits of the mobile number registered by your vendor* | DF-011-E005 |
| DS-109 | Flutter | [`_restartManualEntry` captain_activation_screen.dart:310-337](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L310-L337) | `_restartManualEntry` | 310-337 | 45-second countdown; "resend" only clears the boxes | DF-011-E005 |
| DS-109 | Flutter | [`_resendCard` captain_activation_screen.dart:1112-1167](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L1112-L1167) | `_resendCard` | 1112-1167 | *Didn't receive the code?*, countdown, then *Retry* | DF-011-E005 |
| DS-109 | Flutter | [`cap_didnt_receive` en.json:164](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L164) | `cap_didnt_receive` | 164 | The copy refers to a code | DF-011-E005 |
| DS-110 | Flutter | [`_verifyPhone` captain_activation_screen.dart:355-384](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L355-L384) | `_verifyPhone` | 355-384 | Any exception shows the failure banner; success shows the banner, then advances after 0.9 s | DF-011-E005 |
| DS-110 | Backend | [`verifyPhone` CaptainControllers.kt:72-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L72-L80) | `verifyPhone` | 72-80 | Returns *Phone Verified!* on success | DF-011-E009 |
| DS-110 | Backend | [`verifyPhone` CaptainActivationService.kt:92-100](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L92-L100) | `verifyPhone` | 92-100 | Read-only comparison with the end of the number; nothing recorded; no attempt counter | DF-011-E010 |
| DS-111 | Flutter | [`_verifySuccessBanner` captain_activation_screen.dart:1031-1110](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L1031-L1110) | `_verifySuccessBanner` | 1031-1110 | Error and success banners (UI-090, UI-091) | DF-011-E005 |
| DS-111 | External | Searched: no push, SMS or notification on verification in the activation service, controllers or screen | — | — | Recorded search | DF-011-E017 |
| DS-112 | Backend | [`SetCaptainPasswordRequest` CaptainDtos.kt:98-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/CaptainDtos.kt#L98-L120) | `SetCaptainPasswordRequest` | 98-120 | The set-password and complete bodies carry no proof of step 1. The result returns the full phone number. | DF-011-E010 |
| DS-112 | Flutter | [`_savePasswordAndContinue` captain_activation_screen.dart:390-460](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L390-L460) | `_savePasswordAndContinue` | 390-460 | Client rules, confirmation, existing-account variant, server errors | DF-011-E006 |
| DS-112 | Flutter | [`_createPasswordPage` captain_activation_screen.dart:1238-1354](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L1238-L1354) | `_createPasswordPage` | 1238-1354 | UI-092 with rule rows | DF-011-E006 |
| DS-113 | Backend | [`setPassword` CaptainActivationService.kt:142-196](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L142-L196) | `setPassword` | 142-196 | Creates or links the account. On a replay, re-sets the password whenever the wizard owns the credential. | DF-011-E011 |
| DS-113 | Backend | [`resolveAccount` CaptainActivationService.kt:304-361](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L304-L361) | `resolveAccount` | 304-361 | New account; live account confirmed by its password; social-only account given the new password; dormant account adopted | DF-011-E011 |
| DS-113 | Backend | [`confirmExistingPassword` CaptainActivationService.kt:363-392](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L363-L392) | `confirmExistingPassword` | 363-392 | Owner can sign in only if not deleted, active and verified; existing password confirmed through the limiter | DF-011-E011 |
| DS-113 | Backend | [`ensureCaptainCanSignIn` CaptainActivationService.kt:408-456](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L408-L456) | `ensureCaptainCanSignIn` | 408-456 | Revival sets active, verified and undeleted. A new account gets role USER and a synthetic e-mail derived from the phone digits. | DF-011-E011 |
| DS-113 | Backend | [`MAX_FAILURES` CaptainPasswordAttemptLimiter.kt, lines 21-41](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainPasswordAttemptLimiter.kt#L21-L41) | `MAX_FAILURES` | 21-41 | 5 wrong existing-password confirmations per 15 minutes per invitation, in memory | DF-011-E011 |
| DS-113 | Backend | [`isActive` UserAdminService.kt:478](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserAdminService.kt#L478) | `isActive` | 478 | Administrator deactivation keeps the phone number | DF-011-E011 |
| DS-113 | Backend | [`deleteUser` UserAdminService.kt:505-522](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserAdminService.kt#L505-L522) | `deleteUser` | 505-522 | Administrator deletion releases the phone number | DF-011-E011 |
| DS-113 | DB | [`activation_account_created` V108__captain_activation_account_created.sql:7-8](../../local/source/3lababee-new/src/main/resources/db/migration/V108__captain_activation_account_created.sql#L7-L8) | `activation_account_created` | 7-8 | Marks accounts the wizard created, whose password it may re-set | DF-011-E015 |
| DS-114 | Flutter | [`_kDocuments` captain_activation_screen.dart:75-94](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L75-L94) | `_kDocuments` | 75-94 | Three hard-coded required documents | DF-011-E007 |
| DS-114 | Flutter | [`captainActivationUploadPath` captain_activation_screen.dart:43-53](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L43-L53) | `captainActivationUploadPath` | 43-53 | Token-scoped upload path; a resumed wizard uses the signed-in path | DF-011-E007 |
| DS-114 | Flutter | [`_completeProfilePage` captain_activation_screen.dart:1466-1586](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L1466-L1586) | `_completeProfilePage` | 1466-1586 | UI-093 fields, document cards, *Done* | DF-011-E007 |
| DS-114 | Flutter | [`cap_valid_3_months` en.json:365](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L365) | `cap_valid_3_months` | 365 | Validity exists only as a caption | DF-011-E007 |
| DS-114 | Flutter | [`_canSubmitProfile` captain_activation_screen.dart:466-539](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L466-L539) | `_canSubmitProfile` | 466-539 | *Done* requires the three documents and a vehicle type (client only) | DF-011-E007 |
| DS-114 | Flutter | [`_submitActivation` captain_activation_screen.dart:541-613](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L541-L613) | `_submitActivation` | 541-613 | Fresh: success snackbar, then sign-in. Resumed: captain home. | DF-011-E007 |
| DS-114 | Flutter | [`_goToLogin` captain_activation_screen.dart:280-302](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L280-L302) | `_goToLogin` | 280-302 | Clears the stack to sign-in; books the captain shell for the next sign-in | DF-011-E007 |
| DS-114 | Flutter | [`_joinTeamPage` captain_activation_screen.dart:1175-1236](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L1175-L1236) | `_joinTeamPage` | 1175-1236 | One-tap join for a captain active elsewhere (not designed) | DF-011-E007 |
| DS-114 | Flutter | [`takeRequestedAfterLogin` auth_navigation.dart:34-46](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/auth_navigation.dart#L34-L46) | `takeRequestedAfterLogin` | 34-46 | After sign-in, the booked captain shell opens | DF-011-E007 |
| DS-114 | Flutter | [`captainLandingRoute` captain_landing_route.dart:12-17](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/captain_landing_route.dart#L12-L17) | `captainLandingRoute` | 12-17 | Unfinished profile: back to the wizard; otherwise captain home | DF-011-E003 |
| DS-114 | Flutter | [`_todayOverviewCard` captain_home_screen.dart:913-965](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L913-L965) | `_todayOverviewCard` | 913-965 | Assigned, Picked Up, Out for Delivery, earnings in JOD | DF-011-E018 |
| DS-114 | Flutter | [`_availabilityPill` captain_home_screen.dart:777-830](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L777-L830) | `_availabilityPill` | 777-830 | Online or offline status | DF-011-E018 |
| DS-114 | Flutter | [`BottomNavigationBarItem` captain_home_screen.dart:446-460](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_home_screen.dart#L446-L460) | `BottomNavigationBarItem` | 446-460 | Dashboard, Orders, Earnings, Profile tabs | DF-011-E018 |
| DS-114 | Flutter | [`cap_scan_to_pick_up` captain_order_row.dart:198](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/widgets/captain_order_row.dart#L198) | `cap_scan_to_pick_up` | 198 | *Scan to Pick Up* on order rows | DF-011-E018 |
| DS-114 | Backend | [`storeActivationFile` CaptainActivationService.kt:102-140](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L102-L140) | `storeActivationFile` | 102-140 | Files stored in folder `captains/activation`; the public URL is returned | DF-011-E012 |
| DS-114 | Backend | [`activate` CaptainActivationService.kt:198-270](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L198-L270) | `activate` | 198-270 | ACTIVE at once; token cleared; documents saved only if the list is non-empty; no type or URL check | DF-011-E012 |
| DS-114 | Backend | [`activatedProfileElsewhere` CaptainActivationService.kt:279-294](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L279-L294) | `activatedProfileElsewhere` | 279-294 | Profile and documents copied from another team's activated membership | DF-011-E012 |
| DS-114 | Backend | [`resolveForActivation` CaptainVehicleTypeRules.kt:52-69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/CaptainVehicleTypeRules.kt#L52-L69) | `resolveForActivation` | 52-69 | The vehicle type, by contrast, is required by the server | DF-011-E012 |
| DS-114 | Backend | [`activeMemberships` CaptainOrderService.kt:965-973](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainOrderService.kt#L965-L973) | `activeMemberships` | 965-973 | Captain APIs open only to ACTIVE memberships | DF-011-E012 |
| DS-114 | Backend | [`captainSummaryFor` UserManagementService.kt:596-619](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserManagementService.kt#L596-L619) | `captainSummaryFor` | 596-619 | The profile reports the captain block that drives the landing after sign-in | DF-011-E012 |
| DS-114 | Backend | [`CaptainActivationResumeController` CaptainControllers.kt:142-188](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/CaptainControllers.kt#L142-L188) | `CaptainActivationResumeController` | 142-188 | Resume endpoints use the caller's own user ID | DF-011-E009 |
| DS-114 | Backend | [`loadPendingByUser` CaptainActivationService.kt:478-487](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L478-L487) | `loadPendingByUser` | 478-487 | Only the caller's own pending membership | DF-011-E012 |
| DS-114 | Backend | [`persistFile` ImageStorageService.kt:258-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L258-L288) | `persistFile` | 258-288 | Random file name under the upload base. The full public URL is logged at INFO. | DF-011-E013 |
| DS-114 | Backend | [`addResourceHandler` WebMvcConfig.kt:15-22](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/WebMvcConfig.kt#L15-L22) | `addResourceHandler` | 15-22 | The storage folder is served at `/uploads/**` | DF-011-E013 |
| DS-114 | Backend | [`denyAll` SecurityConfig.kt:201-206](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L201-L206) | `denyAll` | 201-206 | Only `/uploads/captain-proofs/**` is denied; the rest of `/uploads/**` is public | DF-011-E013 |
| DS-114 | Backend | [`RequestMapping` StaticImageController.kt:32-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/StaticImageController.kt#L32-L55) | `RequestMapping` | 32-55 | The second handler serving `/uploads/**` | DF-011-E013 |
| DS-114 | Backend | [`AdminCaptainDto` DeliveryAdminDtos.kt:332-348](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/dto/DeliveryAdminDtos.kt#L332-L348) | `AdminCaptainDto` | 332-348 | The admin captain record has no document field | DF-011-E016 |
| DS-114 | DB | [`CaptainStatus` DeliveryFlowEntities.kt:30-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L30-L34) | `CaptainStatus` | 30-34 | PENDING_ACTIVATION, ACTIVE, DISABLED; no review state | DF-011-E015 |
| DS-114 | DB | [`VendorCaptain` DeliveryFlowEntities.kt:241-316](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L241-L316) | `VendorCaptain` | 241-316 | Token, invite time, account link, documents JSON; no expiry column | DF-011-E015 |
| DS-114 | DB | [`vendor_captains` V96__delivery_flow_enhancement.sql:76-91](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L76-L91) | `vendor_captains` | 76-91 | Table with the token column; unique per store and phone | DF-011-E015 |
| DS-114 | DB | [`documents_json` V97__captain_execution_phase2.sql:8-11](../../local/source/3lababee-new/src/main/resources/db/migration/V97__captain_execution_phase2.sql#L8-L11) | `documents_json` | 8-11 | Plate, photo URL and documents JSON columns | DF-011-E015 |
| DS-114 | CMS | [`DriversDocumentTypesPage` page.tsx:32](../../local/source/3lababee-cms-portal-only/src/app/dashboard/shop/providers/document-types/drivers/page.tsx#L32) | `DriversDocumentTypesPage` | 32 | Manages driver document types; the wizard's types are hard-coded, so no link to this flow. No captain review page exists (recorded search). | DF-011-E016 |
| — | Backend | [`inviteCaptain` VendorDeliveryService.kt:201-249](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L201-L249) | `inviteCaptain` | 201-249 | DF-010: creates the pending row, the token and the SMS | DF-011-E014 |
| — | Backend | [`newInviteToken` VendorDeliveryService.kt:470](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L470) | `newInviteToken` | 470 | A random UUID without dashes | DF-011-E014 |
| — | Backend | [`activationLink` VendorDeliveryService.kt:519-520](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L519-L520) | `activationLink` | 519-520 | `{public base}/activate/{token}` (configured base not read) | DF-011-E014 |
| — | Backend | [`resendInvite` VendorDeliveryService.kt:417-449](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L417-L449) | `resendInvite` | 417-449 | Resend re-sends the existing token | DF-011-E014 |
| — | Backend | [`removeCaptain` VendorDeliveryService.kt:451-464](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L451-L464) | `removeCaptain` | 451-464 | Removal clears the code, because a code comment calls the SMS link a credential that works for whoever holds it | DF-011-E014 |
| — | Backend | [`addKnownCaptainToTeam` VendorDeliveryService.kt:286-324](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L286-L324) | `addKnownCaptainToTeam` | 286-324 | DF-010: an active captain is added to a second team at once; profile and documents copied | DF-011-E014 |
| — | External | [`dispatch` CaptainInviteSmsDispatcher.kt:21-32](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainInviteSmsDispatcher.kt#L21-L32) | `dispatch` | 21-32 | Asynchronous SMS; a failure leaves the invite pending | DF-011-E014 |
| All | Device | Not applicable: onboarding has no locker or device step | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Activation link opened offline | DS-107 | Offline | Observed | Proposed (platform practice): a network message, a retry and a way to leave | Message and *Retry* only; no back or close control. The token stays in memory for *Retry*. | Verified | DF-011-E001, DF-011-E004 | DF-011-F007 |
| NS-2 Used, withdrawn or unknown link | DS-107 | Validation | Source-derived | A clear message and a next step: sign in, or contact the vendor | Same view, with the server's English *invalid or has expired* message and *Retry*. The "already activated" view cannot be reached by link, because activation clears the token. | Partially Collected | DF-011-E004, DF-011-E010 | DF-011-F007 |
| NS-3 Link opened before onboarding and sign-in | DS-107 | Navigation | Observed | The invitee reaches the invitation | The wizard opened directly on the cold start. In the source, sign-in sits underneath, whether or not onboarding is complete. Onboarding state at capture not recorded. | Verified | DF-011-E001, DF-011-E003 | — |
| NS-4 Link tapped again while the wizard is open | DS-107 | Concurrency | Source-derived | The partly filled wizard is kept | A re-delivered link with the same token is ignored while that wizard is on screen | Partially Collected | DF-011-E003 | — |
| NS-5 App closed during the wizard | DS-107, DS-113 | Persistence | Source-derived | Progress is not lost | Before step 2: the token is not stored, so the captain taps the SMS link again and starts over. After step 2: sign-in resumes at step 3. | Partially Collected | DF-011-E003, DF-011-E007 | — |
| NS-6 Wrong digits entered repeatedly | DS-110 | Brute force | Source-derived | Proposed (security baseline): an attempt limit per invitation | No limit; 10,000 combinations; the same message each time | Partially Collected | DF-011-E010 | DF-011-F001 |
| NS-7 Steps called out of order | DS-112 | Permission | Source-derived | Designed: the password follows a successful verification | set-password and complete are accepted without step 1 | Partially Collected | DF-011-E010 | DF-011-F001 |
| NS-8 Same link used again after step 2 | DS-113 | Permission | Source-derived | Implemented (declared in the code): a one-off token | The password is re-set on every call until completion | Partially Collected | DF-011-E011 | DF-011-F002 |
| NS-9 Old link, or the first link after a resend | DS-107 | Expiry | Source-derived | Proposed (security baseline): links expire; a resend voids the old link | No expiry; a resend repeats the same token | Partially Collected | DF-011-E010, DF-011-E014 | DF-011-F002 |
| NS-10 Captain removed by the vendor before activating | DS-107 | Permission | Source-derived | The link stops working | Removal clears the token, and DISABLED rows are refused | Partially Collected | DF-011-E010, DF-011-E014 | — |
| NS-11 Invited number already has a live account with a password | DS-113 | Account | Source-derived | The account is reused, not duplicated | Step 2 asks for that account's password: 5 wrong tries per 15 minutes per invitation, in memory | Partially Collected | DF-011-E011 | — |
| NS-12 Invited number belongs to an account an administrator deactivated | DS-113 | Permission | Source-derived | Proposed: the account stays deactivated | Revived and given the new password | Partially Collected | DF-011-E011 | DF-011-F006 |
| NS-13 Invited number is already an active captain of another vendor | DS-107 | Account | Source-derived | Open under Q-011 | The second vendor's invite adds the captain as ACTIVE at once, with no link (DF-010). A pending invite becomes a one-tap *Join*. | Partially Collected | DF-011-E012, DF-011-E014 | — (DF-010, Q-011) |
| NS-14 *Done* with documents missing, by direct call | DS-114 | Validation | Source-derived | Designed: documents required | Activated without documents; any URL accepted | Partially Collected | DF-011-E012 | DF-011-F004 |
| NS-15 Oversized or unsupported file | DS-114 | Validation | Source-derived | A clear message | 413 or 400 with an English message and a code. Content type is not checked (SYS-F014). | Partially Collected | DF-011-E009, DF-011-E013 | — |
| NS-16 Document URL fetched without a token | DS-114 | Privacy | Source-derived | Refused | Served publicly | Partially Collected | DF-011-E013 | DF-011-F003 |
| NS-17 Connection lost on step 1 | DS-110 | Offline | Source-derived | A network message | The banner says verification failed | Partially Collected | DF-011-E005 | — (DF-011-R03) |
| NS-18 Link written to the device log | DS-107 | Privacy | Observed | Proposed (security baseline): no credential in logs | The app-links plugin logged the full link, with the placeholder token, at debug level (RTB-E027) | Verified | DF-011-E003 | DF-011-F002 |
| NS-19 Arabic device language | All | Language | Source-derived | Arabic copy throughout | Wizard keys exist in Arabic; server messages and the SMS are English | Partially Collected | DF-011-E004, DF-011-E014 | — (DF-011-R03) |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-011-E001 | Screenshot and UI hierarchy | APK | `local/evidence/DF-011/screenshots/DF-011_ENTRY_UNMAPPED_01_Captain-Activation-Link-Offline-Error.png`; `local/evidence/DF-011/runtime/DF-011_ENTRY_UNMAPPED_01_Captain-Activation-Link-Offline-Error.xml` | 2026-12-23 | Yes: no personal data; no token shown | DS-107, UI-087, NS-1, NS-3, DF-011-F007 |
| DF-011-E002 | Capture log | APK | `local/evidence/DF-011/runtime/capture-log.csv` (file, time, focused window) | 2026-12-23 | Yes | DS-107 |
| DF-011-E003 | Source citation | Flutter | Mobile snapshot: `android/app/src/main/AndroidManifest.xml:96-113`; `lib/application/product_deep_link_handler.dart:110-126, 166-182, 233-258`; `lib/presentation/screens/splash_screen/splash_screen.dart:125-177`; `lib/application/app_router.dart:1409-1417`; `lib/utils/captain_landing_route.dart:12-17` | 2026-12-24 | Yes: hosts and ports not recorded | DS-107, DR-090, DF-011-F002 |
| DF-011-E004 | Source citation | Flutter | Mobile snapshot: `lib/presentation/screens/captain_flow/captain_activation_screen.dart:192-222, 644-716, 765-870`; `lib/utils/api_error_message.dart:60-66`; `assets/translations/en.json:1771` | 2026-12-24 | Yes | DS-107, DS-108, UI-087, DF-011-F007 |
| DF-011-E005 | Source citation | Flutter | Mobile snapshot: `captain_activation_screen.dart:310-337, 355-384, 876-981, 1031-1110, 1112-1167`; `assets/translations/en.json:164, 376` | 2026-12-24 | Yes | DS-108 to DS-112, UI-088 to UI-091, DR-091, DR-092, DR-164 |
| DF-011-E006 | Source citation | Flutter | Mobile snapshot: `captain_activation_screen.dart:390-460, 1238-1354` | 2026-12-24 | Yes | DS-112, DS-113, UI-092, DR-093 |
| DF-011-E007 | Source citation | Flutter | Mobile snapshot: `captain_activation_screen.dart:43-53, 75-94, 280-302, 466-613, 1175-1236, 1466-1586`; `assets/translations/en.json:365`; `lib/utils/auth_navigation.dart:34-46` | 2026-12-24 | Yes | DS-113, DS-114, UI-093, UI-094, DR-094, DR-165, DR-166, DF-011-F004, DF-011-F008 |
| DF-011-E008 | Source citation | Flutter (API client) | Mobile snapshot: `lib/data/api_services/alababee_api.dart:611-642` | 2026-12-24 | Yes | DS-107 to DS-114 |
| DF-011-E009 | Source citation | Backend | Backend snapshot: `main/config/SecurityConfig.kt:175-176, 183-184`; `main/order/deliveryflow/api/CaptainControllers.kt:58-188`; `main/order/deliveryflow/api/CaptainInviteLandingController.kt:34-48`; `main/order/deliveryflow/service/CaptainInvitePageRenderer.kt:30-44`; `main/order/deliveryflow/exception/CaptainInviteExceptions.kt:122-135` | 2026-12-24 | Yes | DS-107, DS-110, DR-090, DF-011-F001 |
| DF-011-E010 | Source citation | Backend | Backend snapshot: `main/order/deliveryflow/service/CaptainActivationService.kt:92-100, 458-470, 489-506, 519-537`; `main/order/deliveryflow/dto/CaptainDtos.kt:98-120`; `main/order/deliveryflow/repo/DeliveryFlowRepositories.kt:55-60` | 2026-12-24 | Yes | DS-108, DS-110, DS-112, DR-091, DR-092, DF-011-F001, DF-011-F002 |
| DF-011-E011 | Source citation | Backend | Backend snapshot: `CaptainActivationService.kt:142-196, 304-456`; `main/order/deliveryflow/service/CaptainPasswordAttemptLimiter.kt:21-41`; `main/auth/service/UserAdminService.kt:478, 505-522` | 2026-12-24 | Yes | DS-112, DS-113, DR-093, DF-011-F002, DF-011-F006 |
| DF-011-E012 | Source citation | Backend | Backend snapshot: `CaptainActivationService.kt:102-140, 198-294, 478-487`; `main/order/deliveryflow/domain/CaptainVehicleTypeRules.kt:52-69`; `main/order/deliveryflow/service/CaptainOrderService.kt:965-973`; `main/auth/service/UserManagementService.kt:596-619` | 2026-12-24 | Yes | DS-114, UI-093, DR-094, DR-165, DR-166, DF-011-F004, DF-011-F005, DF-011-F008 |
| DF-011-E013 | Source citation | Backend | Backend snapshot: `main/shops/services/product/ImageStorageService.kt:258-288`; `main/config/WebMvcConfig.kt:15-22`; `main/config/SecurityConfig.kt:201-206`; `main/shops/controller/other/StaticImageController.kt:32-55` | 2026-12-24 | Yes: the default upload host is not recorded | DS-114, DF-011-F003 |
| DF-011-E014 | Source citation (DF-010 side) | Backend | Backend snapshot: `main/order/deliveryflow/service/VendorDeliveryService.kt:201-249, 286-324, 417-464, 470, 519-520`; `main/order/deliveryflow/service/CaptainInviteSmsDispatcher.kt:21-32` | 2026-12-24 | Yes | UI-082 to UI-086, DR-086, DR-090, DF-011-F002 |
| DF-011-E015 | Source citation | DB | Backend snapshot: `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:30-34, 241-316`; resources: `db/migration/V96__delivery_flow_enhancement.sql:76-91`, `V97__captain_execution_phase2.sql:8-11`, `V108__captain_activation_account_created.sql:7-8` | 2026-12-24 | Yes | UI-085, DS-113, DS-114, DF-011-F002, DF-011-F005 |
| DF-011-E016 | Search record | Backend, CMS | `main/order/deliveryflow/admin/dto/DeliveryAdminDtos.kt:332-348` (no document field). `documentsJson` is read only by the activation service, the vendor service and the entity. CMS: `review_matrix.csv` DF-011 `cms` rows, re-run: no captain or activation page. `src/app/dashboard/shop/providers/document-types/drivers/page.tsx:32` manages driver document types that the wizard does not use. | 2026-12-24 | Yes | DS-114, DR-166, DF-011-F005 |
| DF-011-E017 | Search record | Backend, Flutter | `review_matrix.csv` DF-011 `external` FCM row, re-run: no push, notify or FCM call in `CaptainActivationService.kt`, `CaptainControllers.kt` or `captain_activation_screen.dart` | 2026-12-24 | Yes | DS-111, UI-091, DR-164 |
| DF-011-E018 | Source citation | Flutter | Mobile snapshot: `lib/presentation/screens/captain_flow/captain_home_screen.dart:446-460, 777-830, 913-965`; `lib/presentation/screens/captain_flow/widgets/captain_order_row.dart:198` | 2026-12-24 | Yes | UI-094, DR-095 |

Session evidence RTB-E026 (isolation) and RTB-E027 (the view intent, and the app-links plugin's debug line carrying the link) is registered in [RUNTIME.md](../RUNTIME.md) and cited directly.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-011 | DS-107 and DR-090 (entry routes). DS-110 and DR-092 (retry limits). DS-113, DS-114, UI-093, UI-094 and DR-094, DR-165, DR-166 (document review, approval, release to work). DR-086 and DR-164 through their product-decision links. | DS-107, DS-110, DS-113, DS-114, UI-093, UI-094 and these rules stay *Notes only* until it is decided. The build activates on submission with no review (DF-011-F005). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-011) | Drafted |
| Q-024 | UI-086 (invitation). UI-088 and UI-089 (masking, timer). UI-092 (password fields). UI-093 (document errors). DS-114 (completion feedback). DS-111 and DR-164 (what "notification" means). | DS-108, DS-109, DS-111 and UI-086, UI-091 stay *Notes only*. DR-093 and UI-092 are approved because the password rule is explicit. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-024) | Drafted |
| CF-013 | DS-108, DS-109 (UI-088, UI-089), DR-091. Consequence for DS-110 to DS-112 on UI-089. | Every UI-088 and UI-089 row stays *Notes only*. The build checks the registered digits, and its resend control sends nothing. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-013) | Drafted |

## 12. Findings

### DF-011-F001 · The server does not require the step 1 phone check

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-011 · DS-109 to DS-112 · UI-088, UI-089, UI-090 · DR-091, DR-092 |
| Affected actor | Invited captain; the vendor whose team the resulting account joins |
| Preconditions | A pending invitation link |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: with a pending link, call set-password and then complete without calling verify-phone; both are accepted. Calling verify-phone repeatedly with different digits is never refused. |
| Expected behaviour | Designed: the password step follows a successful verification (DS-112, *Verified • Verification succeeds*). A failed verification keeps the captain on step 1 (DS-110, DR-092). Implemented (declared in the code): step 1 is where "the captain proves they own the invited phone". |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `verifyPhone` compares the digits with the end of the stored number in a read-only transaction and records nothing ([`verifyPhone` CaptainActivationService.kt:92-100](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L92-L100)). set-password and complete load the invitation by token only, and their bodies carry no proof of step 1 ([`SetCaptainPasswordRequest` CaptainDtos.kt:98-120](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/CaptainDtos.kt#L98-L120)). verify-phone has no attempt limit; the only limiter covers existing-account password confirmation. The step 1 mask shows every digit except the four asked ([`maskPhone` CaptainActivationService.kt:519-537](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L519-L537)). The set-password and complete responses return the full number. Only the app enforces the step order. |
| Evidence IDs | DF-011-E005, DF-011-E009, DF-011-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The wizard steps are separate stateless calls, and the server keeps no verified state for an invitation. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None for a captain who follows the app |
| Business impact | The phone check gives no assurance. Anyone holding the link can create the account and activate without the digits, or find the digits in at most 10,000 tries. Rating basis: Medium rather than High. Even when enforced, the check asks for digits that anyone who knows the number has, and the vendor typed the number. The link is the real control, and the harm path through a leaked link is rated in DF-011-F002. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Record a verified state on the invitation when step 1 succeeds, with a short validity, and require it for set-password, uploads and complete. Limit attempts per invitation (proposed 5), after which a new link or code is needed. Return the full number only after activation. If CF-013 chooses a code, verify the code instead of the digits. |
| Alternatives | Check the digits or code in the same call as set-password, so that one request carries both |
| Acceptance criteria | set-password, uploads and complete return 4xx for an invitation that has not passed step 1. The sixth wrong attempt is refused. No response returns the full number before activation. |
| Retest requirements | Non-production backend with a fictional invitation: call the endpoints out of order; enter wrong digits repeatedly |
| Shared reference | None |
| Status | Draft |

### DF-011-F002 · The invitation link remains a reusable credential until the profile is submitted

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-011 · DS-107, DS-112, DS-113 · UI-086, UI-092 · DR-090 |
| Affected actor | Invited captain; a customer whose social-sign-in-only or dormant account sits behind the invited number |
| Preconditions | A pending invitation whose link has reached someone other than the captain: a forwarded SMS, a shared screenshot, a shared device, or logs |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: (1) The captain completes step 2 and stops. (2) Later, with no time limit, the holder of the same link calls set-password with a new password. The call replaces the captain's password, because the wizard created the account. (3) The holder signs in with the captain's number and that password and completes step 3 through the resume path. |
| Expected behaviour | Implemented (declared in the code): the landing page treats the token as "a one-off invite token", and removal revokes it because, in the words of a code comment, the SMS link works for whoever holds it. Proposed (security baseline): a bearer link expires; a resend replaces it and voids the old one; it stops allowing account changes once the account exists; it stays out of logs. No design or business statement covers the link's lifetime (Q-024). |
| Observed behaviour | Observed: build 19 accepted the link from a custom-scheme intent. The app-links plugin wrote the full link, including the placeholder token, to the device log at debug level (RTB-E027). Nothing else was observed. |
| Source-derived behaviour | Implemented: the token is a random 32-hex value. The lookup checks only that it exists and that the row is not DISABLED; the table has no expiry column, and nothing checks the invitation's age ([`loadByToken` CaptainActivationService.kt:458-470](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L458-L470), [`VendorCaptain` DeliveryFlowEntities.kt:241-316](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L241-L316)). A resend repeats the same token ([`resendInvite` VendorDeliveryService.kt:417-449](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L417-L449)). Only activation clears it. Until then, set-password re-sets the password of an account the wizard created, or of a dormant or social-only account it adopted, on every call ([`setPassword` CaptainActivationService.kt:142-196](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L142-L196)). The token travels in URL paths, both the landing page and every public API call. The manifest also accepts an http activation link on the API host; whether the SMS uses it depends on configuration that was not read (SYS-F001). The HTTPS filters declare no App Links verification, so the hand-off uses the custom scheme, which any installed app may also register. |
| Evidence IDs | DF-011-E003, DF-011-E009, DF-011-E010, DF-011-E011, DF-011-E014, DF-011-E015 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The token is single-use only at completion. Its lifetime, and the account changes it allows, were not bounded when step 2 began creating the account (V108). Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A person with a leaked link can take over a captain's new account before step 3, or set the password of a customer's social-sign-in account behind the invited number. As that captain, the person then receives the vendor's orders, with customer names, addresses and delivery PINs (DF-012). |
| Business impact | Personal-data and account exposure (D02). Rating basis: High (b) rather than Critical. The link is delivered only to the invited number by SMS, which prevents harm unless the link leaks. However, the leak paths are ordinary and the window has no end. |
| Operational impact | Support cannot tell a hijacked activation from a normal one; activation logs record captain IDs only |
| Recommendation type | Correct |
| Recommended correction | Give the invitation an expiry (product decides; proposed 7 days) and check it on every token call. Issue a new token on resend and re-invite, voiding the old one. Refuse set-password through the token once the account exists; the signed-in resume path already covers step 3. Add a per-token attempt limit. Keep the token out of logs, and prefer a verified App Link or a one-time exchange code over the custom-scheme URL. |
| Alternatives | Exchange the token for a short-lived wizard session on first open, and void the token at once |
| Acceptance criteria | The following are refused: a link older than the expiry, a link replaced by a resend, and a second set-password after the account exists. The device log carries no token. |
| Retest requirements | Non-production backend and a fictional invitation: resend, expiry, and a replay after step 2. Read the device log while opening the link. |
| Shared reference | The missing expiry and the code reused on resend are recorded from the invitation side in [DF-010-F006](../DF-010/REVIEW.md#df-010-f006--invitation-links-never-expire-and-a-reminder-resends-the-same-link). This finding records the activation-side impact that DF-010-F006 does not cover: until submission, the link re-sets the new account's password and can set a password on an existing account behind the invited number. |
| Status | Draft |

### DF-011-F003 · Captain identity documents are stored in the publicly served uploads folder

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-011 · DS-114 · UI-093 · DR-165, DR-166 |
| Affected actor | Invited captains |
| Preconditions | A captain has uploaded a profile photo or documents in the wizard |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: a request for a stored document's URL needs no token. |
| Expected behaviour | Proposed (privacy baseline): identity and criminal-record documents are readable only by authorized reviewers, through an authorized download. Implemented (declared in the code): captain delivery proofs are already denied (`/uploads/captain-proofs/**` is `denyAll`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: activation files are stored in folder `captains/activation` under a random name, and the returned URL sits under the upload base ([`storeActivationFile` CaptainActivationService.kt:102-140](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L102-L140), [`persistFile` ImageStorageService.kt:258-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L258-L288)). That folder is served at `/uploads/**`. The only exception is `/uploads/captain-proofs/**`, so the activation folder is public ([`addResourceHandler` WebMvcConfig.kt:15-22](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/WebMvcConfig.kt#L15-L22), [`denyAll` SecurityConfig.kt:201-206](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L201-L206)). The storage service logs each file's full public URL at INFO. The URLs are returned to the link holder, and to the same person's later invitations. |
| Evidence IDs | DF-011-E012, DF-011-E013 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | One public storage location serves every upload purpose, and the deny rule added for captain proofs does not cover the activation folder. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Anyone who obtains a URL can download, without signing in, a captain's driving licence, vehicle licence, non-criminal certificate and photo. Random names prevent guessing, but URLs appear in server logs and in the wizard's responses. Exposure cannot be reversed. |
| Business impact | Personal-data exposure, including criminal-record information, for every onboarded captain (D02) |
| Operational impact | Existing files need moving; a future review tool needs an authorized download |
| Recommendation type | Correct |
| Recommended correction | Store activation files in a private location, or add `captains/activation` to the denied paths, and serve them only through an endpoint that checks reviewer rights. Stop logging full file URLs. Migrate existing files. |
| Alternatives | Short-lived signed URLs issued to reviewers |
| Acceptance criteria | A captain document URL returns 401 or 403 without an authorized token, while catalogue images stay public |
| Retest requirements | Upload a fictional document on the non-production backend; fetch it anonymously, as a vendor, as the captain and as an administrator |
| Shared reference | [SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory) is the root cause across upload purposes; this finding records the captain activation documents |
| Status | Draft |

### DF-011-F004 · Required documents are enforced only in the app; the server activates without them and accepts any URL

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-011 · DS-114 · UI-093 · DR-165, DR-166 |
| Affected actor | Invited captain; the vendor and customers who rely on a documented captain |
| Preconditions | A pending invitation link |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: call complete with an empty document list, or with URLs that were not uploaded through this invitation; the captain is activated. |
| Expected behaviour | Designed: driver's licence, vehicle licence and non-criminal certificate are required (DR-165, DR-166). README 24.3: the server governs enforcement. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the app blocks *Done* until the three documents are uploaded ([`_canSubmitProfile` captain_activation_screen.dart:466-539](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L466-L539)). The server stores documents only when the list is non-empty, and checks neither the types present nor where the URLs point ([`activate` CaptainActivationService.kt:198-270](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L198-L270)). By contrast, the server does enforce the vehicle type ([`resolveForActivation` CaptainVehicleTypeRules.kt:52-69](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/CaptainVehicleTypeRules.kt#L52-L69)). The document record holds a type and a URL only, so the certificate's date is never captured. |
| Evidence IDs | DF-011-E007, DF-011-E012 |
| Evidence status | Partially Collected |
| Implementation assessment | Partial Match |
| Root cause | The document requirement was placed in the client; the server treats documents as optional prefill. Basis: source-derived. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A captain can become active with no documents, or with documents that are not their own, by calling the API directly |
| Business impact | Weakens any future review: the record may not hold the three documents at all |
| Operational impact | Reviewers, once they exist, may find incomplete records |
| Recommendation type | Correct |
| Recommended correction | On complete, require the three document types for a first registration. Accept only URLs or storage keys issued by this invitation's upload. Capture the certificate's issue date if Q-011 assigns the validity check. |
| Alternatives | Store document references by upload ID instead of URL, which makes ownership checks implicit |
| Acceptance criteria | complete returns 400 when a required type is missing, or when a URL was not issued for this invitation |
| Retest requirements | Non-production backend: complete with no documents, two documents, and a foreign URL |
| Shared reference | None |
| Status | Draft |

### DF-011-F005 · Nobody reviews captain documents before activation, and no tool shows them

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-011 · DS-114 · UI-093, UI-094 · DR-094, DR-165, DR-166 |
| Affected actor | Operations; vendors; customers served by new captains |
| Preconditions | A captain submits step 3 |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: submission sets the captain ACTIVE in the same call, and no endpoint or page returns the stored documents to a reviewer. |
| Expected behaviour | Intended (ticket): "Activation authority and its timing require a decision". The handoff leaves "the post-submission reviewer and release-to-work transition open". Designed: a non-criminal certificate "valid within the last three months" is required, which implies a check. No reviewer is designated (Q-011). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `activate` sets ACTIVE and OFFLINE at once ([`activate` CaptainActivationService.kt:198-270](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L198-L270)). The status set has no review state ([`CaptainStatus` DeliveryFlowEntities.kt:30-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L30-L34)). The admin captain record has no document field ([`AdminCaptainDto` DeliveryAdminDtos.kt:332-348](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/dto/DeliveryAdminDtos.kt#L332-L348)). The vendor team list carries none either, and the CMS has no captain page (DF-011-E016). An administrator can suspend a captain only through the admin API, which has no CMS page (SYS-F004). |
| Evidence IDs | DF-011-E012, DF-011-E015, DF-011-E016 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The design leaves activation authority open, and the build chose immediate activation, without a status, queue or viewer for review. Assessment *Not Applicable*: there is no designed behaviour to compare with; this is a gap in the business rules. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | Customers receive deliveries from captains whose licences and criminal-record certificate nobody has examined |
| Business impact | Trust, safety and legal exposure. The certificate is collected but never checked. Rating basis: High, because it affects every onboarded captain and gives captains access to customer personal data. Not Critical, because harm needs an unsuitable person, and the vendor chooses whom to invite. |
| Operational impact | No queue, no reviewer record, and no way to request corrections |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide the reviewer under Q-011, then add a PENDING_REVIEW status after submission. Show the documents to that reviewer only (CMS page or vendor screen), record the decision and reviewer, and allow rejection with a reason and resubmission. Keep orders closed until approval. |
| Alternatives | Activate at once but require review within a set time, with automatic suspension if not reviewed (weaker) |
| Acceptance criteria | A submitted captain cannot receive orders until a designated reviewer approves. The decision and reviewer are recorded. A rejected captain sees the reason and can resubmit. |
| Retest requirements | Non-production backend: submit, approve, reject and resubmit with fictional documents; confirm that no orders can be assigned before approval |
| Shared reference | None (the missing CMS page for the delivery admin API is part of SYS-F004) |
| Status | Draft |

### DF-011-F006 · Activation re-enables an account that an administrator deactivated

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-011 · DS-113 · UI-092 |
| Affected actor | CMS administrator; the owner of a deactivated account; any vendor who invites the number |
| Preconditions | An account deactivated by an administrator that keeps its phone number; any vendor invites that number |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: deactivate a fictional account in the CMS, invite its number from a vendor account, and complete step 2 through the link. The account becomes active and verified, with the new password. |
| Expected behaviour | Proposed, as for DF-024-F009: an account an administrator deactivated stays deactivated until an administrator restores it. Implemented (declared in the code): sign-in refuses inactive accounts (DF-024). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: any account whose owner cannot sign in is treated as dormant ("admin-deleted, or a signup that never completed verification") and adopted. It is set active, e-mail verified, phone verified and undeleted, and given the wizard's password ([`resolveAccount` CaptainActivationService.kt:304-361](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L304-L361), [`ensureCaptainCanSignIn` CaptainActivationService.kt:408-456](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/CaptainActivationService.kt#L408-L456)). Administrator deactivation keeps the phone, so the account is found ([`isActive` UserAdminService.kt:478](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserAdminService.kt#L478)). Administrator deletion releases the phone, so deleted accounts are normally not found ([`deleteUser` UserAdminService.kt:505-522](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserAdminService.kt#L505-L522)). |
| Evidence IDs | DF-011-E011 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The account model has no status that separates "pending verification" from "deactivated", so the adoption step cannot tell them apart. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None for accounts in good standing |
| Business impact | A deactivation, for example for fraud or abuse, can be undone by any vendor's invitation, including through a shop the same person controls (DF-028 self-registration). The person regains the account with a new password and becomes a captain. Rating basis: README 29.2 High (b), the same as DF-024-F009: an access defect that needs the invited phone. |
| Operational impact | Administrators may believe an account is blocked when it is not |
| Recommendation type | Correct |
| Recommended correction | Adopt only accounts pending verification. For a deactivated or locked account, stop at step 2 with an agreed message and notify operations. |
| Alternatives | Separate status values for pending verification and deactivated, shared with DF-024-F009 |
| Acceptance criteria | A deactivated account stays inactive after an invitation to its number, and step 2 is refused |
| Retest requirements | Non-production backend: deactivate a fictional account, invite its number, run step 2 |
| Shared reference | SYS-F023. Flow-specific impact: captain activation, which also sets the wizard's password |
| Status | Draft |

### DF-011-F007 · The activation error state offers only Retry, even for a used, withdrawn or invalid link

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-011 · DS-107 · error view before UI-087 |
| Affected actor | Invited captain |
| Preconditions | The invitation cannot be loaded: offline (observed), or the link is invalid, already used or withdrawn (source-derived) |
| Reproduction steps | Observed: open the activation link with the network off; the screen shows a message and *Retry*. Source-derived: open a used link; the same view shows *This invitation link is invalid or has expired* and *Retry*. |
| Expected behaviour | No error or offline state is designed. Proposed (platform practice): the error names its cause and offers a way forward. That means *Retry* for a network failure; sign-in or *Contact your vendor* for a used or withdrawn link; and a visible way to leave. |
| Observed behaviour | Observed: message and *Retry* only, with no back or close control. The UI hierarchy has these two elements only (DF-011-E001). |
| Source-derived behaviour | Implemented: one view serves every load failure; a second action exists only for a resumed wizard ([`_errorView` captain_activation_screen.dart:644-716](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L644-L716)). Activation clears the token, so tapping the SMS link again after activating returns "invalid or has expired", and the *already activated, log in* view cannot be reached by link. Server messages are English in both languages. System Back would lead to the sign-in screen underneath (not observed). |
| Evidence IDs | DF-011-E001, DF-011-E004, DF-011-E010 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | Error states were not designed, and the wizard treats every load failure as retryable. Assessment *Not Applicable*: there is no designed state to compare with. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A captain who reopens the link after activating, or whose invitation was withdrawn, sees "invalid or expired" with only *Retry* and no guidance |
| Business impact | Minor: avoidable support or vendor contacts |
| Operational impact | Possible contacts asking why the link "expired" |
| Recommendation type | Correct |
| Recommended correction | Distinguish offline, server, and invalid, used or withdrawn links. For a used link, show *already activated* with *Sign in*; for a withdrawn link, show *contact your vendor*. Add a close control. Translate the messages. |
| Alternatives | Make the server answer a used token with an *already activated* status rather than *invalid*, so that the existing view can be reached |
| Acceptance criteria | Each failure shows a specific message and a working next step, in English and Arabic |
| Retest requirements | Offline, used link, withdrawn link and server error, in both languages |
| Shared reference | None |
| Status | Draft |

### DF-011-F008 · A newly activated captain is sent to sign-in instead of the dashboard

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-011 · DS-114 · UI-093, UI-094 |
| Affected actor | Invited captain |
| Preconditions | A fresh wizard opened from the link completes step 3 |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: complete step 3; a success snackbar appears, and the sign-in screen replaces the wizard. |
| Expected behaviour | Designed: DS-114, Complete Your Profile → Captain dashboard (alternate evidence: off-screen or unverified) |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the fresh path books the captain shell for the next sign-in, shows *Your captain account is ready! Log in to start delivering.* and clears the stack to sign-in. The resumed path opens the captain home ([`_submitActivation` captain_activation_screen.dart:541-613](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/captain_flow/captain_activation_screen.dart#L541-L613)). complete returns no session (DF-011-E012). |
| Evidence IDs | DF-011-E007, DF-011-E012 |
| Evidence status | Partially Collected |
| Implementation assessment | Partial Match |
| Root cause | The public activation issues no session, so the app must ask the captain to sign in. Basis: source-derived. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The captain re-types the number and the password just created. The sign-in limits and recovery issues of DF-024 apply at this moment. |
| Business impact | Minor friction at the point of first use |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Return a session from complete and open the next screen directly. That is the dashboard, or a *pending review* screen if Q-011 adopts a review. |
| Alternatives | Sign in automatically in the app with the credential just set |
| Acceptance criteria | After *Done*, the captain sees the designed next screen without signing in |
| Retest requirements | Non-production backend: fresh activation and resumed activation |
| Shared reference | None |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-011-R01 | D. Technical | Correct | Make the invitation a short-lived, verified credential (expiry, a new token on resend, a verified state required by the later steps, attempt limits, no password changes by token after the account exists, a session on completion, and no token in logs) | Corrects DF-011-F001, DF-011-F002 and DF-011-F008 together (DF-011-E005, DF-011-E010, DF-011-E011, DF-011-E014) | Yes: CF-013 (digits or code) and the link lifetime |
| DF-011-R02 | A. Business | Requires Product Decision | Add a captain document review before release to work: a pending review status, a reviewer view with authorized download, private storage, a recorded decision, and rejection with a reason and resubmission | Addresses DF-011-F003, DF-011-F004 and DF-011-F005 (DF-011-E012, DF-011-E013, DF-011-E016) | Yes: Q-011 (who reviews, timing, eligibility) |
| DF-011-R03 | C. UI/UX | Implement | Wizard error and exit states: separate offline, server and used or withdrawn link messages with a next step; a close control; network errors on step 1 not shown as a failed verification; translated server messages and SMS | DF-011-F007, NS-17, NS-19 (DF-011-E001, DF-011-E004, DF-011-E005) | No |
| DF-011-R04 | B. Product | Requires Product Decision | Ask an active captain to accept before a second vendor's team adds them (DF-010 path), and decide whether vendors may see a captain's documents | NS-13 (DF-011-E012, DF-011-E014); coordinate with the DF-010 review | Yes |

### DF-011-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: a link with no expiry; the same link on every resend; a phone check that the server does not require and that has no attempt limit; a password that the link can re-set until submission; activation on submission; a separate sign-in afterwards. |
| Intended behaviour | Designed: verify, then create a password, then complete the profile, with a resend timer (CF-013 open). Implemented (declared in the code): a one-off invite token; a code comment says the SMS link works for whoever holds it. |
| Identified problem | The link is the only effective control, it never expires, and it can still change the account after the account exists |
| Supporting evidence (IDs) | DF-011-E005, DF-011-E009, DF-011-E010, DF-011-E011, DF-011-E014, DF-011-E015 |
| Root cause | See DF-011-F001 and DF-011-F002 |
| User impact | The captain's steps stay the same. A captain whose link expired asks the vendor to resend it. |
| Business impact | Hypothesis: fewer hijacked or disputed activations. Not measured. |
| Operational impact | Vendors may resend more links; SMS cost if a code is adopted |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the link holds a token valid for a fixed period (product decides; proposed 7 days) and voided by a resend. Opening it exchanges the token for a wizard session. Step 1 verifies a code sent to the invited number, or the digits if CF-013 keeps them, with 5 attempts. The server records the verified state and requires it for the later calls. Once the account exists, the remaining step runs on the account. Completion returns a session and opens the next screen: the dashboard, or *pending review* under Q-011. |
| Alternatives, with advantages and disadvantages | (a) Minimal: expiry, rotation, verified state and attempt limit only. Smallest change; the digits stay weak. (b) Code by SMS: a real possession check at activation time; SMS cost and gateway dependency. (c) Link only: remove step 1. Simplest, but weakest if the link leaks. |
| Dependencies and implementation considerations | CF-013; Q-024 (timers, lifetime); DF-010 (resend and re-invite); the SMS gateway shared with DF-024; DF-024 sign-in for the resume path |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: no activation completes without passing step 1, and no link works after expiry or a resend. Measure with server counts of refused out-of-order calls and expired-link opens. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-011-F001, DF-011-F002 and DF-011-F008 |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (CF-013, link lifetime) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["SMS link (no expiry, same on resend)"] --> a2["Step 1 digits (not required by server)"] --> a3["Step 2 account (password re-settable by link)"] --> a4["Step 3 -> ACTIVE"] --> a5["Sign-in"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["SMS link (expires, voided by resend)"] --> b2["Exchange for wizard session"] --> b3["Step 1 code or digits, 5 attempts, recorded"] --> b4["Step 2 account (link spent for password changes)"] --> b5["Step 3 submit"] --> b6["Session: dashboard or pending review (Q-011)"]
  end
```

### DF-011-R02 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: submission activates the captain at once. Documents are optional on the server and stored in a public folder, and no tool shows them. |
| Intended behaviour | Intended (ticket): activation authority and timing need a decision. Designed: licences and a recent non-criminal certificate are required. |
| Identified problem | Documents are collected but never examined, and they are exposed |
| Supporting evidence (IDs) | DF-011-E012, DF-011-E013, DF-011-E015, DF-011-E016 |
| Root cause | See DF-011-F003, DF-011-F004 and DF-011-F005 |
| User impact | Captains wait for approval before working, and see the status and any rejection reason |
| Business impact | Hypothesis: lower safety and legal risk from unsuitable captains. Not measured. |
| Operational impact | Reviewer time per captain; a review page to build |
| Recommended future behaviour (To-Be, Proposed) | Proposed: on *Done*, the captain becomes PENDING_REVIEW and sees *Profile submitted, pending review*. The vendor sees *Pending review*. The designated reviewer (Q-011) opens the documents through an authorized download, checks the certificate date, and approves or rejects with a reason. On approval, the captain is notified and can go online. On rejection, the captain corrects and resubmits. Files are kept private. |
| Alternatives, with advantages and disadvantages | (a) Operations review in the CMS: consistent platform standard, and documents seen by few people; needs operator capacity. (b) Vendor review in the app: fast and close to the relationship, but sensitive documents reach many vendors and standards vary. (c) Activate first and audit later: no delay, but unsuitable captains work in the meantime. |
| Dependencies and implementation considerations | Q-011; SYS-F014 and DF-011-F003 (private storage); SYS-F004 (CMS page); DF-010 roster labels; DF-012 assignment checks on status |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: every active captain has three reviewed documents on file. Measure: the share of active captains with a recorded approval, and the review lead time. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-011-F003, DF-011-F004 and DF-011-F005 |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (reviewer, timing, eligibility) |

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-011 (whole flow) | Notes only | Partial Match | Partially Collected | DF-011-E001, DF-011-E003, DF-011-E007, DF-011-E010, DF-011-E011, DF-011-E012, DF-011-E013 | Built end to end in the source. Build 19 opens the wizard from the link (observed offline only). The server does not enforce the phone check or the required documents. Activation is immediate with no review, and documents are publicly served. The design waits for Q-011, Q-024 and CF-013. |
| `DF-011/DS-107` | Approve | Unverified | Partially Collected | DF-011-E001, DF-011-E002, DF-011-E003, DF-011-E004, DF-011-E009 | The link opens the activation wizard ahead of onboarding and sign-in (observed). The invitation link has no expiry. Allowed entry routes wait for Q-011. |
| `DF-011/DS-107/UI-086` | Notes only | Unverified | Partially Collected | DF-011-E014 | The SMS says the vendor invited you and links to the account set-up; English only. Wording and lifetime wait for Q-024. |
| `DF-011/DS-107/UI-087` | Approve | Unverified | Partially Collected | DF-011-E001, DF-011-E004 | Welcome screen with the vendor's name and *Get Started* is built; not yet observed (needs a backend). |
| `DF-011/DS-108` | Notes only | Unverified | Partially Collected | DF-011-E004, DF-011-E005, DF-011-E010 | *Get Started* opens step 1 with the masked number and four boxes. Digits versus a code waits for CF-013. |
| `DF-011/DS-108/UI-087` | Approve | Unverified | Partially Collected | DF-011-E004 | *Get Started* leads to step 1, as designed. |
| `DF-011/DS-108/UI-088` | Notes only | Unverified | Partially Collected | DF-011-E005, DF-011-E010 | Built. The mask leaves all but the four requested digits visible. Waits for CF-013 and Q-024. |
| `DF-011/DS-109` | Notes only | Unverified | Partially Collected | DF-011-E005 | Four digit boxes. The resend control only clears the boxes; no code is sent. Waits for CF-013. |
| `DF-011/DS-109/UI-088` | Notes only | Unverified | Partially Collected | DF-011-E005 | As UI-088 above. |
| `DF-011/DS-109/UI-089` | Notes only | Unverified | Partially Collected | DF-011-E005 | A 45-second timer leads to a resend that sends nothing. Waits for CF-013. |
| `DF-011/DS-110` | Approve | Unverified | Partially Collected | DF-011-E005, DF-011-E009, DF-011-E010 | Inline failure message on the same screen. No attempt limit on the server. Retry limits wait for Q-011. |
| `DF-011/DS-110/UI-089` | Notes only | Unverified | Partially Collected | DF-011-E005 | As UI-089 above. |
| `DF-011/DS-110/UI-090` | Approve | Unverified | Partially Collected | DF-011-E005 | The designed inline message is built. It also appears for network errors. |
| `DF-011/DS-111` | Notes only | Unverified | Partially Collected | DF-011-E005, DF-011-E017 | Success is an in-screen banner; no other notification is sent. Its meaning waits for Q-024. |
| `DF-011/DS-111/UI-089` | Notes only | Unverified | Partially Collected | DF-011-E005 | As UI-089 above. |
| `DF-011/DS-111/UI-091` | Notes only | Unverified | Partially Collected | DF-011-E005, DF-011-E017 | The designed success text is shown in the screen for 0.9 seconds. |
| `DF-011/DS-112` | Approve | Partial Match | Partially Collected | DF-011-E005, DF-011-E006, DF-011-E010, DF-011-E011 | The app opens the password step only after verification. The server accepts the password step without it. |
| `DF-011/DS-112/UI-089` | Notes only | Unverified | Partially Collected | DF-011-E005 | As UI-089 above. |
| `DF-011/DS-112/UI-092` | Approve | Unverified | Partially Collected | DF-011-E006 | Password and confirmation with live rule rows are built. |
| `DF-011/DS-113` | Approve | Unverified | Partially Collected | DF-011-E006, DF-011-E011 | The password step creates or links the account. The link can re-set that password until submission, and a deactivated account is re-enabled. |
| `DF-011/DS-113/UI-092` | Approve | Unverified | Partially Collected | DF-011-E006 | *Continue* saves the password and opens the profile step. |
| `DF-011/DS-113/UI-093` | Approve | Unverified | Partially Collected | DF-011-E007 | Profile fields and three required document cards are built. The reviewer waits for Q-011. |
| `DF-011/DS-114` | Notes only | Partial Match | Partially Collected | DF-011-E007, DF-011-E012, DF-011-E016 | *Done* activates at once, with no review. The server does not require the documents. A fresh activation ends at sign-in. Approval waits for Q-011. |
| `DF-011/DS-114/UI-093` | Notes only | Unverified | Partially Collected | DF-011-E007, DF-011-E012 | *Done* waits for the documents in the app only. |
| `DF-011/DS-114/UI-094` | Notes only | Unverified | Partially Collected | DF-011-E007, DF-011-E018 | The dashboard is reached after sign-in. Its content is reviewed in DF-012 and DF-013. Release to work waits for Q-011. |
| `DF-011/UI-082` | Notes only | Unverified | Partially Collected | DF-011-E014 | Vendor screen, assessed in DF-010. |
| `DF-011/UI-083` | Notes only | Unverified | Partially Collected | DF-011-E014 | Vendor screen (DF-010). It creates the invitation this flow uses. |
| `DF-011/UI-084` | Notes only | Unverified | Partially Collected | DF-011-E014 | Vendor screen (DF-010). |
| `DF-011/UI-085` | Notes only | Unverified | Partially Collected | DF-011-E014, DF-011-E015 | The Pending Activation entry becomes Active when this flow completes. |
| `DF-011/DR-086` | Notes only | Unverified | Partially Collected | DF-011-E014 | Invitation by name and mobile is built, with a vehicle type as well (DF-010). Reviewer and activation wait for Q-011. |
| `DF-011/DR-090` | Approve | Unverified | Partially Collected | DF-011-E003, DF-011-E009, DF-011-E014 | Onboarding starts from the vendor's link; an active captain can be added without one (DF-010). Entry routes wait for Q-011. |
| `DF-011/DR-091` | Notes only | Unverified | Partially Collected | DF-011-E005, DF-011-E010 | Last four digits, masked number and timer are built. Digits versus a code waits for CF-013. |
| `DF-011/DR-092` | Notes only | Unverified | Partially Collected | DF-011-E005, DF-011-E010 | Inline message built; no retry limit. Limits wait for Q-011. |
| `DF-011/DR-093` | Approve | Unverified | Partially Collected | DF-011-E006, DF-011-E011 | Rule enforced in the app and on the server. |
| `DF-011/DR-094` | Approve | Unverified | Partially Collected | DF-011-E007, DF-011-E012 | Five profile fields built; only the vehicle type and documents are required. Review waits for Q-011. |
| `DF-011/DR-095` | Notes only | Unverified | Partially Collected | DF-011-E018 | Dashboard content matches the rule in the source; reviewed in DF-012 and DF-013. |
| `DF-011/DR-164` | Notes only | Unverified | Partially Collected | DF-011-E005, DF-011-E017 | Only an in-screen success message. Whether a notification is meant waits for Q-024. |
| `DF-011/DR-165` | Approve | Partial Match | Partially Collected | DF-011-E007, DF-011-E012 | Licences required in the app only; the server activates without them. |
| `DF-011/DR-166` | Notes only | Partial Match | Partially Collected | DF-011-E007, DF-011-E012, DF-011-E016 | Certificate required in the app only. *Valid within the last 3 months* is a caption; nobody checks it. |

## 15. Remaining limitations

- Runtime: only the offline entry state was observed, in one screenshot in English. Token validation, the four steps, account creation, activation and the vendor-side change need an approved non-production backend, a fictional vendor and a genuine test invitation (README open item 2). The HTTPS SMS link and the landing page were not exercised.
- Onboarding state at the time of capture is not recorded. System Back on the error view was not tried. Arabic, TalkBack and large fonts were not exercised for this flow.
- Figma is unavailable (D06). Node IDs are kept, no visual equivalence is claimed, and whether the design marks the vehicle type as required cannot be checked. The DF-023 prototype bindings for UI-087 to UI-092 are hover effects only and add no transition evidence.
- The source declares build 16 and the runtime is build 19 (D07). Every source-derived statement is unverified for build 19.
- Configuration was not read: the public base URL of the SMS link (HTTPS or HTTP), the upload base URL, file size and extension limits, and whether server or proxy access logs record URL paths.
- DF-010 is drafted in parallel. The token's creation, sending, resending and revocation are taken from the backend source here and should be reconciled with that review.
- The SMS gateway's delivery and the text received on a handset are unverified.
- The in-memory password-attempt limiter applies per server instance; the deployment topology is unknown.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 39 of 39 flow items and 3 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-011 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:42.840Z) |
| Native submission status | Submitted in the explorer and exported natively; 42 records in the flow export |
| Expected scoped decision items | 39 |
| Submitted scoped decision items | 39 |
| Approved count | 14 |
| Rejected count | 0 |
| Notes-only count | 25 |
| Linked questions answered | 2 (Q-011, Q-024) |
| Linked conflicts answered | 1 (CF-013) |
| Missing review items | 0 |
| Pending management decisions | CF-013, Q-011, Q-024 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Partially observed: the activation link opened offline and showed its error state; the rest is behind a backend |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `9289d1199deb8ed0545eeca9490f9d89ba2b69b140be29a9ae88579d3a0143af`) |

### Submission summary

- **Overall engineering assessment.** The designed invitation journey, from the vendor's SMS link through phone verification, password creation and the profile with three required documents, is clear and is built end to end in the supplied source. Build 19 was observed only at the entry: offline, the activation link opened the wizard directly and stopped at a network error before the welcome screen. The flow stays Notes only because activation authority, document review and the verification method are open decisions.
- **Main strengths.** The link routes straight to the activation wizard; the welcome, the step 1 masked number with four digit boxes, the inline "Failed to Verify please try again" message, the password rules (checked in the app and on the server) and the profile form with three required document cards match the design; and a captain who stops after step 2 can sign in and resume.
- **Main concerns.** The server does not require the step 1 phone check and sets no attempt limit (DF-011-F001). The link stays a reusable credential that can re-set the account password until submission and never expires (DF-011-F002, High). Identity and criminal-record documents are stored in a publicly served folder (DF-011-F003, High). Required documents are enforced only in the app (DF-011-F004). Activation re-enables an administrator-deactivated account (DF-011-F006, High). The error view offers only "Retry" (DF-011-F007).
- **Remaining implementation risks.** the full link is written to the device log, server messages are English only, a fresh activation ends at sign-in rather than the dashboard (DF-011-F008), and there is no runtime evidence beyond the offline entry.
- **Remaining business decisions.** Q-011 (entry routes, retry limits, who reviews documents and when a captain may start work), Q-024 (invitation wording, masking, notifications) and CF-013 (registered digits versus a sent code). In the current build, submission activates the captain at once with no review (DF-011-F005); this needs a business decision, not only a fix.
- **Recommended improvements.** Enforce the phone check and an attempt limit on the server, expire and replace invitation links, restrict document access to authorized reviewers, require the documents on the server and preserve administrator deactivation. The product owner should decide Q-011 and CF-013. Retest the journey on build 19 with a genuine test invitation in an isolated environment. Evidence: partially observed in build 19 (offline, entry only); source verified (build 16); runtime pending; business decision pending: Q-011, Q-024, CF-013.
- **Outstanding evidence limitations.** Partially observed: the activation link opened offline and showed its error state; the rest is behind a backend. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 7 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-011/DS-107` | Notes only | Approve | Opening the invitation link into the captain wizard is clear and was partly observed in build 19; the entry-route question under Q-011 concerns other routes and does not change this one. |
| `DF-011/DS-110` | Notes only | Approve | The designed failure path (an inline message on the same screen) is clear and buildable; retry limits under Q-011 would add a limit without changing this transition. |
| `DF-011/DS-113` | Notes only | Approve | Saving the password and moving to the profile step is clear; Q-011 governs document review after submission, not this transition. |
| `DF-011/DS-113/UI-093` | Notes only | Approve | On arrival the profile screen presents the designed fields and required document cards clearly; who reviews the documents (Q-011) is judged at DS-114. |
| `DF-011/DR-090` | Notes only | Approve | The rule is clear and its entry was partly observed in build 19; Q-011 asks whether other routes are allowed, which does not change this depicted path. |
| `DF-011/DR-094` | Notes only | Approve | The profile fields are clear and buildable; Q-011 governs document review and release to work, which is judged at DS-114. |
| `DF-011/DR-165` | Notes only | Approve | Requiring the driver and vehicle licences is explicit design text and buildable; who reviews them under Q-011 does not change the requirement. |
