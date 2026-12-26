# 3lababee · Product and Business Review

**Status:** internal review draft, awaiting Mahmoud Hamam's approval. Product and commercial decisions belong to the authorized company decision-maker. Proposed answers and corrections are recommendations, not approved requirements.

This report reads the review's results from the product and business side: what each journey is for, what works, what puts money, trust or the legal position at risk, and which decisions are needed. Engineering detail is in [TECHNICAL_REVIEW.md](TECHNICAL_REVIEW.md). The decisions are listed in [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md).

**No metrics.** The review had no usage, revenue, complaint or support data, and it invents none. Where a statement is a hypothesis about customer behaviour, it is labelled as one. Every statement about the build comes from the source or from the offline build 19 observations; authenticated journeys were not run.

## 1. The product as designed

3lababee is a smart-locker commerce platform. Customers buy from shops and from scheduled services (breakfast and dry cleaning) and receive goods in a personal locker or at an address. Vendors run shops and service subscriptions. Captains collect and deliver orders. Lockers also carry parcel dispatches between lockers, external deliveries, gifts and shared access. One mobile app serves customers, vendors and captains; operators use a web CMS.

The design package (29 flows with 255 steps, 268 screens and 214 rules) is marked *approval pending*. It is a proposal drawn from the designs, not an approved specification.

