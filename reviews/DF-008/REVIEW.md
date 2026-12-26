# DF-008 · Check out to an address: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a customer check out a single-shop cart to a delivery address. The customer pays the vendor directly, in cash at the door or by CliQ or bank transfer after the vendor accepts. |
| Main users | Signed-in customers whose profile has an e-mail address. Vendors accept or reject the order (DF-009). |
| Current implementation | Three Flutter screens follow the delivery-method sheet: Select Delivery Address (map pin, address text, building or landmark, apartment, description), Choose Payment Method (Cash on Delivery for address orders, and one *CliQ / Bank Transfer* option), and the Order Summary. The server prices the basket, signs a quote, checks the delivery area and creates the order with an idempotency key. The order then waits for the vendor. For a transfer, the customer sees the vendor's payout details after acceptance and uploads a receipt, which the vendor verifies. |
| Main observations | Source-derived only; nothing was observed in build 19. AC-1 to AC-3 are met in source. AC-4 is partly met: the server sends the rejection reason in the push, but the vendor app always sends the fixed text "Reject" (DF-009). Checkout charges the price stored when the item was added to the cart (DF-026-F001). A rejected receipt does not reopen the payment window, so an order the customer has paid for can be cancelled (DF-008-F001). Three timeout jobs compete, and the most frequent one sends no expiry notice (DF-007-F004). Fast Delivery is not implemented (DS-211). Checkout and order reads take the customer identity from the request (SYS-F013), and receipts are served publicly (SYS-F014). |
| Evidence limitations | The flow is behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). The source declares build 16; equivalence with build 19 is not assumed (D07). Configuration files and the live vendor-window settings were not read. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 17 Approve, 2 Reject, 63 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for every item except four. DS-211, UI-198 and DR-195 are *Missing* (completed search), and DR-153 is a *Confirmed Mismatch*. The source reading is consistent for the address, payment-choice and summary steps, and partly consistent for order creation, expiry and rejection. Design: *Notes only* for most items until Q-002, Q-006, CF-005, CF-018 and CF-019 are decided. DS-181, DS-076, DR-065 and DR-187 are approved. Five findings: one High and four Low. Two further problems in the same checkout code are recorded once, in the flow that confirmed them first, and cited here: the stale cart price charged at checkout (DF-026-F001) and the competing vendor-timeout jobs (DF-007-F004). |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 11/11 · screen-at-step items 43/43 · rules 28/28 · acceptance criteria 4/4 · linked Q 2 · linked CF 3 · findings 5 (plus DF-026-F001 and DF-007-F004 cited) |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-008 · Check out to an address |
| Domain | Shopping and orders |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-008 · `local/workbooks/DF-008.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-008) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Check out to an address. |
| Business area | Shopping and orders |
| Actors | Primary: Customer · others: System, Vendor |
| Trigger | Select Deliver to an Address from the delivery-method sheet. |
| Preconditions | A cart is ready for checkout. The customer can enter an address. Implemented in addition: the customer is signed in and has an e-mail address on the profile; the cart holds items from one shop, and the shop is active (DF-008-E004). |
| Inputs | Designed: the cart, the delivery method, a map pin with building or landmark, an optional apartment and floor, a short description, and the payment method. Implemented: the same. The description label now also asks for a reachable phone number. The summary adds a server-signed quote and the cart version (DF-008-E003, DF-008-E006). |
| Outputs | Designed: an order awaiting the vendor; for an accepted transfer, the vendor's payment details and a receipt upload. Implemented: an order in PENDING_VENDOR_REVIEW with a four-digit delivery PIN, stock reserved for 30 minutes, the cart cleared and push events. For a transfer, the payment page opens after acceptance (DF-008-E007, DF-008-E012). |
| Completion condition | The order awaits a vendor response. The accepted transfer branch shows payment details. Rejection and no-response outcomes appear separately. Source-derived: met for the pending state and the transfer details. Rejection reaches the customer as a push with a reason, but the vendor app always sends "Reject" (DF-008-E011). The no-response notice is unreliable (DF-007-F004). |
| Upstream dependencies | DF-026 (linking steps DS-208, DS-070) |
| Downstream handoffs | DF-009 (linking steps DS-074, DS-078) |
| Blocking decision | Branch · Q-002 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-070 opens address entry. | Source-derived: *Deliver to an Address* on the delivery-method sheet pushes Select Delivery Address with a HOME_ADDRESS draft. Not observed (sign-in boundary). To verify: open the sheet from a fictional cart on the non-production backend. | Partially Collected | DF-008-E002, DF-008-E003 |
| AC-2 | DS-071 exposes payment choice after Save & Continue. | Source-derived: *Save & Continue* requires the pin's address text, stores the optional fields and pushes Choose Payment Method. Not observed. | Partially Collected | DF-008-E003, DF-008-E005 |
| AC-3 | DS-072 shows the transfer instructions. | Source-derived: selecting *CliQ / Bank Transfer* shows a note that details follow vendor approval and a five-step payment process card. Not observed. | Partially Collected | DF-008-E005 |
| AC-4 | DS-076 carries the vendor rejection reason. | Source-derived: the server appends the vendor's reason to the rejection push and stores it on the order. The vendor app sends the fixed note "Reject" and asks for no reason (DF-009), and Order Details does not show the reason. Not observed. | Partially Collected | DF-008-E011 |

### Current journey (As-Is)

Implemented (source snapshot). Nothing was observed in build 19 beyond sign-in. From a reel or a shop, *Add to Cart* fills a single-shop cart. *Go To Checkout* opens the delivery-method sheet; *Send As Gift* opens the gift flow, which is locker only. *Deliver to an Address* opens the map screen. The customer sets the pin and optional details, chooses Cash on Delivery or *CliQ / Bank Transfer*, and reviews a server-priced summary. *Confirm Order* creates the order, which waits for the vendor. The vendor rejects, accepts or lets the window expire (DF-009). A cash order is confirmed on acceptance. A transfer order moves to the payment page, where the customer uploads a receipt for the vendor to verify.

```mermaid
flowchart LR
  R["Reels or Smart Shops (DS-181)"] -- "Add to Cart" --> C["Cart UI-049 (DS-182)"]
  C -- "Send As Gift" --> G["Gift flow, locker only"]
  C -- "Go To Checkout" --> S["Delivery sheet UI-050"]
  S -- "Deliver to My Locker" --> L{"Locker locations?"}
  L -- No --> NL["No-locker gate UI-051"]
  L -- Yes --> SL["Select locker (DF-007)"]
  S -- "Deliver to an Address" --> A["Select Delivery Address UI-055"]
  A -- "Save and Continue" --> P["Choose Payment Method UI-056: Cash on Delivery or CliQ / Bank Transfer"]
  P -- Continue --> Q["Order Summary UI-053: prepare and signed quote"]
  Q -- "outside area, stock, inactive store" --> E["Error text from the server"]
  Q -- "Confirm Order, idempotency key" --> O["Order Confirmed: pending vendor review"]
  O --> V{"Vendor (DF-009)"}
  V -- "no response" --> T["TIMED_OUT"]
  V -- reject --> RJ["REJECTED, push with reason"]
  V -- "accept, cash" --> CF["CONFIRMED"]
  V -- "accept, transfer" --> PG["Payment page UI-058: details and receipt upload"]
  PG -- upload --> UR["Payment Under Review"]
  UR -- "vendor verifies" --> CF
  UR -- "new proof requested" --> PG
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-181 · Browse reels and add an item to the cart

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Browse reels and add an item to the cart — Shopping |
| Expected system response (Designed) | Smart Shop help, Smart Shop help → browse reels and add the selected item. The originating Design screens are unspecified. DF-026 contains the Sites browsing example. (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the reel product sheet offers *Add to Cart*. A product with colour or size options opens its details first; otherwise the bloc refuses an out-of-stock variant and posts the item to `v1/cart/items`. The server takes the cart owner from the token and stores the line with the variant's price at that moment (DF-008-E001, DF-008-E008). The Smart Shop help topic describes the same path in six steps. |
| Source-derived reading | Consistent |
| Next state | Cart badge updated; the customer opens the cart (DS-182) |
| Alternative branches | Smart Shops (the shop list) and product details also add to the cart (DF-026). A product with options requires a choice first (DF-008-E001). |
| Error scenarios | Implemented: an out-of-stock variant is refused with a translated message. A cart from another shop is handled by a clear-and-add path in the bloc (DF-026). |
| Screens | UI-146 |
| Rules | DR-187 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E001 |
| Findings | — |
| Outstanding questions | — (shared with DF-007; the cart itself is reviewed in DF-026) |

### DS-182 · Open the cart and review quantities

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Open the cart and review quantities — Cart icon |
| Expected system response (Designed) | Cart icon in the Smart Shop instructions → Cart cart and quantity summary. The source icon has no verified screen. (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the cart lists the lines with quantities and a footer with sub-total, VAT and its percentage, shipping fee and total, in the server's currency. The server computes these with the same calculator as checkout, from the price stored on each line. A shop-status line appears when the shop is not trading normally. *Go To Checkout* opens the delivery-method sheet; *Send As Gift* opens the gift flow (DF-008-E001, DF-008-E008). |
| Source-derived reading | Consistent |
| Next state | Delivery-method sheet (DS-070) or the gift flow |
| Alternative branches | *Send As Gift* goes to the gift flow, which the server limits to locker delivery (DF-008-E018). The locker branch of the sheet continues in DF-007. |
| Error scenarios | Implemented: an empty cart shows the empty view. A gift without a cart shows a message and opens the reels (DF-008-E018). |
| Screens | UI-049, UI-146 |
| Rules | DR-055 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E001, DF-008-E008 |
| Findings | DF-026-F001 |
| Outstanding questions | CF-018 (cart behaviour without an available locker). Design note: the cart's fee basis is open (the store-wide delivery fee and sales tax, Q-016, cited on DR-055), and CF-018 decides what the cart says when no locker is available. |

### DS-070 · Deliver to an Address

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Deliver to an Address — Address selected |
| Expected system response (Designed) | Choose Delivery Method → Select Delivery Address (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the sheet offers *Deliver to My Locker* (preselected) and *Deliver to an Address*. The address option opens Select Delivery Address with no eligibility check. The map starts on a fixed Amman point, then centres on the device location. Tapping the map or dragging the pin reverse-geocodes the point into the address line, and a search button opens a Places search. The form shows *Building / Landmark*, *Apartment / Floor (Optional)* and a four-line description that asks for a reachable phone number and delivery notes (DF-008-E002, DF-008-E003). The app has no saved addresses (completed search, DF-008-E003). |
| Source-derived reading | Partly consistent |
| Next state | Select Delivery Address with the pin set (UI-055) |
| Alternative branches | Locker option: with no locker location the no-locker gate (UI-051) opens; otherwise Select Locker (DF-007). A gift cannot use this path; the server refuses home delivery for gifts (DF-008-E018). |
| Error scenarios | Implemented: if reverse geocoding fails, the raw coordinates become the address text. The delivery area is not checked here; an address outside it is refused only at the summary (DF-008-F004). The description has no 80-character limit (DF-008-F003). |
| Screens | UI-050, UI-055, UI-146 |
| Rules | DR-056, DR-059, DR-152, DR-153 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E002, DF-008-E003, DF-008-E004, DF-008-E018 |
| Findings | DF-008-F003, DF-008-F004 |
| Outstanding questions | Q-006 (address eligibility, required fields, service area); CF-018 (switching to address without a locker). Design note: Q-006 decides who may use the address path, which fields are required and which area limits apply; CF-018 decides the fallback without a locker. |

### DS-071 · Save & Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Save & Continue — Address entered |
| Expected system response (Designed) | Select Delivery Address → Choose Payment Method (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the button is enabled once an address line exists. *Save & Continue* refuses an empty address with *Drag the pin to your exact location*, stores the coordinates and the address, keeps building, apartment and description only if not blank, sets a placeholder slot two hours ahead (minted once so a retry keeps the idempotency key), and opens Choose Payment Method. The server accepts the same fields with no length limits; the description is stored in a TEXT column (DF-008-E003, DF-008-E004). |
| Source-derived reading | Consistent |
| Next state | Choose Payment Method (UI-056) |
| Alternative branches | None. Building or landmark is labelled without *(Optional)* but is not required by the app or the server (DR-059). |
| Error scenarios | Implemented: no address line → snackbar. Long descriptions are accepted without feedback (DF-008-F003). |
| Screens | UI-055, UI-056 |
| Rules | DR-059, DR-060, DR-152, DR-153, DR-154 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E003, DF-008-E004, DF-008-E005 |
| Findings | DF-008-F003 |
| Outstanding questions | Q-006, Q-002. Design note: Q-006 (required fields and description feedback) and Q-002 (payment methods for an address order) are open. |

### DS-072 · Show the payment process

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Show the payment process — Which control expands the steps is not shown • Bank transfer selected |
| Expected system response (Designed) | Choose Payment Method → Payment Process expanded (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: selecting the *CliQ / Bank Transfer* card shows the payment process card below an *Important* card ("Payments are made directly to the vendor."). The card has five steps: submit the order, wait for approval, receive the payment details, complete the payment and upload a clear receipt, and the vendor verifies, after which the order is prepared. The method card itself says "Payment details will be shown after the vendor approves your order." No separate expand control exists; selection is the trigger (DF-008-E005). |
| Source-derived reading | Consistent |
| Next state | Payment Process expanded (UI-057) |
| Alternative branches | Cash on Delivery selected: no process card. |
| Error scenarios | None in this step. |
| Screens | UI-056, UI-057 |
| Rules | DR-060, DR-061, DR-154 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E005 |
| Findings | — |
| Outstanding questions | Q-002, CF-019. Design note: Q-002 and CF-019 decide the method set (cash, CliQ, bank transfer, and whether CliQ and transfer are one option). |

### DS-073 · Continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue — Payment method selected |
| Expected system response (Designed) | Choose Payment Method → Order Summary (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: Cash on Delivery is enabled only for an address draft. A first checkout preselects nothing; a remembered method is restored. *Continue* saves the choice and opens the summary. The summary loads the cart and calls prepare. The server checks the e-mail, the cart, a single shop, an active store and the payment method. For an address, it refuses gifts, requires coordinates and address, checks the vendor's delivery zones and checks each item's activity and stock. It returns a signed quote (subtotal, tax, delivery fee, total, currency) that the app renders verbatim with two decimals (DF-008-E004, DF-008-E005, DF-008-E006). The user ID comes from a query parameter (SYS-F013, DF-008-E015). |
| Source-derived reading | Consistent |
| Next state | Order Summary (UI-053) with the quote |
| Alternative branches | A prepare failure shows the server's issue text instead of the summary (DF-008-E006). |
| Error scenarios | Implemented: outside the delivery area, out of stock, inactive product or store, or no e-mail → the server's English issue text is shown verbatim (DF-008-F004). Shop availability (closed or busy) is not checked at prepare; it is checked at confirm (DF-008-E017). |
| Screens | UI-056, UI-053 |
| Rules | DR-060, DR-062, DR-154 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E004, DF-008-E005, DF-008-E006, DF-008-E015, DF-008-E017 |
| Findings | DF-008-F004; SYS-F013 |
| Outstanding questions | CF-005, Q-002. Design note: CF-005 decides the labels on the address summary, and Q-002 the methods. |

### DS-074 · Confirm Order

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Confirm Order — Confirmed by customer |
| Expected system response (Designed) | Order Summary → Pending Vendor Review • Alternate evidence: Order Summary → Tracking (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Confirm Order* is guarded against a second tap and sends the body with the quote ID, the cart version and an `Idempotency-Key` derived from the user and the body. The server replays an existing order for the same key, re-runs prepare, refuses a shop that is not accepting delivery orders, re-prices and checks the quote, creates the order, reserves stock for 30 minutes, stores the address fields and a four-digit delivery PIN, submits the order to the vendor with a response deadline, and clears the cart. A unique index on user and key closes the race. The app replaces the stack with Order Confirmed: title, the server's message, order reference, status, total, payment method and the delivery address (DF-008-E006, DF-008-E007, DF-008-E009). Order lines use the price stored on the cart line (DF-026-F001). The user ID comes from a query parameter (SYS-F013). |
| Source-derived reading | Partly consistent |
| Next state | Order in PENDING_VENDOR_REVIEW; Order Confirmed; *Done* returns to the dashboard |
| Alternative branches | 409 with a new quote: the summary shows the new price and asks for a second tap. Tracking is reached later from Order Details (*Track order*), not from the confirmation (DF-008-E014). |
| Error scenarios | Implemented: shop closed or busy → 422 with the shop's state, shown as a snackbar; stock reservation failure → error; network failure → snackbar, and a retry reuses the key (DF-008-E006, DF-008-E017). A replay shows the server's "already placed (idempotent replay)" text (DF-008-F005). |
| Screens | UI-053, UI-054, UI-059, UI-146 |
| Rules | DR-062, DR-063 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E006, DF-008-E007, DF-008-E008, DF-008-E009, DF-008-E015, DF-008-E017 |
| Findings | DF-026-F001, DF-008-F005; SYS-F013 |
| Outstanding questions | CF-005, Q-002. Design note: CF-005 decides the payment and delivery labels on the summary and confirmation; UI-054 is a pasted locker screenshot, so the address variant is undesigned. |

### DS-075 · Order request sits with the vendor

| Field | Value |
|---|---|
| Actor | System |
| User action | Order request sits with the vendor — "no response" → "expire (24hr)" • Vendor does not respond |
| Expected system response (Designed) | Pending Vendor Review → off-screen — request expires • Alternate evidence: Tracking → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the deadline is stamped at submission from the live admin configuration by order class. An address order from this app has no appointment, so it is INSTANT, with a default of 15 minutes (30 same-day, 240 scheduled; configurable). Three scheduled jobs move overdue orders to TIMED_OUT. Only the delivery-flow job (default every 5 minutes) releases stock and sends the customer the *Order expired* push; the job that runs every minute does neither (DF-008-E010, DF-007-F004). The CMS snapshot edits a *Response deadline (hours)* field that the resolver does not read. |
| Source-derived reading | Partly consistent |
| Next state | TIMED_OUT |
| Alternative branches | The vendor accepts (DS-077) or rejects (DS-076) before the deadline. |
| Error scenarios | Implemented: the expiry notice is usually not sent, because the one-minute job reaches the order first (DF-007-F004). |
| Screens | UI-054, UI-059 |
| Rules | DR-064 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E010 |
| Findings | DF-007-F004 |
| Outstanding questions | Q-007 (text only; not linked to DF-008). Design note: the 24-hour window is open for each kind of shop order (Q-007, named on DR-064; not linked to this flow), and the customer notice on expiry is not designed. |

### DS-076 · Vendor rejects

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Vendor rejects — "reject" • Vendor rejects |
| Expected system response (Designed) | Pending Vendor Review → off-screen — notification with the rejection reason • Alternate evidence: Tracking → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the server checks that the caller owns the order's store, takes the reason (or the notes, or a default text), records the history, sets REJECTED, stores the reason, releases the holds and sends the customer *Order rejected* with "Reason: …" appended. The vendor app sends the fixed note "Reject" and no reason, so the customer reads "Reason: Reject" (DF-009 territory). Order Details does not show the stored reason (DF-008-E011). |
| Source-derived reading | Partly consistent |
| Next state | REJECTED; push to the customer |
| Alternative branches | None for the customer. |
| Error scenarios | Implemented: a reject outside PENDING_VENDOR_REVIEW, IN_REVIEW or NEGOTIATING is refused. |
| Screens | UI-054, UI-059 |
| Rules | DR-065 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E011 |
| Findings | — (the fixed reject note is a vendor-side defect for DF-009) |
| Outstanding questions | Design note: the handoff anchor (canvas annotation and DR-065) is clear, and the linked Q and CF concern payment and eligibility, not rejection. |

### DS-077 · Vendor accepts

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Vendor accepts — "accept". variant node `4525:1087`. A second arrow (Arrow 123 `4525:576`) leaves the same branch and ends on empty canvas • CliQ branch |
| Expected system response (Designed) | Pending Vendor Review → Order Approved • Alternate evidence: Tracking → Order Approved (Canvas annotation) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: for a transfer order, accept is refused until the vendor has payable details; the order becomes VENDOR_ACCEPTED with a payment deadline equal to the vendor's window, and the customer gets *payment required*. A cash order goes straight to CONFIRMED. On Order Details, *Complete Payment* opens the payment page. The server checks the owner and returns the vendor name, amount, bank name, account name, full IBAN, CliQ number, a reference "Order#<number>", the deadline and the last rejection. The page offers copy buttons, an exact-amount warning, a countdown and a receipt upload from camera or gallery. The file goes to the generic upload in the `docs` folder, then its URL is registered as the proof; the order moves to *Payment Under Review* (DF-008-E012, DF-008-E013, DF-008-E014). |
| Source-derived reading | Consistent |
| Next state | Order Approved and payment page (UI-058); after upload, Payment Under Review (UI-065) |
| Alternative branches | Cash on Delivery: CONFIRMED with no payment step (DR-067). The vendor requests a new proof: banner with the reason and *Upload new proof*. The deadline passes without a proof: CANCELLED with a push to both parties (DF-008-E012). |
| Error scenarios | Implemented: no payable details → the payment page explains it and shows no upload. A proof rejected after the deadline cannot be replaced, and the order is cancelled (DF-008-F001). Any URL is accepted as a proof (DF-008-F002). Receipts are publicly served (SYS-F014). Payout details are read live at view time (SYS-F007, SYS-F008). |
| Screens | UI-054, UI-058, UI-059, UI-154, UI-146 |
| Rules | DR-066, DR-067, DR-154, DR-155, DR-156, DR-069 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E012, DF-008-E013, DF-008-E014 |
| Findings | DF-008-F001, DF-008-F002; SYS-F007, SYS-F008, SYS-F014 |
| Outstanding questions | Q-002, CF-019. Design note: Q-002 decides the credentials and instructions on the transfer screen and the payment window; the purpose of UI-154 (subscription wording) and of the arrow that ends on empty canvas is unclear. |

### DS-211 · Choose Fast Delivery or locker delivery

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose Fast Delivery or locker delivery — Reel detail variant |
| Expected system response (Designed) | Reel product details with Fast Delivery → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The flow sits behind sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: no Fast Delivery label or option exists. A code comment records that the "Fast Delivery" filler chip was removed because no product declares a delivery speed. `OrderType.EXPRESS` exists but nothing assigns it. A search of the app, translations, backend and CMS found no Fast Delivery path (DF-008-E016). The only delivery choices are on the checkout sheet (locker or address). |
| Source-derived reading | Not implemented |
| Next state | Not applicable |
| Alternative branches | The address path (DS-070) is the nearest implemented equivalent. |
| Error scenarios | None. |
| Screens | UI-198 |
| Rules | DR-195 |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-008-E016 |
| Findings | — (deliberate removal pending a product decision; see DF-008-R02) |
| Outstanding questions | Q-006, CF-018. Design note: Q-006 and CF-018 decide when a customer without a locker may choose Fast Delivery, and whether it differs from address delivery. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-181 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-008-E001 | Source-derived: the Smart Shop help topic has a purpose, a needs list and six steps, in both languages. Its payment text depends on Q-002. The designed ten steps cannot be compared (D06). |
| DS-182 | UI-049 | Design 4446:306 | "Cart": items, Sub-total, VAT, Shipping fee, Total. Go To Checkout / Send As Gift: Primary screen | Approve | Unverified | Partially Collected | DF-008-E001 | Source-derived: lines with quantities, a footer with sub-total, VAT and percentage, shipping fee and total, and both buttons. The fee basis is open (Q-016 on DR-055). |
| DS-182 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-008-E001 | As at DS-181. The help step "Open your cart and tap Go To Checkout" matches the source path. |
| DS-070 | UI-050 | Design 4500:313 | "Choose Delivery Method" — Deliver to My Locker / Deliver to an Address: State variant (sheet) | Notes only | Unverified | Partially Collected | DF-008-E002 | Source-derived: a bottom sheet with both options; locker preselected. The address option is always offered (Q-006, CF-018). |
| DS-070 | UI-055 | Design 4500:506 | "Select Delivery Address": pin, address details — Save & Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E003 | Source-derived: map with draggable pin and search, address line, building or landmark, optional apartment, description asking for a phone number. No length limit (DF-008-F003). Required fields are open (Q-006). |
| DS-070 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-008-E001 | The help names *Deliver to an Address* and "set the address". |
| DS-071 | UI-055 | Design 4500:506 | "Select Delivery Address": pin, address details — Save & Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E003, DF-008-E004 | Source-derived: *Save & Continue* requires the address line only; the area is checked later (DF-008-F004). |
| DS-071 | UI-056 | Design 4516:407 | "Choose Payment Method": Cash on Delivery / CliQ / Bank Transfer — Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E005 | Source-derived: two cards, Cash on Delivery and *CliQ / Bank Transfer*. Whether the design shows two or three options cannot be checked (D06); the title can be read either way (CF-019). |
| DS-072 | UI-056 | Design 4516:407 | "Choose Payment Method": Cash on Delivery / CliQ / Bank Transfer — Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E005 | Source-derived: selecting the transfer card shows the process card. |
| DS-072 | UI-057 | Design 4525:625 | Same screen with "Payment Process" steps expanded: State variant | Notes only | Unverified | Partially Collected | DF-008-E005 | Source-derived: five steps that cover the six stages of DR-061. Content depends on Q-002. |
| DS-073 | UI-056 | Design 4516:407 | "Choose Payment Method": Cash on Delivery / CliQ / Bank Transfer — Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E005 | Source-derived: *Continue* is enabled once a method is chosen; the choice is remembered. Footer claims "Your information is secure and encrypted" (see SYS-F001). |
| DS-073 | UI-053 | Design 4461:465 | "Order Summary … Please review your order before confirming." — Confirm Order: Primary screen | Reject | Unverified | Partially Collected | DF-008-E006 | Source-derived: items, vendor, *Home Delivery*, the address card (location, building, apartment, "Sent out as soon as the store has it ready"), the payment method and the server breakdown. The description and phone are not shown. Labels are open (CF-005). |
| DS-074 | UI-053 | Design 4461:465 | "Order Summary … Please review your order before confirming." — Confirm Order: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E006, DF-008-E017 | Source-derived: *Confirm Order* with a price-changed notice on 409 and a snackbar for other errors. |
| DS-074 | UI-054 | Design 4447:518 | "Order Confirmed": Order ID, "Pending Vendor Review", total, payment method, locker details, Access code — Done: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-008-E009 | Source-derived: the address variant shows the order reference, status, total, payment method and a delivery-address card, with no locker block. The body is the server's English message (DF-008-F005). The design image is a locker screenshot (CF-005). |
| DS-074 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-008-E014 | Source-derived: tracking opens from Order Details (*Track order*), not from the confirmation. The tracking screen belongs to the delivery flows. |
| DS-074 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-008-E001 | The help step "review the summary, and confirm the order" matches. |
| DS-075 | UI-054 | Design 4447:518 | "Order Confirmed": Order ID, "Pending Vendor Review", total, payment method, locker details, Access code — Done: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-008-E009, DF-008-E010 | The pending status is the state that expires. The window is open (Q-007). |
| DS-075 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-008-E010, DF-008-E014 | Source-derived: expiry appears as a status change; the push is unreliable (DF-007-F004). |
| DS-076 | UI-054 | Design 4447:518 | "Order Confirmed": Order ID, "Pending Vendor Review", total, payment method, locker details, Access code — Done: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-008-E009, DF-008-E011 | The rejection itself is off-screen (push). UI-054 is a locker screenshot (CF-005). |
| DS-076 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-008-E011, DF-008-E014 | Source-derived: Order Details does not show the stored rejection reason. |
| DS-077 | UI-054 | Design 4447:518 | "Order Confirmed": Order ID, "Pending Vendor Review", total, payment method, locker details, Access code — Done: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-008-E009, DF-008-E012 | The pending state before acceptance. |
| DS-077 | UI-058 | Design 4525:747 | "Order Approved": vendor payment details incl. CliQ Number and reference. upload receipt. Submit Payment Proof: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E012, DF-008-E013 | Source-derived: vendor and amount, bank name, account name, full IBAN, CliQ number, reference with a helper text, exact-amount warning, countdown, receipt upload and *Submit Payment Proof*. Credentials and window are open (Q-002). |
| DS-077 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-008-E012, DF-008-E014 | Source-derived: Order Details shows *Complete Payment* (or *Upload new proof*) beside *Track order*. |
| DS-077 | UI-154 | Design 4525:1087 | Approved order with subscription wording: State variant | Notes only | Unverified | Partially Collected | DF-008-E012 | No subscription wording exists on the shop payment page. Whether UI-154 belongs to this flow is unclear. |
| DS-077 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Notes only | Unverified | Partially Collected | DF-008-E001 | The help's last step describes *Complete Payment* and the receipt upload. It does not mention the delivery PIN (DR-069). |
| DS-211 | UI-198 | Sites 1833:846 | Reel product details with Fast Delivery: Screen | Notes only | Missing | Verified | DF-008-E016 | Completed search: the reel details exist without any Fast Delivery element; the chip was removed. Eligibility is open (Q-006, CF-018). |
| — | UI-051 | Design 4497:326 | "You don't have a locker yet" — Buy a Locker: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E002 | Source-derived: shown when the locker option finds no location; benefits list, *Buy a Locker*, *Back*. It offers no switch to address delivery (CF-018). |
| — | UI-065 | Design 4552:574 | "Order Details" — Payment Under Review. "Payment Proof Uploaded … Review": State variant | Notes only | Unverified | Partially Collected | DF-008-E014, DF-008-E020 | No DF-008 step; vendor view stepped in DF-009. Source-derived: the chip reads *Payment Under Review* while a proof is pending. |
| — | UI-066 | Design 4552:706 | "Payment Proof Review" — Verify Payment / Request Re-upload: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009. Confirm and reject endpoints exist and check the store owner. |
| — | UI-069 | Design 4565:559 | "Payment Verified!" — Start Preparing Order / Done: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009. Confirm moves the order to CONFIRMED. |
| — | UI-075 | Design 4570:559 | Package QR label: order, package code, Print Label / Download QR / Continue, with the reminder text: Modal | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009. Package-label endpoints exist in the API client. |
| — | UI-067 | Design 4607:2211 | "Reason for Re-upload": free text, four common reasons, Submit: Modal | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009. The four reasons exist as codes and texts. A late request strands the customer (DF-008-F001). |
| — | UI-074 | Design 4630:1921 | "Order Details" — Preparing. Ready For Delivery: State variant | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009. |
| — | UI-072 | Design 4630:2655 | "Order Details" — Confirmed. Start Preparing: State variant | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009. |
| — | UI-077 | Design 4630:2336 | "Order Details" — Ready For Delivery. "Assign a Captine": State variant | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009. |
| — | UI-078 | Design 4570:2555 | "Assign Captain": captain list with Available / Busy / Offline: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009 and the captain flows. |
| — | UI-079 | Design 4570:2035, Design 5132:1352 | "Captain Assigned!" — captain, vehicle, ETA, tracking number: Primary screen | Notes only | Unverified | Partially Collected | DF-008-E020 | No DF-008 step; DF-009 and the captain flows. |
| — | UI-158 | Sites 30:6312 | Shopping cart: Screen | Notes only | Unverified | Partially Collected | DF-008-E001 | Sites variant of the cart; the app's cart is assessed at UI-049 and in DF-026. |
| — | UI-159 | Sites 40:507 | Locker pickup scheduling: Screen | Notes only | Unverified | Partially Collected | DF-008-E002 | Locker branch (Select Locker), assessed in DF-007. |
| — | UI-164 | Sites 95:2275 | Store items search: Screen | Notes only | Unverified | Partially Collected | DF-008-E001 | An app search screen exists; whether it covers store items search was not traced. Catalogue browsing belongs to DF-026. |
| — | UI-174 | Sites 453:864 | Smart Shops: Screen | Notes only | Unverified | Partially Collected | DF-008-E001 | The help names *Smart Shops* in the menu; a shop screen exists. Browsing belongs to DF-026. |
| — | UI-194 | Sites 1528:674 | Locker unavailable at checkout: Status or form state | Notes only | Unverified | Partially Collected | DF-008-E019 | Source-derived: the cart has no locker-availability state; the locker branch shows the no-locker gate or a no-subscription message. Open under CF-018. |
| — | UI-197 | Sites 1830:977 | Product size and color choices: State / layout variant | Notes only | Unverified | Partially Collected | DF-008-E001 | Source-derived: colour and size selectors in the reel and product details; *Add to Cart* asks for a choice first. Assessed in DF-026. |

### Screen observations

No build 19 screenshot of this flow exists. All notes above are source-derived. No visual equivalence with Figma is claimed (D06).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-056 · The checkout chooser offers delivery to a smart locker or to an address.

| Field | Value |
|---|---|
| Requirement | The checkout chooser offers delivery to a smart locker or to an address. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer selects Go To Checkout |
| Enforced at | Flutter: delivery-method sheet |
| Implementation behaviour | Implemented: two options, locker preselected. The address option has no eligibility check (DF-008-E002). |
| User-facing behaviour | *Deliver to My Locker* and *Deliver to an Address*, each with a subtitle |
| Exceptions | Gifts do not reach this sheet (gift flow, locker only) |
| Consistency | Consistent with the rule text |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E002 |
| Rationale | Who may use the address option is open under Q-006 and CF-018. |
| Findings | — |

### DR-057 · Choosing locker delivery without owning a locker leads to a prompt to buy one.

| Field | Value |
|---|---|
| Requirement | Choosing locker delivery without owning a locker leads to a prompt to buy one. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Customer; when Customer chooses locker delivery without owning a locker |
| Enforced at | Flutter: delivery-method sheet and no-locker gate |
| Implementation behaviour | Implemented: the locker option loads the locker dashboard; with no available location, the no-locker gate opens with *Buy a Locker* (DF-008-E002). |
| User-facing behaviour | "You don't have a locker yet" with benefits, *Buy a Locker* and *Back* |
| Exceptions | Flow-level only in DF-008; the locker branch is assessed in DF-007 |
| Consistency | Consistent; the gate offers no switch to address delivery |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E002 |
| Rationale | Q-006 asks when someone without a locker may switch to address delivery; CF-018 is open. |
| Findings | — |

### DR-059 · Address delivery asks the customer to set a map pin and provide building or landmark.

| Field | Value |
|---|---|
| Requirement | Address delivery asks the customer to set a map pin and provide building or landmark. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Address delivery / Address selected |
| Enforced at | Flutter: Select Delivery Address; Backend: prepare (coordinates and address only) |
| Implementation behaviour | Implemented: the pin and its address text are required by the app and the server. Building or landmark is asked for, labelled without *(Optional)*, but neither layer requires it (DF-008-E003, DF-008-E004). |
| User-facing behaviour | Map with a draggable pin; *Building / Landmark* field with an example hint |
| Exceptions | Failed reverse geocoding: the coordinates become the address text |
| Consistency | Partly consistent: the field is asked for, not enforced |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E003, DF-008-E004 |
| Rationale | Q-006 asks which address fields must be supplied for each area. |
| Findings | — |

### DR-060 · The shop checkout offers Cash on Delivery and CliQ / Bank Transfer, paid directly to the vendor.

| Field | Value |
|---|---|
| Requirement | The shop checkout offers Cash on Delivery and CliQ / Bank Transfer, paid directly to the vendor. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer reaches payment-method selection |
| Enforced at | Flutter: Choose Payment Method; Backend: prepare (COD or BANK_TRANSFER only; no COD for lockers) |
| Implementation behaviour | Implemented: Cash on Delivery (address only) and one *CliQ / Bank Transfer* option; the server accepts only those two methods (DF-008-E005). |
| User-facing behaviour | Two cards and an *Important* note: "Payments are made directly to the vendor." |
| Exceptions | Locker orders: cash shown disabled with the reason |
| Consistency | Consistent with the rule text |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E005 |
| Rationale | Q-002 (methods per destination and vendor) and CF-019 are open. |
| Findings | — |

### DR-061 · The payment process is explained in steps: submit, wait for approval, receive payment details, pay and upload a clear receipt, vendor verifies, order prepared.

| Field | Value |
|---|---|
| Requirement | The payment process is explained in steps: submit, wait for approval, receive payment details, pay and upload a clear receipt, vendor verifies, order prepared. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer opens transfer instructions |
| Enforced at | Flutter: payment process card |
| Implementation behaviour | Implemented: five steps; the last says that the order is prepared once the vendor verifies the payment (DF-008-E005). |
| User-facing behaviour | A numbered card under the transfer option |
| Exceptions | Not shown for cash |
| Consistency | Consistent: the six stages appear in five steps |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E005 |
| Rationale | The steps depend on the payment model in Q-002. |
| Findings | — |

### DR-062 · Before confirming, the customer reviews items, vendor, delivery method, locker and time, payment method, subtotal, delivery fee and total.

| Field | Value |
|---|---|
| Requirement | Before confirming, the customer reviews items, vendor, delivery method, locker and time, payment method, subtotal, delivery fee and total. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer reviews an order before confirmation |
| Enforced at | Flutter: Order Summary; Backend: prepare quote and checkout re-pricing |
| Implementation behaviour | Implemented: items, vendor, delivery method, address card instead of locker and time, payment method, and the server breakdown (subtotal, sales tax, delivery fee, total). The quote is priced on the stored cart prices (DF-026-F001) (DF-008-E006, DF-008-E008). |
| User-facing behaviour | *Home Delivery*, the address, "Sent out as soon as the store has it ready", the price breakdown and a return-policy note |
| Exceptions | The description and phone are not shown |
| Consistency | Consistent for the address variant, apart from the description |
| Design decision | Reject |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E006, DF-008-E008 |
| Rationale | CF-005 and Q-002 decide the labels an address order shows. |
| Findings | DF-026-F001 |

### DR-063 · A confirmed order shows its ID, status "Pending Vendor Review", total, payment method, and for locker delivery the locker, an access code and the pickup window.

| Field | Value |
|---|---|
| Requirement | A confirmed order shows its ID, status "Pending Vendor Review", total, payment method, and for locker delivery the locker, an access code and the pickup window. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Order placed |
| Enforced at | Flutter: Order Confirmed; Backend: checkout response |
| Implementation behaviour | Implemented: order reference, status through the shared display stage, total, payment method, and for an address order the delivery address (DF-008-E009). |
| User-facing behaviour | *Order Confirmed* title, the server's message, the information card and *Done* |
| Exceptions | Gifts hide the locker credentials from the sender |
| Consistency | Consistent; the body text is the server's English message (DF-008-F005) |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E009 |
| Rationale | CF-005 and Q-002 decide the payment and pickup details per destination. |
| Findings | DF-008-F005 |

### DR-064 · The shop-order annotation specifies expiry after 24 hours without a vendor response.

| Field | Value |
|---|---|
| Requirement | The shop-order annotation specifies expiry after 24 hours without a vendor response. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor Customer; when Vendor has not responded to the submitted shop order |
| Enforced at | Backend: deadline at submission; three scheduled jobs |
| Implementation behaviour | Implemented: the deadline depends on the order class, from live configuration; defaults are 15, 30 and 240 minutes. Code comments still say 24 hours. The CMS snapshot edits an hours field the resolver does not read (DF-008-E010). |
| User-facing behaviour | Status changes to timed out; the push is sent only by one of the three jobs |
| Exceptions | None |
| Consistency | Inconsistent by default; the configured value is unknown |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E010 |
| Rationale | Q-007 (named on the rule; not linked to this flow) asks whether 24 hours applies to every shop order. |
| Findings | DF-007-F004 |

### DR-065 · When the vendor rejects an order, the rejection reason is shown to the customer in a notification.

| Field | Value |
|---|---|
| Requirement | When the vendor rejects an order, the rejection reason is shown to the customer in a notification. |
| Supporting evidence | Handoff: Explicit design text · Business policy · operational notification · Approval pending; actor Vendor and customer; when Vendor rejects |
| Enforced at | Backend: reject workflow and push; Flutter (vendor app): reject action |
| Implementation behaviour | Implemented: the push appends "Reason: …" from the request's reason or notes. The vendor app sends "Reject" as the note (DF-008-E011). |
| User-facing behaviour | "The vendor rejected your order. Reason: Reject" in practice |
| Exceptions | Order Details does not show the reason |
| Consistency | Partly consistent: the channel exists; no real reason is captured (DF-009) |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E011 |
| Rationale | The design is clear. The product decision named on the rule (Q-007, expiry) and the linked Q and CF do not affect it. |
| Findings | — |

### DR-066 · After approval the order payment layout shows vendor bank and CliQ details plus a reference to quote.

| Field | Value |
|---|---|
| Requirement | After approval the order payment layout shows vendor bank and CliQ details plus a reference to quote. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Vendor accepted. CliQ / Bank Transfer |
| Enforced at | Backend: payment instructions (owner and status checked); Flutter: payment page |
| Implementation behaviour | Implemented: bank name, account name, full IBAN, CliQ number and the reference "Order#<number>", read live from the vendor's active payout record (DF-008-E012). |
| User-facing behaviour | Copyable rows and a helper text for the reference |
| Exceptions | No payable details: a notice and no upload |
| Consistency | Consistent; the details can change after acceptance (SYS-F007) |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E012 |
| Rationale | Q-002 asks which credentials and instructions belong on the transfer screen. |
| Findings | SYS-F007, SYS-F008 |

### DR-067 · Canvas legend: Cash on Delivery → "Order Confirmed and approved". Online Payment → "Upload Payment Proof".

| Field | Value |
|---|---|
| Requirement | Canvas legend: Cash on Delivery → "Order Confirmed and approved". Online Payment → "Upload Payment Proof". |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor and customer; when Payment method |
| Enforced at | Backend: vendor accept |
| Implementation behaviour | Implemented: accept moves a cash order to CONFIRMED and a transfer order to VENDOR_ACCEPTED with a payment deadline (DF-008-E012). |
| User-facing behaviour | Transfer: *Complete Payment* on Order Details. The app calls the method *CliQ / Bank Transfer*, not *Online Payment*. |
| Exceptions | None |
| Consistency | Consistent in behaviour; the label differs (CF-005) |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E012 |
| Rationale | Q-002 and CF-005 decide the method names and labels. |
| Findings | — |

### DR-074 · After upload, the order displays Payment Under Review and remains in Pending.

| Field | Value |
|---|---|
| Requirement | After upload, the order displays Payment Under Review and remains in Pending. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor; when Customer has uploaded transfer proof |
| Enforced at | Backend: proof upload; Flutter: Order Details chip |
| Implementation behaviour | Implemented: the payment status becomes PAYMENT_VERIFICATION_PENDING and the order stays VENDOR_ACCEPTED; the chip reads *Payment Under Review* (DF-008-E012, DF-008-E014). |
| User-facing behaviour | *Payment Under Review* chip and status label |
| Exceptions | Flow-level only in DF-008; the vendor view is in DF-009 |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E012, DF-008-E014 |
| Rationale | The vendor-side states are decided in DF-009 (Q-003 named on the rule; not linked here). |
| Findings | — |

### DR-076 · The compact re-upload form offers Submit. The full-page version offers Reject Payment.

| Field | Value |
|---|---|
| Requirement | The compact re-upload form offers Submit. The full-page version offers Reject Payment. |
| Supporting evidence | Handoff: Uncertain interpretation · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Evidence needs correction |
| Enforced at | Vendor app and proof reject endpoint (DF-009) |
| Implementation behaviour | Implemented: a reject endpoint takes a reason code and a note (DF-008-E020). The vendor form was not traced here. |
| User-facing behaviour | Not traced in this flow |
| Exceptions | Flow-level only in DF-008 |
| Consistency | Not traced |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E020 |
| Rationale | The handoff marks the interpretation uncertain, and the vendor form belongs to DF-009. |
| Findings | — |

### DR-079 · "Start Preparing" changes the status to Preparing and moves the order to the Preparing card.

| Field | Value |
|---|---|
| Requirement | "Start Preparing" changes the status to Preparing and moves the order to the Preparing card. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor Vendor; when Order Confirmed / Confirmed |
| Enforced at | Backend: vendor prepare endpoint (DF-009) |
| Implementation behaviour | Implemented: a prepare endpoint exists with the acting user from the token (DF-008-E020). Not traced further here. |
| User-facing behaviour | Not traced in this flow |
| Exceptions | Flow-level only in DF-008 |
| Consistency | Not traced |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E020 |
| Rationale | Vendor preparation is stepped and decided in DF-009. |
| Findings | — |

### DR-080 · On "Ready For Delivery" the vendor is told to print or download the package QR code and that it must be placed on the package to complete dispatch.

| Field | Value |
|---|---|
| Requirement | On "Ready For Delivery" the vendor is told to print or download the package QR code and that it must be placed on the package to complete dispatch. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Vendor; when Ready For Delivery pressed / Preparing |
| Enforced at | Backend and vendor app (DF-009) |
| Implementation behaviour | Implemented: ready and package-label endpoints exist (DF-008-E020). Not traced further here. |
| User-facing behaviour | Not traced in this flow |
| Exceptions | Flow-level only in DF-008 |
| Consistency | Not traced |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E020 |
| Rationale | Dispatch is stepped and decided in DF-009 (Q-005 and Q-007 named on the rule; not linked here). |
| Findings | — |

### DR-152 · Apartment and floor are optional in the address form.

| Field | Value |
|---|---|
| Requirement | Apartment and floor are optional in the address form. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Address delivery |
| Enforced at | Flutter: label and blank-to-null; Backend: optional field |
| Implementation behaviour | Implemented: *Apartment / Floor (Optional)*; a blank value is sent as null; the server stores it if present (DF-008-E003, DF-008-E004). |
| User-facing behaviour | Optional field with an example hint |
| Exceptions | None |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E003, DF-008-E004 |
| Rationale | Q-006 asks which address fields must be supplied for each area; the answer could change this rule. |
| Findings | — |

### DR-153 · The address description field shows an 80-character limit.

| Field | Value |
|---|---|
| Requirement | The address description field shows an 80-character limit. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Address delivery |
| Enforced at | Not enforced in any layer |
| Implementation behaviour | Implemented: a four-line field with no `maxLength`, counter or formatter; no size limit on the request; a TEXT column (DF-008-E003, DF-008-E004). |
| User-facing behaviour | No limit or counter. The label asks for a reachable phone number and notes (Trello #499). |
| Exceptions | None |
| Consistency | Inconsistent |
| Design decision | Approve |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-008-E003, DF-008-E004 |
| Rationale | Design: Q-006 asks what feedback customers see when they exceed the limit. Implementation: an exact citation shows no limit in any layer (basis source-derived; build 19 equivalence unproven; confidence Medium). |
| Findings | DF-008-F003 |

### DR-154 · The transfer instructions say vendor payment details appear after vendor approval.

| Field | Value |
|---|---|
| Requirement | The transfer instructions say vendor payment details appear after vendor approval. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer selects CliQ or bank transfer |
| Enforced at | Flutter: method note and process steps; Backend: instructions refused before VENDOR_ACCEPTED |
| Implementation behaviour | Implemented: "Payment details will be shown after the vendor approves your order." The server returns the details only after acceptance (DF-008-E005, DF-008-E012). |
| User-facing behaviour | Highlighted note on the transfer card |
| Exceptions | None |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E005, DF-008-E012 |
| Rationale | Q-002 asks which checkout branches show transfer details. |
| Findings | — |

### DR-155 · The transfer instructions request the exact amount and an uploaded receipt.

| Field | Value |
|---|---|
| Requirement | The transfer instructions request the exact amount and an uploaded receipt. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Vendor has approved a transfer order |
| Enforced at | Flutter: payment page; Backend: proof upload |
| Implementation behaviour | Implemented: an exact-amount warning, a receipt picked from camera or gallery (image quality 82), the generic upload (images and documents allowed, 5 MB default, no content-type check), then any URL is registered as the proof (DF-008-E012, DF-008-E013). |
| User-facing behaviour | Warning, upload box, *Submit Payment Proof* |
| Exceptions | Uploads refused after the deadline |
| Consistency | Consistent in what is asked; the amount is not checked |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E012, DF-008-E013 |
| Rationale | Q-002 asks which proof formats and amount checks apply to a shop order. |
| Findings | DF-008-F001, DF-008-F002; SYS-F014 |

### DR-156 · Vendor verification is shown before order preparation.

| Field | Value |
|---|---|
| Requirement | Vendor verification is shown before order preparation. |
| Supporting evidence | Handoff: Depicted example · Business policy · service behavior · Approval pending; actor Vendor; when Vendor reviews customer transfer proof before preparation |
| Enforced at | Backend: proof confirm (store owner) |
| Implementation behaviour | Implemented: confirming a proof sets the payment as confirmed and the order to CONFIRMED, then pushes *Payment confirmed* (DF-008-E012, DF-008-E020). |
| User-facing behaviour | Step 5 of the process card; push to the customer |
| Exceptions | The vendor, not operations, verifies |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E012, DF-008-E020 |
| Rationale | Q-002 decides what makes a shop order paid (Q-003 named on the rule; not linked here). |
| Findings | — |

### DR-160 · A blurry receipt is a listed re-upload reason.

| Field | Value |
|---|---|
| Requirement | A blurry receipt is a listed re-upload reason. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Vendor requests new proof |
| Enforced at | Backend reason code; Flutter customer banner |
| Implementation behaviour | Implemented: "Receipt image is blurry" exists as a reason; the customer's payment page and Order Details show the reason label and note (DF-008-E012, DF-008-E020). |
| User-facing behaviour | Re-upload banner with the reason |
| Exceptions | Flow-level only in DF-008 |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E012, DF-008-E020 |
| Rationale | The vendor form is decided in DF-009. |
| Findings | DF-008-F001 |

### DR-161 · Missing transfer reference, an incorrect amount and wrong/incomplete proof are listed reasons.

| Field | Value |
|---|---|
| Requirement | Missing transfer reference, an incorrect amount and wrong/incomplete proof are listed reasons. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Vendor requests new proof |
| Enforced at | Backend reason codes; Flutter texts |
| Implementation behaviour | Implemented: the three reasons exist with texts (DF-008-E020). |
| User-facing behaviour | Reason label on the customer's banner |
| Exceptions | Flow-level only in DF-008 |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E020 |
| Rationale | The vendor form is decided in DF-009. |
| Findings | — |

### DR-187 · “Add to Cart” adds the selected item to the cart.

| Field | Value |
|---|---|
| Requirement | “Add to Cart” adds the selected item to the cart. |
| Supporting evidence | Handoff: Explicit design text · Policy described in design · Approval pending; actor Customer; when Customer chooses Add to Cart |
| Enforced at | Flutter: reel sheet and bloc; Backend: cart service |
| Implementation behaviour | Implemented: the selected variant is added with quantity and the current price; an out-of-stock variant is refused; options are asked for first (DF-008-E001). |
| User-facing behaviour | Cart badge updates |
| Exceptions | A cart from another shop goes through the clear-and-add path (DF-026) |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E001 |
| Rationale | The rule is clear. The decision named on it concerns the cart total's currency and fee, and the linked Q and CF do not affect adding an item. |
| Findings | — |

### DR-194 · The cart warns to wait until the smart locker becomes available.

| Field | Value |
|---|---|
| Requirement | The cart warns to wait until the smart locker becomes available. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Smart locker is unavailable |
| Enforced at | Not in the cart |
| Implementation behaviour | Implemented: the cart shows only a shop-status line. The locker branch shows the no-locker gate or "You need an active smart locker subscription to check out." (DF-008-E019). |
| User-facing behaviour | No cart warning; the address option stays available |
| Exceptions | Flow-level only in DF-008 |
| Consistency | Inconsistent with the rule text; consistent with offering address delivery |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E019 |
| Rationale | CF-018 and Q-006 decide whether the customer waits or switches to address delivery. |
| Findings | — |

### DR-195 · This variant advertises Fast Delivery to customers without a locker.

| Field | Value |
|---|---|
| Requirement | This variant advertises Fast Delivery to customers without a locker. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Reel detail variant |
| Enforced at | Not implemented |
| Implementation behaviour | Implemented: no Fast Delivery label or option; the chip was removed (DF-008-E016). |
| User-facing behaviour | None |
| Exceptions | None |
| Consistency | Not implemented (completed search) |
| Design decision | Notes only |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-008-E016 |
| Rationale | Q-006 asks when a customer without a locker may choose Fast Delivery. Implementation: completed search across the app, translations, backend and CMS (basis source-derived; confidence Medium). |
| Findings | — (see DF-008-R02) |

### DR-196 · The reel annotation requests white text on dark backgrounds and #24255F on light backgrounds.

| Field | Value |
|---|---|
| Requirement | The reel annotation requests white text on dark backgrounds and #24255F on light backgrounds. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when A product reel displays caption text over its video |
| Enforced at | Flutter: reel overlay |
| Implementation behaviour | Implemented: overlay text is white on a translucent dark pill. A light-background variant in #24255F (the app's primary colour) was not traced (DF-008-E019). |
| User-facing behaviour | Unverified visually |
| Exceptions | Flow-level only in DF-008; reels belong to DF-026 and DF-029 |
| Consistency | Partly traced |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E019 |
| Rationale | The visual result needs screenshots or Figma, and the reel screens are assessed in the catalogue flows. |
| Findings | — |

### DR-069 · The shop instructions direct an address-delivery customer to give the PIN from Order Details to the captain.

| Field | Value |
|---|---|
| Requirement | The shop instructions direct an address-delivery customer to give the PIN from Order Details to the captain. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer and captain; when Captain is delivering an order to an address |
| Enforced at | Backend: PIN minted at checkout and released on the details read only to the buyer while in transit; Flutter: PIN card |
| Implementation behaviour | Implemented: a four-digit PIN from a secure random source; Order Details shows it to the buyer while a home delivery is in transit, with "Share this PIN with your captain at handover" (DF-008-E007, DF-008-E014). The Smart Shop help does not mention it. |
| User-facing behaviour | PIN card on Order Details |
| Exceptions | The unbound order read returns the PIN to any caller (SYS-F013) |
| Consistency | Consistent on Order Details; absent from the help |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E007, DF-008-E014 |
| Rationale | Q-002 asks where the customer obtains the PIN and who handles retry or expiry. |
| Findings | SYS-F013 |

### DR-055 · The cart shows items with quantity, sub-total, VAT (%), shipping fee and total, with "Go To Checkout" and "Send As Gift".

| Field | Value |
|---|---|
| Requirement | The cart shows items with quantity, sub-total, VAT (%), shipping fee and total, with "Go To Checkout" and "Send As Gift". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens the cart |
| Enforced at | Flutter: cart footer; Backend: cart totals |
| Implementation behaviour | Implemented: all elements present; totals from the checkout calculator in JOD with two decimals; the fee is the store's fee or the global setting, free above a threshold (DF-008-E001). |
| User-facing behaviour | Footer and two buttons |
| Exceptions | The fee does not vary by delivery method |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-008-E001 |
| Rationale | The currency and fee calculation is open (the decision named on the rule; Q-016 for the store-wide fee and tax). |
| Findings | DF-026-F001 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Implemented: address orders are taken and paid directly to the vendor. Money risks: orders priced at stale cart prices, paid orders cancelled after a new-proof request, and payout details that can change after acceptance. The commercial rules (methods, windows, fee and tax basis) are not decided. | DF-008-E008, DF-008-E012 | DF-026-F001, DF-008-F001; SYS-F007; DF-008-R01 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Hand-offs from DF-026 and to DF-009 are coherent. Open: address eligibility and Fast Delivery (Q-006, CF-018), labels (CF-005) and the method set (CF-019). Fast Delivery is not implemented. | DF-008-E002, DF-008-E016 | DF-008-R01, DF-008-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | A short wizard with a server-priced summary and a price-changed prompt. Friction: the area is refused only at the summary; server English text appears on errors and on the confirmation; the phone is buried in a free-text note that the summary does not show; the description has no limit; the footer claims encryption while traffic defaults to HTTP. | DF-008-E003, DF-008-E006, DF-008-E009 | DF-008-F003, DF-008-F004, DF-008-F005; SYS-F001; DF-008-R03 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strengths: a signed server quote, an idempotency key with a unique index, transactional creation and an owner-checked payment gate. Defects: identity from the request on checkout and order reads, stale prices, a deadline that a rejection does not reopen, competing timeout jobs, any URL accepted as a proof, and public receipts. | DF-008-E006, DF-008-E007, DF-008-E012, DF-008-E015 | DF-026-F001 to DF-008-F002; SYS-F013, SYS-F014 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Administrators can extend a payment deadline. Vendor windows are configurable, but the CMS snapshot edits a field the server does not read. Three jobs time orders out, with different side effects. Receipts are verified by vendors with no record of who viewed them. | DF-008-E010, DF-008-E012, DF-008-E013 | DF-007-F004 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Decide one payment and delivery matrix and drive the app copy, server rules and windows from it. Check the area when the pin is set. Collect the phone as its own field. | DF-008-E004, DF-008-E005 | DF-008-R01, DF-008-R03 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. Checkout requires sign-in, and runtime stopped at the sign-in screen (RTB-E014, access boundary only; [RUNTIME.md](../RUNTIME.md) reachability row DF-008). No DF-008 screen was reached. |
| Entry point | DS-181: reels or Smart Shops → *Add to Cart*. DS-182 to DS-074: cart → *Go To Checkout* → *Deliver to an Address*. DS-077 (customer side): Order Details → *Complete Payment*. |
| Evidence still needed | An approved non-production backend. A fictional customer with an e-mail and a cart; a fictional shop with drawn delivery zones and payout details; a fictional vendor account. English and Arabic. Offline and timeout cases. A short configured vendor window, to exercise expiry and a late new-proof request. |

No OBS entries: no build 19 screenshot of this flow exists.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-181 | Figma | Unverified: Figma unavailable (D06); nodes Design 5309:1100 and 5311:1107 kept | — | — | — | — |
| DS-181 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-181 | Flutter | [`onAddToCart` 360_shop_screen.dart:430-437](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/360_shop_screen.dart#L430-L437) | `onAddToCart` | 430-437 | *Add to Cart* on the reel sheet; a product with options opens details first | DF-008-E001 |
| DS-181 | Flutter | [`AddItemToCartEvent` shop360_bloc.dart:185-192](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/bloc/shop360_bloc.dart#L185-L192) | `AddItemToCartEvent` | 185-192 | Out-of-stock refusal, then add | DF-008-E001 |
| DS-181 | API | [`addItemToCart` alababee_api.dart:265-269](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L265-L269) | `addItemToCart` | 265-269 | `POST v1/cart/items` with a `userId` query the server ignores | DF-008-E001 |
| DS-181 | Backend | [`currentPrice` CartService.kt:124-134](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L124-L134) | `currentPrice` | 124-134 | A new line stores the price at add time | DF-008-E008 |
| DS-181 | Backend | [`requireCartOwner` CartController.kt:198-210](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/cart/CartController.kt#L198-L210) | `requireCartOwner` | 198-210 | Cart owner from the token; the comment records the fixed cart IDOR | DF-008-E001 |
| DS-181 | Flutter | [`FeatureHelpTopic.smartShop` feature_help_button.dart:42](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/feature_help_button.dart#L42) | `FeatureHelpTopic.smartShop` | 42 | Smart Shop help topic | DF-008-E001 |
| DS-181 | Flutter | [`feature_help_smart_shop_steps` en.json:1221-1224](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1221-L1224) | `feature_help_smart_shop_steps` | 1221-1224 | Help: six steps and the payment methods; no PIN | DF-008-E001 |
| DS-182 | Flutter | [`CartFooter` cart_screen.dart:90-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L90-L98) | `CartFooter` | 90-98 | Sub-total, VAT and percentage, shipping fee, total | DF-008-E001 |
| DS-182 | Flutter | [`VendorAvailabilityLoader` cart_screen.dart:58-63](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L58-L63) | `VendorAvailabilityLoader` | 58-63 | Shop-status line; no locker warning | DF-008-E019 |
| DS-182 | Flutter | [`showChooseDeliveryMethodSheet` cart_screen.dart:150-156](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L150-L156) | `showChooseDeliveryMethodSheet` | 150-156 | *Go To Checkout* opens the delivery sheet | DF-008-E001 |
| DS-182 | Flutter | [`openGiftIntroAndShopFlow` cart_screen.dart:157-182](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L157-L182) | `openGiftIntroAndShopFlow` | 157-182 | *Send As Gift* opens the gift flow | DF-008-E018 |
| DS-182 | API | [`loadCart` alababee_api.dart:271-272](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L271-L272) | `loadCart` | 271-272 | `GET v1/cart` | DF-008-E001 |
| DS-182 | Backend | [`toDto` CartService.kt:562-612](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L562-L612) | `toDto` | 562-612 | Totals from the checkout calculator, on stored line prices, in JOD | DF-008-E001 |
| DS-182 | DB | Unverified: `carts` and `cart_items` are not created by Flyway (SYS-F003) | — | — | — | — |
| DS-070 | Figma | Unverified: Figma unavailable (D06); nodes Design 4500:313 and 4500:506 kept | — | — | — | — |
| DS-070 | APK | Not observed: runtime stopped at sign-in (RTB-E014) | — | — | Access boundary only | — |
| DS-070 | Flutter | [`_onAddressOptionTap` choose_delivery_method_sheet.dart:234-243](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L234-L243) | `_onAddressOptionTap` | 234-243 | Address option with a HOME_ADDRESS draft; no eligibility check | DF-008-E002 |
| DS-070 | Flutter | [`_onLockerOptionTap` choose_delivery_method_sheet.dart:196-232](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L196-L232) | `_onLockerOptionTap` | 196-232 | No locker location → no-locker gate | DF-008-E002 |
| DS-070 | Flutter | [`_reverseGeocode` select_delivery_address_screen.dart:73-95](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/select_delivery_address_screen.dart#L73-L95) | `_reverseGeocode` | 73-95 | Pin → address text; coordinates on failure | DF-008-E003 |
| DS-070 | Flutter | [`_centerOnUserLocation` select_delivery_address_screen.dart:118-149](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/select_delivery_address_screen.dart#L118-L149) | `_centerOnUserLocation` | 118-149 | Centres on the device location | DF-008-E003 |
| DS-070 | Flutter | [`_buildMap` select_delivery_address_screen.dart:357-412](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/select_delivery_address_screen.dart#L357-L412) | `_buildMap` | 357-412 | Map tap, draggable pin, search button | DF-008-E003 |
| DS-070 | External | [`GooglePlacesClient` google_places_client.dart:43-79](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/google_places_client.dart#L43-L79) | `GooglePlacesClient` | 43-79 | Places search from the device; the key's source was not inspected | DF-008-E003 |
| DS-070 | External | Unverified: the map SDK and the platform geocoder were not exercised | — | — | — | — |
| DS-071 | Flutter | [`_onSaveAndContinue` select_delivery_address_screen.dart:182-212](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/select_delivery_address_screen.dart#L182-L212) | `_onSaveAndContinue` | 182-212 | Address text required; optional fields; placeholder slot; payment screen | DF-008-E003 |
| DS-071 | Flutter | [`maxLines` select_delivery_address_screen.dart:266-276](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/select_delivery_address_screen.dart#L266-L276) | `maxLines` | 266-276 | Description: four lines, asks for a phone, no limit | DF-008-E003 |
| DS-071 | Flutter | [`_buildTextField` select_delivery_address_screen.dart:553-591](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/select_delivery_address_screen.dart#L553-L591) | `_buildTextField` | 553-591 | No `maxLength` or formatter | DF-008-E003 |
| DS-071 | Flutter | [`homeDeliveryPlaceholderSlot` home_delivery_schedule.dart:16-24](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/home_delivery_schedule.dart#L16-L24) | `homeDeliveryPlaceholderSlot` | 16-24 | Placeholder two hours ahead | DF-008-E003 |
| DS-071 | Backend | [`deliveryDriverNote` CheckoutService.kt:1476-1486](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L1476-L1486) | `deliveryDriverNote` | 1476-1486 | Request fields with no size limits | DF-008-E004 |
| DS-071 | DB | [`delivery_driver_note` V96__delivery_flow_enhancement.sql:12-17](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L12-L17) | `delivery_driver_note` | 12-17 | TEXT column; building 255, apartment 100 characters | DF-008-E004 |
| DS-072 | Figma | Unverified: Figma unavailable (D06); nodes Design 4516:407 and 4525:625 kept | — | — | — | — |
| DS-072 | Flutter | [`_bankTransfer` choose_payment_method_screen.dart:137-150](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L137-L150) | `_bankTransfer` | 137-150 | One *CliQ / Bank Transfer* card; process card only when selected | DF-008-E005 |
| DS-072 | Flutter | [`_buildPaymentProcessCard` choose_payment_method_screen.dart:355-428](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L355-L428) | `_buildPaymentProcessCard` | 355-428 | Five steps | DF-008-E005 |
| DS-072 | Flutter | [`df_step_submit_order` en.json:788-797](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L788-L797) | `df_step_submit_order` | 788-797 | Step wording | DF-008-E005 |
| DS-072 | Flutter | [`df_cliq_note` en.json:611-612](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L611-L612) | `df_cliq_note` | 611-612 | Details after vendor approval | DF-008-E005 |
| DS-073 | Flutter | [`_isCashAllowed` choose_payment_method_screen.dart:40-42](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L40-L42) | `_isCashAllowed` | 40-42 | Cash only for address delivery | DF-008-E005 |
| DS-073 | Flutter | [`_buildMethodCard` choose_payment_method_screen.dart:127-144](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L127-L144) | `_buildMethodCard` | 127-144 | Two method cards | DF-008-E005 |
| DS-073 | Flutter | [`_onContinue` choose_payment_method_screen.dart:198-211](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L198-L211) | `_onContinue` | 198-211 | Saves the preference; opens the summary | DF-008-E005 |
| DS-073 | Flutter | [`_load` checkout_summary_screen.dart:71-121](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L71-L121) | `_load` | 71-121 | Cart and prepare quote | DF-008-E006 |
| DS-073 | Flutter | [`_prepareFailure` checkout_summary_screen.dart:130-141](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L130-L141) | `_prepareFailure` | 130-141 | Server issue text shown verbatim | DF-008-E006 |
| DS-073 | Flutter | [`_checkoutBody` checkout_summary_screen.dart:145-179](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L145-L179) | `_checkoutBody` | 145-179 | Address fields, quote ID, cart version | DF-008-E006 |
| DS-073 | Flutter | [`CheckoutPriceBreakdown` checkout_price_breakdown.dart:12-64](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/checkout_price_breakdown.dart#L12-L64) | `CheckoutPriceBreakdown` | 12-64 | Quote rendered verbatim with two decimals | DF-008-E006 |
| DS-073 | API | [`prepareCheckout` alababee_api.dart:464-468](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L464-L468) | `prepareCheckout` | 464-468 | Prepare with a `userId` query | DF-008-E015 |
| DS-073 | Backend | [`prepareCheckout` EnhancedCheckoutController.kt:50-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/EnhancedCheckoutController.kt#L50-L67) | `prepareCheckout` | 50-67 | User taken from the request parameter | DF-008-E015 |
| DS-073 | Backend | [`prepareCheckout` CheckoutService.kt:553-619](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L553-L619) | `prepareCheckout` | 553-619 | E-mail required; cart; single shop; active store | DF-008-E004 |
| DS-073 | Backend | [`isWithinVendorDeliveryArea` CheckoutService.kt:648-681](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L648-L681) | `isWithinVendorDeliveryArea` | 648-681 | Gift refused; address required; area check | DF-008-E004 |
| DS-073 | Backend | [`coversPoint` VendorDeliveryCoverageService.kt:62-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryCoverageService.kt#L62-L80) | `coversPoint` | 62-80 | Zones, then legacy radius, else everywhere | DF-008-E004 |
| DS-073 | Backend | [`quoteFor` CheckoutQuoteService.kt:29-45](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pricing/quote/CheckoutQuoteService.kt#L29-L45) | `quoteFor` | 29-45 | Quote priced on cart line prices | DF-008-E006 |
| DS-073 | Backend | [`deliveryFeeFor` OrderPricingCalculator.kt:37-77](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pricing/OrderPricingCalculator.kt#L37-L77) | `deliveryFeeFor` | 37-77 | Tax on items only; store fee; free above threshold | DF-008-E006 |
| DS-073 | DB | [`provider_delivery_zones` V133__provider_delivery_zones.sql:20-36](../../local/source/3lababee-new/src/main/resources/db/migration/V133__provider_delivery_zones.sql#L20-L36) | `provider_delivery_zones` | 20-36 | Vendor delivery circles | DF-008-E004 |
| DS-074 | Flutter | [`_onConfirmOrder` checkout_summary_screen.dart:232-290](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L232-L290) | `_onConfirmOrder` | 232-290 | Guard, submit, 409 prompt, error snackbar | DF-008-E006 |
| DS-074 | Flutter | [`_checkoutIdempotencyKey` locker_dashboard_repository_imp.dart:156-164](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/locker_dashboard_repository_imp.dart#L156-L164) | `_checkoutIdempotencyKey` | 156-164 | Key from the user and the body | DF-008-E006 |
| DS-074 | Flutter | [`connectTimeout` network_module.dart:21-22](../../local/source/mobile-codex-release-feedback-20261025/lib/application/di/network_module.dart#L21-L22) | `connectTimeout` | 21-22 | 30-second timeouts | DF-008-E006 |
| DS-074 | API | [`smartCheckout` alababee_api.dart:470-476](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L470-L476) | `smartCheckout` | 470-476 | Checkout with a `userId` query and the key header | DF-008-E015 |
| DS-074 | Backend | [`smartCheckout` EnhancedCheckoutController.kt:109-128](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/EnhancedCheckoutController.kt#L109-L128) | `smartCheckout` | 109-128 | User taken from the request parameter | DF-008-E015 |
| DS-074 | Backend | [`smartCheckoutWithReservation` CheckoutService.kt:100-126](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L100-L126) | `smartCheckoutWithReservation` | 100-126 | Replay by key; prepare | DF-008-E007 |
| DS-074 | Backend | [`requireVendorAcceptsDeliveryOrders` CheckoutService.kt:140-152](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L140-L152) | `requireVendorAcceptsDeliveryOrders` | 140-152 | Availability and quote checks at creation | DF-008-E007 |
| DS-074 | Backend | [`unitPrice` CheckoutService.kt:157-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L157-L176) | `unitPrice` | 157-176 | Order lines at the stored cart price | DF-008-E008 |
| DS-074 | Backend | [`deliveryPin` CheckoutService.kt:296-306](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L296-L306) | `deliveryPin` | 296-306 | Address fields and a four-digit PIN | DF-008-E007 |
| DS-074 | Backend | [`submitToVendor` OrderService.kt:320-343](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L320-L343) | `submitToVendor` | 320-343 | PENDING_VENDOR_REVIEW and the response deadline | DF-008-E007 |
| DS-074 | Backend | [`clearCart` CheckoutService.kt:373-382](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L373-L382) | `clearCart` | 373-382 | Cart cleared after the order | DF-008-E007 |
| DS-074 | Backend | [`nextSteps` CheckoutService.kt:469-498](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L469-L498) | `nextSteps` | 469-498 | Server message and steps for the confirmation | DF-008-E009 |
| DS-074 | DB | [`ux_orders_user_idempotency` V77__order_idempotency_key.sql:8-12](../../local/source/3lababee-new/src/main/resources/db/migration/V77__order_idempotency_key.sql#L8-L12) | `ux_orders_user_idempotency` | 8-12 | One order per user and key | DF-008-E007 |
| DS-074 | DB | [`delivery_pin` V97__captain_execution_phase2.sql:14-16](../../local/source/3lababee-new/src/main/resources/db/migration/V97__captain_execution_phase2.sql#L14-L16) | `delivery_pin` | 14-16 | Handover PIN column | DF-008-E007 |
| DS-074 | DB | Unverified: the `orders` table itself is not created by Flyway (SYS-F003) | — | — | — | — |
| DS-074 | Flutter | [`OrderConfirmedScreen` order_confirmed_screen.dart:17-100](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_confirmed/order_confirmed_screen.dart#L17-L100) | `OrderConfirmedScreen` | 17-100 | Title, server message, status, total | DF-008-E009 |
| DS-074 | Flutter | [`homeDeliveryAddressLine` order_confirmed_display.dart:68-75](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_confirmed/order_confirmed_display.dart#L68-L75) | `homeDeliveryAddressLine` | 68-75 | Address line for a home delivery | DF-008-E009 |
| DS-075 | Backend | [`deadlineFor` VendorApprovalWindowResolver.kt:28-36](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindowResolver.kt#L28-L36) | `deadlineFor` | 28-36 | Deadline from live configuration | DF-008-E010 |
| DS-075 | Backend | [`DEFAULT_INSTANT_MINUTES` VendorApprovalWindow.kt:36-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindow.kt#L36-L38) | `DEFAULT_INSTANT_MINUTES` | 36-38 | Defaults of 15, 30 and 240 minutes | DF-008-E010 |
| DS-075 | Backend | [`classify` VendorApprovalWindow.kt:49-70](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindow.kt#L49-L70) | `classify` | 49-70 | An unscheduled address order is INSTANT | DF-008-E010 |
| DS-075 | Backend | [`expireVendorResponseOne` DeliveryFlowScheduledJobs.kt:87-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt#L87-L104) | `expireVendorResponseOne` | 87-104 | TIMED_OUT, stock released, push | DF-008-E010 |
| DS-075 | Backend | [`checkVendorResponseTimeouts` OrderScheduler.kt:27-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduler.kt#L27-L34) | `checkVendorResponseTimeouts` | 27-34 | Runs every minute | DF-008-E010 |
| DS-075 | Backend | [`handleVendorTimeouts` OrderScheduler.kt:78-100](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduler.kt#L78-L100) | `handleVendorTimeouts` | 78-100 | TIMED_OUT; customer notice commented out | DF-008-E010 |
| DS-075 | Backend | [`processExpiredVendorReviews` OrderScheduledJobs.kt:40-52](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduledJobs.kt#L40-L52) | `processExpiredVendorReviews` | 40-52 | Hourly, behind a feature flag | DF-008-E010 |
| DS-075 | CMS | [`responseDeadlineHours` page.tsx:369-376](../../local/source/3lababee-cms-portal-only/src/app/dashboard/settings/app-configs/page.tsx#L369-L376) | `responseDeadlineHours` | 369-376 | An hours field the resolver does not read | DF-008-E010 |
| DS-076 | Backend | [`vendorRejectOrder` OrderWorkflowService.kt:196-252](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L196-L252) | `vendorRejectOrder` | 196-252 | Store-owner check, reason fallback, REJECTED, push | DF-008-E011 |
| DS-076 | Backend | [`notifyOrderDeliveryFlowEvent` AppPushNotificationService.kt:743-761](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L743-L761) | `notifyOrderDeliveryFlowEvent` | 743-761 | "Reason: …" appended to the body | DF-008-E011 |
| DS-076 | Flutter | [`rejectOrder` order_details_bloc.dart:704-712](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L704-L712) | `rejectOrder` | 704-712 | Vendor app sends the note "Reject" | DF-008-E011 |
| DS-077 | Backend | [`requireVendorCanBePaid` OrderWorkflowService.kt:87-94](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L87-L94) | `requireVendorCanBePaid` | 87-94 | Accept refused without payable details | DF-008-E012 |
| DS-077 | Backend | [`isBankTransferGate` OrderWorkflowService.kt:99-127](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L99-L127) | `isBankTransferGate` | 99-127 | Transfer → VENDOR_ACCEPTED; cash → CONFIRMED | DF-008-E012 |
| DS-077 | Backend | [`paymentDeadlineFor` OrderWorkflowService.kt:153](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L153) | `paymentDeadlineFor` | 153 | Payment deadline set once, at acceptance | DF-008-E012 |
| DS-077 | Backend | [`paymentInstructions` OrderPaymentGateService.kt:56-89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L56-L89) | `paymentInstructions` | 56-89 | Owner check; live payout details; reference | DF-008-E012 |
| DS-077 | Backend | [`uploadProof` OrderPaymentGateService.kt:91-131](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L91-L131) | `uploadProof` | 91-131 | Owner, status, deadline; any URL accepted | DF-008-E012 |
| DS-077 | Backend | [`reject` OrderPaymentGateService.kt:195-226](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L195-L226) | `reject` | 195-226 | New-proof request leaves the deadline unchanged | DF-008-E012 |
| DS-077 | Backend | [`expirePaymentOne` DeliveryFlowScheduledJobs.kt:105-135](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt#L105-L135) | `expirePaymentOne` | 105-135 | Cancels after the deadline when no proof is pending | DF-008-E012 |
| DS-077 | Backend | [`requireUserId` OrderDeliveryFlowControllers.kt:43-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L43-L44) | `requireUserId` | 43-44 | Caller from the token on the payment gate | DF-008-E012 |
| DS-077 | Flutter | [`_paymentInformationCard` order_payment_screen.dart:396-430](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L396-L430) | `_paymentInformationCard` | 396-430 | Bank, account, IBAN, CliQ, reference | DF-008-E012 |
| DS-077 | Flutter | [`_submitProof` order_payment_screen.dart:117-146](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L117-L146) | `_submitProof` | 117-146 | Upload to `docs`, then register the URL | DF-008-E013 |
| DS-077 | Flutter | [`df_complete_payment` action_widget.dart:274-291](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L274-L291) | `df_complete_payment` | 274-291 | *Complete Payment* or *Upload new proof* | DF-008-E012 |
| DS-077 | Backend | [`uploadFiles` FileUploadController.kt:26-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/FileUploadController.kt#L26-L66) | `uploadFiles` | 26-66 | Any authenticated caller; caller-chosen directory | DF-008-E013 |
| DS-077 | Backend | [`persistFile` ImageStorageService.kt:258-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L258-L288) | `persistFile` | 258-288 | Random name under the directory; public URL | DF-008-E013 |
| DS-077 | Backend | [`addResourceHandler` WebMvcConfig.kt:15-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/WebMvcConfig.kt#L15-L26) | `addResourceHandler` | 15-26 | Serves `/uploads/**` from disk | DF-008-E013 |
| DS-077 | DB | [`order_payment_proofs` V96__delivery_flow_enhancement.sql:45-57](../../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L45-L57) | `order_payment_proofs` | 45-57 | Append-only proof rows | DF-008-E013 |
| DS-211 | Figma | Unverified: Figma unavailable (D06); node Sites 1833:846 kept | — | — | — | — |
| DS-211 | Flutter | [`Fast Delivery` product_feature_tags.dart:196-201](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/product_feature_tags.dart#L196-L201) | `Fast Delivery` | 196-201 | The chip was removed | DF-008-E016 |
| DS-211 | Backend | [`EXPRESS` VendorApprovalWindow.kt:8-14](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindow.kt#L8-L14) | `EXPRESS` | 8-14 | The order type exists, but nothing assigns it | DF-008-E016 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Address outside the vendor's area | DS-073 | Validation | Source-derived | Open (Q-006). Proposed (platform practice): refused when the pin is set, in the user's language | Refused only at the summary, after the payment step, with the server's English "Delivery is unavailable for this location."; the translated key exists but is unused | Verified | DF-008-E004 | DF-008-F004 |
| NS-2 Vendor has drawn no zones and has no radius | DS-073 | Configuration | Source-derived | Open (Q-006) | The vendor delivers everywhere (legacy fallback) | Partially Collected | DF-008-E004 | — |
| NS-3 Reverse geocoding fails | DS-070 | External | Source-derived | The customer can still identify the address | The coordinates become the address text; the order proceeds | Partially Collected | DF-008-E003 | — |
| NS-4 Location permission denied | DS-070 | Permission | Source-derived | The customer can still place the pin | The map stays on the default Amman point; pan and search remain | Partially Collected | DF-008-E003 | — |
| NS-5 Description longer than 80 characters | DS-071 | Validation | Source-derived | Designed: an 80-character limit (DR-153) | Accepted in every layer without feedback | Verified | DF-008-E003, DF-008-E004 | DF-008-F003 |
| NS-6 Shop closed or busy at confirm | DS-074 | Availability | Source-derived | The customer is told the shop is not taking orders | Prepare does not check; confirm returns 422 with the shop's state and an English message, shown as a snackbar; nothing is created and the cart is kept | Partially Collected | DF-008-E017 | — |
| NS-7 Store deactivated after items were added | DS-073 | Availability | Source-derived | Checkout is refused | Prepare refuses with "This store is currently unavailable…" (English) | Partially Collected | DF-008-E004 | — |
| NS-8 Out of stock at checkout | DS-073 | Stock | Source-derived | The customer is told which item | Prepare lists "Insufficient stock for …" (English); reservation failure at creation throws | Partially Collected | DF-008-E004, DF-008-E007 | — |
| NS-9 Catalogue price changed since the item was added | DS-074 | Data integrity | Source-derived | Implemented (declared in the code): change applied at checkout or re-confirmed | Order priced at the add-time price; no prompt | Verified | DF-008-E008 | DF-026-F001 |
| NS-10 Cart edited in another session | DS-074 | Concurrency | Source-derived | The customer re-confirms | 409 with the new quote; the summary asks for a second tap | Partially Collected | DF-008-E006 | — |
| NS-11 Double tap or retry after a timeout | DS-074 | Idempotency | Source-derived | One order | Tap guard; the same key replays the order; a unique index covers races. The replay shows "already placed (idempotent replay)" | Partially Collected | DF-008-E006, DF-008-E007 | DF-008-F005 |
| NS-12 Offline or slow network at confirm | DS-074 | Offline | Source-derived | The customer knows whether the order exists | 30-second timeouts and an error snackbar; a retry with the same body replays the order if the first call succeeded | Partially Collected | DF-008-E006 | — |
| NS-13 Address removed mid-checkout | DS-071 | Data hand-off | Not applicable | — | No saved addresses exist; the address lives only in the draft (completed search) | Partially Collected | DF-008-E003 | — |
| NS-14 Gift sent to an address | DS-070 | Branch | Source-derived | Open (Q-006, CF-018) | The server refuses home delivery for gifts; the cart routes gifts through the gift flow | Partially Collected | DF-008-E018 | — |
| NS-15 Account without an e-mail | DS-073 | Precondition | Source-derived | Not designed | Prepare fails with "User email not found in profile", shown verbatim | Partially Collected | DF-008-E004 | — |
| NS-16 Vendor does not respond | DS-075 | Timeout | Source-derived | Designed: the request expires (DR-064) | TIMED_OUT by one of three jobs; the most frequent job sends no push and releases no stock | Verified | DF-008-E010 | DF-007-F004 |
| NS-17 Vendor rejects without a reason | DS-076 | Data quality | Source-derived | Designed: the push carries the reason (DR-065) | The vendor app sends "Reject"; the customer reads "Reason: Reject" | Partially Collected | DF-008-E011 | — (DF-009) |
| NS-18 Vendor has no payout details at accept | DS-077 | Precondition | Source-derived | The order is not stranded | Accept is refused; the order stays pending | Partially Collected | DF-008-E012 | — |
| NS-19 Payout details changed after acceptance | DS-077 | Integrity | Source-derived | Proposed: the customer pays the account shown at acceptance, or is told of a change | The page reads the live record each time | Partially Collected | DF-008-E012 | SYS-F007 |
| NS-20 New proof requested after the payment deadline | DS-077 | State | Source-derived | Implemented (declared in the code): the order stays open for re-upload | Upload is refused and the order is cancelled at the next expiry run | Verified | DF-008-E012 | DF-008-F001 |
| NS-21 Payment window passes without a proof | DS-077 | Timeout | Source-derived | Open (Q-002) | CANCELLED (PAYMENT_EXPIRED); pushes to customer and vendor; stock released | Partially Collected | DF-008-E012 | — |
| NS-22 Proof URL not created by the platform upload | DS-077 | Integrity | Source-derived | Proposed (security baseline): only a file the caller uploaded can be a proof | Any non-empty string is stored as the proof | Verified | DF-008-E012 | DF-008-F002 |
| NS-23 Another account calls prepare, checkout or the order read | DS-073 | Permission | Source-derived | Proposed (security baseline): refused | Accepted with any token, guests included; the order read returns the address and PIN | Verified | DF-008-E015 | SYS-F013 |
| NS-24 Receipt URL fetched without a token | DS-077 | Privacy | Source-derived | Proposed (security baseline): refused | Served publicly under `/uploads/**` | Verified | DF-008-E013 | SYS-F014 |
| NS-25 Older client without a quote ID | DS-074 | Compatibility | Source-derived | The customer confirms the charged total | Priced by the server with no price-changed prompt | Partially Collected | DF-008-E006 | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-008-E001 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/shop_360/360_shop_screen.dart:430-437`; `lib/presentation/screens/shop_360/bloc/shop360_bloc.dart:185-221`; `lib/presentation/screens/shop_360/widget/expandable_color_selector.dart:6`; `lib/presentation/screens/cart/cart_screen.dart:56-110, 140-185`; `lib/data/api_services/alababee_api.dart:265-288`; `lib/presentation/widgets/feature_help_button.dart:42`; `assets/translations/en.json:1221-1224`; `lib/presentation/screens/search/search_screen.dart:13`; `lib/presentation/screens/shop_screen/shop_screen.dart:18`. Backend: `main/shops/services/cart/CartService.kt:562-612`; `main/shops/controller/cart/CartController.kt:198-210` | 2026-12-23 | Yes | DS-181, DS-182, UI-146, UI-049, UI-158, UI-164, UI-174, UI-197, DR-055, DR-187 |
| DF-008-E002 | Source citation | Flutter | Mobile: `lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart:21-28, 50, 111-112, 196-243`; `lib/presentation/screens/checkout_flow/no_locker_gate_screen.dart:13-22, 64-145` | 2026-12-23 | Yes | DS-070, UI-050, UI-051, UI-159, DR-056, DR-057, AC-1 |
| DF-008-E003 | Source citation and search | Flutter, External | Mobile: `lib/presentation/screens/checkout_flow/select_delivery_address_screen.dart:38-40, 57-63, 73-95, 110-167, 182-212, 249-276, 293-298, 357-412, 553-591`; `lib/utils/home_delivery_schedule.dart:16-24`; `lib/presentation/screens/checkout_flow/checkout_draft.dart:1-78`; `lib/utils/google_places_client.dart:43-79`; `assets/translations/en.json:569-570, 588-589, 658, 784-785` (the hint's example phone number is not reproduced). Search of `lib/` for savedAddress, saved_address, UserAddress, addressBook, address_book and `/addresses`: no saved-address screen, model or call | 2026-12-23 | Yes | DS-070, DS-071, UI-055, DR-059, DR-152, DR-153, AC-1, AC-2, DF-008-F003 |
| DF-008-E004 | Source citation and search | Backend, DB | Backend: `main/order/service/CheckoutService.kt:553-619, 648-731, 1061-1071, 1476-1486`; `main/order/deliveryflow/service/VendorDeliveryCoverageService.kt:55-96`. Resources: `db/migration/V96__delivery_flow_enhancement.sql:12-17`; `db/migration/V133__provider_delivery_zones.sql:1-36`. Mobile: `assets/translations/en.json:655`; search of `lib/` for `df_delivery_unavailable_location`: no use | 2026-12-23 | Yes | DS-070, DS-071, DS-073, DR-059, DR-152, DR-153, DF-008-F003, DF-008-F004 |
| DF-008-E005 | Source citation | Flutter, Backend | Mobile: `lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart:18, 40-71, 125-150, 176-183, 198-211, 309-428`; `lib/application/checkout_payment_prefs.dart:12`; `assets/translations/en.json:603, 611-612, 735, 774, 788-797`. Backend: `main/order/service/CheckoutService.kt:621-642` | 2026-12-23 | Yes | DS-071, DS-072, DS-073, UI-056, UI-057, DR-060, DR-061, DR-154, AC-2, AC-3 |
| DF-008-E006 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/checkout_flow/checkout_summary_screen.dart:71-179, 195-226, 232-290, 384-487`; `lib/presentation/widgets/checkout_price_breakdown.dart:12-64`; `lib/data/repository/locker_dashboard_repository_imp.dart:102-164`; `lib/application/di/network_module.dart:21-22`. Backend: `main/order/pricing/quote/CheckoutQuoteService.kt:28-88`; `main/order/pricing/quote/CheckoutQuoteSigner.kt:48-104` (secret from configuration, not opened); `main/order/pricing/quote/CheckoutQuoteExceptionHandler.kt:21-45`; `main/order/pricing/OrderPricingCalculator.kt:17-77`; `main/order/pricing/VendorPricingPolicyResolver.kt:1-44` | 2026-12-23 | Yes | DS-073, DS-074, UI-053, DR-062 |
| DF-008-E007 | Source citation | Backend, DB | Backend: `main/order/controller/EnhancedCheckoutController.kt:44-67, 105-128, 141-158`; `main/order/service/CheckoutService.kt:100-235, 296-312, 373-382`; `main/order/service/OrderService.kt:320-343`. Resources: `db/migration/V77__order_idempotency_key.sql:8-12`; `db/migration/V97__captain_execution_phase2.sql:14-16`; `db/migration/V116__order_delivery_slot_scheduled.sql:1-16` | 2026-12-23 | Yes | DS-074, DR-063, DR-069 |
| DF-008-E008 | Source citation | Backend | Backend: `main/shops/services/cart/CartService.kt:108-134, 430-449, 615-650`; `main/shops/domain/product/entity/Product.kt:357`; `main/order/service/CheckoutService.kt:128-139, 157-176, 683-698, 1180-1218`; `main/order/pricing/quote/CheckoutQuoteService.kt:28-45` | 2026-12-23 | Yes | DS-182, DS-073, DS-074, DR-055, DR-062, DF-026-F001 |
| DF-008-E009 | Source citation and search | Flutter, Backend | Mobile: `lib/presentation/screens/order_confirmed/order_confirmed_screen.dart:17-284`; `lib/presentation/screens/order_confirmed/order_confirmed_display.dart:62-83`; `assets/translations/en.json:1863-1867`. Search: `nextSteps` is parsed but not rendered in `lib/`. Backend: `main/order/service/CheckoutService.kt:440-498, 505-535` | 2026-12-23 | Yes | DS-074, UI-054, DR-063, DF-008-F005 |
| DF-008-E010 | Source citation | Backend, CMS | Backend: `main/order/approval/VendorApprovalWindowResolver.kt:15-50`; `main/order/approval/VendorApprovalWindow.kt:8-14, 36-38, 49-90`; `main/order/service/OrderService.kt:336-343, 1502-1530`; `main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt:20-58, 87-104`; `main/order/service/scheduled/OrderScheduler.kt:27-34, 70-100`; `main/order/service/scheduled/OrderScheduledJobs.kt:40-52`; `main/order/repository/OrdersRepo.kt:201-202, 340-346, 415-422`; `main/notifications/AppPushEventType.kt:100`; `connect/config/service/AppConfigService.kt:139-173`. CMS: `src/app/dashboard/settings/app-configs/page.tsx:369-376` | 2026-12-23 | Yes | DS-075, UI-054, UI-059, DR-064, DF-007-F004 |
| DF-008-E011 | Source citation and search | Flutter, Backend | Backend: `main/order/service/OrderWorkflowService.kt:193-252`; `main/notifications/AppPushNotificationService.kt:743-761`; `main/notifications/AppPushEventType.kt:93`; `main/order/domain/OrdersEntity.kt:472`. Mobile: `lib/presentation/screens/order_details/bloc/order_details_bloc.dart:704-712`; `lib/data/models/requests/accept_order_body/accept_order_body.dart:6-11`. Search: `rejectionReason` is displayed in `lib/` only by the locker tracking card, not by Order Details | 2026-12-23 | Yes | DS-076, DR-065, AC-4 |
| DF-008-E012 | Source citation | Flutter, API, Backend | Backend: `main/order/service/OrderWorkflowService.kt:87-153`; `main/order/deliveryflow/service/OrderPaymentGateService.kt:56-131, 167-233, 235-268`; `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:43-90`; `main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt:105-135`; `main/order/deliveryflow/admin/service/DeliveryAdminActionService.kt:190-198`; `main/notifications/AppPushEventType.kt:94-101`. Mobile: `lib/presentation/screens/checkout_flow/order_payment_screen.dart:33-46, 79-260, 271-560, 733`; `lib/presentation/screens/order_details/widgets/action_widget.dart:274-305`; `lib/data/api_services/alababee_api.dart:483-497` | 2026-12-23 | Yes | DS-077, UI-054, UI-058, UI-059, UI-154, DR-066, DR-067, DR-074, DR-154, DR-155, DR-156, DR-160, DF-008-F001, DF-008-F002 |
| DF-008-E013 | Source citation | Flutter, Backend, DB | Mobile: `lib/presentation/screens/checkout_flow/order_payment_screen.dart:103-146`. Backend: `FileUploadController.kt:26-66`; `main/shops/services/product/ImageStorageService.kt:52-58` (default values not reproduced), `258-288, 324-351`; `main/config/SecurityConfig.kt:200-231`; `main/config/WebMvcConfig.kt:15-26`. Resources: `db/migration/V96__delivery_flow_enhancement.sql:45-57` | 2026-12-23 | Yes | DS-077, UI-058, DR-155, SYS-F014 |
| DF-008-E014 | Source citation | Flutter, Backend | Mobile: `lib/presentation/screens/order_details/order_details_screen.dart:43-50, 126`; `lib/common/enums/order_status.dart:133-152`; `lib/presentation/screens/order_details/widgets/delivery_pin_card.dart:8-15`; `lib/presentation/screens/order_details/widgets/action_widget.dart:274-305`; `assets/translations/en.json:648, 732`. Backend: `main/order/service/OrderService.kt:1209-1250, 1302` | 2026-12-23 | Yes | DS-077, UI-059, UI-065, DR-069, DR-074 |
| DF-008-E015 | Source citation and search | API, Backend, DB | Mobile: `lib/data/api_services/alababee_api.dart:462-476`. Backend: `main/order/controller/EnhancedCheckoutController.kt:50-67, 109-128, 141-158`; `main/order/service/CheckoutService.kt:373-382, 566-589, 1509-1538, 1598-1609`; `main/shops/controller/cart/CartController.kt:198-210`; `main/order/controller/OrderController.kt:45-59, 222-337`; `main/order/service/OrderService.kt:1189-1192, 1209-1226`; `main/order/domain/OrdersEntity.kt:445, 467, 471`; `main/order/deliveryflow/service/OrderPaymentGateService.kt:235-238`; `connect/customers/api/mobile/MobileCustomerController.kt:34-62`. Resources: `db/migration/V19__add_order_number_to_orders.sql:7-16`. Search: no aspect, filter or argument resolver rewrites a `userId` query parameter | 2026-12-23 | Yes | DS-073, DS-074, SYS-F013 |
| DF-008-E016 | Source search and citation | Flutter, Backend, CMS | Mobile: `lib/utils/product_feature_tags.dart:196-201`. Search of `lib/`, `assets/translations/`, the backend Kotlin sources and the CMS `src/` for "fast delivery", "fastDelivery", "fast_delivery" and `EXPRESS`: no Fast Delivery option or label. Backend: `main/order/approval/VendorApprovalWindow.kt:8-14` (`EXPRESS` never assigned) | 2026-12-23 | Yes | DS-211, UI-198, DR-195 |
| DF-008-E017 | Source citation | Flutter, Backend | Backend: `main/order/deliveryflow/exception/VendorAvailabilityExceptions.kt:16-56`; `main/order/service/CheckoutService.kt:892-903`. Mobile: `lib/data/models/responses/delivery_availability/vendor_availability.dart:80-102`; `lib/presentation/screens/checkout_flow/checkout_summary_screen.dart:130-141, 268-288` | 2026-12-23 | Yes | DS-073, DS-074, UI-053 |
| DF-008-E018 | Source citation | Flutter, Backend | Backend: `main/order/service/CheckoutService.kt:625-652`. Mobile: `lib/presentation/screens/cart/cart_screen.dart:157-182`; `lib/presentation/screens/order_confirmed/order_confirmed_display.dart:65-83` | 2026-12-23 | Yes | DS-070, DS-182, Q-006, CF-018 |
| DF-008-E019 | Source citation | Flutter | Mobile: `lib/presentation/screens/shop_360/360_shop_screen.dart:760-797`; `lib/presentation/screens/cart/cart_screen.dart:58-63`; `lib/presentation/screens/select_locker/select_locker_screen.dart:879`; `assets/translations/en.json:2440` | 2026-12-23 | Yes | UI-194, DR-194, DR-196 |
| DF-008-E020 | Source citation | API, Backend | Mobile: `lib/data/api_services/alababee_api.dart:508-530, 942-962`; `lib/presentation/screens/checkout_flow/order_payment_screen.dart:33-46`; `assets/translations/en.json:749-754`. Backend: `main/order/controller/OrderController.kt:77-109`; `main/order/deliveryflow/service/OrderPaymentGateService.kt:167-233` | 2026-12-23 | Yes | UI-065, UI-066, UI-067, UI-069, UI-072, UI-074, UI-075, UI-077, UI-078, UI-079, DR-076, DR-079, DR-080, DR-156, DR-160, DR-161 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md) and cited here as the access boundary only.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-002 | DS-071 to DS-074 and DS-077 (UI-056, UI-057, UI-053, UI-054, UI-058, UI-146; DR-060, DR-061, DR-062, DR-063, DR-066, DR-067, DR-069, DR-154, DR-155, DR-156): methods for an address order, when money is due, what makes it paid, the transfer credentials and instructions, the proof checks and the PIN. | Those steps, screens and rules, and the whole flow, stay *Notes only*. The build offers cash for address orders and one CliQ or bank transfer option paid to the vendor after acceptance, verified by the vendor. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-002) | Drafted |
| Q-006 | DS-070, DS-071 and DS-211 (UI-050, UI-055, UI-051, UI-194, UI-198; DR-056, DR-057, DR-059, DR-152, DR-153, DR-194, DR-195): who may use address delivery, which fields are required, the service-area limits, Fast Delivery, and the fallback without a locker. | Those items stay *Notes only*. The build offers the address path to every signed-in customer, requires only the pin, limits by vendor zones and has no Fast Delivery. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-006) | Drafted |
| CF-005 | DS-073 and DS-074 (UI-053, UI-054; DR-062, DR-063, DR-067): delivery and payment labels on the summary and confirmation. | Summary and confirmation items stay *Notes only*. The build switches *Home Delivery* and *Locker Delivery* by method and calls the transfer *CliQ / Bank Transfer*; UI-054 is a locker screenshot. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-005) | Drafted |
| CF-018 | DS-182, DS-070 and DS-211 (UI-050, UI-051, UI-194, UI-198; DR-057, DR-194, DR-195): what happens when no locker is available. | Those items stay *Notes only*. The build always offers address delivery and shows no cart warning. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-018) | Drafted |
| CF-019 | DS-071 to DS-073 (UI-056; DR-060): the shop method set compared with the locker purchase. | Payment-choice items stay *Notes only*. Verified in source for DF-008: cash only for address delivery; the server refuses cash to a locker. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-019) | Drafted |

## 12. Findings

### DF-008-F001 · A rejected payment proof does not reopen the payment window, so an order the customer has paid can be cancelled

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-008 · DS-077 · UI-058, UI-065, UI-067 · DR-155, DR-160, DR-161 |
| Affected actor | Customer paying by CliQ or bank transfer; vendor |
| Preconditions | A transfer order is accepted; the customer uploads a proof; the vendor requests a new proof after the payment deadline has passed (expiry is paused only while a proof is pending) |
| Reproduction steps | Not reproducible at runtime: the order screens are behind sign-in (RTB-E014). Source path: accept a transfer order; upload a proof before the deadline; let the deadline pass; the vendor chooses *Request Re-upload*. |
| Expected behaviour | Designed: the vendor can request a new proof with a reason (UI-067, DR-160, DR-161), and the customer uploads a clearer receipt (DR-155). Implemented (declared in the code): "order stays VENDOR_ACCEPTED for re-upload" (`OrderPaymentGateService.kt:195`), and the app offers *Upload new proof* because "the customer has already paid" (`action_widget.dart:274-283`). The time allowed after a new-proof request is not designed. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the rejection sets the proof to REJECTED_NEW_PROOF_REQUESTED and the payment back to PENDING, and leaves `paymentDeadlineAt` unchanged (`OrderPaymentGateService.kt:195-226`). Upload refuses any proof after the deadline (`OrderPaymentGateService.kt:105-107`). The expiry job cancels a VENDOR_ACCEPTED transfer order with no pending proof once the deadline has passed, by default every 5 minutes (`DeliveryFlowScheduledJobs.kt:105-135`). Only the vendor's accept and an administrator's extension write the deadline (`OrderWorkflowService.kt:153`; `DeliveryAdminActionService.kt:190-198`). The default payment window for an address order is 15 minutes (`VendorApprovalWindow.kt:36-38`). |
| Evidence IDs | DF-008-E012, DF-008-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The payment deadline is set once, at acceptance. The new-proof path neither extends it nor pauses expiry. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A customer who has transferred the money and was asked for a better receipt cannot upload again. Within minutes the order is cancelled with *Payment window expired*, and any refund happens outside the app. |
| Business impact | Money defect (decision D02): payments received for cancelled orders, and refund disputes. Rating basis: High; an administrator can extend the deadline, but only by intervening before the next expiry run. |
| Operational impact | Support must extend deadlines by hand or arrange refunds. |
| Recommendation type | Correct |
| Recommended correction | On a new-proof request, set a fresh payment deadline (for example, the original window counted from the request) and state it in the push and on the payment page; or pause expiry while the latest proof is rejected and awaiting a replacement, with its own limit. |
| Alternatives | Refuse a new-proof request after the deadline and route the case to operations. |
| Acceptance criteria | After a new-proof request, the customer can upload within a stated window, and the order is not cancelled during it. |
| Retest requirements | On the non-production backend with a short window: upload, wait past the deadline, request a new proof, then confirm that the upload succeeds and the order stays open. |
| Shared reference | SYS-F024. Flow-specific impact: address checkout, where expiry pauses during review but a new-proof request does not reopen the window; the same payment gate serves locker and gift orders paid by transfer (DF-007, DF-020) |
| Status | Draft |

### DF-008-F002 · The payment proof record accepts any URL

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-008 · DS-077 · UI-058, UI-066 · DR-155 |
| Affected actor | Customer (order owner); vendor reviewing the proof |
| Preconditions | A signed-in customer with an accepted transfer order |
| Reproduction steps | Not reproducible at runtime: it needs the backend. Source path: call the proof endpoint for one's own order with a URL that was not produced by the upload. |
| Expected behaviour | No design statement. Proposed (security baseline): a proof can only reference a file that the caller uploaded through the platform for that purpose. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the endpoint stores any non-empty string as `imageUrl` after the owner, status and deadline checks (`OrderPaymentGateService.kt:91-131`). Nothing checks the host, the directory, or that the caller uploaded the file (DF-008-E012, DF-008-E013). |
| Evidence IDs | DF-008-E012, DF-008-E013 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The upload and the proof registration are separate calls with no link between them. *Not Applicable*: no designed behaviour exists; the gap is against a security baseline. Basis: source-derived |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None for honest customers. |
| Business impact | A proof can point to an external file that can be changed after the vendor verifies it, or to another customer's public receipt. The vendor's own bank statement remains the real check. |
| Operational impact | Disputes in which the stored proof no longer shows what the vendor saw. |
| Recommendation type | Correct |
| Recommended correction | Accept a storage key from a recent upload by the same user in the proof directory, and resolve the URL on the server. |
| Alternatives | Upload the file in the proof call itself (multipart). |
| Acceptance criteria | A proof with a foreign or external URL is refused. |
| Retest requirements | On the non-production backend: register a valid upload, an external URL and another user's upload. |
| Shared reference | Related to SYS-F014 (the same correction binds uploads to the caller and the purpose) |
| Status | Draft |

### DF-008-F003 · The address description has no 80-character limit

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-008 · DS-070, DS-071 · UI-055 · DR-153 |
| Affected actor | Customer; captain reading the note |
| Preconditions | Address checkout |
| Reproduction steps | Not reproducible at runtime: behind sign-in (RTB-E014). Source path: type more than 80 characters in the description and continue. |
| Expected behaviour | Designed: "The address description field shows an 80-character limit" (DR-153). The feedback on exceeding it is open (Q-006). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: a four-line field with no `maxLength`, counter or formatter (`select_delivery_address_screen.dart:266-276, 553-591`). The request has no size constraint (`CheckoutService.kt:1476-1486`), and the column is TEXT (`V96__delivery_flow_enhancement.sql:12-17`). The label now asks for a reachable phone number as well (Trello #499). |
| Evidence IDs | DF-008-E003, DF-008-E004 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The limit was not carried into the form or the API. Basis: source-derived; build 19 equivalence unproven |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Minor: long notes are accepted, and the design's guidance is missing. |
| Business impact | Low. |
| Operational impact | Captains may receive long notes; the phone number is mixed into free text. |
| Recommendation type | Correct |
| Recommended correction | Add `maxLength: 80` with a counter, and a matching server limit. If the phone stays in this field, decide whether 80 characters is still enough (DF-008-R03). |
| Alternatives | Keep a larger limit if Q-006 decides so, and update DR-153. |
| Acceptance criteria | The field stops at the decided limit with a visible counter, and the server refuses longer values. |
| Retest requirements | Type beyond the limit in English and Arabic; send a longer value directly to the API. |
| Shared reference | None |
| Status | Draft |

### DF-008-F004 · An address outside the delivery area is refused only at the summary, in server English

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-008 · DS-070, DS-071, DS-073 · UI-055, UI-053 · DR-059 |
| Affected actor | Customer |
| Preconditions | The pin is outside the vendor's drawn zones (or legacy radius) |
| Reproduction steps | Not reproducible at runtime: behind sign-in (RTB-E014). Source path: set a pin outside the zone, choose a method and continue to the summary. |
| Expected behaviour | No design statement on when the area is checked; the service-area limits are open (Q-006). Proposed (platform practice): the customer learns that the address is not served when the pin is set, in the chosen language. Implemented (declared in the code): a translated text for this case exists (`en.json:655`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: *Save & Continue* checks only that an address line exists (`select_delivery_address_screen.dart:182-212`). The area is checked in prepare, after the payment step (`CheckoutService.kt:678-681`). The summary shows the server's English issue text verbatim (`checkout_summary_screen.dart:130-141`). The translated key is not used anywhere in `lib/` (DF-008-E004). |
| Evidence IDs | DF-008-E003, DF-008-E004, DF-008-E006 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | No coverage check is exposed to the address screen. *Not Applicable*: the timing of the check is not designed. Basis: source-derived |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Two wasted steps and an English message for Arabic users; the customer must go back two screens. |
| Business impact | Abandoned checkouts in areas near the edge of a zone. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Expose the vendor coverage check (the cart's shop and the pin) and call it on *Save & Continue*, with the translated message; keep the server check at prepare. |
| Alternatives | Show the vendor's zones on the map. |
| Acceptance criteria | A pin outside the area is refused on the address screen, in the chosen language. |
| Retest requirements | On the non-production backend: pins inside, outside and on the edge of a zone, in English and Arabic. |
| Shared reference | None. Server text in English also relates to the held push-language candidate and to DF-031-F007. |
| Status | Draft |

### DF-008-F005 · The confirmation screen shows the server's English message, including the replay text

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-008 · DS-074 · UI-054 · DR-063 |
| Affected actor | Customer |
| Preconditions | An order placed, or a retry replayed by the idempotency key |
| Reproduction steps | Not reproducible at runtime: behind sign-in (RTB-E014). Source path: confirm an order; or repeat the same confirm after a timeout. |
| Expected behaviour | No design text for the body (UI-054 is a pasted screenshot). Proposed (platform practice): customer-facing text in the chosen language, with no technical wording. Implemented (declared in the code): a translated body exists as a fallback (`order_confirmed_body`, `en.json:1864`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the body uses `summary.message` whenever it is present (`order_confirmed_screen.dart:78-83`). The server always sets it: "Order <UUID> placed successfully!" for a new order, and "Order <UUID> already placed (idempotent replay)." for a replay (`CheckoutService.kt:491-493, 534`). The translated fallback is therefore never shown. |
| Evidence IDs | DF-008-E009 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The client prefers the server message, and the server builds it in English with a technical replay note. *Not Applicable*: no body text is designed. Basis: source-derived |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Arabic users read English; a retry shows "idempotent replay" and a long internal ID. |
| Business impact | Lower confidence at the moment of purchase. |
| Operational impact | None. |
| Recommendation type | Correct |
| Recommended correction | Show the translated body, and choose a pending-review variant for address and transfer orders; ignore the server message, or send a message key instead of text. |
| Alternatives | Localise the server message by the request language (depends on DF-031-F007). |
| Acceptance criteria | The confirmation body is translated, and a replay looks like a normal confirmation. |
| Retest requirements | Confirm an order and replay it, in English and Arabic. |
| Shared reference | None (relates to DF-031-F007 for server-side language) |
| Status | Draft |

Shared findings cited, not restated: SYS-F013 (checkout and the order read take the customer identity from the request), SYS-F012 (guest tokens reach these endpoints), SYS-F014 (receipts stored in the public `docs` folder), SYS-F007 and SYS-F008 (payout details read live, two bank records), SYS-F011 (masking; the payment page shows the full IBAN, which the customer needs to transfer), SYS-F001 and SYS-F002 (transport), SYS-F003 (the orders and cart tables are created outside Flyway).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-008-R01 | B. Product | Requires Product Decision | Decide one payment and delivery matrix for shop orders: methods per destination, whether CliQ and bank transfer are one option, the vendor and payment windows, what happens after a new-proof request, labels, and the fee and tax basis | The build applies rules no one has approved, and the handoff conflicts (DF-008-E005, DF-008-E010, DF-008-E012; CF-005, CF-019; Q-002, Q-016) | Yes |
| DF-008-R02 | B. Product | Requires Product Decision | Decide whether Fast Delivery is a distinct service or a name for address delivery, and who may use address delivery without a locker; then restore or retire the UI-198 variant | DS-211 and DR-195 are not implemented; CF-018 is open (DF-008-E016, DF-008-E002) | Yes |
| DF-008-R03 | C. UI/UX | Requires Product Decision | Collect the reachable phone number as its own validated field (prefilled from the profile), and show the full address details and phone on the summary | The phone rides in a free-text note that the summary does not show (DF-008-E003, DF-008-E006) | Yes: the required address fields (Q-006) |

### DF-008-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: an address order offers cash or one *CliQ / Bank Transfer* option. A transfer is due after acceptance, within the vendor's window (default 15 minutes for an address order), to the vendor's live payout account; the vendor verifies the receipt. The window is not reopened after a new-proof request. The delivery fee is store-wide and the same for locker and address, and tax applies to items only. |
| Intended behaviour | Designed: Cash on Delivery and *CliQ / Bank Transfer*, paid directly to the vendor (DR-060); details after approval (DR-154); a 24-hour vendor expiry (DR-064). The money timing, the windows and the labels are open (Q-002, Q-007, CF-005, CF-019). |
| Identified problem | Money rules are implemented without an approved decision, and the design conflicts between paths. |
| Supporting evidence (IDs) | DF-008-E005, DF-008-E006, DF-008-E010, DF-008-E012 |
| Root cause | Unverified: the product decisions were never taken |
| User impact | Clear, consistent methods and deadlines on every path. |
| Business impact | Hypothesis: fewer payment disputes and expired orders. Not measured. |
| Operational impact | One set of windows to configure and support. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: a single matrix, owned by product, sets per destination the methods, the windows (vendor response, payment, and a renewed payment window after a new-proof request), the labels on the summary and confirmation, and the fee and tax basis. The app copy, the server validation and the configuration follow it. |
| Alternatives, with advantages and disadvantages | (a) Approve the build as is: no change, but keeps the 15-minute default and F002. (b) Split CliQ and bank transfer: clearer for customers, but needs a server enum and a vendor review change. (c) Platform-collected payments: central control, but a contract and a refund process. |
| Dependencies and implementation considerations | Q-002, Q-007, Q-016, CF-005, CF-019; the CMS configuration page (it edits an hours field the server ignores); DF-007 and DF-020 use the same gate. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer TIMED_OUT and PAYMENT_EXPIRED orders. Measure their share of transfer orders before and after. |
| Acceptance and retest criteria | The matrix is approved; the app, the server and the configuration match it; DF-008-F001 is retested. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (commercial and product: Q-002, Q-007, Q-016) |

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-008 (whole flow) | Notes only | Unverified | Partially Collected | DF-008-E003, DF-008-E005, DF-008-E006, DF-008-E007, DF-008-E012 | In the source, address checkout, the payment choice, the server-priced summary, order creation and the transfer payment page are implemented. Build 19 was not observed past sign-in. Defects: stale cart prices at checkout, a payment window not reopened after a new-proof request, and an unreliable expiry notice. The design verdict waits for Q-002 and Q-006, and for CF-005, CF-018 and CF-019. |
| `DF-008/DS-181` | Approve | Unverified | Partially Collected | DF-008-E001 | Clear as the entry to checkout. In the source, *Add to Cart* adds the selected variant. Not observed in build 19. |
| `DF-008/DS-181/UI-146` | Approve | Unverified | Partially Collected | DF-008-E001 | In the source, the help topic has six steps; the designed ten steps cannot be compared (Figma unavailable). The payment wording depends on Q-002. |
| `DF-008/DS-182` | Approve | Unverified | Partially Collected | DF-008-E001, DF-008-E008 | The cart shows the designed totals. The fee basis and the behaviour without a locker are open (CF-018). Cart prices are fixed when items are added. |
| `DF-008/DS-182/UI-049` | Approve | Unverified | Partially Collected | DF-008-E001 | All designed elements are present in the source. The fee basis is open. |
| `DF-008/DS-182/UI-146` | Approve | Unverified | Partially Collected | DF-008-E001 | The help step for the cart matches the source path. |
| `DF-008/DS-070` | Approve | Unverified | Partially Collected | DF-008-E002, DF-008-E003, DF-008-E004, DF-008-E018 | In the source, the address option opens a map form for every signed-in customer. Eligibility, required fields and area limits are open under Q-006 and CF-018. |
| `DF-008/DS-070/UI-050` | Notes only | Unverified | Partially Collected | DF-008-E002 | Both options are present in the source. Who may use the address option is open (Q-006). |
| `DF-008/DS-070/UI-055` | Notes only | Unverified | Partially Collected | DF-008-E003 | In the source: pin, address, building, optional apartment, and a description that asks for a phone, with no 80-character limit. |
| `DF-008/DS-070/UI-146` | Approve | Unverified | Partially Collected | DF-008-E001 | The help names *Deliver to an Address*. |
| `DF-008/DS-071` | Notes only | Unverified | Partially Collected | DF-008-E003, DF-008-E004, DF-008-E005 | In the source, *Save & Continue* requires the pin's address and opens the payment step. Required fields and methods are open (Q-006, Q-002). |
| `DF-008/DS-071/UI-055` | Notes only | Unverified | Partially Collected | DF-008-E003, DF-008-E004 | Only the address line is required; the area is checked later. |
| `DF-008/DS-071/UI-056` | Notes only | Unverified | Partially Collected | DF-008-E005 | In the source: two options, Cash on Delivery and *CliQ / Bank Transfer*. The method set is open (Q-002, CF-019). |
| `DF-008/DS-072` | Notes only | Unverified | Partially Collected | DF-008-E005 | In the source, choosing the transfer shows a five-step process and a note that details follow approval. |
| `DF-008/DS-072/UI-056` | Notes only | Unverified | Partially Collected | DF-008-E005 | Selection, not a separate control, shows the process. |
| `DF-008/DS-072/UI-057` | Notes only | Unverified | Partially Collected | DF-008-E005 | The five steps cover the six designed stages. The content depends on Q-002. |
| `DF-008/DS-073` | Notes only | Unverified | Partially Collected | DF-008-E004, DF-008-E005, DF-008-E006, DF-008-E015, DF-008-E017 | In the source, *Continue* opens a summary priced by the server. An address outside the area is refused only here, in English. Labels are open (CF-005). |
| `DF-008/DS-073/UI-056` | Notes only | Unverified | Partially Collected | DF-008-E005 | Cash is offered only for address delivery in the source. |
| `DF-008/DS-073/UI-053` | Reject | Unverified | Partially Collected | DF-008-E006 | The summary shows items, vendor, *Home Delivery*, the address and the server breakdown; the description and phone are not shown. |
| `DF-008/DS-074` | Notes only | Unverified | Partially Collected | DF-008-E006, DF-008-E007, DF-008-E008, DF-008-E009, DF-008-E015, DF-008-E017 | In the source, *Confirm Order* creates one order per key, pending vendor review. The confirmation labels are open (CF-005). Prices come from the cart snapshot. |
| `DF-008/DS-074/UI-053` | Notes only | Unverified | Partially Collected | DF-008-E006, DF-008-E017 | A price change returns a new quote and needs a second tap. |
| `DF-008/DS-074/UI-054` | Notes only | Unverified | Partially Collected | DF-008-E009 | The address variant shows the reference, status, total, method and address. The body is the server's English message. The design image is a locker screenshot. |
| `DF-008/DS-074/UI-059` | Approve | Unverified | Partially Collected | DF-008-E014 | Tracking is reached from Order Details, not from the confirmation. |
| `DF-008/DS-074/UI-146` | Approve | Unverified | Partially Collected | DF-008-E001 | The help step for review and confirm matches. |
| `DF-008/DS-075` | Notes only | Unverified | Partially Collected | DF-008-E010 | In the source, expiry uses configurable windows (default 15 minutes for an address order), and the expiry push is usually not sent. The 24-hour rule is open (Q-007). |
| `DF-008/DS-075/UI-054` | Notes only | Unverified | Partially Collected | DF-008-E009, DF-008-E010 | The pending state expires. |
| `DF-008/DS-075/UI-059` | Approve | Unverified | Partially Collected | DF-008-E010, DF-008-E014 | Expiry appears as a status change. |
| `DF-008/DS-076` | Approve | Unverified | Partially Collected | DF-008-E011 | Clear design. In the source, the push carries the reason, but the vendor app sends the fixed text "Reject" (DF-009). |
| `DF-008/DS-076/UI-054` | Notes only | Unverified | Partially Collected | DF-008-E009, DF-008-E011 | The rejection is off-screen (push). UI-054 is a locker screenshot. |
| `DF-008/DS-076/UI-059` | Approve | Unverified | Partially Collected | DF-008-E011, DF-008-E014 | Order Details does not show the stored rejection reason. |
| `DF-008/DS-077` | Notes only | Unverified | Partially Collected | DF-008-E012, DF-008-E013, DF-008-E014 | In the source, a cash order is confirmed on acceptance; a transfer order shows the vendor's details and a receipt upload. A new-proof request does not reopen the window. Credentials are open (Q-002). |
| `DF-008/DS-077/UI-054` | Notes only | Unverified | Partially Collected | DF-008-E009, DF-008-E012 | The pending state before acceptance. |
| `DF-008/DS-077/UI-058` | Notes only | Unverified | Partially Collected | DF-008-E012, DF-008-E013 | Bank, account, IBAN, CliQ, reference, exact-amount warning, countdown and upload are present in the source. Receipts are publicly served. |
| `DF-008/DS-077/UI-059` | Approve | Unverified | Partially Collected | DF-008-E012, DF-008-E014 | *Complete Payment* and *Track order* on Order Details. |
| `DF-008/DS-077/UI-154` | Notes only | Unverified | Partially Collected | DF-008-E012 | No subscription wording exists on the shop payment page; the variant's role is unclear. |
| `DF-008/DS-077/UI-146` | Notes only | Unverified | Partially Collected | DF-008-E001 | The help describes the payment step but not the delivery PIN. |
| `DF-008/DS-211` | Notes only | Missing | Verified | DF-008-E016 | Fast Delivery is not implemented; the chip was removed (completed search). Eligibility is open (Q-006, CF-018). |
| `DF-008/DS-211/UI-198` | Notes only | Missing | Verified | DF-008-E016 | The reel details exist without Fast Delivery. |
| `DF-008/UI-051` | Notes only | Unverified | Partially Collected | DF-008-E002 | The no-locker gate offers *Buy a Locker* and no switch to address delivery (CF-018). |
| `DF-008/UI-065` | Notes only | Unverified | Partially Collected | DF-008-E014, DF-008-E020 | Vendor screen in DF-009. The customer chip reads *Payment Under Review* after upload. |
| `DF-008/UI-066` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor screen in DF-009; the confirm and reject endpoints check the store owner. |
| `DF-008/UI-069` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor screen in DF-009. |
| `DF-008/UI-075` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor screen in DF-009. |
| `DF-008/UI-067` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor screen in DF-009. A late new-proof request strands the customer (DF-008-F001). |
| `DF-008/UI-074` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor screen in DF-009. |
| `DF-008/UI-072` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor screen in DF-009. |
| `DF-008/UI-077` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor screen in DF-009. |
| `DF-008/UI-078` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor and captain screen, assessed in DF-009. |
| `DF-008/UI-079` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor and captain screen, assessed in DF-009. |
| `DF-008/UI-158` | Notes only | Unverified | Partially Collected | DF-008-E001 | Sites cart variant; the app cart is assessed at UI-049 and in DF-026. |
| `DF-008/UI-159` | Notes only | Unverified | Partially Collected | DF-008-E002 | Locker branch, assessed in DF-007. |
| `DF-008/UI-164` | Notes only | Unverified | Partially Collected | DF-008-E001 | An app search screen exists; its coverage of store items was not traced (DF-026). |
| `DF-008/UI-174` | Notes only | Unverified | Partially Collected | DF-008-E001 | Smart Shops is reachable from the menu per the help; browsing belongs to DF-026. |
| `DF-008/UI-194` | Notes only | Unverified | Partially Collected | DF-008-E019 | The cart has no locker-unavailable state; open under CF-018. |
| `DF-008/UI-197` | Notes only | Unverified | Partially Collected | DF-008-E001 | Colour and size selectors exist; *Add to Cart* asks for a choice first. |
| `DF-008/DR-056` | Notes only | Unverified | Partially Collected | DF-008-E002 | Both options are offered in the source. Who may use the address option is open (Q-006, CF-018). |
| `DF-008/DR-057` | Notes only | Unverified | Partially Collected | DF-008-E002 | The no-locker gate prompts a purchase in the source. The switch to address is open (Q-006). |
| `DF-008/DR-059` | Notes only | Unverified | Partially Collected | DF-008-E003, DF-008-E004 | The pin is required; building or landmark is asked for but not required. Required fields are open (Q-006). |
| `DF-008/DR-060` | Notes only | Unverified | Partially Collected | DF-008-E005 | Cash (address only) and *CliQ / Bank Transfer*, paid to the vendor, in the source. Open under Q-002 and CF-019. |
| `DF-008/DR-061` | Notes only | Unverified | Partially Collected | DF-008-E005 | Five steps cover the six stages in the source. |
| `DF-008/DR-062` | Reject | Unverified | Partially Collected | DF-008-E006, DF-008-E008 | The summary shows the designed items, with the address in place of the locker and time. Labels are open (CF-005). |
| `DF-008/DR-063` | Notes only | Unverified | Partially Collected | DF-008-E009 | The confirmation shows ID, status, total and method, and the address for address orders. |
| `DF-008/DR-064` | Notes only | Unverified | Partially Collected | DF-008-E010 | Default windows are 15, 30 and 240 minutes, configurable, not 24 hours; the configured values are unknown. Open under Q-007. |
| `DF-008/DR-065` | Approve | Unverified | Partially Collected | DF-008-E011 | Clear rule. The server appends the reason to the push; the vendor app sends "Reject" (DF-009). |
| `DF-008/DR-066` | Notes only | Unverified | Partially Collected | DF-008-E012 | Bank and CliQ details and a reference are shown in the source, read live (SYS-F007). Credentials are open (Q-002). |
| `DF-008/DR-067` | Notes only | Unverified | Partially Collected | DF-008-E012 | Cash is confirmed on acceptance; a transfer goes to the receipt upload. The app says *CliQ / Bank Transfer*, not *Online Payment*. |
| `DF-008/DR-074` | Notes only | Unverified | Partially Collected | DF-008-E012, DF-008-E014 | After upload, *Payment Under Review* while the order stays accepted. Vendor side in DF-009. |
| `DF-008/DR-076` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor form in DF-009; uncertain interpretation. |
| `DF-008/DR-079` | Notes only | Unverified | Partially Collected | DF-008-E020 | Vendor preparation in DF-009. |
| `DF-008/DR-080` | Notes only | Unverified | Partially Collected | DF-008-E020 | Dispatch label in DF-009. |
| `DF-008/DR-152` | Notes only | Unverified | Partially Collected | DF-008-E003, DF-008-E004 | Apartment and floor are optional in the source. Required fields are open (Q-006). |
| `DF-008/DR-153` | Approve | Confirmed Mismatch | Verified | DF-008-E003, DF-008-E004 | No 80-character limit in any layer (source). The feedback is open (Q-006). |
| `DF-008/DR-154` | Notes only | Unverified | Partially Collected | DF-008-E005, DF-008-E012 | The note says details follow approval; the server enforces it. |
| `DF-008/DR-155` | Notes only | Unverified | Partially Collected | DF-008-E012, DF-008-E013 | Exact-amount warning and receipt upload are in the source. Formats and amount checks are open (Q-002). |
| `DF-008/DR-156` | Notes only | Unverified | Partially Collected | DF-008-E012, DF-008-E020 | Vendor confirmation precedes preparation in the source. |
| `DF-008/DR-160` | Notes only | Unverified | Partially Collected | DF-008-E012, DF-008-E020 | "Receipt image is blurry" is a listed reason. |
| `DF-008/DR-161` | Notes only | Unverified | Partially Collected | DF-008-E020 | The three other reasons are listed. |
| `DF-008/DR-187` | Approve | Unverified | Partially Collected | DF-008-E001 | Clear rule; implemented in the source. Not observed in build 19. |
| `DF-008/DR-194` | Notes only | Unverified | Partially Collected | DF-008-E019 | The cart shows no locker warning; open under CF-018. |
| `DF-008/DR-195` | Notes only | Missing | Verified | DF-008-E016 | Fast Delivery is not implemented (completed search). Open under Q-006. |
| `DF-008/DR-196` | Notes only | Unverified | Partially Collected | DF-008-E019 | Reel text is white on a dark pill; the light variant was not traced. Reels are assessed in the catalogue flows. |
| `DF-008/DR-069` | Notes only | Unverified | Partially Collected | DF-008-E007, DF-008-E014 | Order Details shows the PIN to the buyer in transit; the help does not mention it. Open under Q-002. |
| `DF-008/DR-055` | Approve | Unverified | Partially Collected | DF-008-E001 | All cart elements are present in the source. The fee and currency basis is open. |

## 15. Remaining limitations

- No DF-008 screen was reached in build 19. Checkout requires sign-in, and the emulator has no backend or test account, so runtime stopped at sign-in (RTB-E014). Every assessment is source-derived and stays *Unverified*, except the four items backed by an exact citation or a completed search.
- Figma is unavailable (D06). UI-054 is a pasted locker screenshot, and whether UI-056 shows two or three payment options cannot be checked. No visual equivalence is claimed.
- The source declares build 16 (D07). No read-only inspection of build 19 was made for this flow.
- Configuration was not read: the live vendor and payment windows, the expiry job interval, the quote-signing secret, the upload base URL and size limit, the free-shipping threshold and the Places key. Their deployed values are unknown.
- How a cash order becomes paid after the captain collects the money was not traced (DF-009, DF-010).
- The vendor screens (UI-065 to UI-079) and the vendor reject and review forms were not traced; they belong to DF-009.
- The CMS snapshot dates from April 2026 (D08). Its vendor-deadline field is not read by the server in this snapshot.
- The `orders`, `carts` and `cart_items` tables are created outside Flyway (SYS-F003), so column types beyond the migrations cited were not verified.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 83 of 83 flow items and 5 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-008 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:38.690Z) |
| Native submission status | Submitted in the explorer and exported natively; 88 records in the flow export |
| Expected scoped decision items | 83 |
| Submitted scoped decision items | 83 |
| Approved count | 17 |
| Rejected count | 2 |
| Notes-only count | 64 |
| Linked questions answered | 2 (Q-002, Q-006) |
| Linked conflicts answered | 3 (CF-005, CF-018, CF-019) |
| Missing review items | 0 |
| Pending management decisions | CF-005, CF-018, CF-019, Q-002, Q-006 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `cfa1c81f34ac502ec8270a03c37a784859459874db2ee904c3d0b51eebaf2a09`) |

### Submission summary

- **Overall engineering assessment.** The address checkout design is clear from the cart to the vendor's response, and most step logic is implementable. The flow stays Notes only: the address summary reuses locker content and is rejected at DS-073 and DR-062, and eligibility, address fields, payment methods and labels depend on open decisions. Of 83 items, 17 are approved, 2 rejected and 64 carry notes.
- **Main strengths.** In the build 16 source, the address form, the payment choice with a transfer explanation, a server-priced summary with a price-change prompt, one order per confirmation key and the transfer payment page with copy buttons, countdown and receipt upload are built, and vendor rejection pushes the reason.
- **Main concerns.** A rejected payment proof does not reopen the payment window, so an order the customer has paid can be cancelled (DF-008-F001, SYS-F024). The proof record accepts any link (DF-008-F002) and receipts are publicly served (SYS-F014). The description has no 80-character limit (DF-008-F003), an address outside the area is refused only at the summary in server English (DF-008-F004), and the confirmation shows the server's English message (DF-008-F005). Checkout trusts the user named in the request (SYS-F013, DF-007-F001).
- **Remaining implementation risks.** Build 19 was not observed past sign-in. The configured window values are unknown, the expiry push comes from only one timeout job, and cart prices are fixed when items are added (DF-026). Figma was unavailable, so no visual equivalence is claimed.
- **Remaining business decisions.** CF-005 (summary and confirmation labels, including the address variant), Q-006 (eligibility, address fields and area limits), Q-002 (methods, transfer credentials and payment window), CF-018 (fallback without a locker), CF-019 (methods by product) and Q-007 (vendor response window).
- **Recommended improvements.** The design owner should correct the address summary and DR-062 under CF-005, and engineering should fix DF-008-F001 before transfer payments are relied on. The company decision-maker should then decide Q-006, Q-002, CF-018 and CF-019, and the flow should be retested in an isolated non-production environment with fictional accounts. These are engineering recommendations, not approved requirements.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 15 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-008/DS-181/UI-146` | Notes only | Approve | The help at this step is generic navigation; the payment wording that Q-002 governs belongs to the payment step, not here. Aligned with the DF-007 decision on the same item. |
| `DF-008/DS-182` | Notes only | Approve | Neither the fee basis nor the CF-018 cart block changes the designed cart review; aligned with the DF-007 decision on the same step. |
| `DF-008/DS-182/UI-049` | Notes only | Approve | All designed elements are present and the open fee basis concerns computation, not the screen; aligned with DF-007. |
| `DF-008/DS-182/UI-146` | Notes only | Approve | The help step for the cart is generic guidance that no open decision changes; aligned with DF-007. |
| `DF-008/DS-070` | Notes only | Approve | The designed behaviour of this step, opening address entry, does not change under any Q-006 or CF-018 answer; eligibility, fields and area limits stay open on the screens and rules that carry them. |
| `DF-008/DS-070/UI-146` | Notes only | Approve | The help here is generic navigation guidance that no open decision changes. |
| `DF-008/DS-073/UI-053` | Notes only | Reject | The address path reuses the locker summary, which still reads "Locker Delivery" and carries locker and time rows; that content is wrong for this flow under any CF-005 answer, so the design must change. |
| `DF-008/DS-074/UI-059` | Notes only | Approve | The tracking design is explicit and no open decision changes it; the missing link from the confirmation is an implementation gap. Aligned with DF-007. |
| `DF-008/DS-074/UI-146` | Notes only | Approve | The help step for review and confirmation matches the design and is not governed by an open decision. |
| `DF-008/DS-075/UI-059` | Notes only | Approve | Showing the expired status does not depend on the window length under Q-007; the unreliable push is an implementation gap. Aligned with DF-007. |
| `DF-008/DS-076/UI-059` | Notes only | Approve | The designed rejection display is explicit; the missing reason in Order Details is an implementation gap. Aligned with DF-007. |
| `DF-008/DS-077/UI-059` | Notes only | Approve | The designed actions are explicit and the open payment terms are recorded on the payment screen; aligned with the DF-007 tracking decisions. |
| `DF-008/DR-062` | Notes only | Reject | The rule prescribes locker and time rows for address orders, which is wrong content for this flow; it must gain an address variant whatever CF-005 decides about the labels. |
| `DF-008/DR-153` | Notes only | Approve | The limit itself is explicit; Q-006 on this rule covers only the exceed feedback, so it does not prevent approving the limit. |
| `DF-008/DR-055` | Notes only | Approve | The displayed elements are clear; the open fee basis concerns computation, not the rule's content. Aligned with DF-007. |
