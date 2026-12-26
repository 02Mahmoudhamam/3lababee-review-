# 3lababee · Cross-Flow Analysis

**Status:** internal review draft, awaiting Mahmoud Hamam's approval. It contains findings, interpretations and recommendations, not approved requirements. Commercial and product decisions belong to the authorized company decision-maker.

**Scope:** the 29 reviewable flows, the Vendor banking area, and the supporting references DF-023 and DF-030. Detailed evidence is in the flow reviews under [`reviews/`](../reviews/README.md). Shared findings are in [SHARED_FINDINGS.md](../reviews/SHARED_FINDINGS.md), answers to open questions and conflicts in [QUESTIONS_AND_CONFLICTS.md](../reviews/QUESTIONS_AND_CONFLICTS.md), and every finding is listed in [FINDINGS_REGISTER.csv](FINDINGS_REGISTER.csv).

## 1. How to read this analysis

The flow reviews judge each flow on its own. This document looks across them: which problems repeat, which platform components the flows share, which decisions hold up several flows at once, and where the proposed answers had to be reconciled.

**Evidence basis.** Most behaviour comes from reading the source code. The source snapshot declares build 16, while the installed app is build 19. The two builds are not assumed to be the same, so each source-derived statement is labelled as such. The runtime checks ran on an isolated emulator with no network and reached the sign-in screen. Every authenticated journey is therefore *Evidence Blocked*: unverified, not missing. Figma was unavailable. Design references are kept as node IDs, and no visual equivalence is claimed.

**Labels.** *Designed* means the handoff shows it. *Implemented* means the source does it. *Observed* means it was seen at runtime. *Proposed* is the review's recommendation. *Unverified* means the evidence is insufficient.

## 2. The flows and the components they share

The 29 flows form seven journey groups. Underneath them sit six shared platform components; the table below adds transport, which every networked flow depends on. Most cross-flow problems come from these components, not from the screens.

```mermaid
flowchart TB
  subgraph Journeys
    A["Account entry<br/>DF-025, DF-024, DF-031"]
    S["Shop and orders<br/>DF-026, DF-007, DF-008, DF-009, DF-022"]
    D["Delivery operations<br/>DF-010, DF-011, DF-012, DF-018, DF-013"]
    L["Lockers and parcels<br/>DF-027, DF-019, DF-014, DF-015, DF-016, DF-017, DF-021"]
    G["Gifts<br/>DF-020"]
    V["Scheduled services<br/>DF-004, DF-005, DF-001, DF-002, DF-003, DF-006"]
    C["Vendor catalogue and banking<br/>DF-028, DF-029, Vendor banking"]
  end
  subgraph Platform["Shared platform components"]
    P1["Identity and authorization"]
    P2["Order payment gate (bank transfer and receipts)"]
    P3["Subscription-services module"]
    P4["Locker reservations and the door-opening funnel"]
    P5["Notifications and error messages"]
    P6["Administrative APIs and the CMS"]
  end
  A --> P1
  S --> P1
  S --> P2
  G --> P2
  G --> P4
  D --> P1
  D --> P4
  L --> P4
  L --> P1
  V --> P3
  V --> P4
  C --> P2
  C --> P6
  P3 --> P5
  P2 --> P6
  P4 --> P6
```

| Shared component | Flows that depend on it | What the reviews found there |
|---|---|---|
| Identity and authorization | Every flow that calls the backend | Many endpoints accept any authenticated caller, guests included (SYS-F012). Some take the user's identity from the request instead of the sign-in session (SYS-F013). Account lookups return other people's data (SYS-F016). An administrator's deactivation can be undone by phone verification or a captain invitation (SYS-F023). A hard-coded administrator credential is accepted (SYS-F006). |
| Transport | Every flow except DF-025 | Traffic defaults to unencrypted HTTP (SYS-F001), and certificate validation is disabled (SYS-F002). |
| Order payment gate | DF-007, DF-008, DF-009, DF-020; Vendor banking | The payment deadline is not renewed by receipt events (SYS-F024). Changes to the vendor's account take effect at once (SYS-F007), and bank details live in two unsynchronised places (SYS-F008). Receipts are publicly served (SYS-F014). |
| Subscription-services module | DF-001 to DF-006 | One code base serves six flows, so seven draft findings were repeats and were cited instead of counted. Paid subscriptions can expire during receipt review (DF-001-F001, SYS-F024). Store status is not checked (SYS-F017). A delivery agent's live job survives a cancellation (DF-003-F005). |
| Locker reservations and door funnel | DF-001, DF-002, DF-007, DF-012, DF-014 to DF-017, DF-020 to DF-022, DF-027 | Custody steps are recorded without a door opening (SYS-F018). Unrestricted openings leave no record (SYS-F021). Door errors lose their code (SYS-F022). A daily job completes uncollected locker orders (DF-022-F004). |
| Notifications and error messages | Every flow | Server failures reach Arabic users in English or as a bare *Error* (SYS-F025). The language choice is not sent to the server (DF-031-F007). |
| Administrative APIs and the CMS | 19 flows and Vendor banking | Operators have APIs but no CMS page for many required actions (SYS-F004). |

