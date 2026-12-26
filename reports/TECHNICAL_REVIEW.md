# 3lababee · Technical Review

**Status:** internal review draft, awaiting Mahmoud Hamam's approval. Findings are drafts. Ratings are proposed. Corrections are *Proposed*, not approved requirements.

This report is the engineering view of the 29 flow reviews, the Vendor banking review and the 25 shared findings. It covers architecture, security, data and state, the locker integration, notifications, error handling and build provenance. Product and commercial questions are in [PRODUCT_AND_BUSINESS_REVIEW.md](PRODUCT_AND_BUSINESS_REVIEW.md); patterns that cross flows are analysed in [CROSS_FLOW_ANALYSIS.md](CROSS_FLOW_ANALYSIS.md).

## 1. Evidence basis

| Source | What it supports | Limit |
|---|---|---|
| Flutter source (declares build 16), Kotlin backend and Next.js CMS snapshots | Every source-derived statement, with path, symbol and line range | No source revision ties these snapshots to the release (see section 10) |
| Release APK, build 19, on an isolated emulator | First launch, onboarding, the sign-in and sign-up entry screens, the captain activation screen in its offline state, signed-out deep links, and string checks of the compiled app | No backend and no test accounts: every authenticated journey stops at sign-in |
| Configuration files | Not read, by rule: they may hold credentials | Values that change behaviour (push, SMS, device-gateway switch, parcel-proof requirement, actuator exposure) are unknown |
| Locker boards, device gateway, payment, SMS and push providers | Not contacted | Hardware behaviour is described from the client code only |

**How to read the ratings.** Of the 233 findings, 6 rest on a build 19 observation traced in source (confidence *High*). The other 227 have confidence *Medium*: most are source-derived only, and about ten also rest on a partial offline observation in build 19 (for example DF-024-F007, DF-011-F002 and SYS-F019). *Evidence status: Verified* on a finding means its source citations were checked line by line; it does not mean the runtime outcome was observed. No runtime outcome for an authenticated journey was confirmed.

## 2. Architecture in brief

