# DF-007 · Check out to a locker: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a customer have a shop cart delivered to a smart locker they own or share. The customer picks a date and time slot, the vendor accepts or rejects, and on the transfer path the customer pays and sends a receipt for the vendor to review. |
| Main users | Signed-in customers with a live locker subscription, owned or shared. Vendors accept, reject and review receipts in the vendor app. |
| Current implementation | Source-derived only. The path runs from the cart to a delivery sheet. Without a locker, a gate leads to the DF-027 purchase. With one, pickup scheduling asks for a location, a date and a two-hour window, and the server checks availability. Next come the payment method (CliQ / Bank Transfer only for lockers) and a summary priced by a server quote. Confirm creates the order idempotently, reserves a door with a six-digit access code and submits the order to the vendor. The vendor window is 15, 30 or 240 minutes. A rejection carries a reason. An acceptance of a transfer order opens payment instructions, a receipt upload and the vendor's review. Tracking follows. |
| Main observations | Source-derived. The checkout core is defensive. It has server pricing with a quote that is re-checked, an Idempotency-Key header backed by a unique index, and a server-side locker size rule. A per-locker lock guards the occupancy, overlap and allowance checks. Cash on delivery is refused for lockers, and a vendor rejection releases the door. Defects: (1) Checkout, checkout preview and locker matching act for the user named in the query (DF-007-F001). (2) The access code reaches other parties through the user order list and the logs, and a non-cryptographic generator creates it (DF-007-F002). (3) Any token holder can cancel any order, including a paid one (DF-007-F003). (4) Expiry clean-up differs by job, and payment expiry keeps the door held (DF-007-F004). (5) The vendor window is 15, 30 or 240 minutes, not 24 hours, and the CMS field for it does nothing (DF-007-F005). (6) Checkout ignores the subscription end date (DF-007-F006). Receipts are publicly served (SYS-F014). Payout details are read live (SYS-F007, SYS-F008). |
| Evidence limitations | Not observed in build 19. The flow needs sign-in, a backend, a fictional customer with a subscription, a test shop and no real payment. Runtime stopped at the sign-in screen (RTB-E014, access boundary only). Figma is unavailable (D06). The source declares build 16 (D07). Configuration was not read: timeout flags, configured windows, upload base URL, device gateway. No hardware was contacted. Whether the courier-leg unlock in DF-007-F002 opens a door is unverified. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 29 Approve, 0 Reject, 63 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Confirmed Mismatch* for the flow, on exact source citations. DS-065 and DR-064 cover the vendor window and the expiry clean-up. Three authorization impacts are recorded against SYS-F013. All other items are *Unverified*, with source readings that are mostly consistent. Design: 29 items are proposed for approval. 64 items, including the whole flow, stay *Notes only* until Q-006, Q-002, CF-005 and CF-018 are decided; the vendor window is open under Q-007, which DR-064 names. Six findings: three Critical, one High, two Medium. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 15/15 · screen-at-step items 50/50 · rules 27/27 · acceptance criteria 3/3 · linked Q 2 · linked CF 2 · findings 6 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-007 · Check out to a locker |
| Domain | Shopping and orders |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-007 · `local/workbooks/DF-007.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-007) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-24 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Check out to a locker. |
| Business area | Shopping and orders |
| Actors | Primary: Customer · others: System, Vendor |
| Trigger | Choose Go To Checkout in the shopping cart. |
| Preconditions | The cart contains an item. Locker selection depends on ownership and availability. |
| Inputs | Not stated in the ticket. Implemented: cart lines and quantities, the delivery method, a locker location, a date and a two-hour window, the payment method (CliQ / Bank Transfer for lockers), the confirmation, and on the transfer branch a receipt image. Vendor: accept, or reject with a reason; on the transfer branch, verify the receipt or request a re-upload with a reason. |
| Outputs | Not stated in the ticket. Implemented: an order in PENDING_VENDOR_REVIEW, an ACTIVE locker reservation for the slot with a six-digit access code, a 30-minute stock reservation, a cleared cart and pushes. Later states: TIMED_OUT, REJECTED, VENDOR_ACCEPTED with a payment deadline, CONFIRMED, or CANCELLED on payment expiry. Also a payment-proof record and a tracking timeline. |
| Completion condition | The customer sees confirmation, expiry or rejection. On the accepted transfer path the customer submits proof for vendor review. |
| Upstream dependencies | DF-026 (linking steps DS-208, DS-059) |
| Downstream handoffs | DF-009 (linking steps DS-064, DS-078) |
| Blocking decision | Branch · Q-006 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-060 shows the locker-purchase prompt on the no-locker branch. | Source-derived: met. If the locker dashboard returns no available location, the delivery sheet opens the no-locker gate with *Buy a Locker*, which leads to the DF-027 purchase. Build 19 not observed. | Partially Collected | DF-007-E003, DF-007-E004 |
| AC-2 | DS-063 presents the locker summary on the available path. | Source-derived: met, with two differences. The summary comes after a payment-method step. It shows delivery method, a locker label, location, date and window, payment method and the server price breakdown. The locker label comes from the availability check and is provisional, because the server picks the door at confirm. Build 19 not observed. | Partially Collected | DF-007-E009 |
| AC-3 | DS-066 carries a vendor rejection reason and DS-068 offers receipt submission on the transfer branch. | Source-derived: met. A rejection stores the reason and sends it in the push; tracking shows a rejection banner. After a transfer order is accepted, *Complete Payment* opens Order Approved with a receipt upload and *Submit Payment Proof*. Build 19 not observed. | Partially Collected | DF-007-E016, DF-007-E017, DF-007-E019 |

### Current journey (As-Is)

Implemented (source-derived; not observed in build 19). The customer adds items from reels or product pages and opens the cart. *Go To Checkout* opens a sheet with *Deliver to My Locker* (preselected) and *Deliver to an Address*. The locker option reads the customer's locker dashboard. With no live subscription at any location, a gate offers *Buy a Locker*, which opens the DF-027 purchase. With one, pickup scheduling asks for a location, a date and a two-hour window. The windows that are booked or unavailable are marked. *Check availability* asks the server for a door of the required size. *Continue* opens Choose Payment Method: Cash on Delivery is shown disabled with a reason, and CliQ / Bank Transfer is the only choice. The summary asks the server to prepare and price the checkout. *Confirm Order* creates the order and reserves a door with a six-digit access code, then submits the order to the vendor. The confirmation screen shows the access code. The vendor then has 15, 30 or 240 minutes, depending on the order's class. A rejection carries a reason and releases the door. An acceptance opens a payment window of the same length. The customer sees the vendor's bank and CliQ details and a reference, and uploads a receipt. The vendor verifies the receipt or asks for a new one. Tracking shows the stages up to delivery to the locker.

```mermaid
flowchart LR
  C["Cart: Go To Checkout"] --> S{"Delivery sheet"}
  S -- "Deliver to an Address" --> A["Address path (DF-008)"]
  S -- "Deliver to My Locker" --> D{"Live subscription at a location?"}
  D -- no --> G["No-locker gate: Buy a Locker (DF-027)"]
  D -- yes --> P["Pickup scheduling: location, date, two-hour window"]
  P -- "Check availability (server best match)" --> M["Payment method: COD disabled, CliQ or Bank Transfer"]
  M --> Q["Summary: server quote"]
  Q -- "Confirm Order" --> O["PENDING_VENDOR_REVIEW, door reserved, access code"]
  O --> K["Confirmation: Done to dashboard"]
  O -. "no response in 15, 30 or 240 min" .-> T["TIMED_OUT"]
  O -. "vendor rejects with reason" .-> R["REJECTED, door released"]
  O -. "vendor accepts" .-> V["VENDOR_ACCEPTED, payment window"]
  V --> U["Order Approved: bank, CliQ, reference, upload receipt"]
  U --> W["Payment under review"]
  W -. "re-upload with reason" .-> U
  W -. "vendor verifies" .-> F["CONFIRMED, then preparing to delivered"]
  V -. "window passes" .-> X["CANCELLED, door still held"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-181 · Browse reels and add an item to the cart

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Browse reels and add an item to the cart — Shopping |
| Expected system response (Designed) | Smart Shop help, Smart Shop help → browse reels and add the selected item. The originating Design screens are unspecified. DF-026 contains the Sites browsing example. (Canvas annotation) |
| Observed in build 19 | Not observed. The cart and checkout need sign-in, a backend and a test shop. The isolated runtime stopped at the sign-in screen, which marks the access boundary only (RTB-E014; [RUNTIME.md](../RUNTIME.md), DF-007 row). |
| Source-derived behaviour (Implemented) | Implemented: *Add to cart* on the reel product sheet closes the sheet. A product that needs a colour or size opens the product page first; otherwise the bloc adds the item (DF-007-E001). The reels and Smart Shops screens carry a help button for the Smart Shop topic. Its six paragraphs, in English and Arabic, run from browsing to uploading a transfer receipt (DF-007-E001). Add-to-cart rules are assessed in DF-026. |
| Source-derived reading | Consistent |
| Next state | The item is in the cart; the customer opens the cart (DS-182). |
| Alternative branches | A product with options opens the product page (UI-197). Signed out: a sign-in dialog. Another store's items in the cart: a clear-cart dialog (DF-026). |
| Error scenarios | Add failures appear in a snackbar. Repeated taps add the item again (DF-026-F008). The one-store rule is checked only in the app (DF-026-F003); checkout prepare refuses a cart with more than one vendor (DF-007-E010). |
| Screens | UI-146 |
| Rules | DR-187 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E001 |
| Findings | — (DF-026-F003 and DF-026-F008 apply) |
| Outstanding questions | None: Q-006, Q-002, CF-005 and CF-018 do not affect adding to the cart |

### DS-182 · Open the cart and review quantities

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Open the cart and review quantities — Cart icon |
| Expected system response (Designed) | Cart icon in the Smart Shop instructions → Cart cart and quantity summary. The source icon has no verified screen. (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: My Cart lists lines with increase, decrease and remove controls; decreasing from one removes the line. It shows the store's availability notice and a footer with the server's sub-total, VAT with its percentage, shipping fee and total. *Go To Checkout* and *Send As Gift* sit in a sticky bar (DF-007-E002). The server reads the cart for the token's user and ignores a different `userId` parameter (DF-007-E002). |
| Source-derived reading | Partly consistent: every designed element exists. Each line shows the live price, while the totals and the order use the stored price (DF-026-F001). |
| Next state | *Go To Checkout* (DS-059), or *Send As Gift* (DF-020) |
| Alternative branches | Empty-cart state. Quantity changes are sent to the server. |
| Error scenarios | A failed cart load shows an empty cart with a snackbar (DF-026-F005). |
| Screens | UI-049, UI-146 |
| Rules | DR-055 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E001, DF-007-E002 |
| Findings | — (DF-026-F001 and DF-026-F005 apply) |
| Outstanding questions | None: the linked Q and CF concern what follows *Go To Checkout* |

### DS-059 · Go To Checkout

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Go To Checkout — Delivery-method sheet opens • At checkout |
| Expected system response (Designed) | Cart → Choose Delivery Method (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Go To Checkout* opens the delivery-method sheet with *Deliver to My Locker* (preselected) and *Deliver to an Address* (DF-007-E002, DF-007-E003). No product, registration or ownership rule filters the two options. The locker option first checks for a signed-in user, then loads the locker dashboard. An available location leads to pickup scheduling; none leads to the no-locker gate. The address option always opens the DF-008 address path (DF-007-E003). |
| Source-derived reading | Consistent |
| Next state | Locker branch (DS-060 or DS-062) or address path (DF-008) |
| Alternative branches | *Send As Gift* opens the gift flow (DF-020). |
| Error scenarios | Signed out: snackbar *login required*. Dashboard failure: a snackbar with the server's message, and the sheet stays open (DF-007-E003). |
| Screens | UI-049, UI-050, UI-146 |
| Rules | DR-055, DR-056 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E002, DF-007-E003 |
| Findings | — |
| Outstanding questions | Q-006: which routes the sheet offers for each product, registration status and ownership state. This prevents a verdict on the option set. |

### DS-060 · Deliver to My Locker

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Deliver to My Locker — "Does User Have a Locker?" — NO • No locker |
| Expected system response (Designed) | Choose Delivery Method → No locker prompt (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: if the dashboard returns no available location, the sheet closes and the no-locker gate opens. It shows *You don’t have a locker yet*, *Buy your locker now to start using all our services.*, three benefits, *Buy a Locker* and *Back* (DF-007-E004). A location counts as available when the customer owns a subscription there, or shares one, with status ACTIVE. Neither the end date nor the location's active flag is checked (DF-007-E003, DF-007-E023). The gate offers no address alternative. *Back* returns to the cart, where the sheet can be reopened and the address chosen (DF-007-E003, DF-007-E004). |
| Source-derived reading | Consistent |
| Next state | DS-061, or back to the cart |
| Alternative branches | The address path through the sheet. A subscription awaiting activation counts as no locker. |
| Error scenarios | A location that is listed but inactive passes this step and is refused later at prepare (DF-007-E006). |
| Screens | UI-050, UI-051 |
| Rules | DR-056, DR-057 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E003, DF-007-E004, DF-007-E023 |
| Findings | DF-007-F006 |
| Outstanding questions | Q-006 and CF-018: whether a customer without an available locker may switch to address delivery or Fast Delivery, and where the gate should offer it |

### DS-061 · Buy a Locker

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Buy a Locker |
| Expected system response (Designed) | No locker prompt → off-screen — locker purchase (not drawn) (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Buy a Locker* pushes the buy-locker route with the user ID, which opens the DF-027 purchase flow (DF-007-E004). The cart is kept, and the customer is not returned to checkout. A purchase gives access only after approval and activation by operations. The app also offers no payment step for it (DF-027-F001), so a customer who buys at checkout cannot finish this order in the same session. |
| Source-derived reading | Consistent |
| Next state | DF-027 purchase; the cart remains |
| Alternative branches | *Back* to the cart |
| Error scenarios | Assessed in DF-027 |
| Screens | UI-051 |
| Rules | DR-057 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E004 |
| Findings | — (DF-027-F001 applies) |
| Outstanding questions | None for the step: Q-006 and CF-018 concern alternatives to buying, not the purchase route |

### DS-062 · Deliver to My Locker

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Deliver to My Locker — "Does User Have a Locker?" — YES • Locker available |
| Expected system response (Designed) | Choose Delivery Method → Choose pickup date • Alternate evidence: Choose Delivery Method → Order Summary (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: with an available location, the sheet opens pickup scheduling with a draft marked LOCKER (DF-007-E003, DF-007-E005). The screen has a compact location row; its sheet lists the customer's locations without duplicates. A date panel runs from today to the latest end date of the customer's own subscriptions, or 365 days when that is unknown. Windows last two hours. Booked or unavailable windows come from the slot calendar, which covers 30 days (DF-007-E005, DF-007-E006). The customer picks a location, not a locker or a door; the server chooses the compartment (DF-007-E006). The button reads *Check availability* and changes to *Continue* after a successful check (DF-007-E005). |
| Source-derived reading | Partly consistent: the date, the time slot and the availability check match the design. The customer picks a location rather than a locker. The build also inserts a payment-method step before the summary (CF-005). |
| Next state | DS-063 |
| Alternative branches | Changing the location reloads the calendar. Changing the date or time clears the last availability result. |
| Error scenarios | If the calendar fails to load, every window is offered and the availability check decides (DF-007-E005). Dashboard errors appear in a snackbar. |
| Screens | UI-050, UI-052, UI-053 |
| Rules | DR-056, DR-058 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E003, DF-007-E005, DF-007-E006 |
| Findings | DF-007-F006 |
| Outstanding questions | None for the step: Q-006 and CF-018 concern the no-locker branch, CF-005 the payment step that follows |

### DS-063 · Check availability and continue

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Check availability and continue — Locker available |
| Expected system response (Designed) | Choose pickup date → Order Summary • Alternate evidence: Choose Delivery Method → Order Summary (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Check availability* sends the location, the required size and the window's start and end to the best-match endpoint (DF-007-E005). The server requires an active location and a live subscription for the user there: owned, linked through its lockers, or shared with status ACTIVE. It applies the shared member's door allowance. It then considers active lockers at the location that belong to that subscription or to none. A locker must be AVAILABLE, not requiring or under maintenance, with capacity above zero and at least the required size. It must hold no parcel and have no ACTIVE or PENDING reservation that overlaps the window. The best-ranked locker is returned, and a refusal names its reason (DF-007-E006). Required size: the largest size configured on a cart product, with unconfigured products counted as SMALL. One size is added for 4 to 7 items and two for more, capped at EXTRA_LARGE. The app uses the server's value, and a client may ask only for a larger size (DF-007-E007). *Continue* fills the draft with the location, the locker label returned by the check, the size, the slot and a 120-minute window. It then opens Choose Payment Method: Cash on Delivery is disabled for lockers with a reason, and CliQ / Bank Transfer is selectable (DF-007-E008). The summary calls prepare, which re-runs the match and returns a server quote. It shows items, vendor, *Locker Delivery*, the locker label, location, date and window, payment method, the quoted price breakdown and the return note (DF-007-E009, DF-007-E010). Nothing is reserved before confirm. The draft carries no locker ID, so the server may choose a different door at prepare and again at confirm (DF-007-E009, DF-007-E010). |
| Source-derived reading | Partly consistent: availability and the summary are built. The payment step is inserted, and the summary's locker label is provisional. |
| Next state | DS-064 |
| Alternative branches | Back to scheduling, or a different payment choice |
| Error scenarios | Prepare refusals appear on the summary as the server's text. That covers no door for the slot, location outside the vendor's area, a vendor not taking delivery orders, a cart with more than one vendor and an inactive location. A failed check shows a snackbar and reloads the calendar. The server text is English only (DF-031-F007). A missing quote shows a generic message (DF-007-E005, DF-007-E009, DF-007-E010). |
| Screens | UI-052, UI-053, UI-050 |
| Rules | DR-058, DR-062 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E005, DF-007-E006, DF-007-E007, DF-007-E008, DF-007-E009, DF-007-E010 |
| Findings | DF-007-F001, DF-007-F006 |
| Outstanding questions | CF-005 and Q-002: whether the locker path shows a payment-method step, and which method and labels the summary shows |

### DS-064 · Confirm Order

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Confirm Order — Confirmed by customer |
| Expected system response (Designed) | Order Summary → Pending Vendor Review • Alternate evidence: Order Summary → Tracking (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Confirm Order* ignores repeat taps. It sends the summary payload with the quote ID, the cart version and a deterministic Idempotency-Key header (DF-007-E009, DF-007-E012). In one transaction the server does the following. It replays an existing order for the same user and key. It re-runs prepare and requires the vendor to accept delivery orders. It requires an unchanged quote; otherwise it returns 409 with the new quote, and the app shows it and waits for a second tap. It creates the order from cart prices with the quoted breakdown and stamps the key, which a unique index enforces. It reserves stock for 30 minutes. It reserves the compartment for the slot in a separate transaction: ACTIVE, with a six-digit access code. It copies the reservation and code onto the order and submits the order to the vendor (PENDING_VENDOR_REVIEW, with a deadline). It clears the cart, sets the transfer payment status to PENDING and notifies (DF-007-E010, DF-007-E011, DF-007-E012, DF-007-E014). The response includes the access code (DF-007-E011). The confirmation shows the order reference, status, total and payment method. For the buyer's own order it adds a locker block: locker code and name, reserved size, a copyable access code, pickup window and address. *Done* returns to the dashboard; there is no *Track order* button (DF-007-E013). |
| Source-derived reading | Consistent |
| Next state | PENDING_VENDOR_REVIEW (DS-065, DS-066, DS-067); tracking from the order (DS-069) |
| Alternative branches | Gift orders hide the locker credentials from the sender. Address orders belong to DF-008. |
| Error scenarios | Price changed: the new total, and a second tap is needed. Slot taken: *Selected time slot is no longer available*. Compartment occupied. Door allowance used. Network failure: a snackbar; a retry sends the same key and replays (DF-007-E009, DF-007-E011, DF-007-E012). |
| Screens | UI-053, UI-054, UI-059, UI-146 |
| Rules | DR-062, DR-063 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E009, DF-007-E010, DF-007-E011, DF-007-E012, DF-007-E013 |
| Findings | DF-007-F001, DF-007-F002 |
| Outstanding questions | Q-002 and CF-005: the payment method and labels on the summary and confirmation |

### DS-065 · Order request sits with the vendor

| Field | Value |
|---|---|
| Actor | System |
| User action | Order request sits with the vendor — "no response" → "expire (24hr)" • Vendor does not respond |
| Expected system response (Designed) | Pending Vendor Review → off-screen — request expires • Alternate evidence: Tracking → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the vendor deadline depends on the order's class. The defaults are 15 minutes (instant), 30 (same day) and 240 (scheduled). The legacy 24-hour setting is declared as no longer deciding the deadline, and the CMS edits only that legacy field (DF-007-E014). Three jobs expire unanswered orders. A job every minute sets TIMED_OUT and cancels the locker reservation; it sends no push, releases no stock and writes the note *Vendor did not respond within 24 hours*. A job every five minutes sets TIMED_OUT, releases stock and sends ORDER_EXPIRED, but keeps the door. An hourly job, when its flag is on, sets TIMED_OUT and cancels the reservation (DF-007-E015). Tracking shows the *order expired* banner for TIMED_OUT (DF-007-E019). |
| Source-derived reading | Inconsistent |
| Next state | TIMED_OUT (terminal) |
| Alternative branches | — |
| Error scenarios | Whether the customer is notified, and whether the door and stock are released, depends on which job reaches the order first (DF-007-F004). |
| Screens | UI-054, UI-059 |
| Rules | DR-064 |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E014, DF-007-E015 |
| Findings | DF-007-F004, DF-007-F005 |
| Outstanding questions | The designed 24 hours and the built 15, 30 or 240 minutes need a product decision. Q-007, which DR-064 names in the handoff (not linked to the DF-007 ticket), covers it. Basis of the mismatch: source-derived; build 19 equivalence unproven. |

### DS-066 · Vendor rejects

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Vendor rejects — "reject" • Vendor rejects |
| Expected system response (Designed) | Pending Vendor Review → off-screen — notification with the rejection reason • Alternate evidence: Tracking → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the vendor can reject from PENDING_VENDOR_REVIEW or IN_REVIEW with a reason; without one, the server writes *Vendor rejected the order*. The order becomes REJECTED. The locker reservation is released through the terminal-order release service and the stock is released. ORDER_REJECTED is pushed with the reason (DF-007-E016). Tracking shows the rejection banner (DF-007-E019). |
| Source-derived reading | Consistent |
| Next state | REJECTED (terminal) |
| Alternative branches | — |
| Error scenarios | Reject outside the allowed states is refused (DF-007-E016). |
| Screens | UI-054, UI-059 |
| Rules | DR-065 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E016, DF-007-E019 |
| Findings | — |
| Outstanding questions | None: Q-006, Q-002, CF-005 and CF-018 do not affect the rejection notice |

### DS-067 · Vendor accepts

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Vendor accepts — "accept". applies to online payment per the canvas legend • CliQ branch |
| Expected system response (Designed) | Pending Vendor Review → Order Approved • Alternate evidence: Tracking → Order Approved (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: for a transfer order, the server first requires the vendor to have payable bank or CliQ details. It then sets VENDOR_ACCEPTED with a payment deadline equal to the vendor window and pushes ORDER_APPROVED_PAYMENT_REQUIRED. A non-transfer order is confirmed at once (DF-007-E016). On the order, the customer sees *Complete Payment*, which opens Order Approved (DF-007-E017). That screen shows the vendor, the amount with an exact-amount warning, the bank, account name, IBAN, CliQ and the reference *Order#<number>*, each with a copy button, plus a countdown and the upload box. The server reads the payout details live when the screen loads (SYS-F007, SYS-F008). Acceptance does not re-check the slot or the subscription (DF-007-E016, DF-007-E023). |
| Source-derived reading | Consistent |
| Next state | VENDOR_ACCEPTED (DS-068) |
| Alternative branches | Cash on delivery would auto-confirm, but checkout refuses it for lockers (DF-007-E008). |
| Error scenarios | No payable vendor details: acceptance refused. When the payment window ends, the order becomes CANCELLED and the door stays held (DF-007-F004). |
| Screens | UI-054, UI-058, UI-059, UI-146 |
| Rules | DR-066, DR-067, DR-154, DR-155, DR-156 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E016, DF-007-E017 |
| Findings | DF-007-F004 (SYS-F007, SYS-F008 apply) |
| Outstanding questions | Q-002: when payment is due and what makes it paid; the build ties the payment window to the vendor window |

### DS-068 · Upload receipt, Submit Payment Proof

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Upload receipt, Submit Payment Proof — Customer has paid |
| Expected system response (Designed) | Order Approved → off-screen — vendor verifies, then prepares the order • Alternate evidence: Order Approved → Payment Under Review (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the customer picks an image. The app uploads it through the generic file upload to the `docs` directory and registers the returned URL as the order's proof (DF-007-E017, DF-007-E018). The server requires the owner, a transfer order, VENDOR_ACCEPTED and an open deadline (409 otherwise), with one proof under review at a time. It sets the payment status to PAYMENT_VERIFICATION_PENDING, leaves the order status at VENDOR_ACCEPTED, and notifies the customer and the vendor (DF-007-E017). Order details show *Payment Under Review* (DF-007-E017). The vendor either confirms, or requests a re-upload with one of four reasons or free text (DF-007-E017, DF-007-E026). Confirmation sets CONFIRMED and PAYMENT_CONFIRMED_EXTERNALLY and sends a push. A re-upload request returns the payment status to PENDING with the reason, and the customer sees the reason and can upload again until the deadline. Receipts are publicly served under `/uploads/**` (SYS-F014). The proof accepts any non-empty URL string (DF-007-E017). |
| Source-derived reading | Consistent |
| Next state | Payment under review, then CONFIRMED (preparation, DF-009) or a new upload |
| Alternative branches | A pending proof pauses payment expiry (DF-007-E015). |
| Error scenarios | Upload after the deadline: 409. A second proof while one is under review: refused. Upload failure: a snackbar (DF-007-E017). |
| Screens | UI-058, UI-065 |
| Rules | DR-066, DR-074, DR-155, DR-156 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E017, DF-007-E018, DF-007-E026 |
| Findings | — (SYS-F014, SYS-F001, SYS-F002 apply) |
| Outstanding questions | Q-002: whether a vendor-reviewed transfer receipt is what makes a locker shop order paid |

### DS-069 · Track the order

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Track the order — Entry point not shown |
| Expected system response (Designed) | unverified destination → Tracking (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: from CONFIRMED to COMPLETED the order shows *Track Order*, which opens tracking. Tracking polls every 15 seconds and refreshes on push (DF-007-E019). Steps: Pending vendor; for transfer orders, Waiting for payment and Payment review; Confirmed; Preparing; Ready; Out for delivery; Delivered to locker; Completed. A delivery-partner card shows name, phone, a localized vehicle and the ETA, but no plate. Terminal banners cover expired, rejected and cancelled orders (DF-007-E019). |
| Source-derived reading | Partly consistent: the sequence matches the design, with an added Confirmed step. The plate is not shown. The entry is the order screen. |
| Next state | Delivery and collection (later flows) |
| Alternative branches | Before CONFIRMED the customer follows the order's status chip on order details. |
| Error scenarios | Load failure handling was not traced in detail. |
| Screens | UI-059 |
| Rules | DR-068, DR-157 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E019 |
| Findings | — |
| Outstanding questions | None: the linked Q and CF do not change the tracking design |

### DS-209 · Choose checkout and inspect locker scheduling

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose checkout and inspect locker scheduling — Locker delivery |
| Expected system response (Designed) | Shopping cart → Locker pickup scheduling (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the same path as DS-059 and DS-062. The cart leads to the delivery sheet, and the locker option leads to pickup scheduling (DF-007-E002, DF-007-E003, DF-007-E005). The scheduling screen and its server calendar are those described at DS-062 (DF-007-E006). |
| Source-derived reading | Partly consistent: the Sites design goes from the cart straight to scheduling; the build adds the delivery sheet. |
| Next state | DS-063 |
| Alternative branches | As DS-059 |
| Error scenarios | As DS-062 |
| Screens | UI-158, UI-159 |
| Rules | DR-058 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E002, DF-007-E003, DF-007-E005, DF-007-E006 |
| Findings | — |
| Outstanding questions | None for the scheduling transition; the cart's warning role is CF-018 (UI-158) |

### DS-210 · Read the purchase block

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Read the purchase block — Smart locker is unavailable |
| Expected system response (Designed) | Shopping cart → Locker unavailable at checkout (Canvas annotation) |
| Observed in build 19 | Not observed (behind sign-in; RTB-E014 marks the access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the cart has no locker-availability warning and never blocks purchase. The locker check runs after *Go To Checkout* (DF-007-E002, DF-007-E024). Without a live subscription, the no-locker gate opens (DF-007-E004). When pickup scheduling has no data, it shows a no-active-subscription state with a buy-locker button. That is the closest built state to UI-194; the mapping is probable (DF-007-E005). With a subscription but no free door, unavailable windows are marked and the check returns the server's reason (DF-007-E005, DF-007-E006). No *wait until available* wording exists in the English strings (DF-007-E024). |
| Source-derived reading | Inconsistent |
| Next state | Gate, address path, or another slot or location |
| Alternative branches | Address delivery stays available from the sheet. |
| Error scenarios | — |
| Screens | UI-158, UI-194 |
| Rules | DR-194 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-007-E002, DF-007-E004, DF-007-E005, DF-007-E024 |
| Findings | — |
| Outstanding questions | CF-018 and Q-006: one design blocks purchase, another offers Fast Delivery, and the sheet offers an address. The approved fallback decides what this state should say. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-181 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-007-E001 | Implemented as the Smart Shop help topic on the reels and Smart Shops screens: six paragraphs, in English and Arabic, from browsing to receipt upload, rather than ten steps. No visual equivalence is claimed. |
| DS-182 | UI-049 | Design 4446:306 | "Cart": items, Sub-total, VAT, Shipping fee, Total. Go To Checkout / Send As Gift: Primary screen | Approve | Unverified | Partially Collected | DF-007-E002 | Implemented: lines with quantity controls, sub-total, VAT with its percentage, shipping fee, total, *Go To Checkout* and *Send As Gift*. Line and total prices can differ (DF-026-F001). |
| DS-182 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-007-E001 | The help topic's third paragraph covers the cart. |
| DS-059 | UI-049 | Design 4446:306 | "Cart": items, Sub-total, VAT, Shipping fee, Total. Go To Checkout / Send As Gift: Primary screen | Approve | Unverified | Partially Collected | DF-007-E002 | *Go To Checkout* opens the delivery sheet. |
| DS-059 | UI-050 | Design 4500:313 | "Choose Delivery Method" — Deliver to My Locker / Deliver to an Address: State variant (sheet) | Notes only | Unverified | Partially Collected | DF-007-E003 | Implemented: both options, with the locker preselected; nothing filters them by product or ownership. Which options apply is Q-006. |
| DS-059 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-007-E001 | Help paragraph four names both delivery options. |
| DS-060 | UI-050 | Design 4500:313 | "Choose Delivery Method" — Deliver to My Locker / Deliver to an Address: State variant (sheet) | Notes only | Unverified | Partially Collected | DF-007-E003 | The locker option reads the dashboard; no available location leads to the gate. The fallback is Q-006 and CF-018. |
| DS-060 | UI-051 | Design 4497:326 | "You don't have a locker yet" — Buy a Locker: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E004 | Implemented: title, subtitle, three benefits, *Buy a Locker*, *Back*. The gate offers no address alternative (CF-018). |
| DS-061 | UI-051 | Design 4497:326 | "You don't have a locker yet" — Buy a Locker: Primary screen | Approve | Unverified | Partially Collected | DF-007-E004 | *Buy a Locker* opens the DF-027 purchase. Whether the gate should also offer address delivery is CF-018. |
| DS-062 | UI-050 | Design 4500:313 | "Choose Delivery Method" — Deliver to My Locker / Deliver to an Address: State variant (sheet) | Notes only | Unverified | Partially Collected | DF-007-E003 | With an available location the sheet opens pickup scheduling. The option set is Q-006. |
| DS-062 | UI-052 | Design 4447:515 | "Choose pickup date": locker, calendar, time slot, "Check availability": Reference image (pasted screenshot) | Approve | Unverified | Partially Collected | DF-007-E005 | Implemented: a location row, a date panel, two-hour windows with unavailable ones marked, and *Check availability*. The customer picks a location, not a locker. |
| DS-062 | UI-053 | Design 4461:465 | "Order Summary … Please review your order before confirming." — Confirm Order: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E009 | Reached after the payment-method step, not straight from scheduling (CF-005). |
| DS-063 | UI-052 | Design 4447:515 | "Choose pickup date": locker, calendar, time slot, "Check availability": Reference image (pasted screenshot) | Approve | Unverified | Partially Collected | DF-007-E005, DF-007-E006 | The check calls the server's best match. Success changes the button to *Continue*; a refusal shows the server's reason. |
| DS-063 | UI-053 | Design 4461:465 | "Order Summary … Please review your order before confirming." — Confirm Order: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E009 | Implemented: items, vendor, *Locker Delivery*, locker label, location, date and window, *CliQ / Bank Transfer*, the server price breakdown, the return note and *Confirm Order*. The locker label is provisional. Payment wording is CF-005. |
| DS-063 | UI-050 | Design 4500:313 | "Choose Delivery Method" — Deliver to My Locker / Deliver to an Address: State variant (sheet) | Notes only | Unverified | Partially Collected | DF-007-E003 | The alternate design path from the sheet to the summary is not built; the sheet leads to scheduling. |
| DS-064 | UI-053 | Design 4461:465 | "Order Summary … Please review your order before confirming." — Confirm Order: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E009, DF-007-E012 | *Confirm Order* ignores repeat taps. A price change shows the new total and waits for a second tap. |
| DS-064 | UI-054 | Design 4447:518 | "Order Confirmed": Order ID, "Pending Vendor Review", total, payment method, locker details, Access code — Done: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-007-E013 | Implemented: order reference, status, total, payment method, locker code and name, reserved size, a copyable access code, the pickup window and the address. *Done* goes to the dashboard. Payment wording is CF-005. |
| DS-064 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-007-E019 | Tracking opens from the order, not from the confirmation. |
| DS-064 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Approve | Unverified | Partially Collected | DF-007-E001 | Help paragraph five covers the summary and confirmation. |
| DS-065 | UI-054 | Design 4447:518 | "Order Confirmed": Order ID, "Pending Vendor Review", total, payment method, locker details, Access code — Done: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-007-E013 | The confirmation shows only the initial status; expiry appears in tracking. Payment wording is CF-005. |
| DS-065 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-007-E015, DF-007-E019 | TIMED_OUT shows the *order expired* banner. Whether a push is sent depends on the job (DF-007-F004). |
| DS-066 | UI-054 | Design 4447:518 | "Order Confirmed": Order ID, "Pending Vendor Review", total, payment method, locker details, Access code — Done: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-007-E013 | Initial status only; the rejection appears in tracking and in the push. |
| DS-066 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-007-E016, DF-007-E019 | REJECTED shows the rejection banner; the push carries the reason. |
| DS-067 | UI-054 | Design 4447:518 | "Order Confirmed": Order ID, "Pending Vendor Review", total, payment method, locker details, Access code — Done: Reference image (pasted screenshot) | Notes only | Unverified | Partially Collected | DF-007-E013 | Initial status only. |
| DS-067 | UI-058 | Design 4525:747 | "Order Approved": vendor payment details incl. CliQ Number and reference. upload receipt. Submit Payment Proof: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E017 | Implemented: approved header, vendor, amount with an exact-amount warning, bank, account name, IBAN, CliQ and reference with copy buttons, countdown, upload box and *Submit Payment Proof*. Timing and method are Q-002. |
| DS-067 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-007-E019 | Waiting-for-payment step for transfer orders. |
| DS-067 | UI-146 | Design 5309:1100, Design 5311:1107 | "Smart Shop – How to Order", 10 steps, Arabic and English: Help content | Notes only | Unverified | Partially Collected | DF-007-E001 | Help paragraph six describes *Complete Payment* and the receipt upload. |
| DS-068 | UI-058 | Design 4525:747 | "Order Approved": vendor payment details incl. CliQ Number and reference. upload receipt. Submit Payment Proof: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E017, DF-007-E018 | The receipt goes through the generic upload to the public `docs` directory (SYS-F014) and is then registered as the proof. Q-002. |
| DS-068 | UI-065 | Design 4552:574 | "Order Details" — Payment Under Review. "Payment Proof Uploaded … Review": State variant | Notes only | Unverified | Partially Collected | DF-007-E017 | Order details show a *Payment Under Review* chip while a proof is pending. Q-002. |
| DS-069 | UI-059 | Design 4539:475 | "Tracking": status timeline and Delivery Partner card: Primary screen | Approve | Unverified | Partially Collected | DF-007-E019 | The steps match, with an added Confirmed step. The partner card has name, phone, vehicle and ETA, but no plate. |
| DS-209 | UI-158 | Sites 30:6312 | Shopping cart: Screen | Approve | Unverified | Partially Collected | DF-007-E002, DF-007-E024 | The same cart as UI-049. The cart shows no locker warning (CF-018). |
| DS-209 | UI-159 | Sites 40:507 | Locker pickup scheduling: Screen | Approve | Unverified | Partially Collected | DF-007-E005, DF-007-E006 | The same pickup scheduling as UI-052. |
| DS-210 | UI-158 | Sites 30:6312 | Shopping cart: Screen | Notes only | Unverified | Partially Collected | DF-007-E002, DF-007-E024 | The cart never blocks purchase or warns (DR-194, CF-018). |
| DS-210 | UI-194 | Sites 1528:674 | Locker unavailable at checkout: Status or form state | Notes only | Unverified | Partially Collected | DF-007-E005, DF-007-E024 | Closest built state: the no-subscription state of pickup scheduling, with a buy-locker button (probable mapping). There is no *wait until available* text. |
| — | UI-055 | Design 4500:506 | "Select Delivery Address": pin, address details — Save & Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E003 | No DF-007 step uses it; the address path is DF-008. Whether address delivery is the fallback when no locker is available is CF-018. |
| — | UI-056 | Design 4516:407 | "Choose Payment Method": Cash on Delivery / CliQ / Bank Transfer — Continue: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E008 | The locker path uses it too: Cash on Delivery disabled with the reason, CliQ / Bank Transfer selectable, *Continue* enabled after a choice. The design draws this screen only in the address path (CF-005). |
| — | UI-057 | Design 4525:625 | Same screen with "Payment Process" steps expanded: State variant | Notes only | Unverified | Partially Collected | DF-007-E008 | The Payment Process card appears when CliQ / Bank Transfer is selected (CF-005, Q-002). |
| — | UI-066 | Design 4552:706 | "Payment Proof Review" — Verify Payment / Request Re-upload: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E017, DF-007-E026 | Vendor proof review with *Verify Payment* and *Request Re-upload*. No DF-007 step; Q-002 is open. |
| — | UI-069 | Design 4565:559 | "Payment Verified!" — Start Preparing Order / Done: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E026 | Vendor *Payment Verified* state with *Start Preparing Order* and *Done* (Q-002). |
| — | UI-075 | Design 4570:559 | Package QR label: order, package code, Print Label / Download QR / Continue, with the reminder text: Modal | Notes only | Unverified | Partially Collected | DF-007-E026 | Vendor package-label dialog with print and save. No DF-007 step, and the handoff marks the navigation endpoint unverified; vendor side (DF-009). |
| — | UI-067 | Design 4607:2211 | "Reason for Re-upload": free text, four common reasons, Submit: Modal | Notes only | Unverified | Partially Collected | DF-007-E026 | Re-upload dialog: free text, four quick reasons, *Submit* (Q-002). |
| — | UI-074 | Design 4630:1921 | "Order Details" — Preparing. Ready For Delivery: State variant | Notes only | Unverified | Partially Collected | DF-007-E026 | Vendor action in PREPARING is *Ready For Delivery*. No DF-007 step; vendor side (DF-009). |
| — | UI-072 | Design 4630:2655 | "Order Details" — Confirmed. Start Preparing: State variant | Notes only | Unverified | Partially Collected | DF-007-E026 | Vendor action in CONFIRMED is *Start preparing*. No DF-007 step; vendor side (DF-009). |
| — | UI-077 | Design 4630:2336 | "Order Details" — Ready For Delivery. "Assign a Captine": State variant | Notes only | Unverified | Partially Collected | DF-007-E026 | Vendor action in READY_FOR_DELIVERY is *Assign a Captain*. No DF-007 step; vendor side (DF-009). |
| — | UI-078 | Design 4570:2555 | "Assign Captain": captain list with Available / Busy / Offline: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E026 | Assign Captain screen. Captain availability states were not traced. No DF-007 step. |
| — | UI-079 | Design 4570:2035, Design 5132:1352 | "Captain Assigned!" — captain, vehicle, ETA, tracking number: Primary screen | Notes only | Unverified | Partially Collected | DF-007-E026 | Captain Assigned screen with captain, vehicle, ETA and tracking number. No DF-007 step. |
| — | UI-164 | Sites 95:2275 | Store items search: Screen | Notes only | Unverified | Partially Collected | DF-007-E027 | No DF-007 step or rule uses it, and the handoff gives no transition into it from this flow. DF-026 assesses it in its browsing role. |
| — | UI-174 | Sites 453:864 | Smart Shops: Screen | Notes only | Unverified | Partially Collected | DF-007-E027 | Same as UI-164. |
| — | UI-197 | Sites 1830:977 | Product size and color choices: State / layout variant | Notes only | Unverified | Partially Collected | DF-007-E001, DF-007-E027 | Same as UI-164. The product page opens when a reel item has options. |
| — | UI-198 | Sites 1833:846 | Reel product details with Fast Delivery: Screen | Notes only | Unverified | Partially Collected | DF-007-E024 | The reel sheet has no Fast Delivery label; the code removed the chip on purpose (CF-018). |

### Screen observations

- **Language.** The English keys of the checkout screens were read. The Arabic file was checked for the help topic only. Server refusal texts, such as *No available lockers found for the selected time slot*, are English and are shown verbatim on the summary and in snackbars (DF-031-F007).
- **Wording.** The payment-method footer says *Your information is secure and encrypted.* The default transport does not support that statement (SYS-F001, SYS-F002).
- **Locker label.** The summary shows the locker returned by the availability check, but the server picks the door again at prepare and at confirm. The confirmation shows the reserved door and size.
- **Confirmation exit.** *Done* goes to the dashboard. Reaching tracking needs the order list.
- **Not assessed.** Large text, right-to-left layout at runtime and TalkBack. Figma is unavailable, so no visual equivalence is claimed.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-055 · The cart shows items with quantity, sub-total, VAT (%), shipping fee and total, with "Go To Checkout" and "Send As Gift".

| Field | Value |
|---|---|
| Requirement | The cart shows items with quantity, sub-total, VAT (%), shipping fee and total, with "Go To Checkout" and "Send As Gift". |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens the cart |
| Enforced at | App: [`CartFooter` cart_screen.dart:91-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L91-L98) and [`_buildStickyCheckoutBar` cart_screen.dart:139-188](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L139-L188). Backend: the cart read bound to the token. |
| Implementation behaviour | Implemented: the footer values come from the server cart; quantity changes go to the server (DF-007-E002). |
| User-facing behaviour | Implemented: every listed element is present (DF-007-E002). |
| Exceptions | Line prices can differ from the totals (DF-026-F001). |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E002 |
| Rationale | The design is clear and no linked Q or CF changes the cart's content. Approval covers the cart role in this flow; the price mismatch belongs to DF-026. |
| Findings | — (DF-026-F001) |

### DR-056 · The checkout chooser offers delivery to a smart locker or to an address.

| Field | Value |
|---|---|
| Requirement | The checkout chooser offers delivery to a smart locker or to an address. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer selects Go To Checkout |
| Enforced at | App: [`showChooseDeliveryMethodSheet` choose_delivery_method_sheet.dart:21-28](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L21-L28) |
| Implementation behaviour | Implemented: two options, locker preselected, no filter (DF-007-E003). |
| User-facing behaviour | Implemented: *Deliver to My Locker* and *Deliver to an Address* with subtitles (DF-007-E003). |
| Exceptions | Signed out: the locker option shows *login required*. |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E003 |
| Rationale | Q-006 decides which routes apply to each product, registration status and ownership state, so the option set cannot be approved yet. |
| Findings | — |

### DR-057 · Choosing locker delivery without owning a locker leads to a prompt to buy one.

| Field | Value |
|---|---|
| Requirement | Choosing locker delivery without owning a locker leads to a prompt to buy one. |
| Supporting evidence | Handoff: Explicit design text · Business policy · authorization / role · Approval pending; actor Customer; when Customer chooses locker delivery without owning a locker |
| Enforced at | App: [`_onLockerOptionTap` choose_delivery_method_sheet.dart:196-232](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L196-L232); server: dashboard locations with status ACTIVE |
| Implementation behaviour | Implemented: "has a locker" means at least one location where the customer owns or shares a subscription with status ACTIVE (DF-007-E003). |
| User-facing behaviour | Implemented: the no-locker gate with *Buy a Locker* (DF-007-E004). |
| Exceptions | A shared member counts as having a locker. A subscription past its end date still counts (DF-007-F006). |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E003, DF-007-E004 |
| Rationale | The blocking question Q-006, with CF-018, decides whether buying is the only fallback or one of several. |
| Findings | DF-007-F006 |

### DR-058 · With a locker, the customer picks the locker, a date and a time slot and checks availability before continuing.

| Field | Value |
|---|---|
| Requirement | With a locker, the customer picks the locker, a date and a time slot and checks availability before continuing. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer with a locker selects locker delivery |
| Enforced at | App: [`_continueEnhancedCheckout` select_locker_screen.dart:827-855](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/select_locker_screen.dart#L827-L855). Backend: [`findAssignableLockers` LockerSlotAvailabilityService.kt:47-84](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerSlotAvailabilityService.kt#L47-L84) |
| Implementation behaviour | Implemented: the server checks availability on location, size and window, and re-checks at prepare and at confirm. The size comes from the cart's products (DF-007-E006, DF-007-E007). |
| User-facing behaviour | Implemented: location, date, two-hour window and *Check availability*; *Continue* only after a successful check (DF-007-E005). |
| Exceptions | The customer picks a location, not a locker. The calendar fails open when it cannot load. |
| Consistency | Partly consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E005, DF-007-E006, DF-007-E007 |
| Rationale | The rule is clear, and no linked Q or CF affects scheduling. Choosing a location instead of a locker is a reasonable reading for a customer whose lockers are interchangeable; the design owner may confirm. |
| Findings | — |

### DR-059 · Address delivery asks the customer to set a map pin and provide building or landmark.

| Field | Value |
|---|---|
| Requirement | Address delivery asks the customer to set a map pin and provide building or landmark. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Address delivery / Address selected |
| Enforced at | Address path (DF-008); entered from [`_onAddressOptionTap` choose_delivery_method_sheet.dart:234-243](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L234-L243) |
| Implementation behaviour | Not traced in this flow; assessed in DF-008. |
| User-facing behaviour | Not traced in this flow. |
| Exceptions | — |
| Consistency | Not applicable to the locker path |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E003 |
| Rationale | The rule belongs to the address path. Its place in this flow, as a fallback when no locker is available, is open under CF-018 and Q-006. |
| Findings | — |

### DR-060 · The shop checkout offers Cash on Delivery and CliQ / Bank Transfer, paid directly to the vendor.

| Field | Value |
|---|---|
| Requirement | The shop checkout offers Cash on Delivery and CliQ / Bank Transfer, paid directly to the vendor. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer reaches payment-method selection |
| Enforced at | App: [`_isCashAllowed` choose_payment_method_screen.dart:39-42](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L39-L42). Backend: [`LOCKER` CheckoutService.kt:625-642](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L625-L642) |
| Implementation behaviour | Implemented: the server accepts only Cash on Delivery or bank transfer, and refuses cash for locker delivery, gifts included (DF-007-E008). |
| User-facing behaviour | Implemented: Cash on Delivery is shown disabled on the locker path with *Not available for locker delivery — there is nobody at the locker to hand the cash to.* CliQ / Bank Transfer says it is paid directly to the vendor (DF-007-E008). |
| Exceptions | Locker orders: transfer only. |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E008 |
| Rationale | Which methods apply on the locker path is CF-005 under Q-002. The build's locker restriction is a defensible answer, but it is not yet approved. |
| Findings | — |

### DR-062 · Before confirming, the customer reviews items, vendor, delivery method, locker and time, payment method, subtotal, delivery fee and total.

| Field | Value |
|---|---|
| Requirement | Before confirming, the customer reviews items, vendor, delivery method, locker and time, payment method, subtotal, delivery fee and total. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer reviews an order before confirmation |
| Enforced at | App: [`df_locker_details` checkout_summary_screen.dart:389-487](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L389-L487); backend: prepare returns the quote |
| Implementation behaviour | Implemented: every amount comes from the server quote. Without a quote the summary does not open (DF-007-E009, DF-007-E010). |
| User-facing behaviour | Implemented: items, vendor, delivery method, locker label, location, date and window, payment method, price breakdown and return note (DF-007-E009). |
| Exceptions | The locker label is provisional. |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E009, DF-007-E010 |
| Rationale | CF-005 decides the payment wording on the locker summary. |
| Findings | — |

### DR-063 · A confirmed order shows its ID, status "Pending Vendor Review", total, payment method, and for locker delivery the locker, an access code and the pickup window.

| Field | Value |
|---|---|
| Requirement | A confirmed order shows its ID, status "Pending Vendor Review", total, payment method, and for locker delivery the locker, an access code and the pickup window. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Order placed |
| Enforced at | App: [`showsLockerCredentialsOnSuccess` order_confirmed_screen.dart:135-192](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_confirmed/order_confirmed_screen.dart#L135-L192). Backend: the reservation summary in the checkout response |
| Implementation behaviour | Implemented: the reservation's access code is copied onto the order and returned in the checkout response (DF-007-E011). |
| User-facing behaviour | Implemented: every listed element, plus the reserved size and the locker address. Gift senders see no credentials (DF-007-E013). |
| Exceptions | The same code is also returned to other parties and logged (DF-007-F002). |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E011, DF-007-E013 |
| Rationale | The payment-method label on the confirmation is CF-005 (one design picture shows *Cash on delivery*). |
| Findings | DF-007-F002 |

### DR-064 · The shop-order annotation specifies expiry after 24 hours without a vendor response.

| Field | Value |
|---|---|
| Requirement | The shop-order annotation specifies expiry after 24 hours without a vendor response. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor Customer; when Vendor has not responded to the submitted shop order |
| Enforced at | Backend: [`deadlineFor` VendorApprovalWindowResolver.kt:35-36](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindowResolver.kt#L35-L36), [`DEFAULT_SCHEDULED_MINUTES` VendorApprovalWindow.kt:36-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindow.kt#L36-L38), [`responseDeadlineHours` OrderProperties.kt:80-100](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/config/OrderProperties.kt#L80-L100) |
| Implementation behaviour | Implemented: 15, 30 or 240 minutes by order class. The 24-hour field is declared legacy and is not used for the deadline (DF-007-E014). |
| User-facing behaviour | Implemented: the order expires and tracking shows *order expired*; a push is sent only by one of the three jobs (DF-007-E015, DF-007-E019). |
| Exceptions | The CMS edits only the legacy hours field (DF-007-E014). |
| Consistency | Inconsistent |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence IDs | DF-007-E014 |
| Rationale | The code contradicts the designed 24 hours on an exact citation; basis source-derived, build 19 equivalence unproven. Whether 24 hours or the class windows is the policy is open under Q-007, which DR-064 names (not linked to the DF-007 ticket). |
| Findings | DF-007-F005 |

### DR-065 · When the vendor rejects an order, the rejection reason is shown to the customer in a notification.

| Field | Value |
|---|---|
| Requirement | When the vendor rejects an order, the rejection reason is shown to the customer in a notification. |
| Supporting evidence | Handoff: Explicit design text · Business policy · operational notification · Approval pending; actor Vendor and customer; when Vendor rejects |
| Enforced at | Backend: [`vendorRejectOrder` OrderWorkflowService.kt:197-270](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L197-L270) |
| Implementation behaviour | Implemented: the reason is stored, with a default when blank. ORDER_REJECTED carries it. The door and stock are released (DF-007-E016). |
| User-facing behaviour | Implemented: the push, and the tracking rejection banner (DF-007-E019). |
| Exceptions | — |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E016 |
| Rationale | Clear, suitable, and not affected by the linked Q and CF. |
| Findings | — |

### DR-066 · After approval the order payment layout shows vendor bank and CliQ details plus a reference to quote.

| Field | Value |
|---|---|
| Requirement | After approval the order payment layout shows vendor bank and CliQ details plus a reference to quote. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Vendor accepted. CliQ / Bank Transfer |
| Enforced at | Backend: [`paymentInstructions` OrderPaymentGateService.kt:57-89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L57-L89); app: Order Approved |
| Implementation behaviour | Implemented: for the owner, only for a transfer order in VENDOR_ACCEPTED. Amount, bank, account name, IBAN, CliQ, the reference *Order#<number>*, the deadline and the last rejection reason (DF-007-E017). |
| User-facing behaviour | Implemented: rows with copy buttons and an exact-amount warning (DF-007-E017). |
| Exceptions | The details are read live from the vendor's payout record (SYS-F007, SYS-F008). |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E017 |
| Rationale | Q-002 decides when payment is due and what makes it paid. |
| Findings | — (SYS-F007, SYS-F008) |

### DR-067 · Canvas legend: Cash on Delivery → "Order Confirmed and approved". Online Payment → "Upload Payment Proof".

| Field | Value |
|---|---|
| Requirement | Canvas legend: Cash on Delivery → "Order Confirmed and approved". Online Payment → "Upload Payment Proof". |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor and customer; when Payment method |
| Enforced at | Backend: [`vendorAcceptOrder` OrderWorkflowService.kt:99-192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L99-L192) |
| Implementation behaviour | Implemented: on acceptance, a transfer order goes to the payment gate and any other order is confirmed (DF-007-E016). |
| User-facing behaviour | Implemented: *Complete Payment* leads to the upload (DF-007-E017). |
| Exceptions | Cash on Delivery cannot reach a locker order (DF-007-E008). |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E016, DF-007-E017 |
| Rationale | Q-002 and CF-005 decide which branch applies to locker orders. |
| Findings | — |

### DR-068 · Order tracking shows this status sequence: Pending Vendor Response, Waiting for Payment, Payment Under Review, Preparing Order, Ready for Delivery, Out for Delivery, Delivered to Locker "or" Delivered, Completed. Plus the delivery partner's name, vehicle, plate and estimated arrival.

| Field | Value |
|---|---|
| Requirement | Order tracking shows this status sequence: Pending Vendor Response, Waiting for Payment, Payment Under Review, Preparing Order, Ready for Delivery, Out for Delivery, Delivered to Locker "or" Delivered, Completed. Plus the delivery partner's name, vehicle, plate and estimated arrival. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Customer; when Customer opens order tracking |
| Enforced at | App: [`_storeSteps` order_tracking_timeline.dart:351-417](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/order_tracking_timeline.dart#L351-L417), [`_DeliveryPartnerCard` order_tracking_screen.dart:718-775](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_tracking_screen.dart#L718-L775) |
| Implementation behaviour | Implemented: the designed sequence, plus a Confirmed step. The payment steps appear only for transfer orders (DF-007-E019). |
| User-facing behaviour | Implemented: the timeline, and a partner card with name, phone, vehicle and ETA (DF-007-E019). |
| Exceptions | No plate: a search of the tracking screen for `plate` found nothing (DF-007-E019). |
| Consistency | Partly consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E019 |
| Rationale | The design is clear, and the linked Q and CF do not change it. The missing plate is a gap to confirm against the delivery-partner data. |
| Findings | — |

### DR-074 · After upload, the order displays Payment Under Review and remains in Pending.

| Field | Value |
|---|---|
| Requirement | After upload, the order displays Payment Under Review and remains in Pending. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Vendor; when Customer has uploaded transfer proof |
| Enforced at | Backend: [`uploadProof` OrderDeliveryFlowControllers.kt:43-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L43-L110) and the gate service |
| Implementation behaviour | Implemented: the payment status becomes PAYMENT_VERIFICATION_PENDING while the order stays VENDOR_ACCEPTED (DF-007-E017). |
| User-facing behaviour | Implemented: a *Payment Under Review* chip on order details, and the tracking review step (DF-007-E017, DF-007-E019). |
| Exceptions | — |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E017 |
| Rationale | Q-002 decides what makes the order paid. |
| Findings | — |

### DR-076 · The compact re-upload form offers Submit. The full-page version offers Reject Payment.

| Field | Value |
|---|---|
| Requirement | The compact re-upload form offers Submit. The full-page version offers Reject Payment. |
| Supporting evidence | Handoff: Uncertain interpretation · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Evidence needs correction |
| Enforced at | Vendor app: [`_ReuploadReasonDialog` vendor_order_proof_review_screen.dart:917-1040](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L917-L1040) |
| Implementation behaviour | Implemented: one compact dialog with *Submit*. No *Reject Payment* label exists in the English strings (DF-007-E026). |
| User-facing behaviour | Vendor side; not traced further (DF-009). |
| Exceptions | — |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E026 |
| Rationale | The handoff marks the rule as an uncertain interpretation of two variants, and Q-002 is open. |
| Findings | — |

### DR-079 · "Start Preparing" changes the status to Preparing and moves the order to the Preparing card.

| Field | Value |
|---|---|
| Requirement | "Start Preparing" changes the status to Preparing and moves the order to the Preparing card. |
| Supporting evidence | Handoff: Explicit design text · Business policy · state transition · Approval pending; actor Vendor; when Order Confirmed / Confirmed |
| Enforced at | Vendor app: [`_startPreparingButton` action_widget.dart:96-160](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L96-L160) |
| Implementation behaviour | Implemented: CONFIRMED shows *Start preparing*. A transfer order in VENDOR_ACCEPTED shows no lifecycle action until it is paid (DF-007-E026). |
| User-facing behaviour | Vendor side; the dashboard card move is assessed in DF-009. |
| Exceptions | Whether the server refuses preparation of an unpaid transfer order was not traced. |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E026 |
| Rationale | Clear and suitable; no linked Q or CF affects it. |
| Findings | — |

### DR-080 · On "Ready For Delivery" the vendor is told to print or download the package QR code and that it must be placed on the package to complete dispatch.

| Field | Value |
|---|---|
| Requirement | On "Ready For Delivery" the vendor is told to print or download the package QR code and that it must be placed on the package to complete dispatch. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Vendor; when Ready For Delivery pressed / Preparing |
| Enforced at | Vendor app: [`_PackageLabelDialog` package_label_dialog.dart:43-52](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/package_label_dialog.dart#L43-L52) |
| Implementation behaviour | Implemented: *Ready For Delivery* in PREPARING generates a label; the dialog offers print and save (DF-007-E026). |
| User-facing behaviour | Vendor side; the reminder text was not read (DF-009). |
| Exceptions | — |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E026 |
| Rationale | Clear and suitable; no linked Q or CF affects it. |
| Findings | — |

### DR-154 · The transfer instructions say vendor payment details appear after vendor approval.

| Field | Value |
|---|---|
| Requirement | The transfer instructions say vendor payment details appear after vendor approval. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Customer selects CliQ or bank transfer |
| Enforced at | App: [`df_cliq_note` en.json:612](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L612); backend: instructions only in VENDOR_ACCEPTED |
| Implementation behaviour | Implemented: the server gives instructions only after acceptance (DF-007-E017). |
| User-facing behaviour | Implemented: *Payment details will be shown after the vendor approves your order.* (DF-007-E008). |
| Exceptions | — |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E008, DF-007-E017 |
| Rationale | Q-002 decides when payment is due. |
| Findings | — |

### DR-155 · The transfer instructions request the exact amount and an uploaded receipt.

| Field | Value |
|---|---|
| Requirement | The transfer instructions request the exact amount and an uploaded receipt. |
| Supporting evidence | Handoff: Explicit design text · Business policy · financial · Approval pending; actor Customer; when Vendor has approved a transfer order |
| Enforced at | App: [`df_submit_payment_proof` order_payment_screen.dart:194-261](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L194-L261) |
| Implementation behaviour | Implemented: the server amount is the final or total amount; one proof under review at a time (DF-007-E017). |
| User-facing behaviour | Implemented: an exact-amount warning and an upload box (DF-007-E017). |
| Exceptions | Any non-empty URL is accepted as the proof (DF-007-E017). |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E017 |
| Rationale | Q-002 decides what makes the order paid. |
| Findings | — (SYS-F014) |

### DR-156 · Vendor verification is shown before order preparation.

| Field | Value |
|---|---|
| Requirement | Vendor verification is shown before order preparation. |
| Supporting evidence | Handoff: Depicted example · Business policy · service behavior · Approval pending; actor Vendor; when Vendor reviews customer transfer proof before preparation |
| Enforced at | Vendor app: [`confirmOrderPaymentProof` vendor_order_proof_review_screen.dart:186-220](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L186-L220); backend: confirm sets CONFIRMED |
| Implementation behaviour | Implemented: confirming the proof sets CONFIRMED. Preparation is offered from CONFIRMED (DF-007-E017, DF-007-E026). |
| User-facing behaviour | Implemented: the vendor sees *Payment Verified* with *Start Preparing Order* (DF-007-E026). |
| Exceptions | A server-side refusal to prepare unpaid transfer orders was not traced. |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E017, DF-007-E026 |
| Rationale | Q-002 decides whether vendor verification of a receipt is what makes the order paid. |
| Findings | — |

### DR-160 · A blurry receipt is a listed re-upload reason.

| Field | Value |
|---|---|
| Requirement | A blurry receipt is a listed re-upload reason. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Vendor requests new proof |
| Enforced at | Vendor app: [`_kQuickReasons` vendor_order_proof_review_screen.dart:26-50](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L26-L50); customer: [`rejectReasonLabelKey` order_payment_screen.dart:31-46](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L31-L46) |
| Implementation behaviour | Implemented: RECEIPT_BLURRY is a fixed reason code (DF-007-E017, DF-007-E026). |
| User-facing behaviour | Implemented: *Receipt image is blurry* for the vendor and on the customer's re-upload banner. |
| Exceptions | A re-upload request does not reopen the payment window, so the order can be cancelled at the original deadline although the customer has paid. The payment gate is shared with address checkout, where this is recorded (DF-008-F001). |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E017, DF-007-E026 |
| Rationale | Part of the receipt review that Q-002 may change. |
| Findings | — (DF-008-F001 applies) |

### DR-161 · Missing transfer reference, an incorrect amount and wrong/incomplete proof are listed reasons.

| Field | Value |
|---|---|
| Requirement | Missing transfer reference, an incorrect amount and wrong/incomplete proof are listed reasons. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Request Re-upload pressed / Vendor requests new proof |
| Enforced at | As DR-160 |
| Implementation behaviour | Implemented: MISSING_REFERENCE, AMOUNT_MISMATCH and WRONG_OR_INCOMPLETE, plus OTHER for free text (DF-007-E017, DF-007-E026). |
| User-facing behaviour | Implemented: matching labels for the vendor and the customer. |
| Exceptions | — |
| Consistency | Consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E017, DF-007-E026 |
| Rationale | As DR-160. |
| Findings | — |

### DR-187 · “Add to Cart” adds the selected item to the cart.

| Field | Value |
|---|---|
| Requirement | “Add to Cart” adds the selected item to the cart. |
| Supporting evidence | Handoff: Explicit design text · Policy described in design · Approval pending; actor Customer; when Customer chooses Add to Cart |
| Enforced at | App: [`onAddToCart` 360_shop_screen.dart:430-437](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/360_shop_screen.dart#L430-L437) |
| Implementation behaviour | Implemented: a product without options is added directly; one with options opens the product page (DF-007-E001). |
| User-facing behaviour | Implemented, as assessed in DF-026. |
| Exceptions | Repeated taps add again (DF-026-F008). |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E001 |
| Rationale | Clear and suitable; agrees with DF-026. |
| Findings | — |

### DR-194 · The cart warns to wait until the smart locker becomes available.

| Field | Value |
|---|---|
| Requirement | The cart warns to wait until the smart locker becomes available. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Smart locker is unavailable |
| Enforced at | Not in the cart: [`_buildStickyCheckoutBar` cart_screen.dart:139-188](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L139-L188) has no locker check; the probable counterpart is [`_buildNoData` select_locker_screen.dart:857-903](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/select_locker_screen.dart#L857-L903) |
| Implementation behaviour | Implemented: availability is checked after *Go To Checkout*; the cart does not block purchase (DF-007-E002, DF-007-E024). |
| User-facing behaviour | Implemented: gate, no-subscription state or marked windows; no *wait until available* wording (DF-007-E005, DF-007-E024). |
| Exceptions | — |
| Consistency | Inconsistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E002, DF-007-E024 |
| Rationale | CF-018 records conflicting designs: block, Fast Delivery or address. A verdict waits for its answer. The same reading appears in DF-026. |
| Findings | — |

### DR-195 · This variant advertises Fast Delivery to customers without a locker.

| Field | Value |
|---|---|
| Requirement | This variant advertises Fast Delivery to customers without a locker. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Reel detail variant |
| Enforced at | [`tags` product_feature_tags.dart:197-201](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/product_feature_tags.dart#L197-L201) |
| Implementation behaviour | Implemented (declared in the code): the Fast Delivery chip was removed because no product declares a delivery speed. No Fast Delivery string or route exists (DF-007-E024). |
| User-facing behaviour | Implemented: no Fast Delivery label. |
| Exceptions | — |
| Consistency | Not implemented |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E024 |
| Rationale | Whether Fast Delivery exists is CF-018. The absence is deliberate in code, and the assessment waits for the answer (as in DF-026). |
| Findings | — |

### DR-196 · The reel annotation requests white text on dark backgrounds and #24255F on light backgrounds.

| Field | Value |
|---|---|
| Requirement | The reel annotation requests white text on dark backgrounds and #24255F on light backgrounds. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when A product reel displays caption text over its video |
| Enforced at | [`kAppPrimary` app_colors.dart:4](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/app_colors.dart#L4); reel sheet |
| Implementation behaviour | Implemented: both colours are used, on fixed backings rather than chosen by the background (DF-026-E010, cited in DF-007-E024). |
| User-facing behaviour | Not observed. |
| Exceptions | — |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E024 |
| Rationale | The annotation could not be viewed (D06), and DF-026 asks the design owner to confirm (DF-026-R03). |
| Findings | — |

### DR-157 · For locker delivery the customer is instructed to scan the code on the locker screen. The expected outcome is access to the order door.

| Field | Value |
|---|---|
| Requirement | For locker delivery the customer is instructed to scan the code on the locker screen. The expected outcome is access to the order door. |
| Supporting evidence | Handoff: Explicit design text · Business policy · validation · Approval pending; actor Customer; when Customer collects a shop order at a locker |
| Enforced at | Backend: [`openLockerForCollection` OrderController.kt:144-160](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L144-L160), [`validateStrictCollectionGrant` LockerServiceClientImpl.kt:179-225](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L179-L225) |
| Implementation behaviour | Implemented: collection opens the door through an API bound to the caller. It requires the reservation's owner, order, locker and access code, an ACTIVE hold and an open access window (DF-007-E025). Scanning a code shown on the locker screen was not traced. |
| User-facing behaviour | Not traced; collection follows DS-069 in later flows. |
| Exceptions | No hardware was contacted. The device gateway is off for locker flows by default (DF-007-E025). |
| Consistency | Partly consistent |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-007-E025 |
| Rationale | Collection lies outside this flow's steps. The access method (scan, code or app) belongs to the collection flows and Q-004, which is not linked here. |
| Findings | — (DF-007-F002 concerns the code's exposure) |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Pricing is protected: the server prices from the cart and a re-checked quote, and the client cannot change an amount. Money paths have gaps. Any token holder can cancel a paid order, and no refund state exists (DF-007-F003). The vendor and payment windows are far shorter than designed (DF-007-F005). Customers can book doors after their subscription has ended (DF-007-F006). Payout details are read live and not snapshotted (SYS-F007, SYS-F008). | DF-007-E010, DF-007-E014, DF-007-E022, DF-007-E023 | DF-007-F003, DF-007-F005, DF-007-F006, DF-007-R04, DF-007-R05 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The locker path is complete from cart to tracking. Open decisions: the no-locker fallback (Q-006, CF-018), the payment step and labels on the locker path (CF-005, Q-002), and the vendor window. A customer sent to buy a locker cannot finish the order, because the purchase needs operations and has no in-app payment (DF-027-F001). | DF-007-E003, DF-007-E004, DF-007-E008, DF-007-E024 | DF-007-R06, Q-006, Q-002, CF-005, CF-018 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The steps are clear and price changes are handled carefully. Friction: the gate has no address option; the confirmation has no tracking link; the summary's locker label may change; server refusals are English only (DF-031-F007); the calendar fails open. | DF-007-E004, DF-007-E005, DF-007-E009, DF-007-E013 | DF-007-R06 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strong points: the Idempotency-Key header with a unique index, a per-locker lock with occupancy, overlap and allowance checks, a server size rule that never goes smaller, cash refused for lockers, and owner checks on payment instructions and proofs. Gaps: identity from the query on checkout and best match (DF-007-F001); the access code in the order list and logs, with a non-cryptographic generator (DF-007-F002); cancel with no owner check (DF-007-F003); inconsistent terminal clean-up (DF-007-F004). The reservation commits in its own transaction; an orphan after a later failure is untraced (notes). Shared issues: SYS-F001, SYS-F002, SYS-F003, SYS-F012, SYS-F013, SYS-F014. | DF-007-E011, DF-007-E012, DF-007-E015, DF-007-E020, DF-007-E021, DF-007-E022 | DF-007-F001, DF-007-F002, DF-007-F003, DF-007-F004, DF-007-R01, DF-007-R02, DF-007-R03 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Operators cannot set the active vendor windows from the CMS snapshot; its 24-hour field does nothing (DF-007-F005). Whether a customer is told about expiry depends on job timing. Doors held by expired orders stay blocked until slot end plus grace. Live access codes appear in info logs. | DF-007-E014, DF-007-E015, DF-007-E021 | DF-007-F004, DF-007-F005, DF-007-R03, DF-007-R04 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Give customers without an available locker a clear reason and a direct alternative: address delivery from the gate and from the scheduling refusal, and the purchase route when no subscription exists. This keeps carts that would otherwise stop at the gate. | DF-007-E003, DF-007-E004, DF-007-E005 | DF-007-R06 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Blocked. No step of this flow was observed in build 19. The cart and checkout need sign-in, a backend, a fictional customer with a locker subscription and a test shop with stock. The isolated runtime stopped at the sign-in screen (RTB-E014, cited as the access boundary only; [RUNTIME.md](../RUNTIME.md), reachability row DF-007). No screenshot of this flow exists, so no OBS block is recorded. |
| Entry point | Cart, *Go To Checkout* (signed in). Tracking: the order screen, *Track Order*. Transfer payment: the order screen, *Complete Payment*. |
| Evidence still needed | Use the approved non-production backend with fictional customers (one with an owned subscription, one shared member, one with none), a fictional vendor with payout details, and no real transfer. Capture each step in English and Arabic: the gate, scheduling with unavailable windows, a failed check, the payment step, the summary, a price change, confirmation with a retry after a forced timeout, vendor rejection, vendor timeout for each class, acceptance, receipt upload, re-upload and confirmation, payment expiry, and tracking. Check door state after each terminal outcome. Retest DF-007-F001 to DF-007-F003 with a guest token and a second customer. Do not operate lockers. |

## 8. Source traceability

Roots: mobile `mobile-codex-release-feedback-20261025/`; backend `3lababee-new/src/main/kotlin/org/cyber/alababee/`; migrations `3lababee-new/src/main/resources/db/migration/`; cms `3lababee-cms-portal-only/`.

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06). Nodes kept: Design 5309:1100, 5311:1107, 4446:306, 4500:313, 4497:326, 4447:515, 4461:465, 4447:518, 4539:475, 4525:747, 4552:574, 4500:506, 4516:407, 4525:625, 4552:706, 4565:559, 4570:559, 4607:2211, 4630:1921, 4630:2655, 4630:2336, 4570:2555, 4570:2035, 5132:1352; Sites 30:6312, 40:507, 1528:674, 95:2275, 453:864, 1830:977, 1833:846; notes 4447:729, 4446:163, 4446:164, 4447:517, 4447:520, 4447:524, 4447:531, 4447:533, 4447:535, 4447:537, 4607:2049, Sites 1528:642 | — | — | The designed transitions rest on handoff text | — |
| All | APK | Unverified: not reachable without sign-in and a backend; runtime stopped at sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-181 | Flutter | [`onAddToCart` 360_shop_screen.dart:430-437](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/360_shop_screen.dart#L430-L437) | `onAddToCart` | 430-437 | Add from the reel sheet; options open the product page | DF-007-E001 |
| DS-181 | Flutter | [`FeatureHelpTopic` feature_help_button.dart:8-21](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/feature_help_button.dart#L8-L21) | `FeatureHelpTopic` | 8-21 | Smart Shop help topic | DF-007-E001 |
| DS-181 | Flutter | [`feature_help_smart_shop_steps` en.json:1221-1224](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1221-L1224) | `feature_help_smart_shop_steps` | 1221-1224 | Six-paragraph help text | DF-007-E001 |
| DS-182 | Flutter | [`CartFooter` cart_screen.dart:91-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L91-L98) | `CartFooter` | 91-98 | Server sub-total, VAT and percentage, shipping fee, total | DF-007-E002 |
| DS-182 | Flutter | [`IncreaseQuantityEvent` cart_screen.dart:123-135](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L123-L135) | `IncreaseQuantityEvent` | 123-135 | Quantity controls; decreasing from one removes the line | DF-007-E002 |
| DS-182 | Backend | [`requireCartOwner` CartController.kt:198-210](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/cart/CartController.kt#L198-L210) | `requireCartOwner` | 198-210 | Cart bound to the token (records a confirmed earlier cross-user read) | DF-007-E002, DF-007-E020 |
| DS-059 | Flutter | [`_buildStickyCheckoutBar` cart_screen.dart:139-188](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L139-L188) | `_buildStickyCheckoutBar` | 139-188 | *Go To Checkout* opens the sheet; *Send As Gift* opens the gift flow; no locker check | DF-007-E002, DF-007-E024 |
| DS-059 | Flutter | [`showChooseDeliveryMethodSheet` choose_delivery_method_sheet.dart:21-28](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L21-L28) | `showChooseDeliveryMethodSheet` | 21-28 | Delivery sheet | DF-007-E003 |
| DS-059 | Flutter | [`_onAddressOptionTap` choose_delivery_method_sheet.dart:234-243](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L234-L243) | `_onAddressOptionTap` | 234-243 | Address always offered | DF-007-E003 |
| DS-060, DS-062 | Flutter | [`_onLockerOptionTap` choose_delivery_method_sheet.dart:196-232](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L196-L232) | `_onLockerOptionTap` | 196-232 | Signed-in check; dashboard; scheduling or gate | DF-007-E003 |
| DS-060 | Backend | [`getUserLockerDashboard` UserLockerDashboardController.kt:25-50](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/UserLockerDashboardController.kt#L25-L50) | `getUserLockerDashboard` | 25-50 | Caller from the token | DF-007-E003 |
| DS-060 | Backend | [`getAvailableLocations` UserLockerDashboardService.kt:372-407](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/UserLockerDashboardService.kt#L372-L407) | `getAvailableLocations` | 372-407 | Status ACTIVE only; end date deliberately not checked | DF-007-E003, DF-007-E023 |
| DS-060 | Flutter | [`NoLockerGateScreen` no_locker_gate_screen.dart:15](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/no_locker_gate_screen.dart#L15) | `NoLockerGateScreen` | 15 | No-locker gate | DF-007-E004 |
| DS-061 | Flutter | [`_onBuyLocker` no_locker_gate_screen.dart:156-168](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/no_locker_gate_screen.dart#L156-L168) | `_onBuyLocker` | 156-168 | Buy a Locker opens DF-027 | DF-007-E004 |
| DS-062 | Flutter | [`SelectLockerScreen` select_locker_screen.dart:353-363](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/select_locker_screen.dart#L353-L363) | `SelectLockerScreen` | 353-363 | Scheduling with the draft | DF-007-E005 |
| DS-062 | Flutter | [`_buildCompactLocationRow` select_locker_screen.dart:513-566](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/select_locker_screen.dart#L513-L566) | `_buildCompactLocationRow` | 513-566 | Location row and picker | DF-007-E005 |
| DS-062 | Flutter | [`ChoosePickupDatePanel` select_locker_screen.dart:461-490](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/select_locker_screen.dart#L461-L490) | `ChoosePickupDatePanel` | 461-490 | Date panel; booked and unavailable windows | DF-007-E005 |
| DS-062 | Flutter | [`_maxSelectableLockerDay` select_locker_screen.dart:781-788](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/select_locker_screen.dart#L781-L788) | `_maxSelectableLockerDay` | 781-788 | Cap at the latest end date of owned subscriptions, else 365 days | DF-007-E005, DF-007-E023 |
| DS-062 | Flutter | [`_loadSlotCalendar` select_locker_bloc.dart:374-407](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/bloc/select_locker_bloc.dart#L374-L407) | `_loadSlotCalendar` | 374-407 | Calendar; a failure leaves every window open | DF-007-E005 |
| DS-062, DS-209 | Backend | [`getAvailability` LockerSlotCalendarService.kt:44-113](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerSlotCalendarService.kt#L44-L113) | `getAvailability` | 44-113 | Past, no compartment free, door allowance used | DF-007-E006 |
| DS-063 | Flutter | [`checkAvailability` select_locker_bloc.dart:409-452](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/bloc/select_locker_bloc.dart#L409-L452) | `checkAvailability` | 409-452 | Location, size, start and end sent to best match | DF-007-E005 |
| DS-063 | Flutter | [`requiredLockerSize` select_locker_bloc.dart:523-533](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/bloc/select_locker_bloc.dart#L523-L533) | `requiredLockerSize` | 523-533 | Server size first, item count as fallback | DF-007-E007 |
| DS-063 | Backend | [`findBestMatchLocker` LockerController.kt:64-111](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/other/LockerController.kt#L64-L111) | `findBestMatchLocker` | 64-111 | `userId` taken from the query | DF-007-E006, DF-007-E020 |
| DS-063 | Backend | [`findBestMatchLocker` AdminLockerServiceImpl.kt:64-145](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/AdminLockerServiceImpl.kt#L64-L145) | `findBestMatchLocker` | 64-145 | Location, subscription, allowance, assignable lockers, reasons | DF-007-E006 |
| DS-063 | Backend | [`findAssignableLockers` LockerSlotAvailabilityService.kt:47-84](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerSlotAvailabilityService.kt#L47-L84) | `findAssignableLockers` | 47-84 | Own or unassigned lockers; eligibility; occupancy; overlap; ranking | DF-007-E006 |
| DS-063 | Backend | [`isPhysicallyEligible` LockerEligibilitySupport.kt:42-74](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/domain/support/LockerEligibilitySupport.kt#L42-L74) | `isPhysicallyEligible` | 42-74 | Status AVAILABLE, maintenance, capacity, size | DF-007-E006 |
| DS-063 | Backend | [`inWindow` MemberDoorBudgetGate.kt:38-71](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/capacity/MemberDoorBudgetGate.kt#L38-L71) | `inWindow` | 38-71 | Shared-member door allowance | DF-007-E006 |
| DS-063 | Backend | [`isLive` AccessibleSubscriptionResolver.kt:35-55](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/access/AccessibleSubscriptionResolver.kt#L35-L55) | `isLive` | 35-55 | Owned, linked or shared; status ACTIVE only | DF-007-E006, DF-007-E023 |
| DS-063 | Backend | [`atLeast` CartLockerSizeCalculator.kt:27-70](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/locker/CartLockerSizeCalculator.kt#L27-L70) | `atLeast` | 27-70 | Largest product size plus quantity bands, capped; client only bigger | DF-007-E007 |
| DS-063 | Backend | [`cartRequiredLockerSize` Product.kt:728-736](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L728-L736) | `cartRequiredLockerSize` | 728-736 | Per-product size | DF-007-E007 |
| DS-063 | DB | [`required_locker_size` V130__product_required_locker_size.sql:11-13](../../local/source/3lababee-new/src/main/resources/db/migration/V130__product_required_locker_size.sql#L11-L13) | `required_locker_size` | 11-13 | Product size column | DF-007-E007 |
| DS-063 | Flutter | [`_continueEnhancedCheckout` select_locker_screen.dart:827-855](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/select_locker_screen.dart#L827-L855) | `_continueEnhancedCheckout` | 827-855 | Draft filled; payment method next | DF-007-E005 |
| DS-063 | Flutter | [`_isCashAllowed` choose_payment_method_screen.dart:39-42](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L39-L42) | `_isCashAllowed` | 39-42 | Cash on delivery only for home delivery | DF-007-E008 |
| DS-063 | Backend | [`LOCKER` CheckoutService.kt:625-642](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L625-L642) | `LOCKER` | 625-642 | Cash refused for locker; gifts not exempt | DF-007-E008 |
| DS-063 | Flutter | [`_load` checkout_summary_screen.dart:71-121](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L71-L121) | `_load` | 71-121 | Prepare and quote; no quote shows an error | DF-007-E009 |
| DS-063 | Flutter | [`_checkoutBody` checkout_summary_screen.dart:145-179](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L145-L179) | `_checkoutBody` | 145-179 | Locker payload: location, size, slot, duration; no locker ID | DF-007-E009 |
| DS-063 | Flutter | [`df_locker_details` checkout_summary_screen.dart:389-487](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L389-L487) | `df_locker_details` | 389-487 | Summary rows, price breakdown, return note | DF-007-E009 |
| DS-063 | Backend | [`prepareCheckout` EnhancedCheckoutController.kt:50-67](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/EnhancedCheckoutController.kt#L50-L67) | `prepareCheckout` | 50-67 | `userId` taken from the query | DF-007-E010, DF-007-E020 |
| DS-063 | Backend | [`prepareCheckout` CheckoutService.kt:553-628](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L553-L628) | `prepareCheckout` | 553-628 | E-mail, cart, single vendor, active store, methods | DF-007-E010, DF-007-E020 |
| DS-063 | Backend | [`isWithinVendorDeliveryArea` CheckoutService.kt:768-771](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L768-L771) | `isWithinVendorDeliveryArea` | 768-771 | Vendor delivery area | DF-007-E006 |
| DS-063 | Backend | [`findBestMatchLockerWithSizeFallback` CheckoutService.kt:790-823](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L790-L823) | `findBestMatchLockerWithSizeFallback` | 790-823 | Re-match at prepare; refusal reasons | DF-007-E006 |
| DS-064 | Flutter | [`_onConfirmOrder` checkout_summary_screen.dart:232-290](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/checkout_summary_screen.dart#L232-L290) | `_onConfirmOrder` | 232-290 | Tap guard; 409 shows the new price; no automatic resubmit | DF-007-E009, DF-007-E012 |
| DS-064 | Flutter | [`_checkoutIdempotencyKey` locker_dashboard_repository_imp.dart:156-163](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/locker_dashboard_repository_imp.dart#L156-L163) | `_checkoutIdempotencyKey` | 156-163 | Deterministic header value from user and payload | DF-007-E012 |
| DS-064 | Backend | [`smartCheckout` EnhancedCheckoutController.kt:109-128](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/EnhancedCheckoutController.kt#L109-L128) | `smartCheckout` | 109-128 | `userId` taken from the query; access code in the response message | DF-007-E010, DF-007-E011, DF-007-E020 |
| DS-064 | Backend | [`smartCheckoutWithReservation` CheckoutService.kt:100-128](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L100-L128) | `smartCheckoutWithReservation` | 100-128 | Replay by key; prepare re-run | DF-007-E010, DF-007-E012 |
| DS-064 | Backend | [`requireUnchangedQuote` CheckoutService.kt:130-152](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L130-L152) | `requireUnchangedQuote` | 130-152 | Money never read from the request | DF-007-E010 |
| DS-064 | Backend | [`idempotencyKey` CheckoutService.kt:208-215](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L208-L215) | `idempotencyKey` | 208-215 | Key stamped before stock and locker work | DF-007-E012 |
| DS-064 | DB | [`ux_orders_user_idempotency` V77__order_idempotency_key.sql:8-12](../../local/source/3lababee-new/src/main/resources/db/migration/V77__order_idempotency_key.sql#L8-L12) | `ux_orders_user_idempotency` | 8-12 | Unique index per user and key | DF-007-E012 |
| DS-064 | Backend | [`createOrderReservation` CheckoutService.kt:236-284](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L236-L284) | `createOrderReservation` | 236-284 | Reservation for the slot; error mapping; stock release; code logged | DF-007-E011, DF-007-E021 |
| DS-064 | Backend | [`createOrderReservation` ReservationService.kt:84-229](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L84-L229) | `createOrderReservation` | 84-229 | Separate transaction; lock; occupancy; overlap; allowance; ACTIVE with code | DF-007-E011 |
| DS-064 | Backend | [`findConflictingReservations` LockerReservationRepository.kt:392-399](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/repo/LockerReservationRepository.kt#L392-L399) | `findConflictingReservations` | 392-399 | ACTIVE or PENDING overlap | DF-007-E011 |
| DS-064 | Backend | [`generateAccessCode` ReservationService.kt:397-399](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/ReservationService.kt#L397-L399) | `generateAccessCode` | 397-399 | Six digits from the default random generator | DF-007-E011, DF-007-E021 |
| DS-064 | Backend | [`submitToVendor` OrderService.kt:320-378](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L320-L378) | `submitToVendor` | 320-378 | PENDING_VENDOR_REVIEW with a deadline | DF-007-E014 |
| DS-064 | Flutter | [`showsLockerCredentialsOnSuccess` order_confirmed_screen.dart:135-192](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_confirmed/order_confirmed_screen.dart#L135-L192) | `showsLockerCredentialsOnSuccess` | 135-192 | Locker block with access code; hidden from gift senders | DF-007-E013 |
| DS-064 | Flutter | [`goDashboard` order_confirmed_screen.dart:210-227](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_confirmed/order_confirmed_screen.dart#L210-L227) | `goDashboard` | 210-227 | *Done* goes to the dashboard | DF-007-E013 |
| DS-065 | Backend | [`deadlineFor` VendorApprovalWindowResolver.kt:35-36](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindowResolver.kt#L35-L36) | `deadlineFor` | 35-36 | Class-based deadline | DF-007-E014 |
| DS-065 | Backend | [`DEFAULT_SCHEDULED_MINUTES` VendorApprovalWindow.kt:36-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindow.kt#L36-L38) | `DEFAULT_SCHEDULED_MINUTES` | 36-38 | 15, 30 and 240 minutes | DF-007-E014 |
| DS-065 | Backend | [`responseDeadlineHours` OrderProperties.kt:80-100](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/config/OrderProperties.kt#L80-L100) | `responseDeadlineHours` | 80-100 | The 24-hour field declared as no longer deciding | DF-007-E014 |
| DS-065 | CMS | [`responseDeadlineHours` page.tsx:372](../../local/source/3lababee-cms-portal-only/src/app/dashboard/settings/app-configs/page.tsx#L372) | `responseDeadlineHours` | 372 | The CMS edits only the legacy field | DF-007-E014 |
| DS-065 | Backend | [`checkVendorResponseTimeouts` OrderScheduler.kt:27-34](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduler.kt#L27-L34) | `checkVendorResponseTimeouts` | 27-34 | Job every minute | DF-007-E015 |
| DS-065 | Backend | [`handleVendorTimeouts` OrderScheduler.kt:78-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduler.kt#L78-L110) | `handleVendorTimeouts` | 78-110 | TIMED_OUT; reservation cancelled; push commented out; "24 hours" note | DF-007-E015 |
| DS-065 | Backend | [`expireVendorResponseOne` DeliveryFlowScheduledJobs.kt:88-104](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt#L88-L104) | `expireVendorResponseOne` | 88-104 | TIMED_OUT; stock released; ORDER_EXPIRED; door kept | DF-007-E015 |
| DS-065 | Backend | [`processExpiredVendorReviews` OrderScheduledJobs.kt:45-58](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/scheduled/OrderScheduledJobs.kt#L45-L58) | `processExpiredVendorReviews` | 45-58 | Hourly job behind a flag | DF-007-E015 |
| DS-065 | Backend | [`releaseFor` OrderLockerReservationReleaseService.kt:12-30](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderLockerReservationReleaseService.kt#L12-L30) | `releaseFor` | 12-30 | Declared terminal-order release; not used by expiry | DF-007-E015 |
| DS-065 | Backend | [`expireElapsedReservations` LockerReservationExpiryJob.kt:43-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerReservationExpiryJob.kt#L43-L65) | `expireElapsedReservations` | 43-65 | Holds expire only after slot end plus grace | DF-007-E015 |
| DS-066 | Backend | [`vendorRejectOrder` OrderWorkflowService.kt:197-270](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L197-L270) | `vendorRejectOrder` | 197-270 | REJECTED; release; push with reason | DF-007-E016 |
| DS-067 | Backend | [`vendorAcceptOrder` OrderWorkflowService.kt:99-192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L99-L192) | `vendorAcceptOrder` | 99-192 | Payable-details check; VENDOR_ACCEPTED with deadline; push | DF-007-E016 |
| DS-067 | Backend | [`paymentDeadlineFor` VendorApprovalWindowResolver.kt:48-49](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/approval/VendorApprovalWindowResolver.kt#L48-L49) | `paymentDeadlineFor` | 48-49 | Payment window equals the vendor window | DF-007-E014 |
| DS-067 | Backend | [`paymentInstructions` OrderPaymentGateService.kt:57-89](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L57-L89) | `paymentInstructions` | 57-89 | Owner; transfer; VENDOR_ACCEPTED; live payout details; reference | DF-007-E017 |
| DS-067, DS-068 | Flutter | [`orderPaymentScreen` action_widget.dart:230-318](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/widgets/action_widget.dart#L230-L318) | `orderPaymentScreen` | 230-318 | *Complete Payment* and *Track Order* for the customer | DF-007-E017, DF-007-E019 |
| DS-068 | Flutter | [`uploadOrderPaymentProof` order_payment_screen.dart:123-139](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L123-L139) | `uploadOrderPaymentProof` | 123-139 | Generic upload to `docs`, then proof registration | DF-007-E017, DF-007-E018 |
| DS-068 | Backend | [`uploadProof` OrderDeliveryFlowControllers.kt:43-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L43-L110) | `uploadProof` | 43-110 | Gate endpoints with the caller from the token | DF-007-E017 |
| DS-068 | Backend | [`reject` OrderPaymentGateService.kt:197-226](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L197-L226) | `reject` | 197-226 | Re-upload with reason; payment back to PENDING | DF-007-E017 |
| DS-068 | Backend | [`uploadFiles` FileUploadController.kt:27-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/FileUploadController.kt#L27-L66) | `uploadFiles` | 27-66 | Any caller; caller-chosen directory | DF-007-E018 |
| DS-068 | Backend | [`persistFile` ImageStorageService.kt:258-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L258-L288) | `persistFile` | 258-288 | Random name under the public upload root | DF-007-E018 |
| DS-068 | Backend | [`addResourceHandler` WebMvcConfig.kt:15-21](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/WebMvcConfig.kt#L15-L21) | `addResourceHandler` | 15-21 | `/uploads/**` served from disk | DF-007-E018 |
| DS-068 | Flutter | [`_ReuploadReasonDialog` vendor_order_proof_review_screen.dart:917-1040](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart#L917-L1040) | `_ReuploadReasonDialog` | 917-1040 | Vendor re-upload reasons | DF-007-E026 |
| DS-069 | Flutter | [`_storeSteps` order_tracking_timeline.dart:351-417](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/order_tracking_timeline.dart#L351-L417) | `_storeSteps` | 351-417 | Tracking stages | DF-007-E019 |
| DS-069 | Flutter | [`_terminalBanner` order_tracking_screen.dart:469-509](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_tracking_screen.dart#L469-L509) | `_terminalBanner` | 469-509 | Expired, rejected and cancelled banners | DF-007-E019 |
| DS-069 | Flutter | [`_DeliveryPartnerCard` order_tracking_screen.dart:718-775](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_tracking_screen.dart#L718-L775) | `_DeliveryPartnerCard` | 718-775 | Name, phone, vehicle, ETA; no plate | DF-007-E019 |
| DS-210 | Flutter | [`_buildNoData` select_locker_screen.dart:857-903](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/select_locker/select_locker_screen.dart#L857-L903) | `_buildNoData` | 857-903 | No-subscription state with buy-locker button (probable UI-194) | DF-007-E005 |
| DS-210 | Flutter | [`tags` product_feature_tags.dart:197-201](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/product_feature_tags.dart#L197-L201) | `tags` | 197-201 | Fast Delivery chip removed on purpose | DF-007-E024 |
| — | Backend | [`getUserOrders` OrderController.kt:45-58](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L45-L58) | `getUserOrders` | 45-58 | Order list for any `userId` | DF-007-E021 |
| — | Backend | [`enrichOrderResponse` OrderHistoryService.kt:376-411](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderHistoryService.kt#L376-L411) | `enrichOrderResponse` | 376-411 | List items built with the full response | DF-007-E021 |
| — | Backend | [`lockerAccessCode` OrdersEntity.kt:354-399](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrdersEntity.kt#L354-L399) | `lockerAccessCode` | 354-399 | Response includes the access code and the courier ID | DF-007-E021 |
| — | Backend | [`openLockerForDelivery` OrderController.kt:127-142](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L127-L142) | `openLockerForDelivery` | 127-142 | Courier ID and code from the request | DF-007-E021 |
| — | Backend | [`deliveryPersonOpenLocker` OrderService.kt:894-948](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L894-L948) | `deliveryPersonOpenLocker` | 894-948 | Checks parameter equals the stored courier, IN_TRANSIT and code | DF-007-E021 |
| — | Backend | [`openLocker` LockerServiceClientImpl.kt:88-102](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/client/LockerServiceClientImpl.kt#L88-L102) | `openLocker` | 88-102 | Strict owner check only for legs that take a parcel out | DF-007-E021, DF-007-E025 |
| — | Backend | [`cancelOrder` OrderController.kt:404-432](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/controller/OrderController.kt#L404-L432) | `cancelOrder` | 404-432 | No caller identity | DF-007-E022 |
| — | Backend | [`cancelOrder` OrderService.kt:1114-1144](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderService.kt#L1114-L1144) | `cancelOrder` | 1114-1144 | No owner check; `cancelledBy` from the body; holds and stock released | DF-007-E022 |
| — | Backend | [`canCancel` OrderStateValidator.kt:78-86](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderStateValidator.kt#L78-L86) | `canCancel` | 78-86 | Every non-terminal status, including after payment | DF-007-E022 |
| — | DB | [`order_number_seq` V19__add_order_number_to_orders.sql:7](../../local/source/3lababee-new/src/main/resources/db/migration/V19__add_order_number_to_orders.sql#L7) | `order_number_seq` | 7 | Sequential order numbers | DF-007-E021, DF-007-E022 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Signed out at the locker option | DS-059 | Permission | Source-derived | A sign-in prompt | Snackbar *login required* | Partially Collected | DF-007-E003 | — |
| NS-2 Dashboard fails to load | DS-059 | Offline | Source-derived | Proposed (platform practice): a message and a retry | Snackbar with the server's message; the sheet stays open | Partially Collected | DF-007-E003 | — |
| NS-3 No live subscription (none, awaiting activation, cancelled) | DS-060 | Validation | Source-derived | Designed: the buy prompt | No-locker gate; prepare would refuse with *No active subscription for this location* | Partially Collected | DF-007-E003, DF-007-E004, DF-007-E006 | — (Q-006) |
| NS-4 Subscription past its end date but still ACTIVE | DS-060, DS-063 | Validation | Source-derived | Proposed (platform practice): refused once the term ends | Accepted; slots after the end date are also accepted; no job expires subscriptions | Verified | DF-007-E023 | DF-007-F006 |
| NS-5 Location listed but inactive | DS-063 | Validation | Source-derived | Not offered | Listed by the dashboard; refused at prepare (*Selected locker location is invalid or inactive*) | Partially Collected | DF-007-E003, DF-007-E006 | — |
| NS-6 Location outside the vendor's delivery area | DS-063 | Validation | Source-derived | A clear refusal | *Vendor doesn't deliver to this locker.* (English only) | Partially Collected | DF-007-E006 | — |
| NS-7 Locker out of service or under maintenance | DS-063 | Hardware | Source-derived | Excluded | Excluded unless AVAILABLE and maintenance acceptable. Device connectivity is not checked at booking (no device call in the checkout path) | Partially Collected | DF-007-E006, DF-007-E025 | — |
| NS-8 Compartment still holds a parcel | DS-063, DS-064 | Hardware | Source-derived | Excluded | Excluded by the occupancy filter. At confirm: *That locker still has a parcel inside it* | Partially Collected | DF-007-E006, DF-007-E011 | — |
| NS-9 No door of the required size free | DS-063 | Validation | Source-derived | A clear refusal with alternatives | Windows marked *no compartment free*. The check fails with the reason. Prepare refuses; there is no smaller fallback | Partially Collected | DF-007-E005, DF-007-E006, DF-007-E007 | — |
| NS-10 Cart larger than the largest size | DS-063 | Validation | Source-derived | Proposed (platform practice): split or refuse | Size capped at EXTRA_LARGE; no split across doors; physical fit unverified | Partially Collected | DF-007-E007 | — |
| NS-11 Shared member's door allowance used | DS-063 | Validation | Source-derived | A clear refusal | Windows marked *door allowance used*; refusal says the shared lockers are used | Partially Collected | DF-007-E006 | — |
| NS-12 Two customers race for the last door | DS-064 | Concurrency | Source-derived | One wins; the other gets a clear message | A per-locker lock and an overlap check. The loser gets *Selected time slot is no longer available*; its stock is released and its order rolled back. Not reproduced | Partially Collected | DF-007-E011 | — |
| NS-13 Slot calendar fails to load | DS-062 | Offline | Source-derived | Proposed (platform practice): say the calendar is unavailable | Every window offered; the check is authoritative | Partially Collected | DF-007-E005 | — |
| NS-14 Price changes between summary and confirm | DS-064 | Validation | Source-derived | The customer agrees to the new price | 409 with a new quote; new total shown; a second tap needed | Partially Collected | DF-007-E009, DF-007-E010 | — |
| NS-15 Double tap, or retry after a timeout | DS-064 | Idempotency | Source-derived | One order | Tap guard; deterministic header value; replay by key; unique index. The same basket, slot and location ordered again on purpose would return the old order | Partially Collected | DF-007-E012 | — |
| NS-16 Cash on delivery for a locker | DS-063 | Validation | Source-derived | Designed: cash offered (CF-005) | App disables it with a reason; server refuses | Partially Collected | DF-007-E008 | — (CF-005) |
| NS-17 Vendor paused or not taking delivery orders | DS-063, DS-064 | Validation | Source-derived | A clear refusal | Refused at prepare and confirm | Partially Collected | DF-007-E010 | — |
| NS-18 Cart with items from two vendors | DS-063 | Validation | Source-derived | Refused | Refused at prepare (the app-only rule is DF-026-F003) | Partially Collected | DF-007-E010 | — |
| NS-19 Vendor does not respond | DS-065 | Timeout | Source-derived | Designed: expiry after 24 hours with notice | TIMED_OUT after 15, 30 or 240 minutes; push and door release depend on the job | Verified | DF-007-E014, DF-007-E015 | DF-007-F004, DF-007-F005 |
| NS-20 Vendor rejects | DS-066 | State transition | Source-derived | Designed: reason in a notification | REJECTED; reason pushed; door and stock released | Partially Collected | DF-007-E016 | — |
| NS-21 Vendor accepts a transfer order without payout details | DS-067 | Validation | Source-derived | Refused | Acceptance refused | Partially Collected | DF-007-E016 | — |
| NS-22 Customer does not pay within the window | DS-067 | Timeout | Source-derived | Proposed (platform practice): cancel and free the door | CANCELLED (payment expired); stock released; door still held | Verified | DF-007-E015 | DF-007-F004 |
| NS-23 Proof pending at the deadline | DS-068 | Timeout | Source-derived | Not cancelled while under review | Expiry skipped while a proof is pending | Partially Collected | DF-007-E015 | — |
| NS-24 Proof rejected, then uploaded again | DS-068 | Validation | Source-derived | Designed: reason shown, new upload | Reason shown; upload allowed until the deadline | Partially Collected | DF-007-E017 | — |
| NS-25 Upload after the deadline | DS-068 | Timeout | Source-derived | Refused | 409 | Partially Collected | DF-007-E017 | — |
| NS-26 Another customer's order on payment instructions or proof | DS-067, DS-068 | Permission | Source-derived | Refused | Owner check, with the caller from the token | Partially Collected | DF-007-E017 | — |
| NS-27 Another party prepares or checks out as the customer | DS-063, DS-064 | Permission | Source-derived | Proposed (security baseline): refused | Accepted for any `userId`, guests included | Verified | DF-007-E020 | DF-007-F001 |
| NS-28 Another party reads the access code and opens the drop-off leg | DS-064 | Permission | Source-derived | Proposed (security baseline): code seen only by its holder | Code in the order list for any `userId`; legacy courier open accepts the courier ID from the request. Hardware effect unverified | Verified | DF-007-E021 | DF-007-F002 |
| NS-29 Another party cancels the order | DS-065 to DS-069 | Permission | Source-derived | Proposed (security baseline): only the customer, vendor or operations | Any token holder, any non-terminal status | Verified | DF-007-E022 | DF-007-F003 |
| NS-30 Customer cancels after paying | DS-069 | Cancellation | Source-derived | A refund path (Q-008, not linked) | The app allows cancel in CONFIRMED. The server cancels and releases the door. No refund state was found in the cancel path | Partially Collected | DF-007-E022 | DF-007-F003 |
| NS-31 Subscription ends before delivery | DS-067 to DS-069 | State transition | Source-derived | Proposed (platform practice): checked before the slot | No check at acceptance, payment confirmation or reservation | Partially Collected | DF-007-E016, DF-007-E023 | DF-007-F006 |
| NS-32 Server refusal text on an Arabic device | DS-063, DS-064 | Localization | Source-derived | Arabic text | English server text shown verbatim | Partially Collected | DF-007-E009 | — (DF-031-F007) |
| NS-33 Order and receipt data in transit | All | Security | Source-derived | Proposed (security baseline): encrypted, validated transport | The HTTP default and disabled certificate validation apply | Partially Collected | DF-007-E018 | SYS-F001, SYS-F002 |
| NS-34 Arabic layout, large text and TalkBack | All | Accessibility | Unverified | Readable, mirrored, operable | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-007-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/shop_360/360_shop_screen.dart:430-437, 706`; `lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart:39`; `lib/presentation/widgets/feature_help_button.dart:8-21, 40-42`; `lib/presentation/screens/discover/discover_screen.dart:84`; `assets/translations/en.json:1221-1224` and the same keys in `ar.json:1221-1224` | 2026-12-24 | Yes | DS-181, DS-182, UI-146, UI-197, DR-187 |
| DF-007-E002 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/cart/cart_screen.dart:25, 60-63, 91-98, 123-135, 139-188`; `lib/presentation/screens/cart/widget/cart_footer.dart:8`; `lib/data/api_services/alababee_api.dart:265-288`. backend: `main/shops/controller/cart/CartController.kt:30-51, 198-210`; `main/shops/services/cart/CartService.kt:611` | 2026-12-23 | Yes | DS-182, DS-059, DS-209, DS-210, UI-049, UI-158, DR-055, DR-194 |
| DF-007-E003 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart:21-28, 50, 101-115, 196-248`; `lib/data/repository/locker_dashboard_repository_imp.dart:35-46`; `lib/data/api_services/alababee_api.dart:308-311`; `assets/translations/en.json:607, 624-627, 666`. backend: `main/locker/UserLockerDashboardController.kt:25-50`; `main/locker/service/UserLockerDashboardService.kt:38-105, 372-407` | 2026-12-23 | Yes | DS-059, DS-060, DS-062, DS-209, UI-050, UI-055, DR-056, DR-057, DR-059, AC-1 |
| DF-007-E004 | Source citation | Flutter | mobile: `lib/presentation/screens/checkout_flow/no_locker_gate_screen.dart:15, 57-103, 113-146, 156-168`; `lib/application/app_router.dart:1262`; `assets/translations/en.json:591, 698-699` | 2026-12-23 | Yes | DS-060, DS-061, DS-210, UI-051, DR-057, AC-1 |
| DF-007-E005 | Source citation | Flutter | mobile: `lib/presentation/screens/select_locker/select_locker_screen.dart:353-363, 379-509, 513-566, 635-686, 723-738, 760-788, 792, 803-823, 827-855, 857-903`; `.../select_locker/bloc/select_locker_bloc.dart:84, 89-113, 224-257, 311-341, 343-366, 374-407, 409-452, 456-499, 523-533`; `.../select_locker/widget/choose_pickup_date_panel.dart:8`; `lib/application/app_router.dart:456`; `lib/data/api_services/alababee_api.dart:449-461`; `lib/data/repository/locker_dashboard_repository_imp.dart:49-100` | 2026-12-23 | Yes | DS-062, DS-063, DS-209, DS-210, UI-052, UI-159, UI-194, DR-058, DR-194 |
| DF-007-E006 | Source citation | Backend | backend: `main/shops/controller/other/LockerController.kt:64-160`; `main/locker/service/AdminLockerServiceImpl.kt:64-145`; `main/locker/service/LockerSlotAvailabilityService.kt:44-208`; `main/locker/domain/support/LockerEligibilitySupport.kt:42-74`; `main/locker/service/LockerSlotCalendarService.kt:21-164`; `main/locker/capacity/MemberDoorBudgetGate.kt:38-110`; `main/locker/access/AccessibleSubscriptionResolver.kt:35-55`; `main/locker/repo/LockerSharingRepo.kt:37-66`; `main/order/service/CheckoutService.kt:759-823, 939-1010, 1061-1071, 1113-1172` | 2026-12-23 | Yes | DS-062, DS-063, DS-209, UI-052, UI-159, DR-058 |
| DF-007-E007 | Source and migration citation | Flutter, Backend, DB | mobile: `lib/utils/cart_locker_size.dart:13-69`. backend: `main/order/locker/CartLockerSizeCalculator.kt:27-70`; `main/shops/domain/product/entity/Product.kt:68-69, 728-736`; `main/order/service/CheckoutService.kt:737, 1093-1133`; `main/order/dto/LockerOrderDto.kt:28-29`. migrations: `V130__product_required_locker_size.sql:11-13` | 2026-12-23 | Yes | DS-063, DR-058 |
| DF-007-E008 | Source citation | Flutter, Backend | mobile: `lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart:33-71, 39-42, 127-150, 168-189, 198-211`; `lib/application/app_router.dart:1280`; `assets/translations/en.json:603-604, 611-615, 669, 727, 774`. backend: `main/order/service/CheckoutService.kt:625-642` | 2026-12-23 | Yes | DS-063, DS-067, UI-056, UI-057, DR-060, DR-067, DR-154, CF-005 |
| DF-007-E009 | Source citation | Flutter | mobile: `lib/presentation/screens/checkout_flow/checkout_summary_screen.dart:32-121, 130-141, 145-179, 204-226, 232-290, 389-487`; `lib/presentation/screens/checkout_flow/checkout_draft.dart:4`; `lib/application/app_router.dart:1291` | 2026-12-24 | Yes | DS-062, DS-063, DS-064, UI-053, DR-062, AC-2, CF-005 |
| DF-007-E010 | Source citation | Backend, Flutter | backend: `main/order/controller/EnhancedCheckoutController.kt:30-158`; `main/order/service/CheckoutService.kt:100-235, 306-449, 553-628, 833-932, 1438-1474, 1509-1538, 1598-1609`. mobile: `lib/data/api_services/alababee_api.dart:465-477`; `lib/data/repository/locker_dashboard_repository_imp.dart:103-149` | 2026-12-23 | Yes | DS-063, DS-064, DR-062 |
| DF-007-E011 | Source and migration citation | Backend, DB | backend: `main/order/service/CheckoutService.kt:236-305, 451-497, 509-536`; `main/order/controller/EnhancedCheckoutController.kt:124-125`; `main/locker/service/ReservationService.kt:66-79, 84-229, 366-377, 397-414`; `main/locker/repo/LockerReservationRepository.kt:29-37, 105-136, 392-399`. migrations: `V43__locker_reservations_delivery_access_token.sql:1-10` (alters the table; the base table is outside Flyway, SYS-F003) | 2026-12-23 | Yes | DS-064, DR-063, DF-007-F002 |
| DF-007-E012 | Source and migration citation | Backend, Flutter, DB | backend: `main/order/service/CheckoutService.kt:107-114, 208-215`. migrations: `V77__order_idempotency_key.sql:8-12`. mobile: `lib/data/repository/locker_dashboard_repository_imp.dart:127-163`; `lib/presentation/screens/checkout_flow/checkout_summary_screen.dart:232-290` | 2026-12-23 | Yes | DS-064, UI-053 |
| DF-007-E013 | Source citation | Flutter | mobile: `lib/presentation/screens/order_confirmed/order_confirmed_screen.dart:17, 47-66, 100-192, 210-256, 270-280`; `lib/application/app_router.dart:472` | 2026-12-24 | Yes | DS-064 to DS-067, UI-054, DR-063 |
| DF-007-E014 | Source citation and CMS search | Backend, CMS | backend: `main/order/service/OrderService.kt:320-378`; `main/order/approval/VendorApprovalWindowResolver.kt:35-36, 48-49`; `main/order/approval/VendorApprovalWindow.kt:36-38, 49-82`; `main/order/config/OrderProperties.kt:80-100`. cms: `src/app/dashboard/settings/app-configs/page.tsx:153, 372`. Search of cms `src` for `approvalMinutes`, `approval_minutes` and `paymentDeadline`: no hit | 2026-12-23 | Yes | DS-064, DS-065, DR-064, DF-007-F005 |
| DF-007-E015 | Source citation and search | Backend | backend: `main/order/deliveryflow/jobs/DeliveryFlowScheduledJobs.kt:21-27, 41-60, 88-136`; `main/order/service/scheduled/OrderScheduler.kt:27-34, 78-110`; `main/order/service/scheduled/OrderScheduledJobs.kt:45-58`; `main/order/service/OrderService.kt:1502-1530`; `main/order/service/OrderLockerReservationReleaseService.kt:12-30`; `main/locker/service/LockerReservationExpiryJob.kt:43-65`; `main/locker/repo/LockerReservationRepository.kt:105-127`. Search: `releaseFor(` is called only from `OrderWorkflowService.kt:244`; the administrator release action (`DeliveryAdminActionService.kt:153, 441-453`) cancels the reservation directly | 2026-12-23 | Yes | DS-065, DS-067, DS-068, UI-059, DF-007-F004 |
| DF-007-E016 | Source citation | Backend | backend: `main/order/service/OrderWorkflowService.kt:87-94, 99-192, 197-270` | 2026-12-23 | Yes | DS-066, DS-067, UI-059, DR-065, DR-067, AC-3 |
| DF-007-E017 | Source and migration citation | Backend, Flutter, DB | backend: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:43-110`; `main/order/deliveryflow/service/OrderPaymentGateService.kt:57-89, 92-131, 134-141, 167-226, 235-268`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:20-27, 147-181`. migrations: `V96__delivery_flow_enhancement.sql:20-23, 28, 45`. mobile: `lib/presentation/screens/checkout_flow/order_payment_screen.dart:31-53, 64, 123-139, 194-298, 512-616`; `lib/presentation/screens/order_details/order_details_screen.dart:43-50`; `lib/common/enums/order_status.dart:140-150`; `lib/presentation/screens/order_details/widgets/action_widget.dart:230-318`; `lib/data/api_services/alababee_api.dart:483-499`; `lib/application/app_router.dart:1302`; `assets/translations/en.json:612, 732, 749-754` | 2026-12-24 | Yes | DS-067, DS-068, UI-058, UI-065, UI-066, DR-066, DR-067, DR-074, DR-154, DR-155, DR-156, DR-160, DR-161, AC-3 |
| DF-007-E018 | Source citation | Backend, Flutter | backend: `FileUploadController.kt:27-66, 81-88` (backend root); `main/shops/services/product/ImageStorageService.kt:251-288` (line 54 holds a default base URL with an http scheme and an IPv4 literal; the value is not reproduced); `main/config/WebMvcConfig.kt:15-21`; `main/config/SecurityConfig.kt:201-225`. mobile: `lib/presentation/screens/checkout_flow/order_payment_screen.dart:123-139` | 2026-12-24 | Yes: host not reproduced | DS-068, UI-058, SYS-F014 |
| DF-007-E019 | Source citation and search | Flutter | mobile: `lib/presentation/screens/checkout_flow/order_tracking_screen.dart:64-117, 170-280, 426-509, 718-775`; `lib/utils/order_tracking_timeline.dart:351-417`; `lib/presentation/screens/order_details/widgets/action_widget.dart:253-263, 300-303`; `lib/application/app_router.dart:1312`. Search of `order_tracking_screen.dart` for `plate`: no hit | 2026-12-24 | Yes | DS-064 to DS-069, UI-059, DR-068, AC-3 |
| DF-007-E020 | Source citation and census | Backend | backend: `main/order/controller/EnhancedCheckoutController.kt:50-67, 109-128, 141-158`; `main/shops/controller/other/LockerController.kt:64-111` (contrast 140-160); `main/order/service/CheckoutService.kt:566-573, 579-591, 985-1009, 1454, 1509-1538, 1598-1609`; `main/config/JwtAuthenticationFilter.kt:59-82`; `main/config/SecurityConfig.kt:228-231`; contrast `main/shops/controller/cart/CartController.kt:198-210` and `main/locker/UserLockerDashboardController.kt:25-50`. Census: SYS-E024 rows EnhancedCheckoutController and LockerController best-match | 2026-12-24 | Yes | DS-063, DS-064, DF-007-F001 |
| DF-007-E021 | Source and migration citation | Backend, Flutter, DB | backend: `main/order/controller/OrderController.kt:45-58, 127-142, 144-160, 222-246`; `main/order/service/OrderHistoryService.kt:38-54, 376-411`; `main/order/domain/OrdersEntity.kt:59, 354-399, 411-481`; `main/order/service/OrderService.kt:295, 894-948, 1189-1192, 1660-1674`; `main/order/client/LockerServiceClientImpl.kt:88-102, 162-176, 179-225`; `main/order/service/CheckoutService.kt:280, 305`; `main/order/recieveOrder/QrOrderController.kt:297-298`; `main/locker/service/ReservationService.kt:397-399`. migrations: `V19__add_order_number_to_orders.sql:7, 15, 44`; `V20__order_number_min_5_digits.sql:10`. mobile: `lib/presentation/screens/order_confirmed/order_confirmed_screen.dart:135-137` | 2026-12-24 | Yes | DS-064, DR-063, DF-007-F002 |
| DF-007-E022 | Source citation | Backend, Flutter | backend: `main/order/controller/OrderController.kt:404-432`; `main/order/service/OrderService.kt:1073-1163`; `main/order/service/OrderStateValidator.kt:78-86`; `main/order/dto/OrdersDto.kt:96-98`. mobile: `lib/presentation/screens/order_details/widgets/action_widget.dart:397-444`; `lib/data/repository/order/order_repository_imp.dart:199`; `lib/data/api_services/alababee_api.dart:936-940` | 2026-12-23 | Yes | DF-007-F003 |
| DF-007-E023 | Source citation and search | Backend, Flutter | backend: `main/locker/access/AccessibleSubscriptionResolver.kt:35-55`; `main/locker/repo/LockerSharingRepo.kt:37-47`; `main/locker/service/UserLockerDashboardService.kt:372-380`; `main/locker/LockerSubscriptionScheduler.kt:9-29`. mobile: `lib/presentation/screens/select_locker/select_locker_screen.dart:760-788`. Search 1: `endDate`, `end_date`, `expiresAt`, `isLive`, `isExpired` in `ReservationService.kt`, `CheckoutService.kt`, `AdminLockerServiceImpl.kt`, `LockerSlotAvailabilityService.kt`, `LockerSlotCalendarService.kt`, `MemberDoorBudgetGate.kt`: no hit. Search 2: writes of `subscriptionStatus = SubscriptionStatus.` across the backend: only ACTIVE, PENDING_ACTIVATION and CANCELLED (`UserSubscriptionService.kt:75, 127`; `EnhancedLockerSubscriptionServiceImpl.kt:123, 155, 241`). The only locker EXPIRED reference is a count (`UserSubscriptionService.kt:56`) | 2026-12-24 | Yes | DS-060, DS-062, DS-063, DS-067, DR-057, DF-007-F006 |
| DF-007-E024 | Source citation and search | Flutter | mobile: `lib/presentation/screens/cart/cart_screen.dart:139-188`; `lib/utils/product_feature_tags.dart:197-201`; `lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart:39`; `lib/utils/app_colors.dart:4`. Search of `assets/translations/en.json` for `wait until`, `locker available` and `fast delivery`: only dispatch, gift, help and breakfast strings. Search of `lib` for `fast_delivery` and `fastDelivery`: none. Cross-reference: DF-026-E008, DF-026-E010 | 2026-12-24 | Yes | DS-210, UI-158, UI-194, UI-198, DR-194, DR-195, DR-196 |
| DF-007-E025 | Source citation | Backend | backend: `main/order/client/hardware/devicegateway/DeviceGatewayProperties.kt:16`; `main/order/client/LockerServiceClientImpl.kt:88-102, 179-225, 566-567`; `main/order/controller/OrderController.kt:144-160`; `main/order/pickup/OrderLockerPickupService.kt:62-100`; `main/locker/service/ReservationService.kt:220-225`. `review_matrix.csv` row DF-007, layer `device` (no gateway call at checkout) | 2026-12-24 | Yes | DR-157, DS-064 |
| DF-007-E026 | Source citation and search | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_order_proof_review_screen.dart:26-52, 186-245, 326-459, 655-730, 901, 917-1040`; `lib/presentation/screens/order_details/widgets/action_widget.dart:96-160`; `lib/presentation/screens/vendor_flow/vendor_delivery/assign_captain_screen.dart:37, 189-291`; `.../captain_assigned_screen.dart:18, 54-92, 214-290`; `lib/presentation/screens/order_details/widgets/package_label_dialog.dart:43-190`. Search of `en.json` for a *Reject Payment* label: none | 2026-12-24 | Yes | DS-068, UI-066, UI-067, UI-069, UI-072, UI-074, UI-075, UI-077, UI-078, UI-079, DR-076, DR-079, DR-080, DR-156, DR-160, DR-161 |
| DF-007-E027 | Source citation and cross-reference | Flutter | mobile: `lib/presentation/screens/discover/discover_screen.dart:20`; `lib/presentation/screens/shop_screen/shop_screen.dart:18`; `lib/presentation/screens/product/product_screen.dart:36, 369-400`. Cross-reference: DF-026-E002 to DF-026-E005 | 2026-12-24 | Yes | UI-164, UI-174, UI-197 |

Session evidence is cited, not registered: RTB-E014 marks the sign-in access boundary only ([RUNTIME.md](../RUNTIME.md)).

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-006 | DS-059 and DR-056 (which routes the sheet offers); DS-060, UI-050, UI-051 and DR-057 (no-locker branch); DS-210, UI-158, UI-194 and DR-194 (unavailable locker); UI-055 and DR-059 (address as fallback). Gift route: *Send As Gift* (DF-020). | These items and the whole flow stay *Notes only*. Built model: both routes for every signed-in customer; locker only with a live owned or shared subscription; no product-level rule; the gate offers only *Buy a Locker*. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-006) | Drafted |
| Q-002 | DS-063 and DS-064 (method on the locker path); DS-067, DS-068, UI-058, UI-065, UI-066, UI-067, UI-069 and DR-066, DR-067, DR-074, DR-154 to DR-156, DR-160, DR-161 (transfer after approval, receipt review). DF-007 shop-locker context; the locker-purchase context is DF-027. | Transfer-path items stay *Notes only*. Built: locker orders pay by CliQ or bank transfer after vendor acceptance, within a window equal to the vendor window, and are paid when the vendor confirms the receipt. | [Record](../QUESTIONS_AND_CONFLICTS.md#q-002) | Drafted |
| CF-005 | DS-062 to DS-064, UI-053, UI-054, UI-056, UI-057, DR-060, DR-062, DR-063: labels and payment step on the locker summary and confirmation | These items stay *Notes only*. Built: the payment step appears on both paths. On the locker path cash is disabled with a reason and *CliQ / Bank Transfer* is the only choice. Summary and confirmation use the same label; *Online Payment* never appears. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-005) | Drafted |
| CF-018 | DS-060, DS-061 (UI-051), DS-209 and DS-210 (UI-158, UI-194), UI-198, DR-194, DR-195: block, Fast Delivery or address when no locker is available | These items stay *Notes only*. Built: the cart never blocks; the sheet always offers address; the gate offers no address; Fast Delivery is removed on purpose. | [Record](../QUESTIONS_AND_CONFLICTS.md#cf-018) | Drafted |

## 12. Findings

### DF-007-F001 · Checkout, checkout preview and locker matching act for the user named in the request

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-007 · DS-063, DS-064 (consequences at DS-065 to DS-068) · UI-052, UI-053, UI-054 · DR-058, DR-062, DR-063 |
| Affected actor | Customers named by another party; any holder of a guest or account token |
| Preconditions | Any token, including a guest token, and the target's numeric user ID. To place an order, the target also needs a non-empty cart and a live subscription at a location. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: 1. Call prepare with the target's `userId`, locker delivery and no location. 2. The response context carries the target's e-mail, profile coordinates and cart summary. 3. Call checkout with the same `userId` and the returned quote. Result (source-derived): an order in the target's name, a door reserved on the target's subscription, the target's cart cleared, the vendor notified, and the access code returned to the caller. |
| Expected behaviour | Proposed (security baseline): the acting user is the authenticated principal, and guest principals are refused. Implemented (declared in the code): the parameter is described as *User ID from authentication*. The cart, dashboard and slot-calendar endpoints already take the caller from the token. The cart controller records a confirmed earlier case where one customer's token returned another's cart. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: prepare, checkout and preview take `@RequestParam userId`, and nothing compares it with the principal (DF-007-E020; SYS-E024 section 1). Prepare reads the named user's e-mail, cart and, without a preferred location, profile coordinates to find the nearest location. It returns that context (DF-007-E020). Checkout reserves a door on that user's subscription, consumes their door allowance, clears their cart and returns the reservation's access code (DF-007-E010, DF-007-E011). Best match also takes `userId` from the query and returns the locker details at a location where that user holds a subscription (DF-007-E020). Guest tokens pass the `authenticated()` rule (DF-007-E020). The customer's collection path is bound to the caller and the reservation owner, so this finding alone does not open a collection door (DF-007-E025). |
| Evidence IDs | DF-007-E010, DF-007-E011, DF-007-E020 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | SYS-F013: identity taken from the request; SYS-F012: guest principals accepted. Flow-specific part: the checkout context carries personal data back to the caller. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Another party can read a customer's e-mail, approximate location and cart, place an order the customer did not make, take one of their doors for a slot and empty their cart. |
| Business impact | Rating basis: README 29.2 Critical (c), personal data exposed to a party without an account, because a guest token suffices. Orders the customer never placed reach vendors and consume door capacity. |
| Operational impact | Disputed orders cannot be attributed: the order records the named user as the buyer. |
| Recommendation type | Correct |
| Recommended correction | Take the user from `@CurrentUserId` on prepare, checkout, preview and best match. Refuse a different query value, and refuse guest principals. Remove the e-mail and coordinates from the returned context. |
| Alternatives | Keep the parameter but return 403 when it differs from the principal. |
| Acceptance criteria | With customer A's token, prepare, checkout, preview and best match for customer B return 403 or act for A. A guest token gets 401 or 403. The prepare response carries no e-mail. |
| Retest requirements | Non-production backend, two fictional customers with subscriptions and carts, and a guest. No real payment. |
| Shared reference | SYS-F013, SYS-F012 |
| Status | Draft |

### DF-007-F002 · The locker access code issued at checkout reaches other parties through the order list and the logs, and is generated with a non-cryptographic random number

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-007 · DS-064 (consequences at delivery and collection) · UI-054 · DR-063, DR-157 |
| Affected actor | The customer whose order holds the code; the assigned courier; any token holder |
| Preconditions | A guest token and an order number. Order numbers are sequential `OR-` numbers. |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: 1. Read an order by number with a guest token; the response includes the buyer's user ID and the assigned courier's ID. 2. List that user's orders with `?userId=`; each item includes `lockerAccessCode`, `deliveryPersonId` and the status. 3. While the order is IN_TRANSIT, call the legacy courier open endpoint with the code and the courier ID. Result (source-derived): the service checks only that the parameter equals the stored courier ID, that the order is in transit and that the code matches. It then calls the unlock for the courier drop-off leg. The strict owner check applies only to legs that take a parcel out. Whether hardware opens is unverified. |
| Expected behaviour | Proposed (security baseline): a door credential is shown only to the party that must present it, is never logged, and comes from a cryptographic generator. Implemented (declared in the code): the confirmation withholds credentials from gift senders, and the home-delivery PIN uses SecureRandom. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the user order list takes `userId` from the query and builds each item with the full order response, which includes the access code and the courier ID (DF-007-E021). The single-order read omits the code but returns the buyer's user ID (DF-007-E021). The legacy courier open takes the courier ID and the code from the request (DF-007-E021). Checkout logs the code at info level and puts it in the response message; the older reservation path and the QR-order controller log codes too (DF-007-E011, DF-007-E021). The code is `(100000..999999).random()`, from the default generator, with no uniqueness check (DF-007-E011). |
| Evidence IDs | DF-007-E011, DF-007-E021 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | SYS-F013: no owner check on the order list and the legacy courier endpoint. Flow-specific choices: the code is copied onto the order and serialized in the general order response, written to logs, and generated with the default generator. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Anyone with an order number can read the code meant for the customer. The compartment reserved for the order could be opened while the order is in transit, between drop-off and the courier's confirmation. |
| Business impact | Rating basis: README 29.2 Critical (a), a door opening for an unauthorized party, on the source path through the courier leg. If the legacy endpoint is unreachable in the deployment or the unlock is refused, a physical-access credential is still disclosed, which is never below High (D02). Opening the door also uses the courier's single drop-off opening, so the real delivery fails. |
| Operational impact | Openings are attributed to the assigned courier. Logs hold live credentials. |
| Recommendation type | Correct |
| Recommended correction | Remove `lockerAccessCode` from the general order response and return it only on the owner's details endpoint. Remove codes from logs and response messages. Generate codes with SecureRandom and check uniqueness per locker. Bind the courier open to the authenticated driver, or retire the legacy endpoint. Bind the order list to the caller (DF-007-R01). |
| Alternatives | Short-lived, per-leg codes issued at the moment of use. |
| Acceptance criteria | No order response carries the code except the owner's details. Logs contain no codes. A courier open with another driver's ID is refused. Codes come from a cryptographic generator. |
| Retest requirements | Non-production backend: a fictional order in transit; attempt list and open with a guest, another customer and another driver. No hardware operation. |
| Shared reference | SYS-F013, SYS-F012. Sprint 9: dispatch orders copy the sender reservation's access code into the order (SYS-F013 addition), and a store gift's order stores the recipient's collection code (DF-020 review notes); whether the same order list returns them was not traced separately |
| Status | Draft |

### DF-007-F003 · Any token holder can cancel any order by its number, including a paid one, which releases the locker hold

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-007 · consequences at DS-065 to DS-069 · UI-059 · DR-068 |
| Affected actor | Customers and vendors of any order; any token holder |
| Preconditions | A guest token and an order number (sequential) |
| Reproduction steps | Not reproducible here: it needs an approved non-production backend. Static path: 1. Post a cancel for `OR-nnnnn` with any reason and any `cancelledBy`. Result (source-derived): any order in a non-terminal status becomes CANCELLED, its locker holds and stock are released, and the history records the claimed actor. |
| Expected behaviour | Proposed (security baseline): only the customer, the vendor or operations can cancel, each within its policy. Implemented (declared in the code): the owner-checked overload `cancelOrder(orderIdOrNumber, userId, reason)` exists. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the endpoint passes no caller identity. The service resolves the order by ID or number with no owner check and takes `cancelledBy` from the body (DF-007-E022). `canCancel` allows every status except DELIVERED, COMPLETED, CANCELLED, REJECTED and TIMED_OUT. That includes CONFIRMED after a confirmed transfer, PREPARING, READY_FOR_DELIVERY, ASSIGNED_TO_DELIVERY and IN_TRANSIT (DF-007-E022). The service releases held compartments and stock (DF-007-E022). No refund state is set in this path. The customer app itself offers cancel up to CONFIRMED (DF-007-E022). |
| Evidence IDs | DF-007-E022 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | SYS-F013: the cancel handler has no owner check. Basis: source-derived; build 19 equivalence unproven. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A stranger can cancel a customer's order after the customer has paid the vendor, or while the parcel is on its way. The door hold is released, so collection, which needs an ACTIVE hold, is refused. |
| Business impact | Rating basis: README 29.2 Critical (b), money recorded wrongly with no preventive control (a paid order marked cancelled with no refund state). Also (d): an order in transit loses its hold, which only engineering can restore. |
| Operational impact | Support cannot tell real cancellations from forged ones; the actor is client-supplied. |
| Recommendation type | Correct |
| Recommended correction | Route the endpoint to the owner-checked overload with `@CurrentUserId`, plus separate vendor and operations paths. Limit customer cancellation to statuses before payment confirmation unless a refund path exists (Q-008, not linked). |
| Alternatives | Require a vendor or operations decision for any cancellation after VENDOR_ACCEPTED. |
| Acceptance criteria | Cancel by a non-owner returns 403. A guest gets 401 or 403. `cancelledBy` comes from the principal. Paid orders cannot be cancelled without the refund path. |
| Retest requirements | Non-production backend: two fictional customers, a vendor and a guest; cancel attempts in each status. |
| Shared reference | SYS-F013, SYS-F012 |
| Status | Draft |

### DF-007-F004 · Expiry clean-up is inconsistent: payment expiry keeps the locker hold, and three vendor-timeout jobs differ on the hold, the stock and the customer notice

| Field | Value |
|---|---|
| Category | State Transition Issue |
| Affected flow, steps, screens and rules | DF-007 · DS-065, DS-067 · UI-059 · DR-064 (also DF-008 address orders and DF-020 gift orders, which pass through the same jobs) |
| Affected actor | Customer; other customers and shared members at the same locker; vendor |
| Preconditions | A locker order that the vendor does not answer, or a transfer order that is not paid in time |
| Reproduction steps | Not reproducible here. Static path: 1. Let the vendor window pass. Which job reaches the order first decides the outcome. The one-minute job cancels the reservation, sends no push and releases no stock. The five-minute job releases stock and pushes ORDER_EXPIRED, but keeps the door. 2. Let a payment window pass with no proof. The order becomes CANCELLED and its stock is released; the door stays ACTIVE until slot end plus the grace period. |
| Expected behaviour | Implemented (declared in the code): `OrderLockerReservationReleaseService` is described as the transactional clean-up for every locker hold owned by a terminal order. Proposed (platform practice): every terminal outcome releases the door and stock and tells the customer. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the release service is called only from vendor rejection; the administrator's release-hold action cancels the reservation through its own code (DF-007-E015). The job every minute sets TIMED_OUT and cancels the reservation, writes *Vendor did not respond within 24 hours*, and leaves its push commented out (DF-007-E015). The job every five minutes sets TIMED_OUT, releases stock and pushes ORDER_EXPIRED, but does not touch the reservation (DF-007-E015). The hourly job, when its flag is on, cancels the reservation (DF-007-E015). Payment expiry cancels and releases stock only (DF-007-E015). An ACTIVE hold blocks overlapping bookings and counts toward a member's allowance until the expiry job marks it EXPIRED after slot end plus grace (DF-007-E011, DF-007-E015). The address checkout review confirms the same three jobs for address orders, with the most frequent one sending no expiry notice (DF-008-E010). |
| Evidence IDs | DF-007-E011, DF-007-E015, DF-008-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Three timeout implementations and one payment-expiry job grew separately; none uses the shared release service. Basis: source-derived; which job wins in deployment is unverified. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer may not be told the order expired. A door stays blocked for a slot that will never be used, which can refuse another booking or a shared member's door. |
| Business impact | Lost locker capacity at busy slots; no money moves wrongly. |
| Operational impact | Support sees different outcomes for the same event. |
| Recommendation type | Correct |
| Recommended correction | Keep one vendor-timeout job. Route every terminal transition (timeout, payment expiry, rejection, cancellation) through one clean-up that releases the hold and the stock and sends the customer push. Correct the 24-hour note. |
| Alternatives | Release holds from an order-status listener. |
| Acceptance criteria | After each terminal outcome the hold is CANCELLED or RELEASED, stock is released and the customer receives one push. |
| Retest requirements | Non-production backend with short windows; check reservation status, stock and pushes after each outcome. |
| Shared reference | None |
| Status | Draft |

### DF-007-F005 · The vendor response window is 15, 30 or 240 minutes, not the designed 24 hours, and the CMS field for it has no effect

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-007 · DS-065, DS-067 · UI-059 · DR-064 |
| Affected actor | Vendor; customer; operations |
| Preconditions | Any submitted shop order |
| Reproduction steps | Not reproducible here. Static path: 1. Submit an order. 2. Read its vendor deadline: 15 minutes for an instant order, 30 for same day and 240 for a scheduled order, by default. 3. Change *Response deadline (hours)* in the CMS settings. Result (source-derived): the deadline does not change. |
| Expected behaviour | Designed: expiry after 24 hours without a vendor response (DR-064). Implemented (declared in the code): the class windows replaced the 24-hour setting, which is kept only so stored configuration still parses. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `submitToVendor` stamps the deadline from the class window resolver, whose defaults are 15, 30 and 240 minutes (DF-007-E014). The legacy `responseDeadlineHours` is declared as no longer deciding the deadline (DF-007-E014). The CMS settings page edits only that field. A search of the CMS snapshot found no field for the class windows or the payment deadline (DF-007-E014). The customer's payment window equals the vendor window (DF-007-E014). |
| Evidence IDs | DF-007-E014 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The backend moved to class-based windows, which its administrator configuration interface accepts; the design and the CMS settings page were not updated. Basis: source-derived; build 19 equivalence unproven; configured values not read. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Orders expire much sooner than designed. With the default windows, a locker order, which always has a chosen slot, gives the vendor 30 minutes for a same-day slot or 240 minutes for a later date, and the transfer customer the same time to pay after acceptance; an instant order, such as an address order, gets 15 minutes. |
| Business impact | Lost sales when vendors answer later than the window. The design and the CMS describe a rule the product does not apply. |
| Operational impact | Operators see a CMS setting that changes nothing and cannot set the windows that apply. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide the vendor and payment windows under Q-007, which DR-064 names (not linked to the DF-007 ticket). Then expose the class windows, and a separate payment window, in the CMS, and remove or relabel the legacy field. |
| Alternatives | Restore a single 24-hour window. |
| Acceptance criteria | The decided windows apply, and the CMS edits exactly those values. |
| Retest requirements | Non-production backend: change each value in the CMS and check new orders' deadlines. |
| Shared reference | None (related: SYS-F004) |
| Status | Draft |

### DF-007-F006 · Checkout accepts a locker subscription after its end date and books slots beyond it

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-007 · DS-060, DS-062, DS-063, DS-067 · UI-050, UI-052 · DR-057, DR-058 |
| Affected actor | Customer or shared member; locker owner; business |
| Preconditions | A locker subscription whose end date has passed, or will pass before the chosen slot, with status still ACTIVE |
| Reproduction steps | Not reproducible here. Static path: 1. Use an account whose subscription end date is in the past and whose status is ACTIVE. 2. Check out to that location. Result (source-derived): the dashboard lists the location, the best match and the reservation succeed, and the slot may lie after the end date. |
| Expected behaviour | Proposed (platform practice): a subscription gives booking rights only during its term, and a slot must end before the term ends. Implemented (declared in the code): personal door control requires ACTIVE status and an end date in the future (DF-027-E013), and the app caps the date picker at the latest end date of the customer's own subscriptions. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the resolver treats a subscription as live on status ACTIVE alone (DF-007-E023). The repository comment says callers apply validity in Kotlin, and the dashboard deliberately does not hide locations by end date (DF-007-E023). A completed search found no end-date check in the reservation, checkout, best-match, slot-availability, calendar or allowance code (DF-007-E023). No job moves a locker subscription to EXPIRED (DF-007-E023). Other gates do check the term: personal door control (DF-027-E013), the sharing membership check ([`isLive` LockerMembershipService.kt:737-740](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/membership/LockerMembershipService.kt#L737-L740)) and the QR receive-order validator ([`validateReservation` LockerSubscriptionValidator.kt:21-38](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/locker/service/LockerSubscriptionValidator.kt#L21-L38)), so the same subscription is refused there and accepted at checkout. The app's date cap covers owned subscriptions only, and the server does not enforce it (DF-007-E005, DF-007-E023). Vendor acceptance and payment confirmation do not re-check the subscription (DF-007-E016). |
| Evidence IDs | DF-007-E005, DF-007-E016, DF-007-E023 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Liveness is defined by status only, and no process moves expired subscriptions out of ACTIVE. Basis: source-derived; deployed data and manual practices unknown. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | A customer, or a member of an expired shared subscription, can keep booking doors and receiving parcels after the term. Different gates (booking and personal door control) give different answers for the same subscription. |
| Business impact | Rating basis: README 29.2 High (b): locker access and revenue beyond the paid term for an authenticated actor within their own account; never below High for an access defect (D02). |
| Operational impact | Expiry must be enforced by hand. |
| Recommendation type | Correct |
| Recommended correction | Add a job that expires subscriptions at their end date. Check the end date in the resolver, and require the slot to end before the term ends in best match, the calendar and the reservation. |
| Alternatives | Check end date only at booking, and keep status for display. |
| Acceptance criteria | A subscription past its end date is refused at check, prepare and confirm. A slot after the end date is refused. |
| Retest requirements | Non-production backend: fictional subscriptions ending yesterday and tomorrow; book before and after the end date. |
| Shared reference | None. DF-007 is the first flow to confirm it; the other flows that book through the same resolver (DF-014, DF-015, DF-016, DF-020 and the DF-021 area) cite this finding. |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-007-R01 | D. Technical | Correct | Take the acting user from the principal on prepare, checkout, preview, best match, the order list and cancel; refuse guest principals. | DF-007-F001, DF-007-F002, DF-007-F003 (DF-007-E020, DF-007-E021, DF-007-E022); SYS-F013 | No |
| DF-007-R02 | D. Technical | Correct | Protect the access code: owner-only response, no logging, cryptographic generator, courier open bound to the driver. | DF-007-F002 (DF-007-E011, DF-007-E021) | No |
| DF-007-R03 | E. Operational | Correct | One clean-up for every terminal order: release the door and stock and notify the customer; one vendor-timeout job. | DF-007-F004 (DF-007-E015) | No |
| DF-007-R04 | A. Business | Requires Product Decision | Decide the vendor and payment windows; make the CMS edit the windows that apply. | DF-007-F005 (DF-007-E014) | Yes: Q-007 |
| DF-007-R05 | A. Business | Correct | Enforce the subscription end date in booking and expire subscriptions at term end. | DF-007-F006 (DF-007-E023) | Yes: grace rules after term end |
| DF-007-R06 | F. Improvement | Requires Product Decision | When no locker is available, say why and offer the next step: address delivery from the gate and from scheduling refusals, and the purchase route when there is no subscription. | Q-006, CF-018 (DF-007-E003, DF-007-E004, DF-007-E005) | Yes: Q-006, CF-018 |

### DF-007-R06 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented (source-derived): the sheet always offers both routes. The locker option leads to a gate with only *Buy a Locker*, which opens a purchase that cannot finish in the session. A customer with a subscription but no free door sees marked windows or an English refusal. The way back to address delivery is to leave the gate, return to the cart and reopen the sheet. |
| Intended behaviour | Designed: conflicting. One cart blocks purchase with a *wait until available* warning, one variant offers Fast Delivery, and the sheet offers an address (CF-018). Q-006 asks for the approved fallback. |
| Identified problem | A customer without an available locker is not told the reason or given a direct alternative, so carts stop at the gate. |
| Supporting evidence (IDs) | DF-007-E003, DF-007-E004, DF-007-E005, DF-007-E024 |
| Root cause | The fallback policy is undecided (Q-006, CF-018). |
| User impact | The customer understands why a locker cannot be used and can continue with address delivery in one tap. |
| Business impact | Hypothesis: fewer abandoned checkouts at the gate. Not measured. |
| Operational impact | Fewer support contacts about *no locker* states. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: the gate and the scheduling refusal name the reason: no subscription, no door of this size, door allowance used, or location outside the vendor's area. They offer *Deliver to an address instead* when the vendor delivers to addresses, and *Buy a Locker* when there is no subscription. The cart shows no block. Fast Delivery stays out until a product attribute defines delivery speed. |
| Alternatives, with advantages and disadvantages | (a) Address button on the gate only: small change, but no reason shown. (b) Reasons and alternatives everywhere: clearer, more copy to translate. (c) Cart-level block: earliest signal, but it blocks address orders that would work. |
| Dependencies and implementation considerations | Q-006 and CF-018 answered. Server refusal codes are needed instead of English text (DF-031-F007). The address path must respect the vendor's delivery area (DF-008). |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: a higher share of checkouts that reach the gate end in an order. Measure gate views against orders placed within the session, before and after. |
| Acceptance and retest criteria | Each refusal reason shows its own text in English and Arabic with the right alternative; address delivery is one tap from the gate. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: Q-006, CF-018) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (source-derived)"]
    a1["Sheet: Deliver to My Locker"] --> a2{"Live subscription?"}
    a2 -- no --> a3["Gate: Buy a Locker only"]
    a3 -- Back --> a4["Cart"] --> a5["Sheet again: Deliver to an Address"]
    a2 -- yes --> a6["Scheduling: marked windows or English refusal"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Sheet: Deliver to My Locker"] --> b2{"Reason locker unavailable?"}
    b2 -- "no subscription" --> b3["Gate: Buy a Locker, or Deliver to an address instead"]
    b2 -- "no door, allowance used, outside area" --> b4["Scheduling: reason and Deliver to an address instead"]
    b2 -- "available" --> b5["Scheduling"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-007 (whole flow) | Notes only | Confirmed Mismatch | Verified | DF-007-E014, DF-007-E015, DF-007-E020, DF-007-E021, DF-007-E022 | In the source, checkout to a locker is built end to end, with server pricing and safe retries. Not yet observed in build 19 (no test account or backend). The vendor window is 15 to 240 minutes, not 24 hours. Checkout, the order list and cancel trust the user named in the request. Decisions wait for Q-006, Q-002, CF-005 and CF-018. |
| `DF-007/DS-181` | Approve | Unverified | Partially Collected | DF-007-E001 | Add to cart from reels is built; items with options open the product page first. |
| `DF-007/DS-181/UI-146` | Approve | Unverified | Partially Collected | DF-007-E001 | Smart Shop help exists in English and Arabic, as six paragraphs rather than ten steps. |
| `DF-007/DS-182` | Approve | Unverified | Partially Collected | DF-007-E001, DF-007-E002 | The cart shows lines, quantities and server totals; line prices can differ from the totals (DF-026). |
| `DF-007/DS-182/UI-049` | Approve | Unverified | Partially Collected | DF-007-E002 | All designed cart elements are present. |
| `DF-007/DS-182/UI-146` | Approve | Unverified | Partially Collected | DF-007-E001 | The help covers the cart. |
| `DF-007/DS-059` | Notes only | Unverified | Partially Collected | DF-007-E002, DF-007-E003 | Go To Checkout opens the delivery sheet with both options for every signed-in customer. Which routes apply waits for Q-006. |
| `DF-007/DS-059/UI-049` | Approve | Unverified | Partially Collected | DF-007-E002 | Go To Checkout opens the sheet. |
| `DF-007/DS-059/UI-050` | Notes only | Unverified | Partially Collected | DF-007-E003 | Both options, locker preselected, no filter. Waits for Q-006. |
| `DF-007/DS-059/UI-146` | Approve | Unverified | Partially Collected | DF-007-E001 | The help names both options. |
| `DF-007/DS-060` | Notes only | Unverified | Partially Collected | DF-007-E003, DF-007-E004, DF-007-E023 | No live subscription leads to the buy-locker gate. The gate offers no address option. Waits for Q-006 and CF-018. |
| `DF-007/DS-060/UI-050` | Notes only | Unverified | Partially Collected | DF-007-E003 | The locker option checks the dashboard first. |
| `DF-007/DS-060/UI-051` | Notes only | Unverified | Partially Collected | DF-007-E004 | Gate with Buy a Locker and Back; no address alternative. |
| `DF-007/DS-061` | Approve | Unverified | Partially Collected | DF-007-E004 | Buy a Locker opens the locker purchase (DF-027); the cart is kept. |
| `DF-007/DS-061/UI-051` | Approve | Unverified | Partially Collected | DF-007-E004 | Whether the gate also offers address delivery waits for CF-018. |
| `DF-007/DS-062` | Approve | Unverified | Partially Collected | DF-007-E003, DF-007-E005, DF-007-E006 | Pickup scheduling by location, date and two-hour window is built. The customer picks a location, not a locker. |
| `DF-007/DS-062/UI-050` | Notes only | Unverified | Partially Collected | DF-007-E003 | With a locker the sheet opens scheduling. Option set waits for Q-006. |
| `DF-007/DS-062/UI-052` | Approve | Unverified | Partially Collected | DF-007-E005 | Location row, date panel, windows and Check availability. |
| `DF-007/DS-062/UI-053` | Notes only | Unverified | Partially Collected | DF-007-E009 | The summary comes after a payment step (CF-005). |
| `DF-007/DS-063` | Notes only | Unverified | Partially Collected | DF-007-E005, DF-007-E006, DF-007-E007, DF-007-E008, DF-007-E009, DF-007-E010 | The server checks size, door, occupancy, overlap and allowance; the summary is priced by the server. A payment step is inserted. Waits for CF-005 and Q-002. |
| `DF-007/DS-063/UI-052` | Approve | Unverified | Partially Collected | DF-007-E005, DF-007-E006 | Check availability uses the server's best match. |
| `DF-007/DS-063/UI-053` | Notes only | Unverified | Partially Collected | DF-007-E009 | The summary shows all designed rows; the locker label is provisional. |
| `DF-007/DS-063/UI-050` | Notes only | Unverified | Partially Collected | DF-007-E003 | The sheet leads to scheduling, not straight to the summary. |
| `DF-007/DS-064` | Notes only | Unverified | Partially Collected | DF-007-E009, DF-007-E010, DF-007-E011, DF-007-E012, DF-007-E013 | Confirm creates one order per tap, reserves a door with an access code and sends the order to the vendor. Payment wording waits for CF-005. |
| `DF-007/DS-064/UI-053` | Notes only | Unverified | Partially Collected | DF-007-E009, DF-007-E012 | A price change needs a second tap. |
| `DF-007/DS-064/UI-054` | Notes only | Unverified | Partially Collected | DF-007-E013 | The confirmation shows order, status, total, method, locker, size, access code and window. |
| `DF-007/DS-064/UI-059` | Approve | Unverified | Partially Collected | DF-007-E019 | Tracking opens from the order. |
| `DF-007/DS-064/UI-146` | Approve | Unverified | Partially Collected | DF-007-E001 | The help covers confirmation. |
| `DF-007/DS-065` | Notes only | Confirmed Mismatch | Verified | DF-007-E014, DF-007-E015 | Orders expire after 15, 30 or 240 minutes, not 24 hours. Three jobs differ on notice and door release. The window needs a product decision. |
| `DF-007/DS-065/UI-054` | Notes only | Unverified | Partially Collected | DF-007-E013 | The confirmation shows only the initial status. |
| `DF-007/DS-065/UI-059` | Approve | Unverified | Partially Collected | DF-007-E015, DF-007-E019 | Tracking shows an expired banner. |
| `DF-007/DS-066` | Approve | Unverified | Partially Collected | DF-007-E016, DF-007-E019 | Rejection carries the reason in the push and releases the door and stock. |
| `DF-007/DS-066/UI-054` | Notes only | Unverified | Partially Collected | DF-007-E013 | Initial status only. |
| `DF-007/DS-066/UI-059` | Approve | Unverified | Partially Collected | DF-007-E016, DF-007-E019 | Tracking shows a rejection banner. |
| `DF-007/DS-067` | Notes only | Unverified | Partially Collected | DF-007-E016, DF-007-E017 | Acceptance opens a payment window equal to the vendor window, with bank, CliQ and reference. Waits for Q-002. |
| `DF-007/DS-067/UI-054` | Notes only | Unverified | Partially Collected | DF-007-E013 | Initial status only. |
| `DF-007/DS-067/UI-058` | Notes only | Unverified | Partially Collected | DF-007-E017 | Order Approved shows payment details with copy buttons and a countdown. |
| `DF-007/DS-067/UI-059` | Approve | Unverified | Partially Collected | DF-007-E019 | Waiting-for-payment step shown. |
| `DF-007/DS-067/UI-146` | Notes only | Unverified | Partially Collected | DF-007-E001 | The help describes Complete Payment. |
| `DF-007/DS-068` | Notes only | Unverified | Partially Collected | DF-007-E017, DF-007-E018, DF-007-E026 | Receipt upload, review and re-upload with reasons are built. Receipts are publicly served (SYS-F014). Waits for Q-002. |
| `DF-007/DS-068/UI-058` | Notes only | Unverified | Partially Collected | DF-007-E017, DF-007-E018 | Upload, then registration as proof. |
| `DF-007/DS-068/UI-065` | Notes only | Unverified | Partially Collected | DF-007-E017 | Payment Under Review chip while the proof is pending. |
| `DF-007/DS-069` | Approve | Unverified | Partially Collected | DF-007-E019 | Tracking follows the designed stages, adds Confirmed, and shows no plate. |
| `DF-007/DS-069/UI-059` | Approve | Unverified | Partially Collected | DF-007-E019 | Timeline and partner card; no plate. |
| `DF-007/DS-209` | Approve | Unverified | Partially Collected | DF-007-E002, DF-007-E003, DF-007-E005, DF-007-E006 | Cart to scheduling, through the delivery sheet. |
| `DF-007/DS-209/UI-158` | Approve | Unverified | Partially Collected | DF-007-E002, DF-007-E024 | No locker warning in the cart (CF-018). |
| `DF-007/DS-209/UI-159` | Approve | Unverified | Partially Collected | DF-007-E005, DF-007-E006 | Same scheduling screen as UI-052. |
| `DF-007/DS-210` | Notes only | Unverified | Partially Collected | DF-007-E002, DF-007-E004, DF-007-E005, DF-007-E024 | The cart never blocks or warns; unavailability is shown after Go To Checkout. Waits for CF-018 and Q-006. |
| `DF-007/DS-210/UI-158` | Notes only | Unverified | Partially Collected | DF-007-E002, DF-007-E024 | No purchase block in the cart. |
| `DF-007/DS-210/UI-194` | Notes only | Unverified | Partially Collected | DF-007-E005, DF-007-E024 | Closest built state: the no-subscription state with a buy-locker button. |
| `DF-007/UI-055` | Notes only | Unverified | Partially Collected | DF-007-E003 | Address screen of DF-008; its role as a locker fallback waits for CF-018. |
| `DF-007/UI-056` | Notes only | Unverified | Partially Collected | DF-007-E008 | Used on the locker path with cash disabled and the reason shown (CF-005). |
| `DF-007/UI-057` | Notes only | Unverified | Partially Collected | DF-007-E008 | Payment Process card for CliQ / Bank Transfer (CF-005). |
| `DF-007/UI-066` | Notes only | Unverified | Partially Collected | DF-007-E017, DF-007-E026 | Vendor proof review with Verify Payment and Request Re-upload (Q-002). |
| `DF-007/UI-069` | Notes only | Unverified | Partially Collected | DF-007-E026 | Payment Verified with Start Preparing Order (Q-002). |
| `DF-007/UI-075` | Notes only | Unverified | Partially Collected | DF-007-E026 | Vendor package label with print and save; vendor side (DF-009). |
| `DF-007/UI-067` | Notes only | Unverified | Partially Collected | DF-007-E026 | Re-upload reasons dialog with Submit (Q-002). |
| `DF-007/UI-074` | Notes only | Unverified | Partially Collected | DF-007-E026 | Ready For Delivery action in Preparing; vendor side (DF-009). |
| `DF-007/UI-072` | Notes only | Unverified | Partially Collected | DF-007-E026 | Start preparing action in Confirmed; vendor side (DF-009). |
| `DF-007/UI-077` | Notes only | Unverified | Partially Collected | DF-007-E026 | Assign a Captain action; vendor side (DF-009). |
| `DF-007/UI-078` | Notes only | Unverified | Partially Collected | DF-007-E026 | Assign Captain screen; vendor side (DF-009). |
| `DF-007/UI-079` | Notes only | Unverified | Partially Collected | DF-007-E026 | Captain Assigned screen; vendor side (DF-009). |
| `DF-007/UI-164` | Notes only | Unverified | Partially Collected | DF-007-E027 | Browsing screen with no DF-007 step; assessed in DF-026. |
| `DF-007/UI-174` | Notes only | Unverified | Partially Collected | DF-007-E027 | Browsing screen with no DF-007 step; assessed in DF-026. |
| `DF-007/UI-197` | Notes only | Unverified | Partially Collected | DF-007-E001, DF-007-E027 | Product options page; assessed in DF-026. |
| `DF-007/UI-198` | Notes only | Unverified | Partially Collected | DF-007-E024 | No Fast Delivery label; removed on purpose (CF-018). |
| `DF-007/DR-055` | Approve | Unverified | Partially Collected | DF-007-E002 | Cart totals and both buttons are present. |
| `DF-007/DR-056` | Notes only | Unverified | Partially Collected | DF-007-E003 | Both delivery options offered. Waits for Q-006. |
| `DF-007/DR-057` | Notes only | Unverified | Partially Collected | DF-007-E003, DF-007-E004 | No locker leads to a buy prompt. Whether buying is the only fallback waits for Q-006 and CF-018. |
| `DF-007/DR-058` | Approve | Unverified | Partially Collected | DF-007-E005, DF-007-E006, DF-007-E007 | Location, date, window and a server availability check before continuing. |
| `DF-007/DR-059` | Notes only | Unverified | Partially Collected | DF-007-E003 | Address rule of DF-008; its role here waits for CF-018. |
| `DF-007/DR-060` | Notes only | Unverified | Partially Collected | DF-007-E008 | Cash is refused for lockers; transfer is the only locker method. Waits for CF-005 and Q-002. |
| `DF-007/DR-062` | Approve | Unverified | Partially Collected | DF-007-E009, DF-007-E010 | Summary shows every designed row with server prices. Payment wording waits for CF-005. |
| `DF-007/DR-063` | Notes only | Unverified | Partially Collected | DF-007-E011, DF-007-E013 | Confirmation shows locker, access code and window. Payment wording waits for CF-005. |
| `DF-007/DR-064` | Notes only | Confirmed Mismatch | Verified | DF-007-E014 | Expiry after 15, 30 or 240 minutes, not 24 hours; the CMS field has no effect. |
| `DF-007/DR-065` | Approve | Unverified | Partially Collected | DF-007-E016 | The rejection reason is sent in the push. |
| `DF-007/DR-066` | Notes only | Unverified | Partially Collected | DF-007-E017 | Bank, CliQ and reference shown after approval (Q-002). |
| `DF-007/DR-067` | Notes only | Unverified | Partially Collected | DF-007-E016, DF-007-E017 | Transfer orders go to proof upload; cash auto-confirms but cannot reach lockers (Q-002). |
| `DF-007/DR-068` | Approve | Unverified | Partially Collected | DF-007-E019 | Stages match, with Confirmed added; the partner card has no plate. |
| `DF-007/DR-074` | Notes only | Unverified | Partially Collected | DF-007-E017 | After upload: Payment Under Review, order still awaiting payment (Q-002). |
| `DF-007/DR-076` | Notes only | Unverified | Partially Collected | DF-007-E026 | Only the compact form with Submit exists; the rule's two variants are uncertain. |
| `DF-007/DR-079` | Notes only | Unverified | Partially Collected | DF-007-E026 | Start preparing is offered in Confirmed. |
| `DF-007/DR-080` | Notes only | Unverified | Partially Collected | DF-007-E026 | Ready For Delivery opens the package label with print and save. |
| `DF-007/DR-154` | Notes only | Unverified | Partially Collected | DF-007-E008, DF-007-E017 | Details are shown only after approval (Q-002). |
| `DF-007/DR-155` | Notes only | Unverified | Partially Collected | DF-007-E017 | Exact-amount warning and receipt upload (Q-002). |
| `DF-007/DR-156` | Notes only | Unverified | Partially Collected | DF-007-E017, DF-007-E026 | Vendor verification comes before preparation (Q-002). |
| `DF-007/DR-160` | Notes only | Unverified | Partially Collected | DF-007-E017, DF-007-E026 | A blurry receipt is a listed reason (Q-002). |
| `DF-007/DR-161` | Notes only | Unverified | Partially Collected | DF-007-E017, DF-007-E026 | Missing reference, wrong amount and wrong or incomplete proof are listed (Q-002). |
| `DF-007/DR-187` | Approve | Unverified | Partially Collected | DF-007-E001 | Add to Cart adds the selected item. |
| `DF-007/DR-194` | Notes only | Unverified | Partially Collected | DF-007-E002, DF-007-E024 | The cart does not warn; unavailability is shown after Go To Checkout (CF-018). |
| `DF-007/DR-195` | Notes only | Unverified | Partially Collected | DF-007-E024 | No Fast Delivery; removed on purpose (CF-018). |
| `DF-007/DR-196` | Notes only | Unverified | Partially Collected | DF-007-E024 | Both colours used on fixed backings; the design owner should confirm. |
| `DF-007/DR-157` | Notes only | Unverified | Partially Collected | DF-007-E025 | Collection is bound to the customer and the reservation; scanning at the locker belongs to the collection flows. |

## 15. Remaining limitations

- No runtime evidence: the flow needs sign-in, a backend, a fictional customer with a subscription and a test shop. Runtime stopped at the sign-in screen (RTB-E014), which marks the access boundary only. Every implementation statement here is source-derived.
- The source declares build 16 and the runtime is build 19 (D07). No string census of build 19 was taken for this flow.
- Figma is unavailable (D06). Node content is known only from the handoff titles; no visual equivalence is claimed.
- Configuration was not read, because it may hold secrets. As a result, these are unknown: the configured vendor windows, the hourly timeout flag, the expiry interval, the collection grace period, the upload base URL, and whether the device gateway or the legacy locker API is enabled.
- No hardware was contacted. Whether the courier-leg unlock in DF-007-F002 opens a door is unverified.
- The reservation commits in its own transaction. Whether a later failure in the checkout transaction leaves an orphan hold depends on keys outside Flyway (SYS-F003); this was not traced.
- Which vendor-timeout job reaches an order first in deployment was not determined.
- The CMS in use today may differ from the snapshot (D08). That affects DF-007-F005.
- Whether the delivery-partner data carries a plate was not checked on the server.
- Vendor screens were identified, not fully traced; DF-009 owns them.
- The Arabic copy of the checkout screens was not compared or reviewed by a native editor. Accessibility was not exercised.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 93 of 93 flow items and 4 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-007 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:37.307Z) |
| Native submission status | Submitted in the explorer and exported natively; 97 records in the flow export |
| Expected scoped decision items | 93 |
| Submitted scoped decision items | 93 |
| Approved count | 29 |
| Rejected count | 0 |
| Notes-only count | 64 |
| Linked questions answered | 2 (Q-002, Q-006) |
| Linked conflicts answered | 2 (CF-005, CF-018) |
| Missing review items | 0 |
| Pending management decisions | CF-005, CF-018, Q-002, Q-006 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `d8981e5e4475550778bbd83aa3b0bf889060cc4cf78f6b83bd8afa20ae519e5e`) |

### Submission summary

- **Overall engineering assessment.** The locker checkout design is coherent from the cart to tracking, and most steps are clear enough to implement. The flow stays Notes only because the delivery options, the fallback without a locker, the locker payment step and wording, and the vendor response window depend on open decisions. Of 93 items, 29 are approved, none rejected and 64 carry notes.
- **Main strengths.** In the build 16 source, checkout is built end to end with server pricing, a server availability check covering size, door, occupancy, overlap and allowance, one order per confirmation tap with safe retries, a door hold with an access code, and a tracking timeline with expiry and rejection banners.
- **Main concerns.** Checkout, checkout preview and locker matching act for the user named in the request (DF-007-F001, SYS-F013), and any token holder can cancel any order, including a paid one, which releases the door hold (DF-007-F003). The access code reaches other parties through the order list and logs and comes from a non-cryptographic generator (DF-007-F002). Subscriptions are accepted after their end date (DF-007-F006). The vendor window is 15, 30 or 240 minutes instead of 24 hours and the CMS field has no effect (DF-007-F005); expiry clean-up is inconsistent on the hold, the stock and the notice (DF-007-F004).
- **Remaining implementation risks.** Build 19 was not observed past sign-in, so equivalence with the build 16 source is unproven. The configured window values and the courier door path on deployed hardware are unknown. Figma was unavailable, so no visual equivalence is claimed.
- **Remaining business decisions.** Q-006 (delivery options and the fallback without a locker), CF-018 (address alternative at the gate and the cart warning), CF-005 (payment step and labels on the locker path), Q-002 (transfer payment and proof policy) and Q-007 (vendor and payment windows; named on DR-064 but not linked to this ticket).
- **Recommended improvements.** Correct DF-007-F001, F002 and F003 before locker orders are relied on, then F006. The company decision-maker should decide Q-006, CF-018, CF-005, Q-002 and Q-007, after which the flow should be retested in an isolated non-production environment with fictional accounts. These are engineering recommendations, not approved requirements.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 6 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-007/DS-061/UI-051` | Notes only | Approve | At DS-061 the screen's role is the "Buy a Locker" action, which CF-018 does not change; the address-alternative question stays recorded at DS-060 on the same screen. |
| `DF-007/DS-067/UI-146` | Approve | Notes only | The help at this step explains transfer payment timing and receipts, which Q-002 governs, as it governs DS-067 and UI-058; approval should wait for that decision. |
| `DF-007/DS-209/UI-158` | Notes only | Approve | At DS-209 the screen's role is to start locker checkout, which is clear; the missing locker warning belongs to DS-210, where CF-018 is recorded. |
| `DF-007/DR-062` | Notes only | Approve | For the locker path the rule's rows are correct and complete; its open question concerns the address summary, and the payment wording is recorded under CF-005 on the summary screen. |
| `DF-007/DR-079` | Approve | Notes only | The rule is flow-level context for DF-007 and is decided at the DF-009 vendor steps; Q-007, named on the rule, governs who may advance the status. |
| `DF-007/DR-080` | Approve | Notes only | The rule is flow-level context for DF-007 and is decided at the DF-009 vendor steps; its open printing decision is named under Q-007 and Q-005. |