## 3. Shared findings across the flows

Twenty-five shared findings (SYS) record a root cause once. Each flow instance with a flow-specific impact keeps its own finding and points to the shared record. Sixty-one of the 208 flow findings point to at least one shared finding.

| Shared finding | Proposed severity | Theme (section 4) | Flows affected |
|---|---|---|---|
| SYS-F001 · API traffic defaults to unencrypted HTTP | Critical | 4.2 | All except DF-025 |
| SYS-F002 · TLS certificate validation is disabled | High | 4.2 | As SYS-F001 |
| SYS-F003 · Core tables are not created by any migration | Medium | 4.5 | Every flow that stores data |
| SYS-F004 · The CMS has no page for several administrative APIs | High | 4.7 | 19 flows and Vendor banking |
| SYS-F005 · Start-up sign-out runs before Firebase is initialized | Low | 4.8 | Every cold start without a session |
| SYS-F006 · A hard-coded administrator credential is accepted | Critical | 4.1 | Every operator step through the admin API |
| SYS-F007 · Payout account changes take effect at once | High | 4.3 | Vendor banking and 9 flows |
| SYS-F008 · Bank details in two unsynchronised places | High | 4.3 | Vendor banking and 9 flows |
| SYS-F009 · Bank field rules differ from the bank board | Medium | 4.3 | Vendor banking, DF-004, DF-005, DF-009 |
| SYS-F010 · The bank list is a single-country constant | Low | 4.3 | Vendor banking, DF-004, DF-005, DF-009 |
| SYS-F011 · Saved-account confirmation and masking are inconsistent | Low | 4.3 | Vendor banking, DF-001 to DF-003 |
| SYS-F012 · Non-admin endpoints accept any authenticated caller | Critical | 4.1 | Every flow using non-admin endpoints |
| SYS-F013 · Object-level authorization trusts the client's identity | Critical | 4.1 | Order, locker and catalogue flows |
| SYS-F014 · Uploads and receipts are publicly served | High | 4.1 | 12 flows that upload files |
| SYS-F015 · Order and locker-request transitions are not serialised | High | 4.5 | DF-009, DF-012, DF-018, DF-027 |
| SYS-F016 · Account lookups return any account's identity | Critical | 4.1 | DF-015, DF-016, DF-017, DF-020 |
| SYS-F017 · Store status enforced only by the shop catalogue and the app | High | 4.6 | DF-001, DF-002, DF-004 to DF-006, DF-010, DF-029 |
| SYS-F018 · Custody recorded without a door opening | High | 4.4 | DF-001, DF-002, DF-006, DF-012, DF-016, DF-020 |
| SYS-F019 · Links opened while signed out are not resumed | Medium | 4.8 | DF-016, DF-026 |
| SYS-F020 · A refund policy no vendor can publish, acceptance not recorded | Medium | 4.3 | DF-001, DF-002, DF-022 |
| SYS-F021 · Unrestricted door openings leave no record | Medium | 4.4 | DF-020, DF-021, operator override |
| SYS-F022 · Door hardware failures lose their error code | Low | 4.4 | Every flow that opens a door |
| SYS-F023 · Deactivation is not a distinct account state | High | 4.1 | DF-011, DF-024 |
| SYS-F024 · Receipt outcomes do not govern the payment window | High | 4.3 | DF-001 to DF-003, DF-006 to DF-008, DF-020 |
| SYS-F025 · Server failures shown in English or as *Error* | Medium | 4.8 | All flows with server calls |

## 4. Cross-flow themes

### 4.1 Authorization and personal data

