# DF-016 · Move a parcel between lockers: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Intended (ticket): move a parcel between lockers. An external driver collects a parcel that the sender has put in a locker and places it in the recipient's locker. Designed: the driver scans the sender's dispatch QR and opens a secure link. The driver then enters a one-use security code and gives a name and phone number. The driver travels to the sender's locker, opens it with a locker OTP and collects. The driver travels to the recipient's locker, opens it with an OTP and deposits. A delivered notification follows; it is drawn as a placeholder only. |
| Main users | External couriers. Implemented: a courier is either a registered 3lababee user who works the job in the app, or a guest with no account who works it on a public web page reached through an SMS link (V124). Senders invite and release couriers (DF-015). The recipient's account is notified and collects afterwards. The system sends SMS and pushes and runs scheduled jobs. |
| Current implementation | Implemented: the build has no QR. The sender names the courier by phone number when creating the dispatch or later (DF-015). The server creates an invitation with a random 12-character token, valid for 12 hours while unanswered (code default), and sends the link `/d/{token}` by SMS. A registered courier also gets a push. A registered courier works the job in the courier screen (Invitations, Active, History) over `/api/v1/user/dispatch/courier/**`, which takes the identity from the session token. A guest works it on a bilingual server-rendered page under `/d/**`, which needs no sign-in. The guest accepts by typing a name and acknowledging that the fee is agreed outside 3lababee. Before each door opening, the guest verifies a six-digit SMS code; one verification lasts 30 minutes (code defaults). The registered courier opens doors without a code. The server opens each leg once through the door funnel (COURIER_PICKUP, then COURIER_DROPOFF). Pickup and delivery are confirmed by separate taps. Order states: READY_FOR_DELIVERY → ASSIGNED_TO_DELIVERY → IN_TRANSIT → DELIVERED. Pushes go to the sender and the recipient's account. No money moves through the platform. There is no CMS or administrator view. |
| Main observations | Entry behaviour only was observed. A dispatch link with a placeholder token, opened in the app while signed out, shows the sign-in screen (OBS-1). Everything else is source-derived. The registered courier path is bound to the authenticated courier and the order. The guest token is generated securely, and guest door openings require the SMS code. Five findings. (1) Completing a leg is not tied to a door opening. If the courier confirms pickup before opening the door, the pickup door can no longer be opened. Delivery can be confirmed without opening the recipient's door, and the recipient is then told the parcel is in the locker. (2) A guest's link alone can record collection, delivery, failure and return, and it shows the parties' contact details. (3) A link opened in the app goes to sign-in and is dropped, and a guest invitation never appears in the app. (4) A stalled or failed relay has no deadline, escalation or operator tool. (5) A courier can be released after collecting the parcel, and the recipient can manage the sender's courier. Against the design: there is no QR scan (DS-156 *Missing*), no entry security code, no phone entry, no proof photo, no door-closed check and no arrival step. |
| Evidence limitations | Runtime reached only the app's entry: a custom-scheme link with a placeholder token, signed out (OBS-1). RTB-E014 marks the access boundary only. The server's guest page was not reached: there is no backend, no genuine invitation and no test SMS gateway. Figma is unavailable (D06). The source declares build 16; equivalence with build 19 is not assumed (D07). Configuration values were not read: invitation lifetime, verification window, OTP settings, public base URL, locker hardware switch and no-op option, collection grace, support contacts. No locker, board or device gateway was contacted. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 16 Approve, 1 Reject, 34 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for every item except three *Missing* items for the dispatch QR scan (DS-156; UI-117 at DS-156 and DS-157). The source reading is consistent for the navigation information and partly consistent for the link, entry, driver information, both door legs, deposit and notification. Design: *Approve* for the two navigation steps (DS-161, DS-166) and eight navigation and information screen rows. *Notes only* for the rest and the whole flow, until Q-004, Q-005, CF-010 and CF-015 are decided. Five findings: three High, two Medium. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 14/14 · screen-at-step items 28/28 · rules 9/9 · acceptance criteria 4/4 · linked Q 2 · linked CF 2 · findings 5 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-016 · Move a parcel between lockers |
| Domain | Lockers and parcels |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-016 · `local/workbooks/DF-016.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-016) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Move a parcel between lockers. |
| Business area | Lockers and parcels |
| Actors | Primary: External driver · others: System |
| Trigger | Scan the sender’s dispatch QR. |
| Preconditions | Sender has deposited the parcel. An order code and access to the two lockers are needed for the depicted path. |
| Inputs | Not stated in the ticket. Implemented, in order: (1) The invitation that the sender creates with the dispatch or later (DF-015): the courier's phone, a token and an expiry. (2) Acceptance. A guest types a name and ticks the fee acknowledgement on the page. A registered courier confirms in the app, which sends the fee acknowledgement. (3) The sender's deposit confirmation (DF-015), which makes the job ready for pickup. (4) The one-time SMS code (guest only). (5) Taps: *Open pickup locker*, *I took the package* or *Confirm pickup*, *Open receiver locker*, *Confirm delivery*, and *Cannot deliver?* with a reason and, on the page, a next step. |
| Outputs | Not stated in the ticket. Implemented, in order: (1) Invitation states PENDING → ACCEPTED, or DECLINED, EXPIRED or CANCELLED. (2) Order states READY_FOR_DELIVERY → ASSIGNED_TO_DELIVERY → IN_TRANSIT → DELIVERED, or DELIVERY_FAILED, or CANCELLED after a return. Each step writes a status-history row; a guest is recorded as `guest:` plus the phone. (3) Up to two door openings, one per leg, recorded by the door-open guard. (4) The sender's hold is completed at pickup; the recipient's hold is kept for collection. (5) Pushes to the sender and to the recipient's account at pickup, delivery and failure. English SMS to a guest: invitation, ready for pickup, code and cancellation. (6) No payment record: the fee is agreed outside 3lababee, and both acknowledgements are stored. |
| Completion condition | After deposit, Done leads to a delivered-notification placeholder. Source-derived: *Confirm delivery* records DELIVERED. The guest page then reads *Delivered*; the app shows a message and moves the job to History. The sender and the recipient's account receive pushes. |
| Upstream dependencies | DF-015 (linking steps DS-155, DS-156) |
| Downstream handoffs | None |
| Blocking decision | Branch · Q-004 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-159 precedes pickup navigation with order verification. | Source-derived: there is no order verification at entry. A guest accepts with a typed name and the fee acknowledgement, and proves the phone with an SMS code only before opening a door. A registered courier accepts in the app with no code. The designed order (code, then navigation) is not followed. To verify: a fictional guest invitation and a fictional registered courier on the non-production backend. | Partially Collected | DF-016-E002, DF-016-E005, DF-016-E006 |
| AC-2 | DS-164 shows the pickup instruction at the sender locker. | Source-derived: after a successful opening, the guest page shows the server's message *Take the package out and close the door.* The app shows its own *locker opened* message instead. To verify: open a test compartment on a simulated board. | Partially Collected | DF-016-E007, DF-016-E010 |
| AC-3 | DS-168 shows placement at the recipient locker. | Source-derived: after a successful opening, the guest page shows *Place the package inside and close the door.*; the app shows its own message. With no recipient locker, the page says to hand the parcel over in person. To verify: as AC-2, on the recipient's compartment. | Partially Collected | DF-016-E008, DF-016-E010 |
| AC-4 | DS-169 points to notification copy. | Source-derived: the sender is pushed *Package delivered*, and the recipient's account *Your package is in your locker* / *Open your locker to collect the package.*, in English by default. The guest page reads *Delivered — Thank you. The sender has been told.* To verify: complete a test relay in English and Arabic and read both notifications. | Partially Collected | DF-016-E005, DF-016-E014 |

### Current journey (As-Is)

Implemented (source snapshot). Only the app's link entry was observed in build 19 (OBS-1).

1. The sender creates the dispatch and names the courier by phone (DF-015). The server creates an invitation with a random token. It sends an SMS with the link `/d/{token}` to that phone, plus a push if the phone belongs to an active account.
2. A registered courier accepts in the app's courier screen. A guest opens the link in a browser, types a name, ticks the fee acknowledgement and taps *Accept delivery*.
3. Until the sender confirms the deposit, the job waits. The guest is then sent the link again, and the registered courier a push.
4. Pickup: the job shows the sender, the pickup locker with a map, and the slot. A guest requests and enters an SMS code. *Open pickup locker* opens the sender's compartment once. *I took the package* or *Confirm pickup* records the pickup (IN_TRANSIT) and tells the sender.
5. Drop-off: the job shows the receiver's locker and name. A guest whose verification is older than the window enters a new code. *Open receiver locker* opens once. *Confirm delivery* records DELIVERED and tells the sender and the recipient.
6. With no recipient locker, the courier hands the parcel over in person and confirms.
7. On failure, the courier reports a reason. After pickup, the courier then hands the parcel over in person, returns it to the sender (the order closes as CANCELLED), or contacts support.

```mermaid
flowchart TD
  S["Sender names courier by phone (DF-015)"] --> I["Invitation: token, 12 h while pending"]
  I -- "Registered" --> P["Push + SMS; app courier screen"]
  I -- "No account" --> G["SMS link /d/token"]
  G -- "Opened in browser" --> GP["Guest page: name, fee tick, Accept"]
  G -. "Opened in app" .-> SI["Sign-in; token dropped (OBS-1, F003)"]
  P --> AC["Accepted"]
  GP --> AC
  AC --> W{"Sender confirmed deposit?"}
  W -- No --> WD["Waiting for deposit"]
  WD --> W
  W -- Yes --> RP["Pickup panel: sender, locker, map"]
  RP -- "Guest" --> C1["Send code, verify (window 30 min)"]
  C1 --> O1["Open pickup locker (once)"]
  RP -- "Registered" --> O1
  RP -. "Confirm before opening (F001)" .-> CP
  O1 --> CP["I took the package: IN_TRANSIT"]
  CP --> DP["Drop-off panel: receiver locker, map"]
  DP --> O2["Open receiver locker (once)"]
  DP -. "Confirm without opening (F001)" .-> CD
  O2 --> CD["Confirm delivery: DELIVERED, pushes"]
  RP --> F["Cannot deliver: reason"]
  DP --> F
  F --> R["After pickup: in person, return, or support"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-156 · Driver scans the QR code

| Field | Value |
|---|---|
| Actor | External driver. Implemented: either a registered user named by the sender, or a guest with no account who is invited by phone. |
| User action | Driver scans the QR code |
| Expected system response (Designed) | Receive QR and access code → Scan the Order QR Code (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. No scan exists in the source. The only observation is the link entry (OBS-1, DF-016-E001); RTB-E014 marks the access boundary. |
| Source-derived behaviour (Implemented) | Implemented: there is no dispatch QR, and the courier scans nothing. The sender names the courier by phone number in the dispatch request or later. The server checks eligibility: the sender and the recipient themselves are refused, and a phone with no active account is accepted as a guest. It then creates an invitation in the same transaction as the dispatch (DF-016-E002, DF-016-E003). The link reaches the courier by SMS, plus a push for a registered courier (DF-016-E002). A completed search found no dispatch QR in the app's scanners or in the dispatch server code (DF-016-E013). DR-111: READY_FOR_DELIVERY is recorded when the sender confirms the deposit, not on a scan (DF-016-E003). |
| Source-derived reading | Not implemented |
| Next state | Implemented: invitation PENDING; SMS (and push) to the courier |
| Alternative branches | Inviting the same courier again re-sends the same invitation. Inviting a different courier cancels the pending one. After pickup, a replacement must be a registered user (DF-016-E002). |
| Error scenarios | Implemented: an SMS failure is stored on the invitation as a reason. Two reminders follow after 120 minutes (code defaults) (DF-016-E002). Unverified: SMS delivery. |
| Screens | UI-115, UI-117 |
| Rules | DR-111 |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E002, DF-016-E003, DF-016-E013 |
| Findings | — |
| Outstanding questions | CF-010: who issues and shares the driver link and the codes; Q-004 |

### DS-157 · System returns a secure URL

| Field | Value |
|---|---|
| Actor | System |
| User action | System returns a secure URL |
| Expected system response (Designed) | Scan the Order QR Code → Driver URL (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. No SMS was sent; the emulator is isolated (RTB-E026). |
| Source-derived behaviour (Implemented) | Implemented: the link is `{public base URL}/d/{token}`. The base URL comes from configuration, which was not read. The token has 12 characters from a secure random generator over a 31-character alphabet, about 59 bits. It is the guest courier's identity on the page (DF-016-E002). It is sent by SMS in English, and again when the parcel is ready (DF-016-E014). The invitation stores the token, and no API response returns it (DF-016-E002, DF-016-E010). The design's on-screen URL chip with a copy control does not exist; the link arrives only by SMS. Unverified: whether the configured base URL uses HTTPS. The app's manifest lists https links and an http variant on the API host (DF-016-E004; SYS-F001). |
| Source-derived reading | Partly consistent |
| Next state | SMS with the link (guest), push to the courier screen (registered) |
| Alternative branches | Implemented: an unanswered invitation expires after 12 hours (code default); the sweeper marks it EXPIRED and tells the sender. An accepted invitation never expires (DF-016-F002). |
| Error scenarios | Implemented: the send receipt or failure reason is saved on the invitation (DF-016-E002). |
| Screens | UI-117, UI-118 |
| Rules | DR-112 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E002, DF-016-E004, DF-016-E014 |
| Findings | DF-016-F002 |
| Outstanding questions | CF-010; Q-004: link expiry after acceptance |

### DS-158 · Driver opens the URL

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Driver opens the URL |
| Expected system response (Designed) | Driver URL → Enter Security Code (Depicted states • transition inferred) |
| Observed in build 19 | Partly observed. A custom-scheme dispatch link with a placeholder token, opened in the app while signed out, shows the sign-in screen with a back control (OBS-1, DF-016-E001). The https link and the server page were not reached. |
| Source-derived behaviour (Implemented) | Implemented: the https link has two possible receivers. (1) A browser reaches the server's public page `/d/{token}`, with no sign-in. A malformed token gives *This link is not valid*. A registered courier's invitation gives a landing page that points to the app. A guest invitation gives the guest page (DF-016-E005). (2) The app receives the link if Android routes it there. The manifest claims the `/d/` and `/dispatch` paths without verification. Signed out, the app opens sign-in and drops the token. Signed in, it opens the courier screen on the Invitations tab without using the token (DF-016-E004; DF-016-F003). For a pending invitation, the guest page shows who asked, the parcel title and the off-platform fee note. It offers a name field, a fee checkbox, *Accept delivery* and *Decline*. It asks for no security code (DF-016-E005). |
| Source-derived reading | Partly consistent |
| Next state | Guest page at the pending step; in the app, sign-in or the courier screen |
| Alternative branches | Expired: *This request expired*. Withdrawn, declined or taken: *Nothing to do here*. A registered courier's link: the app landing page (DF-016-E005). |
| Error scenarios | Implemented: an action error re-renders the page with the server's message (DF-016-E005). Unverified: Android's default handling of the https link in build 19 and on older Android versions. |
| Screens | UI-118, UI-119 |
| Rules | DR-112, DR-113, DR-172 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E001, DF-016-E004, DF-016-E005 |
| Findings | DF-016-F003 |
| Outstanding questions | CF-010; Q-004: how page access is authenticated and expires (DR-112) |

### DS-159 · Verify Code

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Verify Code |
| Expected system response (Designed) | Enter Security Code → Driver Information (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The step sits behind a genuine invitation or sign-in (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: there is no entry security code. On the page, *Accept delivery* requires a name (up to 60 characters) and the fee acknowledgement. In the app, a confirmation dialog appears, and the app sends the fee acknowledgement as true (DF-016-E005, DF-016-E010). The registered path takes the order row lock, refuses an expired invitation and records the courier on the order. If the parcel is already in, the order becomes ASSIGNED_TO_DELIVERY (DF-016-E002). The six-digit SMS code is asked before each door opening, not at entry (DS-163, DS-164). One verification serves both doors within the window, so it is not "one time use" (DF-016-E006). |
| Source-derived reading | Inconsistent |
| Next state | Waiting for the deposit, or the pickup panel |
| Alternative branches | *Decline*, with an optional reason; the sender is told (DF-016-E002). |
| Error scenarios | Implemented: accepting after expiry gives *This delivery request expired.* A repeated accept returns the same job. A guest accept needs only the link, so anyone holding a forwarded link can accept under any name (DF-016-F002). |
| Screens | UI-119, UI-121 |
| Rules | DR-113, DR-114, DR-172 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E002, DF-016-E005, DF-016-E006, DF-016-E010 |
| Findings | DF-016-F002 |
| Outstanding questions | Q-004: who supplies the code and how many attempts (DR-113, DR-172); CF-010 |

### DS-160 · Continue

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Continue |
| Expected system response (Designed) | Driver Information → Sender Information (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: a guest gives a name only. The phone is the number the sender entered, shown masked when a code is sent. A registered courier's name and phone come from the account (DF-016-E002, DF-016-E005). After acceptance, the page and the app's job card show several details: the sender's name and phone, the pickup locker's name and address with a map, the slot and the parcel. They also show the receiver, the drop-off locker and the fee note (DF-016-E005, DF-016-E010). The guest page shows these details while the job is live to anyone holding the link (DF-016-F002). |
| Source-derived reading | Partly consistent |
| Next state | The pickup panel, or *We are waiting for the sender to put the package in the locker* |
| Alternative branches | Waiting for the deposit: a refresh link on the page; the app polls every 10 seconds (DF-016-E005, DF-016-E010). |
| Error scenarios | Implemented: the app shows a load error with *Retry* (DF-016-E010). |
| Screens | UI-121, UI-135 |
| Rules | DR-114, DR-126 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E002, DF-016-E005, DF-016-E010 |
| Findings | DF-016-F002 |
| Outstanding questions | Q-004: how the driver's phone is verified (DR-114) |

### DS-161 · Start Navigation

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Start Navigation |
| Expected system response (Designed) | Sender Information → Sender Location (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: there is no *Start Navigation* button and no in-app navigation step. The page shows an *Open map* link built from the locker's coordinates, which opens an external maps site. The app's job card embeds a map of the pickup locker (DF-016-E005, DF-016-E010). |
| Source-derived reading | Partly consistent |
| Next state | No state change; the courier travels |
| Alternative branches | Without coordinates, the name and address only. |
| Error scenarios | Unverified: map display without network. |
| Screens | UI-135, UI-136 |
| Rules | DR-126 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E005, DF-016-E010 |
| Findings | — |
| Outstanding questions | — (Q-004 and Q-005 concern the doors, not navigation) |

### DS-162 · I've Arrived to location

| Field | Value |
|---|---|
| Actor | External driver |
| User action | I've Arrived to location |
| Expected system response (Designed) | Sender Location → Request OTP (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: there is no arrival action and no arrival record. A guest sees the code panel: *To open the locker, get a code sent to {masked phone} and enter it*, with *Send code* and *Verify*. A registered courier sees *Open pickup locker* directly, with no code (DF-016-E005, DF-016-E006, DF-016-E010). |
| Source-derived reading | Partly consistent |
| Next state | The code panel (guest) or the open action (registered) |
| Alternative branches | A guest verified within the window sees the open button at once (DF-016-E006). |
| Error scenarios | Implemented: before the deposit, opening is refused with *The sender has not dropped off the package yet.* (DF-016-E007). |
| Screens | UI-136, UI-124 |
| Rules | DR-116, DR-126, DR-173 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E005, DF-016-E006, DF-016-E010 |
| Findings | — |
| Outstanding questions | Q-004: which phone receives the OTP; Q-005: what evidence confirms arrival |

### DS-163 · Request OTP

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Request OTP |
| Expected system response (Designed) | Request OTP → Enter OTP (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Send code* checks the resend wait and creates a code for the invitation, with the locker-access OTP type. It resets the invitation's attempt counter and texts the code in English: "3lababee: locker code … Do not share it." Code defaults, with configured values not read: six digits, a 90-second life, a 90-second resend wait, five attempts per code and six codes per subject. The server keeps codes in memory (DF-016-E006). The page shows no countdown. An early request returns *A code was just sent. Wait a moment before asking for another one.* (DF-016-E005). A registered courier gets no code. |
| Source-derived reading | Partly consistent |
| Next state | The code field on the same page |
| Alternative branches | — |
| Error scenarios | Unverified: an SMS failure after the request is not shown to the courier. Unverified: codes kept in process memory are lost on a restart and not shared between instances; the deployment topology is unknown. |
| Screens | UI-124, UI-125 |
| Rules | DR-116, DR-173 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E005, DF-016-E006 |
| Findings | — |
| Outstanding questions | Q-004: renewal, timer and attempts (DR-173) |

### DS-164 · Open Locker

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Open Locker — Sender's locker |
| Expected system response (Designed) | Enter OTP → Locker open • collect (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. No board may be contacted. |
| Source-derived behaviour (Implemented) | Implemented: *Verify* checks the code and stamps the verification time. Five wrong entries per code end with *Too many wrong codes. Ask for a new code.* The page then offers *Open pickup locker* for 30 minutes (code default) (DF-016-E006). Opening requires a confirmed deposit and no pickup yet. The server uses the order's locker access code itself; the courier never sees it. It opens through the door funnel on the COURIER_PICKUP leg (DF-016-E007). Each leg opens once. A second opening is allowed only if the board reports the door shut and the compartment still occupied, and never on a board that cannot report (DF-016-E009). The funnel does not compare the access code with anything. For this leg it does not check the reservation's status, because custody matching is off (DF-016-E009). The success message is *Take the package out and close the door.* A registered courier opens without a code (DF-016-E010). |
| Source-derived reading | Partly consistent |
| Next state | Door open; the page offers *I took the package* |
| Alternative branches | The page and the app offer *I took the package* or *Confirm pickup* beside *Open pickup locker* before any opening (DF-016-F001). |
| Error scenarios | Implemented: a failed unlock releases the claim and shows the error, and a retry is possible. An unknown outcome after a crash gives *Contact support before trying again*. A board that cannot report allows no second opening (DF-016-E009). Unverified: with the hardware switch off and the no-op option on, the server reports success without a board (configuration not read). |
| Screens | UI-125, UI-137 |
| Rules | DR-116, DR-126, DR-173 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E006, DF-016-E007, DF-016-E009, DF-016-E010 |
| Findings | DF-016-F001 |
| Outstanding questions | Q-004: the credential for each door; Q-005: who may open which door, and the proof of collection |

### DS-165 · Done

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Done |
| Expected system response (Designed) | Locker open • collect → Recipient Information (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *I took the package* (page) or *Confirm pickup* (app, no confirmation) records the pickup. The order goes to IN_TRANSIT with a history row, the sender's hold is completed, and the sender and the recipient's account are pushed *Package picked up* (DF-016-E007). The server does not check that the pickup door was opened. After the pickup is recorded, the door can no longer be opened: *You already collected this package.* (DF-016-F001). No photo or door-closed statement is asked (Q-005). The page then shows the drop-off panel (DF-016-E005). |
| Source-derived reading | Partly consistent |
| Next state | IN_TRANSIT; the drop-off panel |
| Alternative branches | A replacement courier after pickup sees *Confirm collection from the previous courier* (DF-016-F005). |
| Error scenarios | Implemented: guest actions read the order without the row lock that the registered path takes (SYS-F015) (DF-016-E011). |
| Screens | UI-137, UI-138 |
| Rules | DR-126 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E005, DF-016-E007, DF-016-E011 |
| Findings | DF-016-F001, DF-016-F005 |
| Outstanding questions | Q-005: proof of collection |

### DS-166 · Start Navigation

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Start Navigation |
| Expected system response (Designed) | Recipient Information → Recipient Location (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the page shows the drop-off locker's name and address with a maps link, and the receiver's name. It shows the receiver's phone only for a hand-over in person. The app's card embeds a map and always shows the receiver's phone (DF-016-E005, DF-016-E010). There is no *Start Navigation* button. |
| Source-derived reading | Partly consistent |
| Next state | No state change; the courier travels |
| Alternative branches | No recipient locker: *No locker for the receiver — hand the package over in person, then confirm.* |
| Error scenarios | — |
| Screens | UI-138, UI-139 |
| Rules | DR-126 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E005, DF-016-E010 |
| Findings | — |
| Outstanding questions | — |

### DS-167 · I've Arrived to location

| Field | Value |
|---|---|
| Actor | External driver |
| User action | I've Arrived to location — . no "Request OTP" screen is drawn before this second entry |
| Expected system response (Designed) | Recipient Location → Enter OTP (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: there is no arrival action. A guest whose verification is less than 30 minutes old (code default) sees *Open receiver locker* at once; otherwise the page asks for a new code. Only within that window does this match the design, which draws no second request (DF-016-E006). A registered courier opens directly (DF-016-E010). |
| Source-derived reading | Partly consistent |
| Next state | The open action, or the code panel |
| Alternative branches | — |
| Error scenarios | Implemented: an expired window brings back the code panel (DF-016-E005). |
| Screens | UI-139, UI-125 |
| Rules | DR-116, DR-126, DR-173 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E005, DF-016-E006, DF-016-E010 |
| Findings | — |
| Outstanding questions | Q-004: how the second locker's credential is obtained |

### DS-168 · Open Locker

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Open Locker — Recipient's locker. alias `4773:2031` |
| Expected system response (Designed) | Enter OTP → Locker open • deposit (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. No board may be contacted. |
| Source-derived behaviour (Implemented) | Implemented: opening requires a recorded pickup and no delivery. The recipient's compartment is the hold that the dispatch reserved for a registered recipient (DF-015) (DF-016-E003). The server reads that hold's access code by ID without checking the hold's status. It opens on the COURIER_DROPOFF leg, scoped to the recipient's reservation, with the message *Place the package inside and close the door.* (DF-016-E008). Implemented (declared in the code): a deposit leg is refused when the compartment holds another delivery's parcel (DF-016-E009). |
| Source-derived reading | Partly consistent |
| Next state | Door open; *Confirm delivery* |
| Alternative branches | With no recipient locker, the parcel is handed over in person. *Confirm delivery* is offered before the opening too (DF-016-F001). |
| Error scenarios | Implemented: the door does not open → retry; unknown outcome → contact support (DF-016-E009). If the recipient's hold expired before delivery (a 2-hour slot plus a 48-hour grace by code default), the door still opens and the delivery is accepted. The recipient's collection is then refused with *Access to this locker was closed. Please contact support.* (DF-016-E008). |
| Screens | UI-125, UI-126 |
| Rules | DR-116, DR-117, DR-173 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E008, DF-016-E009, DF-016-E010 |
| Findings | DF-016-F001 |
| Outstanding questions | Q-004: the second locker's credential; Q-005: what confirms that the door is closed (DR-117) |

### DS-169 · Done

| Field | Value |
|---|---|
| Actor | External driver |
| User action | Done — Delivered notification — placeholder only |
| Expected system response (Designed) | Locker open • deposit → Delivered notification placeholder (Canvas annotation) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Confirm delivery* records DELIVERED with a history row. In the app it has no confirmation and sends an empty body. The server does not check the door. Neither client sends a proof photo, although the API accepts an optional proof URL. The recipient's hold is kept until they collect. Pushes, in English by default: the sender gets *Package delivered* / *{name} delivered the package.*, and the recipient's account gets *Your package is in your locker* / *Open your locker to collect the package.* with a route to the collection screen (DF-016-E008, DF-016-E014). The guest page then reads *Delivered — Thank you. The sender has been told.* (DF-016-E005). |
| Source-derived reading | Partly consistent |
| Next state | DELIVERED; the guest page is closed; the app job moves to History |
| Alternative branches | A hand-over in person after a failure records *handed the package over in person*, and the recipient gets no "in your locker" message (DF-016-E008). |
| Error scenarios | Implemented: a push failure is logged only (DF-016-E014). Unverified: the language of the pushes for Arabic users (DF-031-F007). |
| Screens | UI-126, UI-140 |
| Rules | DR-126 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-016-E005, DF-016-E008, DF-016-E014 |
| Findings | DF-016-F001 |
| Outstanding questions | CF-015: driver screen, owner notification or both; Q-005: the proof of deposit |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-156 | UI-115 | Design 4597:608, Sites 2404:1029 | "Receive New Order": QR code, "Access code 944911", Copy: Reference image (pasted screenshot) | Reject | Unverified | Partially Collected | DF-016-E013 | Source-derived: no dispatch QR or access code is shown to anyone. The pictured receive-order QR belongs to the locker receive flow, which was not traced here. Reference image only; no visual claim (D06). Open under CF-010. |
| DS-156 | UI-117 | Design 4590:1055 | "Scan the Order QR Code … Scanning...": Primary screen | Notes only | Missing | Verified | DF-016-E013 | Source-derived: there is no scanning screen for a dispatch QR. The app's scanners do not parse a dispatch link (completed search). The courier receives the link by SMS. |
| DS-157 | UI-117 | Design 4590:1055 | "Scan the Order QR Code … Scanning...": Primary screen | Notes only | Missing | Verified | DF-016-E013 | Source-derived: same root cause as at DS-156. |
| DS-157 | UI-118 | Design 4557:561 | URL chip "https://3lababee.com/d/ABCD1234EFGH" with a copy icon: Fragment (example) | Notes only | Unverified | Partially Collected | DF-016-E002 | Source-derived: the SMS link is `/d/` plus a 12-character token on the configured host, the same shape as the example. No on-screen chip or copy control exists. The scheme and host come from configuration (not read). |
| DS-158 | UI-118 | Design 4557:561 | URL chip "https://3lababee.com/d/ABCD1234EFGH" with a copy icon: Fragment (example) | Notes only | Unverified | Partially Collected | DF-016-E001, DF-016-E004, DF-016-E005 | Source-derived: in a browser the link opens the guest page; in the app it opens sign-in or the courier screen. The signed-out app case is observed (OBS-1; DF-016-F003). |
| DS-158 | UI-119 | Design 4596:607 | "Enter Security Code … This code is valid for one time use only" — Verify Code: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | Source-derived: no code at entry. The code panel appears only before a door opening (CF-010, Q-004). |
| DS-159 | UI-119 | Design 4596:607 | "Enter Security Code … This code is valid for one time use only" — Verify Code: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E006 | Source-derived: a wrong code shows *That code is not right. Check the SMS and try again.*, five times per code. One verification serves both doors for 30 minutes (code default), not one use. |
| DS-159 | UI-121 | Design 4602:677 | "Driver Information": Driver Name, Phone Number — Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E005 | Source-derived: the guest types a name only and ticks the fee acknowledgement; the phone is the invited number. A registered courier types nothing (DR-114, Q-004). |
| DS-160 | UI-121 | Design 4602:677 | "Driver Information": Driver Name, Phone Number — Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E002, DF-016-E005 | Source-derived: *Accept delivery* replaces *Continue*. Acceptance records the courier on the order. |
| DS-160 | UI-135 | Design 4770:1253 | "Sender Information" — Start Navigation: Primary screen | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Source-derived: after acceptance, the sender's name and phone, the pickup locker, the slot and the parcel. The approval covers the screen's role; who else can read it is DF-016-F002. |
| DS-161 | UI-135 | Design 4770:1253 | "Sender Information" — Start Navigation: Primary screen | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Source-derived: no *Start Navigation* button; a maps link (page) or an embedded map (app) replaces it. |
| DS-161 | UI-136 | Design 4770:1373 | Map "Sender Location" — "I've Arrived to location": Primary screen | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Source-derived: no in-app map step. An external maps link from the coordinates (page) or an embedded map on the job card (app). |
| DS-162 | UI-136 | Design 4770:1373 | Map "Sender Location" — "I've Arrived to location": Primary screen | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Source-derived: no arrival action or record. The courier proceeds to the code or the open action. |
| DS-162 | UI-124 | Design 4621:814 | "To open the locker, we'll send you a one-time password (OTP)." — Request OTP: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | Source-derived: the page shows the masked phone and *Send code*; a registered courier gets no code. Which phone, and how the second locker gets a code, are open (Q-004). |
| DS-163 | UI-124 | Design 4621:814 | "To open the locker, we'll send you a one-time password (OTP)." — Request OTP: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | Source-derived: *Send code* texts a six-digit code (code default) in English. An early request is refused with a wait message. |
| DS-163 | UI-125 | Design 4638:729 | "Enter OTP — Enter the 6-digit OTP sent to your phone" — Open Locker: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | Source-derived: one numeric code field and *Verify*, with no timer (DR-173). No layout claim. |
| DS-164 | UI-125 | Design 4638:729 | "Enter OTP — Enter the 6-digit OTP sent to your phone" — Open Locker: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E006, DF-016-E007 | Source-derived: after *Verify*, the page shows *Open pickup locker*. The code does not open the door; the server opens it for the verified courier. |
| DS-164 | UI-137 | Design 4773:1961 | "Locker is open — Please pickup the package from the locker." — Done: State variant | Approve | Unverified | Partially Collected | DF-016-E007, DF-016-E009 | Source-derived: the message *Take the package out and close the door.* (page); the app shows its own message. *I took the package* is also offered before the opening (DF-016-F001). |
| DS-165 | UI-137 | Design 4773:1961 | "Locker is open — Please pickup the package from the locker." — Done: State variant | Notes only | Unverified | Partially Collected | DF-016-E007 | Source-derived: *I took the package* records the pickup without checking the opening; no photo (Q-005; DF-016-F001). |
| DS-165 | UI-138 | Design 4773:1550 | "Recipent Information" — Start Navigation: Primary screen | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Source-derived: the drop-off panel shows the receiver's locker, its address and map, and the receiver's name. The receiver's phone appears only for a hand-over in person on the page, and always on the app card. |
| DS-166 | UI-138 | Design 4773:1550 | "Recipent Information" — Start Navigation: Primary screen | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Source-derived: as at DS-165; no *Start Navigation* button. |
| DS-166 | UI-139 | Design 4773:1732 | Map "Recipient Location" — "I've Arrived to location": Primary screen | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Source-derived: external maps link or embedded map, as for UI-136. |
| DS-167 | UI-139 | Design 4773:1732 | Map "Recipient Location" — "I've Arrived to location": Primary screen | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Source-derived: no arrival action. |
| DS-167 | UI-125 | Design 4638:729 | "Enter OTP — Enter the 6-digit OTP sent to your phone" — Open Locker: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E006 | Source-derived: within 30 minutes of the first verification (code default), no new code is needed; after that, a new code is needed. |
| DS-168 | UI-125 | Design 4638:729 | "Enter OTP — Enter the 6-digit OTP sent to your phone" — Open Locker: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E006, DF-016-E008 | Source-derived: *Open receiver locker* appears after a valid verification. A registered courier opens without a code. |
| DS-168 | UI-126 | Design 4773:1960, Design 4773:2031 | "Locker is open — Please place the package inside the locker." — Done: Primary screen | Approve | Unverified | Partially Collected | DF-016-E008, DF-016-E009 | Source-derived: the message *Place the package inside and close the door.* *Confirm delivery* is also offered before the opening, and there is no door-closed check (Q-005; DF-016-F001). |
| DS-169 | UI-126 | Design 4773:1960, Design 4773:2031 | "Locker is open — Please place the package inside the locker." — Done: Primary screen | Notes only | Unverified | Partially Collected | DF-016-E008 | Source-derived: *Confirm delivery* records DELIVERED with no proof photo. The page then reads *Delivered* (CF-015). |
| DS-169 | UI-140 | Design 4767:867 | Delivered notification — named only, not drawn: Annotated placeholder | Notes only | Unverified | Partially Collected | DF-016-E014 | Source-derived: the sender is pushed *Package delivered*; the recipient's account *Your package is in your locker*, with a route to the collection screen. English defaults (DF-031-F007). The placeholder is not drawn (CF-015). |

### Screen observations

No DF-016 courier screen was observed in build 19, so this review makes no visual claim about them. Source-derived points for the runtime pass:

- **Two surfaces.** A guest works on a server page with no JavaScript; each action posts a form and the page re-renders with a message. A registered courier works in the app's courier screen, which polls every 10 seconds and reports results in short messages (DF-016-E005, DF-016-E010).
- **Language.** Implemented (declared in the code): the guest page is bilingual, Arabic first with English beneath. Server refusals on the page and in the app's messages are English only. Every SMS to a guest is English only (DF-016-E014). The app's push language follows DF-031-F007.
- **Action order.** The confirm action sits beside the open action on both legs, and the app asks no confirmation for *Confirm pickup* or *Confirm delivery* (DF-016-F001).
- **Contact data.** The page shows the sender's phone and the receiver's details to anyone holding the link while the job is live; after completion it shows a closed message only (DF-016-F002). The app card always shows the receiver's phone.
- **Timer.** No resend countdown is shown; an early request gets a wait message (DR-173).
- **Accessibility.** Not traced for the courier surfaces. In OBS-1, the sign-in screen's back control has no accessible label in the UI record; that screen belongs to DF-024.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-111 · When the driver scans the QR code, the order status on the owner's screen changes to ready for delivery.

| Field | Value |
|---|---|
| Requirement | When the driver scans the QR code, the order status on the owner's screen changes to ready for delivery. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor External driver and locker owner; when QR scanned |
| Enforced at | Server (order status history) |
| Implementation behaviour | Implemented: no QR is scanned (DF-016-E013). READY_FOR_DELIVERY is recorded when the sender confirms the deposit. ASSIGNED_TO_DELIVERY follows when both the deposit and the courier's acceptance exist (DF-016-E003). |
| User-facing behaviour | Unverified at runtime. The sender's order view in DF-015 is not traced here. |
| Exceptions | A release before pickup returns the order to READY_FOR_DELIVERY (DF-016-E011). |
| Consistency | The status exists, with a different trigger. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E003, DF-016-E013 |
| Rationale | The trigger depends on what the driver scans or receives, which is CF-010. |
| Findings | — |

### DR-112 · After scanning, the system returns a secure URL the driver can open or copy. It leads to a mobile-responsive web page carrying the 3lababee logo and visual identity.

| Field | Value |
|---|---|
| Requirement | After scanning, the system returns a secure URL the driver can open or copy. It leads to a mobile-responsive web page carrying the 3lababee logo and visual identity. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor External driver; when QR scanned / Order QR scanned |
| Enforced at | Server (invitation token; public page under `/d/**`) |
| Implementation behaviour | Implemented: an unguessable link is sent by SMS, not returned on a screen (DF-016-E002). The page sets a mobile viewport, asks search engines not to index it, and shows the brand name as text with no logo image (DF-016-E005). |
| User-facing behaviour | Unverified at runtime; no visual claim. |
| Exceptions | Opened in the app, the link goes to sign-in or the courier screen (DF-016-F003). |
| Consistency | Partly consistent: a web page exists; there is no scan, no copy control and no logo image. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E002, DF-016-E005 |
| Rationale | How page access is authenticated and when it expires is Q-004, which is open. The build lets the link alone act (DF-016-F002). |
| Findings | DF-016-F002, DF-016-F003 |

### DR-113 · The driver entry mock requests a six-digit, one-use security code.

| Field | Value |
|---|---|
| Requirement | The driver entry mock requests a six-digit, one-use security code. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver opens the page / After scan |
| Enforced at | Server (OTP service, invitation counters) |
| Implementation behaviour | Implemented: no entry code. A six-digit code (code default) is required before a door opening for guests only. A verification lasts 30 minutes (code default), so it can serve both doors (DF-016-E005, DF-016-E006). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Registered couriers use no code. |
| Consistency | Inconsistent at entry; partly consistent before the doors. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E005, DF-016-E006 |
| Rationale | Who supplies the code is CF-010; attempts and use are Q-004. Neither is decided. |
| Findings | DF-016-F002 |

### DR-114 · The driver gives a name and phone number before continuing.

| Field | Value |
|---|---|
| Requirement | The driver gives a name and phone number before continuing. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Code accepted |
| Enforced at | Server (guest accept requires a name); invitation (phone set by the sender) |
| Implementation behaviour | Implemented: a guest types a name; the phone is the invited one. A registered courier's details come from the account (DF-016-E002, DF-016-E005). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | — |
| Consistency | Partly consistent: name yes, phone not entered. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E002, DF-016-E005 |
| Rationale | How the driver's phone is verified is Q-004. The build verifies the invited phone by SMS, but only before doors. |
| Findings | — |

### DR-116 · The driver requests a locker OTP and enters six digits sent to a phone to select Open Locker.

| Field | Value |
|---|---|
| Requirement | The driver requests a locker OTP and enters six digits sent to a phone to select Open Locker. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver at the locker / OTP requested |
| Enforced at | Server (verification gate on the two guest door openings) |
| Implementation behaviour | Implemented: the code goes to the invited phone. The verification gates both guest door openings for 30 minutes (code default). A registered courier opens without a code (DF-016-E006, DF-016-E010). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Custody confirmations do not need the code (DF-016-F002). |
| Consistency | Consistent for guest doors; not applied to registered couriers. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E006, DF-016-E010 |
| Rationale | Which phone, and how the second locker requests a code, are Q-004. |
| Findings | DF-016-F002 |

### DR-117 · With the locker open the driver is told to place the package inside and presses Done.

| Field | Value |
|---|---|
| Requirement | With the locker open the driver is told to place the package inside and presses Done. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Locker opened |
| Enforced at | Server (door funnel for the opening; delivery confirmation separate) |
| Implementation behaviour | Implemented: after the opening, *Place the package inside and close the door.*; *Confirm delivery* records the delivery. Neither the opening nor the door state is checked at confirmation (DF-016-E008, DF-016-E009). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Hand-over in person when no recipient locker exists. |
| Consistency | Partly consistent: the instruction exists; *Done* is not tied to the open state. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E008, DF-016-E009 |
| Rationale | What confirms that the door is closed is Q-005, which is open. |
| Findings | DF-016-F001 |

### DR-126 · The dispatch sequence depicts order verification, travel to the sender locker for pickup, then travel to the recipient locker for deposit. Both legs show a locker OTP. The final notification is a placeholder.

| Field | Value |
|---|---|
| Requirement | The dispatch sequence depicts order verification, travel to the sender locker for pickup, then travel to the recipient locker for deposit. Both legs show a locker OTP. The final notification is a placeholder. |
| Supporting evidence | Handoff: Uncertain interpretation · Business policy · validation · Approval pending; actor External driver; when Dispatch hand-off |
| Enforced at | Server (deposit before pickup; pickup before drop-off; one opening per leg) |
| Implementation behaviour | Implemented: the order of the legs is enforced. There is no order verification at entry. Guests see a code before each door within the window. The final notification is implemented as pushes to the sender and the recipient's account (DF-016-E005, DF-016-E007, DF-016-E008, DF-016-E014). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | Failure branches and hand-over in person are not designed (DF-016-F004). |
| Consistency | Partly consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E005, DF-016-E007, DF-016-E008, DF-016-E014 |
| Rationale | The proof per leg is Q-005, and the completion surface is CF-015. Both are open. |
| Findings | DF-016-F001 |

### DR-172 · An incorrect security code is associated with the retry message.

| Field | Value |
|---|---|
| Requirement | An incorrect security code is associated with the retry message. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver opens the page |
| Enforced at | Server (invitation counter and OTP service) |
| Implementation behaviour | Implemented: a wrong code gives *That code is not right. Check the SMS and try again.* After five, *Too many wrong codes. Ask for a new code.* A new code resets the invitation counter; the OTP service also limits the number of codes (DF-016-E006). |
| User-facing behaviour | Unverified at runtime. The page re-renders with the message (DF-016-E005). |
| Exceptions | Applies at the door, not at entry. |
| Consistency | Consistent for the door code. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E005, DF-016-E006 |
| Rationale | The attempt numbers are Q-004. |
| Findings | — |

### DR-173 · The OTP entry includes a resend timer. One example reads 00:45.

| Field | Value |
|---|---|
| Requirement | The OTP entry includes a resend timer. One example reads 00:45. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor External driver; when Driver at the locker / Waiting for a locker OTP |
| Enforced at | Server (resend wait) |
| Implementation behaviour | Implemented: the resend wait is 90 seconds by code default (configured value not read). No timer is displayed (DF-016-E005, DF-016-E006). |
| User-facing behaviour | Unverified at runtime. |
| Exceptions | — |
| Consistency | Partly consistent: a wait exists, without a timer. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-016-E005, DF-016-E006 |
| Rationale | Renewal timing is Q-004. |
| Findings | — |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The relay lets users send a parcel between lockers with a courier of their choice. Implemented (declared in the code): the fee is agreed outside 3lababee. Both parties' acknowledgements are stored and no money moves, so D02's money criterion is not engaged. Trust exposures: custody can be recorded without a door opening (DF-016-F001), or by anyone holding a forwarded link (DF-016-F002). A stalled relay has no operator (DF-016-F004). | DF-016-E002, DF-016-E007, DF-016-E011, DF-016-E012 | DF-016-F001, DF-016-F002, DF-016-F004 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Entry differs from the design: an SMS invitation instead of a QR, no entry code, and no phone entry. The build adds a guest web page, a waiting stage, failure resolution, hand-over in person and replacement couriers, none of them designed. Gift relays to a personal locker (DF-020) and vendor dispatches use the same service. Open: Q-004, Q-005, CF-010, CF-015, and reassignment. | DF-016-E002, DF-016-E005, DF-016-E011, DF-016-E013 | DF-016-F005, DF-016-R05 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The guest page needs no app, is bilingual and links to maps. The app card embeds maps and has call and chat actions. Friction: confirm sits beside open with no confirmation; there is no resend countdown; SMS is English only; a link opened in the app goes to sign-in (DF-016-F003). Accessibility not traced. | DF-016-E004, DF-016-E005, DF-016-E010, DF-016-E014 | DF-016-F001, DF-016-F003, DF-016-R02, DF-016-R06 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strengths: registered courier endpoints take the user from the session token and check the order's courier under a row lock, so SYS-F012 and SYS-F013 do not apply to them. The guest token comes from a secure generator. Guest doors require a recent SMS verification. Each leg opens once through one funnel. No API returns a token or a door code; the access code in order responses is not a door credential in this funnel. Weaknesses: completion is not tied to the door, custody actions need only the token, and guest actions skip the order row lock (SYS-F015). An accepted token never expires. Codes sit in process memory (held lead; topology unknown). The link may be HTTP depending on configuration (SYS-F001). App traffic is exposed to SYS-F002. | DF-016-E005, DF-016-E006, DF-016-E007, DF-016-E009, DF-016-E010, DF-016-E015 | DF-016-F001, DF-016-F002, SYS-F001, SYS-F002, SYS-F015 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | No CMS view exists (SYS-F004). The admin delivery console excludes dispatch types, and no administrator endpoint exists in the dispatch packages. No deadline applies once a courier accepts. *Contact support* leads nowhere in the product. Support contacts on the guest page come from configuration. | DF-016-E011, DF-016-E012 | DF-016-F004, DF-016-R04, SYS-F004 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One custody model for both legs: the door opening is the event that records pickup or deposit, and every custody action needs the verified phone session. | DF-016-E006, DF-016-E007, DF-016-E008, DF-016-E009 | DF-016-R01 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Entry behaviour only. Session 2 (W0, 2026-12-23) opened a dispatch invitation link with a placeholder token in the app's custom scheme. The app was signed out and the network isolated (RTB-E026). The sign-in screen appeared with a back control. The https link that the SMS carries was not opened, and no server page was reached ([RUNTIME.md](../RUNTIME.md) reachability row DF-016). RTB-E014 (sign-in screen) marks the access boundary only. |
| Entry point | SMS link `/d/{token}` on the configured host: the guest page in a browser, or the app if Android routes the link there. Push to a registered courier: the courier screen. Dashboard tile: the courier screen. |
| Evidence still needed | (1) An approved non-production backend with the public page reachable. (2) A fictional sender, a fictional registered courier and a guest courier phone on a test SMS gateway. (3) A simulated locker board; no live board may be used. (4) Runs: open then confirm; confirm before opening; a forwarded link; expiry; resend; wrong codes; offline and timeout; release after pickup; failure before and after pickup. (5) Link handling on Android 11 and Android 16. (6) English and Arabic. |

#### OBS-1 · Dispatch link opened while signed out shows the sign-in screen

<img src="screenshots/DF-016_ENTRY_UNMAPPED_01_Dispatch-Invitation-Link-Signed-Out-Opens-Sign-In.png" width="200" alt="Sign-in screen with a back control, shown after opening a dispatch invitation link while signed out">

- **Evidence** DF-016-E001 · entry before DS-158 (no mapped screen) · English
- **Action** A dispatch invitation link in the app's custom scheme (`alababee://dispatch/invitation/` with a placeholder token, not a real invitation) was started on the app while signed out, network isolated. The sanitized log RTB-E027 (lines 968-990) records the view intent.
- **Expected** Designed: the URL opens a mobile web page (DR-112). Implemented (declared in the code): a dispatch link opened while signed out routes to sign-in.
- **Observed** The sign-in screen (*Welcome back*, *What's your mobile number?*, the phone field, *Continue*, *Register here*, *Or continue with* Google) with a back control at the top left. No dispatch content appears.
- **Establishes** The app does not open courier content without an account and does not crash on the link. This matches the source: the signed-out branch pushes sign-in and drops the token (DF-016-E004; DF-016-F003).
- **Limitations** The link used the custom scheme, not the https link the SMS carries, and its token was a placeholder. The server's guest page was not reached. The observation cannot show behaviour after sign-in, and it shows no courier step.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-156 | Figma | Unverified: Figma unavailable (D06); nodes Design 4597:608, Sites 2404:1029 and Design 4590:1055 kept | — | — | — | — |
| DS-156 | APK | Not observed as designed; entry only (OBS-1) | — | — | Access boundary | DF-016-E001 |
| DS-156 | Backend | [`inviteCourier` DispatchCourierService.kt:188-263](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L188-L263) | `inviteCourier` | 188-263 | The sender names the courier by phone; eligibility; new invitation with token and expiry | DF-016-E002 |
| DS-156 | Backend | [`createDispatch` UserDispatchService.kt:103-280](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L103-L280) | `createDispatch` | 103-280 | Dispatch order, sender and recipient holds, courier invited in the same transaction (DF-015) | DF-016-E003 |
| DS-156 | Backend | [`confirmDeposit` UserDispatchService.kt:394-441](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L394-L441) | `confirmDeposit` | 394-441 | READY_FOR_DELIVERY at the sender's deposit (DR-111) | DF-016-E003 |
| DS-156 | Search | Completed search for a dispatch QR in the app scanners and the dispatch server code | — | — | No scan step exists | DF-016-E013 |
| DS-157 | Figma | Unverified: Figma unavailable (D06); nodes Design 4590:1055 and 4557:561 kept | — | — | — | — |
| DS-157 | Backend | [`newInviteToken` DispatchCourierService.kt:1704-1715](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1704-L1715) | `newInviteToken` | 1704-1715 | 12 characters from a secure generator | DF-016-E002 |
| DS-157 | Backend | [`INVITE_TOKEN_ALPHABET` DispatchCourierService.kt:108-118](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L108-L118) | `INVITE_TOKEN_ALPHABET` | 108-118 | 31-character alphabet | DF-016-E002 |
| DS-157 | Backend | [`invitationLink` DispatchCourierNotifier.kt:303-308](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierNotifier.kt#L303-L308) | `invitationLink` | 303-308 | `{base}/d/{token}`; base URL from configuration | DF-016-E002 |
| DS-157 | Backend | [`sendInvitation` DispatchCourierNotifier.kt:57-144](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierNotifier.kt#L57-L144) | `sendInvitation` | 57-144 | Push for a registered courier; English SMS; send receipts | DF-016-E002 |
| DS-157 | Backend | [`isExpired` DispatchDeliveryInvitation.kt:154-155](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchDeliveryInvitation.kt#L154-L155) | `isExpired` | 154-155 | Only a pending invitation expires | DF-016-E002 |
| DS-157 | Backend | [`expireInvitations` DispatchCourierScheduledJobs.kt:34-41](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierScheduledJobs.kt#L34-L41) | `expireInvitations` | 34-41 | Sweeper for pending invitations | DF-016-E002 |
| DS-157 | Backend | [`remindCouriers` DispatchCourierScheduledJobs.kt:43-57](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierScheduledJobs.kt#L43-L57) | `remindCouriers` | 43-57 | Reminders for unanswered invitations | DF-016-E002 |
| DS-158 | Figma | Unverified: Figma unavailable (D06); nodes Design 4557:561 and 4596:607 kept | — | — | — | — |
| DS-158 | APK | Observed: OBS-1, custom-scheme dispatch link with a placeholder token while signed out (session 2; RTB-E026, RTB-E027) | — | — | Sign-in with a back control | DF-016-E001 |
| DS-158 | Backend | [`RequestMapping` DispatchInviteLandingController.kt:33](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchInviteLandingController.kt#L33) | `RequestMapping` | 33 | `/dispatch` and `/d` | DF-016-E005 |
| DS-158 | Backend | [`inviteLandingPage` DispatchInviteLandingController.kt:41-57](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchInviteLandingController.kt#L41-L57) | `inviteLandingPage` | 41-57 | Malformed token → invalid page; guest → guest page; registered → landing | DF-016-E005 |
| DS-158 | Backend | [`permitAll` SecurityConfig.kt:186-191](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L186-L191) | `permitAll` | 186-191 | Public, no sign-in; the comment "navigation only" is stale | DF-016-E005 |
| DS-158 | Backend | [`render` DispatchGuestPageRenderer.kt:41-93](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L41-L93) | `render` | 41-93 | Page body per step | DF-016-E005 |
| DS-158 | Backend | [`pendingBody` DispatchGuestPageRenderer.kt:99-119](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L99-L119) | `pendingBody` | 99-119 | Name, fee tick, Accept, Decline; no code | DF-016-E005 |
| DS-158 | Backend | [`shell` DispatchGuestPageRenderer.kt:356-372](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L356-L372) | `shell` | 356-372 | Arabic right-to-left page, mobile viewport, not indexed (DR-112) | DF-016-E005 |
| DS-158 | Flutter | [`parseDispatchInvitationToken` product_deep_link_handler.dart:135-163](../../local/source/mobile-codex-release-feedback-20261025/lib/application/product_deep_link_handler.dart#L135-L163) | `parseDispatchInvitationToken` | 135-163 | Accepts `/d/`, `/dispatch/` and the custom scheme | DF-016-E004 |
| DS-158 | Flutter | [`_openPendingDispatchInvitation` splash_screen.dart:180-194](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L180-L194) | `_openPendingDispatchInvitation` | 180-194 | Cold start signed out: sign-in pushed, token dropped | DF-016-E004 |
| DS-158 | Flutter | [`consumePendingDispatchInvitation` product_deep_link_handler.dart:276-306](../../local/source/mobile-codex-release-feedback-20261025/lib/application/product_deep_link_handler.dart#L276-L306) | `consumePendingDispatchInvitation` | 276-306 | Warm link: the same; signed in: the Invitations tab, token unused | DF-016-E004 |
| DS-158 | Android | [`intent-filter` AndroidManifest.xml:114-135](../../local/source/mobile-codex-release-feedback-20261025/android/app/src/main/AndroidManifest.xml#L114-L135) | `intent-filter` | 114-135 | The app claims `/d/` and `/dispatch` links; no verification attribute (host and port not recorded) | DF-016-E004 |
| DS-159 | Figma | Unverified: Figma unavailable (D06); nodes Design 4596:607 and 4602:677 kept | — | — | — | — |
| DS-159 | Backend | [`accept` DispatchInviteLandingController.kt:59-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchInviteLandingController.kt#L59-L67) | `accept` | 59-67 | Name and fee acknowledgement from the form | DF-016-E005 |
| DS-159 | Backend | [`guestAccept` DispatchCourierService.kt:925-967](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L925-L967) | `guestAccept` | 925-967 | Token and typed name only | DF-016-E005 |
| DS-159 | Backend | [`acceptInvitation` DispatchCourierService.kt:398-450](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L398-L450) | `acceptInvitation` | 398-450 | Registered: row lock, expiry, ASSIGNED_TO_DELIVERY when the parcel is in | DF-016-E002 |
| DS-159 | Backend | [`declineInvitation` DispatchCourierService.kt:453-480](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L453-L480) | `declineInvitation` | 453-480 | Decline with reason | DF-016-E002 |
| DS-159 | Flutter | [`_accept` dispatch_courier_screen.dart:249-263](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L249-L263) | `_accept` | 249-263 | Confirmation dialog; fee acknowledgement sent as true | DF-016-E010 |
| DS-159 | API | [`dispatchCourierAccept` alababee_api.dart:1186-1192](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1186-L1192) | `dispatchCourierAccept` | 1186-1192 | Accept endpoint | DF-016-E010 |
| DS-160 | Figma | Unverified: Figma unavailable (D06); nodes Design 4602:677 and 4770:1253 kept | — | — | — | — |
| DS-160 | Backend | [`guestPageOf` DispatchCourierService.kt:1332-1399](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1332-L1399) | `guestPageOf` | 1332-1399 | Details included once accepted while the job is live | DF-016-E005 |
| DS-160 | Backend | [`jobDetails` DispatchGuestPageRenderer.kt:288-329](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L288-L329) | `jobDetails` | 288-329 | Parcel, pickup, time, drop-off, receiver, sender's phone | DF-016-E005 |
| DS-160 | Backend | [`waitingDepositBody` DispatchGuestPageRenderer.kt:121-128](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L121-L128) | `waitingDepositBody` | 121-128 | Waiting for the deposit | DF-016-E005 |
| DS-160 | Backend | [`toJobDto` DispatchCourierService.kt:1602-1704](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1602-L1704) | `toJobDto` | 1602-1704 | Job data with phones and locations; no token or door code | DF-016-E010 |
| DS-160 | Flutter | [`_jobCard` dispatch_courier_screen.dart:571-728](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L571-L728) | `_jobCard` | 571-728 | Sender, recipient, phones, maps, fee note | DF-016-E010 |
| DS-160 | Flutter | [`_load` dispatch_courier_screen.dart:116-152](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L116-L152) | `_load` | 116-152 | Load with an error state | DF-016-E010 |
| DS-161 | Figma | Unverified: Figma unavailable (D06); nodes Design 4770:1253 and 4770:1373 kept | — | — | — | — |
| DS-161 | Backend | [`locationValue` DispatchGuestPageRenderer.kt:339-345](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L339-L345) | `locationValue` | 339-345 | External maps link from the coordinates | DF-016-E005 |
| DS-161 | Flutter | [`DeliveryLocationMap` dispatch_courier_screen.dart:847-906](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L847-L906) | `DeliveryLocationMap` | 847-906 | Embedded map for pickup and drop-off | DF-016-E010 |
| DS-162 | Figma | Unverified: Figma unavailable (D06); nodes Design 4770:1373 and 4621:814 kept | — | — | — | — |
| DS-162 | Backend | [`codeSection` DispatchGuestPageRenderer.kt:166-189](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L166-L189) | `codeSection` | 166-189 | Masked phone, Send code, Verify; Open shown only when verified | DF-016-E005 |
| DS-162 | Backend | [`pickupBody` DispatchGuestPageRenderer.kt:130-139](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L130-L139) | `pickupBody` | 130-139 | Code section and *I took the package* together | DF-016-E005 |
| DS-163 | Figma | Unverified: Figma unavailable (D06); nodes Design 4621:814 and 4638:729 kept | — | — | — | — |
| DS-163 | Backend | [`guestSendCode` DispatchCourierService.kt:993-1009](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L993-L1009) | `guestSendCode` | 993-1009 | Wait check, new code, counter reset, SMS after commit | DF-016-E006 |
| DS-163 | Backend | [`canGenerateNewOtp` OtpService.kt:382-397](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L382-L397) | `canGenerateNewOtp` | 382-397 | Resend wait and code limit | DF-016-E006 |
| DS-163 | Backend | [`otpStorage` OtpService.kt:102-138](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L102-L138) | `otpStorage` | 102-138 | In-memory store; code defaults | DF-016-E006 |
| DS-163 | Backend | [`sendGuestAccessCode` DispatchCourierNotifier.kt:189-196](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierNotifier.kt#L189-L196) | `sendGuestAccessCode` | 189-196 | English SMS with the code | DF-016-E006 |
| DS-164 | Figma | Unverified: Figma unavailable (D06); nodes Design 4638:729 and 4773:1961 kept | — | — | — | — |
| DS-164 | Backend | [`guestVerifyCode` DispatchCourierService.kt:1012-1033](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1012-L1033) | `guestVerifyCode` | 1012-1033 | Five wrong entries; verification time stamped | DF-016-E006 |
| DS-164 | Backend | [`verifyOtp` OtpService.kt:237-316](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L237-L316) | `verifyOtp` | 237-316 | Attempts per code | DF-016-E006 |
| DS-164 | Backend | [`requireGuestVerified` DispatchCourierService.kt:1217-1225](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1217-L1225) | `requireGuestVerified` | 1217-1225 | Window gate; "the link alone must never be enough" | DF-016-E006 |
| DS-164 | Backend | [`guestOpenPickupLocker` DispatchCourierService.kt:1036-1042](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1036-L1042) | `guestOpenPickupLocker` | 1036-1042 | The gate applied to the pickup door | DF-016-E006 |
| DS-164 | Backend | [`doOpenPickupLocker` DispatchCourierService.kt:578-600](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L578-L600) | `doOpenPickupLocker` | 578-600 | Deposit required; refused after pickup; server-held code; leg COURIER_PICKUP | DF-016-E007 |
| DS-164 | Backend | [`openLocker` DispatchCourierService.kt:1451-1480](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1451-L1480) | `openLocker` | 1451-1480 | Request without custody matching | DF-016-E007 |
| DS-164 | Device | [`openLocker` LockerServiceClientImpl.kt:87-127](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L87-L127) | `openLocker` | 87-127 | Funnel: compartment lock, claim, unlock, success marker, contents record | DF-016-E009 |
| DS-164 | Device | [`unlock` LockerServiceClientImpl.kt:272-338](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L272-L338) | `unlock` | 272-338 | No access-code comparison; legacy board path | DF-016-E009 |
| DS-164 | Device | [`noopWhenDisabled` LockerServiceClientImpl.kt:282-290](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L282-L290) | `noopWhenDisabled` | 282-290 | Success without a board when so configured | DF-016-E009 |
| DS-164 | Device | [`mayOpenAgain` LockerDoorOpenOnceRules.kt:46-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpenOnceRules.kt#L46-L55) | `mayOpenAgain` | 46-55 | Re-open only on board evidence | DF-016-E009 |
| DS-164 | Device | [`claim` LockerDoorOpenGuard.kt:78-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/LockerDoorOpenGuard.kt#L78-L135) | `claim` | 78-135 | Unknown outcome → contact support | DF-016-E009 |
| DS-164 | Flutter | [`dispatch_courier_open_pickup` dispatch_courier_screen.dart:771-783](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L771-L783) | `dispatch_courier_open_pickup` | 771-783 | Open action with the app's own message | DF-016-E010 |
| DS-164 | API | [`dispatchCourierOpenPickupLocker` alababee_api.dart:1200-1205](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1200-L1205) | `dispatchCourierOpenPickupLocker` | 1200-1205 | Open pickup endpoint | DF-016-E010 |
| DS-164 | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:28-37](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L28-L37) | `resolveArgument` | 28-37 | Registered courier identity from the session token | DF-016-E010 |
| DS-165 | Figma | Unverified: Figma unavailable (D06); nodes Design 4773:1961 and 4773:1550 kept | — | — | — | — |
| DS-165 | Backend | [`doConfirmPickup` DispatchCourierService.kt:602-636](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L602-L636) | `doConfirmPickup` | 602-636 | No opening check; IN_TRANSIT; sender hold completed; push | DF-016-E007 |
| DS-165 | Backend | [`guestConfirmPickup` DispatchCourierService.kt:1045-1055](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1045-L1055) | `guestConfirmPickup` | 1045-1055 | Token only, no verification | DF-016-E005 |
| DS-165 | Backend | [`OPEN_PICKUP_LOCKER` DispatchCourierService.kt:1636-1651](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1636-L1651) | `OPEN_PICKUP_LOCKER` | 1636-1651 | Open and confirm offered together on each leg | DF-016-E007 |
| DS-165 | Flutter | [`dispatch_courier_confirm_pickup` dispatch_courier_screen.dart:784-800](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L784-L800) | `dispatch_courier_confirm_pickup` | 784-800 | Confirm pickup without a confirmation dialog | DF-016-E010 |
| DS-165 | API | [`dispatchCourierConfirmPickup` alababee_api.dart:1206-1211](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1206-L1211) | `dispatchCourierConfirmPickup` | 1206-1211 | Confirm pickup endpoint | DF-016-E010 |
| DS-165 | Backend | [`dropoffBody` DispatchGuestPageRenderer.kt:141-160](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L141-L160) | `dropoffBody` | 141-160 | Drop-off panel; *Confirm delivery* beside the code section | DF-016-E005 |
| DS-166 | Figma | Unverified: Figma unavailable (D06); nodes Design 4773:1550 and 4773:1732 kept | — | — | — | — |
| DS-166 | Backend | [`jobDetails` DispatchGuestPageRenderer.kt:288-329](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchGuestPageRenderer.kt#L288-L329) | `jobDetails` | 288-329 | Receiver's name; phone only for a hand-over in person | DF-016-E005 |
| DS-166 | Flutter | [`_jobCard` dispatch_courier_screen.dart:571-728](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L571-L728) | `_jobCard` | 571-728 | Receiver's phone always shown | DF-016-E010 |
| DS-167 | Figma | Unverified: Figma unavailable (D06); nodes Design 4773:1732 and 4638:729 kept | — | — | — | — |
| DS-167 | Backend | [`isGuestVerified` DispatchDeliveryInvitation.kt:164-166](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchDeliveryInvitation.kt#L164-L166) | `isGuestVerified` | 164-166 | Verification window check | DF-016-E006 |
| DS-167 | Backend | [`guestOpenDropoffLocker` DispatchCourierService.kt:1058-1064](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1058-L1064) | `guestOpenDropoffLocker` | 1058-1064 | The gate applied to the receiver's door | DF-016-E006 |
| DS-168 | Figma | Unverified: Figma unavailable (D06); nodes Design 4638:729, 4773:1960 and 4773:2031 kept | — | — | — | — |
| DS-168 | Backend | [`doOpenDropoffLocker` DispatchCourierService.kt:645-676](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L645-L676) | `doOpenDropoffLocker` | 645-676 | Pickup required; hold code read without a status check; leg COURIER_DROPOFF | DF-016-E008 |
| DS-168 | Backend | [`reserveRecipientLockerIfVerified` DispatchLockerCheckSupport.kt:458-494](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/DispatchLockerCheckSupport.kt#L458-L494) | `reserveRecipientLockerIfVerified` | 458-494 | Recipient hold only for a registered recipient (DF-015) | DF-016-E003 |
| DS-168 | Device | [`refuseCustodyMismatch` LockerServiceClientImpl.kt:140-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L140-L176) | `refuseCustodyMismatch` | 140-176 | Deposit into another delivery's compartment refused | DF-016-E009 |
| DS-168 | Backend | [`expireElapsedReservations` LockerReservationExpiryJob.kt:43-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerReservationExpiryJob.kt#L43-L65) | `expireElapsedReservations` | 43-65 | Hold expiry after the slot plus the grace | DF-016-E008 |
| DS-168 | Flutter | [`dispatch_courier_open_dropoff` dispatch_courier_screen.dart:801-813](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L801-L813) | `dispatch_courier_open_dropoff` | 801-813 | Open receiver locker action | DF-016-E010 |
| DS-168 | API | [`dispatchCourierOpenDropoffLocker` alababee_api.dart:1212-1217](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1212-L1217) | `dispatchCourierOpenDropoffLocker` | 1212-1217 | Open drop-off endpoint | DF-016-E010 |
| DS-169 | Figma | Unverified: Figma unavailable (D06); nodes Design 4773:1960, 4773:2031 and 4767:867 kept | — | — | — | — |
| DS-169 | Backend | [`doConfirmDelivery` DispatchCourierService.kt:678-749](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L678-L749) | `doConfirmDelivery` | 678-749 | No opening check; optional proof URL; pushes to sender and recipient | DF-016-E008 |
| DS-169 | Backend | [`guestConfirmDelivery` DispatchCourierService.kt:1067-1078](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1067-L1078) | `guestConfirmDelivery` | 1067-1078 | Token only; no proof | DF-016-E005 |
| DS-169 | Backend | [`notifyRecipientOfArrival` DispatchCourierService.kt:1500-1528](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1500-L1528) | `notifyRecipientOfArrival` | 1500-1528 | Push to the recipient's account; English defaults | DF-016-E014 |
| DS-169 | Backend | [`notifyDispatchParty` AppPushNotificationService.kt:592-611](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L592-L611) | `notifyDispatchParty` | 592-611 | Dispatch push with server templates | DF-016-E014 |
| DS-169 | Backend | [`DispatchDeliveryConfirmRequest` DispatchCourierDtos.kt:81-86](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierDtos.kt#L81-L86) | `DispatchDeliveryConfirmRequest` | 81-86 | Optional proof URL | DF-016-E008 |
| DS-169 | Flutter | [`dispatch_courier_confirm_delivery` dispatch_courier_screen.dart:814-827](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L814-L827) | `dispatch_courier_confirm_delivery` | 814-827 | Empty body; no confirmation dialog | DF-016-E010 |
| DS-169 | API | [`dispatchCourierConfirmDelivery` alababee_api.dart:1218-1224](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1218-L1224) | `dispatchCourierConfirmDelivery` | 1218-1224 | Confirm delivery endpoint | DF-016-E010 |
| DS-169 | Backend | [`evaluate` LockerCollectionRules.kt:54-126](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pickup/LockerCollectionRules.kt#L54-L126) | `evaluate` | 54-126 | The recipient's collection rules (after this flow) | DF-016-E008 |
| DS-164 to DS-169 | Backend | [`doReportFailure` DispatchCourierService.kt:751-795](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L751-L795) | `doReportFailure` | 751-795 | No pickup requirement; DELIVERY_FAILED; sender told | DF-016-E011 |
| DS-164 to DS-169 | Backend | [`isDispatchAwaitingResolution` DeliveryResolutionRules.kt:82-86](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryResolutionRules.kt#L82-L86) | `isDispatchAwaitingResolution` | 82-86 | Resolution only after pickup | DF-016-E011 |
| DS-164 to DS-169 | Backend | [`requireInvitable` DispatchCourierService.kt:1247-1257](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1247-L1257) | `requireInvitable` | 1247-1257 | No new courier after a failure | DF-016-E011 |
| DS-164 to DS-169 | Backend | [`doReturnToSender` DispatchCourierService.kt:849-902](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L849-L902) | `doReturnToSender` | 849-902 | Closes as CANCELLED; declares no admin console | DF-016-E011 |
| DS-157 to DS-169 | Backend | [`cancelInvitation` DispatchCourierService.kt:266-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L266-L288) | `cancelInvitation` | 266-288 | Releases an accepted courier at any stage before delivery | DF-016-E011 |
| DS-157 to DS-169 | Backend | [`requireSenderOrder` DispatchCourierService.kt:1175-1185](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchCourierService.kt#L1175-L1185) | `requireSenderOrder` | 1175-1185 | The sender or the recipient's account | DF-016-E011 |
| DS-157 to DS-169 | Backend | [`release` DispatchDeliveryInvitation.kt:195-204](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/courier/DispatchDeliveryInvitation.kt#L195-L204) | `release` | 195-204 | The comment says before collection only; not enforced | DF-016-E011 |
| DS-164 to DS-169 | Backend | [`DELIVERY_ORDER_TYPES` DeliveryOrderSpecifications.kt:46-52](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/DeliveryOrderSpecifications.kt#L46-L52) | `DELIVERY_ORDER_TYPES` | 46-52 | The admin delivery console excludes dispatch types | DF-016-E012 |
| DS-164 to DS-169 | Flutter | [`_reportFailure` dispatch_courier_screen.dart:282-301](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart#L282-L301) | `_reportFailure` | 282-301 | Reason and notes; no next step sent | DF-016-E011 |
| — | CMS | Missing according to `review_matrix.csv` (search for "dispatch", "courier" and "invitation" recorded there) | — | — | No CMS view | DF-016-E012 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Courier never answers | DS-157 | Timeout | Source-derived | Proposed: the sender is told and can invite another courier | Expires after 12 hours (code default) after two reminders; the sender is told; a new invitation is possible | Partially Collected | DF-016-E002 | — |
| NS-2 Courier accepts but never collects | DS-162 to DS-164 | Timeout | Source-derived | Proposed: deadline and escalation | No job or deadline; the sender can release the courier; the parcel stays in the locker | Verified | DF-016-E011, DF-016-E012 | DF-016-F004 |
| NS-3 Courier collects but never delivers | DS-165 to DS-169 | Timeout | Source-derived | Proposed: deadline, escalation, operator view | Order stays IN_TRANSIT; no job; no administrator view | Verified | DF-016-E012 | DF-016-F004 |
| NS-4 Pickup confirmed before opening | DS-164, DS-165 | State | Source-derived | Proposed: pickup only after a successful opening | Pickup recorded; the pickup door is then refused; the parcel stays in the compartment | Verified | DF-016-E007, DF-016-E009, DF-016-E010 | DF-016-F001 |
| NS-5 Delivery confirmed without opening the receiver's door | DS-168, DS-169 | Hardware | Source-derived | Proposed: delivery only after a successful opening | DELIVERED; the recipient is told the parcel is in the locker | Verified | DF-016-E008 | DF-016-F001 |
| NS-6 Forwarded link used by another person | DS-158 to DS-169 | Security | Source-derived | Implemented (declared in the code): the link alone must never be enough | Doors refused without the SMS code; accept, pickup, delivery, failure and return accepted on the link alone; contact details visible | Verified | DF-016-E005, DF-016-E006 | DF-016-F002 |
| NS-7 Wrong code, repeated | DS-163, DS-164 | Validation | Source-derived | Designed: retry message (DR-172) | Five wrong entries per code; a new code resets the invitation counter; codes per subject limited (code default) | Partially Collected | DF-016-E006 | — |
| NS-8 Code requested again too early | DS-163 | Validation | Source-derived | Designed: timer 00:45 (DR-173) | Refused with a wait message; 90 seconds by code default; no countdown | Partially Collected | DF-016-E005, DF-016-E006 | — |
| NS-9 Verification window ends between the doors | DS-167 | Timeout | Source-derived | Designed: no second request drawn | After 30 minutes (code default) a new code is needed | Partially Collected | DF-016-E006 | — |
| NS-10 Sender's door does not open | DS-164 | Hardware | Source-derived | Proposed: retry or report | Claim released; error shown; retry possible | Partially Collected | DF-016-E009 | — |
| NS-11 Door opened but the parcel was not taken, door shut | DS-164 | Hardware | Source-derived | Proposed: a supervised re-open | Re-open only if the board reports shut and occupied; never on a board that cannot report: *You already opened this locker for this parcel. Confirm the pickup, or report a problem.* | Partially Collected | DF-016-E009 | — |
| NS-12 Unlock outcome unknown after a crash or timeout | DS-164, DS-168 | Timeout | Source-derived | Proposed: a clear outcome and a recovery path | *The previous locker-open result could not be confirmed. Contact support before trying again.*; no dispatch support tool | Partially Collected | DF-016-E009 | — |
| NS-13 Receiver's compartment holds another parcel | DS-168 | Hardware | Source-derived | Proposed: refused | Deposit leg refused (declared in the code) | Partially Collected | DF-016-E009 | — |
| NS-14 Recipient's hold expired before delivery | DS-168 | State | Source-derived | Proposed: the recipient can still collect, or the courier is stopped | The door opens with the expired hold's code; the recipient's collection is refused with *Access to this locker was closed* | Partially Collected | DF-016-E008 | — |
| NS-15 Receiver's locker offline or board cannot report | DS-168, DS-169 | Hardware | Source-derived | Q-005: what confirms the door | An opening failure shows the error; delivery is accepted without any door state | Verified | DF-016-E008, DF-016-E009 | DF-016-F001 |
| NS-16 Damaged parcel found at pickup | DS-164 | Failure | Source-derived | Not designed | Failure report with a free-text reason; no photo; before pickup, the order becomes a dead end | Verified | DF-016-E011 | DF-016-F004 |
| NS-17 Failure reported before pickup | DS-164 | State | Source-derived | Proposed: the sender can retrieve the parcel or invite another courier | DELIVERY_FAILED; no resolution; no new courier; the sender's door leg is already used | Verified | DF-016-E011 | DF-016-F004 |
| NS-18 Courier abandons the job after pickup | DS-166 to DS-168 | Failure | Source-derived | Proposed: escalation; custody recorded | The sender can release and invite a registered replacement, who confirms the collection by a tap | Verified | DF-016-E011 | DF-016-F005 |
| NS-19 Sender cancels at each stage | DS-157 to DS-169 | Cancellation | Source-derived | Proposed: release before pickup only, or with a recorded hand-over | Pending: cancelled. Accepted: released at any stage before delivery. No dispatch order cancel endpoint; the generic order cancel (DF-007-F003) was not traced for dispatch | Verified | DF-016-E011 | DF-016-F005 |
| NS-20 Recipient's account manages the courier | DS-157 | Permission | Source-derived | Proposed: product decision | The recipient passes the sender check and can invite, replace or release | Verified | DF-016-E011 | DF-016-F005 |
| NS-21 Link expiry during the job | DS-164 to DS-169 | Timeout | Source-derived | Q-004: link lifetime | An accepted link never expires; only the code window does | Verified | DF-016-E002 | DF-016-F002 |
| NS-22 Device offline or request timeout | All | Offline | Source-derived | Proposed: a clear message and no false state | App: error message and reload; page: browser error; nothing is queued. A repeated confirm returns early when already recorded | Partially Collected | DF-016-E005, DF-016-E007, DF-016-E010 | — |
| NS-23 Guest action and sender release at the same moment | DS-165 | Concurrency | Source-derived | Proposed: one consistent outcome | The guest path reads the order without the row lock (SYS-F015) | Partially Collected | DF-016-E011 | — |
| NS-24 Registered courier endpoint called by another user or a guest session | All | Permission | Source-derived | Proposed: refused | Identity from the session token; per-order courier check; SYS-F012 contained here | Partially Collected | DF-016-E010 | — |
| NS-25 Dispute over the courier's fee | DS-159 | Payment | Source-derived | Implemented (declared in the code): the fee is agreed outside 3lababee | Both acknowledgements stored; no amount; no platform money | Partially Collected | DF-016-E002 | — |
| NS-26 Locker hardware integration disabled | DS-164, DS-168 | Hardware | Source-derived | Proposed: refused in production | Success without a board when the no-op option is on (configuration not read) | Partially Collected | DF-016-E009 | — |
| NS-27 Older courier door endpoint used on a dispatch order | DS-164 | Security | Source-derived | Proposed: not usable for dispatch | It requires the order's delivery-person ID, which a dispatch order does not set. The access code in order responses is not a door credential in this funnel | Partially Collected | DF-016-E015 | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-016-E001 | Screenshot and UI hierarchy | APK | `local/evidence/DF-016/screenshots/DF-016_ENTRY_UNMAPPED_01_Dispatch-Invitation-Link-Signed-Out-Opens-Sign-In.png`; `local/evidence/DF-016/runtime/DF-016_ENTRY_UNMAPPED_01_Dispatch-Invitation-Link-Signed-Out-Opens-Sign-In.xml`; `local/evidence/DF-016/runtime/capture-log.csv` (captured 21:47:47, focused window the app's main activity). Session 2; isolation RTB-E026; log RTB-E027 | 2026-12-23 | Yes: placeholder token only, no personal data | Entry before DS-158, UI-118, DF-016-F003 |
| DF-016-E002 | Source citation | Backend | Backend: `main/order/dispatch/courier/DispatchCourierService.kt:40-62, 74-76, 82-84, 99-125, 136-180, 188-263, 305-339, 398-480, 1138-1169, 1704-1715, 1726-1792`; `main/order/dispatch/courier/DispatchDeliveryInvitation.kt:19-37, 90-98, 132-145, 154-166`; `main/order/dispatch/courier/DispatchCourierScheduledJobs.kt:34-57`; `main/order/dispatch/courier/DispatchCourierNotifier.kt:57-180, 199-227, 303-321` | 2026-12-24 | Yes | DS-156 to DS-160, UI-118, UI-121, DR-112, DR-114, NS-1, NS-21, NS-25, DF-016-F002 |
| DF-016-E003 | Source citation | Backend | Backend: `main/order/dispatch/UserDispatchService.kt:103-280, 336-374, 394-441`; `main/order/dispatch/DispatchLockerCheckSupport.kt:33, 458-494` (the record consumed from DF-015) | 2026-12-24 | Yes | DS-156, DS-164, DS-168, DR-111 |
| DF-016-E004 | Source citation | Flutter, Android | Mobile: `lib/application/product_deep_link_handler.dart:59-99, 130-182, 201-207, 276-306`; `lib/presentation/screens/splash_screen/splash_screen.dart:125-194`; `android/app/src/main/AndroidManifest.xml:114-135` (host and port values not recorded) | 2026-12-24 | Yes | DS-157, DS-158, UI-118, DF-016-F003 |
| DF-016-E005 | Source citation | Backend (public web page) | Backend: `main/order/dispatch/courier/DispatchInviteLandingController.kt:33-150`; `main/order/dispatch/courier/DispatchGuestPageRenderer.kt:8-39, 41-93, 99-264, 288-345, 356-415`; `main/order/dispatch/courier/DispatchCourierService.kt:915-990, 1045-1130, 1196-1215, 1332-1399`; `main/config/SecurityConfig.kt:129, 186-191`. The renderer's support contact defaults were not recorded | 2026-12-24 | Yes: no contact value recorded | DS-158 to DS-169 (guest path), UI-118, UI-119, UI-121, UI-124, UI-125, UI-135 to UI-139, DR-112, DR-113, DR-114, DR-126, DR-172, DR-173, AC-1, AC-4, DF-016-F002 |
| DF-016-E006 | Source citation | Backend | Backend: `main/order/dispatch/courier/DispatchCourierService.kt:76, 106, 993-1064, 1217-1225, 1314-1323`; `main/order/dispatch/courier/DispatchDeliveryInvitation.kt:132-141, 164-166`; `main/order/dispatch/courier/DispatchCourierNotifier.kt:189-196`; `main/auth/verficationService/OtpService.kt:68-69, 102-138, 162-235, 237-316, 382-411` (code defaults; configured values not read) | 2026-12-24 | Yes | DS-159, DS-162 to DS-164, DS-167, DS-168, UI-119, UI-124, UI-125, DR-113, DR-116, DR-172, DR-173, AC-1, DF-016-F002 |
| DF-016-E007 | Source citation | Backend | Backend: `main/order/dispatch/courier/DispatchCourierService.kt:484-492, 578-643, 1451-1486, 1602-1704` | 2026-12-24 | Yes | DS-162, DS-164, DS-165, UI-125, UI-137, DR-126, AC-2, DF-016-F001 |
| DF-016-E008 | Source citation | Backend | Backend: `main/order/dispatch/courier/DispatchCourierService.kt:496-514, 645-749, 1500-1538`; `main/order/dispatch/courier/DispatchCourierDtos.kt:81-86`; `main/order/pickup/LockerCollectionRules.kt:39-140`; `main/locker/service/LockerReservationExpiryJob.kt:43-65`; `main/locker/config/LockerPickupProperties.kt:19` (code default; configured value not read) | 2026-12-24 | Yes | DS-168, DS-169, UI-125, UI-126, DR-117, DR-126, AC-3, DF-016-F001 |
| DF-016-E009 | Source citation | Device boundary | Backend: `main/order/client/LockerServiceClientImpl.kt:87-176, 261-338, 386-420`; `main/order/client/LockerServiceClient.kt:105-124`; `main/locker/access/LockerDoorOpenOnceRules.kt:40-73`; `main/locker/access/LockerDoorOpenGuard.kt:58-209`; `main/locker/access/LockerDoorOpening.kt:30-93`. Hardware switch and no-op values not read; no board contacted | 2026-12-24 | Yes | DS-164, DS-168, UI-137, UI-126, DR-117, DF-016-F001 |
| DF-016-E010 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/vendor_flow/schedule_dispatch/dispatch_courier_screen.dart:37-152, 224-344, 450-533, 571-728, 730-842, 847-906`; `lib/data/api_services/alababee_api.dart:1154-1244`. Backend: `main/order/dispatch/courier/DispatchCourierController.kt:21-155`; `main/config/CurrentUserIdArgumentResolver.kt:13-37`; `main/order/dispatch/courier/DispatchCourierService.kt:346-395, 1187-1193` | 2026-12-24 | Yes | Registered courier path at DS-158 to DS-169, UI-135 to UI-139, DR-116, AC-2, AC-3, DF-016-F001, DF-016-F003 |
| DF-016-E011 | Source citation | Backend, Flutter | Backend: `main/order/dispatch/courier/DispatchCourierService.kt:266-288, 517-569, 751-902, 1175-1185, 1196-1205, 1236-1257, 1426-1449`; `main/order/dispatch/courier/DispatchDeliveryInvitation.kt:143-145, 173-204`; `main/order/dispatch/UserDispatchController.kt:153-167`; `main/order/deliveryflow/domain/DeliveryResolutionRules.kt:82-86`; `main/order/domain/OrderEnums.kt:65-69`; `main/order/dispatch/courier/DispatchCourierDtos.kt:63-86`. Mobile: `dispatch_courier_screen.dart:282-344`; `lib/presentation/screens/captain_flow/widgets/delivery_failure_remediation_sheet.dart:145-152` | 2026-12-24 | Yes | DS-165, NS-16 to NS-20, NS-23, DF-016-F002, DF-016-F004, DF-016-F005 |
| DF-016-E012 | Source citation and search | Backend, CMS | Backend: `main/order/deliveryflow/admin/service/DeliveryOrderSpecifications.kt:46-52`; `main/order/dispatch/courier/DispatchCourierService.kt:849-853, 1630-1634`; `main/order/dispatch/courier/DispatchCourierScheduledJobs.kt:34-57`. Search: `DispatchDeliveryInvitationRepository` is used only in the courier package, `CustomerDeliveryContactService` and `DeliveryChatParticipantResolver`; no administrator controller in `main/order/dispatch/`. CMS: the DF-016 rows in `review_matrix.csv` (missing; search recorded there) | 2026-12-24 | Yes | NS-2, NS-3, section 6 E, DF-016-F004 |
| DF-016-E013 | Source search | Flutter, Backend | Mobile: `lib/utils/qr_scan_handler.dart`, `lib/utils/qr_scan_payload.dart` and `lib/presentation/screens/product/product_qr_scan_screen.dart` searched for `dispatch`, `invitation` and `/d/`: no match; `lib/presentation/screens/vendor_flow/schedule_dispatch/`: no QR use. Backend: `main/order/dispatch/` uses QR terms only for locker availability (`QrOrderService`); the link is sent only by SMS and push (`DispatchCourierNotifier.kt:57-180`) | 2026-12-24 | Yes | DS-156, UI-115, UI-117, DR-111, CF-010 |
| DF-016-E014 | Source citation | Backend | Backend: `main/order/dispatch/courier/DispatchCourierNotifier.kt:57-255, 277-321`; `main/order/dispatch/courier/DispatchCourierService.kt:625-634, 731-746, 780-793, 1500-1538`; `main/notifications/AppPushNotificationService.kt:570-611` | 2026-12-24 | Yes | DS-157, DS-169, UI-140, DR-126, AC-4, CF-015 |
| DF-016-E015 | Source citation | Backend | Backend: `main/order/domain/OrdersEntity.kt:196-218, 354-394`; `main/order/service/OrderService.kt:894-949`. Census `local/evidence/shared/SYS-E024-authorization-sweep.md`: no dispatch endpoint is listed | 2026-12-24 | Yes: no code value recorded | NS-27, section 6 D |

Session evidence RTB-E014 (session 1, the sign-in screen) is cited as the access boundary only. RTB-E026 (session 2 isolation) and RTB-E027 (session 2 sanitized log) are cited for OBS-1. All three are registered in [RUNTIME.md](../RUNTIME.md).

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-004 | DS-156 to DS-159 (UI-115, UI-117 to UI-121; DR-111 to DR-114, DR-172): the courier link and the designed entry code. DS-162 to DS-164, DS-167 and DS-168 (UI-124, UI-125; DR-116, DR-173): the locker OTP for each door, its phone, renewal, attempts and window. Reassignment of a courier, and the lifetime of an accepted link. | Those items stay *Notes only*. The build uses the link token as identity and has no entry code. Guests verify an SMS code before doors only, and one verification covers both doors within 30 minutes. The link alone can record custody (DF-016-F002). Release is possible after pickup (DF-016-F005). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-004) | Drafted |
| Q-005 | DS-162 (arrival evidence); DS-164 and DS-165 (UI-137; proof of collection); DS-168 and DS-169 (UI-126, UI-140; DR-117, DR-126; door closed, proof of deposit); who may open which door. | DS-162, DS-164, DS-165, DS-168, DS-169, their door screens, DR-117 and DR-126 stay *Notes only*. The build records both legs by a tap, with no photo, no door-closed check and no link to the opening (DF-016-F001). | [Record](../QUESTIONS_AND_CONFLICTS.md#q-005) | Drafted |
| CF-010 | DS-156 to DS-159 (UI-115, UI-117, UI-118, UI-119, UI-121; DR-111, DR-112, DR-113): who issues and shares the order code, the driver link and the locker OTP, and when each expires. | Those items stay *Notes only*. DS-156 and UI-117 are *Missing* whatever the answer: no QR exists. The build has the sender name the courier, the system send the link, and an SMS code before doors. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-010) | Drafted |
| CF-015 | DS-168 and DS-169 (UI-126, UI-140; DR-117, DR-126): a driver completion screen, an owner notification, or both. | DS-169, UI-126 and UI-140 at DS-169 stay *Notes only*. The build shows a short confirmation to the courier and pushes to the sender and the recipient. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-015) | Drafted |

## 12. Findings

### DF-016-F001 · Completing a leg is not tied to a door opening: confirming pickup first locks the courier out of the parcel, and delivery can be confirmed without opening the receiver's door

| Field | Value |
|---|---|
| Category | Hardware Integration Gap |
| Affected flow, steps, screens and rules | DF-016 · DS-164, DS-165, DS-168, DS-169 · UI-137, UI-126, UI-140 · DR-117, DR-126 |
| Affected actor | External courier, registered or guest; sender; recipient |
| Preconditions | An accepted relay with the sender's deposit confirmed (pickup case), or a recorded pickup (delivery case) |
| Reproduction steps | Not reproducible at runtime: the flow needs a genuine invitation or sign-in, and no board may be contacted. Source path for the pickup: 1. Open the job in the app or on the guest page. 2. Before opening, tap *Confirm pickup* (app) or *I took the package* (page); both appear beside *Open pickup locker*. 3. Tap *Open pickup locker*. Result (source-derived): the pickup is recorded as IN_TRANSIT, the sender's hold is completed, and the sender is told *Package picked up*. The opening is then refused with *You already collected this package.* Source path for the delivery: after pickup, tap *Confirm delivery* without opening the receiver's door. Result (source-derived): DELIVERED, and the recipient's account is pushed *Your package is in your locker*. |
| Expected behaviour | Designed: *Done* follows the open-locker state on each leg (DS-164 → DS-165, UI-137; DS-168 → DS-169, UI-126). What proves collection and deposit is open (Q-005). Proposed (security baseline): a leg counts as complete only after a successful opening of that leg's door. Where the board cannot report, an explicit door statement is also required, as in the DF-012 locker delivery proof. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: while the parcel waits, the server offers OPEN_PICKUP_LOCKER and CONFIRM_PICKUP together; after pickup, OPEN_DROPOFF_LOCKER and CONFIRM_DELIVERY together. The app renders them as separate buttons with no confirmation, and the guest page shows *I took the package* and *Confirm delivery* beside the code panel. Pickup and delivery confirmation check only the order's stamps. They read neither the door-open guard's success marker nor the board. Once the pickup is stamped, the pickup opening is refused. The sender's deposit leg has already been used and the sender's hold completed, so the sender cannot open the compartment either (DF-016-E007, DF-016-E008, DF-016-E009, DF-016-E010). Implemented (declared in the code): a compartment is excluded from availability while the occupancy record shows a parcel inside, so it is not offered to another booking (DF-016-E009). |
| Evidence IDs | DF-016-E007, DF-016-E008, DF-016-E009, DF-016-E010 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | Collection and deposit are stamps that the courier declares. They do not read the door-opening record that the funnel already keeps for each leg. *Not Applicable*: the design draws the order of screens but does not state the proof (Q-005). Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The recipient can be told the parcel is in the locker when it is not. The sender's parcel can stay in the sender's compartment with nobody able to open it in the product. |
| Business impact | Rating basis: README 29.2 High (b). It is a physical-access defect, because the door fails to open for the right party, and it produces a wrong delivery record. It is contained: only the accepted courier, or a holder of the guest's link (DF-016-F002), can confirm, and the parcel stays in a compartment excluded from availability. Critical (d) would apply if no operator can open the compartment or close the order. Administrator door controls were not traced (DF-016-F004). |
| Operational impact | Each occurrence needs support to retrieve the parcel and correct the order, with no dispatch tool (DF-016-F004). |
| Recommendation type | Correct |
| Recommended correction | Accept CONFIRM_PICKUP only after a successful COURIER_PICKUP opening for the order. Accept a locker CONFIRM_DELIVERY only after a successful COURIER_DROPOFF opening, with a door-closed statement when the board cannot report. Offer the confirm action only after the opening. |
| Alternatives | Merge open and confirm into one action, with a *Could not take the parcel* branch. |
| Acceptance criteria | Confirming before opening is refused on both legs. After a successful opening, confirmation succeeds. The recipient is told only after a deposit with a successful opening. |
| Retest requirements | Non-production backend with a simulated board, for a registered and a guest courier. Runs: confirm before opening; open then confirm; failed unlock then confirm. |
| Shared reference | SYS-F018. Flow-specific impact: courier relays of dispatches and gifts, where confirming pickup also locks the courier out |
| Status | Draft |

### DF-016-F002 · A guest courier's link alone records collection, delivery, failure and return, and shows the parties' contact details

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-016 · DS-158 to DS-169 (guest path) · UI-121, UI-135, UI-138, UI-126 · DR-112, DR-113, DR-116 |
| Affected actor | Guest courier; sender; recipient; anyone holding a forwarded or leaked link |
| Preconditions | An accepted guest invitation. The link (`/d/` plus the token) is in another person's hands, for example forwarded by the courier. |
| Reproduction steps | Not reproducible at runtime: there is no backend. Source path: 1. Open the link in any browser. The page shows the job with the sender's phone, the receiver's name, the locker addresses and the slot. 2. Post *I took the package*, then *Confirm delivery*. Alternatively, report a failure, choose *Return it to the sender* and confirm. Result (source-derived): each action succeeds without the SMS code. Only the door openings ask for it. |
| Expected behaviour | Implemented (declared in the code): "A compartment opens only for a guest who proved, recently, that they hold the invited phone. The link alone must never be enough — it can be forwarded, and it outlives the delivery." Designed: a one-use security code before the driver sees order details (DR-113, DS-159). Proposed (security baseline): every custody action and every display of personal data requires the same recent phone verification as a door opening. The link stops working when the job ends. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the guest services for confirm pickup, confirm delivery, report failure, choose resolution and return to sender all run the same check. They confirm only that the token belongs to an accepted guest invitation whose phone is still on the order. Only the two door openings call the verification check. Accepting needs only the token and a typed name. After acceptance, the page model includes the sender's phone, the receiver's name, and the receiver's phone for a hand-over in person. It also includes the pickup and drop-off addresses with coordinates, the slot and the parcel description. The page renders them while the job is live. An accepted invitation never expires; after completion, the page shows only a closed message. A return closes the order as CANCELLED, and a confirmed delivery pushes the recipient (DF-016-E005, DF-016-E006, DF-016-E011). |
| Evidence IDs | DF-016-E005, DF-016-E006, DF-016-E011 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The token serves as the guest's identity for every action, and the verification gate was applied to the door openings only. *Not Applicable*: the design has no guest web page, and DR-113 places a code at entry. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A sender or recipient can be told the parcel was collected, delivered or returned when it was not. Their phone numbers and addresses reach whoever holds the link. |
| Business impact | Rating basis: README 29.2 High (b). It is a privacy and custody defect, contained by a preventive control: an unguessable token (12 characters, about 59 bits) sent only to the invited phone. Harm needs the link to be forwarded or leaked. A confirmed personal-data defect is never rated below High. |
| Operational impact | Disputes cannot rely on the history rows, which name the guest by phone whoever acted. |
| Recommendation type | Correct |
| Recommended correction | Require a recent verification for confirm pickup, confirm delivery, report failure, resolution and return. Show contact details only after verification. End the token when the job settles: delivered, returned, released or cancelled. |
| Alternatives | Bind the verification to a browser session cookie set when the code is verified, so that a forwarded link needs a new code sent to the invited phone. |
| Acceptance criteria | Without a verification in the window, every guest custody action is refused and the page shows no contact details. After the job ends, the link shows a closed page only. |
| Retest requirements | Non-production backend with a test SMS gateway: forward the link to a second device and attempt each action before and after verification. |
| Shared reference | None. The never-ending link is related to DF-010-F006 (captain invitation links never expire), which concerns a different link. |
| Status | Draft |

### DF-016-F003 · An invitation link opened in the app goes to sign-in and is dropped; a guest invitation never appears in the app

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-016 · entry before DS-158, DS-158 · UI-118 · DR-112 |
| Affected actor | A courier who opens the SMS link on a phone with the app installed; signed-out registered couriers |
| Preconditions | The app is installed, and Android routes the link to it: a custom-scheme link, or an https link with the app chosen as handler |
| Reproduction steps | Partly observed: a custom-scheme dispatch link with a placeholder token, opened signed out, shows the sign-in screen (OBS-1, DF-016-E001). Source path for the rest: sign in or register; the dashboard opens, and the invitation is not opened. A guest's invitation is not listed in the courier screen even after registration, because the list reads invitations by courier account. |
| Expected behaviour | Designed: the URL leads to a mobile web page (DR-112). Implemented (declared in the code): "this flow is not public: the invited person already holds an account". That comment predates guest couriers (V124). Proposed (platform practice): a link opened while signed out resumes after sign-in, and a guest invitation opens the web page. |
| Observed behaviour | The sign-in screen with a back control appears, with no dispatch content (OBS-1). |
| Source-derived behaviour | Implemented: on a cold start, the splash takes the pending token. When nobody is signed in, it pushes sign-in and returns, and the token is not kept. A link that arrives while the app runs takes the same path through the handler. A signed-in user gets the courier screen on the Invitations tab; the token is not used to select or open the invitation. The courier list queries invitations by courier user ID, which is empty for a guest invitation. The manifest claims the `/d/` and `/dispatch` https links without verification (DF-016-E004, DF-016-E010). Unverified: whether Android hands those links to the app or to the browser by default; this depends on the Android version and the user's choice. |
| Evidence IDs | DF-016-E001, DF-016-E004, DF-016-E010 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The app's link handling predates guest couriers and treats the token only as a hint to open the inbox. *Not Applicable*: the design does not cover app link handling. Basis: source-derived for the dropped token; the sign-in screen is observed in build 19. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A guest courier who opens the link in the app is asked to sign in or register and never reaches the job. A signed-out registered courier must find the invitation manually. |
| Business impact | Rating basis: README 29.2 Medium: a secondary path behaves wrongly. The workaround is to open the link in a browser, which the courier may not know. |
| Operational impact | Senders may cancel and invite again, or call support. |
| Recommendation type | Correct |
| Recommended correction | For a guest invitation, open the web page in the browser or an in-app web view. Otherwise, keep the token through sign-in and open that invitation. |
| Alternatives | Stop claiming the https paths in the manifest, so the SMS link always opens in the browser. |
| Acceptance criteria | A guest link opened on a phone with the app reaches the guest page. A registered courier who signs in after opening the link lands on that invitation. |
| Retest requirements | Android 11 and Android 16 with the app installed: open a test guest link and a test registered link, signed in and signed out. |
| Shared reference | SYS-F019. Flow-specific impact: courier invitations, including guest invitations that never appear in the app |
| Status | Draft |

### DF-016-F004 · A stalled or failed relay has no deadline, escalation or operator tool, and a failure before pickup is a dead end

| Field | Value |
|---|---|
| Category | Operational Gap |
| Affected flow, steps, screens and rules | DF-016 · DS-162 to DS-169 · no DF-016 rule covers failures |
| Affected actor | Sender; recipient; courier; operations and support |
| Preconditions | A courier accepts and does not collect; collects and does not deliver; reports a failure before pickup; or chooses *Contact support* |
| Reproduction steps | Not reproducible at runtime. Static paths. (1) Accept and wait: no job acts. (2) Collect and wait: the order stays IN_TRANSIT. (3) Report a failure before pickup: the order becomes DELIVERY_FAILED with no resolution actions, the sender cannot invite another courier, and the parcel stays in the sender's compartment. (4) Choose *Contact support*: no further action exists. |
| Expected behaviour | Not designed in DF-016: DR-126 covers the success sequence only. Implemented (declared in the code): "a dispatch has no store or admin console to finish it for them". Proposed (platform practice): deadlines for each stage, notices to the sender, and an operator view with retrieve, reassign and close actions. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the scheduled jobs expire and remind pending invitations only. Resolution is possible only after pickup. A new courier is refused once the order is DELIVERY_FAILED. *Contact support* adds no action for anyone. The admin delivery console's order filter covers standard, scheduled, express and gift orders and excludes dispatch types. No administrator controller exists in the dispatch packages, and the matrix records no CMS view (DF-016-E011, DF-016-E012). Not traced: whether a generic administrator endpoint can cancel a dispatch order or open the compartment. |
| Evidence IDs | DF-016-E011, DF-016-E012 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The relay was built as a self-service, peer-to-peer flow without an operator role. *Not Applicable*: the DF-016 design has no failure or recovery branch. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A sender may wait indefinitely. After a failure before pickup, the parcel stays in a compartment the sender cannot open. |
| Business impact | Rating basis: README 29.2 High (c): the only workaround is support for every occurrence. Critical (d) would apply if no administrator endpoint can close a dispatch order or open the compartment; this was not traced. |
| Operational impact | Support has no screen for dispatch relays and must work through direct API calls or the database. |
| Recommendation type | Implement |
| Recommended correction | Add stage deadlines (accepted but not collected; collected but not delivered) with sender notices. After a failure before pickup, let the sender retrieve the parcel or invite another courier. Give operators a dispatch view with release, re-invite, open and close actions. |
| Alternatives | Route every stalled relay to the existing delivery exception queue. |
| Acceptance criteria | A relay past its deadline notifies the sender and appears to operators. After a failure before pickup, the sender can retrieve the parcel or invite another courier. |
| Retest requirements | Non-production backend with shortened deadlines: each stalled state and each failure branch. |
| Shared reference | SYS-F004 (no CMS page). The missing administrator API and the missing deadlines are specific to this flow. |
| Status | Draft |

### DF-016-F005 · A courier can be released after collecting the parcel, and the recipient can manage the sender's courier

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-016 · DS-157, DS-165 to DS-169 · no DF-016 rule covers reassignment |
| Affected actor | Sender; recipient with an account; current and replacement couriers |
| Preconditions | An accepted relay; for the post-pickup case, a recorded pickup |
| Reproduction steps | Not reproducible at runtime. Static path: after pickup, the sender or the recipient cancels the courier request. Result (source-derived): the invitation is CANCELLED, the courier fields are cleared, and the order stays IN_TRANSIT with no courier. The sender then invites a registered replacement, who taps *Confirm collection from the previous courier* and delivers. |
| Expected behaviour | Implemented (declared in the code): release is "the sender takes the job back from a courier who had already accepted but has not collected the parcel yet"; the endpoint summary says the same. Proposed (platform practice): after collection, custody changes only with a recorded hand-over. Who may manage the courier is a product decision. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the cancel path releases an accepted courier whenever the order is neither delivered nor terminal. It does not check the pickup stamp. Release reverts the status only from ASSIGNED_TO_DELIVERY. A replacement after pickup must be a registered user and confirms the hand-over by a tap; no proof from the outgoing courier is asked. The sender check accepts the order's owner or the account matching the recipient's phone, so the recipient can invite, replace or release (DF-016-E011). |
| Evidence IDs | DF-016-E011 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The pickup check described in the comments was not implemented. The recipient was added to the sender check without a separate role. *Not Applicable*: reassignment is not designed. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | After a release, the parcel is with a courier the product no longer tracks, while the record says a replacement took it. |
| Business impact | Rating basis: README 29.2 Medium: a secondary branch behaves wrongly. Only the sender or the recipient can trigger it, acting on their own order. After pickup, a replacement opens only the recipient's deposit leg. Before pickup, the recipient can release the sender's courier and invite one of their own choosing, who would then open the sender's door; whether the recipient may do so is a reassignment question under Q-004, and if it is refused, that path becomes a physical-access defect rated at least High (D02). |
| Operational impact | Support cannot tell from the record who holds the parcel. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Refuse release after pickup unless a hand-over is recorded by both couriers or by support. Decide whether the recipient may manage the courier (Q-004, reassignment). |
| Alternatives | Allow release after pickup only after the courier has reported a failure. |
| Acceptance criteria | A release after pickup without a recorded hand-over is refused. A recipient's request follows the decided role. |
| Retest requirements | Non-production backend: release before and after pickup, as the sender and as the recipient. |
| Shared reference | None. The release and invite endpoints are sender-side (DF-015), but the impact falls on the courier legs; DF-015 records no finding for them (DF-015-F007 covers cancellation) |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-016-R01 | F. Improvement | Requires Product Decision | One custody model for both legs. A door opening records the pickup or the deposit, and every custody action needs the verified phone session. Door codes stay on the server, the link only identifies the job, and it ends with the job. | Addresses DF-016-F001 and DF-016-F002 together (DF-016-E006, DF-016-E007, DF-016-E008, DF-016-E009) | Yes: Q-004, Q-005 |
| DF-016-R02 | C. UI/UX | Correct | Show *I took the package* and *Confirm delivery* only after a successful opening. Confirm delivery before sending it. Show a resend countdown. | DF-016-F001, DR-173 (DF-016-E005, DF-016-E010) | No |
| DF-016-R03 | D. Technical | Correct | Apply the verification gate to every guest custody action and to the contact details. End the token when the job settles. | DF-016-F002 (DF-016-E005, DF-016-E006) | No |
| DF-016-R04 | E. Operational | Implement | Stage deadlines and escalation for accepted and in-transit relays. An operator view and actions. Recovery after a failure before pickup. | DF-016-F004 (DF-016-E011, DF-016-E012) | Partly: deadlines |
| DF-016-R05 | B. Product | Requires Product Decision | Define reassignment: release only before pickup or with a recorded hand-over. Decide whether the recipient may manage the courier. | DF-016-F005 (DF-016-E011) | Yes |
| DF-016-R06 | C. UI/UX | Correct | Open guest links on the web page, and keep a registered courier's link through sign-in. | DF-016-F003 (DF-016-E001, DF-016-E004) | No |
| DF-016-R07 | B. Product | Requires Product Decision | Settle CF-010 (credentials) and CF-015 (completion). Send courier SMS and recipient notifications in Arabic and English. | CF-010, CF-015, DF-031-F007 (DF-016-E013, DF-016-E014) | Yes |

### DF-016-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: the link token is the guest's identity. Door openings need a recent SMS verification, but accept, pickup, delivery, failure and return need only the link. Pickup and delivery are taps that do not read the door record. A registered courier uses the account session and no code. Door codes are used only by the server, one opening per leg. |
| Intended behaviour | Designed: a QR scan, a secure link, a one-use security code, the driver's name and phone, and a locker OTP at each door before *Done* (DR-111 to DR-117, DR-126). Who issues each credential, its expiry and attempts, and the proof per door are open (Q-004, Q-005, CF-010). |
| Identified problem | Custody can be recorded without the door evidence the system already holds, and by anyone holding the link. |
| Supporting evidence (IDs) | DF-016-E005, DF-016-E006, DF-016-E007, DF-016-E008, DF-016-E009 |
| Root cause | See DF-016-F001 and DF-016-F002 |
| User impact | Senders and recipients can trust *picked up* and *delivered*. Couriers cannot lock themselves out by tapping in the wrong order. |
| Business impact | Hypothesis: fewer "delivered but not in the locker" disputes. Not measured. |
| Operational impact | Support can reconstruct custody from door events. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: (1) The link identifies the job and grants nothing alone. (2) A verified phone session (an SMS code to the invited phone, attempt-limited, with a visible resend timer) is required for every custody action and for contact details. Its window is set per leg by product. (3) Pickup is recorded by the successful COURIER_PICKUP opening and the courier's confirmation. Deposit is recorded by the successful COURIER_DROPOFF opening, with a door-closed statement where the board cannot report. (4) The recipient is notified only after (3). (5) The link ends when the job settles; a replacement courier gets a new link. |
| Alternatives, with advantages and disadvantages | (a) Add the gate to custody actions only: the smallest change, but self-locking stays possible. (b) Tie completion to openings only: fixes the record, but a forwarded link still acts. (c) Both, as proposed: complete, with a server change and a page and app change. (d) Require a photo per leg: stronger evidence, but guests have no upload path today. |
| Dependencies and implementation considerations | Q-004 and Q-005; the DF-012 locker delivery proof rules; the door-open guard's success marker; DF-020 gift relays and vendor dispatches, which share the service; translations. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: disputes over relays fall. Measure support contacts per 100 relays, and confirmations refused for lack of an opening, before and after the change. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-016-F001 and DF-016-F002 |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (credentials, windows, proof per door, Q-004 and Q-005) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Link alone identifies the guest"] --> a2["Doors need SMS code"]
    a1 --> a3["Pickup, delivery, return on the link alone"]
    a4["Confirm offered beside Open"] --> a5["Completion without door evidence"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Link identifies the job only"] --> b2["Verified phone session for every custody action"]
    b3["Successful opening of the leg's door"] --> b4["Pickup or deposit recorded"]
    b4 --> b5["Recipient notified"]
    b6["Link ends with the job"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-016 (whole flow) | Notes only | Unverified | Partially Collected | DF-016-E001, DF-016-E002, DF-016-E005, DF-016-E007, DF-016-E008, DF-016-E011, DF-016-E012 | The build replaces the QR with an SMS link and adds a guest web page. Credentials (Q-004), proof per door (Q-005), CF-010 and CF-015 are open. Five findings. |
| `DF-016/DS-156` | Notes only | Missing | Verified | DF-016-E002, DF-016-E003, DF-016-E013 | No dispatch QR exists; the sender names the courier and the system sends a link. Open under CF-010. |
| `DF-016/DS-156/UI-115` | Reject | Unverified | Partially Collected | DF-016-E013 | No dispatch QR or access code is shown. Reference image only. Open under CF-010. |
| `DF-016/DS-156/UI-117` | Notes only | Missing | Verified | DF-016-E013 | No scanning screen for a dispatch QR (completed search). |
| `DF-016/DS-157` | Notes only | Unverified | Partially Collected | DF-016-E002, DF-016-E004, DF-016-E014 | An unguessable link is sent by SMS; an accepted link never expires. Open under CF-010 and Q-004. |
| `DF-016/DS-157/UI-117` | Notes only | Missing | Verified | DF-016-E013 | As at DS-156. |
| `DF-016/DS-157/UI-118` | Notes only | Unverified | Partially Collected | DF-016-E002 | Same link shape; no on-screen chip or copy control. |
| `DF-016/DS-158` | Notes only | Unverified | Partially Collected | DF-016-E001, DF-016-E004, DF-016-E005 | The browser opens the guest page; the app opens sign-in and drops the link (observed signed out). |
| `DF-016/DS-158/UI-118` | Notes only | Unverified | Partially Collected | DF-016-E001, DF-016-E004, DF-016-E005 | Opened by the app while signed out: sign-in (OBS-1). |
| `DF-016/DS-158/UI-119` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | No code at entry; a code is asked before door openings. Open under CF-010 and Q-004. |
| `DF-016/DS-159` | Notes only | Unverified | Partially Collected | DF-016-E002, DF-016-E005, DF-016-E006, DF-016-E010 | Acceptance with a typed name and the fee acknowledgement; no entry code. Open under Q-004. |
| `DF-016/DS-159/UI-119` | Notes only | Unverified | Partially Collected | DF-016-E006 | Five attempts per code; one verification serves both doors for 30 minutes. |
| `DF-016/DS-159/UI-121` | Notes only | Unverified | Partially Collected | DF-016-E005 | Name only; the phone is the invited number. Open under Q-004. |
| `DF-016/DS-160` | Approve | Unverified | Partially Collected | DF-016-E002, DF-016-E005, DF-016-E010 | Job details after acceptance. Phone verification open under Q-004. |
| `DF-016/DS-160/UI-121` | Notes only | Unverified | Partially Collected | DF-016-E002, DF-016-E005 | *Accept delivery* replaces *Continue*. |
| `DF-016/DS-160/UI-135` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Sender and pickup details. Not observed in build 19. |
| `DF-016/DS-161` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Navigation by a maps link or an embedded map. Not observed in build 19. |
| `DF-016/DS-161/UI-135` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | A maps link replaces *Start Navigation*. |
| `DF-016/DS-161/UI-136` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | External map or embedded map. |
| `DF-016/DS-162` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E006, DF-016-E010 | No arrival record; the code panel follows. Open under Q-004 and Q-005. |
| `DF-016/DS-162/UI-136` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Navigation screen role approved. |
| `DF-016/DS-162/UI-124` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | Code to the invited phone; guests only. Open under Q-004. |
| `DF-016/DS-163` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | Six-digit SMS code (code default); wait message; no timer. Open under Q-004. |
| `DF-016/DS-163/UI-124` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | English SMS with the code. |
| `DF-016/DS-163/UI-125` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | One code field and *Verify*; no timer. |
| `DF-016/DS-164` | Notes only | Unverified | Partially Collected | DF-016-E006, DF-016-E007, DF-016-E009, DF-016-E010 | One opening per leg, by the server; confirm is offered before the opening. Open under Q-004 and Q-005. |
| `DF-016/DS-164/UI-125` | Notes only | Unverified | Partially Collected | DF-016-E006, DF-016-E007 | *Open pickup locker* after verification. |
| `DF-016/DS-164/UI-137` | Approve | Unverified | Partially Collected | DF-016-E007, DF-016-E009 | *Take the package out and close the door.* Open under Q-005. |
| `DF-016/DS-165` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E007, DF-016-E011 | Pickup recorded by a tap, without the door record. Open under Q-005. |
| `DF-016/DS-165/UI-137` | Notes only | Unverified | Partially Collected | DF-016-E007 | No photo or door statement. Open under Q-005. |
| `DF-016/DS-165/UI-138` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Receiver and drop-off details. |
| `DF-016/DS-166` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Navigation by a maps link or an embedded map. |
| `DF-016/DS-166/UI-138` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | A maps link replaces *Start Navigation*. |
| `DF-016/DS-166/UI-139` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | External map or embedded map. |
| `DF-016/DS-167` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006, DF-016-E010 | No new code within 30 minutes; otherwise a new code. Open under Q-004. |
| `DF-016/DS-167/UI-139` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E010 | Navigation screen role approved. |
| `DF-016/DS-167/UI-125` | Notes only | Unverified | Partially Collected | DF-016-E006 | Second door within the verification window. |
| `DF-016/DS-168` | Notes only | Unverified | Partially Collected | DF-016-E008, DF-016-E009, DF-016-E010 | One opening of the recipient's compartment, by the server. Open under Q-004 and Q-005. |
| `DF-016/DS-168/UI-125` | Notes only | Unverified | Partially Collected | DF-016-E006, DF-016-E008 | *Open receiver locker* after verification. |
| `DF-016/DS-168/UI-126` | Approve | Unverified | Partially Collected | DF-016-E008, DF-016-E009 | *Place the package inside and close the door.*; no door check. Open under Q-005. |
| `DF-016/DS-169` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E008, DF-016-E014 | Delivery recorded by a tap; pushes to the sender and the recipient. Open under CF-015 and Q-005. |
| `DF-016/DS-169/UI-126` | Notes only | Unverified | Partially Collected | DF-016-E008 | No proof photo; the page then reads *Delivered*. |
| `DF-016/DS-169/UI-140` | Notes only | Unverified | Partially Collected | DF-016-E014 | Sender and recipient pushes, English defaults. Open under CF-015. |
| `DF-016/DR-111` | Notes only | Unverified | Partially Collected | DF-016-E003, DF-016-E013 | Ready for delivery at the sender's deposit, not on a scan. Open under CF-010. |
| `DF-016/DR-112` | Notes only | Unverified | Partially Collected | DF-016-E002, DF-016-E005 | Public mobile page with the brand as text; the link alone acts. Open under Q-004. |
| `DF-016/DR-113` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | No entry code; a code before doors. Open under CF-010 and Q-004. |
| `DF-016/DR-114` | Notes only | Unverified | Partially Collected | DF-016-E002, DF-016-E005 | Name only; the phone comes from the invitation. Open under Q-004. |
| `DF-016/DR-116` | Notes only | Unverified | Partially Collected | DF-016-E006, DF-016-E010 | Guests only; one verification for both doors within the window. Open under Q-004. |
| `DF-016/DR-117` | Notes only | Unverified | Partially Collected | DF-016-E008, DF-016-E009 | Instruction present; *Done* not tied to the open state. Open under Q-005. |
| `DF-016/DR-126` | Notes only | Unverified | Partially Collected | DF-016-E005, DF-016-E007, DF-016-E008, DF-016-E014 | Leg order enforced; no entry verification; notification implemented. Open under Q-005 and CF-015. |
| `DF-016/DR-172` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | Retry message and five attempts per code. Open under Q-004. |
| `DF-016/DR-173` | Approve | Unverified | Partially Collected | DF-016-E005, DF-016-E006 | 90-second wait by code default; no timer. Open under Q-004. |

## 15. Remaining limitations

- No DF-016 courier screen or page was reached. Only the app's link entry was observed, with a custom-scheme link and a placeholder token (OBS-1). Every other assessment is source-derived and stays *Unverified*, except the three *Missing* items based on a completed search. A non-production backend, a genuine test invitation and a test SMS gateway are needed.
- Figma is unavailable (D06). UI-115 is a pasted screenshot and UI-140 a placeholder; no node was viewed, and no visual equivalence is claimed.
- The source declares build 16. Equivalence with build 19 is not proven (D07), in particular for the server's guest page and its rules.
- These configuration values live in files that were not opened, and their values are unknown: invitation lifetime (code default 12 hours), verification window (code default 30 minutes), OTP settings (code defaults: six digits, 90-second life and wait, five attempts, six codes), the public base URL and its scheme, the locker hardware switch and no-op option, the collection grace (code default 48 hours), and the support contacts.
- No locker, board or device gateway was contacted, and no SMS was sent. Door behaviour is described from source only.
- Not traced: whether a generic administrator endpoint can cancel a dispatch order or open a compartment. The ratings of DF-016-F001 and DF-016-F004 depend on it.
- Not traced end to end: the recipient's collection after delivery (`OrderLockerPickupService`); only the collection rules were read. The gift statement on automatic courier assignment (CF-010) belongs to DF-020.
- Android's handling of the unverified https links on Android 11 and Android 16 was not tested.
- OTP codes are held in server memory. Their behaviour across restarts and instances depends on the deployment topology, which is unknown; this is a held lead, not a finding.
- DF-014 and DF-015 were drafted in parallel and not integrated when this draft was written. Possible duplicates are listed for the primary review.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 52 of 52 flow items and 4 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-016 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:49.740Z) |
| Native submission status | Submitted in the explorer and exported natively; 56 records in the flow export |
| Expected scoped decision items | 52 |
| Submitted scoped decision items | 52 |
| Approved count | 16 |
| Rejected count | 1 |
| Notes-only count | 35 |
| Linked questions answered | 2 (Q-004, Q-005) |
| Linked conflicts answered | 2 (CF-010, CF-015) |
| Missing review items | 0 |
| Pending management decisions | CF-010, CF-015, Q-004, Q-005 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified; runtime pending. Only the signed-out entry link was observed (it opens sign-in) |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `e258f95f51c9409a01f1973f74fa432f2be2c0be0b5484017458708995efceb2`) |

### Submission summary

- **Overall engineering assessment.** The designed relay, verify the order, travel to the sender locker, collect, travel to the recipient locker, deposit and notify, is coherent, and the build 16 source implements its sequence with a different credential model. The sender names the courier by phone; the courier receives an SMS link to a guest web page, or a job in the app if registered; and a six-digit code is asked before each guest door opening rather than at entry. Navigation and information screens are approved, one reference screen is rejected because it carries gift wording, and the credential, proof and completion items wait for open decisions.
- **Main strengths.** the server enforces the leg order, opens each door once without revealing the access code, limits code attempts and resends, and serves a bilingual guest page.
- **Main concerns.** completing a leg is not tied to a door opening (DF-016-F001); the guest link alone records collection, delivery, failure and return and shows contact details (DF-016-F002); an invitation link opened in the app is dropped at sign-in (DF-016-F003); a stalled or failed relay has no deadline, escalation or operator tool (DF-016-F004); a courier can be released after pickup and the recipient can manage the sender's courier (DF-016-F005). The dispatch QR, the scan screen, "Start Navigation" and the arrival actions are not built.
- **Remaining implementation risks.** build 19 equivalence is unproven; only the signed-out link entry was observed in build 19 (OBS-1); SMS delivery, the configured link host and scheme and the configured code values were not verified.
- **Remaining business decisions.** CF-010 (who issues and shares the driver link and code), Q-004 (credentials, attempts, expiry and reassignment), Q-005 (who may open which door and the proof per door) and CF-015 (completion screen, notification or both).
- **Recommended improvements.** keep the flow at Notes only until CF-010, Q-004, Q-005 and CF-015 are decided. Correct DF-016-F001 and DF-016-F002 before any live relay, and retest both legs with fictional accounts on a non-production backend.
- **Outstanding evidence limitations.** Source verified; runtime pending. Only the signed-out entry link was observed (it opens sign-in). Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 7 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-016/DS-156/UI-115` | Notes only | Reject | The handoff quotes gift and auto-assignment wording on this reference picture, which is content copied from another service and wrong for a sender-named parcel relay; that is a material design defect rather than an open question. |
| `DF-016/DS-160` | Notes only | Approve | The step only sequences acceptance and the sender details; Q-004 concerns phone verification and does not alter this transition, so the design is clear enough to approve, with the exposure recorded as an implementation gap. |
| `DF-016/DS-162` | Notes only | Approve | The arrival declaration is a clear transition that the open questions may extend but do not contradict; the missing arrival action is an implementation gap, not a design defect. |
| `DF-016/DS-164/UI-137` | Notes only | Approve | The open-locker instruction is clear and satisfies AC-2; the open proof question would add to it rather than change it, so the screen can be approved at this step with DF-016-F001 recorded as an implementation gap. |
| `DF-016/DS-168/UI-126` | Notes only | Approve | The deposit instruction is clear and satisfies AC-3; the open proof question would add to it rather than change it, so the screen can be approved at this step with DF-016-F001 recorded as an implementation gap. |
| `DF-016/DR-172` | Notes only | Approve | A retry message for a wrong code is required whatever credential is selected; the open decisions set the code and the attempt limit, not whether the message exists. |
| `DF-016/DR-173` | Notes only | Approve | Aligned with DF-014 at revalidation: the resend timer is clear; only its duration depends on the renewal interval Q-004 will set. |