The platform has four parts. A full description, with a diagram of confirmed relationships, is in the workspace [README.md, section 11](../README.md#11-system-architecture).

| Component | Technology | Role |
|---|---|---|
| Mobile app | Flutter, `flutter_bloc`, Dio and Retrofit | One app for three roles (customer, vendor, captain); the active view is chosen in the app |
| Backend | Kotlin 1.9, Spring Boot 3.5, PostgreSQL, Flyway | One deployable with two subsystems: `main` (marketplace, lockers, subscriptions, gifts, authentication) and `connect` (logistics engine) |
| CMS | Next.js 14 | Administration pages; its API routes proxy to the backend |
| Lockers | Device gateway or legacy board API, over HTTP through OpenFeign | Every door action is a backend call; the app never talks to a board |

There is no payment gateway. Customers pay by bank transfer or CliQ and upload a receipt for review, or pay cash on delivery for address orders.

### Where the rules are enforced

The pattern behind most Critical and High findings is a rule that the app enforces and the server does not.

```mermaid
flowchart LR
  subgraph App["Mobile app"]
    V["Role view chosen in the app"]
    R["Client-side rules:<br/>eligibility, required documents,<br/>password policy, routing"]
  end
  subgraph Server["Backend"]
    T["Token identity"]
    A["Role and account checks<br/>(missing on many non-admin endpoints)"]
    O["Ownership checks<br/>(present in subscription services;<br/>missing on several order and locker paths)"]
    S["State changes<br/>(locked in subscription services;<br/>not serialized on orders and locker requests)"]
  end
  D["Locker board"]
  App -->|"HTTP by default"| T --> A --> O --> S
  S -->|"door command"| D
```

## 3. Strengths

The reviews record defensive engineering in several modules. These strengths are worth keeping as the model for the rest.

| Strength | Where | Source |
|---|---|---|
| Prices computed on the server, with a quote re-checked at submission | Subscription services; checkout | DF-001 and DF-007 reviews, section 6 |
| Identity taken from the signed-in token, with owner checks on every customer and vendor action | Subscription services (customer and vendor endpoints) | DF-001, DF-003, DF-006 reviews, section 6 |
| Row locks on accept, upload, cancel and expiry, and JPA version columns | Subscription services | DF-002, DF-003, DF-006 reviews, section 6 |
| Idempotent submission and acceptance (an idempotency key backed by a unique index) | Subscription submit and accept; checkout | DF-001, DF-002, DF-007 reviews |
| Notifications written to an outbox and sent after commit | Subscription services | DF-003, DF-006 reviews |
| Proof photos scoped to the assigned captain, the store owner and administrators, and stored outside the public uploads folder | Captain delivery | DF-012 review, section 6 |
| A per-locker lock with occupancy, overlap and allowance checks; cash refused for locker orders | Checkout | DF-007 review, section 6 |

The contrast matters: the subscription-services module shows that the team already uses the patterns the other modules lack. DF-003 and DF-006 found no instance of SYS-F013 or SYS-F015 in that module.

## 4. Security

### 4.1 Transport

- **SYS-F001** (Critical): API traffic defaults to unencrypted HTTP, and the release manifest allows cleartext.
- **SYS-F002** (High): certificate validation is disabled for the whole app.

Every token, code, PIN and personal field crosses the network under these two findings. They are the first item in [IMPROVEMENT_ROADMAP.md](IMPROVEMENT_ROADMAP.md).

### 4.2 Authentication and sessions

| Finding | Summary |
|---|---|
| SYS-F006 (Critical) | A hard-coded administrator credential is accepted over HTTP Basic |
| DF-024-F001 (Critical) | The reset code can be checked without an attempt limit |
| DF-024-F002 | Three failed reset submissions block recovery for a number until the server restarts |
| DF-024-F006 | Session tokens and the remembered password are kept in plain shared preferences |
| DF-031-F005 | Sign-out leaves the server session active |
| SYS-F023 | An administrator's deactivation is not a distinct account state; verification and activation re-enable the account |

Lead, not a finding: authentication codes, issue counts and throttling are held in process memory (`OtpService`). Whether this is a defect depends on the deployment topology, which was not read.

### 4.3 Authorization

Two shared findings cover most of the exposure:

- **SYS-F012** (Critical): non-admin endpoints accept any authenticated caller, including anonymous guests and unverified accounts.
- **SYS-F013** (Critical): object-level authorization trusts the identity the client sends, or checks no ownership at all.

Their Critical flow instances are DF-007-F001, DF-007-F002, DF-007-F003, DF-012-F002, DF-014-F005, DF-021-F003, DF-022-F006 and DF-028-F001. **SYS-F016** (Critical) adds account lookups that resolve any account by phone, user ID, e-mail or exact name; DF-015-F001 is its Critical instance.

Older endpoints that take the actor from the request are a recurring variant: DF-012-F005, and the legacy administrator status tools (`OrderAdminService`), recorded as a note under SYS-F013.

### 4.4 Personal data and documents

| Finding | Summary |
|---|---|
| SYS-F014 | Uploaded documents and payment receipts are publicly served; the generic upload accepts any caller and directory (instances DF-011-F003, DF-028-F002) |
| DF-022-F006 (Critical) | Another customer's order list, with addresses and recipient phones, is readable by any caller |
| DF-014-F005 (Critical) | Any registered account can list every active driver's name and phone number |
| DF-021-F006 | E-mail addresses across a locker membership, including declined and removed people |
| DF-026-F002 | Store search returns commission, contact e-mail and reviewer notes |
| DF-006-F001, DF-013-F004 | Customer phone numbers kept for vendors and captains with no time limit |

Leads for engineering: a full phone number in a warning log when a captain SMS fails, and deep links logged at debug level in build 19, including invitation codes.

### 4.5 Codes, PINs and door credentials

- The locker access code is generated with a non-cryptographic random number and reaches other parties through the order list and the logs (DF-007-F002).
- The delivery PIN is returned by an order read that any token holder can call (DF-012-F002), and the server has no attempt limit on it (DF-012-F003).
- The owner's one-time security number is never checked (DF-014-F003).
- The pickup code is one the captain's app already holds (DF-012-F001).

The proposed answer to [Q-004](../reviews/QUESTIONS_AND_CONFLICTS.md#q-004) sets one baseline: a random code per label verified by the server, a PIN shown only to the buyer, and limited attempts with lock-out.

## 5. Data and state

| Concern | Records | Note |
|---|---|---|
| Schema not reproducible from migrations | SYS-F003 | No Flyway migration creates the core tables; the baseline migration is empty |
| Unserialized state changes | SYS-F015: DF-009-F003, DF-012-F009, DF-018-F002, DF-027-F004 | Orders and locker requests; the subscription module locks rows |
| Deadlines that ignore receipt state | SYS-F024: DF-001-F001, DF-008-F001; DF-027-F003 related | A customer who has paid can lose the order or subscription |
| Values priced but not stored | DF-001-F002 | Conflict fixes are priced, but the vendor's acceptance schedules the original deliveries |
| Optimistic-lock conflicts | DF-004-F007 | The version is not in the edit contract, and a conflict returns HTTP 500 |
| Jobs that outlive their order | DF-003-F005, DF-012-F008 | A released cycle or a cancelled order leaves a live job, and in DF-003-F005 an openable door |
| Prices shown against prices charged | DF-026-F001 | The cart shows current prices; totals use the stored ones |
| Money precision | DF-004-R04; routed to Q-016 in the sprint 9 decisions | Two-decimal amounts against three-decimal fils; a product decision |

## 6. Locker and hardware integration

The backend sends door commands to a device gateway or to a legacy board API. A configuration switch selects the path; its code default is the legacy board, and its deployed value was not read.

| Concern | Records |
|---|---|
| Custody recorded without a successful door opening | SYS-F018: DF-002-F003, DF-012-F006, DF-016-F001 |
| Unrestricted openings with no durable record | SYS-F021 |
| Hardware failures lose their stable error code | SYS-F022 |
| A released reservation's door can still be opened | DF-003-F005: the strict reservation check runs only when the caller requests it, and this caller does not |
| No action opens the drop-off compartment | DF-002-F001: depends on whether a board keypad accepts a reservation code (unverified) |
| Doors that open outside the booked window or for the wrong role | DF-014-F004, DF-021-F002, DF-015-F002 |

No board, gateway or simulator was used. Every statement about door behaviour is source-derived.

## 7. Integrations and notifications

| Integration | Observation | Records |
|---|---|---|
| Push (Firebase) | The subscription module uses an outbox. Copy is English unless an Arabic template is active, and the app does not send the user's language choice to the server | DF-031-F007; DF-029 template content |
| SMS gateway | Credentials and message text are sent as URL query parameters; transport configuration not read | Lead, owner confirmation |
| Kafka | Producer only; no consumer in the workspace | Workspace README section 13 |
| Feign clients with no URL | `delivery-service`, `vendor-service`, `notification-service` have no URL or discovery | Workspace README section 13; not assessed in a flow |
| QR fallback | A hard-coded external host in the fallback payload | Lead, owner confirmation |
| Payment | No gateway; manual receipts. Locker purchases have no in-app payment | DF-027-F001 (Critical), SYS-F024 |

## 8. Errors, localization and client behaviour

- **SYS-F025** (Medium): server failures reach the user as the server's English sentence or a literal *Error*. The consolidation search found 41 such fallbacks in 18 files ([SYS-E026](../reviews/SHARED_FINDINGS.md#evidence-register), a private search record summarized in the shared evidence register).
- Sign-in and recovery have no defined error contract (DF-024-F008). The app accepts passwords the server rejects (DF-024-F003).
- Start-up sign-out runs before Firebase is ready, an unhandled exception seen in build 19 (SYS-F005).
- Rules enforced only in the app: the locker eligibility rule (DF-001-F005), required captain documents (DF-011-F004), and store status outside the shop catalogue (SYS-F017).

## 9. Findings by category

All 233 findings (208 flow and 25 shared), by the category in [FINDINGS_REGISTER.csv](FINDINGS_REGISTER.csv) and by proposed severity.

| Category | Total | Critical | High | Medium | Low |
|---|---:|---:|---:|---:|---:|
| Permission or Role Concern | 57 | 15 | 33 | 7 | 2 |
| Incorrect Implementation | 37 | 0 | 5 | 17 | 15 |
| Partial Implementation | 24 | 0 | 1 | 12 | 11 |
| State Transition Issue | 20 | 0 | 12 | 8 | 0 |
| Data Integrity Concern | 18 | 0 | 9 | 5 | 4 |
| Business Logic Gap | 17 | 0 | 7 | 9 | 1 |
| UX Friction | 16 | 0 | 0 | 2 | 14 |
| Missing Functionality | 15 | 1 | 2 | 6 | 6 |
| Navigation Issue | 11 | 0 | 0 | 6 | 5 |
| Operational Gap | 8 | 0 | 2 | 5 | 1 |
| API Contract Mismatch | 4 | 0 | 1 | 1 | 2 |
| Missing Requirement | 3 | 0 | 1 | 2 | 0 |
| Hardware Integration Gap | 2 | 0 | 2 | 0 | 0 |
| Design Inconsistency | 1 | 0 | 0 | 1 | 0 |
| **Total** | **233** | **16** | **75** | **81** | **61** |

Fifteen of the sixteen Critical findings are permission or role concerns. The sixteenth, DF-027-F001, is a missing payment function. Sixty-one flow findings point to a shared finding; [CROSS_FLOW_ANALYSIS.md](CROSS_FLOW_ANALYSIS.md), section 5, explains how instances and root causes are counted.

## 10. Build provenance

| Item | Position |
|---|---|
| Mobile | The source declares 1.0.0+16; the release APK is 1.0.0 build 19. The APK's compiled libraries and assets match the source structurally, but code equivalence is not established (decision D07) |
| Backend | No application version; the version used by build 19 is unknown |
| CMS | Files dated about eight months before the other snapshots; accepted as the CMS baseline (decision D08) |
| What closes the gap | [Q-028](../reviews/QUESTIONS_AND_CONFLICTS.md#q-028): each component's source revision for the release, and the APK hash |

## 11. Observations outside the flow findings

Architecture discovery recorded these items before the flow reviews. No flow review assessed them, because they lie outside the 29 flows. They carry no severity and need engineering triage. Locations are in the workspace [README.md, section 23.2](../README.md#232-preliminary-technical-observations-static-not-findings); values are deliberately not reproduced.

- Credentials as literals in tracked backend configuration and seed migrations (category and location only).
- A legacy checkout path that returns success for non-cash payments, and a webhook signature check that always passes.
- Two-factor verification and backup codes left as `TODO()` while their endpoints are exposed.
- A production CORS configuration bound to a profile name the deployment does not activate.
- An avatar fallback that can upload user images to public anonymous file hosts, enabled by default.
- CMS middleware that exempts every page and excludes the API, a token kept in browser storage, and no role gating in the CMS interface.
- CMS non-master branches deploying automatically to the same namespace.
- Backend integration tests bound to a profile that points at a remote database, and mobile integration tests that target the live backend. The review ran none of them.

## 12. What a technical retest needs

1. An approved, isolated non-production backend with fictional accounts for each role.
2. The release baseline from Q-028.
3. A locker simulator or a test board, for door and custody paths.
4. Read access, under the owner's control, to the configuration values listed in [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md), section 3.

Each finding records its own retest requirement in its flow review, section 12. The exit criteria for each stage are in [IMPROVEMENT_ROADMAP.md](IMPROVEMENT_ROADMAP.md).