**What the reviews found.** *Permission or Role Concern* is the largest finding category: 57 of 233 findings, and every Critical finding but one. The pattern is the same across flows. The backend authenticates the caller but often does not check that the caller may act on the requested object, or it takes the user from a request parameter. Examples:
- any token holder can cancel any order by its number (DF-007-F003);
- an order read returns the customer's delivery PIN (DF-012-F002);
- the driver list exposes every active driver's phone number (DF-014-F005);
- dispatch lookups return another account's phone and locker locations (DF-015-F001);
- a stranger can cancel a shared locker subscription (DF-021-F003);
- a guest can read another customer's order list (DF-022-F006);
- provider review endpoints accept any caller (DF-028-F001).

Personal data also travels further than needed. The vendor receives each customer's full phone number in every status (DF-006-F001). A captain's history keeps past customers' contact details (DF-013-F004).

**Why it matters.** These are the defects with the widest reach: one missing check exposes every customer's data or physical access, not one screen.

**Proposed direction.** Enforce authorization on the server, from the signed-in identity, for every object (Q-026). Remove client-supplied identities. Mask contact data by status and time. Add a distinct deactivated account state. Remove the hard-coded administrator credential.

### 4.2 Transport security

**What the reviews found.** The app defaults to HTTP, and the build 19 binary contains only HTTP addresses with an IP host (SYS-F001). Certificate validation is disabled app-wide (SYS-F002). The payment step tells customers their information is "secure and encrypted" (recorded under SYS-F001 from the DF-008 review, not re-verified at consolidation).

**Proposed direction.** Use HTTPS only, with validated certificates, before any production use. This is a precondition for every other security correction.

### 4.3 Money and payment evidence

**What the reviews found.** For shop orders and service subscriptions, 3lababee does not hold customer money: customers pay vendors by bank transfer and upload a receipt. Locker purchases are paid to the platform's account and confirmed by operations (Q-002, DF-027 context). Four problems recur.
- **Paid customers can lose their order or subscription** because receipt events do not pause or renew the payment deadline (SYS-F024: DF-008-F001 for orders, DF-001-F001 for subscriptions).
- **Refunds after a paid cancellation leave no record.** This happens in subscriptions (DF-001-F001, cited by DF-003 and DF-006) and in locker purchases (DF-027-F003).
- **The destination account can change silently** between acceptance and payment (SYS-F007), and bank details exist in two unsynchronised records (SYS-F008).
- **Customers accept a refund policy that no vendor can publish** (SYS-F020).

The locker purchase has no in-app payment at all (DF-027-F001).

**Why it matters.** Under decision D02, money defects are never rated below High. Each of these leaves a customer who has paid without the service or a record of what they are owed.

**Proposed direction.** Apply one payment rule to orders and subscriptions (Q-003 answer C). An upload stops the deadline, a new-receipt request reopens it, and an overdue review goes to operations. Any cancellation or expiry after payment opens a refund record (Q-008). Use one payout profile per store with a change history (Vendor banking). Use a versioned policy with recorded acceptance (Q-015).

### 4.4 Physical access and custody

**What the reviews found.**
- **Custody without a door.** Couriers, captains and vendors can record custody steps (picked up, delivered, collected, returned) without a recorded door opening (SYS-F018).
- **Released compartments can still be opened.** After a customer pauses or cancels a subscription, the delivery agent's job stays live, and the server does not refuse a door opening for the released reservation (DF-003-F005).
- **No in-app drop-off door.** Dry-clean customers have no in-app way to open the drop-off compartment (DF-002-F001).
- **Uncollected orders are completed.** A daily job completes uncollected locker orders, which strands parcels (DF-022-F004).
- **Codes and openings leak or go unrecorded.** Locker access codes reach other parties through order reads (DF-007-F002, with a dispatch copy recorded under SYS-F013). Unrestricted openings leave no record (SYS-F021).

**Why it matters.** Physical-access defects are never below High (D02). Disputes about missing goods cannot be settled from records.

**Proposed direction.** Make the recorded, board-acknowledged door opening the only proof of custody (Q-025, Q-005). End or flag live jobs whenever a cycle or order is released. Record every opening, restricted or not.

### 4.5 State integrity and concurrency

**What the reviews found.**
- **Unlocked writes.** Order and locker-request transitions are saved without a lock by several writers, so jobs and actors can overwrite each other (SYS-F015).
- **Unhandled version conflicts.** Optimistic-version conflicts on other entities return HTTP 500 (DF-004-F007).
- **Schema outside migrations.** Core tables are created outside the migration history (SYS-F003).
- **Stored values diverge from the priced ones.** Subscription conflict fixes are priced but not stored, so the vendor accepts a different schedule from the one the customer paid for (DF-001-F002).

