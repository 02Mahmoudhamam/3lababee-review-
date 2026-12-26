# DF-026 · Browse a store and add to cart: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Intended (ticket): browse a store and add to cart. Designed scope: show product details and variants, present the reel caption and add the selected product to the cart. The cart is the customer's entry to locker checkout (DF-007), address checkout (DF-008) and the store gift (DF-020). |
| Main users | Signed-in customers. Vendors shape the flow through their catalogue, prices and trading state (DF-028). Operators shape it through the CMS catalogue and the cart policy. |
| Current implementation | Flutter screens on the Kotlin API. Smart Shops lists and searches active stores. The store page shows categories, search, filters and products. The product page offers colour and size choices. *Add to cart +* posts the selected variant, quantity 1, to one server cart per account. The reels feed (Scroll & Shop) has a details sheet that adds products without choices and sends products with choices to the product page. My Cart shows the lines and the server's totals. It hands off to a delivery method sheet (locker or address) or to the gift flow. Checkout re-checks the store, the stock and the price quote. |
| Main observations | Source-derived, except the product-link entry, which was observed in build 19 while signed out (introduction screen). AC-1 and AC-2 are met in source; AC-3 is not met as worded. Cart lines show the live variant price, while the totals, the quote and the order use the price stored when the item was added (DF-026-F001). The customer store search returns each store's commission, review notes and contact e-mail (DF-026-F002). The one-store rule is checked only in the app, and the check is skipped when the cart cannot be read (DF-026-F003). Stores that are not approved are listed (DF-026-F004). Load failures look like empty states (DF-026-F005). A product link opened before sign-in is not reopened after it (DF-026-F006). The reel sheet can dial a placeholder number (DF-026-F007). Repeated taps add the item again (DF-026-F008). There is no Fast Delivery; the delivery route is chosen after the cart. |
| Evidence limitations | Every step sits behind sign-in. Build 19 has no guest entry and there is no backend or test account. Only the entry, with a placeholder link, was observed (OBS-1); RTB-E014 marks the access boundary only. Figma is unavailable (D06). The source declares build 16; equivalence with build 19 is not proven (D07). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 9 Approve, 0 Reject, 11 Notes only; whole flow Notes only. Draft before revalidation: Implementation: *Unverified* for every item. The source reading is consistent for browsing and variant choice, and partly consistent for the cart and the reel captions. Design: *Approve* for DS-206 to DS-208, their store and product screens, and DR-187. *Notes only* for DS-212, the cart screen, UI-198, the screens without a step, DR-194 to DR-196 and the whole flow. They stay *Notes only* until Q-006 and CF-018 settle delivery eligibility and Fast Delivery, and the DR-196 colour rule is confirmed. Eight findings: two High, five Medium, one Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 4/4 · screen-at-step items 12/12 · rules 4/4 · acceptance criteria 3/3 · linked Q 1 · linked CF 1 · findings 8 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-026 · Browse a store and add to cart |
| Domain | Shopping and orders |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-026 · `local/workbooks/DF-026.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-026) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Browse a store and add to cart. |
| Business area | Shopping and orders |
| Actors | Primary: Customer · others: none |
| Trigger | Open a store from Smart Shops. |
| Preconditions | A store has products to browse. |
| Inputs | Not stated in the ticket. Implemented: a store tap, or a search query and filters; a product tap; colour and size choices; *Add to cart +*; quantity changes in the cart; a product share link or QR code. |
| Outputs | Not stated in the ticket. Implemented: a server cart line (product, variant, quantity, unit price at the time of adding); the cart badge; the cart totals; a hand-off to the delivery method sheet or to the gift flow. |
| Completion condition | Customer can review the selected item in My Cart. |
| Upstream dependencies | None |
| Downstream handoffs | DF-007 (linking steps DS-208, DS-059); DF-008 (linking steps DS-208, DS-070) |
| Blocking decision | Downstream checkout · Q-006 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-207 exposes available size or colour choices. | Source-derived: the product page shows a colour selector and a size selector with a size guide, built from the available variants. It preselects an available combination. The price and the stock label follow the selection, and an out-of-stock selection disables the button. The reel details sheet has no selectors; it sends products with choices to the product page. Met in source. Not observed at runtime (sign-in boundary). To verify: open a test product with several colours and sizes using a fictional customer. | Partially Collected | DF-026-E004, DF-026-E010 |
| AC-2 | DS-208 reaches My Cart. | Source-derived: *Add to cart +* adds the item and confirms with a snackbar; the customer stays on the product page. My Cart opens from the cart icon in the product header or on the store page and shows the item. Met in source through navigation, not automatically. Not observed. To verify: add an item with a fictional customer and open My Cart. | Partially Collected | DF-026-E005, DF-026-E006 |
| AC-3 | DS-212 uses the two background-dependent caption colours in DR-196. | Source-derived: reel text uses fixed colours. Text over the video is white on fixed translucent black backings. The details sheet is light, with navy #24255F text. Nothing measures the video's brightness or switches the caption colour. Not met as worded in source (DF-026-R03). The annotation itself could not be viewed (D06). | Partially Collected | DF-026-E010 |

### Current journey (As-Is)

Implemented (source snapshot). Only the product-link entry was observed in build 19. A signed-in customer opens Smart Shops (UI-174) from home, searches or filters, and taps a store. The store page (UI-164) loads the store's categories, then its products. A product tile opens the product page (UI-197), or the reels feed when the product has a video. On the product page the customer picks a colour and a size. *Add to cart +* adds the selected variant (quantity 1) and shows a confirmation; the customer stays on the page. If the cart already holds another store's items, a dialog offers *Clear cart & add*. My Cart (UI-158) opens from the cart icon on the product or store page. From the cart, *Go to checkout* opens the delivery method sheet (locker: DF-007; address: DF-008), and *Send as gift* opens the gift flow (DF-020). The reels tab opens Scroll & Shop (UI-177), whose details sheet (UI-198) adds products without choices directly. A product share link opened while signed out leads to the introduction or sign-in and is not reopened after sign-in.

```mermaid
flowchart LR
  L["Product share link"] -- "signed out" --> I["Introduction or sign-in (link held, not reopened after sign-in)"]
  H["Home"] --> SS["Smart Shops UI-174"]
  SS -- "search or filter" --> SS
  SS -- "tap store" --> SP["Store page UI-164: categories, search, filters"]
  SP -- "product without video" --> PP["Product page UI-197: colour and size"]
  SP -- "product with video" --> RF["Reels feed (Scroll and Shop)"]
  RT["Reels tab"] --> RF
  RF -- "details" --> RS["Reel details sheet UI-198"]
  RS -- "no choices: Add to cart" --> OK["Added, snackbar"]
  RS -- "has choices: Select options" --> PP
  PP -- "Add to cart" --> T{"Signed in? Cart from another store?"}
  T -- "not signed in" --> SI["Sign-in dialog"]
  T -- "other store" --> D["Dialog: Clear cart and add"]
  T -- "ok" --> OK
  PP -- "cart icon" --> C["My Cart UI-158"]
  SP -- "cart icon" --> C
  C -- "Go to checkout" --> DM["Delivery method sheet: locker (DF-007) or address (DF-008)"]
  C -- "Send as gift" --> G["Gift flow (DF-020)"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-206 · Search or open a store

| Field | Value |
|---|---|
| Actor | Customer. Implemented: a signed-in customer. Every store and product API needs authentication, and build 19 has no guest entry (DF-026-E009). |
| User action | Search or open a store — Shop selected |
| Expected system response (Designed) | Smart Shops → Store items search (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. No store screen was reached: there is no backend or test account, and build 19 has no guest entry ([RUNTIME.md](../RUNTIME.md) reachability row DF-026). RTB-E014 marks the access boundary only. |
| Source-derived behaviour (Implemented) | Implemented: *Smart Shops* loads active stores page by page from `GET /api/v1/providers`, with pull-to-refresh and infinite scroll. A query or a filter switches to `POST /api/v1/providers/search` with the active flag set. Each row shows a busy or closed badge from availability data sent with the row. A tap opens the store page with the store ID and name (DF-026-E002). The store page loads the store's active categories, then its products from `GET /api/v1/products/search`; products load only when at least one category exists. The page offers an in-store search, a filter sheet, category tabs, a cart icon and a busy or closed notice. The server returns only active products of active, approved stores that have an available variant (DF-026-E003). |
| Source-derived reading | Consistent |
| Next state | Store page (UI-164) with category tabs and a product grid |
| Alternative branches | The reels tab opens Scroll & Shop (UI-177) instead of the list (DF-026-E010). A store with no active category shows *No items found* (DF-026-E003). A store that is active but not approved is still listed, and its page then shows no products (DF-026-F004). |
| Error scenarios | Implemented: the list shows a shimmer, then an error with *Retry*, or an empty or no-results message (DF-026-E002). On the store page, a failed category or product load raises an error event that a no-op handler drops. The page area stays blank, with no message or retry (DF-026-F005). The availability notice fails silently by design (DF-026-E003). |
| Screens | UI-174, UI-164 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-026-E002, DF-026-E003, DF-026-E009 |
| Findings | DF-026-F002, DF-026-F004, DF-026-F005 |
| Outstanding questions | — (Q-006 concerns delivery routes after the cart and does not affect store browsing) |

### DS-207 · Open a product and choose a size or colour

| Field | Value |
|---|---|
| Actor | Customer (signed in) |
| User action | Open a product and choose a size or colour — Item selected |
| Expected system response (Designed) | Store items search → Product size and color choices (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (see DS-206). |
| Source-derived behaviour (Implemented) | Implemented: a product tile opens the reels feed when the product has a video and a store, otherwise the product page (DF-026-E003). The product page loads `GET /api/v1/products/{productId}`. It preselects an available variant and shows a colour selector and a size selector with a size guide, built from the available variants. The price and the stock label (out of stock, low stock) follow the selected variant. *Add to cart +* becomes a disabled *Out of stock* button when the selection has no stock (DF-026-E004). In the reels feed the details sheet has no selectors: a product with choices shows *Select options* and opens the product page (DF-026-E004, DF-026-E010). The server returns "not found" for an inactive product or for a store that is not consumer-visible, and lists only available variants (DF-026-E004). |
| Source-derived reading | Consistent |
| Next state | Product page (UI-197) with a valid variant selected |
| Alternative branches | A product with a video opens the reels feed on that product. A share link or a QR scan opens the same product route (DF-026-E009). |
| Error scenarios | Implemented: a failed product load shows *The shop is currently empty* and *We’re adding new items soon*, with no retry (DF-026-F005). |
| Screens | UI-164, UI-197 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-026-E003, DF-026-E004, DF-026-E010 |
| Findings | DF-026-F005 |
| Outstanding questions | — |

### DS-208 · Add to cart and view the cart

| Field | Value |
|---|---|
| Actor | Customer (signed in). A signed-out user sees a sign-in dialog. |
| User action | Add to cart and view the cart — Selection made |
| Expected system response (Designed) | Product size and color choices → Shopping cart (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (see DS-206). |
| Source-derived behaviour (Implemented) | Implemented: *Add to cart +* reads the cached profile; without a user ID it shows a sign-in dialog. Otherwise it reads the cart. If the first item belongs to another store, it shows *Cannot add to cart* with *Clear cart & add*. It then posts `POST /api/v1/cart/items` with the selected variant and quantity 1. On success the cart badge refreshes and a snackbar confirms. The customer stays on the product page and opens My Cart from the cart icon (DF-026-E005). The server checks that the product is active, that the variant belongs to it, and that stock, net of reservations, covers the request. It merges a repeated add into the existing line and stores the unit price on a new line (DF-026-E005). My Cart shows each line with quantity controls and the server's subtotal, VAT, delivery fee and total. It also shows a busy or closed notice for the store, *Go to checkout* and *Send as gift* (DF-026-E006, DF-026-E008). |
| Source-derived reading | Partly consistent: the step works as designed. However, each line shows the live price while the totals use the stored price (DF-026-F001). The one-store rule is enforced only in the app (DF-026-F003). Repeated taps add the item again (DF-026-F008). |
| Next state | My Cart (UI-158), opened from the cart icon. The cart is the entry to the delivery method sheet (DF-007, DF-008) and to the gift flow (DF-020). |
| Alternative branches | Another store's items in the cart: dialog, then *Clear cart & add* or cancel. Signed out: sign-in dialog. From the reels sheet, a product without choices is added directly (DF-026-E010). |
| Error scenarios | Implemented: the server's first error message, or the raw text "Error", appears in a snackbar (stock, inactive product, concurrent update). If the cart cannot be read during the store check, the item is added anyway (DF-026-F003). A failed cart load shows the empty cart with a snackbar (DF-026-F005). |
| Screens | UI-197, UI-158 |
| Rules | DR-187 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-026-E005, DF-026-E006, DF-026-E007, DF-026-E008 |
| Findings | DF-026-F001, DF-026-F003, DF-026-F005, DF-026-F008 |
| Outstanding questions | Q-006 and CF-018 decide what follows *Go to checkout*. They do not change the add or the cart contents. |

### DS-212 · Display reel copy against its background

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Display reel copy against its background — Dark or light reel |
| Expected system response (Designed) | Reel product details with Fast Delivery → off-screen or unverified (Canvas annotation) |
| Observed in build 19 | Not observed (see DS-206). |
| Source-derived behaviour (Implemented) | Implemented: the reels feed (Scroll & Shop) plays product videos full screen. Text over the video (title, store chip, action rail) is white on fixed translucent black backings. The details sheet is a light frosted panel (page background at 82 % opacity, with blur) with navy text (#24255F). Its contact bar is white text on dark grey. Nothing measures the video's brightness or switches the caption colour (DF-026-E010). The sheet shows no Fast Delivery label. A code comment records that the Fast Delivery chip was removed because no product declares a delivery speed (DF-026-E008). |
| Source-derived reading | Partly consistent: both specified colours are used, but on fixed backings rather than chosen by the background (AC-3). |
| Next state | Off-screen or unverified in the handoff. Implemented: the details sheet adds a product without choices to the cart, or opens the product page. |
| Alternative branches | When the store has no phone, the contact bar shows and dials a compiled placeholder number (DF-026-F007). |
| Error scenarios | Unverified: video playback failures belong to the reels player and were not traced. |
| Screens | UI-198 |
| Rules | DR-196 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-026-E008, DF-026-E010 |
| Findings | DF-026-F007 |
| Outstanding questions | The DR-196 colour choice is open: its product decision appears under Q-018 in the handoff. The Fast Delivery variant of UI-198 waits for CF-018 and Q-006. |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-206 | UI-174 | Sites 453:864 | Smart Shops: Screen | Approve | Unverified | Partially Collected | DF-026-E002 | Source-derived: title *Smart Shops*, a search and filter row, and store rows with logo, name and a busy or closed badge. It has pull-to-refresh and pagination, plus loading, error-with-retry and empty states. The approval covers the screen's role as the store entry. The node could not be viewed (D06). |
| DS-206 | UI-164 | Sites 95:2275 | Store items search: Screen | Approve | Unverified | Partially Collected | DF-026-E003 | Source-derived: the store page shows the store name, a cart icon, the availability notice, an in-store search field with a filter sheet, category tabs and a two-column product grid. A failed load leaves it blank (DF-026-F005). |
| DS-207 | UI-164 | Sites 95:2275 | Store items search: Screen | Approve | Unverified | Partially Collected | DF-026-E003 | Source-derived: a product tile opens the product page, or the reels feed when the product has a video. |
| DS-207 | UI-197 | Sites 1830:977 | Product size and color choices: State / layout variant | Approve | Unverified | Partially Collected | DF-026-E004 | Source-derived: the product page has images, name, price, a stock hint, colour and size selectors, and a size guide; an out-of-stock selection disables the action. The screen index names this node's frame "My Orders - Ongoing - Empty". The designed content therefore rests on the handoff title only, and no visual claim is made. |
| DS-208 | UI-197 | Sites 1830:977 | Product size and color choices: State / layout variant | Approve | Unverified | Partially Collected | DF-026-E005 | Source-derived: the action bar has a favourite button and *Add to cart +*, with a success snackbar, a sign-in dialog and a different-store dialog. There is no progress indicator during the add (DF-026-F008). |
| DS-208 | UI-158 | Sites 30:6312 | Shopping cart: Screen | Notes only | Unverified | Partially Collected | DF-026-E006, DF-026-E008 | Source-derived: My Cart has lines with quantity controls, server totals, the store's availability notice, *Go to checkout* and *Send as gift*, and an empty state. There is no locker-availability warning (DR-194); the locker check runs after *Go to checkout*. Whether the cart should block purchase or offer alternatives is CF-018. Line prices and totals use different prices (DF-026-F001). |
| DS-212 | UI-198 | Sites 1833:846 | Reel product details with Fast Delivery: Screen | Notes only | Unverified | Partially Collected | DF-026-E008, DF-026-E010 | Source-derived: the reel details sheet shows store, name, price, description, up to four feature chips, a contact bar, and *Add to cart* or *Select options*. There is no Fast Delivery label (DR-195, CF-018), and caption colours are fixed (DR-196). |
| — | UI-159 | Sites 40:507 | Locker pickup scheduling: Screen | Notes only | Unverified | Partially Collected | DF-026-E008 | No DF-026 step; the screen belongs to locker checkout (DF-007, DS-209). Source-derived: the delivery sheet's locker option leads to locker selection when the customer has an available locker location. Assessed in DF-007; the fallback is Q-006. |
| — | UI-194 | Sites 1528:674 | Locker unavailable at checkout: Status or form state | Notes only | Unverified | Partially Collected | DF-026-E008 | No DF-026 step; the handoff places it on DF-007 (DS-210) with DR-194. Source-derived: without an available locker location, the locker option opens the no-locker gate (DF-027); the address option stays available. Whether purchase is blocked is CF-018. |
| — | UI-177 | Sites 484:1459 | Scroll & Shop: Screen | Notes only | Unverified | Partially Collected | DF-026-E010 | No step; the handoff marks the navigation endpoint unverified. Source-derived: implemented as the reels tab of the home screen and as the destination for products with a video. |
| — | UI-199 | Sites 1934:1012 | Fashion reel reference: Screen | Notes only | Unverified | Partially Collected | DF-026-E010 | No step, and the endpoint is unverified in the handoff. It reads as a visual reference for the reels feed; no specific implementation can be matched without Figma (D06). |
| — | UI-216 | Sites 186:1693 | Store or product search: Unframed state / label anchor | Notes only | Unverified | Partially Collected | DF-026-E002, DF-026-E003 | An unframed label anchor without a step. Source-derived: store search exists on Smart Shops and product search on the store page. Which one the label refers to cannot be confirmed (D06). |

### Screen observations

No DF-026 screen was observed in build 19, so this review makes no visual or runtime claim. Source-derived points for the runtime pass:

- **Feedback.** Adding to the cart shows no progress, and the customer is not taken to the cart. The confirmation is a snackbar plus the cart badge, which is a dot without a count (DF-026-E005).
- **Errors.** When the server sends no message (offline, timeout), the error snackbars on these screens show the untranslated text "Error" (DF-026-E002 to DF-026-E006).
- **Prices.** The cart line shows the live variant price, and the footer shows totals from the stored price (DF-026-F001). The currency label is fixed to JOD by the server and the widget default.
- **Language.** The flow's strings exist in English and Arabic. Right-to-left layout of the grid, the selectors and the cart was not observed.
- **Accessibility.** Colour choices are swatches; whether they carry text labels for screen readers was not traced (Unverified).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-194 · The cart warns to wait until the smart locker becomes available.

| Field | Value |
|---|---|
| Requirement | The cart warns to wait until the smart locker becomes available. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Smart locker is unavailable |
| Enforced at | Not in the cart. Implemented: the locker check runs in the delivery method sheet after *Go to checkout* (DF-007). |
| Implementation behaviour | Implemented: My Cart shows only the store's busy or closed notice. The locker option of the delivery sheet reads the customer's locker dashboard. With an available location it opens locker selection; otherwise it opens the no-locker gate. Search record: the cart screen and its widgets contain no locker term, and the English translations hold no "wait until the locker is available" text (DF-026-E006, DF-026-E008). |
| User-facing behaviour | Unverified at runtime. Implemented: the customer learns about locker availability only after choosing the locker option. |
| Exceptions | The address option is offered whatever the locker state. A gift needs the recipient's locker (DF-026-E008). |
| Consistency | Not implemented in the cart. The handoff places this rule on DF-007's DS-210; in DF-026 it is flow context only. CF-018 records a second design in which a cart offers Fast Delivery instead of blocking. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-026-E006, DF-026-E008 |
| Rationale | The rule's own product decision, *When is purchase blocked by locker unavailability?*, is Q-006, and CF-018 shows conflicting designs. The build places the fallback in checkout. Recording the warning as missing would presume the answer. |
| Findings | — |

### DR-195 · This variant advertises Fast Delivery to customers without a locker.

| Field | Value |
|---|---|
| Requirement | This variant advertises Fast Delivery to customers without a locker. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Reel detail variant |
| Enforced at | Nowhere: no Fast Delivery option exists. |
| Implementation behaviour | Implemented: the delivery methods are `LOCKER` and `HOME_ADDRESS` only. The reel feature chips deliberately omit a Fast Delivery chip; the code comment says no product declares a delivery speed. Search record: the app code, the English translations and the backend Kotlin were searched for fast-delivery, fastDelivery, FAST_DELIVERY and express. Only order-type labels and a note that smart checkout writes STANDARD or GIFT orders matched (DF-026-E008). |
| User-facing behaviour | Unverified at runtime. Implemented: a customer without a locker is offered address delivery in the delivery sheet, not Fast Delivery. |
| Exceptions | — |
| Consistency | Not implemented. Address delivery may be the implemented counterpart, but no source names it Fast Delivery or promises a delivery time. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-026-E008 |
| Rationale | Whether Fast Delivery exists, and for whom, is CF-018 under Q-006 (*When may a customer without a locker choose Fast Delivery?*). |
| Findings | — |

### DR-196 · The reel annotation requests white text on dark backgrounds and #24255F on light backgrounds.

| Field | Value |
|---|---|
| Requirement | The reel annotation requests white text on dark backgrounds and #24255F on light backgrounds. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when A product reel displays caption text over its video |
| Enforced at | Client presentation (reels feed and details sheet) |
| Implementation behaviour | Implemented: white text on fixed translucent black backings over the video, and navy #24255F on the light frosted sheet. The video's brightness is not detected (DF-026-E010). The review matrix search for a background-dependent colour switch found none. |
| User-facing behaviour | Unverified at runtime. Implemented: legibility comes from the backings, not from switching the colour. |
| Exceptions | The contact bar uses white on dark grey. The action buttons use white icons on translucent black. |
| Consistency | Partly consistent: both colours appear, but the background does not select them (AC-3). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-026-E010 |
| Rationale | The rule's open decision is *Which caption colour should apply when the video background changes?* (listed under Q-018 in the handoff). The annotation (note 503:634) could not be viewed (D06). The fixed backings may meet the legibility intent; the design owner should confirm (DF-026-R03). |
| Findings | — |

### DR-187 · “Add to Cart” adds the selected item to the cart.

| Field | Value |
|---|---|
| Requirement | “Add to Cart” adds the selected item to the cart. |
| Supporting evidence | Handoff: Explicit design text · Policy described in design · Approval pending; actor Customer; when Customer chooses Add to Cart |
| Enforced at | Client (button, selection, sign-in and store checks) and server (product, variant and stock checks) |
| Implementation behaviour | Implemented: the button adds the selected variant with quantity 1; a repeated add increases the quantity of the same line. The server refuses inactive products, mismatched variants and quantities above the available stock (DF-026-E005). |
| User-facing behaviour | Unverified at runtime. Implemented: a success snackbar appears and the customer stays on the product page. |
| Exceptions | Out of stock: disabled button. Signed out: sign-in dialog. Cart holds another store's items: *Clear cart & add*. A product with choices in the reels sheet: *Select options*. |
| Consistency | Consistent for the add itself. Related defects: the store check is client-only (DF-026-F003), and repeated taps add again (DF-026-F008). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-026-E005 |
| Rationale | The rule is unambiguous and implemented. The handoff lists it under Q-018 (navigation entries and operating roles), which does not change what Add to Cart does. Q-006 and CF-018 apply after the cart. |
| Findings | DF-026-F003, DF-026-F008 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The flow is the revenue entry for shop orders. One server cart serves locker, address and gift checkout, and the totals use each store's tax and delivery fee. Three exposures exist. Orders are priced from a snapshot that never refreshes, while the cart shows the live price. Every store's commission and review notes reach any caller of the customer search. Stores that have not passed review are advertised. | DF-026-E002, DF-026-E006, DF-026-E007, DF-026-E012 | DF-026-F001, DF-026-F002, DF-026-F004, DF-026-R01 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Complete for the designed steps, and coherent with DF-007, DF-008 and DF-020 through one cart. The locker warning (DR-194) and Fast Delivery (DR-195) have no implementation; both wait for Q-006 and CF-018. Every catalogue API needs sign-in, so shared product links reach new users who cannot see the product. This is input to the guest-browsing question that the Q-018 record leaves open for DF-025. | DF-026-E006, DF-026-E008, DF-026-E009 | DF-026-F006, DF-026-R02, DF-026-R04 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The path is short, and the store list has proper loading, error and empty states. Weaknesses: failures on the store page, product page and cart look like empty states; the add shows no progress, and repeated taps add again; the cart line prices do not add up to the totals; the reel sheet may show a placeholder phone number. Arabic and right-to-left layout were not observed. | DF-026-E003, DF-026-E004, DF-026-E005, DF-026-E006, DF-026-E010 | DF-026-F005, DF-026-F007, DF-026-F008 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Strengths: the server takes the cart owner from the token and ignores the `userId` parameter. Cart writes use optimistic locking, stock checks count reservations, and checkout re-checks the store, the stock and a signed quote. Weaknesses: the stored unit price is never refreshed; the one-store rule is client-only and fails open; the store list ignores review status; the customer search returns an administrative DTO; the validation endpoint is unused. Carts and cart lines sit in tables that no migration creates (SYS-F003). Every call is exposed to SYS-F001 and SYS-F002. | DF-026-E002, DF-026-E005, DF-026-E006, DF-026-E007, DF-026-E011 | DF-026-F001, DF-026-F002, DF-026-F003, DF-026-F004, SYS-F001, SYS-F002, SYS-F003 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Operators can maintain each store's catalogue and variants, and the cart policy (VAT, free-shipping threshold, delivery fee), in the CMS; SYS-F004 does not apply to this flow. Store approval does not control listing (DF-026-F004). Carts never expire, and a hard-deleted variant may break a customer's cart load (NS-16, source-derived). | DF-026-E002, DF-026-E011, DF-026-E012 | DF-026-F004 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | One price source for the cart and checkout. Flag changed prices and stock on the cart line, and confirm them before the order. The server already computes the flags and has a validation endpoint. | DF-026-E006, DF-026-E007 | DF-026-R01 |

## 7. Runtime observations

| Field | Value |
|---|---|
| Runtime coverage | Entry behaviour only. Session 2 (W0, 2026-12-23) opened a product share link with a placeholder ID on a cold start: signed out, onboarding not complete, network isolated (RTB-E026). The introduction screen appeared. No store, product or cart screen was reached: build 19 has no guest entry, and there is no backend or test account ([RUNTIME.md](../RUNTIME.md) reachability row DF-026). RTB-E014 (sign-in screen) marks the access boundary only. |
| Entry point | DS-206: home → Smart Shops → store row. Reels tab → Scroll & Shop. Product share link (`alababee://product/{id}`, or the web landing page on the configured host) → product page or reels feed. |
| Evidence still needed | An approved non-production backend and a fictional customer. A test store with categories, products in several colours and sizes, one product with a video, one product out of stock, and a second store for the one-store dialog. A variant price change between adding and checkout. Offline and server-error runs. English and Arabic. A valid product link opened before and after sign-in. |

#### OBS-1 · Product link opened while signed out shows the introduction

<img src="screenshots/DF-026_ENTRY_UNMAPPED_01_Product-Link-Signed-Out-Opens-Intro.png" width="200" alt="Introduction screen with Skip and Get Started, shown after opening a product link while signed out">

- **Evidence** DF-026-E001 · entry before DS-206 (no mapped screen) · English
- **Action** Cold start through a product share link (`alababee://product/` with a placeholder ID, not a real product); signed out, onboarding not complete, network isolated. The sanitized log RTB-E027 records the view intent and the link handed to the app-links plugin.
- **Expected** Not designed: the handoff has no link entry. Implemented (declared in the code): a link that arrives before the app shell is ready is held for the splash to consume.
- **Observed** The introduction screen (*Smart lockers, made simple.*, *Skip*, *Get Started*) appears. No product screen opens.
- **Establishes** A product link opened while signed out lands on the normal signed-out start; it does not bypass sign-in and causes no crash. This matches the source: the signed-out branch routes to the introduction or sign-in and does not consume the link (DF-026-E009).
- **Limitations** The placeholder is not a UUID, so the app discards it as invalid. The observation therefore cannot show whether a valid link is held, or whether it opens after sign-in; the source shows it does not (DF-026-F006). It shows no browsing or cart behaviour.

## 8. Source traceability

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-206 | Figma | Unverified: Figma unavailable (D06); nodes Sites 453:864 and 95:2275 kept | — | — | — | — |
| DS-206 | APK | Not observed: no store screen reached (no guest entry, no backend; RUNTIME.md row DF-026) | — | — | — | — |
| DS-206 | Flutter | [`smart_shops` discover_screen.dart:82](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/discover_screen.dart#L82) | `smart_shops` | 82 | Screen title *Smart Shops* | DF-026-E002 |
| DS-206 | Flutter | [`DiscoverSearchRow` discover_screen.dart:112-119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/discover_screen.dart#L112-L119) | `DiscoverSearchRow` | 112-119 | Search field and filter button | DF-026-E002 |
| DS-206 | Flutter | [`_onScroll` discover_screen.dart:132-144](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/discover_screen.dart#L132-L144) | `_onScroll` | 132-144 | Next page near the end of the list | DF-026-E002 |
| DS-206 | Flutter | [`loadProvider` discover_bloc.dart:215-243](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/bloc/discover_bloc.dart#L215-L243) | `loadProvider` | 215-243 | Default list from `GET v1/providers`, paged | DF-026-E002 |
| DS-206 | Flutter | [`discoverBuildSearchBody` discover_filter_helpers.dart:26-49](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/discover_filter_helpers.dart#L26-L49) | `discoverBuildSearchBody` | 26-49 | Query and filters send the active flag and no review filter | DF-026-E002 |
| DS-206 | Flutter | [`InitDiscoverEvent` providers.dart:62-92](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/widget/providers.dart#L62-L92) | `InitDiscoverEvent` | 62-92 | Error message with *Retry* | DF-026-E002 |
| DS-206 | Flutter | [`no_shops_available_title` providers.dart:94-127](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/widget/providers.dart#L94-L127) | `no_shops_available_title` | 94-127 | Empty and no-results states | DF-026-E002 |
| DS-206 | Flutter | [`_openShop` shop_item.dart:61-71](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/widget/shop_item.dart#L61-L71) | `_openShop` | 61-71 | A row opens the store page with ID and name | DF-026-E002 |
| DS-206 | Flutter | [`VendorAvailabilityBadge` shop_item.dart:125-131](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/widget/shop_item.dart#L125-L131) | `VendorAvailabilityBadge` | 125-131 | Busy or closed badge from row data | DF-026-E002 |
| DS-206 | API | [`loadProviders` alababee_api.dart:175-176](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L175-L176) | `loadProviders` | 175-176 | `GET v1/providers` | DF-026-E002 |
| DS-206 | API | [`loadFilteredProvider` alababee_api.dart:797-800](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L797-L800) | `loadFilteredProvider` | 797-800 | `POST v1/providers/search` | DF-026-E002 |
| DS-206 | Backend | [`getAllActiveProviders` ProviderController.kt:296-318](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L296-L318) | `getAllActiveProviders` | 296-318 | The list endpoint | DF-026-E002 |
| DS-206 | Backend | [`findByIsActiveTrue` ProviderService.kt:496-500](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L496-L500) | `findByIsActiveTrue` | 496-500 | Active stores of any review status, with availability | DF-026-E002 |
| DS-206 | Backend | [`searchProviders` ProviderController.kt:323-340](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L323-L340) | `searchProviders` | 323-340 | Search endpoint with no role check | DF-026-E002 |
| DS-206 | Backend | [`searchProviders` ProviderService.kt:601-626](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L601-L626) | `searchProviders` | 601-626 | Sorting includes commission and revenue | DF-026-E002 |
| DS-206 | Backend | [`reviewStatus` ProviderService.kt:700-711](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L700-L711) | `reviewStatus` | 700-711 | Active and review filters applied only when sent | DF-026-E002 |
| DS-206 | Backend | [`toProviderListDto` ProviderService.kt:790-805](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L790-L805) | `toProviderListDto` | 790-805 | Result carries commission, contact e-mail and phone, review status, reviewer and notes | DF-026-E002 |
| DS-206 | Backend | [`ProviderListDto` ProviderCrudDto.kt:419-459](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/dto/ProviderCrudDto.kt#L419-L459) | `ProviderListDto` | 419-459 | The returned DTO | DF-026-E002 |
| DS-206 | Backend | [`APPROVED` ConsumerVisibleProviderSpec.kt:14-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ConsumerVisibleProviderSpec.kt#L14-L44) | `APPROVED` | 14-44 | Consumer-visible means active and approved | DF-026-E002 |
| DS-206 | Flutter | [`shopScreen` app_router.dart:296-308](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L296-L308) | `shopScreen` | 296-308 | Store page route and bloc | DF-026-E003 |
| DS-206 | Flutter | [`shoppingCartScreen` shop_screen.dart:33-47](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/shop_screen.dart#L33-L47) | `shoppingCartScreen` | 33-47 | Cart icon on the store page | DF-026-E003 |
| DS-206 | Flutter | [`VendorAvailabilityLoader` shop_screen.dart:57](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/shop_screen.dart#L57) | `VendorAvailabilityLoader` | 57 | Busy or closed notice | DF-026-E003 |
| DS-206 | Flutter | [`SearchShopItem` shop_screen.dart:59-68](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/shop_screen.dart#L59-L68) | `SearchShopItem` | 59-68 | In-store search and filter sheet | DF-026-E003 |
| DS-206 | Flutter | [`EmptyView` shop_screen.dart:71-88](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/shop_screen.dart#L71-L88) | `EmptyView` | 71-88 | Category tabs, *No items found*, or nothing | DF-026-E003 |
| DS-206 | Flutter | [`shrink` shop_screen.dart:153-155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/shop_screen.dart#L153-L155) | `shrink` | 153-155 | Product area renders nothing when no state matches | DF-026-E003 |
| DS-206 | Flutter | [`ShopEvent` shop_bloc.dart:38](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/bloc/shop_bloc.dart#L38) | `ShopEvent` | 38 | Catch-all no-op handler, which also receives the error event | DF-026-E003 |
| DS-206 | Flutter | [`loadCategories` shop_bloc.dart:136-159](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/bloc/shop_bloc.dart#L136-L159) | `loadCategories` | 136-159 | Products load only if categories exist; an error raises the unhandled event | DF-026-E003 |
| DS-206 | Flutter | [`loadProductsByCategory` shop_bloc.dart:161-224](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/bloc/shop_bloc.dart#L161-L224) | `loadProductsByCategory` | 161-224 | Product load; errors handled as above | DF-026-E003 |
| DS-206 | Flutter | [`VendorAvailabilityLoader` vendor_availability_loader.dart:8-16](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/vendor_availability_loader.dart#L8-L16) | `VendorAvailabilityLoader` | 8-16 | Silent on failure by design | DF-026-E003 |
| DS-206 | Flutter | [`VendorAvailabilityNotice` vendor_availability_badge.dart:63-68](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/vendor_availability_badge.dart#L63-L68) | `VendorAvailabilityNotice` | 63-68 | The notice disables nothing; the server refuses orders | DF-026-E003 |
| DS-206 | API | [`loadCategories` alababee_api.dart:181-182](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L181-L182) | `loadCategories` | 181-182 | `GET v1/providers/{providerId}/categories?activeOnly=true` | DF-026-E003 |
| DS-206 | API | [`loadSearchProducts` alababee_api.dart:802-803](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L802-L803) | `loadSearchProducts` | 802-803 | `GET v1/products/search` | DF-026-E003 |
| DS-206 | Backend | [`isConsumerVisible` ProviderService.kt:508-525](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L508-L525) | `isConsumerVisible` | 508-525 | Store products are empty unless the store is consumer-visible | DF-026-E003 |
| DS-206 | Backend | [`buildProductSpecification` ProductService.kt:615-655](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductService.kt#L615-L655) | `buildProductSpecification` | 615-655 | Active product, visible store, available variant | DF-026-E003 |
| DS-206 | DB | [`products` V130__product_required_locker_size.sql:10](../../local/source/3lababee-new/src/main/resources/db/migration/V130__product_required_locker_size.sql#L10) | `products` | 10 | Products table altered (required locker size); no migration creates it (SYS-F003) | DF-026-E011 |
| DS-206 | CMS | Store catalogue page `src/app/dashboard/shop/providers/[providerId]/products/page.tsx`, line 34. No link: the folder name contains brackets. | `ProviderProductsPage` | 34 | Operators list and edit a store's products | DF-026-E012 |
| DS-207 | Figma | Unverified: Figma unavailable (D06); nodes Sites 95:2275 and 1830:977 kept; the screen index names the UI-197 frame "My Orders - Ongoing - Empty" | — | — | — | — |
| DS-207 | APK | Not observed: behind sign-in | — | — | — | — |
| DS-207 | Flutter | [`routeForSearchProduct` product_item.dart:28-35](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/widget/product_item.dart#L28-L35) | `routeForSearchProduct` | 28-35 | Product tile tap | DF-026-E003 |
| DS-207 | Flutter | [`routeForSearchProduct` product_search_navigation.dart:30-34](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/product_search_navigation.dart#L30-L34) | `routeForSearchProduct` | 30-34 | Video and store: reels feed; otherwise product page | DF-026-E003 |
| DS-207 | Flutter | [`productScreen` app_router.dart:310-322](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L310-L322) | `productScreen` | 310-322 | Product route and bloc | DF-026-E004 |
| DS-207 | Flutter | [`loadProduct` product_bloc.dart:382-402](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L382-L402) | `loadProduct` | 382-402 | Loads the product details | DF-026-E004 |
| DS-207 | Flutter | [`_updateSelectedVariant` product_bloc.dart:436-456](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L436-L456) | `_updateSelectedVariant` | 436-456 | Variant from the chosen colour and size | DF-026-E004 |
| DS-207 | Flutter | [`_initializeDefaultSelection` product_bloc.dart:458-477](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L458-L477) | `_initializeDefaultSelection` | 458-477 | Preselects an available combination | DF-026-E004 |
| DS-207 | Flutter | [`SelectColorEvent` product_bloc.dart:309-326](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L309-L326) | `SelectColorEvent` | 309-326 | Colour and size selection events | DF-026-E004 |
| DS-207 | Flutter | [`getCurrentPrice` product_bloc.dart:561-563](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L561-L563) | `getCurrentPrice` | 561-563 | Selected variant price, or base price | DF-026-E004 |
| DS-207 | Flutter | [`isInStock` product_bloc.dart:565-569](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L565-L569) | `isInStock` | 565-569 | Stock of the selection | DF-026-E004 |
| DS-207 | Flutter | [`ColorSelector` product_screen.dart:351-374](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L351-L374) | `ColorSelector` | 351-374 | Colour selector | DF-026-E004 |
| DS-207 | Flutter | [`SizeSelector` product_screen.dart:375-404](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L375-L404) | `SizeSelector` | 375-404 | Size selector with size guide | DF-026-E004 |
| DS-207 | Flutter | [`_titleAndPrice` product_screen.dart:462-512](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L462-L512) | `_titleAndPrice` | 462-512 | Price and stock label of the selection | DF-026-E004 |
| DS-207 | Flutter | [`CustomError` product_screen.dart:283-286](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L283-L286) | `CustomError` | 283-286 | Error view on a failed load | DF-026-E004 |
| DS-207 | Flutter | [`no_item_error_body` custom_error.dart:25-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/custom_error.dart#L25-L37) | `no_item_error_body` | 25-37 | The error view uses the empty-shop copy | DF-026-E004 |
| DS-207 | Flutter | [`no_item_error` en.json:1787-1788](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1787-L1788) | `no_item_error` | 1787-1788 | *The shop is currently empty* | DF-026-E004 |
| DS-207 | Flutter | [`_openDetails` 360_shop_screen.dart:385-453](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/360_shop_screen.dart#L385-L453) | `_openDetails` | 385-453 | Reel sheet sends products with choices to the product page | DF-026-E004 |
| DS-207 | API | [`loadProductDetails` alababee_api.dart:226-227](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L226-L227) | `loadProductDetails` | 226-227 | `GET v1/products/{productId}` | DF-026-E004 |
| DS-207 | Backend | [`getProductDetails` ProductController.kt:220-225](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/product/ProductController.kt#L220-L225) | `getProductDetails` | 220-225 | Product details endpoint | DF-026-E004 |
| DS-207 | Backend | [`isConsumerVisible` ProductService.kt:400-460](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductService.kt#L400-L460) | `isConsumerVisible` | 400-460 | Not found for an inactive product or hidden store; available variants only | DF-026-E004 |
| DS-207 | DB | [`product_variants` V153__flexible_product_variant_attributes.sql:38](../../local/source/3lababee-new/src/main/resources/db/migration/V153__flexible_product_variant_attributes.sql#L38) | `product_variants` | 38 | Variant attributes altered; no migration creates the table (SYS-F003) | DF-026-E011 |
| DS-208 | Figma | Unverified: Figma unavailable (D06); nodes Sites 1830:977 and 30:6312 kept | — | — | — | — |
| DS-208 | APK | Not observed: behind sign-in | — | — | — | — |
| DS-208 | Flutter | [`AddItemToCartEvent` product_screen.dart:562-569](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L562-L569) | `AddItemToCartEvent` | 562-569 | *Add to cart +* or disabled *Out of stock*; no loading flag | DF-026-E005 |
| DS-208 | Flutter | [`AddItemToCartState` product_screen.dart:238-278](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L238-L278) | `AddItemToCartState` | 238-278 | Loader (never triggered), snackbars, sign-in and different-store dialogs | DF-026-E005 |
| DS-208 | Flutter | [`isLoading` custom_button.dart:60](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/custom_button.dart#L60) | `isLoading` | 60 | The button is disabled only by its flags | DF-026-E005 |
| DS-208 | Flutter | [`AddItemToCartEvent` product_bloc.dart:277-279](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L277-L279) | `AddItemToCartEvent` | 277-279 | Add handler | DF-026-E005 |
| DS-208 | Flutter | [`addItemToCart` product_bloc.dart:575-605](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L575-L605) | `addItemToCart` | 575-605 | Sign-in check; store check from the cart, skipped on a read error | DF-026-E005 |
| DS-208 | Flutter | [`clearCartAndAddItem` product_bloc.dart:607-621](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L607-L621) | `clearCartAndAddItem` | 607-621 | Clear the cart, then add | DF-026-E005 |
| DS-208 | Flutter | [`_performAddToCart` product_bloc.dart:623-638](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L623-L638) | `_performAddToCart` | 623-638 | Posts the variant with quantity 1 | DF-026-E005 |
| DS-208 | Flutter | [`different_vendor_dialog_message` en.json:860-862](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L860-L862) | `different_vendor_dialog_message` | 860-862 | *Only one shop per order…* | DF-026-E005 |
| DS-208 | Flutter | [`addItemToCart` shop360_bloc.dart:613-641](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/bloc/shop360_bloc.dart#L613-L641) | `addItemToCart` | 613-641 | Same store check from the reels feed | DF-026-E005 |
| DS-208 | Flutter | [`shoppingCartScreen` product_screen.dart:433-460](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L433-L460) | `shoppingCartScreen` | 433-460 | Header cart icon opens My Cart | DF-026-E005 |
| DS-208 | Flutter | [`shoppingCartScreen` app_router.dart:447-452](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L447-L452) | `shoppingCartScreen` | 447-452 | Cart route loads the cart | DF-026-E006 |
| DS-208 | Flutter | [`loadCart` cart_bloc.dart:68-99](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/bloc/cart_bloc.dart#L68-L99) | `loadCart` | 68-99 | Failure: empty cart, badge 0, snackbar | DF-026-E006 |
| DS-208 | Flutter | [`VendorAvailabilityLoader` cart_screen.dart:58-63](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L58-L63) | `VendorAvailabilityLoader` | 58-63 | Notice for the first item's store | DF-026-E006 |
| DS-208 | Flutter | [`CartFooter` cart_screen.dart:91-98](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L91-L98) | `CartFooter` | 91-98 | Server subtotal, VAT, delivery fee, total | DF-026-E006 |
| DS-208 | Flutter | [`_buildCartLine` cart_screen.dart:114-137](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L114-L137) | `_buildCartLine` | 114-137 | Increase, decrease, remove | DF-026-E006 |
| DS-208 | Flutter | [`unitPrice` cart_item.dart:30](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/widget/cart_item.dart#L30) | `unitPrice` | 30 | The line shows the live variant price first | DF-026-E006 |
| DS-208 | Flutter | [`priceChanged` shop_cart_response.dart:87-94](../../local/source/mobile-codex-release-feedback-20261025/lib/data/models/responses/shop_cart/shop_cart_response.dart#L87-L94) | `priceChanged` | 87-94 | Price and stock flags parsed but never displayed | DF-026-E006 |
| DS-208 | Flutter | [`showChooseDeliveryMethodSheet` cart_screen.dart:150-156](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L150-L156) | `showChooseDeliveryMethodSheet` | 150-156 | *Go to checkout* opens the delivery method sheet | DF-026-E008 |
| DS-208 | Flutter | [`openGiftIntroAndShopFlow` cart_screen.dart:158-182](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/cart_screen.dart#L158-L182) | `openGiftIntroAndShopFlow` | 158-182 | *Send as gift* opens the gift flow | DF-026-E008 |
| DS-208 | Flutter | [`_onLockerOptionTap` choose_delivery_method_sheet.dart:196-232](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L196-L232) | `_onLockerOptionTap` | 196-232 | Locker locations: locker selection, or the no-locker gate | DF-026-E008 |
| DS-208 | Flutter | [`_onAddressOptionTap` choose_delivery_method_sheet.dart:234-244](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart#L234-L244) | `_onAddressOptionTap` | 234-244 | Address selection | DF-026-E008 |
| DS-208 | API | [`addItemToCart` alababee_api.dart:265-266](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L265-L266) | `addItemToCart` | 265-266 | `POST v1/cart/items` | DF-026-E005 |
| DS-208 | API | [`loadCart` alababee_api.dart:271-272](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L271-L272) | `loadCart` | 271-272 | `GET v1/cart` | DF-026-E006 |
| DS-208 | API | [`clearCart` alababee_api.dart:287-288](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L287-L288) | `clearCart` | 287-288 | `DELETE v1/cart` | DF-026-E005 |
| DS-208 | Backend | [`addToCart` CartController.kt:53-76](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/cart/CartController.kt#L53-L76) | `addToCart` | 53-76 | Add endpoint, validated body | DF-026-E005 |
| DS-208 | Backend | [`requireCartOwner` CartController.kt:198-210](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/cart/CartController.kt#L198-L210) | `requireCartOwner` | 198-210 | Owner taken from the token; `userId` ignored | DF-026-E005 |
| DS-208 | Backend | [`addToCart` CartService.kt:78-149](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L78-L149) | `addToCart` | 78-149 | Product, variant and stock checks; no store check; price stored on a new line | DF-026-E005 |
| DS-208 | Backend | [`AddToCartRequest` Product.kt:607-619](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L607-L619) | `AddToCartRequest` | 607-619 | Quantity 1 to 99 per request | DF-026-E005 |
| DS-208 | Backend | [`toDto` CartService.kt:563-613](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L563-L613) | `toDto` | 563-613 | Totals from stored prices with the first item's store policy | DF-026-E006 |
| DS-208 | Backend | [`priceChanged` CartService.kt:615-651](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L615-L651) | `priceChanged` | 615-651 | Per line: current price, price-changed and stock flags | DF-026-E006 |
| DS-208 | Backend | [`validateCart` CartService.kt:363-480](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L363-L480) | `validateCart` | 363-480 | Validation the app never calls | DF-026-E006 |
| DS-208 | Backend | [`quoteFor` CheckoutQuoteService.kt:30-46](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pricing/quote/CheckoutQuoteService.kt#L30-L46) | `quoteFor` | 30-46 | Quote priced from stored unit prices | DF-026-E007 |
| DS-208 | Backend | [`requireUnchangedQuote` CheckoutService.kt:140-151](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L140-L151) | `requireUnchangedQuote` | 140-151 | Store still accepting orders; quote unchanged | DF-026-E007 |
| DS-208 | Backend | [`unitPrice` CheckoutService.kt:173](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L173) | `unitPrice` | 173 | Order line price is the stored cart price | DF-026-E007 |
| DS-208 | Backend | [`prepareCheckout` CheckoutService.kt:554-618](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L554-L618) | `prepareCheckout` | 554-618 | Refuses multi-store carts; re-checks the store | DF-026-E007 |
| DS-208 | DB | [`CartItem` Product.kt:342-361](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L342-L361) | `CartItem` | 342-361 | Cart line entity; unit price "at time of adding" | DF-026-E006 |
| DS-208 | DB | Unverified: no migration creates carts or cart_items (SYS-F003) | — | — | — | DF-026-E011 |
| DS-212 | Figma | Unverified: Figma unavailable (D06); node Sites 1833:846 and annotation 503:634 kept | — | — | — | — |
| DS-212 | APK | Not observed: behind sign-in | — | — | — | — |
| DS-212 | Flutter | [`shop360Screen` home_screen.dart:55-60](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/home/home_screen.dart#L55-L60) | `shop360Screen` | 55-60 | The reels tab | DF-026-E010 |
| DS-212 | Flutter | [`FeatureHelpTitle` 360_shop_screen.dart:705-724](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/360_shop_screen.dart#L705-L724) | `FeatureHelpTitle` | 705-724 | Title in white on translucent black | DF-026-E010 |
| DS-212 | Flutter | [`Colors.white` 360_shop_screen.dart:752-799](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/360_shop_screen.dart#L752-L799) | `Colors.white` | 752-799 | Store chip in white on translucent black | DF-026-E010 |
| DS-212 | Flutter | [`kReelSheetFillOpacity` reel_product_details_sheet.dart:16-18](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart#L16-L18) | `kReelSheetFillOpacity` | 16-18 | Frosted light sheet constants | DF-026-E010 |
| DS-212 | Flutter | [`kAppPageBackground` reel_product_details_sheet.dart:146-160](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart#L146-L160) | `kAppPageBackground` | 146-160 | Sheet surface: light fill with blur | DF-026-E010 |
| DS-212 | Flutter | [`kAppPrimary` app_colors.dart:4](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/app_colors.dart#L4) | `kAppPrimary` | 4 | Navy #24255F | DF-026-E010 |
| DS-212 | Flutter | [`select_options` reel_product_details_sheet.dart:376-405](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart#L376-L405) | `select_options` | 376-405 | *Add to cart* or *Select options*, shown when in stock | DF-026-E010 |
| DS-212 | Flutter | [`_ContactStoreBar` reel_product_details_sheet.dart:520-597](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart#L520-L597) | `_ContactStoreBar` | 520-597 | Contact bar, white on dark grey | DF-026-E010 |
| DS-212 | Flutter | [`resolveStoreContactPhone` reel_product_details_sheet.dart:20-24](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart#L20-L24) | `resolveStoreContactPhone` | 20-24 | Falls back to a compiled placeholder number | DF-026-E010 |
| DS-212 | Flutter | [`tags` product_feature_tags.dart:197-201](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/product_feature_tags.dart#L197-L201) | `tags` | 197-201 | Fast Delivery chip removed on purpose | DF-026-E008 |
| DS-212 | Backend | [`HOME_ADDRESS` OrderEnums.kt:103-106](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/domain/OrderEnums.kt#L103-L106) | `HOME_ADDRESS` | 103-106 | Two delivery methods: locker and home address | DF-026-E008 |
| DS-212 | Backend | [`contactPhone` Product.kt:194](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L194) | `contactPhone` | 194 | Store phone is optional | DF-026-E010 |
| — | APK | Observed: OBS-1, product link with a placeholder ID while signed out (session 2; RTB-E026, RTB-E027) | — | — | The introduction screen appears | DF-026-E001 |
| — | Flutter | [`parseProductId` product_deep_link.dart:77-132](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/product_deep_link.dart#L77-L132) | `parseProductId` | 77-132 | Accepts only a UUID product ID | DF-026-E009 |
| — | Flutter | [`init` product_deep_link_handler.dart:79-106](../../local/source/mobile-codex-release-feedback-20261025/lib/application/product_deep_link_handler.dart#L79-L106) | `init` | 79-106 | Initial link and link stream; opened at once only when the shell is ready | DF-026-E009 |
| — | Flutter | [`consumePendingAndNavigate` product_deep_link_handler.dart:309-322](../../local/source/mobile-codex-release-feedback-20261025/lib/application/product_deep_link_handler.dart#L309-L322) | `consumePendingAndNavigate` | 309-322 | Opens the pending product | DF-026-E009 |
| — | Flutter | [`consumePendingAndNavigate` splash_screen.dart:100-109](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L100-L109) | `consumePendingAndNavigate` | 100-109 | Signed in: link consumed after landing | DF-026-E009 |
| — | Flutter | [`introScreen` splash_screen.dart:125-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L125-L142) | `introScreen` | 125-142 | Signed out: introduction or sign-in; link not consumed | DF-026-E009 |
| — | Flutter | [`markShellReady` splash_screen.dart:150-177](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L150-L177) | `markShellReady` | 150-177 | Shell marked ready while signed out | DF-026-E009 |
| — | Flutter | [`navigateAfterAuthenticatedLogin` auth_navigation.dart:12-90](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/auth_navigation.dart#L12-L90) | `navigateAfterAuthenticatedLogin` | 12-90 | Sign-in ends at the dashboard; link not consumed | DF-026-E009 |
| — | Flutter | [`openProductFromDeepLink` product_deep_link_navigation.dart:53-85](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/product_deep_link_navigation.dart#L53-L85) | `openProductFromDeepLink` | 53-85 | A load failure still pushes the product page | DF-026-E009 |
| — | Backend | [`permitAll` SecurityConfig.kt:179-180](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L179-L180) | `permitAll` | 179-180 | The shared product landing page is public | DF-026-E009 |
| — | Backend | [`authenticated` SecurityConfig.kt:231](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L231) | `authenticated` | 231 | All other API calls need authentication | DF-026-E009 |
| All | CMS | [`useProviderProducts` useShop.ts:96-104](../../local/source/3lababee-cms-portal-only/src/presentation/hooks/useShop.ts#L96-L104) | `useProviderProducts` | 96-104 | Catalogue per store | DF-026-E012 |
| All | CMS | [`deleteVariant` shop-admin.service.ts:726-727](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/shop-admin.service.ts#L726-L727) | `deleteVariant` | 726-727 | Variant deletion from the CMS | DF-026-E012 |
| All | CMS | [`cartPolicy` page.tsx:422-424](../../local/source/3lababee-cms-portal-only/src/app/dashboard/settings/app-configs/page.tsx#L422-L424) | `cartPolicy` | 422-424 | VAT, free-shipping threshold and shipping fee are editable | DF-026-E012 |
| All | External | Not applicable: no payment, locker or third-party service is called in this flow; the reel contact bar hands off to the phone dialler | — | — | — | — |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Store list fails or the device is offline | DS-206 | Offline | Source-derived | The user can retry | An error message (the server's first error, or the raw "Error") with *Retry*, plus a snackbar | Partially Collected | DF-026-E002 | — |
| NS-2 Store page category or product load fails | DS-206 | Failure | Source-derived | Proposed: an error with retry | A blank area; a no-op handler swallows the error event | Verified | DF-026-E003 | DF-026-F005 |
| NS-3 Store has no active categories or no products | DS-206 | Empty state | Source-derived | Designed precondition: a store has products | *No items found* when categories are empty; products load only when a category exists | Partially Collected | DF-026-E003 | — |
| NS-4 Store is active but not approved | DS-206 | Permission | Source-derived | Implemented (declared in the code): only active, approved stores are consumer-visible | Listed in Smart Shops and in search; its page shows no products | Verified | DF-026-E002, DF-026-E003 | DF-026-F004 |
| NS-5 Store is closed or busy | DS-206, DS-208 | Business state | Source-derived | The customer is told before ordering | Badge on the list and a notice on the store page and the cart. Adding is still allowed; the server refuses a delivery order at creation when the store is busy or closed | Partially Collected | DF-026-E003, DF-026-E007 | — |
| NS-6 Store deactivated after items were added | DS-208 | State change | Source-derived | The order is refused | Product details return "not found". The add checks only the product's own active flag, not the store. Checkout refuses: *This store is currently unavailable* | Partially Collected | DF-026-E005, DF-026-E007 | — |
| NS-7 Product inactive or not found (link or stale grid) | DS-207 | Not found | Source-derived | A clear message | The product page shows *The shop is currently empty* | Verified | DF-026-E004 | DF-026-F005 |
| NS-8 Selection out of stock | DS-207, DS-208 | Validation | Source-derived | The item cannot be added | Out-of-stock label and disabled button; the server refuses with the available stock | Partially Collected | DF-026-E004, DF-026-E005 | — |
| NS-9 Signed-out user taps Add to cart | DS-208 | Permission | Source-derived | Asked to sign in | Sign-in dialog, then the sign-in screen with a way back. Reachable only through the link path (NS-20) | Partially Collected | DF-026-E005 | — |
| NS-10 Cart holds items from another store | DS-208 | Business rule | Source-derived | Implemented (declared in the code): one store per order | Dialog *Cannot add to cart* with *Clear cart & add* | Partially Collected | DF-026-E005 | — |
| NS-11 Cart cannot be read during the store check | DS-208 | Failure | Source-derived | The one-store rule still holds | The item is added anyway; the server accepts a second store; checkout refuses the mixed cart | Verified | DF-026-E005, DF-026-E007 | DF-026-F003 |
| NS-12 Repeated taps on Add to cart | DS-208 | Concurrency | Source-derived | One add per intent | Each tap posts an add; the server merges them into quantity 2 or more | Verified | DF-026-E005 | DF-026-F008 |
| NS-13 Price changes between adding and checkout | DS-208 | Data integrity | Source-derived | Implemented (declared in the code): checkout re-asks the customer when an item price moved | The line shows the new price; the totals, the quote and the order keep the stored price; no prompt | Verified | DF-026-E006, DF-026-E007 | DF-026-F001 |
| NS-14 Stock falls after adding | DS-208 | Data integrity | Source-derived | The customer is told before paying | No cart warning (the flags are unused); checkout preparation refuses insufficient stock | Partially Collected | DF-026-E006, DF-026-E007 | — |
| NS-15 Quantity limits | DS-208 | Validation | Source-derived | Proposed: one consistent cap per line | The app adds 1 at a time. A request allows 1 to 99, but a merged quantity is checked only against stock, so repeated adds can pass 99. An update allows 0 to 99 | Partially Collected | DF-026-E005, DF-026-E006 | — |
| NS-16 Variant deleted while it is in a cart | DS-208 | Data integrity | Source-derived | The line is removed or flagged | Variants are hard-deleted. Mapping a cart line throws "variant not found", which may fail the whole cart load. The outcome depends on a foreign key that no migration defines (SYS-F003) | Partially Collected | DF-026-E011 | — |
| NS-17 Concurrent cart edits (two devices) | DS-208 | Concurrency | Source-derived | No lost update | Optimistic lock: *Cart was modified by another process. Please retry.* | Partially Collected | DF-026-E005 | — |
| NS-18 Cart load fails or the device is offline | DS-208 | Offline | Source-derived | Proposed: an error with retry, without misrepresenting the cart | Empty cart view, badge set to 0, snackbar | Verified | DF-026-E006 | DF-026-F005 |
| NS-19 Sign-out, then sign-in on another device | DS-208 | Persistence | Source-derived | The cart belongs to the account | One server cart per account. It persists across sign-out and devices and never expires. Sign-out does not end the server session (DF-031-F005) | Partially Collected | DF-026-E006 | — |
| NS-20 Product link opened while signed out, then sign-in | — (entry) | Navigation | Observed | Proposed: the product opens after sign-in | Observed: the introduction appears (placeholder ID). Source: a valid link is held but not reopened after sign-in; a second tap opens a product page that cannot load | Verified | DF-026-E001, DF-026-E009 | DF-026-F006 |
| NS-21 Store without a phone; customer taps the reel contact bar | DS-212 | Data | Source-derived | Proposed: no call action without a store phone | A compiled placeholder number is shown and dialled | Verified | DF-026-E010 | DF-026-F007 |
| NS-22 Arabic and right-to-left layout | All | Localisation | Unverified | Not designed | The strings exist in both languages; layout not observed | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-026-E001 | Screenshot and UI hierarchy | APK | `local/evidence/DF-026/screenshots/DF-026_ENTRY_UNMAPPED_01_Product-Link-Signed-Out-Opens-Intro.png`; `local/evidence/DF-026/runtime/DF-026_ENTRY_UNMAPPED_01_Product-Link-Signed-Out-Opens-Intro.xml`; `local/evidence/DF-026/runtime/capture-log.csv` (captured 21:48:04, focused window the app's main activity). Session 2; isolation RTB-E026; log RTB-E027 | 2026-12-23 | Yes: placeholder ID only, no personal data | Entry, DF-026-F006 |
| DF-026-E002 | Source citation | Flutter, API, Backend | Mobile: `lib/presentation/screens/discover/discover_screen.dart:82, 112-119, 132-144`; `.../discover/bloc/discover_bloc.dart:139-243`; `lib/utils/discover_filter_helpers.dart:26-49`; `.../discover/widget/providers.dart:29-138`; `.../discover/widget/shop_item.dart:61-71, 125-131`; `lib/data/api_services/alababee_api.dart:175-176, 797-800`. Backend: `main/shops/controller/provider/ProviderController.kt:296-340`; `main/shops/services/provider/ProviderService.kt:496-500, 601-626, 700-711, 790-805, 963-967`; `main/shops/domain/provider/dto/ProviderCrudDto.kt:419-459`; `main/shops/services/provider/ConsumerVisibleProviderSpec.kt:14-44`. Search: no role annotation in `ProviderController.kt` | 2026-12-23 | Yes | DS-206, UI-174, UI-216, DF-026-F002, DF-026-F004 |
| DF-026-E003 | Source citation | Flutter, API, Backend | Mobile: `lib/application/app_router.dart:296-308`; `lib/presentation/screens/shop_screen/shop_screen.dart:33-158`; `.../shop_screen/bloc/shop_bloc.dart:34-38, 136-224`; `.../shop_screen/bloc/shop_event.dart:37`; `.../shop_screen/widget/empty_view.dart:20-28`; `.../shop_screen/widget/product_item.dart:28-35`; `lib/utils/product_search_navigation.dart:30-34`; `lib/presentation/widgets/vendor_availability_loader.dart:8-16, 62-73`; `lib/presentation/widgets/vendor_availability_badge.dart:63-68`; `alababee_api.dart:181-182, 802-803`. Backend: `ProviderService.kt:508-525`; `main/shops/services/product/ProductService.kt:318-333, 615-655` | 2026-12-23 | Yes | DS-206, DS-207, UI-164, UI-216, DF-026-F004, DF-026-F005 |
| DF-026-E004 | Source citation | Flutter, API, Backend | Mobile: `lib/application/app_router.dart:310-322`; `lib/presentation/screens/product/product_screen.dart:283-286, 351-404, 462-512`; `.../product/bloc/product_bloc.dart:252-326, 382-477, 561-569`; `lib/presentation/widgets/custom_error.dart:25-37`; `assets/translations/en.json:1787-1788`; `lib/presentation/screens/shop_360/360_shop_screen.dart:385-453`; `alababee_api.dart:226-227`. Backend: `main/shops/controller/product/ProductController.kt:220-225`; `ProductService.kt:389-460` | 2026-12-23 | Yes | DS-207, UI-197, AC-1, DF-026-F005 |
| DF-026-E005 | Source citation | Flutter, API, Backend | Mobile: `product_bloc.dart:216-300, 575-638`; `product_screen.dart:238-278, 433-460, 562-569`; `lib/presentation/widgets/custom_button.dart:60`; `lib/presentation/widgets/different_vendor_dialog.dart:62-157`; `en.json:860-862`; `lib/presentation/screens/shop_360/bloc/shop360_bloc.dart:613-698`; `alababee_api.dart:265-266, 287-288`. Backend: `main/shops/controller/cart/CartController.kt:53-76, 198-210`; `main/shops/services/cart/CartService.kt:63-149`; `main/shops/domain/product/entity/Product.kt:607-628`. Search: no code emits `AddItemToCartState` | 2026-12-23 | Yes | DS-208, UI-197, DR-187, AC-2, DF-026-F003, DF-026-F008 |
| DF-026-E006 | Source citation and search | Flutter, API, Backend | Mobile: `app_router.dart:447-452`; `lib/presentation/screens/cart/cart_screen.dart:34-188`; `.../cart/bloc/cart_bloc.dart:68-152`; `.../cart/widget/cart_item.dart:30, 127`; `.../cart/widget/cart_footer.dart:39-55`; `lib/data/models/responses/shop_cart/shop_cart_response.dart:87-94`; `alababee_api.dart:271-272`. Backend: `CartService.kt:54-72, 155-214, 363-480, 482-557, 563-651`; `Product.kt:324-361`. Search: the price and stock flags appear only in the response models, and the app has no call to `cart/validate` or `cart/summary`; the cart screens contain no locker term | 2026-12-23 | Yes | DS-208, UI-158, DR-194, AC-2, DF-026-F001, DF-026-F005 |
| DF-026-E007 | Source citation and search | Backend | `main/order/service/CheckoutService.kt:101-200, 554-618, 683-698, 832-845, 892-902`; `main/order/pricing/quote/CheckoutQuoteService.kt:30-109`. Search: the cart item repository is used only by the cart service; no scheduled job reads or expires carts | 2026-12-23 | Yes | DS-208, DF-026-F001, DF-026-F003 |
| DF-026-E008 | Source citation and search | Flutter, Backend | Mobile: `lib/presentation/screens/checkout_flow/choose_delivery_method_sheet.dart:18-28, 196-244`; `cart_screen.dart:150-182`; `lib/presentation/screens/gift_flow/gift_intro_navigation.dart:134-138`; `lib/utils/product_feature_tags.dart:197-201`. Backend: `main/order/domain/OrderEnums.kt:103-106`; `CheckoutService.kt:636-651`; `Product.kt:58-69`. Search: fast-delivery, fastDelivery, FAST_DELIVERY and express in `lib`, `en.json` and the backend Kotlin; only order-type labels and a smart-checkout note matched | 2026-12-23 | Yes | DS-208, DS-212, UI-158, UI-159, UI-194, UI-198, DR-194, DR-195, Q-006, CF-018 |
| DF-026-E009 | Source citation | Flutter, Backend | Mobile: `lib/utils/product_deep_link.dart:26-29, 77-137`; `lib/application/product_deep_link_handler.dart:56-106, 166-186, 309-322`; `lib/utils/product_deep_link_navigation.dart:38-85`; `lib/presentation/screens/splash_screen/splash_screen.dart:92-177`; `lib/utils/auth_navigation.dart:12-90`; `lib/application/network/auth_interceptor.dart:78-83`. Backend: `main/config/SecurityConfig.kt:179-180, 231` | 2026-12-23 | Yes: the credential lines of `SecurityConfig.kt` (48-58) are not reproduced | Entry, DS-206 actor, DF-026-F006 |
| DF-026-E010 | Source citation and search | Flutter, Backend | Mobile: `lib/presentation/screens/home/home_screen.dart:55-60`; `360_shop_screen.dart:385-453, 690-799`; `lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart:13-24, 39-160, 376-405, 520-597`; `lib/utils/app_colors.dart:4`. Backend: `Product.kt:194`. Search: `review_matrix.csv` DF-026 row for the DR-196 colour switch (missing), and a repeat search of `shop_360` for brightness or luminance logic (none) | 2026-12-23 | Yes: the placeholder number is not reproduced | DS-212, UI-177, UI-198, UI-199, DR-196, AC-3, DF-026-F007 |
| DF-026-E011 | Source citation and search | DB, Backend | Resources: `db/migration/V130__product_required_locker_size.sql:10`; `db/migration/V153__flexible_product_variant_attributes.sql:38`. Backend: `main/extentions/ShopExtentions.kt:85-89`; `ProductService.kt:1055-1061`; `main/shops/config/CartPolicyProperties.kt:7-11`. Search: no migration has a `CREATE TABLE` for products, product_variants, carts or cart_items; carts and cart items appear only in a comment in V139 (consistent with SYS-E004) | 2026-12-23 | Yes | DS-206, DS-207, DS-208, NS-16, SYS-F003 |
| DF-026-E012 | Source citation | CMS | `src/app/dashboard/shop/providers/[providerId]/products/page.tsx:34`; `src/presentation/hooks/useShop.ts:96-104, 321-325, 515`; `src/infrastructure/services/shop-admin.service.ts:270, 491, 606, 680-727`; `src/app/dashboard/settings/app-configs/page.tsx:181-183, 422-424`; `review_matrix.csv` DF-026 `cms` row (probable) | 2026-12-23 | Yes | E. Operational, SYS-F004 check |

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-006 | The flow's blocking decision (downstream checkout). DS-208 at UI-158 (*Go to checkout* and *Send as gift*). UI-159 and UI-194 (locker checkout context). DR-194 (*When is purchase blocked by locker unavailability?*) and DR-195 (*When may a customer without a locker choose Fast Delivery?*). | DS-206 to DS-208 end at the cart, so it does not block them. It keeps UI-158, UI-159, UI-194, UI-198, DR-194, DR-195 and the whole flow at *Notes only*. Source: the route is chosen after the cart; the only delivery-related product field is the required locker size. | [Q-006](../QUESTIONS_AND_CONFLICTS.md#q-006) | Drafted |
| CF-018 | DS-208 at UI-158 (the cart that blocks purchase), DS-212 at UI-198 (the reel variant offering Fast Delivery), UI-194 (locker unavailable at checkout), DR-194 and DR-195. | Same items as Q-006 stay *Notes only*. Source: the cart never blocks for locker state, the delivery sheet offers locker or address, and Fast Delivery does not exist. | [CF-018](../QUESTIONS_AND_CONFLICTS.md#cf-018) | Drafted |

## 12. Findings

### DF-026-F001 · The cart shows each line at the current price, but the totals and the order use the price stored when the item was added

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-026 · DS-208 · UI-158 · DR-187 (downstream DF-007, DF-008 and DF-020 checkout) |
| Affected actor | Customer; vendor |
| Preconditions | A cart line exists. The vendor or an administrator then changes the variant's base price or price adjustment. |
| Reproduction steps | Not reproducible at runtime: no backend or test account. Source path: add a variant; change its price in the vendor app or the CMS; open My Cart; go to checkout. |
| Expected behaviour | No design statement on price changes. Implemented (declared in the code): the cart total "is the total that will be charged". At order creation, "A mismatch (item price moved, cart edited elsewhere, …) throws before any order" and "the client re-asks the customer with the new breakdown" (DF-026-E006, DF-026-E007). Proposed: each cart line shows one price that matches the totals and the amount charged, and a price change is shown to the customer before payment. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: a new cart line stores the variant's base price plus adjustment at the time of adding. A repeated add only increases the quantity ([`addToCart` CartService.kt:78-149](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L78-L149)). Nothing else writes the line's price: the cart item repository is used only by the cart service, and no scheduled job touches carts (DF-026-E007). The line widget shows the variant's live price first ([`unitPrice` cart_item.dart:30](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/widget/cart_item.dart#L30)). Subtotal, VAT and total come from the stored prices ([`toDto` CartService.kt:563-613](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L563-L613)). The quote and the order lines use the same stored prices ([`quoteFor` CheckoutQuoteService.kt:30-46](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/pricing/quote/CheckoutQuoteService.kt#L30-L46), [`unitPrice` CheckoutService.kt:173](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L173)). A vendor price change therefore never alters the quote signature, and the declared re-confirmation never fires. The server computes `currentPrice` and `priceChanged` per line, and its validation endpoint reports the change with "Update will be applied at checkout"; the app uses neither (DF-026-E006). Address checkout confirms the same pricing: checkout preparation re-checks only activity and stock, and the older checkout validation that refused price changes is no longer on the path (DF-008-E008). The same quote and order code serve locker checkout (DF-007). |
| Evidence IDs | DF-026-E005, DF-026-E006, DF-026-E007, DF-008-E008 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The cart takes a price snapshot when the item is added and never refreshes it, while the line widget reads the live variant price. The quote re-prices from the snapshot, so the declared price-change check cannot detect a vendor change. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | The line price does not add up to the subtotal. The customer may pay more than the store's current price without notice. |
| Business impact | After a price rise, orders still go through at the old price. After a price cut, customers pay more than the listed price, which is a trust and consumer-protection exposure. The order records the stale price. Rated High rather than Critical because the customer approves the quoted total before any order is created (README 29.2, High (b)). Whether the review screen shows line prices was not traced (DF-007, DF-008). |
| Operational impact | Disputes about the charged price need support and vendor reconciliation, and nothing records that the price changed. |
| Recommendation type | Correct |
| Recommended correction | Decide whether the price is locked when the item is added or follows the vendor (product decision, DF-026-R01). Then use one price source: refresh or compare line prices when the cart is read and when checkout is prepared; quote from the decided price; show `priceChanged` with the old and new price on the line; call the validation endpoint before checkout. |
| Alternatives | Lock the price for a limited time with an expiry, and show the locked price on the line. Or always charge the live price and refresh it on every read. |
| Acceptance criteria | Line price times quantity equals the line total shown, and the subtotal equals the sum of the lines. After a price change, the customer sees it and confirms before an order is created. The order line price equals the confirmed price. |
| Retest requirements | On the non-production backend: add an item, change its price in the CMS, reopen My Cart, and check out by locker and by address. Compare the cart, the review screen and the order. |
| Shared reference | None. The DF-007, DF-008 and DF-020 checkout reviews should cite this finding. |
| Status | Draft |

### DF-026-F002 · The customer store search returns each store's commission, contact e-mail, review status and reviewer notes

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-026 · DS-206 · UI-174, UI-216 |
| Affected actor | Vendors, whose data is exposed; any signed-in or guest caller |
| Preconditions | Any authenticated session. DF-028-F001 records that guest tokens count as authenticated. |
| Reproduction steps | Not reproducible at runtime. Source path: type a query or apply a filter in Smart Shops; the app posts to `/api/v1/providers/search`. |
| Expected behaviour | No design statement. Implemented (declared in the code): the default store list returns a customer DTO with name, logo, rating, availability, fees and contact phone, and no commission or review data (DF-026-E002). Proposed (security baseline): a customer endpoint returns only the fields the customer screen needs. Commission, review status, reviewer and review notes are administrative. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the search endpoint has no role check ([`searchProviders` ProviderController.kt:323-340](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L323-L340)). For every match it returns a DTO with commission percentage, contact e-mail, contact phone, review status, review time, reviewer and review notes ([`toProviderListDto` ProviderService.kt:790-805](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L790-L805), [`ProviderListDto` ProviderCrudDto.kt:419-459](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/dto/ProviderCrudDto.kt#L419-L459)). The app sends the active flag and no review filter, so all active stores are returned ([`discoverBuildSearchBody` discover_filter_helpers.dart:26-49](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/discover_filter_helpers.dart#L26-L49)). The criteria also accept a review status filter and sorting by commission or revenue. Any caller can therefore list stores by review state or rank them by revenue ([`searchProviders` ProviderService.kt:601-626](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L601-L626)). The app displays none of these fields. |
| Evidence IDs | DF-026-E002 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The customer search reuses the administrative list DTO and search criteria, and the provider controller has no role checks. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None directly. |
| Business impact | Any account, including a competitor's, can read every active store's commission rate and internal review notes, and can rank stores by revenue. Contact e-mails may belong to individual owners. Rated High as the floor for a confirmed exposure of possible personal data (README 29.2). The visibility of store phone numbers on the reel sheet does not contain the exposure of commission rates, contact e-mails and reviewer notes. If the e-mails and notes are treated as personal data readable by another account, README 29.2 Critical (c) applies and the rating should align with DF-028-F001 and SYS-F012 (Critical); the reviewer of record decides. |
| Operational impact | Reviewers cannot write candid notes without exposing them. |
| Recommendation type | Correct |
| Recommended correction | Return a customer DTO from the customer search, as `GET /api/v1/providers` does. Restrict commission, revenue sorting and review filters to administrators, through a separate administrative search under the admin path. Update the CMS if it uses the same endpoint. |
| Alternatives | Keep one endpoint and remove fields according to the caller's role. |
| Acceptance criteria | A customer or guest search response contains no commission, contact e-mail or review fields. Revenue and commission sorting and review filters are refused for non-administrators. The CMS lists still work. |
| Retest requirements | Call the search as a fictional customer, as a guest and as an administrator on the non-production backend, and compare the fields. |
| Shared reference | [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts): the store search is an administrative listing on a non-admin path that the customer app also calls (SYS-E024, class A). This finding records the DF-026 personal-data impact and is not counted again. |
| Status | Draft |

### DF-026-F003 · The single-store cart rule is checked only in the app, and the check is skipped when the cart cannot be read

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-026 · DS-208 · UI-197, UI-158 · DR-187 |
| Affected actor | Customer |
| Preconditions | The cart holds items from store A, and the customer adds a product from store B. |
| Reproduction steps | Not reproducible at runtime. Source path: the cart read fails (network blip, timeout or server error) while the add succeeds; or an API client adds directly. |
| Expected behaviour | No design statement on carts with several stores. Implemented (declared in the code): the dialog says *Only one shop per order. Your cart already has items from another shop.*; the cart screen comment says "The cart is single-vendor by rule"; checkout refuses multi-store carts (DF-026-E005, DF-026-E006, DF-026-E007). Proposed: the server enforces the rule when the item is added. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the app reads the cart and compares the first item's store with the product's store. On a read error it breaks out and adds anyway ([`addItemToCart` product_bloc.dart:575-605](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L575-L605); the same applies in [`addItemToCart` shop360_bloc.dart:613-641](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/bloc/shop360_bloc.dart#L613-L641)). The server's add checks product, variant and stock, with no store comparison ([`addToCart` CartService.kt:78-149](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L78-L149)). With two stores in the cart, the totals use the first item's store tax and delivery fee ([`toDto` CartService.kt:563-613](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/cart/CartService.kt#L563-L613)), and the notice covers only that store. Checkout preparation refuses with *Cart contains items from multiple vendors. Please checkout separately.* ([`prepareCheckout` CheckoutService.kt:554-618](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/CheckoutService.kt#L554-L618)). |
| Evidence IDs | DF-026-E005, DF-026-E006, DF-026-E007 |
| Evidence status | Verified |
| Implementation assessment | Partial Match |
| Root cause | The rule is a client pre-check that lets the add through on a read error. The server accepts any combination until checkout. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer builds a cart that cannot be checked out, priced on one store's policy, and learns this only at checkout. |
| Business impact | Abandoned checkouts. No money is affected, because checkout refuses the cart. |
| Operational impact | Support may have to explain the refusal. |
| Recommendation type | Correct |
| Recommended correction | Enforce the single-store rule in the server's add with a specific error, which the app maps to the existing dialog. In the app, treat a failed cart read as a failure, not a pass. |
| Alternatives | Allow multi-store carts and split them into one order per store at checkout (product decision; a larger change). |
| Acceptance criteria | The server refuses an item from a second store with a defined error, and the app shows the dialog. No cart can hold two stores. |
| Retest requirements | Add from store A, then from store B with the cart read forced to fail, and again by a direct API call. |
| Shared reference | None |
| Status | Draft |

### DF-026-F004 · Smart Shops lists active stores that are not approved, and their pages show no products

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-026 · DS-206 · UI-174, UI-164 |
| Affected actor | Customer; vendors under review or rejected |
| Preconditions | A store is active, but its review status is not APPROVED. A code comment records that "a store registers ACTIVE and is still UNDER_REVIEW until an admin decides" (DF-026-E002). Which registration or administration paths produce this state in practice is unverified (DF-028). |
| Reproduction steps | Not reproducible at runtime. Source path: with such a store present, open Smart Shops or search it. |
| Expected behaviour | Implemented (declared in the code): consumer visibility means active and approved, and store products and product details apply that rule ([`APPROVED` ConsumerVisibleProviderSpec.kt:14-44](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ConsumerVisibleProviderSpec.kt#L14-L44)). Proposed: the store list and the store search apply the same rule. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the list uses active stores only, with no review filter ([`findByIsActiveTrue` ProviderService.kt:496-500](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L496-L500)). The search filters review status only when the client sends it ([`reviewStatus` ProviderService.kt:700-711](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L700-L711)), and the app does not send it. The store's products are empty unless the store is consumer-visible ([`isConsumerVisible` ProviderService.kt:508-525](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L508-L525), [`buildProductSpecification` ProductService.kt:615-655](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductService.kt#L615-L655)). |
| Evidence IDs | DF-026-E002, DF-026-E003 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The list and search queries do not use the shared visibility rule. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A listed store opens to *No items found* or an empty grid. |
| Business impact | Customers see the name and logo of stores that have not passed review, or were rejected. |
| Operational impact | Approval does not control listing; only the active switch does. |
| Recommendation type | Correct |
| Recommended correction | Apply the consumer-visibility rule in the store list and in the customer search. |
| Alternatives | Have the app send review status APPROVED in the search body. This does not fix the default list. |
| Acceptance criteria | Only active, approved stores appear in Smart Shops and in search results. |
| Retest requirements | With one store active and under review and one active and rejected, load Smart Shops and search for both. |
| Shared reference | None. Related: DF-028-F003 (self-registration sets its own review status). |
| Status | Draft |

### DF-026-F005 · Store, product and cart load failures show a blank page, the empty-shop message or an empty cart, with no retry

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-026 · DS-206, DS-207, DS-208 · UI-164, UI-197, UI-158 |
| Affected actor | Customer |
| Preconditions | Offline, a timeout or a server error while a screen loads |
| Reproduction steps | Not reproducible at runtime: the screens are behind sign-in, and the emulator has no backend. |
| Expected behaviour | No design statement for failures. Implemented elsewhere in this flow: Smart Shops shows an error message with *Retry* ([`InitDiscoverEvent` providers.dart:62-92](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/discover/widget/providers.dart#L62-L92)). Proposed (platform practice): each screen tells a failure apart from an empty result and offers a retry. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: on the store page, the bloc raises an error event that its catch-all handler ignores, and the store state has no error state. The category area and the grid render nothing ([`ShopEvent` shop_bloc.dart:38](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/bloc/shop_bloc.dart#L38), [`loadCategories` shop_bloc.dart:136-159](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/bloc/shop_bloc.dart#L136-L159), [`shrink` shop_screen.dart:153-155](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_screen/shop_screen.dart#L153-L155)). On the product page, a failed load shows *The shop is currently empty* / *We’re adding new items soon* ([`CustomError` product_screen.dart:283-286](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L283-L286), [`no_item_error_body` custom_error.dart:25-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/custom_error.dart#L25-L37)). In the cart, a failed load shows the empty cart, sets the badge to 0 and shows a snackbar ([`loadCart` cart_bloc.dart:68-99](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/cart/bloc/cart_bloc.dart#L68-L99)). Snackbars fall back to the untranslated "Error" when the server sends no message, which is the case offline. |
| Evidence IDs | DF-026-E003, DF-026-E004, DF-026-E006 |
| Evidence status | Verified |
| Implementation assessment | Partial Match |
| Root cause | Error handling was built screen by screen, and three screens map a failure onto their empty state. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Offline or during an outage, the customer is told the shop or the cart is empty, and must leave and come back to retry. |
| Business impact | Lost sessions; customers may believe their cart was emptied. |
| Operational impact | Reports of "empty shop" or "empty cart" during outages. |
| Recommendation type | Correct |
| Recommended correction | Add error states with *Retry* on the store page, the product page and the cart, as Smart Shops does. Use a translated generic message instead of "Error". |
| Alternatives | One shared error widget with retry for all catalogue screens. |
| Acceptance criteria | With the network off, or on a server error, each screen shows a translated error and a working retry. An empty store or cart still shows its empty state. |
| Retest requirements | Offline and server-error responses on each screen, in English and Arabic. |
| Shared reference | None. The raw "Error" fallback recurs in other blocs (see the notes). |
| Status | Draft |

### DF-026-F006 · A product link opened while signed out is not opened after sign-in

| Field | Value |
|---|---|
| Category | Navigation Issue |
| Affected flow, steps, screens and rules | DF-026 · entry before DS-207 · UI-197 |
| Affected actor | A signed-out customer who receives a shared product link, for example a new user |
| Preconditions | Signed out; a valid product link |
| Reproduction steps | Partly observed: a link with a placeholder ID opens the introduction (OBS-1, DF-026-E001). The rest is not reproducible at runtime, because a valid ID needs a backend. Source path: open a valid link while signed out; introduction or sign-in; sign in; dashboard. |
| Expected behaviour | No design statement for links. Implemented (declared in the code): the link "is not lost", and it is consumed "after the app shell (e.g. dashboard) is on screen" (DF-026-E009). Proposed: after sign-in or registration, the customer lands on the linked product. |
| Observed behaviour | Observed (placeholder ID): the introduction appears and no product opens (DF-026-E001). |
| Source-derived behaviour | Implemented: the link is stored. The signed-out branch of the splash routes to the introduction or sign-in, marks the shell ready and does not consume the product ([`introScreen` splash_screen.dart:125-142](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L125-L142), [`markShellReady` splash_screen.dart:150-177](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L150-L177)). Sign-in ends in a navigation that replaces the stack with the dashboard and never consumes the pending product ([`navigateAfterAuthenticatedLogin` auth_navigation.dart:12-90](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/auth_navigation.dart#L12-L90)). The only consumer is the splash's signed-in branch ([`consumePendingAndNavigate` splash_screen.dart:100-109](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L100-L109)). Because the shell is marked ready, a second tap while still signed out pushes the product page over the introduction or sign-in. The product API needs authentication, so the page shows *The shop is currently empty* ([`openProductFromDeepLink` product_deep_link_navigation.dart:53-85](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/product_deep_link_navigation.dart#L53-L85), [`authenticated` SecurityConfig.kt:231](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L231)). |
| Evidence IDs | DF-026-E001, DF-026-E009 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The link handler marks the shell ready whatever the sign-in state, and the sign-in path has no step that consumes a pending link. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A new customer who follows a shared link must find the product again by hand. A second tap shows a misleading "empty shop" page. |
| Business impact | Shared product links are a referral path, and the target is lost at registration. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Mark the shell ready only after an authenticated landing. Consume the pending product at the end of the post-sign-in navigation and after registration. |
| Alternatives | Allow product viewing before sign-in (product decision, DF-026-R04). |
| Acceptance criteria | A valid link opened while signed out leads to the product after sign-in or registration. A second tap while signed out does not open a broken product page. |
| Retest requirements | A valid product link: signed out (first run and returning user) followed by sign-in; signed in; app in the background. |
| Shared reference | SYS-F019. Flow-specific impact: product links |
| Status | Draft |

### DF-026-F007 · The reel details sheet shows and dials a compiled placeholder number when the store has no phone

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-026 · DS-212 · UI-198 |
| Affected actor | Customer |
| Preconditions | The store has no contact phone; the field is optional. |
| Reproduction steps | Not reproducible at runtime. Source path: reels feed → product details → contact bar. |
| Expected behaviour | No design statement. Proposed: without a store phone, the contact action is hidden or disabled. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: when the store phone is empty, the sheet falls back to a compiled constant, displays it in the contact bar and dials it ([`resolveStoreContactPhone` reel_product_details_sheet.dart:20-24](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart#L20-L24), [`_ContactStoreBar` reel_product_details_sheet.dart:520-597](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/shop_360/widget/reel_product_details_sheet.dart#L520-L597)). The store's contact phone column is optional ([`contactPhone` Product.kt:194](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/product/entity/Product.kt#L194)). The constant's value is not reproduced here. |
| Evidence IDs | DF-026-E010 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A development placeholder is used as the production fallback. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer may call a number unrelated to the store, believing it is the store's. |
| Business impact | Calls may reach a third party, which harms trust. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Hide the contact bar when the store has no phone. If the bar is wanted for every store, require a phone at store approval. |
| Alternatives | Route the call to the platform's support channel instead. |
| Acceptance criteria | No placeholder number appears anywhere in the app. A store without a phone shows no call action. |
| Retest requirements | Open the reel of a store without a phone. |
| Shared reference | None. Distinct from DF-031-F002 (support contacts compiled into the app). |
| Status | Draft |

### DF-026-F008 · Add to cart shows no progress, so repeated taps add the item again

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-026 · DS-208 · UI-197 · DR-187 |
| Affected actor | Customer |
| Preconditions | Slow network; the customer taps *Add to cart +* again before the confirmation. |
| Reproduction steps | Not reproducible at runtime. Source path: tap *Add to cart +* twice in quick succession. |
| Expected behaviour | Implemented (declared in the code): the listener shows a blocking loader for the "adding" state. The favourite button on the same bar ignores a second tap while its request is in flight, "so a double-tap cannot leave the button and the server disagreeing" (DF-026-E005). Proposed: one add per intent. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: no code emits the "adding" state, so the loader never shows ([`AddItemToCartState` product_screen.dart:238-278](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L238-L278), [`_performAddToCart` product_bloc.dart:623-638](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/bloc/product_bloc.dart#L623-L638)). The button has no loading flag ([`AddItemToCartEvent` product_screen.dart:562-569](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/product/product_screen.dart#L562-L569)). Each tap runs a new add, and the server merges each one into the same line, giving quantity 2, 3 and so on (DF-026-E005). The reels feed differs: its add emits the loading state, and its listener shows a blocking loader until the request ends, so this finding applies to the product page only. |
| Evidence IDs | DF-026-E005 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The loading state is declared and handled but never emitted. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Unexpected quantities in the cart, which the customer must reduce. |
| Business impact | Minor: the cart and the checkout show the quantity before payment. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Emit the loading state, or set the button's loading flag, while the add runs, and ignore taps in flight. |
| Alternatives | Debounce the button. |
| Acceptance criteria | Two quick taps add one unit. |
| Retest requirements | Throttled network, double tap on the product page and in the reels sheet. |
| Shared reference | None |
| Status | Draft |

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-026-R01 | D. Technical | Correct | One price source for the cart and checkout: flag changed prices and stock on the line, and confirm them before the order | Addresses DF-026-F001 (DF-026-E005, DF-026-E006, DF-026-E007) | Yes: whether the price is locked when the item is added |
| DF-026-R02 | B. Product | Requires Product Decision | Decide delivery-route eligibility after the cart: locker, address and gift; whether Fast Delivery exists; whether the cart warns about locker state | Q-006 and CF-018 (DF-026-E006, DF-026-E008) | Yes |
| DF-026-R03 | C. UI/UX | Clarify | Confirm whether fixed translucent backings satisfy DR-196, or require caption colours chosen by the video's brightness; reword AC-3 to match | AC-3 not met as worded (DF-026-E010) | Yes: design owner |
| DF-026-R04 | B. Product | Requires Product Decision | Decide whether shared product links and store browsing work before sign-in. This is input to the guest-browsing question that the Q-018 record leaves open for DF-025 | Every catalogue API needs sign-in; shared links reach new users (DF-026-E009; DF-026-F006) | Yes |

### DF-026-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: a cart line stores the price at the time of adding. The line shows the live variant price, while the totals, the quote and the order use the stored price. The server's price and stock flags are unused, and carts never expire. |
| Intended behaviour | No design statement. Implemented (declared in the code): the cart total is the amount charged, and a moved item price forces re-confirmation at order creation. |
| Identified problem | The customer sees one price and pays another, and the declared re-confirmation never fires. |
| Supporting evidence (IDs) | DF-026-E005, DF-026-E006, DF-026-E007 |
| Root cause | See DF-026-F001 |
| User impact | Clear, consistent prices, and a prompt when a price or the stock changed. |
| Business impact | Hypothesis: fewer price disputes, and every order at the decided price. Not measured. |
| Operational impact | Fewer reconciliation cases between support and vendors. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: on each cart read, the server compares stored and live prices and stock and returns flags. The app shows a change on the line, with the old price, and asks the customer to accept it. The quote prices from the live price, or from a locked price with an expiry if the business chooses locking. The order line price equals the accepted price. |
| Alternatives, with advantages and disadvantages | (a) Always the live price: simplest, with no lock to explain; vendor changes apply at once. (b) Price locked when added, with an expiry the business sets: protects the customer, but needs an expiry job and messaging. (c) Keep the snapshot but show it on the line: the smallest change, but vendors' changes never reach open carts. |
| Dependencies and implementation considerations | The price-locking decision. The DF-007, DF-008 and DF-020 review screens. The existing validation endpoint and line flags. The carts tables sit outside the migrations (SYS-F003) if a column is added. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: no order line differs from the price the customer confirmed. Measure by sampling orders against the variant price at confirmation, before and after the change. |
| Acceptance and retest criteria | As in the acceptance criteria and retest requirements of DF-026-F001 |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (price-locking policy) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Add: line stores price P1"] --> a2["Vendor changes price to P2"]
    a2 --> a3["Cart line shows P2; totals use P1"]
    a3 --> a4["Quote and order at P1, no prompt"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Add: line stores price P1"] --> b2["Vendor changes price to P2"]
    b2 --> b3["Cart read flags the change"]
    b3 --> b4["Customer accepts P2, or a decided lock keeps P1"]
    b4 --> b5["Quote and order at the accepted price"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-026 (whole flow) | Notes only | Unverified | Partially Collected | DF-026-E002, DF-026-E003, DF-026-E004, DF-026-E005, DF-026-E006, DF-026-E008, DF-026-E010 | In the source, customers browse stores, choose a colour and size, and add to one server cart that feeds locker, address and gift checkout. Build 19 was observed only at the product-link entry. The design verdict waits for Q-006 and CF-018 (delivery eligibility and Fast Delivery) and for the DR-196 colour rule. Cart line prices and totals use different prices (DF-026-F001). |
| `DF-026/DS-206` | Approve | Unverified | Partially Collected | DF-026-E002, DF-026-E003, DF-026-E009 | Smart Shops lists and searches stores and shows busy or closed badges. A tap opens the store page with categories, search and filters. Not observed in build 19. |
| `DF-026/DS-206/UI-174` | Approve | Unverified | Partially Collected | DF-026-E002 | Clear as the store entry, with error and empty states. Not observed in build 19. |
| `DF-026/DS-206/UI-164` | Approve | Unverified | Partially Collected | DF-026-E003 | Clear as the store page. In the source, a failed load leaves it blank (DF-026-F005). |
| `DF-026/DS-207` | Approve | Unverified | Partially Collected | DF-026-E003, DF-026-E004, DF-026-E010 | Colour and size choices come from the available variants. Price and stock follow the selection, and out-of-stock disables the action. Products with a video open the reels feed. |
| `DF-026/DS-207/UI-164` | Approve | Unverified | Partially Collected | DF-026-E003 | A product tile opens the product page, or the reels feed for products with a video. |
| `DF-026/DS-207/UI-197` | Approve | Unverified | Partially Collected | DF-026-E004 | Product page with colour and size selectors and a size guide. The handoff frame for this node is named "My Orders - Ongoing - Empty", so no visual claim is made. |
| `DF-026/DS-208` | Approve | Unverified | Partially Collected | DF-026-E005, DF-026-E006, DF-026-E007, DF-026-E008 | *Add to cart +* adds the selected variant (quantity 1) to a server cart, and My Cart opens from the cart icon. The one-store rule is checked only in the app (DF-026-F003). |
| `DF-026/DS-208/UI-197` | Approve | Unverified | Partially Collected | DF-026-E005 | The action bar adds and confirms with a snackbar. There is no progress indicator during the add (DF-026-F008). |
| `DF-026/DS-208/UI-158` | Notes only | Unverified | Partially Collected | DF-026-E006, DF-026-E008 | My Cart shows lines, totals, the store's availability, *Go to checkout* and *Send as gift*. There is no locker warning. Whether the cart blocks purchase when no locker is available is CF-018. |
| `DF-026/DS-212` | Notes only | Unverified | Partially Collected | DF-026-E008, DF-026-E010 | Reel text uses white on fixed dark backings and navy on a light sheet; nothing switches with the video's brightness. The colour rule and the Fast Delivery variant are open (DR-196, CF-018). |
| `DF-026/DS-212/UI-198` | Notes only | Unverified | Partially Collected | DF-026-E008, DF-026-E010 | The reel details sheet has no Fast Delivery label, and no Fast Delivery method exists. It waits for CF-018. |
| `DF-026/UI-159` | Notes only | Unverified | Partially Collected | DF-026-E008 | Locker checkout screen (DF-007). It is reached from the cart's delivery sheet when the customer has an available locker location. Assessed in DF-007. |
| `DF-026/UI-194` | Notes only | Unverified | Partially Collected | DF-026-E008 | In the source, without an available locker the customer reaches the no-locker gate and can still choose address delivery. The fallback is Q-006 and CF-018. |
| `DF-026/UI-177` | Notes only | Unverified | Partially Collected | DF-026-E010 | Implemented as the reels tab and as the destination for products with a video. No step is assigned in the handoff. |
| `DF-026/UI-199` | Notes only | Unverified | Partially Collected | DF-026-E010 | A reel visual reference without a step; it cannot be matched to the build without Figma. |
| `DF-026/UI-216` | Notes only | Unverified | Partially Collected | DF-026-E002, DF-026-E003 | Store search (Smart Shops) and product search (store page) exist. Which one this label anchors is unverified. |
| `DF-026/DR-194` | Notes only | Unverified | Partially Collected | DF-026-E006, DF-026-E008 | Not in the cart. The locker check runs in the delivery sheet after *Go to checkout*. Whether purchase is blocked is Q-006 and CF-018. |
| `DF-026/DR-195` | Notes only | Unverified | Partially Collected | DF-026-E008 | No Fast Delivery exists; the code removed the chip on purpose. Waits for CF-018. |
| `DF-026/DR-196` | Notes only | Unverified | Partially Collected | DF-026-E010 | Both colours are used, but on fixed backings rather than chosen by the background. The design owner should confirm (DF-026-R03). |
| `DF-026/DR-187` | Approve | Unverified | Partially Collected | DF-026-E005 | Implemented: the selected variant is added; out of stock disables the action; a signed-out user is asked to sign in. |

## 15. Remaining limitations

- No DF-026 screen was reached in build 19. The app has no guest entry, and the emulator has no backend or test account. Only the product-link entry was observed, with a placeholder ID that the app discards (OBS-1). Every step assessment is source-derived and stays *Unverified* until a non-production backend and fictional accounts exist.
- Figma is unavailable (D06). The designed content of UI-174, UI-164, UI-197, UI-158 and UI-198 is known from handoff titles only. The UI-197 frame name ("My Orders - Ongoing - Empty") does not match its title. No visual equivalence is claimed.
- The source declares build 16, and equivalence with build 19 is not proven (D07). The build 19 package was not inspected for this flow.
- Checkout screens (DF-007, DF-008, DF-020) were not assessed. Whether the review screen shows stored or live line prices is unverified, and this affects the severity of DF-026-F001.
- How often an active store lacks approval depends on the registration and administration paths reviewed in DF-028; the reach of DF-026-F004 is unverified.
- The cart and variant tables are created outside the migrations (SYS-F003). Their foreign keys and cascade rules are unknown, so the effect of deleting a variant that sits in a cart is unverified (NS-16).
- Configuration files (schema generation, pricing defaults) were not opened, because they may hold secrets.
- The CMS snapshot dates from April 2026 (D08); the CMS in use today may differ.
- Arabic and right-to-left layout, screen-reader labels and font scaling were not observed.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 21 of 21 flow items and 2 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-026 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:34:02.155Z) |
| Native submission status | Submitted in the explorer and exported natively; 23 records in the flow export |
| Expected scoped decision items | 21 |
| Submitted scoped decision items | 21 |
| Approved count | 9 |
| Rejected count | 0 |
| Notes-only count | 12 |
| Linked questions answered | 1 (Q-006) |
| Linked conflicts answered | 1 (CF-018) |
| Missing review items | 0 |
| Pending management decisions | CF-018, Q-006 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified; runtime pending. Only the signed-out product link was observed |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `58cf0cf944280ad01f23e2ec5b76032811dabfd8b4966f49c6cb182c6bce20ca`) |

### Submission summary

- **Overall engineering assessment.** In the build 16 source, customers browse stores, open a product, choose a colour and size and add it to one server cart that feeds locker, address and gift checkout. Build 19 was observed only at the signed-out product-link entry, so every step assessment is source-derived and runtime pending. Browsing, variant choice and add to cart are clear and implementable; the cart warning, Fast Delivery and the reel caption colour remain open.
- **Main strengths.** Store search with busy and closed badges, store pages with categories and filters, variant-driven price and stock, out-of-stock disabling the action, a sign-in prompt for signed-out customers and one server cart.
- **Main concerns.** Cart lines show the current price while totals and the order use the price stored at add time (DF-026-F001, High). The customer store search returns commission, contact e-mails, review status and reviewer notes to any account (DF-026-F002, instance of SYS-F012). Smart Shops lists active stores that are not approved, and their pages are empty (DF-026-F004).
- **Remaining implementation risks.** The single-store rule is enforced only in the app and skipped when the cart cannot be read (DF-026-F003). Load failures show blank or empty states without retry (DF-026-F005). A product link opened while signed out is lost after sign-in (DF-026-F006). The reel sheet can dial a compiled placeholder number (DF-026-F007). Repeated taps on the product page add the item again (DF-026-F008).
- **Remaining business decisions.** Q-006 and CF-018 decide delivery eligibility, whether the cart warns or blocks without a locker (DR-194) and Fast Delivery (DR-195). Q-018 holds the reel caption colour question (DR-196).
- **Recommended improvements.** Keep browsing and add to cart as designed. Decide Q-006, CF-018 and the DR-196 colour rule. Restrict the provider search response and price the cart from one source. Observe the flow in build 19 with a non-production backend and fictional accounts before closing it.
- **Outstanding evidence limitations.** Source verified; runtime pending. Only the signed-out product link was observed. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

None: every submitted decision equals the draft decision.
