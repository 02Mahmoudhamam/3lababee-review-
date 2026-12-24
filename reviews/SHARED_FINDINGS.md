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
| [SYS-F004](#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis) | The CMS snapshot has no page for several administrative APIs | Operational Gap | High | 19 flows and Vendor banking |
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
| Source-derived behaviour | Implemented: the API base URL defaults to an `http://` address with an IPv4 literal host and a port unless a build-time value replaces it ([`baseUrl` app_strings.dart:9-12](../local/source/mobile-codex-release-feedback-20261025/lib/common/constants/app_strings.dart#L9-L12)); the HTTP client uses it ([`getDio` network_module.dart:15-17](../local/source/mobile-codex-release-feedback-20261025/lib/application/di/network_module.dart#L15-L17)). The Android manifest permits cleartext traffic ([`usesCleartextTraffic` AndroidManifest.xml:28](../local/source/mobile-codex-release-feedback-20261025/android/app/src/main/AndroidManifest.xml#L28)) and the network security configuration permits it app-wide ([`base-config` network_security_config.xml:8-12](../local/source/mobile-codex-release-feedback-20261025/android/app/src/main/res/xml/network_security_config.xml#L8-L12)). The compiled build 19 library contains three `http://` URLs with an IPv4 host and a port, and no `https://` URL with an IPv4 host (SYS-E003). |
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
| Source-derived behaviour | Implemented: the 159 Flyway migrations contain no `CREATE TABLE` for the core tables; `V1__baseline.sql` is empty ([V1__baseline.sql](../local/source/3lababee-new/src/main/resources/db/migration/V1__baseline.sql)). Users, sessions, orders, order items, products and lockers are only altered by later migrations; carts, cart items and order status history appear in no migration at all (SYS-E004). The tables must therefore be created outside Flyway, most likely by the ORM's automatic schema generation; the configuration that would confirm this was not opened, because configuration files may hold secrets. |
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
| Affected flows | DF-001 to DF-006 (subscription services, refund cases, incidents), DF-009 (admin delivery console: stuck reviews, overdue payments and responses), DF-010 to DF-013 and DF-018 (captains, activation, earnings), DF-014 to DF-016 (delivery unlock state, dispatch, courier invitations), DF-020 (gifts), DF-022 (return and exchange window), DF-027 (locker fulfilment, activation, payment proof confirmation, the approved-requests list and the platform's own payment details, which migration V158 says are edited from a CMS settings page that does not exist), DF-028 (category attribute templates, found during the DF-028 review, DF-028-E022), DF-029 (AI Reels applications) and Vendor banking (bank details): 19 flows. DF-025 needs no CMS. DF-031's support contacts are an app constant, a different root cause recorded in the DF-031 review. |
| Affected flow, steps, screens and rules | The operator steps that each ticket assigns to administration or support; detailed in each flow review |
| Affected actor | Operations, support and administrators |
| Preconditions | An operator must act: approve, confirm, correct, refund or investigate |
| Reproduction steps | Not applicable: static search of the CMS snapshot |
| Expected behaviour | Designed: the tickets and rules assign operator actions (for example confirming a locker payment proof or approving a captain) that need an administrative tool. |
| Observed behaviour | Not observed: the CMS was not run. |
| Source-derived behaviour | Implemented: for each listed domain, a recorded search of the CMS snapshot source found no page, component or route that calls the corresponding administrative API (the `cms` rows with status `missing` in [review_matrix.csv](../review_matrix.csv), SYS-E005). The flow reviews add domains the matrix did not record: category attribute templates (DF-028-E022) and the platform payment details used for locker purchases (DF-027-E016). Where the backend has the administrative endpoint, only direct API calls or database access remain. DF-009 adds the admin delivery console: the API has administrator-only exception queues (payment review stuck, payment overdue, vendor response overdue) and actions (extend the payment deadline, verify or reject a receipt, cancel an order), and the CMS orders page covers only accept, reject, prepare and ready (DF-009-E017). DF-015 adds dispatch operations: no CMS page lists dispatches or courier invitations or offers a retrieval action for a deposited parcel, and an order-level open in the CMS orders service is called by no page (instance [DF-015-F005](DF-015/REVIEW.md#df-015-f005--a-dispatch-has-no-deadline-before-deposit-and-no-retrieval-path-after-it), DF-015-E013). DF-016 adds the courier relay: the admin delivery console's order filter excludes dispatch types, and no administrator API or CMS page handles a stalled or failed relay (instance [DF-016-F004](DF-016/REVIEW.md#df-016-f004--a-stalled-or-failed-relay-has-no-deadline-escalation-or-operator-tool-and-a-failure-before-pickup-is-a-dead-end), DF-016-E012). DF-021 adds locker memberships: the CMS has no membership list, removal, update or door-opening history, and its only share form posts to the owner-only path with an e-mail address, so an operator cannot add a member (instance [DF-021-F010](DF-021/REVIEW.md#df-021-f010--the-cms-share-form-cannot-add-a-member-for-an-operator), DF-021-E013). |
| Evidence IDs | SYS-E005, DF-028-E022, DF-027-E016, DF-009-E017, DF-015-E013, DF-016-E012, DF-021-E013 |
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
| Expected behaviour | *Designed*: a success state shows the saved account with masked identifiers (DR-214, UI-268). *Implemented (declared in the code)*: "Bank identifiers are never shown in full in the admin console" (VendorDeliveryConfigAdminService.kt:122). |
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
| Source-derived behaviour | *Implemented*: the only rules are ADMIN for the two admin prefixes and `authenticated()` for everything else ([`anyRequest` SecurityConfig.kt:228-231](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L228-L231)). A guest token passes the session check and receives `ROLE_GUEST`, which no rule excludes; an unverified account's LIMITED_ACCESS token is also exempt from the session check and is given the account's database role, USER, so the UNVERIFIED_USER role never applies ([`isGuest` JwtAuthenticationFilter.kt:59-74](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/JwtAuthenticationFilter.kt#L59-L74), [`generateLimitedToken` AuthServices.kt:1144-1152](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L1144-L1152)). 29 administrative handlers on non-admin paths carry no role check, for example store approval ([`approveProvider` ProviderController.kt:83-110](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L83-L110), DF-028-F001) and push sending to any user with caller-chosen text and route ([`center-notifications` FcmNotificationController.kt:25-79](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/firebase/FcmNotificationController.kt#L25-L79)). `/actuator/**` is permit-all at the HTTP layer ([`permitAll` SecurityConfig.kt:147-156](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L147-L156)); what it exposes depends on configuration that was not read (unverified). Census: SYS-E024; primary verification: SYS-E025. The driver list `GET /api/v1/qr-orders/delivery-men` returns every active driver's name and phone number to any registered account (instance [DF-014-F005](DF-014/REVIEW.md#df-014-f005--any-registered-account-can-list-every-active-drivers-name-and-phone-number)). The dispatch recipient and courier lookups accept a user ID, e-mail address or exact name as well as a phone number, and return the account's user ID, name, phone number and locker locations to any signed-in account, including an unverified one (instance [DF-015-F001](DF-015/REVIEW.md#df-015-f001--the-recipient-and-courier-lookups-return-another-accounts-name-phone-number-user-id-and-locker-locations-for-any-identifier)). |
| Evidence IDs | SYS-E024, SYS-E025, DF-028-E006, DF-028-E007, DF-028-E008, DF-014-E016, DF-015-E002 |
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
| Source-derived behaviour | *Implemented*: 81 handlers take `userId`, `vendorId`, `deliveryPersonId`, `driverId` or `customerId` from the request, or skip the owner check (SYS-E024). Verified examples: the order read returns the full order, including the delivery PIN, address and package code, with no viewer check ([`getOrder` OrderController.kt:222-246](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L222-L246), [`deliveryPin` OrdersEntity.kt:466-471](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L466-L471)); checkout takes the user from a query parameter, so an order can be placed from another user's cart in that user's name ([`smartCheckout` EnhancedCheckoutController.kt:105-128](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/EnhancedCheckoutController.kt#L105-L128), [`smartCheckoutWithReservation` CheckoutService.kt:101-120](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L101-L120)); subscription cancel ignores the injected caller and cancels any subscription by ID, revoking its active shares (pending invitations stay; the reservation cancellation reads a usage table that no live path writes, so no reservation is cancelled) ([`cancelSubscription` EnhancedLockerSubscriptionController.kt:153-166](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/EnhancedLockerSubscriptionController.kt#L153-L166)) and plan upgrade does the same without payment, returning the member names (instance [DF-021-F003](DF-021/REVIEW.md#df-021-f003--subscription-cancel-and-upgrade-accept-any-registered-account-so-a-stranger-can-end-access-for-the-holder-and-every-member-or-change-the-plan-without-payment)); the product attribute write has no ownership check ([`replaceProductAttributes` ProductAttributeValueController.kt:33-41](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/attributes/api/ProductAttributeValueController.kt#L33-L41), DF-028-F004). Primary verification: SYS-E025 Flow instances recorded with their own impact (not counted again here): [DF-007-F001](DF-007/REVIEW.md#df-007-f001--checkout-checkout-preview-and-locker-matching-act-for-the-user-named-in-the-request) (checkout, preview and locker matching for a named user, returning that user's e-mail and profile coordinates); [DF-007-F002](DF-007/REVIEW.md#df-007-f002--the-locker-access-code-issued-at-checkout-reaches-other-parties-through-the-order-list-and-the-logs-and-is-generated-with-a-non-cryptographic-random-number) (the order lists by user return the locker access code and the courier's phone, and the older courier door-open endpoint takes the courier ID from the request; DF-007-E021); [DF-007-F003](DF-007/REVIEW.md#df-007-f003--any-token-holder-can-cancel-any-order-by-its-number-including-a-paid-one-which-releases-the-locker-hold) (order cancellation by order number with no owner check; order numbers are sequential; DF-007-E022). The address checkout review adds that the three order lists by user also return the delivery PIN, the address and the driver note (DF-008-E015). The customer order list `GET /api/v1/users/{userId}/orders` (and its `/active` and `/by-statuses` variants) takes the user from the path with no caller check and returns delivery addresses and recipient phone numbers (instance [DF-022-F006](DF-022/REVIEW.md#df-022-f006--any-signed-in-or-guest-caller-can-read-another-customers-order-list-with-delivery-addresses-and-recipient-phone-numbers); a different endpoint from the query-parameter list in DF-007-F002). Locker reservation routes act on any reservation: `DELETE /api/v1/lockers/reservations/{id}` takes no identity at all, and the cancel and extend routes take `userId` from the query; the receive-booking reserve books any door the caller names (instances [DF-014-F001](DF-014/REVIEW.md#df-014-f001--the-reserve-endpoint-books-any-door-the-caller-names-including-doors-at-other-locations-and-doors-dedicated-to-other-subscribers) and [DF-014-F002](DF-014/REVIEW.md#df-014-f002--any-signed-in-caller-can-cancel-a-receive-booking-before-or-after-the-parcel-is-deposited); the same routes act on checkout, dispatch and gift holds). Dispatch locker delivery takes the recipient's account ID from the app and does not derive it from the looked-up phone number (instance [DF-015-F003](DF-015/REVIEW.md#df-015-f003--locker-delivery-trusts-the-recipient-account-id-sent-by-the-app)). |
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
| Source-derived behaviour | *Implemented*: `/uploads/**` is permit-all except captain proofs ([`/uploads/**` SecurityConfig.kt:201-207](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L201-L207)). The generic upload accepts any authenticated principal, guests included, and a caller-chosen directory; only `..` and a leading slash are refused ([`sanitizeRelativeDirectory` FileUploadController.kt:81-88](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/FileUploadController.kt#L81-L88)). The content-type check is commented out ([`validateImage` ImageStorageService.kt:324-351](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L324-L351)). Shop registration documents and payment receipts are uploaded to the public `docs` directory under random names (DF-028-F002), and store document URLs are returned to any token holder (SYS-F013) |
| Evidence IDs | SYS-E024, SYS-E025, DF-028-E010 |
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
| Source-derived behaviour | *Implemented*: the locking reads are used by some writers only: assignment changes, administrator actions, scheduled jobs and locker payment actions. Other writers load the record with a plain read and save the whole row: vendor acceptance and payment review (DF-009-F003), the captain transitions, the cancel paths and the shared matcher (DF-012-F009), the captain steps that race a captain change (DF-018-F002), and the locker request approve, reject, withdraw, activate and fulfilment actions (DF-027-F004). The order entity has no JPA version: its sequence column is documented as "Not a JPA `@Version`" ([`statusVersion` OrdersEntity.kt:300-309](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L300-L309)). A plain `version` column exists on the order but is not annotated, and only the administrator actions read and bump it (DF-018-E008). The captain assignment and the locker request have no version either; the assignment's only locking read is used by the parcel-proof service alone (DF-018-E008). JPA versions are used elsewhere in the backend (product, product attribute, subscription-service, dispatch invitation and chat draft entities), so the pattern is available but not applied to these records (DF-012-E013, DF-027-E012). No unique index limits live captain assignments per order (DF-012-E013) |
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

SYS-E009 to SYS-E023 support the Vendor banking findings (SYS-F007 to SYS-F011) and are registered in [VENDOR_BANKING.md section 8](VENDOR_BANKING.md#8-evidence-register).