**Proposed direction.** Route every transition through one guarded, locked or versioned path (Q-025). Map conflicts to a clear 409. Bring the schema under migrations.

### 4.6 Eligibility rules enforced only in the app

**What the reviews found.**
- **Store status.** A store's active and approved status is enforced by the shop catalogue and by client navigation only. Subscription offers, vendor actions, AI Reels applications and captain invitations work for a deactivated store (SYS-F017).
- **Breakfast locker requirement.** The rule exists only in the app, which fails open (DF-001-F005).

**Proposed direction.** One eligibility rule in a shared server component, applied to every vendor endpoint and every customer catalogue.

### 4.7 Operations tooling

**What the reviews found.** In the CMS snapshot reviewed, operators have administrative APIs but no page for many required actions, which leaves direct API calls or the database. Whether the CMS in use today differs is unverified. Affected actions include:
- receipt and refund cases, and payment-deadline extensions;
- dispatch and courier states;
- from the flow notes, not re-verified at consolidation: captain suspension, gift administration and notification templates.

This affects 19 flows and Vendor banking (SYS-F004). Several findings depend on it for recovery, for example refunds owed after cancellation and stranded parcels.

**Proposed direction.** Prioritise CMS views for the actions that recover money or goods: refund cases, overdue receipt reviews, stranded parcels and failed notifications.

### 4.8 Language, errors and notifications

**What the reviews found.**
- **Untranslated errors.** Server failures reach the user as the server's English sentence or a bare *Error*. A search found 41 literal fallbacks in 18 app files, and only an allow-list of error codes is translated (SYS-F025).
- **Language not sent.** The language choice is not sent to the server, so pushes follow the server's default (DF-031-F007).
- **English-only messages and templates.** Guest courier SMS and dispatch pushes are in English. Notification templates are seeded inactive (DF-029 notes, not re-verified at consolidation).
- **Lost links.** Links opened while signed out are lost at sign-in (SYS-F019).

**Proposed direction.** An error catalogue with translated messages, the user's language stored on the server, and pending links resumed after sign-in.

### 4.9 Design and build divergence

**What the reviews found.** The decision items were assessed as follows:

| Implementation assessment | Items |
|---|---|
| *Unverified* (mostly behind sign-in) | 1,093 |
| *Confirmed Mismatch* | 86 |
| *Missing* | 41 |
| *Partial Match* | 13 |
| *Verified Match* | 11 |

The divergence runs both ways:
- **Designed but not built:** for example the resume schedule screen (DF-003-F003), the vendor help screens UI-151 and UI-152 (DF-004-F008, DF-006-F006) and the customer drop-off door (DF-002-F001).
- **Built without a design:** for example subscription conflict fixes (DF-001-F002) and vendor delivery settings.
- **Conflicting decisions:** where the design disagrees with itself, the build has often taken one side, for example immediate cancellation (CF-003).

**Proposed direction.** Name the release build and the approved design references (Q-001, Q-028, CF-022), then treat each *Confirmed Mismatch* as either a correction or an accepted design change.

## 5. Counting and de-duplication

| Count | Value |
|---|---|
| All findings | 233 (208 flow findings and 25 shared findings), all *Draft* |
| Proposed severity, flow findings | 11 Critical, 65 High, 75 Medium, 57 Low |
| Proposed severity, shared findings | 5 Critical, 10 High, 6 Medium, 4 Low |
| Flow findings pointing to a shared finding | 61 |
| Draft findings removed as repeats of a root cause already recorded | 14 recorded in the sprint summaries: 5 in sprint 4 (shop orders), 2 in sprint 6 (DF-017) and 7 in sprint 8 (subscription flows) |

**Rule applied.** One root cause is one finding. A flow keeps its own finding only when its impact differs (another actor, data set or consequence) and then points to the shared record. Severity is rated per finding. Ratings of flow instances and shared findings are not added together.

## 6. Decisions that hold up several flows

Open questions (Q) and design conflicts (CF) leave design items as *Notes only* until they are decided. The records that touch the most flows are the bottlenecks.

