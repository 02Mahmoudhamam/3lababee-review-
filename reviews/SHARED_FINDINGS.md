# Shared findings

Status: In progress. Internal draft for Mahmoud Hamam; every rating is a proposal.

A shared finding is one problem with one root cause that affects several flows, such as a missing database migration or an administrative capability absent from the CMS. It is defined once here, with ID SYS-Fnnn, and each affected flow review cites it instead of recording a separate defect. This prevents one root cause from being counted as several independent defects. A problem first confirmed inside one flow stays in that flow's review (DF-xxx-Fnnn) and is cited from the others.

Each block uses the finding format of [TEMPLATE.md section 12](TEMPLATE.md#12-findings), plus an *Affected flows* row. Server addresses are never reproduced here; evidence states only their form (for example an IPv4 literal).

## Summary

| ID | Title | Category | Severity (proposed) | Affected flows |
|---|---|---|---|---|
| [SYS-F001](#sys-f001--api-traffic-defaults-to-unencrypted-http) | API traffic defaults to unencrypted HTTP | Permission or Role Concern | Critical | Every flow that calls the backend: all except DF-025 |
| [SYS-F002](#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) | TLS certificate validation is disabled for the whole app | Permission or Role Concern | High | As SYS-F001, and any HTTPS call the app makes |
| [SYS-F003](#sys-f003--core-tables-are-not-created-by-any-database-migration) | Core tables are not created by any database migration | Data Integrity Concern | Medium | Every flow that stores data |
| [SYS-F004](#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis) | The CMS snapshot has no page for several administrative APIs | Operational Gap | High | 21 flows and Vendor banking |
| [SYS-F005](#sys-f005--start-up-sign-out-runs-before-firebase-is-initialized) | Start-up sign-out runs before Firebase is initialized | Incorrect Implementation | Low | Every cold start without a session (observed with DF-025 and DF-024) |
| [SYS-F006](#sys-f006--a-hard-coded-administrator-credential-is-accepted-over-http-basic) | A hard-coded administrator credential is accepted over HTTP Basic | Permission or Role Concern | Critical | Every flow with an operator step through the admin API, including orders, lockers and dispensing |
| [SYS-F007](#sys-f007--changes-to-a-vendors-payout-account-take-effect-for-customers-at-once-with-no-verification-audit-trail-or-notice) | Changes to a vendor's payout account take effect for customers at once, with no verification, audit trail or notice | Business Logic Gap | High | Vendor banking and 9 flows (DF-001 to DF-005, DF-007 to DF-009, DF-020) |
| [SYS-F008](#sys-f008--bank-details-are-collected-in-two-unsynchronised-places-with-different-field-sets) | Bank details are collected in two unsynchronised places with different field sets | Data Integrity Concern | High | Vendor banking and 9 flows (DF-001 to DF-005, DF-007 to DF-009, DF-020) |
| [SYS-F009](#sys-f009--bank-field-rules-differ-from-the-bank-board) | Bank field rules differ from the bank board | Incorrect Implementation | Medium | Vendor banking, DF-004, DF-005, DF-009 |
| [SYS-F010](#sys-f010--the-bank-list-is-a-single-country-code-constant-and-the-stored-value-is-the-banks-name-not-its-id) | The bank list is a single-country code constant and the stored value is the bank's name, not its ID | Incorrect Implementation | Low | Vendor banking, DF-004, DF-005, DF-009 |
| [SYS-F011](#sys-f011--saved-account-confirmation-and-masking-of-banking-identifiers-are-not-implemented-consistently) | Saved-account confirmation and masking of banking identifiers are not implemented consistently | Partial Implementation | Low | Vendor banking, DF-001, DF-002, DF-003 |
| [SYS-F012](#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts) | Non-admin endpoints accept any authenticated caller, including anonymous guests and unverified accounts | Permission or Role Concern | Critical | Every flow using non-admin endpoints; administrative instances in DF-011, DF-026, DF-028 |
| [SYS-F013](#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) | Object-level authorization trusts the identity the client sends | Permission or Role Concern | Critical | DF-007, DF-008, DF-009, DF-014, DF-015, DF-020, DF-021, DF-022, DF-028 and the order and locker endpoints |
| [SYS-F014](#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory) | Uploaded documents and payment receipts are publicly served, and the generic upload accepts any caller and directory | Permission or Role Concern | High | 12 flows that upload documents, receipts, proofs or photos |
| [SYS-F015](#sys-f015--state-transitions-on-orders-and-locker-requests-are-not-serialised) | State transitions on orders and locker requests are not serialised | Data Integrity Concern | High | DF-009, DF-012, DF-018, DF-027 |
| [SYS-F016](#sys-f016--account-lookups-resolve-any-account-by-phone-user-id-e-mail-or-exact-name-and-return-its-identity) | Account lookups resolve any account by phone, user ID, e-mail or exact name and return its identity | Permission or Role Concern | Critical | DF-015, DF-016, DF-017, DF-020 |
| [SYS-F017](#sys-f017--store-status-active-and-approved-is-enforced-only-by-the-shop-catalogue-and-client-navigation) | Store status (active and approved) is enforced only by the shop catalogue and client navigation | Permission or Role Concern | High | DF-001, DF-002, DF-004, DF-005, DF-006, DF-010, DF-029 |
| [SYS-F018](#sys-f018--custody-steps-are-recorded-without-a-successful-door-opening) | Custody steps are recorded without a successful door opening | Data Integrity Concern | High | DF-001, DF-002, DF-006, DF-012, DF-016, DF-020 |
| [SYS-F019](#sys-f019--links-opened-while-signed-out-are-not-resumed-after-sign-in) | Links opened while signed out are not resumed after sign-in | Incorrect Implementation | Medium | DF-016, DF-026 |
| [SYS-F020](#sys-f020--customers-accept-a-vendor-return-and-refund-policy-that-no-vendor-can-publish-and-acceptance-is-not-recorded) | Customers accept a vendor return and refund policy that no vendor can publish, and acceptance is not recorded | Business Logic Gap | Medium | DF-001, DF-002, DF-022 |
| [SYS-F021](#sys-f021--unrestricted-door-openings-leave-no-durable-record) | Unrestricted door openings leave no durable record | Operational Gap | Medium | DF-020, DF-021 and the operator override |
| [SYS-F022](#sys-f022--door-hardware-failures-lose-their-stable-error-code) | Door hardware failures lose their stable error code | Incorrect Implementation | Low | Every flow that opens a door (instance in DF-015) |
| [SYS-F023](#sys-f023--an-administrators-deactivation-is-not-a-distinct-account-state-so-verification-and-activation-paths-re-enable-the-account) | An administrator's deactivation is not a distinct account state, so verification and activation paths re-enable the account | Permission or Role Concern | High | DF-011, DF-024 |
| [SYS-F024](#sys-f024--receipt-outcomes-do-not-govern-the-payment-window-so-a-customer-who-has-paid-can-lose-the-order-or-subscription) | Receipt outcomes do not govern the payment window, so a customer who has paid can lose the order or subscription | State Transition Issue | High | DF-001, DF-002, DF-003, DF-006, DF-007, DF-008, DF-020 |
| [SYS-F025](#sys-f025--server-failures-reach-the-user-as-the-servers-english-sentence-or-an-untranslated-error) | Server failures reach the user as the server's English sentence or an untranslated "Error" | UX Friction | Medium | All flows with server calls (instances in DF-003, DF-024) |

### SYS-F001 · API traffic defaults to unencrypted HTTP

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | All flows that call the backend API: DF-001 to DF-022, DF-024, DF-026 to DF-029, DF-031 and Vendor banking. DF-025 makes no API call. |
| Affected flow, steps, screens and rules | Every API request: sign-in and registration (DF-024), payment proof upload (DF-007, DF-008, DF-027), locker access codes and door actions (DF-014 to DF-016, DF-020, DF-021), personal and order data in every flow |
| Affected actor | Every user of the mobile app: customers, vendors, captains, locker owners, couriers |
| Preconditions | The device is on a network that another party can observe (public Wi-Fi, a shared network, a compromised router) |
| Reproduction steps | Not reproducible at runtime in the isolated environment: no request leaves the device. Static and binary evidence only. |
| Expected behaviour | Proposed (security baseline; no handoff rule or business decision states it): API traffic that carries credentials, tokens, personal data and payment proofs is encrypted in transit (HTTPS). |
| Observed behaviour | Not observed: network traffic cannot be captured offline. |
| Source-derived behaviour | Implemented: the API base URL defaults to an `http://` address with an IPv4 literal host and a port unless a build-time value replaces it ([`baseUrl` app_strings.dart:9-12](../local/source/mobile-codex-release-feedback-20261025/lib/common/constants/app_strings.dart#L9-L12)); the HTTP client uses it ([`getDio` network_module.dart:15-17](../local/source/mobile-codex-release-feedback-20261025/lib/application/di/network_module.dart#L15-L17)). The Android manifest permits cleartext traffic ([`usesCleartextTraffic` AndroidManifest.xml:28](../local/source/mobile-codex-release-feedback-20261025/android/app/src/main/AndroidManifest.xml#L28)) and the network security configuration permits it app-wide ([`base-config` network_security_config.xml:8-12](../local/source/mobile-codex-release-feedback-20261025/android/app/src/main/res/xml/network_security_config.xml#L8-L12)). The compiled build 19 library contains three `http://` URLs with an IPv4 host and a port, and no `https://` URL with an IPv4 host (SYS-E003). Sprint 9 additions, recorded from the flow reviews' notes and not re-verified at consolidation: the payment step tells the customer that the information is secure and encrypted while traffic defaults to HTTP (DF-008 review); the courier invitation SMS link takes its scheme from the configured base URL, and the Android manifest lists `http` variants for the dispatch link paths (DF-016 review). |
| Evidence IDs | SYS-E002, SYS-E003 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Development default (an IP address without a certificate) kept as the release configuration; cleartext explicitly enabled in two places. The deployment's server-side TLS set-up is unverified. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Phone numbers, passwords at sign-in, session tokens, OTP codes, addresses, payment proofs and locker access codes can be read by anyone who can observe the network path. A stolen session token gives access to the account. |
| Business impact | Account takeover, exposure of customers' personal data and payment documents, and of locker access; regulatory and reputational exposure. Severity rule (c) in README section 29.2: credentials and tokens exposed to an unauthenticated party with no preventive control. Escalated under README section 24.3 rule 6. |
| Operational impact | Incidents would be detected, if at all, only after the event; exposed tokens and codes cannot be recalled. |
| Recommendation type | Correct |
| Recommended correction | Serve the API on a domain with a valid certificate; build every release with an `https://` base URL; set `usesCleartextTraffic="false"` and remove `cleartextTrafficPermitted="true"` from the base configuration; rotate session tokens after the switch. Fix together with SYS-F002. |
| Alternatives | Keep HTTP only for a named development build flavour, never in release; or pin the certificate in addition to normal validation. |
| Acceptance criteria | A release build makes no cleartext request: the manifest disallows cleartext, the compiled library contains no `http://` API URL, and a traffic capture on a test network shows only TLS to the API. |
| Retest requirements | On the approved non-production backend: capture traffic during sign-in, an order and a locker action; confirm TLS 1.2 or later and that a cleartext request is refused by the OS. |
| Shared reference | None |
| Status | Draft |

### SYS-F002 · TLS certificate validation is disabled for the whole app

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | As SYS-F001, plus any HTTPS request made through the platform HTTP client |
| Affected flow, steps, screens and rules | Every network request made with `dart:io` HTTP clients, including the default API client |
| Affected actor | Every user of the mobile app |
| Preconditions | An attacker can intercept traffic (for example a rogue Wi-Fi access point) and present any certificate |
| Reproduction steps | Not reproducible at runtime in the isolated environment. Static evidence only. |
| Expected behaviour | Proposed (security baseline): the app rejects a server certificate that is invalid, expired or issued for another host. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: at start-up, before the first frame, the app installs a global HTTP override ([`HttpOverrides` main.dart:43](../local/source/mobile-codex-release-feedback-20261025/lib/main.dart#L43)) whose `badCertificateCallback` returns `true` for every certificate and host ([`MyHttpOverrides` my_http_overrides.dart:3-9](../local/source/mobile-codex-release-feedback-20261025/lib/application/network/my_http_overrides.dart#L3-L9)). It is not limited to debug builds. |
| Evidence IDs | SYS-E001 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A development work-around for self-signed or IP-address certificates left active in the release code |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | While SYS-F001 stands, traffic is already readable. Once HTTPS is adopted, this override would still let an active attacker read and change traffic, so fixing SYS-F001 alone does not protect users. |
| Business impact | Rated High rather than Critical only because SYS-F001 currently dominates the exposure; it becomes Critical as soon as HTTPS is the only protection. A confirmed credential-exposure defect is never rated below High (README section 29.2). |
| Operational impact | As SYS-F001 |
| Recommendation type | Correct |
| Recommended correction | Remove the global override from release builds; if a development server needs a private certificate, trust that certificate explicitly in a development flavour only. |
| Alternatives | Certificate pinning for the API host in addition to default validation |
| Acceptance criteria | No `badCertificateCallback` that returns `true` in release code; a connection to a host presenting an invalid certificate fails. |
| Retest requirements | On a test network, present a self-signed certificate for the API host and confirm that the app refuses the connection and shows its network error state. |
| Shared reference | SYS-F001 |
| Status | Draft |

### SYS-F003 · Core tables are not created by any database migration

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flows | Every flow that stores data: all except DF-025 |
| Affected flow, steps, screens and rules | Users and sessions (DF-024), carts and orders (DF-007 to DF-009, DF-022, DF-026), order status history (DF-009, DF-012, DF-018), lockers (DF-014 to DF-021, DF-027) |
| Affected actor | Engineering and operations; indirectly every user |
| Preconditions | A new environment is created, or a schema change is reviewed |
| Reproduction steps | Not applicable: static inspection of the migration folder |
| Expected behaviour | Proposed (engineering practice): the versioned migrations create and change every table, so any environment can be rebuilt and reviewed from them. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the 159 Flyway migrations contain no `CREATE TABLE` for the core tables; `V1__baseline.sql` is empty ([V1__baseline.sql](../local/source/3lababee-new/src/main/resources/db/migration/V1__baseline.sql)). Users, sessions, orders, order items, products and lockers are only altered by later migrations; carts, cart items and order status history appear in no migration at all (SYS-E004). The tables must therefore be created outside Flyway, most likely by the ORM's automatic schema generation; the configuration that would confirm this was not opened, because configuration files may hold secrets. Sprint 9 additions, recorded from the flow reviews' notes and not re-verified at consolidation: migrations V43, V45 and V136 alter `locker_reservations`, which no migration creates (DF-015 review); a CMS hard delete of a product variant leaves cart lines that then fail to map (`ProductService.kt`, `ShopExtentions.kt`; the outcome depends on a foreign key that was not confirmed). |
| Evidence IDs | SYS-E004 |
| Evidence status | Verified |
| Implementation assessment | Partial Match |
| Root cause | Unverified: the schema predates the Flyway baseline and is maintained by another mechanism |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | None directly. Indirectly, constraints that protect order and payment data cannot be reviewed from the source. |
| Business impact | The approved non-production backend needed for runtime verification cannot be built reproducibly from the repository; schema drift between environments is likely and undetectable. |
| Operational impact | Environment set-up and data repair depend on knowledge outside the repository. |
| Recommendation type | Implement |
| Recommended correction | Export the current production schema (structure only) as a baseline migration, mark it as the Flyway baseline, and disable automatic schema generation outside local development. |
| Alternatives | Keep automatic generation but add a schema-diff check in the release pipeline |
| Acceptance criteria | An empty database migrated with Flyway alone yields the full schema; the ORM's validation mode passes against it. |
| Retest requirements | Build the non-production backend from migrations only and run the backend's own start-up validation. |
| Shared reference | None |
| Status | Draft |

### SYS-F004 · The CMS snapshot has no page for several administrative APIs

| Field | Value |
|---|---|
| Category | Operational Gap |
| Affected flows | DF-001 to DF-006 (subscription services, refund cases, incidents), DF-009 (admin delivery console: stuck reviews, overdue payments and responses), DF-010 to DF-013 and DF-018 (captains, activation, earnings), DF-014 to DF-016 (delivery unlock state, dispatch, courier invitations), DF-020 (gifts), DF-021 (locker memberships, instance DF-021-F010), DF-022 (return and exchange window), DF-027 (locker fulfilment, activation, payment proof confirmation, the approved-requests list and the platform's own payment details, which migration V158 says are edited from a CMS settings page that does not exist), DF-028 (category attribute templates, found during the DF-028 review, DF-028-E022), DF-029 (AI Reels applications) and Vendor banking (bank details): 21 flows and the Vendor banking area. DF-025 needs no CMS. DF-031's support contacts are an app constant, a different root cause recorded in the DF-031 review. |
| Affected flow, steps, screens and rules | The operator steps that each ticket assigns to administration or support; detailed in each flow review |
| Affected actor | Operations, support and administrators |
| Preconditions | An operator must act: approve, confirm, correct, refund or investigate |
| Reproduction steps | Not applicable: static search of the CMS snapshot |
| Expected behaviour | Designed: the tickets and rules assign operator actions (for example confirming a locker payment proof or approving a captain) that need an administrative tool. |
| Observed behaviour | Not observed: the CMS was not run. |
| Source-derived behaviour | Implemented: for each listed domain, a recorded search of the CMS snapshot source found no page, component or route that calls the corresponding administrative API (the `cms` rows with status `missing` in [review_matrix.csv](../review_matrix.csv), SYS-E005). The flow reviews add domains the matrix did not record: category attribute templates (DF-028-E022) and the platform payment details used for locker purchases (DF-027-E016). Where the backend has the administrative endpoint, only direct API calls or database access remain. DF-009 adds the admin delivery console: the API has administrator-only exception queues (payment review stuck, payment overdue, vendor response overdue) and actions (extend the payment deadline, verify or reject a receipt, cancel an order), and the CMS orders page covers only accept, reject, prepare and ready (DF-009-E017). DF-015 adds dispatch operations: no CMS page lists dispatches or courier invitations or offers a retrieval action for a deposited parcel, and an order-level open in the CMS orders service is called by no page (instance [DF-015-F005](DF-015/REVIEW.md#df-015-f005--a-dispatch-has-no-deadline-before-deposit-and-no-retrieval-path-after-it), DF-015-E013). DF-016 adds the courier relay: the admin delivery console's order filter excludes dispatch types, and no administrator API or CMS page handles a stalled or failed relay (instance [DF-016-F004](DF-016/REVIEW.md#df-016-f004--a-stalled-or-failed-relay-has-no-deadline-escalation-or-operator-tool-and-a-failure-before-pickup-is-a-dead-end), DF-016-E012). DF-021 adds locker memberships: the CMS has no membership list, removal, update or door-opening history, and its only share form posts to the owner-only path with an e-mail address, so an operator cannot add a member (instance [DF-021-F010](DF-021/REVIEW.md#df-021-f010--the-cms-share-form-cannot-add-a-member-for-an-operator), DF-021-E013). DF-005 re-ran the subscription-services search: no CMS page, component or route calls the administrator subscription-services API, so suspending a service or reviewing offers needs direct API calls (DF-005-E018; no separate DF-005 finding). DF-003 adds the subscription refund cases and the payment-deadline extension: both are administrator API actions with no CMS client, so a refund owed after a cancellation cannot be tracked from a tool (DF-003-E010, DF-003-E021; no separate DF-003 finding). Sprint 9 additions, recorded from the flow reviews' notes and not re-verified at consolidation: captain suspension, reactivation and vendor delivery settings (DF-010, DF-011); courier link state, SMS failures and uncollected parcels, while the CMS shows reservation access codes to operators (DF-014, DF-015); the gift administration, incident and configuration APIs (DF-020); and notification templates, which are seeded inactive with no editing page (DF-029). None of these has a CMS page. |
| Evidence IDs | SYS-E005, DF-028-E022, DF-027-E016, DF-009-E017, DF-015-E013, DF-016-E012, DF-021-E013, DF-005-E018, DF-003-E010, DF-003-E021 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The CMS snapshot (April 2026, baseline D08) predates or omits these administrative features; the CMS in use today is unverified. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | Customers wait for actions that operators cannot perform from a tool: activation after payment, refunds, captain approval. |
| Business impact | Routine work needs engineering access to the API or database (README section 29.2, High (c) and (d)). Per-flow consequences differ and are rated in each flow review. |
| Operational impact | Manual work, errors from direct data changes, and no audit trail of operator actions in a tool |
| Recommendation type | Implement |
| Recommended correction | Confirm with the CMS owner which of these pages exist in the CMS in use today; build the missing ones in the order of the flows' business priority, starting with payment confirmation and activation. |
| Alternatives | A minimal internal operations console over the existing administrative APIs before full CMS pages |
| Acceptance criteria | Each operator action named in the tickets can be done from an authenticated administrative tool with an audit record. |
| Retest requirements | Walk through each operator step on the non-production CMS. |
| Shared reference | None |
| Status | Draft |

### SYS-F005 · Start-up sign-out runs before Firebase is initialized

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flows | Every cold start without a session; observed while reviewing DF-025 and DF-024 |
| Affected flow, steps, screens and rules | Start-up, before DF-025 DS-202 or DF-024 DS-198 |
| Affected actor | Every signed-out user |
| Preconditions | Cold start without a session |
| Reproduction steps | Clear the app's data, start the app, read the log: an unhandled `[core/no-app]` exception from `AuthRepositoryImp.logout` appears about 100 ms before *Firebase ready*. Observed in session 1 (one of four launches) and session 2 (first launch). |
| Expected behaviour | Proposed (engineering practice): start-up work runs in a safe order and completes without unhandled exceptions. |
| Observed behaviour | Observed: one unhandled exception per affected start; no visible effect on the screen (RTB-E024, RTB-E027). |
| Source-derived behaviour | Implemented: when no user is signed in, the splash logic calls the sign-out use case without waiting ([`logoutUseCase` splash_bloc.dart:47-50](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/bloc/splash_bloc.dart#L47-L50)). Sign-out reads `FirebaseAuth.instance` ([`FirebaseAuth` auth_repository_imp.dart:300-301](../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/auth_repository_imp.dart#L300-L301)), while Firebase is initialized later, in a background task started after the first frame ([`addPostFrameCallback` main.dart:60-62](../local/source/mobile-codex-release-feedback-20261025/lib/main.dart#L60-L62), [`_initializeFirebase` startup_bootstrap.dart:60-75](../local/source/mobile-codex-release-feedback-20261025/lib/application/startup_bootstrap.dart#L60-L75)). The rest of the sign-out after line 301 is skipped on those starts. |
| Evidence IDs | RTB-E024, RTB-E027, SYS-E006 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Start-up ordering: sign-out depends on Firebase but is not sequenced after its initialization |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | High |
| Implementation effort (estimate) | Small |
| Customer impact | None visible for a signed-out user. |
| Business impact | Error noise in crash reporting; any later sign-out step added after line 301 would be skipped silently. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Skip the Firebase sign-out when Firebase is not initialized, or wait for the bootstrap before signing out. |
| Alternatives | Do not call sign-out at start-up when there is no stored session. |
| Acceptance criteria | No unhandled exception on any cold start. |
| Retest requirements | Ten cold starts after clearing app data with no unhandled exception in the log. |
| Shared reference | None |
| Status | Draft |

### SYS-F006 · A hard-coded administrator credential is accepted over HTTP Basic

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | Every flow whose operator actions use `/api/v1/admin/**` or `/api/admin/**`: orders and refunds (DF-001 to DF-009, DF-022), lockers, dispatch and dispensing (DF-014 to DF-021, DF-027), captains and drivers (DF-010 to DF-013, DF-018), notifications, support, and the SMS and e-mail settings that deliver codes. Reported first by the DF-031 review as an incidental observation. |
| Affected flow, steps, screens and rules | Server-side only: every administrative endpoint guarded solely by the role rule |
| Affected actor | Anyone who knows the credential, which is written in the source code |
| Preconditions | The deployed backend runs this security configuration (unverified), and the request reaches it |
| Reproduction steps | Not reproducible here: no backend is authorized, and no attempt was made against any live system. Static evidence only. |
| Expected behaviour | Proposed (security baseline; no handoff rule states it): administrative access is granted only to named administrator accounts through the application's own authentication, never through a credential embedded in code. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the only `UserDetailsService` bean is an in-memory user named `admin` with role ADMIN and a password given as a string literal in the code ([`InMemoryUserDetailsManager` SecurityConfig.kt:48-58](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L48-L58)); the value is not reproduced here. The HTTP Basic scheme is enabled on the API filter chain ([`httpBasic` SecurityConfig.kt:252-254](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L252-L254)), so this user can authenticate. The administrative paths require only the ADMIN role ([`hasRole` SecurityConfig.kt:228](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L228)). Half of the administrative controllers (20 of 40) reference no per-administrator permission check, for example the order, locker-management, dispense, operations and SMS and SMTP settings controllers (SYS-E008); a check made inside a service would not appear in that count. Endpoints that resolve the administrator from the database grant this user no permissions. Example confirmed in the DF-027 review: ADMIN-gated listings that take no user ID, such as the pending and approved locker purchase requests with customer names, contact details and addresses ([`listPending` LockerSubscriptionRequestController.kt:66-80](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestController.kt#L66-L80)), are readable with that credential, while the state-changing request endpoints resolve the reviewer as a token user and refuse it (DF-027-E019). |
| Evidence IDs | SYS-E007, SYS-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A development convenience (an in-memory administrator and HTTP Basic) left in the production security configuration. Whether deployment settings disable it was not checked, because configuration files may contain secrets. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | If the deployed backend accepts it, a holder of the credential can read and change customer, order and payment records, and reach locker and dispensing operations, through the administrative API. |
| Business impact | Severity rule (c) in README section 29.2: credentials that grant administrative access are exposed to anyone with the source, with no preventive control; rule (a) applies where locker or dispense endpoints are reachable. The credential cannot be considered secret once the source has been shared, including with this review. |
| Operational impact | Actions taken with this shared identity cannot be attributed to a person. |
| Recommendation type | Correct |
| Recommended correction | Remove the in-memory user and HTTP Basic from the API filter chain; rely on the existing token authentication for administrators; check the deployed environment's access logs for Basic-authenticated requests; treat the credential as disclosed. Fix this before the non-production backend for runtime testing is built from this code. |
| Alternatives | If a machine account is needed, give it a separate filter chain on a non-public path, a secret from the deployment's secret store and the narrowest role. |
| Acceptance criteria | No credential literal in the security configuration; a request with an HTTP Basic header to an administrative path is refused; every administrative controller enforces a per-administrator permission. |
| Retest requirements | On the approved non-production backend only: send an HTTP Basic request to an administrative path and confirm a 401. Never test against production. |
| Shared reference | None |
| Status | Draft |

### SYS-F007 · Changes to a vendor's payout account take effect for customers at once, with no verification, audit trail or notice

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flows | Vendor banking; DF-007, DF-008, DF-009, DF-020 (shop and gift orders paid by transfer); DF-001, DF-002, DF-003, DF-004, DF-005 (subscription services): 9 flows and the area |
| Affected flow, steps, screens and rules | Vendor banking · DR-211, DR-213, DR-214 · UI-048, UI-268; customer payment screens UI-013 and UI-056 (context) · CF-025, Q-017 |
| Affected actor | Customers paying by transfer; vendors; operations and support |
| Preconditions | A signed-in vendor account for a store or service, or anyone who controls one. Customers with accepted bank-transfer orders, or subscriptions awaiting payment. |
| Reproduction steps | Not reproducible at runtime: the forms need sign-in, a vendor account and an approved non-production backend (RTB-E014 is the access boundary only). |
| Expected behaviour | *Designed*: the board leaves account verification and the saved account status to a product decision (CF-025, DR-211, DR-214); no design states that changes take effect unverified. *Proposed* (a payments-control baseline): every change to the account customers pay into is recorded with who, when and the previous value; the vendor is told of each change through a channel outside the app session; the destination shown is kept with each payment proof; and, if the business decides, a new account stays pending verification while the previous verified account remains in use. The same IBAN on unrelated vendors raises an operator alert. |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: the delivery service overwrites the store's single active row in place and sets only `updatedAt` ([`updatePaymentDetails` VendorDeliveryService.kt:113-176](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L113-L176)). Service setup overwrites the bank columns whenever a bank block is sent ([`normalizedBankDetails` VendorServiceSetupService.kt:160-179](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L160-L179)). Neither table has history, an editor column or a verification status ([`provider_payment_details` V96__delivery_flow_enhancement.sql:26-40](../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L26-L40), [`vendor_services` V80__subscription_services_vendor_setup.sql:6-23](../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L6-L23)); the company's own table does record its editor ([`platform_payment_details` V158__locker_request_payment.sql:55-66](../local/source/3lababee-new/src/main/resources/db/migration/V158__locker_request_payment.sql#L55-L66)). Customer pages read the current values on request ([`paymentInstructions` OrderPaymentGateService.kt:56-89](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L56-L89), [`bankDetailsIfPayable` SubscriptionServiceMappers.kt:591-599](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L591-L599)). The proof keeps no copy of the destination ([`OrderPaymentProof` DeliveryFlowEntities.kt:147-181](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L147-L181)), and the vendor confirms the proof ([`confirm` OrderPaymentGateService.kt:165-175](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L165-L175)). The administrative API reads but cannot edit or verify ([`update` VendorDeliveryConfigAdminService.kt:61-75](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt#L61-L75)). Searches found no audit, history, notice, verification or duplicate-IBAN check, and no CMS page (SYS-E021, SYS-E022). |
| Evidence IDs | SYS-E015, SYS-E016, SYS-E017, SYS-E018, SYS-E020, SYS-E021, SYS-E022 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The payout account was modelled as ordinary vendor profile data; no account-change control was designed (CF-025 is open). |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | A customer may transfer to an account the vendor no longer uses, or one the vendor did not set. The customer holds a valid proof, but the vendor may not receive the money. Recovering a misdirected bank transfer depends on the banks and is not assured. |
| Business impact | Trust and dispute exposure. The platform cannot evidence the destination it displayed. Rating basis: Severity High: README 29.2 High (b). This is a confirmed money defect: one account change redirects customer transfers at once and leaves no record of the destination shown. The only preventive control is the vendor sign-in, so the defect needs an authenticated actor acting within the vendor account. If that account is taken over, nothing stops the redirection before money moves, and the platform cannot show which account a customer was told to pay. It is not Critical because it requires control of an authenticated vendor account. Business priority P1: history, change notice and the proof copy should exist before the bank-transfer flows are approved. Implementation effort Large: for the verification workflow and CMS page. History, notice and proof copy alone: Medium. |
| Operational impact | Support cannot answer "which account was I told to pay" or "who changed it", and has no tool to freeze or correct a destination (SYS-F004). |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide CF-025. Whatever the decision: keep an append-only history of payout-account changes (who, when, old and new values, masked in views); notify the vendor of every change; store with each payment proof the destination shown to the customer. If verification is chosen, add a status of pending, verified or rejected, set by operations, and show customers only the last verified account. |
| Alternatives | Re-authentication before a change, without operator verification; a waiting period before a new account is shown to customers; an operator alert for duplicate IBANs. |
| Acceptance criteria | Every change creates a history record. The vendor receives a notice of each change. Every proof records the destination shown. If verification is adopted, an unverified account is never shown to customers. |
| Retest requirements | On a non-production backend with test vendor and customer accounts: change the details while an order is open, then check the history, the notice, the proof copy and the customer page. |
| Shared reference | SYS-F001 and SYS-F002 (transport exposure of the same data, not counted again); SYS-F004 (no CMS page) |
| Status | Draft |

### SYS-F008 · Bank details are collected in two unsynchronised places with different field sets

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flows | Vendor banking; DF-004, DF-005 (setup); DF-001, DF-002, DF-003 (subscription payment); DF-007, DF-008, DF-009, DF-020 (order payment) |
| Affected flow, steps, screens and rules | Vendor banking · DR-150, DR-211 · UI-048, UI-265 · Q-017 |
| Affected actor | Vendors; customers |
| Preconditions | A vendor who sells both shop orders and subscription services, or more than one service type |
| Reproduction steps | Not reproducible at runtime: sign-in and a vendor account are required (RTB-E014 is the access boundary only). |
| Expected behaviour | *Designed*: one bank board (UI-048) with one field set; DR-150 expects the setup help to lead to the bank form. *Proposed*: one payout profile per store, used by every payment surface. |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: the delivery form (bank, holder, IBAN, CliQ) writes `provider_payment_details` ([`updatePaymentDetails` VendorDeliveryService.kt:113-176](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L113-L176)). The service setup (bank, holder, IBAN, account number, note) writes the bank columns of each `vendor_services` row ([`BankDetailsDto` vendor_service_setup_bloc.dart:355-363](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L355-L363), [`normalizedBankDetails` VendorServiceSetupService.kt:538-556](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L538-L556)). Neither reads the other. The shared rules object says two forms collect one destination ([`IBAN_SHAPE` BankAccountRules.kt:3-42](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L3-L42)). Each service type of the same vendor keeps its own copy ([`vendor_services` V80__subscription_services_vendor_setup.sql:6-23](../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L6-L23)). |
| Evidence IDs | SYS-E011, SYS-E012, SYS-E015, SYS-E016, SYS-E017 |
| Evidence status | Verified |
| Implementation assessment | Partial Match |
| Root cause | The delivery payment gate and the subscription setup each added their own bank capture; only the validation rules were shared later. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | A customer may be shown an account the vendor no longer uses. |
| Business impact | Different surfaces offer different destinations: CliQ only for orders; account number and note only for subscriptions. Rating basis: Severity High: raised from the draft's Medium under decision D02, because a stale copy can show customers an account the vendor no longer uses, so a transfer can go to the wrong destination (a money-path defect, README 29.2 High (b)). The vendor chose every copy, which is why it is not Critical. Implementation effort Large: data model and migration. |
| Operational impact | Support must check up to three records; the administrative views read different tables. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Answer Q-017 with one field set. Store one payout profile per store. Have service setup reference it, or prefill from it and ask for confirmation, instead of keeping its own copy. |
| Alternatives | Keep separate records, but prefill each from the other and warn the vendor when they differ. |
| Acceptance criteria | Changing the payout profile updates what customers see on both the order and the subscription payment pages. |
| Retest requirements | On a non-production backend: change the profile once, then check both customer pages. |
| Shared reference | None |
| Status | Draft |

### SYS-F009 · Bank field rules differ from the bank board

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flows | Vendor banking; DF-004, DF-005 (service form); DF-009 (delivery form at acceptance) |
| Affected flow, steps, screens and rules | Vendor banking · DR-146, DR-147, DR-148, DR-149 · UI-265 · Q-017 |
| Affected actor | Vendors |
| Preconditions | The vendor enters bank details in either form |
| Reproduction steps | Not reproducible at runtime: sign-in and a vendor account are required. |
| Expected behaviour | *Designed* (approval pending): holder in letters and spaces, a full name, at least 3 characters (DR-146); IBAN in a country-specific format and length (DR-147); account number with per-bank lengths (DR-148); note of at most 250 characters (DR-149). |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: holder of 2 to 160 characters of any kind in the service form ([`MAX_PAYMENT_NOTE_LENGTH` VendorServiceSetupService.kt:76-83](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L76-L83)). In the delivery form the holder is required only with an IBAN, with no length or character rule ([`updatePaymentDetails` VendorDeliveryService.kt:113-176](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L113-L176), [`ProviderPaymentDetailsDto` DeliveryFlowDtos.kt:86-92](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/DeliveryFlowDtos.kt#L86-L92)), against a 120-character column ([`provider_payment_details` V96__delivery_flow_enhancement.sql:26-40](../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L26-L40)). IBAN: generic ISO shape and MOD-97 for any country ([`IBAN_SHAPE` BankAccountRules.kt:3-42](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L3-L42)). Account number: 4 to 34 digits for every bank ([`ACCOUNT_NUMBER_LENGTH_RANGE` BankAccountRules.kt:27-52](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L27-L52)). Note: at most 500 characters. The build 19 strings carry the 500-character and 4-to-34-digit messages (SYS-E023). A delivery holder name longer than 120 characters passes the app and the service; the column cannot hold it, so the save is expected to fail with a generic error (runtime outcome not observed). |
| Evidence IDs | SYS-E011, SYS-E012, SYS-E014, SYS-E015, SYS-E016, SYS-E017, SYS-E023 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The rules were set from column sizes and the generic ISO standard in tickets 003-RA-16.8 and 20/8-FA-004, not from the board; the board's rules are still pending approval. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A customer may see a holder name that the receiving bank will not match. |
| Business impact | A bank may return transfers with a wrong holder name; how often is unknown. Rating basis: Severity Medium: both forms still require a checksum-valid IBAN and a non-empty holder name, so these rules do not misdirect money. The effects are low-quality holder names, a longer note than designed, and a save failure in an edge case. |
| Operational impact | Low |
| Recommendation type | Correct |
| Recommended correction | Once Q-017 fixes the rules, define them once in `BankAccountRules` and mirror them in both forms. Add a 120-character maximum for the delivery holder, or widen the column. |
| Alternatives | Keep the current rules and update the board instead. |
| Acceptance criteria | Both forms and both services enforce the same approved rules; an over-long value gives a field error, not a server error. |
| Retest requirements | Boundary values for each field on both forms, on a non-production backend. |
| Shared reference | None |
| Status | Draft |

### SYS-F010 · The bank list is a single-country code constant and the stored value is the bank's name, not its ID

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flows | Vendor banking; DF-004, DF-005, DF-009 (the forms that use the list) |
| Affected flow, steps, screens and rules | Vendor banking · DR-210 · UI-264 · Q-017, CF-025 |
| Affected actor | Vendors; operations |
| Preconditions | None |
| Reproduction steps | Not reproducible at runtime: static finding. |
| Expected behaviour | *Designed*: store the bank ID and refresh the list when the country changes (DR-210). |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: each bank has a platform code, but `bank_name` stores the English name, chosen so existing readers need no change; adding a bank is a deployment ([`JordanBanks` JordanBanks.kt:3-27](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L3-L27), [`ALL` JordanBanks.kt:36-61](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L36-L61)). The endpoint takes no country ([`listBanks` BankDirectoryController.kt:22-45](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/api/BankDirectoryController.kt#L22-L45)). A renamed or removed bank leaves stored names that match nothing, and the form clears them ([`_reconcileStoredValue` bank_name_field.dart:104-123](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L104-L123)). |
| Evidence IDs | SYS-E013, SYS-E014, SYS-E017 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A deliberate choice to keep existing readers of `bank_name` unchanged (code comment in JordanBanks.kt) |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | None today |
| Business impact | Adding a bank, or a second country, needs an engineering release. Rating basis: Severity Low: the flows complete; the effect is maintainability and a future data migration. |
| Operational impact | Operations cannot maintain the list. |
| Recommendation type | Correct |
| Recommended correction | Store the bank code and derive the display name from it. Move the list to an administered table if operations are to maintain it (CF-025). |
| Alternatives | Keep the constant if the business confirms Jordan only and rare list changes. |
| Acceptance criteria | Stored values are codes; renaming a bank leaves no unmatched records. |
| Retest requirements | Rename a bank in a non-production list, then check vendor forms and customer pages. |
| Shared reference | None |
| Status | Draft |

### SYS-F011 · Saved-account confirmation and masking of banking identifiers are not implemented consistently

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flows | Vendor banking; DF-001, DF-002, DF-003 (administrative subscription detail) |
| Affected flow, steps, screens and rules | Vendor banking · DR-214 · UI-268 · Q-017, CF-025 (saved status) |
| Affected actor | Vendors; administrators |
| Preconditions | A vendor saves details; an administrator opens vendor or subscription details |
| Reproduction steps | Not reproducible at runtime: sign-in and a vendor or admin account are required. |
| Expected behaviour | *Designed*: a success state shows the saved account with masked identifiers (DR-214, UI-268). *Implemented (declared in the code)*: "Bank identifiers are never shown in full in the admin console" (VendorDeliveryConfigAdminService.kt:123). |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: a short message and the screen closes; there is no summary ([`_save` vendor_payment_details_screen.dart:126-165](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L126-L165)). The administrative delivery API masks the IBAN but returns holder and CliQ in full ([`ibanMasked` VendorDeliveryConfigAdminService.kt:96-100](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt#L96-L100)). The administrative subscription API returns the full IBAN or account number ([`bankDetailsSummary` SubscriptionAdminQueryService.kt:585-592](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminQueryService.kt#L585-L592)). |
| Evidence IDs | SYS-E011, SYS-E020, SYS-E021 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The success state was replaced by a short message, and the masking rule was applied in one administrative service only. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | None |
| Business impact | The vendor gets no explicit confirmation of the account customers will see. Rating basis: Severity Low: the vendor sees only their own data, and administrators are an authorised role; no data reaches an unauthorised party in source. |
| Operational impact | Administrative handling of bank identifiers is inconsistent. |
| Recommendation type | Implement |
| Recommended correction | After a save, show a summary with bank, holder, and the last four characters of the IBAN and CliQ. Apply one masking helper to every administrative response. |
| Alternatives | Keep the short message, but include the masked IBAN in it. |
| Acceptance criteria | The success summary shows masked identifiers. No administrative endpoint returns a full IBAN unless a logged, reasoned reveal is designed. |
| Retest requirements | Save on the non-production backend; inspect the admin responses with a test admin. |
| Shared reference | None |
| Status | Draft |

Addition to SYS-F004 (no new finding): for Vendor banking, the backend also has no administrative endpoint to edit or verify vendor bank details. The admin vendor-settings update changes delivery settings only (`VendorDeliveryConfigAdminService.kt:61-75`). SYS-E022 re-ran the CMS search with 16 terms and found no match. Cite SYS-E022 next to SYS-E005. Note that a comment in `JordanBanks.kt:3-27` refers to "the CMS vendor settings table", which suggests the CMS in use today may differ from the snapshot. That supports the existing "CMS in use today is unverified" caveat.

Candidate shared finding, not numbered and not cited in the draft. Primary to decide. Title: "The mobile HTTP logger is configured to log request and response headers and bodies in every build." Category: Unverified Behaviour. Evidence: `lib/application/di/network_module.dart:23-35` (mobile) sets requestHeader, requestBody, responseHeader and responseBody to true and `canShowLog` to true, with no build-mode condition. The build 19 library contains the logger package (SYS-E023). If it prints in release builds, the device log would hold bearer tokens and personal data, including bank details, for every flow. Whether `flutter_pretty_dio_logger` 3.0.0 prints in release cannot be confirmed: its source is not in the workspace. Verification: read the package source, or capture logcat on the dedicated emulator during an unauthenticated request. Affects all flows, so it is a shared root cause; severity depends on that verification.

### SYS-F012 · Non-admin endpoints accept any authenticated caller, including anonymous guests and unverified accounts

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | Every flow that calls endpoints outside `/api/v1/admin/**` and `/api/admin/**`. Administrative operations placed on those paths map to DF-028 (store approval, creation, rating, status and deletion; document types) and DF-026 (store search with inactive and pending stores); the others (push sending, inventory maintenance, order statistics and search, Connect operations controls) are not mapped to a flow |
| Affected flow, steps, screens and rules | Per flow; the endpoint census is in SYS-E024 |
| Affected actor | Customers, vendors, captains and operations; any holder of a guest token |
| Preconditions | A guest token, which `POST /api/auth/guest` issues without credentials, or an unverified account's limited token |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static reading only |
| Expected behaviour | *Proposed (security baseline)*: administrative operations require the ADMIN role wherever they are routed; guest and unverified principals reach only an explicit allow-list of public endpoints. *Implemented (declared in the code)*: the comment on the locker request review endpoints states that endpoints outside `/api/v1/admin/**` need their own role gates, and those carry `@PreAuthorize` (DF-027-E019) |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: the only rules are ADMIN for the two admin prefixes and `authenticated()` for everything else ([`anyRequest` SecurityConfig.kt:228-231](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L228-L231)). A guest token passes the session check and receives `ROLE_GUEST`, which no rule excludes; an unverified account's LIMITED_ACCESS token is also exempt from the session check and is given the account's database role, USER, so the UNVERIFIED_USER role never applies ([`isGuest` JwtAuthenticationFilter.kt:59-74](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/JwtAuthenticationFilter.kt#L59-L74), [`generateLimitedToken` AuthServices.kt:1144-1152](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L1144-L1152)). 29 administrative handlers on non-admin paths carry no role check, for example store approval ([`approveProvider` ProviderController.kt:83-110](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L83-L110), DF-028-F001) and push sending to any user with caller-chosen text and route ([`center-notifications` FcmNotificationController.kt:25-79](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/firebase/FcmNotificationController.kt#L25-L79)). `/actuator/**` is permit-all at the HTTP layer ([`permitAll` SecurityConfig.kt:147-156](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L147-L156)); what it exposes depends on configuration that was not read (unverified). Census: SYS-E024; primary verification: SYS-E025. The driver list `GET /api/v1/qr-orders/delivery-men` returns every active driver's name and phone number to any registered account (instance [DF-014-F005](DF-014/REVIEW.md#df-014-f005--any-registered-account-can-list-every-active-drivers-name-and-phone-number)). The dispatch recipient and courier lookups accept a user ID, e-mail address or exact name as well as a phone number, and return the account's user ID, name, phone number and locker locations to any signed-in account, including an unverified one (instance [DF-015-F001](DF-015/REVIEW.md#df-015-f001--the-recipient-and-courier-lookups-return-another-accounts-name-phone-number-user-id-and-locker-locations-for-any-identifier)). The gift recipient resolve endpoint resolves the same identifiers for any authenticated caller, including a guest, and returns the user ID and name, also for deactivated accounts (instance [DF-020-F001](DF-020/REVIEW.md#df-020-f001--the-recipient-lookup-returns-any-accounts-user-id-and-name-to-any-token-holder-including-deactivated-accounts)). |
| Evidence IDs | SYS-E024, SYS-E025, DF-028-E006, DF-028-E007, DF-028-E008, DF-014-E016, DF-015-E002, DF-020-E005 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Authorization defaults to "any authenticated principal" outside two path prefixes, and the guest and limited token types are treated as authenticated users. The CMS calls several administrative operations on non-admin paths, so they were never moved under the admin prefix. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Anyone, without an account, can approve or delete stores, change ratings and send convincing push notifications to any user with a chosen destination screen. |
| Business impact | Loss of control over who sells on the platform and what users are told; personal data reaches parties with no account (README 29.2 Critical). Rating basis: Critical because a guest token needs no account and the reachable operations include store approval, deletion and arbitrary push messages. |
| Operational impact | Unauthorised changes cannot be told apart from operator actions: the approval records "System" as reviewer |
| Recommendation type | Correct |
| Recommended correction | Move administrative operations under `/api/v1/admin/**` or annotate them with `@PreAuthorize("hasRole('ADMIN')")`; refuse GUEST and LIMITED_ACCESS principals by default, with an explicit allow-list for guest browsing and the verification endpoints; restrict actuator to health probes |
| Alternatives | A deny-by-default method-security rule with explicit grants per controller |
| Acceptance criteria | A guest or unverified token receives 401 or 403 on every endpoint outside the allow-list; every class A operation in SYS-E024 returns 403 for a non-admin user |
| Retest requirements | On the non-production backend: replay each class A endpoint with a guest token, an unverified token, a customer token and an administrator token |
| Shared reference | None |
| Status | Draft |

### SYS-F013 · Object-level authorization trusts the identity the client sends

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | DF-007, DF-008 and DF-020 (checkout from another user's cart; order lists and cancellation by order number), DF-009 (vendor order dashboard), DF-014 and DF-015 (locker access lookups; the dispatch recipient account), DF-021 (subscription upgrade and cancel; the usage endpoint returns an empty list, because its table is not written), DF-022 (the customer order list by path user ID), DF-028 (product attributes, store details), and the order, tracking and reservation endpoints used across the order and locker flows |
| Affected flow, steps, screens and rules | Per flow; the endpoint census is in SYS-E024 |
| Affected actor | Customers, vendors, captains and drivers whose records are named by ID |
| Preconditions | Any token for most endpoints; a registered account where the handler needs a numeric user. An order number or record ID |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static reading only |
| Expected behaviour | *Proposed (security baseline)*: the server takes the acting user from the authenticated principal and checks that the record belongs to that user, store or driver. *Implemented (declared in the code)*: `@CurrentUserId`, `ProductMutationAuthorizer` and the order workflow's vendor check already do this where they are used |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: 81 handlers take `userId`, `vendorId`, `deliveryPersonId`, `driverId` or `customerId` from the request, or skip the owner check (SYS-E024). Verified examples: the order read returns the full order, including the delivery PIN, address and package code, with no viewer check ([`getOrder` OrderController.kt:222-246](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L222-L246), [`deliveryPin` OrdersEntity.kt:466-471](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L466-L471)); checkout takes the user from a query parameter, so an order can be placed from another user's cart in that user's name ([`smartCheckout` EnhancedCheckoutController.kt:105-128](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/EnhancedCheckoutController.kt#L105-L128), [`smartCheckoutWithReservation` CheckoutService.kt:101-120](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L101-L120)); subscription cancel ignores the injected caller and cancels any subscription by ID, revoking its active shares (pending invitations stay; the reservation cancellation reads a usage table that no live path writes, so no reservation is cancelled) ([`cancelSubscription` EnhancedLockerSubscriptionController.kt:153-166](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/EnhancedLockerSubscriptionController.kt#L153-L166)) and plan upgrade does the same without payment, returning the member names (instance [DF-021-F003](DF-021/REVIEW.md#df-021-f003--subscription-cancel-and-upgrade-accept-any-registered-account-so-a-stranger-can-end-access-for-the-holder-and-every-member-or-change-the-plan-without-payment)); the product attribute write has no ownership check ([`replaceProductAttributes` ProductAttributeValueController.kt:33-41](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/attributes/api/ProductAttributeValueController.kt#L33-L41), DF-028-F004). Primary verification: SYS-E025. Flow instances recorded with their own impact (not counted again here): [DF-007-F001](DF-007/REVIEW.md#df-007-f001--checkout-checkout-preview-and-locker-matching-act-for-the-user-named-in-the-request) (checkout, preview and locker matching for a named user, returning that user's e-mail and profile coordinates); [DF-007-F002](DF-007/REVIEW.md#df-007-f002--the-locker-access-code-issued-at-checkout-reaches-other-parties-through-the-order-list-and-the-logs-and-is-generated-with-a-non-cryptographic-random-number) (the order lists by user return the locker access code and the courier's phone, and the older courier door-open endpoint takes the courier ID from the request; DF-007-E021); [DF-007-F003](DF-007/REVIEW.md#df-007-f003--any-token-holder-can-cancel-any-order-by-its-number-including-a-paid-one-which-releases-the-locker-hold) (order cancellation by order number with no owner check; order numbers are sequential; DF-007-E022). The address checkout review adds that the three order lists by user also return the delivery PIN, the address and the driver note (DF-008-E015). The customer order list `GET /api/v1/users/{userId}/orders` (and its `/active` and `/by-statuses` variants) takes the user from the path with no caller check and returns delivery addresses and recipient phone numbers (instance [DF-022-F006](DF-022/REVIEW.md#df-022-f006--any-signed-in-or-guest-caller-can-read-another-customers-order-list-with-delivery-addresses-and-recipient-phone-numbers); a different endpoint from the query-parameter list in DF-007-F002). Locker reservation routes act on any reservation: `DELETE /api/v1/lockers/reservations/{id}` takes no identity at all, and the cancel and extend routes take `userId` from the query; the receive-booking reserve books any door the caller names (instances [DF-014-F001](DF-014/REVIEW.md#df-014-f001--the-reserve-endpoint-books-any-door-the-caller-names-including-doors-at-other-locations-and-doors-dedicated-to-other-subscribers) and [DF-014-F002](DF-014/REVIEW.md#df-014-f002--any-signed-in-caller-can-cancel-a-receive-booking-before-or-after-the-parcel-is-deposited); the same routes act on checkout, dispatch and gift holds). Dispatch locker delivery takes the recipient's account ID from the app and does not derive it from the looked-up phone number (instance [DF-015-F003](DF-015/REVIEW.md#df-015-f003--locker-delivery-trusts-the-recipient-account-id-sent-by-the-app)). Sprint 9 addition, verified at consolidation: dispatch orders copy the sender reservation's access code into the order ([`lockerAccessCode` UserDispatchService.kt:196-206](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/dispatch/UserDispatchService.kt#L196-L206); the vendor twin at `VendorDispatchService.kt`, line 181), and the order response built by `toResponse` carries it ([`toResponse` OrdersEntity.kt:354-381](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L354-L381)); which reads return that response was not traced. Sprint 9 additions, recorded from the flow reviews' notes and not re-verified at consolidation: the order DTOs carry delivery-person and actor IDs that path-ID endpoints accept, and the legacy administrator status tools take the administrator ID from the request (DF-022 review; DF-022-F002 keeps the DF-022 impact). |
| Evidence IDs | SYS-E024, SYS-E025, DF-028-E018, DF-028-E019, DF-007-E021, DF-007-E022, DF-008-E015, DF-022-E001, DF-022-E005, DF-014-E007, DF-014-E014, DF-015-E007, DF-021-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Inconsistent adoption of the existing identity-binding helpers: older and secondary controllers still read identity from the request. Combined with SYS-F012, most of these endpoints need no account. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Large |
| Customer impact | Another party can read a customer's address and delivery PIN, place orders from the customer's cart, and cancel the customer's locker subscription, which removes access for the customer and everyone sharing it. |
| Business impact | Personal-data, money-path and physical-access exposure across the order and locker domains (decision D02). Rating basis: Critical because the order read, which discloses the delivery PIN and address, needs only a guest token and an order number, and subscription cancellation denies physical locker access. |
| Operational impact | Disputes that the platform cannot attribute: the server records the identity the client claimed |
| Recommendation type | Correct |
| Recommended correction | Derive the acting user from the principal (`@CurrentUserId` or equivalent) on every handler; check ownership in the service layer for every record read or changed by ID; withhold the delivery PIN from every response except to the party that must present it |
| Alternatives | An ownership-aware repository layer that filters by the principal |
| Acceptance criteria | Every class B endpoint in SYS-E024 returns 403 or 404 for a principal that does not own the record; no response carries another party's PIN, address or access code |
| Retest requirements | On the non-production backend, with two fictional customers, two fictional vendors and a guest: cross-access attempts on each class B endpoint |
| Shared reference | None |
| Status | Draft |

### SYS-F014 · Uploaded documents and payment receipts are publicly served, and the generic upload accepts any caller and directory

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | DF-001, DF-002, DF-004, DF-005, DF-007, DF-008, DF-011, DF-012, DF-015, DF-020, DF-027 and DF-028 (flows that upload documents, receipts, proofs or photos) |
| Affected flow, steps, screens and rules | Upload and proof steps in each flow |
| Affected actor | Customers and vendors whose documents and receipts are stored; any token holder for the upload |
| Preconditions | A file URL, or a token for the upload |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static reading only |
| Expected behaviour | *Proposed (security baseline)*: identity documents and payment receipts are served only to authorised viewers; uploads are bound to a user and a purpose, with content-type checks. *Implemented (declared in the code)*: captain proofs are already denied under `/uploads/captain-proofs/**` |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: `/uploads/**` is permit-all except captain proofs ([`/uploads/**` SecurityConfig.kt:201-207](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L201-L207)). The generic upload accepts any authenticated principal, guests included, and a caller-chosen directory; only `..` and a leading slash are refused ([`sanitizeRelativeDirectory` FileUploadController.kt:81-88](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/FileUploadController.kt#L81-L88)). The content-type check is commented out ([`validateImage` ImageStorageService.kt:324-351](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L324-L351)). Shop registration documents and payment receipts are uploaded to the public `docs` directory under random names (DF-028-F002), and store document URLs are returned to any token holder (SYS-F013). Sprint 9 additions: the subscription receipt endpoint accepts any non-blank URL as the proof (DF-001-F007, verified in DF-001 and cited by DF-002, DF-003 and DF-006), as the order receipt does (DF-008-F002). Sprint 9 additions, recorded from the flow reviews' notes and not re-verified at consolidation: captain documents are stored under a public folder and every upload logs its full public URL (DF-011 review); dispatch deposit photos use the generic public upload (DF-015 review); service package photos go to the public documents folder with any URL accepted (DF-004 review). |
| Evidence IDs | SYS-E024, SYS-E025, DF-028-E010, DF-001-E016 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | One public file area serves every upload purpose, with no per-purpose access rules. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Identity documents and bank-transfer receipts can be fetched without a token by anyone who obtains the URL. |
| Business impact | Personal and financial data exposure (decision D02); the endpoint can also be used as anonymous file hosting. Rating basis: High rather than Critical because file names are random UUIDs, so exposure needs a disclosed URL; the store-details response discloses those URLs (SYS-F013). |
| Operational impact | No record of who viewed a document or receipt |
| Recommendation type | Correct |
| Recommended correction | Serve documents and receipts through authorised download endpoints, keeping public serving for catalogue images only; bind uploads to the caller and a fixed directory per purpose; restore content-type and content checks |
| Alternatives | Short-lived signed URLs for private files |
| Acceptance criteria | A document or receipt URL returns 401 or 403 without an authorised token; uploads to arbitrary directories are refused |
| Retest requirements | On the non-production backend: fetch a fictional receipt and document with and without tokens; attempt uploads to other directories |
| Shared reference | None |
| Status | Draft |

### SYS-F015 · State transitions on orders and locker requests are not serialised

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flows | DF-009 (vendor acceptance and payment review against the expiry jobs), DF-012 (captain transitions against cancellation, replacement and the shared matcher), DF-018 (captain steps against a captain change), DF-027 (locker request lifecycle against payment actions) |
| Affected flow, steps, screens and rules | Per flow: [DF-009-F003](DF-009/REVIEW.md#df-009-f003--vendor-and-payment-transitions-are-not-serialised-with-the-expiry-jobs-or-with-each-other), [DF-012-F009](DF-012/REVIEW.md#df-012-f009--captain-status-changes-are-not-serialized-with-vendor-customer-administrator-and-matcher-changes), [DF-018-F002](DF-018/REVIEW.md#df-018-f002--captain-actions-are-not-serialized-with-a-captain-change-so-a-step-that-lands-during-a-swap-can-overwrite-it), [DF-027-F004](DF-027/REVIEW.md#df-027-f004--lifecycle-transitions-are-not-serialized-and-submission-has-no-idempotency-key) |
| Affected actor | Customers, vendors, captains and operations acting on the same order or request |
| Preconditions | Two actions on one order or locker request at nearly the same time, or an action racing a scheduled job |
| Reproduction steps | Not reproducible here: race conditions need an approved non-production backend and a concurrency test. Static reading only |
| Expected behaviour | *Proposed (platform practice)*: one committed outcome per transition; every writer re-reads the status under a row lock or an optimistic version and refuses a stale write. *Implemented (declared in the code)*: the order repository's locking read exists to "serialize administrative and captain assignment changes on an order" ([`findByOrderIdForUpdate` OrdersRepo.kt:190-196](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/repository/OrdersRepo.kt#L190-L196)), and the locker request repository's to stop "an upload and a review" interleaving ([`findByIdForUpdate` LockerSubscriptionRequestRepository.kt:14-17](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/subscriptionrequest/LockerSubscriptionRequestRepository.kt#L14-L17)) |
| Observed behaviour | Not observed |
| Source-derived behaviour | *Implemented*: the locking reads are used by some writers only: assignment changes, administrator actions, scheduled jobs and locker payment actions. Other writers load the record with a plain read and save the whole row: vendor acceptance and payment review (DF-009-F003), the captain transitions, the cancel paths and the shared matcher (DF-012-F009), the captain steps that race a captain change (DF-018-F002), and the locker request approve, reject, withdraw, activate and fulfilment actions (DF-027-F004). The order entity has no JPA version: its sequence column is documented as "Not a JPA `@Version`" ([`statusVersion` OrdersEntity.kt:300-309](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L300-L309)). A plain `version` column exists on the order but is not annotated, and only the administrator actions read and bump it (DF-018-E008). The captain assignment and the locker request have no version either; the assignment's only locking read is used by the parcel-proof service alone (DF-018-E008). JPA versions are used elsewhere in the backend (product, product attribute, subscription-service, dispatch invitation and chat draft entities), so the pattern is available but not applied to these records (DF-012-E013, DF-027-E012). No unique index limits live captain assignments per order (DF-012-E013). Sprint 9 additions, recorded from the flow reviews' notes and not re-verified at consolidation: guest dispatch actions read the order without the row lock that registered courier actions take (DF-016 review); the member-limit count and the insert of a locker membership are not serialised (DF-021 review); a gift claim may race the auto-complete job (DF-020 review, not traced). |
| Evidence IDs | DF-009-E005, DF-012-E013, DF-018-E008, DF-027-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | No common locking discipline for state transitions: locking was added where a specific incident required it (assignment changes, locker payment actions) and not extended to the other writers of the same records. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Rare: contradictory statuses and notifications, a duplicate locker subscription, or a cancelled order whose payment is still under review. |
| Business impact | Rating basis: decision D02, because payment, fee and subscription records can end inconsistent; the narrow race windows keep it below Critical. Each flow instance keeps its own finding and rating for its flow-specific impact; this record counts the root cause once. |
| Operational impact | Each occurrence needs data repair by engineering, and the history may not show which action won |
| Recommendation type | Correct |
| Recommended correction | Adopt one rule for every writer of an order, a captain assignment and a locker request: either the locking read with a status re-check under the lock, or a JPA version with a conflict response and retry. Add a partial unique index for live assignments per order |
| Alternatives | Optimistic versions only, with a conflict message to the slower actor |
| Acceptance criteria | For each pair of concurrent actions listed in the three flow findings, the test produces one consistent outcome; the database refuses a second live assignment |
| Retest requirements | Non-production backend: a two-client concurrency test per pair of actions in DF-009, DF-012, DF-018 and DF-027 |
| Shared reference | None |
| Status | Draft |

### SYS-F016 · Account lookups resolve any account by phone, user ID, e-mail or exact name and return its identity

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | DF-015 (dispatch recipient and courier lookups), DF-016 (courier lookup, same resolver), DF-017 (routing lookup, the DF-015 endpoint), DF-020 (gift recipient lookup and resolve) |
| Affected flow, steps, screens and rules | Per flow: [DF-015-F001](DF-015/REVIEW.md#df-015-f001--the-recipient-and-courier-lookups-return-another-accounts-name-phone-number-user-id-and-locker-locations-for-any-identifier) (cited by DF-016 and DF-017), [DF-020-F001](DF-020/REVIEW.md#df-020-f001--the-recipient-lookup-returns-any-accounts-user-id-and-name-to-any-token-holder-including-deactivated-accounts). Related, not an instance: DF-024-F005 (the sign-in phone check reveals whether a number has an account; a different endpoint and root cause) |
| Affected actor | Every registered account, whose identity can be looked up; senders, couriers and gift buyers who use the lookups |
| Preconditions | Any token holder, including an unverified account or a guest where SYS-F012 applies |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Designed: a found recipient is shown as verified by name (DR-121); the gift lookup uses the 3lababee Style or the phone number (DR-184). Implemented (declared in the code): deactivated or deleted gift recipients are treated as not found. Proposed (security baseline): resolve the phone only, return only what the sender needs to confirm the person and the route, and limit the request rate |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the dispatch lookups and the gift lookups share one identifier resolver that also accepts a user ID, an e-mail address, an exact name or a QR payload. The dispatch lookups return the account's user ID, name, stored phone and locker locations (DF-015-F001); the gift resolve endpoint takes no caller identity and returns any account's user ID and name, including deactivated accounts (DF-020-F001). User IDs are sequential database values, and no rate limit applies in the dispatch package (DF-017 notes) |
| Evidence IDs | DF-015-E002, DF-015-E006, DF-020-E004, DF-020-E005, DF-020-E019 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The lookups reuse a broad resolver built for gift recipients and return the account record instead of a minimal confirmation; no endpoint limits the identifier type or the request rate. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Any account holder can collect other customers' names, phone numbers, user IDs and locker locations by enumerating IDs, e-mail addresses or names. |
| Business impact | Rating basis: personal data at scale (decision D02), and the dispatch instance returns phone numbers and locker locations, which is why DF-015-F001 is Critical. Each flow instance keeps its own finding and rating; this record counts the root cause once. |
| Operational impact | Support cannot see or stop enumeration; no rate limit or audit exists for lookups |
| Recommendation type | Correct |
| Recommended correction | Accept a phone number only; return a masked confirmation (first name and initial) and route eligibility, never the phone, ID or locker data; refuse deactivated and deleted accounts; require a verified account; add a per-account rate limit and an audit record |
| Alternatives | Keep the identifier types for internal use only, behind an administrator role |
| Acceptance criteria | For each lookup endpoint, an e-mail, name or ID is refused; a phone lookup returns only the masked confirmation; repeated lookups beyond the limit are refused |
| Retest requirements | Non-production backend with fictional accounts: each lookup endpoint with each identifier type, as a verified, an unverified and a guest caller |
| Shared reference | None |
| Status | Draft |

### SYS-F017 · Store status (active and approved) is enforced only by the shop catalogue and client navigation

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | DF-004 and DF-005 (subscription catalogue, setup and submission), DF-001 and DF-002 (customers of those offers), DF-010 (captain invitation SMS), DF-029 (AI Reels application); the vendor service endpoints used in DF-006 |
| Affected flow, steps, screens and rules | Per flow: [DF-004-F001](DF-004/REVIEW.md#df-004-f001--a-breakfast-package-stays-listed-and-bookable-after-its-store-is-deactivated-or-returned-to-review), [DF-005-F001](DF-005/REVIEW.md#df-005-f001--a-dry-clean-service-stays-listed-and-bookable-when-its-store-is-not-active-or-not-approved), [DF-010-F005](DF-010/REVIEW.md#df-010-f005--invitation-and-reminder-sms-have-no-abuse-controls-any-store-record-can-send-them-whatever-its-review-status-without-a-rate-limit) (eligibility part), [DF-029-F001](DF-029/REVIEW.md#df-029-f001--the-server-accepts-an-ai-reels-application-from-a-shop-that-is-not-active) |
| Affected actor | Customers; vendors whose store is under review, rejected or deactivated; operations |
| Preconditions | A store that is not active or not approved, and an owner with a valid session or a direct API call |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Implemented (declared in the code): "Providers (and their products) visible to shoppers: approved and active" (`ConsumerVisibleProviderSpec`), applied to shop products; the app opens vendor view only for an active shop. Proposed (engineering baseline): every vendor endpoint and every customer catalogue applies the same eligibility |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: only the shop module applies the consumer-visible rule. The subscription catalogue, package detail, validation and submission filter on package and service status only, and vendor setup checks ownership only (DF-004-F001, DF-005-F001). The AI Reels application and the captain invitation and reminder SMS accept any owned store record whatever its review status (DF-029-F001, DF-010-F005). Store selection ranks inactive and unapproved stores last but does not refuse them. No store deactivation path changes vendor services. On the vendor side, acceptance, receipt confirmation and daily operations also work for a deactivated or unapproved store, because the ownership query has no status filter (DF-006, NS-25) |
| Evidence IDs | DF-004-E010, DF-004-E013, DF-004-E015, DF-005-E007, DF-005-E011, DF-005-E019, DF-010-E017, DF-029-E007, DF-029-E012, DF-006-E018 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Store eligibility was implemented as a shop-catalogue filter and a client navigation gate; modules added later check ownership and their own status only. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Customers can find, request and be asked to pay for offers of a store the platform has deactivated or not approved. |
| Business impact | Rating basis: decision D02 (money), through the subscription instances (DF-004-F001, DF-005-F001); not Critical, because payment needs the store owner's acceptance, which the app normally blocks. The AI Reels and SMS instances are rated lower in their flows. |
| Operational impact | Operations must suspend each service or request one by one through APIs that have no CMS page (SYS-F004) |
| Recommendation type | Correct |
| Recommended correction | Define one store eligibility rule (active and approved) in a shared component; apply it to every vendor endpoint and every customer catalogue, detail, validation and submission path; refuse with one stable error code |
| Alternatives | Suspend a store's services and pending requests in the same transaction as a deactivation, and restore them on reactivation |
| Acceptance criteria | A store under review, rejected or deactivated cannot create, publish, invite or apply; its offers are not listed and cannot be requested; reactivation restores them |
| Retest requirements | Non-production backend: each listed endpoint for an active, an under-review and a deactivated store |
| Shared reference | None |
| Status | Draft |

### SYS-F018 · Custody steps are recorded without a successful door opening

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flows | DF-012 (captain locker delivery), DF-016 (courier pickup and delivery of a dispatch), DF-020 (gift relays on the dispatch courier service), DF-002 (vendor collection and return of dry-clean cycles), DF-001 (breakfast delivery through the same vendor status path), DF-006 (vendor cycle operations) |
| Affected flow, steps, screens and rules | Per flow: [DF-012-F006](DF-012/REVIEW.md#df-012-f006--a-locker-delivery-is-accepted-without-any-record-that-the-door-was-opened-and-a-request-without-the-door-statement-passes), [DF-016-F001](DF-016/REVIEW.md#df-016-f001--completing-a-leg-is-not-tied-to-a-door-opening-confirming-pickup-first-locks-the-courier-out-of-the-parcel-and-delivery-can-be-confirmed-without-opening-the-receivers-door), [DF-002-F003](DF-002/REVIEW.md#df-002-f003--the-vendor-can-record-collection-and-return-without-a-door-event-or-on-another-day) |
| Affected actor | Customers, couriers, captains and vendors; operations and support in disputes |
| Preconditions | A delivery, relay or subscription leg whose custody step is recorded by the actor |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Implemented (declared in the code): the door funnel records each leg's opening once per leg, and the subscription delivery service declares that a leg is completed through the door (`ServiceCycleDeliveryService`). Proposed (engineering baseline): a custody step is accepted only after a successful, recorded opening of the right door by the right actor in the leg's window |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the captain locker delivery is accepted without an opening record, and a request without the door statement passes (DF-012-F006). Courier pickup and delivery are stamps the courier declares; confirming pickup first locks the courier out of the sender's door, and delivery can be confirmed without opening the receiver's door (DF-016-F001). The vendor's cycle status endpoint records collection and return without a door event or on another day (DF-002-F003). Each path has its own code; none reads the opening record the funnel keeps |
| Evidence IDs | DF-012-E006, DF-012-E008, DF-016-E007, DF-016-E008, DF-016-E009, DF-016-E010, DF-002-E016 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Custody steps were built as declarations, before the door funnel existed, and were kept as fallbacks without reading the funnel's opening record. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A customer can be told goods were delivered or returned when no door was opened; garments and parcels can be held or lost with no record of who opened what. |
| Business impact | Rating basis: physical custody of customers' goods (decision D02); disputes cannot be settled from records. Each flow instance keeps its own finding and rating. |
| Operational impact | Support has no opening record to settle a dispute; corrections need engineering |
| Recommendation type | Correct |
| Recommended correction | Make each custody step consume the funnel's opening record for that leg (actor, door, window, result); refuse the step otherwise; keep any fallback behind an administrator action with a reason |
| Alternatives | Keep the declared steps but flag those without an opening record for operations review |
| Acceptance criteria | For each listed path, a custody step without a successful opening of the leg's door is refused, and an accepted step links to its opening record |
| Retest requirements | Non-production backend with a locker simulator: each path with and without a door opening |
| Shared reference | None |
| Status | Draft |

### SYS-F019 · Links opened while signed out are not resumed after sign-in

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flows | DF-026 (product links), DF-016 (courier invitation links), and any other link the app handles while signed out |
| Affected flow, steps, screens and rules | Per flow: [DF-026-F006](DF-026/REVIEW.md#df-026-f006--a-product-link-opened-while-signed-out-is-not-opened-after-sign-in), [DF-016-F003](DF-016/REVIEW.md#df-016-f003--an-invitation-link-opened-in-the-app-goes-to-sign-in-and-is-dropped-a-guest-invitation-never-appears-in-the-app) |
| Affected actor | Customers and couriers who open a link before signing in |
| Preconditions | The app is signed out when a link is opened |
| Reproduction steps | Observed in part: build 19 routes the invitation link to sign-in (RUNTIME.md, DF-016). The drop after sign-in is source-derived |
| Expected behaviour | Implemented (declared in the code): a pending link "is not lost" and is consumed once the app shell is on screen (DF-026-E009). Proposed (platform practice): after sign-in or registration, the app opens the linked destination |
| Observed behaviour | Observed in build 19: the invitation link opens sign-in (DF-016). Resumption after sign-in was not observed |
| Source-derived behaviour | Implemented: the link handler marks the shell ready whatever the sign-in state, and the sign-in path has no step that consumes a pending link, so the product link is dropped (DF-026-F006). The invitation token is treated only as a hint to open the inbox and is dropped at sign-in; a guest invitation never appears in the app (DF-016-F003) |
| Evidence IDs | DF-026-E001, DF-026-E009, DF-016-E001, DF-016-E004, DF-016-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Link handling has no pending-link state that survives authentication. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer or courier must find the product or invitation again after signing in; a guest courier cannot act on the invitation in the app. |
| Business impact | Rating basis: lost conversions and delayed courier work, with no money or personal-data impact. Each flow instance keeps its own finding. |
| Operational impact | Support receives "the link does nothing" reports |
| Recommendation type | Correct |
| Recommended correction | Store the pending link before sign-in and consume it once after sign-in or registration; open guest invitations in the web page designed for them (DR-112) |
| Alternatives | Show a banner after sign-in that offers to open the pending link |
| Acceptance criteria | A product link and an invitation link opened while signed out open their destination after sign-in, once |
| Retest requirements | Build 19 or later on the isolated emulator with a test backend: open each link signed out, sign in with a test account, check the destination |
| Shared reference | None |
| Status | Draft |

### SYS-F020 · Customers accept a vendor return and refund policy that no vendor can publish, and acceptance is not recorded

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flows | DF-022 (checkout of shop orders), DF-001 and DF-002 (subscription requests), and the customer cancellation paths that refer to the vendor's policy |
| Affected flow, steps, screens and rules | Per flow: [DF-022-F005](DF-022/REVIEW.md#df-022-f005--customers-agree-at-checkout-to-a-vendor-return-and-refund-policy-that-is-never-shown), [DF-001-F006](DF-001/REVIEW.md#df-001-f006--the-customer-agrees-to-a-vendor-return-and-refund-policy-that-is-never-shown-and-acceptance-is-not-recorded) (cited by DF-002). Related: the placeholder *Refund policy* page (DF-024-F007) |
| Affected actor | Customers; vendors; support in refund disputes |
| Preconditions | A customer completes checkout or submits a subscription request |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Designed: a store return and refund policy overlay before a service request completes (DR-011, UI-011), supplied by the vendor at store application (DR-132); returns go to the store (DR-029). Who owns the text and how acceptance is recorded are open (Q-015) |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: checkout and the subscription confirmation show a fixed sentence saying the customer agrees to the vendor's return and refund policy. No vendor policy field exists in store, service, package or mobile models, the platform refund page is a placeholder, and neither the order nor the subscription stores an acceptance, policy version or time (DF-022-F005, DF-001-F006) |
| Evidence IDs | DF-022-E004, DF-022-E006, DF-022-E013, DF-001-E010, DF-001-E011, DF-001-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | No policy model (owner, text, version) and no acceptance record exist; the disclosure sentence was added without them. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Customers agree to terms they cannot read; in a refund dispute there is no record of what was agreed. |
| Business impact | Rating basis: a legal and trust exposure in disputes, with no direct money movement; the legal weight is for the decision-maker (Q-015). Each flow instance keeps its own finding. |
| Operational impact | Support cannot point to the policy a customer accepted |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide Q-015; then add a versioned policy model (platform standard terms, plus vendor policies if adopted), show or link the applicable policy at checkout and at subscription confirmation, and store the accepted version and time with the order or request |
| Alternatives | Platform standard terms only, versioned and recorded, with no vendor policies |
| Acceptance criteria | Checkout and the subscription confirmation show the applicable policy; the order or request stores its identifier, version and acceptance time |
| Retest requirements | Non-production backend: place an order and submit a request; check the policy shown and the stored acceptance |
| Shared reference | None |
| Status | Draft |

### SYS-F021 · Unrestricted door openings leave no durable record

| Field | Value |
|---|---|
| Category | Operational Gap |
| Affected flows | DF-021 (self-service openings by holders and members), DF-020 and the QR unlock screen (the older subscription open endpoint for an own compartment or a non-delivery booking), and the administrator console override |
| Affected flow, steps, screens and rules | Per flow: [DF-021-F008](DF-021/REVIEW.md#df-021-f008--self-service-door-openings-by-holders-and-members-leave-no-durable-record) |
| Affected actor | Locker holders and members; operations and support investigating access |
| Preconditions | A door is opened through a path whose scope is unrestricted |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Not designed: Q-005 asks which proof confirms deposit, collection and transfer. Proposed (security baseline): each opening records who, when, which door, through which path and with which result |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the door-opening guard records an opening only for a scoped leg; for an unrestricted scope it returns before recording (`LockerDoorOpenGuard.claim`). Unrestricted scopes are used for personal-locker self-service, an own subscription compartment and non-delivery bookings opened through the older endpoint, and the administrator console override (`LockerDoorOpening`, `LockerService`, `PersonalLockerDoorControlService`, `AdminLockerServiceImpl`). A code comment on the override says it is audited on its own trail, but the administrator unlock endpoint and service write no audit or opening record (search at revalidation; DF-021-F008 records this point as not verified) |
| Evidence IDs | DF-021-E011 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | The opening record was built for once-per-leg delivery control; unrestricted openings were excluded from counting and therefore from recording. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A holder or member cannot learn who opened a shared locker; disputes over missing items have no record. |
| Business impact | Rating basis: an audit gap for physical access, mitigated because the openings are by authorized holders or operators; raised to High if the administrator override needs an audit trail for compliance (decision-maker). |
| Operational impact | Operations cannot audit administrator overrides or self-service openings |
| Recommendation type | Implement |
| Recommended correction | Record every opening, restricted or not: actor, door, path, reason and result; keep the once-per-leg counting for scoped legs only; show the history to holders and operators |
| Alternatives | Record only administrator overrides and member openings of shared lockers |
| Acceptance criteria | Each unrestricted path writes one opening record with actor, door, path and result |
| Retest requirements | Non-production backend with a locker simulator: open through each unrestricted path and read the records |
| Shared reference | None |
| Status | Draft |

### SYS-F022 · Door hardware failures lose their stable error code

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flows | Every flow that opens a door through the locker service client: dispatch deposit (DF-015) and the delivery, collection, gift, membership and subscription openings that use the same client |
| Affected flow, steps, screens and rules | Per flow: [DF-015-F009](DF-015/REVIEW.md#df-015-f009--the-hardware-mapping-error-reaches-the-sender-in-english-only-and-suggests-another-locker-which-the-deposit-step-cannot-offer) |
| Affected actor | Any person whose door fails to open |
| Preconditions | The locker hardware or its mapping returns an error |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Implemented (declared in the code): the generic open sends the reason as a code as well as a sentence, so that it can be shown in the person's language (`LockerController`) |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `failureResult` in `LockerServiceClientImpl` maps the hardware error to a stable code and a sentence, logs the code, and returns only the English sentence; the code field is not set, so no caller can localize or branch on it. This path serves the pre-flight failures (locker not found, integration disabled, hardware mapping not configured) on both integrations, and the legacy board's refusal path also omits the code; a refusal returned through the device gateway does carry its code. Which integration is active depends on configuration that was not read (unverified) |
| Evidence IDs | DF-015-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The mapped error code is computed but not copied into the result. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Door errors appear in English only, and some suggest actions the current step cannot offer. |
| Business impact | Rating basis: copy and recovery guidance only; the door stays closed and nothing is lost. |
| Operational impact | Support cannot tell failure types apart from the app message |
| Recommendation type | Correct |
| Recommended correction | Set the stable error code in the failure result and map it to localized messages and step-appropriate actions in the app |
| Alternatives | Map the English sentence back to a code in the app (fragile) |
| Acceptance criteria | Each hardware error reaches the app with its code and is shown in the app language |
| Retest requirements | Locker simulator: trigger each mapped error on two door-open paths in both languages |
| Shared reference | None |
| Status | Draft |

### SYS-F023 · An administrator's deactivation is not a distinct account state, so verification and activation paths re-enable the account

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flows | DF-024 (phone-code verification at sign-in), DF-011 (captain activation), and any path that activates a dormant account |
| Affected flow, steps, screens and rules | Per flow: [DF-024-F009](DF-024/REVIEW.md#df-024-f009--phone-code-verification-reactivates-an-account-that-an-administrator-deactivated-or-locked), [DF-011-F006](DF-011/REVIEW.md#df-011-f006--activation-re-enables-an-account-that-an-administrator-deactivated) |
| Affected actor | Accounts an administrator deactivated or locked; operations |
| Preconditions | An administrator deactivated or locked an account |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Implemented (declared in the code): password login, token refresh and the phone check refuse inactive accounts. Proposed: an account deactivated or locked by an administrator stays so until an administrator restores it |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: phone-code verification sets the account verified and active for any account with the number, ignores the lock, and issues tokens (DF-024-F009). Captain activation treats any account whose owner cannot sign in as dormant and re-enables it, undeleted, with the wizard's password (DF-011-F006). The account model has one active flag for both "not yet verified" and "deactivated" |
| Evidence IDs | DF-024-E035, DF-011-E011 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The account model has no status that separates pending verification from administrative deactivation. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A person an administrator removed can regain access by verifying the phone or by accepting a captain invitation. |
| Business impact | Rating basis: an access-control bypass of an administrative decision; not Critical, because it needs control of the account's phone or an invitation. Each flow instance keeps its own finding. |
| Operational impact | Deactivations do not hold, and nothing records the re-enabling |
| Recommendation type | Correct |
| Recommended correction | Add an account status (pending verification, active, deactivated by administrator, locked, deleted); let only an administrator leave the deactivated state; make verification and activation refuse it with a stable code |
| Alternatives | Check a separate administrator-deactivated flag in every activation path |
| Acceptance criteria | Phone verification and captain activation refuse an administrator-deactivated or locked account; an administrator can restore it |
| Retest requirements | Non-production backend: deactivate a test account, then attempt phone verification and captain activation |
| Shared reference | None |
| Status | Draft |

### SYS-F024 · Receipt outcomes do not govern the payment window, so a customer who has paid can lose the order or subscription

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flows | DF-008 (address checkout; the same payment gate serves locker and gift orders paid by transfer, DF-007 and DF-020), DF-001 (subscription requests; cited by DF-002, DF-003 and DF-006) |
| Affected flow, steps, screens and rules | Per flow: [DF-008-F001](DF-008/REVIEW.md#df-008-f001--a-rejected-payment-proof-does-not-reopen-the-payment-window-so-an-order-the-customer-has-paid-can-be-cancelled), [DF-001-F001](DF-001/REVIEW.md#df-001-f001--money-already-sent-is-ignored-a-subscription-whose-proof-awaits-review-expires-at-the-payment-deadline-and-no-refund-case-opens-on-expiry-or-cancellation). Related, not an instance: [DF-027-F003](DF-027/REVIEW.md#df-027-f003--rejection-cancellation-and-refund-ignore-money-already-sent) (locker purchase requests: rejection, cancellation and refund ignore money already sent; a different module and rule) |
| Affected actor | Customers who pay by bank transfer; vendors who review receipts; operations |
| Preconditions | An order or subscription paid by transfer; the customer uploads a receipt before the payment deadline set at acceptance |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Designed: the receipt is sent to the vendor for verification, and activation or processing follows (DR-134 for subscriptions; DR-155 to DR-161 for orders); what a rejection or a late review does to the deadline is open (Q-002, Q-003). Proposed (platform practice): a receipt uploaded on time stops the payment clock, a request for a new receipt reopens a full window, and money sent is tracked to an outcome |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: both modules set the payment deadline once, at acceptance. Orders pause expiry while a receipt awaits review, but a new-proof request neither extends the deadline nor pauses expiry, so a paid order can be cancelled (DF-008-F001). Subscriptions do not pause expiry at all: the payment job expires PAYMENT_VERIFICATION with a receipt under review, a rejection keeps the original deadline, and expiry or cancellation opens no refund case (DF-001-F001). Only an administrator can extend a deadline, through the API |
| Evidence IDs | DF-008-E010, DF-008-E012, DF-001-E013, DF-001-E016, DF-001-E017, DF-001-E018 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The payment deadline is a single timestamp set at acceptance; receipt events (upload, rejection, new-proof request) were not given the power to pause or renew it, and the subscription module did not copy the order module's review pause. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A customer who paid on time can be told the order was cancelled or the request expired, while the money stays with the vendor. |
| Business impact | Rating basis: money already sent (decision D02: never below High); not Critical, because it needs a late review or a late re-upload and the money can be recovered through the vendor and support. Each flow instance keeps its own finding and rating; this record counts the shared rule once. |
| Operational impact | Support must reconcile transfers by hand; vendors see receipts they can no longer confirm; refund records are API-only (SYS-F004) |
| Recommendation type | Correct |
| Recommended correction | Subject to the decision on Q-002 and Q-003, which belongs to the authorized company decision-maker, apply one rule to both modules (the drafted Q-003 answer C): an upload stops the payment deadline and starts a review deadline set by product; a request for a new receipt reopens a full upload window; an overdue review goes to an operations queue; a cancellation or expiry after a receipt or a confirmed payment opens a refund record |
| Alternatives | Extend the deadline by a review allowance at upload, in both modules |
| Acceptance criteria | In both modules: nothing expires while a receipt awaits review; after a new-proof request the customer has a full window; an overdue review appears in the operations queue |
| Retest requirements | Non-production backend with shortened deadlines: for an order and a subscription, upload and let the deadline pass without review; reject with a new-proof request near the deadline and upload again |
| Shared reference | None |
| Status | Draft |

### SYS-F025 · Server failures reach the user as the server's English sentence or an untranslated "Error"

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flows | Every flow with server calls; recorded instances in DF-024 (sign-in and recovery) and DF-003 (subscription management, recommendation DF-003-R04), and seen in the subscription flows DF-001, DF-002 and DF-006 |
| Affected flow, steps, screens and rules | Per flow: [DF-024-F008](DF-024/REVIEW.md#df-024-f008--sign-in-and-recovery-have-no-defined-error-contract) (sign-in and recovery error contract). Without a separate finding: DF-003-R04 (subscription error codes). Related, a different root cause: SYS-F022 (the door error code is dropped on the server) |
| Affected actor | Customers, vendors and captains using the Arabic interface; support |
| Preconditions | A server call fails with a code the app does not list, or with no readable message |
| Reproduction steps | Not reproducible here: no approved non-production backend or test accounts. Source-derived path in each flow finding |
| Expected behaviour | Not designed: the handoff defines few error states, and the error contract between design, app and server is open (DF-024-F008). Implemented (declared in the code): the app translates stable error codes into the user's language (`api_error_message.dart`). Proposed (platform practice): every server error carries a stable code, and the app shows a translated message for each code, with a translated generic fallback |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the app translates only an allow-list of codes (`LOCKER_`, `CAPTAIN_`, `DELIVERY_CHAT_` prefixes and a list of order, parcel, vendor, address and checkout codes). Any other code, such as the subscription codes, shows the server's English sentence (DF-003-E007). A search found 41 literal "Error" fallbacks in 18 app files (blocs, gift screens, the dashboard and notifications); they show the first server error text, the HTTP client's message or the English word *Error*, none looked up in the translation files (SYS-E026) |
| Evidence IDs | SYS-E026, DF-003-E007, DF-024-E021, DF-024-E023 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Error handling grew per screen, with an allow-list of translated codes and literal fallbacks; there is no agreed catalogue of codes and messages. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Arabic users see English or technical text, or a bare *Error*, and cannot tell what to do next. |
| Business impact | Rating basis: copy and recovery guidance across all flows, in the default language of many users; no money or personal-data impact. Consistent with DF-024-F008 (Medium). |
| Operational impact | Support receives screenshots of English or technical messages that do not say which rule failed |
| Recommendation type | Correct |
| Recommended correction | Agree an error catalogue (code, meaning, Arabic and English message, recovery action); map every server code in one place; replace the literal fallbacks with a translated generic message that keeps the code for support |
| Alternatives | Translate the server's sentences on the server by the user's language (depends on DF-031-F007) |
| Acceptance criteria | No screen shows a literal *Error* or an untranslated server sentence in Arabic; each catalogued code shows its translated message |
| Retest requirements | Static check that no literal fallback remains; on the isolated emulator with a test backend, trigger a sample of codes per flow in both languages |
| Shared reference | None |
| Status | Draft |

## Sprint 9 decisions on held candidates

Each problem held for sprint 9 in the flow reviews is listed once with its outcome. A shared finding counts the root cause once; flow findings with a flow-specific impact keep their own ID and point to it. Leads and owner confirmations are not findings and are listed again in the final coverage report.

| Held candidate | Decision | Basis |
|---|---|---|
| Identifier lookups: DF-015-F001, DF-020-F001; DF-024-F005 related | New shared finding SYS-F016 | One resolver behind three endpoints; each instance keeps its finding and rating |
| Store status outside the shop module: DF-004-F001, DF-005-F001, DF-010-F005, DF-029-F001; the DF-006 vendor side (NS-25) | New shared finding SYS-F017 | Same missing eligibility rule in several modules |
| Custody without a door opening: DF-012-F006, DF-016-F001, DF-002-F003; gift relays (DF-020) | New shared finding SYS-F018 | Same rule (custody follows a recorded opening) missing on several paths |
| Links opened while signed out: DF-026-F006, DF-016-F003 | New shared finding SYS-F019 | No pending-link state survives sign-in |
| Policy acceptance: DF-022-F005, DF-001-F006 (cited by DF-002); DF-024-F007 related | New shared finding SYS-F020 | No policy model or acceptance record |
| Unrestricted door openings: DF-021-F008, the older subscription open endpoint, the operator override | New shared finding SYS-F021 | One guard returns before recording |
| Door error code dropped: DF-015-F009 and every door-open path | New shared finding SYS-F022 | One client method drops the code |
| Account status model: DF-024-F009, DF-011-F006 | New shared finding SYS-F023; both flow findings stay | Different code paths, one missing account state |
| Payment window and receipt events: DF-008-F001, DF-001-F001 (cited by DF-002, DF-003, DF-006); DF-027-F003 related | New shared finding SYS-F024; both flow findings stay | One deadline rule across orders and subscriptions; the order module pauses expiry during review, the subscription module does not |
| Untranslated errors: DF-024-F008; DF-003-R04; the status timeline's raw actor type and English notes (DF-009, DF-012, DF-018) | New shared finding SYS-F025 | The sprint 4 note counted 26 fallbacks in 10 blocs; the consolidation search found 41 in 18 files (SYS-E026) |
| Reservation auto-assignment: DF-015-F002 | Kept as a flow finding; DF-016 and DF-020 cite it | One code path, first confirmed in DF-015; shop locker holds unverified |
| Hold expiry: DF-002-F002; the breakfast delivery leg; DF-022-F004 analogous | Kept as a flow finding | A different job and rule from DF-022-F004; the breakfast leg uses the same job and is named in DF-002-F002 |
| Customer phone to vendors (DF-006-F001) and in captains' history (DF-013-F004) | Kept as two flow findings with a cross-reference | Different modules, actors and data sets |
| Receipt and proof URL accepts any string: DF-008-F002, DF-001-F007 | Kept as flow findings; recorded under SYS-F014 | Same pattern on two endpoints; SYS-F014 holds the public-upload root cause |
| Order transitions without a lock: DF-009-F003 | Already SYS-F015; no new record | Checked against DF-012 and DF-018, which are SYS-F015 instances |
| Legacy administrator status tools: DF-022-F002 | Kept as a flow finding; SYS-F013 note for the administrator ID taken from the request | One code path (`OrderAdminService`) |
| Push copy language: DF-031-F007; DF-029 template content; guest courier SMS and dispatch pushes in English (DF-016) | DF-031-F007 stays the anchor; no new record | A guest courier has no language setting, so the guest SMS needs a product rule (recorded here) |
| Optimistic-lock conflicts return HTTP 500: DF-004-F007; subscription entities (DF-003, NS-13) | Kept as a flow finding | Low impact; the handler gap is recorded once |
| Captain phone as a per-team copy: DF-013-F010 | Kept as a flow finding | Impact on DF-010, DF-012, DF-018 and the customer tracking card not verified |
| DF-022-F004 and uncollected locker gifts (DF-020) | Recorded in DF-022-F004 | Same job; gift impact noted in its shared reference |
| Store-gift collection code and dispatch access code in orders | Recorded in DF-007-F002 and SYS-F013 | The order reads that expose codes are DF-007-F002's root cause |
| Ownership refusals returning 401 instead of 403 in captain assignment | Lead, not a finding | Search not completed; for engineering confirmation |
| Authentication codes, issue counts and throttling held in process memory (`OtpService`) | Security lead, owner confirmation | Depends on the deployment topology, which was not read |
| A backend utility under `db/` with a hard-coded test driver's phone number and password | Security lead, owner confirmation | Location and category only; whether the account exists in any environment is unknown |
| SMS gateway credentials and message text as URL query parameters | Security lead, owner confirmation | Transport configuration not read; location only |
| `/actuator/**` permitted at the HTTP layer | Owner confirmation | Exposure depends on configuration that may not be read |
| Full phone number in a warning log when a captain SMS fails; deep links logged at debug level in build 19 (RTB-E027) | Leads for engineering | Personal data in logs; the deep-link log includes invitation codes |
| Connect-module customer address API keyed by path ID with no caller check | Security lead | Not called by the app; possibly behind another filter chain |
| QR fallback payload with a hard-coded external host name | Owner confirmation | Location only; ownership of the host unknown |
| Money precision: two-decimal amounts against three-decimal fils | Product decision (Q-016, DF-004-R04) | Two decimals cannot hold an amount such as 0.125 JOD; whether such prices are needed is for the decision-maker |
| Captain names visible to the buyer through the full status history before the reveal rule allows | Decision for Mahmoud (D02 scope) | Whether a name alone is personal data |
| Price edited between the customer's preview and submission (DF-001, DF-002) | Noted, no finding | The server prices at submission; whether an expected-total guard is needed is a product choice |
| Activation re-reservation through `reserveLeg` counting a cycle's own hold | Unverified | Recorded in DF-003 and DF-006 limitations |
| Booking race returning 500; delivery call not idempotent after a lost response; configuration values behind DF-012-F005 and F006 | Notes and owner confirmation, no finding | Recorded in the flow reviews |
| Source-comment discrepancies (V81 receipt status comment; `ServiceRefundCase.openedBy`; CAPACITY_FULL documented but never raised; the `requireUser` header text; store registration commented as active while created inactive) | Code notes, no finding | Comments only; behaviour is assessed in the findings |

## Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| SYS-E001 | Source citation | Flutter | `lib/main.dart:43`; `lib/application/network/my_http_overrides.dart:3-9` (mobile snapshot) | 2026-12-23 | Yes | SYS-F002 |
| SYS-E002 | Source citation | Flutter, APK manifest | `lib/common/constants/app_strings.dart:9-12`; `lib/application/di/network_module.dart:15-17`; `android/app/src/main/AndroidManifest.xml:28`; `android/app/src/main/res/xml/network_security_config.xml:8-12` (mobile snapshot) | 2026-12-23 | Yes: the host is not reproduced | SYS-F001 |
| SYS-E003 | Binary inspection of build 19 (read-only) | APK | `local/evidence/shared/SYS-E003-build19-url-scheme-census.txt` | 2026-12-23 | Yes: hosts classified, not recorded | SYS-F001 |
| SYS-E004 | Migration census | DB | `local/evidence/shared/SYS-E004-flyway-core-table-census.txt` | 2026-12-23 | Yes | SYS-F003 |
| SYS-E005 | Recorded CMS searches | CMS | `review_matrix.csv`, layer `cms`, status `missing`: 19 of the 21 rows (the DF-025 and DF-031 rows excluded, see SYS-F004) | 2026-12-23 | Yes | SYS-F004 |
| SYS-E006 | Source citation | Flutter | `lib/presentation/screens/splash_screen/bloc/splash_bloc.dart:47-50`; `lib/data/repository/auth_repository_imp.dart:300-301`; `lib/main.dart:60-62`; `lib/application/startup_bootstrap.dart:60-75` (mobile snapshot) | 2026-12-23 | Yes | SYS-F005 |
| SYS-E007 | Source citation | Backend | `main/config/SecurityConfig.kt:48-58, 228, 252-254` (backend snapshot); the credential value is not recorded | 2026-12-23 | Yes: value withheld | SYS-F006 |
| SYS-E008 | Controller census (static) | Backend | `local/evidence/shared/SYS-E008-admin-controller-guard-census.txt` | 2026-12-23 | Yes | SYS-F006 |
| SYS-E024 | Endpoint authorization census (static) | Backend | `local/evidence/shared/SYS-E024-authorization-sweep.md` | 2026-12-23 | Yes: no values recorded | SYS-F012, SYS-F013, SYS-F014 |
| SYS-E025 | Source citations (primary verification of SYS-E024) | Backend | `main/config/SecurityConfig.kt:147-156, 201-207, 228-231`; `main/config/JwtAuthenticationFilter.kt:31-32, 59-74`; `main/auth/service/AuthServices.kt:330-336, 383-388, 1144-1152`; `main/order/controller/OrderController.kt:222-246`; `main/order/service/OrderService.kt` (`getOrderById`); `main/order/domain/OrdersEntity.kt:466-471`; `main/order/controller/EnhancedCheckoutController.kt:30-159`; `main/order/service/CheckoutService.kt:101-120`; `main/locker/EnhancedLockerSubscriptionController.kt:153-166` and `EnhancedLockerSubscriptionServiceImpl.kt:214-236`; `FileUploadController.kt:27-35, 81-88`; `main/shops/services/product/ImageStorageService.kt:324-351`; `main/notifications/firebase/FcmNotificationController.kt:25-79` (backend snapshot) | 2026-12-23 | Yes | SYS-F012, SYS-F013, SYS-F014 |
| SYS-E026 | Search record (untranslated error fallbacks and the translated-code allow-list) | Flutter | `local/evidence/shared/SYS-E026-error-fallback-search.md` (private working record, not in the repository). Sanitized summary: a read-only search of the build 16 mobile source snapshot, generated files excluded, for the literal word "Error" used as a fallback message found 41 occurrences in 18 files, listed by file and line (blocs, gift screens, the dashboard and notifications). The record also notes which server error codes the app's error helper translates: the `LOCKER_`, `CAPTAIN_` and `DELIVERY_CHAT_` prefixes and a fixed list of order, parcel, vendor, address and checkout codes. It is kept private because raw evidence and line-level locations in the unpublished application source stay under `local/`; it holds no credentials, personal data or runtime values, and the search can be repeated on the snapshot | 2026-12-24 | Yes: file paths and line numbers only; no values recorded | SYS-F025; also cited by Q-019 and Q-027 |

SYS-E009 to SYS-E023 support the Vendor banking findings (SYS-F007 to SYS-F011) and are registered in [VENDOR_BANKING.md section 8](VENDOR_BANKING.md#8-evidence-register).