**Money in the build.** Customers pay by bank transfer or CliQ and upload a receipt for the vendor to review, or pay cash on delivery for address orders. There is no payment gateway. The data model holds a store commission, captain fees, delivery fees, service plan prices and locker subscription prices. The review saw no commercial terms for these, and none for AI Reels (DF-029). How captain pay is settled is undefined; the DF-013 context of [Q-018](../reviews/QUESTIONS_AND_CONFLICTS.md#q-018) asks for that decision.

## 2. Readiness in one view

| Area | Position on the reviewed baseline |
|---|---|
| Core journeys | Most designed steps are built. The happy paths of the scheduled services, checkout, vendor order handling, captain delivery and parcel dispatch are present in the source |
| Locker purchase | A new purchase cannot reach an active locker without direct API calls: the app has no way to pay (DF-027-F001), and the CMS snapshot has no page for payment review or activation (SYS-F004) |
| Paid customers | A customer who has paid can still lose the order or subscription, and no refund record opens (SYS-F024, DF-001-F001, DF-008-F001, DF-027-F003) |
| Customer data | Several endpoints expose other people's phone numbers, addresses and locker locations to any account (see section 4) |
| Physical access | Several paths open a door for the wrong party, or record custody without a door opening (SYS-F018, DF-003-F005) |
| Legal acceptance | Customers accept a refund policy that no vendor can publish, and acceptance is not recorded (SYS-F020). Terms and privacy pages show placeholder text (DF-024-F007). The app offers no account deletion, although the server has an endpoint for it (DF-031-F008) |
| Operations | Many operator actions the journeys assume have no CMS page (SYS-F004, 21 flows and Vendor banking) |
| Onboarding | Observed working end to end in build 19, offline, in English and Arabic (DF-025) |

## 3. Journeys

### 3.1 Scheduled services (DF-001 to DF-006)

**Purpose.** Recurring breakfast deliveries and dry-cleaning pickups to a customer's locker, set up by vendors.

**What works.** The request, approval and payment path is built with server pricing, owner checks, row locks and idempotent submission. Vendors can configure packages, plans and capacity. The source matches the designed happy path for the customer request in English and Arabic.

**Gaps.**
- A receipt sent on time can still expire the request, and cancellation opens no refund record (DF-001-F001, cited by DF-002, DF-003 and DF-006).
- A cancellation takes effect at once, without the designed vendor approval (DF-003-F001).
- The customer has no in-app action to open the drop-off compartment (DF-002-F001).
- The customer's conflict fixes are priced but not stored (DF-001-F002).
- Packages stay bookable after the store is deactivated (DF-004-F001, DF-005-F001; SYS-F017).
- Price fields reject Arabic digits, and an unreadable add-on price is saved as 0 (DF-004-F002).
- The resume screen and item allowances are not built (DF-003-F003, DF-002-F005).

**Decisions.** Plans, durations and balance units ([Q-009](../reviews/QUESTIONS_AND_CONFLICTS.md#q-009), [CF-001](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-001), [CF-002](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-002)); cancellation and refunds ([Q-008](../reviews/QUESTIONS_AND_CONFLICTS.md#q-008), [CF-003](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-003)); receipt outcomes ([Q-003](../reviews/QUESTIONS_AND_CONFLICTS.md#q-003)).

### 3.2 Shopping and orders (DF-007, DF-008, DF-009, DF-022, DF-026)

**Purpose.** Browse a store, check out to a locker or an address, and let the vendor process the order and handle returns.

**What works.** Checkout prices on the server, re-checks the quote, uses an idempotency key and enforces locker size and occupancy rules. Cash is refused for locker orders. The vendor side is mostly built.

**Gaps.**
- Any token holder can cancel any order, including a paid one (DF-007-F003), and read another customer's order list with addresses (DF-022-F006).
- The locker access code reaches other parties (DF-007-F002).
- A rejected receipt does not reopen the payment window (DF-008-F001).
- The cart shows current prices, but the order charges the stored ones (DF-026-F001).
- Store search returns commission and reviewer notes (DF-026-F002), and stores that are not approved are listed (DF-026-F004).
- Vendor rejection sends the literal reason "Reject" (DF-009-F002).
- A daily job completes uncollected locker orders, which starts the return window and blocks collection (DF-022-F004).
- Returns leave no record and cannot be counted (DF-022-F003). Fast Delivery, a designed delivery option (step DS-211), is not built (DF-008 review).

**Decisions.** Payment methods and when money is due ([Q-002](../reviews/QUESTIONS_AND_CONFLICTS.md#q-002)); delivery routes and the no-locker fallback ([Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006)); the order state machine ([Q-007](../reviews/QUESTIONS_AND_CONFLICTS.md#q-007)); return ownership ([CF-017](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-017)).

### 3.3 Delivery operations (DF-010 to DF-013, DF-018)

**Purpose.** Vendors build a team of captains; captains pick up and deliver orders and see their history and earnings.

**What works.** The captain path is bound to the authenticated captain. Captain changes run in one server transaction under an order lock. Proof photos are kept private.

**Gaps.**
- The customer's delivery PIN is readable by any token holder (DF-012-F002), and the server has no attempt limit on it (DF-012-F003).
- Cash on delivery becomes paid on the captain's confirmation, with no collection record (DF-012-F007).
- The buyer of a shop order can see and replace the store's captains (DF-009-F001, DF-018-F001).
- A vendor can add an activated captain without the captain's acceptance (DF-010-F001).
- The earnings screen shows the customer's order total as the captain's earnings (DF-013-F001), and the earnings model itself is undefined (DF-013-F002).
- Invitation links never expire (DF-010-F006). Captain documents are publicly served and nobody reviews them (DF-011-F003, DF-011-F005).

**Decisions.** Who assigns and replaces captains ([Q-012](../reviews/QUESTIONS_AND_CONFLICTS.md#q-012)); codes and PINs ([Q-004](../reviews/QUESTIONS_AND_CONFLICTS.md#q-004)); the captain earnings model (the DF-013 context of [Q-018](../reviews/QUESTIONS_AND_CONFLICTS.md#q-018)); failure steps ([Q-013](../reviews/QUESTIONS_AND_CONFLICTS.md#q-013)).

### 3.4 Lockers and parcels (DF-014 to DF-017, DF-019, DF-021, DF-027)

**Purpose.** Buy and share a locker, receive external deliveries, and send parcels between lockers.

**What works.** Dispatch re-checks both lockers and chooses doors by size. Each door leg opens once. The guest courier token is generated securely, and guest door openings need an SMS code.

**Gaps.**
- No in-app payment for a locker purchase (DF-027-F001, Critical), and the paid term starts before access (DF-027-F002).
- Any registered account can list every driver's phone number (DF-014-F005) or look up other accounts' phones and locker locations (DF-015-F001; SYS-F016).
- Any registered account can cancel another holder's locker subscription (DF-021-F003).
- The owner's one-time security number is never checked (DF-014-F003).
- Completing a leg is not tied to a door opening (DF-016-F001).
- An unregistered recipient does not stop a dispatch (DF-017-F001).
- The designed choice of particular doors to share does not exist (DF-021-F001).

**Blocked.** DF-017 waits for [Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006), and DF-021 for [Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005). Both reviews are complete as drafts.

### 3.5 Gifts (DF-020)

**Purpose.** Send a store gift or a locker-to-locker gift to another customer.

**What works.** Both origins are locker-only and follow the help text.

**Gaps.**
- The recipient lookup returns any account's ID and name (DF-020-F001), and availability responses carry the recipient's locker addresses (DF-020-F002).
- Creating a locker gift ignores the recipient's gift settings (DF-020-F007).
- The store-gift message never reaches the recipient (DF-020-F003). The review records a hypothesis: complaints when recipients report no message.
- The recipient is told the gift has arrived before it is in the locker (DF-020-F005).

**Decisions.** Gift routes, refusing gifts from strangers and uncollected gifts ([Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006), [CF-020](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-020)).

### 3.6 Account and support (DF-024, DF-025, DF-031)

**Purpose.** Introduce the product, sign in or recover an account, and reach settings and support.

**What works.** The introduction and the sign-in entry screens were observed in build 19, offline, in English and Arabic and at 130 % font size.

**Gaps.**
- The reset code has no attempt limit (DF-024-F001, Critical).
- Terms and privacy show placeholder text, and acceptance is not recorded (DF-024-F007).
- Sign-out leaves the server session active (DF-031-F005).
- The app offers no account deletion; a server endpoint exists, but nothing in the app calls it (DF-031-F008).
- Issue reports create no record (DF-031-F001), and the vendor shell has no route to support (DF-031-F006).
- Support copy promises both "Available 24/7" and a reply "within one business day" (DF-031-F003).

### 3.7 Merchant tools and Vendor banking (DF-028, DF-029, Vendor banking)

**Purpose.** Register a shop, manage its catalogue, apply for AI Reels and set up payout accounts.

**What works.** The registration journey is implemented end to end in the source.

**Gaps.**
- Provider review and administration endpoints accept any caller (DF-028-F001, Critical).
- Registration documents are publicly served (DF-028-F002).
- Self-registration stores review status and commission from the request (DF-028-F003).
- A rejected applicant is not told why (DF-028-F010).
- A change to a vendor's payout account reaches customers at once, with no verification, audit or notice (SYS-F007). Bank details live in two unsynchronized places (SYS-F008).

**Decisions.** Bank identifiers and supported banks ([Q-017](../reviews/QUESTIONS_AND_CONFLICTS.md#q-017)); bank verification ([CF-025](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-025)); catalogue prices ([Q-016](../reviews/QUESTIONS_AND_CONFLICTS.md#q-016)); money precision, two-decimal amounts against three-decimal fils (recorded under DF-004-R04 and routed to Q-016 in the sprint 9 decisions).

## 4. Money, trust and legal risks

| Risk | Records | Why it matters |
|---|---|---|
| Paid customers lose orders or subscriptions | SYS-F024; DF-001-F001, DF-008-F001, DF-027-F003 | Money is received but the service is cancelled, with no refund record |
| Refunds are not recorded | DF-001-F001, DF-007-F003, DF-027-F003 | Refunds depend on support and cannot be reconciled |
| Locker purchases cannot be paid in the app | DF-027-F001 | The locker subscription sale stops at a pending request |
| Payout accounts change without control | SYS-F007 | Customer payments can be directed to an unverified account |
| Personal data exposed across accounts | SYS-F012, SYS-F013, SYS-F016; DF-014-F005, DF-015-F001, DF-022-F006, DF-021-F006 | Trust and legal exposure; the legal position was not assessed |
| Custody recorded without a door opening | SYS-F018 | A parcel is recorded as collected or delivered when no door opened |
| Doors open for the wrong party | DF-003-F005, DF-014-F004, DF-015-F002, DF-021-F002 | Lost goods with no record of who opened the door |
| Policy acceptance not recorded | SYS-F020, DF-024-F007 | Customers accept terms that do not exist; disputes have no record |
| No in-app account deletion | DF-031-F008 | A customer cannot start deletion in the app. The review proposes it as a platform baseline; app-store and legal requirements were not assessed |

The review assessed no legal question. Where a finding touches a legal position, it says so and leaves the judgement to the decision-maker.

## 5. Completeness against the design

- Assessments recorded as *Missing*: 41 (functions or screens designed but not found in the source).
- Assessments recorded as *Confirmed Mismatch*: 86.
- Designed functions not built include: Fast Delivery (DF-008), the QR option for home delivery (DF-012-F004), the resume schedule screen (DF-003-F003), item allowances (DF-002-F005), the choice of particular doors to share (DF-021-F001), and the operator pages listed under SYS-F004.

*Missing* means not found in the reviewed source. Nothing that sits behind sign-in and could not be reached at runtime has been recorded as missing for that reason.

## 6. Experience by actor

| Actor | Main observations |
|---|---|
| Customer | Server failures appear in English or as a literal *Error* (SYS-F025). Links opened while signed out are lost after sign-in (SYS-F019). Notices arrive before the event they announce (DF-014-F006, DF-020-F005) |
| Vendor | Price fields reject Arabic digits (DF-004-F002). Rejection reasons cannot be entered (DF-009-F002). No route to support (DF-031-F006). Copy invites a promo video the app cannot upload (DF-028-F008, DF-029-F002) |
| Captain | Earnings figures are wrong or undefined (DF-013-F001, DF-013-F002). Jobs on cancelled orders cannot be closed (DF-012-F008) |
| Operations | Many actions have no CMS page (SYS-F004); returns and issue reports leave no record (DF-022-F003, DF-031-F001) |
| Arabic users | Push and SMS copy is English unless an Arabic template is active, and the app does not send the language choice to the server (DF-031-F007) |

## 7. What the decision-maker is asked to settle

The full list, with proposed answers, is in [MANAGEMENT_DECISIONS.md](MANAGEMENT_DECISIONS.md). Those with the widest product effect:

1. One payment rule for orders and subscriptions ([Q-002](../reviews/QUESTIONS_AND_CONFLICTS.md#q-002), [Q-003](../reviews/QUESTIONS_AND_CONFLICTS.md#q-003)).
2. Cancellation and refund ownership ([Q-008](../reviews/QUESTIONS_AND_CONFLICTS.md#q-008), [CF-003](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-003), [CF-017](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-017)).
3. Delivery routes and the no-locker fallback ([Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006)).
4. Door authority and proof of custody ([Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005)).
5. Plans and balance units for services ([Q-009](../reviews/QUESTIONS_AND_CONFLICTS.md#q-009), [CF-001](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-001)).
6. Policy publication and acceptance ([Q-015](../reviews/QUESTIONS_AND_CONFLICTS.md#q-015)).
7. The captain earnings model (the DF-013 context of [Q-018](../reviews/QUESTIONS_AND_CONFLICTS.md#q-018)).