| Record | Flows linked | Subject | Proposed answer in short |
|---|---|---|---|
| [Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006) | 7 | Delivery and gift routes by locker state; fallback when no locker is available | A route-neutral cart; address delivery and the locker purchase as the fallback; eligibility per route. Blocks DF-017 as a whole |
| [Q-009](../reviews/QUESTIONS_AND_CONFLICTS.md#q-009) | 6 | Plans, durations, balance units, pause and resume | Durations priced per delivery or pickup; balance as deliveries or pickups left; bounded pauses |
| [CF-001](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-001) | 5 | Service plan vocabulary | One-Time, 2 Weeks, Full Month (and 2 or 3 Months for dry cleaning) everywhere |
| [Q-002](../reviews/QUESTIONS_AND_CONFLICTS.md#q-002) | 5 | Payment methods and what makes an order paid | Bank transfer or CliQ by product (cash only for address orders); due after acceptance within a window; paid when the receipt is confirmed; a new-receipt request reopens the window |
| [Q-003](../reviews/QUESTIONS_AND_CONFLICTS.md#q-003) | 4 | Receipt verification outcomes | One rule for orders and subscriptions: confirm or ask again with a reason; no expiry during review |
| [Q-008](../reviews/QUESTIONS_AND_CONFLICTS.md#q-008) | 4 | Cancellation and refunds | Immediate cancellation with a cut-off; automatic refund record; the vendor decides the refund under its policy |
| [Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005) | 4 | Door authority and proof | Every opening bound to a named party and recorded; one door policy on every endpoint. Blocks DF-021 as a whole |
| [Q-004](../reviews/QUESTIONS_AND_CONFLICTS.md#q-004) | 4 | Codes, PINs and OTPs | A random per-label pickup code verified by the server; a delivery PIN shown only to the buyer; limited attempts with lock-out |
| [CF-018](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-018) | 4 | Locker eligibility: when a customer without an available locker may switch to address delivery | Address delivery within the store's area, or buy a locker; purchase not blocked in the cart; Fast Delivery not offered |
| [Q-018](../reviews/QUESTIONS_AND_CONFLICTS.md#q-018) | 4 | Navigation entries, promotion and support features | Per flow: first-run introduction kept; support channels kept with a named owner; AI Reels reviewed from a CMS page; captain earnings labels corrected now, the settlement model decided separately |

DF-017 is blocked as a whole by Q-006, and DF-021 by Q-005. Their reviews are complete as drafts. Their blockers stay visible and are listed in [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md).

## 7. Consistency of the proposed answers

Several records are shared by flows that were reviewed separately. Their proposals were reconciled so that each record proposes one coherent answer:
- **Plan names (CF-001).** The vendor setup, customer and vendor-management contexts now use the same duration names.
- **Price basis and cadence (Q-009, Q-010).** Durations are priced per delivery or per pickup. Dry cleaning has one drop-off day a week. The return model follows the vendor's turnaround and windows. The balance is counted in deliveries or pickups (CF-002).
- **Cancellation (CF-003, Q-008).** All three subscription contexts propose immediate cancellation with a refund record. The vendor's tab becomes a read-only list with refund status. This agrees with the shop-order answer, under which the store decides refunds under its published policy.
- **Receipts (Q-003, SYS-F024).** The order and subscription contexts propose one rule, so a customer meets the same payment behaviour everywhere.
- **Payment before approval (CF-004).** All contexts propose payment only after the vendor accepts.

## 8. Evidence limits common to all flows

| Limit | Effect | What would close it |
|---|---|---|
| No approved non-production backend or test accounts | Authenticated journeys are *Evidence Blocked*; runtime outcomes are not confirmed | An isolated backend with fictional accounts (management decision) |
| Build 16 source against build 19 runtime | Source-derived statements may not match the release | A signed release baseline (Q-028) |
| Figma unavailable | No visual comparison; node references kept | Access to the design files, or an authorized export (Q-029, Q-031) |
| CMS snapshot may predate the CMS in use | SYS-F004 may overstate the gaps | Confirmation of the current CMS revision |
| Configuration files not read (they may hold secrets) | Push, SMS, actuator exposure and hardware switches unverified | Owner confirmation of the listed settings |

## 9. Where to go next

- [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md): the decisions needed, grouped by owner.
- [IMPROVEMENT_ROADMAP.md](IMPROVEMENT_ROADMAP.md): the proposed order of correction, without dates or budgets.
- [TECHNICAL_REVIEW.md](TECHNICAL_REVIEW.md) and [PRODUCT_AND_BUSINESS_REVIEW.md](PRODUCT_AND_BUSINESS_REVIEW.md): the two perspectives in depth.
- [REVIEW_COVERAGE.md](REVIEW_COVERAGE.md): what was reviewed, the evidence limits and the reference corrections.
