# DF-028 · Register a shop and manage its catalogue: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let a merchant apply to sell through the app and have the application reviewed. Once approved, the merchant maintains the shop's products and categories. |
| Main users | Vendor applicants and approved vendors. Administrators review applications in the CMS: the code implies this actor, but the ticket does not name it. |
| Current implementation | Flutter app. A two-page registration wizard requires every shop document type the CMS publishes. An under-review screen refreshes on resume and on push. My Shop offers a single-page product form (information, variants, media) and category management. Backend: provider creation checks documents on the server. A review endpoint sends a push and an e-mail. Category and product changes check ownership. CMS: pages for pending, rejected and accepted providers and for document types. |
| Main observations | All observations are source-derived; none was observed at runtime. The journey is implemented end to end. The provider review and administration endpoints accept any signed-in caller, including a guest-token caller (Critical). Registration documents sit in the publicly served uploads folder. Any caller can overwrite another shop's product attribute values. The server stores the review status the client sends. The CMS always sends an empty rejection reason. There is no product photo guidance and no vendor rotation upload. The media section tells vendors to upload a video they cannot upload. |
| Evidence limitations | No runtime evidence exists. The entry is behind sign-in, and the isolated environment has no backend (RTB-E014, access boundary only). Figma is unavailable (D06). The source declares build 16; equivalence with build 19 is not assumed (D07). Configuration files were not read, so upload limits and hosts are unknown. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 22 Approve, 0 Reject, 15 Notes only; whole flow Notes only. Draft before revalidation: Implementation: Unverified, from source reading only. Two items are Missing, each backed by a completed search. Design: Notes only until Q-011 (application review) and Q-016 (catalogue rules) are decided. Ten draft findings: one Critical, two High, three Medium and four Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Steps 10/10 · screen-at-step items 22/22 · rules 5/5 · acceptance criteria 3/3 · linked Q 2 · linked CF 0 · findings 10 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-028 · Register a shop and manage its catalogue |
| Domain | Merchant tools |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-028 · `local/workbooks/DF-028.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-028) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Register a shop and manage its catalogue. |
| Business area | Merchant tools |
| Actors | Primary: Vendor · others: Vendor applicant |
| Trigger | Select Become a Vendor, Add Product or category editing. |
| Preconditions | Registration is for an applicant. Catalogue maintenance assumes access to the shop menu. |
| Inputs | Not stated in the ticket. Implemented: shop name, logo, store type, contact e-mail, phone, business registration number and an optional tax number. Then street, country, city, state and an optional postal code, plus one file for each published shop document type. For products: names, two descriptions, category, price, store-wide delivery fee and sales tax, locker size, category attributes, variants and photos. Category edits and deletion requests. |
| Outputs | Not stated in the ticket. Implemented: an inactive provider record in `UNDER_REVIEW` with its document records, and a push to the owner and administrators. Then a review decision (`APPROVED` or `REJECTED`) with a push and an e-mail. Then active products with images and attribute values, and updated or deleted categories. |
| Completion condition | Application shows under review, product creation is offered, or category deletion reaches its confirmation state. |
| Upstream dependencies | None in the ticket. Implemented: the entry is the account profile action *Switch to vendor* (DF-031; TRACEABILITY IL-03). |
| Downstream handoffs | None in the ticket. TRACEABILITY records AI Reels (DF-029, IL-04) and products that reach customer shopping and ordering (DF-026, DF-007, DF-008, IL-05). |
| Blocking decision | Branch · Q-011 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-241 shows the application review state. | Source-derived. After a successful submission the app replaces the stack with the under-review screen. It shows *Your account is under review* and *You will be notified once it has been approved*. Not observed at runtime. To verify, submit a fictional application on an approved non-production backend. | Partially Collected | DF-028-E005, DF-028-E011 |
| AC-2 | DS-244 and DS-365 expose product image input and guidance. | Source-derived. The media section offers gallery and per-colour photo input with formats and size. A completed search found no photo guidance (DF-028-F006). Rotation imagery is not offered to vendors (DF-028-F007). Partly met in source; not observed. | Partially Collected | DF-028-E016, DF-028-E017 |
| AC-3 | DS-247 shows deletion disabled in the depicted nonempty-category state (DR-201). | Source-derived. The delete dialog disables *Delete* when the category has products or subcategories, and the server refuses the deletion too. Not observed. | Partially Collected | DF-028-E020 |

### Current journey (As-Is)

Implemented, from source reading only; nothing in this journey was observed. *Switch to vendor* in the account profile routes by store state. A user without a store sees *Become a vendor* (UI-180). *Continue* opens the wizard: page 1 holds contact channels (UI-209), page 2 the address and shop documents (UI-253). *Complete info* uploads the files, creates the store in `UNDER_REVIEW` and opens the under-review screen (UI-181). An administrator decides in the CMS pending page. Approval opens the vendor home. Rejection shows the reason, if any, and *Edit store details*. In the vendor home, My Shop's *+* menu (UI-232) leads to Create product or to Manage categories (UI-233). Create product is a single form with information, variants and media sections (UI-244, UI-229, UI-230). Categories are edited from the row menu (UI-227). Deletion opens a dialog whose *Delete* is disabled for a non-empty category (UI-228).

```mermaid
flowchart LR
  P["Account profile: Switch to vendor"] -->|no store| B["Become a vendor UI-180"]
  P -->|store pending or rejected| U["Under review UI-181"]
  P -->|store approved or active| H["Vendor home"]
  B -- Continue --> W1["Page 1: contact channels UI-209"]
  W1 -- Next --> W2["Page 2: address and shop documents UI-253"]
  W2 -- "Complete info" --> S["File uploads, then create store UNDER_REVIEW"]
  S --> U
  U -. "CMS approves" .-> H
  U -. "CMS rejects" .-> R["Rejection state with reason and Edit store details"]
  H --> M["My Shop plus menu UI-232"]
  M -- "Add product" --> C["Create product: information UI-244, variants UI-229, media UI-230"]
  C -- Create --> M
  M -- "Add category" --> MC["Manage categories UI-233"]
  MC -- Edit --> E["Edit category UI-227"]
  MC -- Delete --> D["Delete dialog, disabled when not empty UI-228"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-239 · Complete profile and contact channels

| Field | Value |
|---|---|
| Actor | Vendor applicant |
| User action | Complete profile and contact channels — Vendor registration |
| Expected system response (Designed) | Become a vendor → Vendor profile contact channels (Depicted states • transition inferred) |
| Observed in build 19 | Not observed. The entry (*Switch to vendor* in the account profile) is behind sign-in, and the session stopped at the sign-in screen (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Switch to vendor* routes by store state. With no store it opens *Become a vendor*. With a store that is neither active nor `APPROVED` it opens the under-review screen. Otherwise it opens the vendor home. *Continue* opens the two-page wizard; swiping between pages is disabled. Page 1 requires shop name, logo, store type, contact e-mail, phone and business registration number; the tax number is optional. *Next* is enabled only when the required fields are filled (DF-028-E001, DF-028-E002). |
| Source-derived reading | Consistent |
| Next state | Wizard page 2: physical address and shop documents (UI-253) |
| Alternative branches | An existing pending or rejected store opens the under-review screen. An approved or active store opens the vendor home (DF-028-E001). |
| Error scenarios | None specific to page 1. The vendor view is stored before the store check, and the landing rule uses `isActive` only while the switch also accepts `APPROVED`. Both belong to DF-031 and are noted there (DF-028-E001). |
| Screens | UI-180, UI-209 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E001, DF-028-E002 |
| Findings | — |
| Outstanding questions | Q-011: its eligibility and invitation policies decide whether open self-registration through *Become a vendor* stays as designed |

### DS-240 · Enter address and supply shop documents

| Field | Value |
|---|---|
| Actor | Vendor applicant |
| User action | Enter address and supply shop documents — Profile step two |
| Expected system response (Designed) | Vendor profile contact channels → Vendor physical address and shop documents (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (as DS-239; RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: page 2 requires street, country, city and state; the postal code is optional. The documents section lists the types the CMS publishes for owner type `PROVIDER`, and every published type is mandatory. Each document is a gallery image or a PDF. The files are uploaded to the generic file endpoint, folder `docs`, at submission (DF-028-E003). The server saves them under a random name in the publicly served uploads folder (DF-028-E010, DF-028-F002). After a failed type-list load, or after any submission attempt, the section shows *No documents required* (DF-028-E004, DF-028-F005). Any authenticated caller can create, change or delete document types (DF-028-E008, DF-028-F001). |
| Source-derived reading | Partly consistent |
| Next state | Submission (DS-241) |
| Alternative branches | Back returns to page 1 and keeps the entered values. When the CMS publishes no type, the section shows *No documents required* and submission proceeds. |
| Error scenarios | A missing document makes the client refuse submission and name the missing documents. The server also refuses with `VendorDocumentsMissingException` when the caller registers their own store. The file picker accepts images and PDF only and gives a hard-coded English message. The client does not check document size; the server checks size and extension at submission (configured limits not read). |
| Screens | UI-209, UI-253 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E002, DF-028-E003, DF-028-E004, DF-028-E008, DF-028-E010 |
| Findings | DF-028-F001, DF-028-F002, DF-028-F005 |
| Outstanding questions | Q-011: which documents are required and who verifies them |

### DS-241 · Submit and wait for review

| Field | Value |
|---|---|
| Actor | Vendor applicant |
| User action | Submit and wait for review — Documents supplied |
| Expected system response (Designed) | Vendor physical address and shop documents → Vendor registration under review (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Complete info* uploads the logo and then each document in sequence. It then posts the registration with review status `UNDER_REVIEW` and the user's ID (DF-028-E005). The server takes the caller from the token and requires every published document when the caller registers their own store. It saves the store inactive, records the documents and pushes a notification to the owner and to administrators (DF-028-E006, DF-028-E007). The app shows *Provider account created successfully* and opens the under-review screen. The screen shows *Your account is under review*, *You will be notified once it has been approved*, a banner and three status tiles (DF-028-E011). An administrator decides in the CMS pending page. The decision sets `APPROVED` or `REJECTED`, activates the store on approval, and sends a push and an e-mail (DF-028-E007, DF-028-E012). The screen refreshes on resume, on push and on profile update. On approval it opens the vendor home; on rejection it shows the reason and *Edit store details* (DF-028-E011). |
| Source-derived reading | Partly consistent: the pending state matches DR-200. The review endpoints accept any caller (DF-028-F001). The server stores the review status, rating and commission sent by the client (DF-028-F003). The CMS never sends a rejection reason (DF-028-F010). |
| Next state | Under-review screen (UI-181), later the vendor home (approved) or the rejection state (rejected) |
| Alternative branches | Rejected: *Edit store details* opens the store-profile editor, where resubmission is handled (DF-031), or *Back to home*. Pending: *Back to home*. |
| Error scenarios | A failed logo or document upload gives a localized message and creates no store. A server refusal (duplicate name, address rule, missing document) shows the server's message. After either, the documents section empties and the button stays disabled until a field changes (DF-028-F005). Files uploaded before a refused registration remain stored (NS-18). |
| Screens | UI-253, UI-181 |
| Rules | DR-200 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E004, DF-028-E005, DF-028-E006, DF-028-E007, DF-028-E008, DF-028-E009, DF-028-E011, DF-028-E012 |
| Findings | DF-028-F001, DF-028-F003, DF-028-F005, DF-028-F010 |
| Outstanding questions | Q-011: who approves, within what time, and how rejection is communicated (blocking decision of the flow) |

### DS-242 · Choose Add Product

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Choose Add Product — Shop menu |
| Expected system response (Designed) | My Shop add menu → New product basic fields (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: My Shop's *+* menu offers *Add product* and *Add category*. *Add product* opens Create product only when the store has at least one category. Otherwise a snackbar says *Add a product category before creating a product.* (DF-028-E013). |
| Source-derived reading | Consistent |
| Next state | Create product, information section (UI-244) |
| Alternative branches | *Add category* opens Manage categories. |
| Error scenarios | With no category the snackbar appears and My Shop stays open (NS-15). |
| Screens | UI-232, UI-244 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E013 |
| Findings | — |
| Outstanding questions | — (Q-016 concerns product fields and rules, not access to *Add product*) |

### DS-243 · Continue from product information to variants

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Continue from product information to variants — Product setup |
| Expected system response (Designed) | New product basic fields → Product variants empty state (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: Create product is one scrolling form with three sections (information, variants, media) and one *Create* button. There is no *Continue* between sections. The information section requires names, two descriptions, category, price, delivery fee, sales tax and locker size. It also shows the category's attribute fields, loaded from the category template. Delivery fee and sales tax apply to the whole store, and saving a product updates them for every product. *Create* scrolls to the first incomplete section (DF-028-E013, DF-028-E014). The variants section shows an empty state until a variant is added, and creation needs at least one valid variant (DF-028-E015). |
| Source-derived reading | Partly consistent: the content and order match, but the designed *Continue* step is replaced by sections on one page. |
| Next state | Variants section (UI-229) |
| Alternative branches | If the category template fails to load, a retry control appears; it does not block creation (DF-028-E014). |
| Error scenarios | An incomplete required field makes *Create* scroll to its section. |
| Screens | UI-244, UI-229, UI-189 |
| Rules | DR-208 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E013, DF-028-E014, DF-028-E015 |
| Findings | — |
| Outstanding questions | Q-016: which fields and required flags depend on category, and whether delivery fee and tax are per store |

### DS-244 · Continue to images and optional rotation imagery

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Continue to images and optional rotation imagery — Variants step complete |
| Expected system response (Designed) | Product variants empty state → Product image and rotation upload (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: the media section offers gallery photos and per-colour photos with *Supported formats: JPEG, PNG, WebP • Max size: 5MB*. At least one photo is required. Only regular photos are uploaded (image type `REGULAR`); rotation, 360 and AR media are filtered out, and the product is created with `is360Enabled` false (DF-028-E016, DF-028-E017). A video notice tells vendors to upload a promo clip but offers no upload control; the code states that administrators create videos (DF-028-E017). |
| Source-derived reading | Partly consistent |
| Next state | *Create* (DS-245) |
| Alternative branches | Per-colour photos for colour variants. |
| Error scenarios | A photo over 5 MB or of an unsupported type is refused by the client and the server. |
| Screens | UI-229, UI-230 |
| Rules | DR-205 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E015, DF-028-E016, DF-028-E017 |
| Findings | DF-028-F006, DF-028-F007, DF-028-F008 |
| Outstanding questions | Q-016: whether vendors supply rotation imagery, and which photo requirements block submission |

### DS-365 · Choose product imagery

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Choose product imagery — Product image step |
| Expected system response (Designed) | Product photo guidance → Product image and rotation upload (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: a completed search of the strings and Dart code in both languages, the backend and the CMS found no product photo guidance panel or text. The media section shows only the formats and size line. The image input is as described in DS-244 (DF-028-E016). |
| Source-derived reading | Partly consistent |
| Next state | Media section (UI-230) |
| Alternative branches | None |
| Error scenarios | As DS-244 |
| Screens | UI-190, UI-230 |
| Rules | DR-205 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E016 |
| Findings | DF-028-F006 |
| Outstanding questions | — (Q-016 decides only whether some photo requirements also block submission; it does not change the guidance itself) |

### DS-245 · Create product

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Create product — Image step |
| Expected system response (Designed) | Product image and rotation upload → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Create* posts the product with the provider ID from the cached profile. The server checks that the caller owns the store and the category, applies the store-wide pricing, checks SKU uniqueness and saves the product active. The app then uploads the gallery and colour photos to an ownership-checked endpoint. It then saves the attribute values to an endpoint without an ownership check (DF-028-F004). After a failed upload or attribute save, the created product stays active and the form stays open for a retry that reuses the product ID. On success the app shows a snackbar and returns to My Shop (DF-028-E018, DF-028-E019). |
| Source-derived reading | Partly consistent: the product is published before its photos and attributes are saved (DF-028-F009). |
| Next state | My Shop, with a success snackbar. The design leaves this state off-screen. |
| Alternative branches | Duplicate product reuses the same form (not in the design). |
| Error scenarios | Server validation refusal (price, stock, SKU), failed photo upload, failed attribute save. In each case a message appears and the form is kept (NS-12). |
| Screens | UI-230 |
| Rules | — |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E017, DF-028-E018, DF-028-E019 |
| Findings | DF-028-F004, DF-028-F009 |
| Outstanding questions | Q-016: whether a new product is published at once or after review, and who may hide it. The design leaves the state after *Create* undefined. |

### DS-246 · Open category editing

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Open category editing — Category selected |
| Expected system response (Designed) | Manage categories → Edit category (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: Manage categories lists the store's active categories. Each row has a menu with *Edit* and *Delete*; the activation toggle is commented out. *Edit* opens Edit category. On the server, category updates are allowed for an administrator or the store owner (DF-028-E020). |
| Source-derived reading | Consistent |
| Next state | Edit category (UI-227) |
| Alternative branches | *Delete* from the same row menu (DS-247). |
| Error scenarios | A server refusal shows the server's message. A change to another store's category is refused (NS-10). |
| Screens | UI-233, UI-227 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E020 |
| Findings | — |
| Outstanding questions | — |

### DS-247 · Request deletion

| Field | Value |
|---|---|
| Actor | Vendor |
| User action | Request deletion — Category contains products |
| Expected system response (Designed) | Edit category → Category deletion blocked (Depicted states • transition inferred) |
| Observed in build 19 | Not observed (RTB-E014, access boundary only). |
| Source-derived behaviour (Implemented) | Implemented: *Delete* is in the Manage categories row menu; Edit category has no delete action. The delete dialog states why a category cannot be deleted and disables *Delete* when the category has products or subcategories. The server locks the category row and refuses deletion with products, subcategories, attribute templates or archived products. It also handles a product added during the deletion (DF-028-E020). |
| Source-derived reading | Partly consistent: the blocked state matches DR-201, but deletion starts from the list rather than from Edit category. |
| Next state | Delete dialog, *Delete* disabled (UI-228) |
| Alternative branches | An empty category: *Delete* is enabled and the server deletes the category. |
| Error scenarios | A server refusal (409 with a reason code) shows the server's message (NS-13, NS-14). |
| Screens | UI-227, UI-228 |
| Rules | DR-201 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-028-E020 |
| Findings | — |
| Outstanding questions | — (Q-016's sub-question about a product added during deletion concerns a later moment; the depicted blocked state stands under any answer, and the server already refuses) |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-239 | UI-180 | Sites 515:776 | Become a vendor: Screen | Notes only | Unverified | Partially Collected | DF-028-E001, DF-028-E002 | Implemented as a landing screen with *Continue*. Whether open self-registration stays is open under Q-011. |
| DS-239 | UI-209 | Sites 2420:1858 | Vendor profile contact channels: Screen | Approve | Unverified | Partially Collected | DF-028-E002 | Wizard page 1 collects contact e-mail and phone with the shop identity fields. Every Q-011 outcome needs contact channels. |
| DS-240 | UI-209 | Sites 2420:1858 | Vendor profile contact channels: Screen | Approve | Unverified | Partially Collected | DF-028-E002 | *Next* is enabled only when page 1 is complete. |
| DS-240 | UI-253 | Sites 547:648 | Vendor physical address and shop documents: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-028-E003, DF-028-E004, DF-028-E010 | The address fields and CMS-published document slots are implemented. The section can wrongly show *No documents required* (DF-028-F005). Which documents are required is open under Q-011. |
| DS-241 | UI-253 | Sites 547:648 | Vendor physical address and shop documents: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E004, DF-028-E005 | *Complete info* submits. After a refused submission the documents disappear and the button is disabled (DF-028-F005). |
| DS-241 | UI-181 | Sites 546:573 | Vendor registration under review: Status or form state | Notes only | Unverified | Partially Collected | DF-028-E007, DF-028-E011 | The pending copy matches DR-200. How rejection is communicated is open under Q-011. The rejection reason is always empty (DF-028-F010). |
| DS-242 | UI-232 | Sites 196:2004 | My Shop add menu: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E013 | *Add product* and *Add category*; *Add product* needs an existing category. |
| DS-242 | UI-244 | Sites 2403:1468 | New product basic fields: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E013, DF-028-E014 | Reached from *Add product*. The field set depends on Q-016 and DR-208. |
| DS-243 | UI-244 | Sites 2403:1468 | New product basic fields: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-028-E014 | Category attribute fields are loaded from the category template. The section is followed by variants on the same page, with no *Continue*. |
| DS-243 | UI-229 | Sites 166:871 | Product variants empty state: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E015 | The empty state is implemented, and creation needs at least one variant. |
| DS-243 | UI-189 | Sites 650:771 | Create product: Screen | Approve | Unverified | Partially Collected | DF-028-E013 | Implemented as one scrolling form with three sections and one *Create* button. |
| DS-244 | UI-229 | Sites 166:871 | Product variants empty state: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E015 | As above |
| DS-244 | UI-230 | Sites 166:874 | Product image and rotation upload: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-028-E016, DF-028-E017 | Photo input is present. Rotation imagery is not offered to vendors (DF-028-F007), and the video copy is misleading (DF-028-F008). Vendor rotation scope is open under Q-016. |
| DS-365 | UI-190 | Sites 657:780 | Product photo guidance: Guidance panel | Approve | Missing | Verified | DF-028-E016 | A completed search found no guidance panel or text (DF-028-F006). |
| DS-365 | UI-230 | Sites 166:874 | Product image and rotation upload: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-028-E016, DF-028-E017 | As at DS-244 |
| DS-245 | UI-230 | Sites 166:874 | Product image and rotation upload: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-028-E018 | *Create* creates the product first and uploads photos afterwards (DF-028-F009). |
| DS-246 | UI-233 | Sites 196:2018 | Manage categories: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E020 | The category list has a row menu with *Edit* and *Delete*. |
| DS-246 | UI-227 | Sites 162:850 | Edit category: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E020 | Reached from the row menu. |
| DS-247 | UI-227 | Sites 162:850 | Edit category: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E020 | Edit category has no delete action; deletion starts from the list. The handoff infers that the design places deletion on Edit category, and Figma is unavailable to confirm it. |
| DS-247 | UI-228 | Sites 162:853 | Category deletion blocked: Embedded screenshot / state | Approve | Unverified | Partially Collected | DF-028-E020 | *Delete* is disabled, with the reason, when the category has products or subcategories. |
| — | UI-231 | Sites 191:1982 | My Products catalog: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-028-E013 | My Shop's product grid offers edit, duplicate, QR and delete, but no hide or publish control (Q-016). The handoff marks the navigation endpoint unverified. |
| — | UI-235 | Sites 205:526 | Vendor settings: Embedded screenshot / state | Notes only | Unverified | Partially Collected | DF-028-E021 | Shared with DF-031. Its profile header is a candidate for DR-207, whose note content is unavailable. |

### Screen observations

All points are source-derived. None was observed, and no visual claim is made.

- **Language.** The flow's strings exist in English and Arabic, including the under-review copy. One exception: the document picker's *Please select a PDF file* message is hard-coded in English (DF-028-E003).
- **Feedback.** Submission and creation show a blocking loading overlay and then a success or error snackbar. The under-review screen refreshes itself on resume and on push, so the applicant does not need to restart the app (DF-028-E011).
- **Empty and disabled states.** The documents section has an empty state that can appear wrongly (DF-028-F005). The variants section has an empty state, and the wizard's *Next* stays disabled until the page is complete. Category deletion has a disabled *Delete* with an explanation (DF-028-E020).
- **Structure.** Product creation is one long form, and *Create* scrolls to the first incomplete section. This replaces the designed stepwise *Continue*, which is a structural difference rather than a defect (DS-243).
- **Accessibility.** Not assessed: no runtime access.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-200 · The registration confirmation says the applicant will be notified after approval.

| Field | Value |
|---|---|
| Requirement | The registration confirmation says the applicant will be notified after approval. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Vendor applicant; when Documents supplied |
| Enforced at | Client (under-review copy) and server (push and e-mail on the decision) |
| Implementation behaviour | Implemented: the server sends a push on registration to the owner and administrators. On the decision it sends a push and an e-mail. The e-mail is sent after commit and skipped when the store has no address (DF-028-E007). |
| User-facing behaviour | Implemented: *Your account is under review* and *You will be notified once it has been approved* (Arabic *سيتم إشعارك عند الموافقة*), with the status tiles *Review in progress*, *Documents under review* and *We'll notify you soon* (DF-028-E011). Not observed. |
| Exceptions | Rejection is also notified. The in-app rejection state shows *No reason was recorded for this decision.* because the CMS sends no reason (DF-028-F010). |
| Consistency | Consistent with the copy. Who approves, and how rejection is communicated, are open under Q-011. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-028-E007, DF-028-E011, DF-028-E012 |
| Rationale | The handoff's product decision for this rule is Q-011 (*Who approves the vendor and how is rejection communicated?*). The text itself is clear, but the review policy behind it is undecided. |
| Findings | DF-028-F010 |

### DR-201 · The confirmation for a category that contains products depicts a disabled Delete control.

| Field | Value |
|---|---|
| Requirement | The confirmation for a category that contains products depicts a disabled Delete control. |
| Supporting evidence | Handoff: Depicted example · UI presentation · Approval pending; actor Vendor; when Vendor tries to delete a category that still has products |
| Enforced at | Client (disabled button) and server (row lock and 409 refusal) |
| Implementation behaviour | Implemented: the server locks the category row and refuses deletion with products, subcategories, attribute templates or archived products. A product added concurrently is caught and refused (DF-028-E020). |
| User-facing behaviour | Implemented: the dialog shows the reason and disables *Delete* when the product count is above zero or subcategories exist. Not observed. |
| Exceptions | The client does not block attribute templates or archived products; the server refuses those with a message. |
| Consistency | Consistent |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-028-E020 |
| Rationale | The depicted rule is clear and protects catalogue integrity. Q-016's sub-question (a product added before deletion completes) does not change the depicted state, and the server already handles it. |
| Findings | — |

### DR-205 · The guidance asks for clear photos with a clean background and asks the vendor to avoid blurry or dark photos.

| Field | Value |
|---|---|
| Requirement | The guidance asks for clear photos with a clean background and asks the vendor to avoid blurry or dark photos. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Vendor; when Product image step |
| Enforced at | Not implemented in any layer |
| Implementation behaviour | Implemented: none. A completed search (DF-028-E016) found no product photo guidance in the Flutter strings and code (English and Arabic), the backend or the CMS. |
| User-facing behaviour | Implemented: only *Supported formats: JPEG, PNG, WebP • Max size: 5MB*. |
| Exceptions | None |
| Consistency | Not implemented |
| Design decision | Approve |
| Implementation assessment | Missing |
| Evidence status | Verified |
| Evidence IDs | DF-028-E016 |
| Rationale | The guidance is clear, low-cost advice that supports catalogue quality. Q-016 decides only whether any requirement also blocks submission, which would add a rule. |
| Findings | DF-028-F006 |

### DR-207 · The note requests direct exposure of profile information.

| Field | Value |
|---|---|
| Requirement | The note requests direct exposure of profile information. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Vendor operator (pictured); when Navigation redesign |
| Enforced at | Client, if implemented |
| Implementation behaviour | Implemented, as a candidate only: vendor settings opens with a profile header (logo, store name, contact e-mail) that leads to the store-profile editor (DF-028-E021). |
| User-facing behaviour | Unverified |
| Exceptions | — |
| Consistency | Partly consistent, as a candidate only. The handoff ties the note to the vendor dashboard (UI-192, DF-030; node Sites 205:528), and the note's content is not available. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-028-E021 |
| Rationale | The note text, its target screen and its scope are unavailable without Figma. The handoff links its product decision to Q-018, which is not linked to this flow. A verdict needs the note content and the navigation redesign decision. |
| Findings | — |

### DR-208 · The note requests category-specific product fields.

| Field | Value |
|---|---|
| Requirement | The note requests category-specific product fields. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Vendor; when Vendor selects a category |
| Enforced at | Client (fields from the template) and server (template validation) |
| Implementation behaviour | Implemented: selecting a category loads its attribute template, and the form renders the fields with their required flags. The server rejects unknown codes, invalid values and missing required values. The write endpoint has no ownership check (DF-028-F004). Templates are maintained only through an administrator API; no CMS page uses it (DF-028-E022, SYS-F004). |
| User-facing behaviour | Implemented: dynamic fields in the information section, with a retry control when loading fails. Not observed. |
| Exceptions | A template load failure does not block creation (DF-028-E014). |
| Consistency | Consistent for the vendor-facing part |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-028-E014, DF-028-E019, DF-028-E022 |
| Rationale | The handoff links this rule to Q-016 (*Which product fields and required flags depend on category?*). Which fields apply per category is undecided. |
| Findings | DF-028-F004 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Self-service onboarding and catalogue upkeep serve the marketplace purpose. Trust and legal position are exposed in three ways. Applicants' contact data and document links are readable by any caller, and the documents themselves are publicly served. Any caller can approve or reject a shop. A self-registered store can set its own review status and rating. Self-registered stores start with zero commission unless an administrator changes it; whether that is intended is a commercial question outside this flow's linked questions. | DF-028-E006, DF-028-E008, DF-028-E009, DF-028-E010 | DF-028-F001, DF-028-F002, DF-028-F003 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The journey is complete in source. The review policy is undecided (Q-011), and so are the catalogue rules (Q-016): fields by category, store-wide pricing, publication, hiding, photo requirements and rotation imagery. The build has no hide or publish control. The rotation imagery and video the design and copy suggest are reserved to administrators. Bank details are not collected at registration; they belong to the Vendor banking area. | DF-028-E013, DF-028-E016, DF-028-E017 | DF-028-F007, DF-028-F008, DF-028-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The wizard and the product form guide the vendor with disabled states and scroll-to-error. Three points mislead or block. The documents section can say *No documents required* and then disable the button after an error. Rejected applicants are told no reason was recorded. The media section asks for a video the vendor cannot upload. Photo guidance is absent. | DF-028-E004, DF-028-E011, DF-028-E016, DF-028-E017 | DF-028-F005, DF-028-F006, DF-028-F008, DF-028-F010 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Category and product changes are ownership-checked, and category deletion is concurrency-safe. Authorization gaps: the provider administration and document-type endpoints have no role check, and guest tokens count as authenticated. Product attribute writes have no ownership check. The server trusts client-sent review fields. Product creation spans several calls and publishes before photos and attributes are saved. Transport defaults to HTTP (SYS-F001) and TLS validation is disabled (SYS-F002). The provider and product tables have no creating migration (SYS-F003). | DF-028-E006, DF-028-E008, DF-028-E018, DF-028-E019, DF-028-E020 | DF-028-F001, DF-028-F003, DF-028-F004, DF-028-F009, SYS-F001, SYS-F002, SYS-F003 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | The CMS has pages for pending, rejected and accepted providers, document types and the per-provider catalogue, so SYS-F004 does not apply to approval. Gaps: a reason cannot be recorded on rejection, and the reviewer is always stored as *System*, so decisions cannot be traced to a person. Category attribute templates have no CMS page (SYS-F004). | DF-028-E007, DF-028-E012, DF-028-E022 | DF-028-F010, SYS-F004, DF-028-R01 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Make the application review a controlled loop. Only administrators decide, a reason is required on rejection, the reviewer is recorded, documents are visible only to administrators and the owner, and the applicant sees the outcome with the reason and can resubmit. | DF-028-E007, DF-028-E008, DF-028-E010, DF-028-E011 | DF-028-R01 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Blocked at the access boundary. The entry needs a signed-in account, and build 19 has no guest entry. The environment is network-isolated with no backend. The session stopped at the sign-in screen (RTB-E014, access boundary only). No screenshot of this flow exists, and no step, screen or rule was observed. Every statement in this review is source-derived. |
| Entry point | Account profile, *Switch to vendor*, behind sign-in (RUNTIME.md, DF-028 row) |
| Evidence still needed | An approved non-production backend. A fictional applicant account and a CMS administrator account. At least one published shop document type and one category with an attribute template. Screenshots of UI-180 to UI-235 in English and Arabic. An approval and a rejection with a reason. A failed submission (F005). A failed photo upload after creation (F009). Deletion of a non-empty category (AC-3). |

## 8. Source traceability

One row per layer used by a step. Paths are in the source snapshots named in the links.

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| All | Figma | Unverified: Figma unavailable (D06); the node IDs in section 4 are kept | — | — | — | — |
| All | APK | Unverified: not reached at runtime; the entry is behind sign-in (RTB-E014, access boundary only) | — | — | — | — |
| DS-239 | Flutter | [`becomeVendorScreen` personal_widget.dart:69-95](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/widget/personal_widget.dart#L69-L95) | `becomeVendorScreen` | 69-95 | *Switch to vendor* routes to become-vendor, under-review or vendor home by store state | DF-028-E001 |
| DS-239 | Flutter | [`SetVendorViewEvent` account_bloc.dart:48-50](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/bloc/account_bloc.dart#L48-L50) | `SetVendorViewEvent` | 48-50 | The vendor view is stored before the store check | DF-028-E001 |
| DS-239 | Flutter | [`effectiveAccountView` account_landing_route.dart:12-26](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/account_landing_route.dart#L12-L26) | `effectiveAccountView` | 12-26 | The landing rule uses `isActive` only | DF-028-E001 |
| DS-239 | Flutter | [`underReviewScreen` app_router.dart:526-548](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L526-L548) | `underReviewScreen` | 526-548 | Routes for become vendor, the registration wizard and under review | DF-028-E001 |
| DS-239 | Flutter | [`completeProfileScreen` become_vendor_screen.dart:26-32](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/become_vendor/become_vendor_screen.dart#L26-L32) | `completeProfileScreen` | 26-32 | *Continue* opens the wizard | DF-028-E002 |
| DS-239 | Flutter | [`NeverScrollableScrollPhysics` complete_profile_screen.dart:94-107](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/complete_profile_screen.dart#L94-L107) | `NeverScrollableScrollPhysics` | 94-107 | Two wizard pages; swiping disabled | DF-028-E002 |
| DS-239 | Flutter | [`shopNameController` basic_information_view.dart:46-76](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/views/basic_information_view.dart#L46-L76) | `shopNameController` | 46-76 | Shop name and logo inputs on page 1 | DF-028-E002 |
| DS-239 | Flutter | [`enableNextButtonForBasicInfo` complete_profile_bloc.dart:611-657](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart#L611-L657) | `enableNextButtonForBasicInfo` | 611-657 | Required fields for each page; documents deliberately excluded from the button rule | DF-028-E002 |
| DS-240 | Flutter | [`DocumentPlaceholderWidget` physical_address_view.dart:106-129](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/views/physical_address_view.dart#L106-L129) | `DocumentPlaceholderWidget` | 106-129 | One upload slot per published document type | DF-028-E003 |
| DS-240 | Flutter | [`areVendorDocumentsComplete` vendor_registration_documents.dart:17-46](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_registration_documents.dart#L17-L46) | `areVendorDocumentsComplete` | 17-46 | Every published type is mandatory; an empty or missing list counts as complete | DF-028-E003 |
| DS-240 | Flutter | [`allowedExtensions` document_placeholder_widget.dart:211-250](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/document_placeholder_widget.dart#L211-L250) | `allowedExtensions` | 211-250 | Gallery image or PDF; no size check; English-only error text | DF-028-E003 |
| DS-240 | Flutter | [`uploadFile` vendor_document_repository_imp.dart:32-61](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/vendor/vendor_document_repository_imp.dart#L32-L61) | `uploadFile` | 32-61 | Upload to the generic file endpoint, folder `docs` | DF-028-E003 |
| DS-240 | API | [`loadDocument` alababee_api.dart:821-822](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L821-L822) | `loadDocument` | 821-822 | `GET v1/document-types?ownerType=PROVIDER` | DF-028-E003 |
| DS-240 | Backend | [`getDocumentTypes` DocumentTypeController.kt:25-43](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/doc/DocumentTypeController.kt#L25-L43) | `getDocumentTypes` | 25-43 | Lists the published document types | DF-028-E003 |
| DS-240 | Flutter | [`loadVendorDocument` complete_profile_bloc.dart:322-363](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart#L322-L363) | `loadVendorDocument` | 322-363 | A failed load keeps an empty list and leaves the document catalogue null | DF-028-E004 |
| DS-240 | Flutter | [`ShowLoadingState` complete_profile_state.dart:104-144](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_state.dart#L104-L144) | `ShowLoadingState` | 104-144 | Loading states carry no documents; the error state is emitted without them | DF-028-E004 |
| DS-240 | Flutter | [`no_documents_required` physical_address_view.dart:68-94](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/views/physical_address_view.dart#L68-L94) | `no_documents_required` | 68-94 | An empty list shows *No documents required* | DF-028-E004 |
| DS-240 | Flutter | [`no_documents_required` en.json:1784](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1784) | `no_documents_required` | 1784 | English copy *No documents required* | DF-028-E004 |
| DS-240 | Backend | [`documentTypeService` DocumentTypeController.kt:56-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/doc/DocumentTypeController.kt#L56-L91) | `documentTypeService` | 56-91 | Creating, changing and deleting document types has no role check | DF-028-E008 |
| DS-240 | Backend | [`uploadFiles` FileUploadController.kt:27-66](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/FileUploadController.kt#L27-L66) | `uploadFiles` | 27-66 | Generic upload for any authenticated caller; video refused for non-administrators | DF-028-E010 |
| DS-240 | Backend | [`allowedExtensions` ImageStorageService.kt:57](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L57) | `allowedExtensions` | 57 | Default extension list (images, PDF, office files) | DF-028-E010 |
| DS-240 | Backend | [`persistFile` ImageStorageService.kt:258-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L258-L288) | `persistFile` | 258-288 | Random name under the folder; the returned URL points into the uploads path | DF-028-E010 |
| DS-240 | Backend | [`validateImage` ImageStorageService.kt:324-346](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L324-L346) | `validateImage` | 324-346 | Size and extension checks only; content-type check commented out | DF-028-E010 |
| DS-240 | Backend | [`addResourceHandler` WebMvcConfig.kt:15-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/WebMvcConfig.kt#L15-L26) | `addResourceHandler` | 15-26 | `/uploads/**` serves the storage folder | DF-028-E010 |
| DS-240 | Backend | [`anyRequest` SecurityConfig.kt:201-231](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L201-L231) | `anyRequest` | 201-231 | `/uploads/**` and the guest endpoint are public; only `/api/v1/admin/**` and `/api/admin/**` need ADMIN; everything else needs any authentication | DF-028-E008, DF-028-E010 |
| DS-240 | CMS | [`DocumentTypesPage` page.tsx:31](../../local/source/3lababee-cms-portal-only/src/app/dashboard/shop/providers/document-types/page.tsx#L31) | `DocumentTypesPage` | 31 | The CMS page that maintains shop document types | DF-028-E012 |
| DS-241 | Flutter | [`areAllShopDocumentsUploaded` complete_profile_bloc.dart:365-387](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart#L365-L387) | `areAllShopDocumentsUploaded` | 365-387 | Submission refused before any upload when a document is missing; the comment states the intent | DF-028-E003 |
| DS-241 | Flutter | [`CreateVendorAccountBody` complete_profile_bloc.dart:455-501](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart#L455-L501) | `CreateVendorAccountBody` | 455-501 | The client sends review status `UNDER_REVIEW`, the user ID, null commission and null rating | DF-028-E005 |
| DS-241 | Flutter | [`completeProviderProfileUseCase` complete_profile_bloc.dart:504-547](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart#L504-L547) | `completeProviderProfileUseCase` | 504-547 | On success opens under review; on error emits the error state without documents | DF-028-E004, DF-028-E005 |
| DS-241 | Flutter | [`CompleteProfileSuccessState` complete_profile_screen.dart:68-81](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/complete_profile_screen.dart#L68-L81) | `CompleteProfileSuccessState` | 68-81 | Success snackbar, then the stack is replaced with the under-review screen | DF-028-E005 |
| DS-241 | API | [`completeProviderProfile` alababee_api.dart:832-833](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L832-L833) | `completeProviderProfile` | 832-833 | `POST v1/providers` | DF-028-E005 |
| DS-241 | Backend | [`createProvider` ProviderController.kt:53-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L53-L80) | `createProvider` | 53-80 | The caller comes from the token | DF-028-E006 |
| DS-241 | Backend | [`isVendorOnboarding` ProviderService.kt:115-117](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L115-L117) | `isVendorOnboarding` | 115-117 | The document rule applies only when the body's user ID equals the caller | DF-028-E006 |
| DS-241 | Backend | [`reviewStatus` ProviderService.kt:147-175](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L147-L175) | `reviewStatus` | 147-175 | Store saved inactive; review status, rating, commission and owner taken from the body | DF-028-E006 |
| DS-241 | Backend | [`requireOnboardingDocuments` ProviderService.kt:205-215](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L205-L215) | `requireOnboardingDocuments` | 205-215 | Server-side refusal of missing published documents | DF-028-E006 |
| DS-241 | Backend | [`reviewStatus` ProviderCrudDto.kt:56-68](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/dto/ProviderCrudDto.kt#L56-L68) | `reviewStatus` | 56-68 | The request accepts commission, active flag, review status, rating and user ID | DF-028-E006 |
| DS-241 | Backend | [`notifyProviderRegistered` AppPushNotificationService.kt:238-269](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L238-L269) | `notifyProviderRegistered` | 238-269 | Push to the owner and to the ADMIN role on registration | DF-028-E007 |
| DS-241 | Backend | [`approveProvider` ProviderController.kt:83-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L83-L110) | `approveProvider` | 83-110 | Approve or reject with no role check; reviewer recorded as *System* | DF-028-E007, DF-028-E008 |
| DS-241 | Backend | [`approveProvider` ProviderService.kt:217-278](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L217-L278) | `approveProvider` | 217-278 | Sets status, active flag, review time and notes; sends a push and an e-mail | DF-028-E007 |
| DS-241 | Backend | [`notifyProviderReviewed` AppPushNotificationService.kt:271-300](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/notifications/AppPushNotificationService.kt#L271-L300) | `notifyProviderReviewed` | 271-300 | Decision push to the owner | DF-028-E007 |
| DS-241 | Backend | [`dispatchReviewDecision` ProviderReviewEmailDispatcher.kt:51-79](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderReviewEmailDispatcher.kt#L51-L79) | `dispatchReviewDecision` | 51-79 | Decision e-mail after commit, with the rejection reason when present | DF-028-E007 |
| DS-241 | Backend | [`getPendingApprovalProviders` ProviderController.kt:269-287](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L269-L287) | `getPendingApprovalProviders` | 269-287 | Pending list with no role check | DF-028-E008 |
| DS-241 | Backend | [`getProviderById` ProviderController.kt:239-267](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L239-L267) | `getProviderById` | 239-267 | Provider detail with no role or ownership check | DF-028-E008 |
| DS-241 | Backend | [`toggleProviderStatus` ProviderController.kt:424-453](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L424-L453) | `toggleProviderStatus` | 424-453 | Store activation toggle with no role check | DF-028-E008 |
| DS-241 | Backend | [`deleteProvider` ProviderController.kt:184-236](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L184-L236) | `deleteProvider` | 184-236 | Store deletion with no role check | DF-028-E008 |
| DS-241 | Backend | [`updateProviderRating` ProviderController.kt:456-497](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L456-L497) | `updateProviderRating` | 456-497 | Rating change with no role check | DF-028-E008 |
| DS-241 | Backend | [`isGuest` JwtAuthenticationFilter.kt:56-74](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/JwtAuthenticationFilter.kt#L56-L74) | `isGuest` | 56-74 | A guest token counts as an active session and is authenticated | DF-028-E008 |
| DS-241 | Backend | [`guestLogin` AuthServices.kt:832-858](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L832-L858) | `guestLogin` | 832-858 | Guest tokens are issued without credentials (rate-limited, 30 minutes) | DF-028-E008 |
| DS-241 | Backend | [`getPendingApprovalProviders` ProviderService.kt:945-1006](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L945-L1006) | `getPendingApprovalProviders` | 945-1006 | The pending list carries applicants' contact e-mail and phone | DF-028-E009 |
| DS-241 | Backend | [`loadDocumentPaths` ProviderService.kt:1010-1060](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L1010-L1060) | `loadDocumentPaths` | 1010-1060 | The detail carries document links, contact details and tax number | DF-028-E009 |
| DS-241 | Backend | [`documentPaths` ProviderCrudDto.kt:280-283](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/dto/ProviderCrudDto.kt#L280-L283) | `documentPaths` | 280-283 | Document links in the detail response | DF-028-E009 |
| DS-241 | Backend | [`contactPhone` ProviderCrudDto.kt:438-455](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/domain/provider/dto/ProviderCrudDto.kt#L438-L455) | `contactPhone` | 438-455 | Contact fields in the list response | DF-028-E009 |
| DS-241 | DB | [`providers` V106__provider_review_audit.sql:6-9](../../local/source/3lababee-new/src/main/resources/db/migration/V106__provider_review_audit.sql#L6-L9) | `providers` | 6-9 | Review time, reviewer and notes columns on providers | DF-028-E007 |
| DS-241 | DB | Unverified: no migration creates the providers or products tables (SYS-F003) | — | — | — | — |
| DS-241 | Flutter | [`_refreshProfileFromServer` under_review_screen.dart:74-123](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/under_review/under_review_screen.dart#L74-L123) | `_refreshProfileFromServer` | 74-123 | Refresh: approved opens vendor home; rejected shows the reason | DF-028-E011 |
| DS-241 | Flutter | [`_subtitle` under_review_screen.dart:154-160](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/under_review/under_review_screen.dart#L154-L160) | `_subtitle` | 154-160 | Pending and rejected title and subtitle | DF-028-E011 |
| DS-241 | Flutter | [`provider_review_step_notify` under_review_screen.dart:227-245](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/under_review/under_review_screen.dart#L227-L245) | `provider_review_step_notify` | 227-245 | Status tiles | DF-028-E011 |
| DS-241 | Flutter | [`_editStoreDetails` under_review_screen.dart:264-287](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/under_review/under_review_screen.dart#L264-L287) | `_editStoreDetails` | 264-287 | Rejected: *Edit store details* and *Back to home*; pending: *Back to home* | DF-028-E011 |
| DS-241 | Flutter | [`provider_review_subtitle` en.json:2135-2144](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2135-L2144) | `provider_review_subtitle` | 2135-2144 | Pending copy, including the DR-200 text | DF-028-E011 |
| DS-241 | Flutter | [`provider_review_rejected_no_reason` en.json:3224-3229](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3224-L3229) | `provider_review_rejected_no_reason` | 3224-3229 | Rejected copy, including *No reason was recorded for this decision.* | DF-028-E011 |
| DS-241 | CMS | [`mutateAsync` page.tsx:52-65](../../local/source/3lababee-cms-portal-only/src/app/dashboard/shop/providers/pending/page.tsx#L52-L65) | `mutateAsync` | 52-65 | Pending page approves or rejects with `notes: ''` | DF-028-E012 |
| DS-241 | CMS | [`mutateAsync` page.tsx:58-66](../../local/source/3lababee-cms-portal-only/src/app/dashboard/shop/providers/rejected/page.tsx#L58-L66) | `mutateAsync` | 58-66 | Rejected page re-approves with `notes: ''` | DF-028-E012 |
| DS-241 | CMS | [`approveProvider` shop-admin.service.ts:377-385](../../local/source/3lababee-cms-portal-only/src/infrastructure/services/shop-admin.service.ts#L377-L385) | `approveProvider` | 377-385 | `PATCH /api/v1/providers/{id}/approve` with the CMS's authorization header | DF-028-E012 |
| DS-241 | CMS | Provider detail page `src/app/dashboard/shop/providers/[providerId]/page.tsx`, lines 77-82 and 262-322. No link: the folder name contains brackets. | — | 77-82, 262-322 | *Registration documents* with *Open document* as a direct link | DF-028-E012 |
| DS-242 | Flutter | [`product_category_required_first` vendor_shop_screen.dart:342-372](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_shop/vendor_shop_screen.dart#L342-L372) | `product_category_required_first` | 342-372 | The *+* menu; *Add product* needs a category | DF-028-E013 |
| DS-242 | Flutter | [`createProductScreen` app_router.dart:624-637](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L624-L637) | `createProductScreen` | 624-637 | Create product route | DF-028-E013 |
| — | Flutter | [`ShopProductItem` vendor_shop_screen.dart:462-505](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_shop/vendor_shop_screen.dart#L462-L505) | `ShopProductItem` | 462-505 | Product grid (UI-231): edit, duplicate, QR, delete; no hide or publish | DF-028-E013 |
| DS-243 | Flutter | [`ProductFormSection` create_product_screen.dart:157-191](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/create_product_screen.dart#L157-L191) | `ProductFormSection` | 157-191 | One form with three sections and one *Create* button | DF-028-E013 |
| DS-243 | Flutter | [`firstIncompleteSection` create_product_screen.dart:65-89](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/create_product_screen.dart#L65-L89) | `firstIncompleteSection` | 65-89 | *Create* scrolls to the first incomplete section | DF-028-E013 |
| DS-243 | Flutter | [`_attributesReadyAndValid` create_product_bloc.dart:473-491](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L473-L491) | `_attributesReadyAndValid` | 473-491 | Required information fields; a template load error does not block | DF-028-E014 |
| DS-243 | Flutter | [`loadCategoryAttributeTemplateUseCase` create_product_bloc.dart:511-533](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L511-L533) | `loadCategoryAttributeTemplateUseCase` | 511-533 | Loads the template of the selected category | DF-028-E014 |
| DS-243 | Flutter | [`ProductAttributeFieldsSection` product_info_view.dart:217-240](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/views/product_info_view.dart#L217-L240) | `ProductAttributeFieldsSection` | 217-240 | Dynamic category fields with retry | DF-028-E014 |
| DS-243 | API | [`loadCategoryAttributeTemplate` alababee_api.dart:249-250](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L249-L250) | `loadCategoryAttributeTemplate` | 249-250 | `GET v1/product-categories/{categoryId}/attribute-template` | DF-028-E014 |
| DS-243 | Backend | [`getAttributeTemplate` ProductAttributeTemplateController.kt:26-31](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/attributes/api/ProductAttributeTemplateController.kt#L26-L31) | `getAttributeTemplate` | 26-31 | Template read endpoint | DF-028-E014 |
| DS-243 | Flutter | [`_buildEmptyState` product_variants_view.dart:171-240](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/views/product_variants_view.dart#L171-L240) | `_buildEmptyState` | 171-240 | Variants empty state | DF-028-E015 |
| DS-243 | Flutter | [`_validateStep3` create_product_bloc.dart:538-549](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L538-L549) | `_validateStep3` | 538-549 | At least one valid variant and at least one photo are required | DF-028-E015 |
| DS-244 | Flutter | [`VendorAdminVideoNotice` product_images_view.dart:27-56](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/views/product_images_view.dart#L27-L56) | `VendorAdminVideoNotice` | 27-56 | Media section: photos, colour photos, video notice | DF-028-E016 |
| DS-244 | Flutter | [`supported_formats` product_images_upload_section.dart:38-67](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/product_images_upload_section.dart#L38-L67) | `supported_formats` | 38-67 | Title, subtitle and formats line only | DF-028-E016 |
| DS-244 | Flutter | [`supported_formats` en.json:2038](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2038) | `supported_formats` | 2038 | *Supported formats: JPEG, PNG, WebP • Max size: 5MB* | DF-028-E016 |
| DS-244 | Flutter | [`REGULAR` vendor_product_image_upload.dart:52-60](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_product_image_upload.dart#L52-L60) | `REGULAR` | 52-60 | Vendor uploads use image type `REGULAR` only | DF-028-E016 |
| DS-244 | Flutter | [`ROTATION360` vendor_product_image_upload.dart:12-22](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_product_image_upload.dart#L12-L22) | `ROTATION360` | 12-22 | Rotation, 360 and AR media are filtered out of vendor uploads | DF-028-E017 |
| DS-244 | Flutter | [`CreateProductBody` create_product_bloc.dart:840-855](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L840-L855) | `CreateProductBody` | 840-855 | Product created with `is360Enabled` false and the cached provider ID | DF-028-E017 |
| DS-244 | Backend | [`ROTATION_360` ProductImageService.kt:279-305](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductImageService.kt#L279-L305) | `ROTATION_360` | 279-305 | Immersive video is administrator-only; rotation media is accepted from vendors | DF-028-E017 |
| DS-244 | Flutter | [`VendorAdminVideoNotice` vendor_admin_video_notice.dart:14-21](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart#L14-L21) | `VendorAdminVideoNotice` | 14-21 | The code states that administrators create videos and vendors cannot upload | DF-028-E017 |
| DS-244 | Flutter | [`cms_hint` vendor_admin_video_notice.dart:115-120](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart#L115-L120) | `cms_hint` | 115-120 | The notice displays the video hint | DF-028-E017 |
| DS-244 | Flutter | [`cms_hint` en.json:2116](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2116) | `cms_hint` | 2116 | *Upload a short promo clip for your product.* | DF-028-E017 |
| DS-244 | Flutter | [`subtitle` en.json:493](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L493) | `subtitle` | 493 | Create product subtitle promises an optional promo video | DF-028-E017 |
| DS-365 | Flutter | Searched: product photo guidance. Terms covered blur, clean or plain background, dark, lighting and photo guidance or tips, in en.json and the Arabic equivalents in ar.json. Dart sources (`lib/`) and the vendor flow were searched for guidance identifiers, and the backend and CMS for the same terms. The only matches concern receipts, payment proofs and avatars. | — | — | No guidance exists | DF-028-E016 |
| DS-245 | Flutter | [`createProductUseCase` create_product_bloc.dart:857-885](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L857-L885) | `createProductUseCase` | 857-885 | Creates the product first and keeps its ID for a retry | DF-028-E018 |
| DS-245 | Flutter | [`uploadGalleryImages` create_product_bloc.dart:886-930](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L886-L930) | `uploadGalleryImages` | 886-930 | Then uploads the photos; on failure shows an error and stops | DF-028-E018 |
| DS-245 | Flutter | [`updateProductAttributesUseCase` create_product_bloc.dart:932-958](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L932-L958) | `updateProductAttributesUseCase` | 932-958 | Then saves the attribute values | DF-028-E019 |
| DS-245 | Flutter | [`CreateProductSuccessState` create_product_screen.dart:118-121](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/create_product_screen.dart#L118-L121) | `CreateProductSuccessState` | 118-121 | Success snackbar and return to My Shop | DF-028-E018 |
| DS-245 | API | [`createProduct` alababee_api.dart:861-862](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L861-L862) | `createProduct` | 861-862 | `POST v1/products` | DF-028-E018 |
| DS-245 | API | [`upload360Images` alababee_api.dart:871-873](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L871-L873) | `upload360Images` | 871-873 | `POST v1/products/images/upload/{productId}` | DF-028-E018 |
| DS-245 | API | [`updateProductAttributes` alababee_api.dart:259-260](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L259-L260) | `updateProductAttributes` | 259-260 | `PUT v1/products/{productId}/attributes` | DF-028-E019 |
| DS-245 | Backend | [`requireProvider` ProductController.kt:342-357](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/product/ProductController.kt#L342-L357) | `requireProvider` | 342-357 | Product creation checks the store | DF-028-E018 |
| DS-245 | Backend | [`ownsStore` ProductMutationAuthorizer.kt:22-43](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductMutationAuthorizer.kt#L22-L43) | `ownsStore` | 22-43 | Administrator or store owner for product, variant and image changes | DF-028-E018 |
| DS-245 | Backend | [`ownsStore` ProviderOwnershipOperations.kt:96-97](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderOwnershipOperations.kt#L96-L97) | `ownsStore` | 96-97 | Ownership is the store's user ID; no approval or active condition | DF-028-E018 |
| DS-245 | Backend | [`createProduct` ProductService.kt:691-745](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductService.kt#L691-L745) | `createProduct` | 691-745 | Store and category checks, pricing, SKU check; product saved active | DF-028-E018 |
| DS-245 | Backend | [`applyPricingPolicy` ProductService.kt:865-873](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductService.kt#L865-L873) | `applyPricingPolicy` | 865-873 | Delivery fee and sales tax saved on the store | DF-028-E018 |
| DS-245 | Backend | [`requireProduct` ProductImageUploadController.kt:136-150](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/product/ProductImageUploadController.kt#L136-L150) | `requireProduct` | 136-150 | Image upload validates, then checks product ownership | DF-028-E018 |
| DS-245 | Backend | [`validateMultipartFileForMetadata` ProductImageUploadController.kt:293-314](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/product/ProductImageUploadController.kt#L293-L314) | `validateMultipartFileForMetadata` | 293-314 | Content type or extension check for images | DF-028-E018 |
| DS-245 | Backend | [`replaceProductAttributes` ProductAttributeValueController.kt:33-41](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/attributes/api/ProductAttributeValueController.kt#L33-L41) | `replaceProductAttributes` | 33-41 | Attribute write with no ownership check | DF-028-E019 |
| DS-245 | Backend | [`deleteByProductId` ProductAttributeValueService.kt:59-84](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/attributes/service/ProductAttributeValueService.kt#L59-L84) | `deleteByProductId` | 59-84 | Validates against the template, then replaces every value | DF-028-E019 |
| DS-246 | Flutter | [`manageCategoriesScreen` app_router.dart:572-581](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L572-L581) | `manageCategoriesScreen` | 572-581 | Manage categories route | DF-028-E020 |
| DS-246 | Flutter | [`editCategoryScreen` manage_categories_screen.dart:102-125](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/manage_categories/manage_categories_screen.dart#L102-L125) | `editCategoryScreen` | 102-125 | *Edit* opens Edit category; *Delete* opens the dialog | DF-028-E020 |
| DS-246 | Flutter | [`ShowDeleteCategoryDialogEvent` category_item.dart:147-169](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/manage_categories/widget/category_item.dart#L147-L169) | `ShowDeleteCategoryDialogEvent` | 147-169 | Row menu with *Edit* and *Delete* | DF-028-E020 |
| DS-246 | API | [`loadCategories` alababee_api.dart:181-182](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L181-L182) | `loadCategories` | 181-182 | `GET v1/providers/{providerId}/categories?activeOnly=true` | DF-028-E020 |
| DS-246 | API | [`updateCategory` alababee_api.dart:854-855](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L854-L855) | `updateCategory` | 854-855 | Category update call | DF-028-E020 |
| DS-246 | Backend | [`updateCategory` CategoryController.kt:161-176](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/category/controller/CategoryController.kt#L161-L176) | `updateCategory` | 161-176 | Update checks the store | DF-028-E020 |
| DS-246 | Backend | [`requireProvider` CategoryMutationAuthorizer.kt:21-24](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/category/service/CategoryMutationAuthorizer.kt#L21-L24) | `requireProvider` | 21-24 | Administrator or store owner | DF-028-E020 |
| DS-247 | Flutter | [`deleteCategoryBlockedReason` delete_category_dialog.dart:12-29](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/manage_categories/widget/delete_category_dialog.dart#L12-L29) | `deleteCategoryBlockedReason` | 12-29 | Blocked when products or subcategories exist | DF-028-E020 |
| DS-247 | Flutter | [`cannotDelete` delete_category_dialog.dart:192-200](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/manage_categories/widget/delete_category_dialog.dart#L192-L200) | `cannotDelete` | 192-200 | *Delete* disabled when blocked | DF-028-E020 |
| DS-247 | Flutter | [`EditCategoryScreen` edit_category_screen.dart:20](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/edit_category/edit_category_screen.dart#L20) | `EditCategoryScreen` | 20 | Edit category; a search of the file found no delete action | DF-028-E020 |
| DS-247 | API | [`deleteCategory` alababee_api.dart:848-849](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L848-L849) | `deleteCategory` | 848-849 | Category delete call | DF-028-E020 |
| DS-247 | Backend | [`deleteCategory` CategoryController.kt:192-199](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/category/controller/CategoryController.kt#L192-L199) | `deleteCategory` | 192-199 | Delete checks the store | DF-028-E020 |
| DS-247 | Backend | [`findByIdForUpdate` CategoryService.kt:190-247](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/category/service/CategoryService.kt#L190-L247) | `findByIdForUpdate` | 190-247 | Row lock; refusal with products, subcategories, templates or archived products; concurrent product caught | DF-028-E020 |
| — | Flutter | [`ProfileHeader` vendor_settings_screen.dart:54-70](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_settings/vendor_settings_screen.dart#L54-L70) | `ProfileHeader` | 54-70 | Vendor settings (UI-235): profile header that opens the store-profile editor; DR-207 candidate | DF-028-E021 |
| — | Backend | [`PreAuthorize` ProductAttributeAdminController.kt:18-21](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/attributes/api/ProductAttributeAdminController.kt#L18-L21) | `PreAuthorize` | 18-21 | Attribute template maintenance is an ADMIN API (DR-208) | DF-028-E022 |
| — | CMS | Searched: no page manages category attribute templates. The CMS `src` tree (`*.ts`, `*.tsx`) was searched for attribute, product-attributes, productAttributes, AttributeDefinition, attribute-template and attribute-definitions. Only variant helpers and 360 viewer or upload components match. | — | — | DR-208 operator gap (SYS-F004) | DF-028-E022 |
| All | External | Push notifications and e-mail on registration and decision. Not observed; delivery not verified. | — | — | — | DF-028-E007 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Document types fail to load | DS-240 | Network or server error | Source-derived | Implemented (declared in the code): the section says which document is outstanding | The section shows *No documents required*. The client allows submission, and the server then refuses for missing documents when the caller registers their own store. | Verified | DF-028-E003, DF-028-E004, DF-028-E006 | DF-028-F005 |
| NS-2 Submission refused by the server | DS-241 | Validation | Source-derived | The form keeps the documents and lets the applicant correct and retry | An error snackbar appears. The documents section empties, and the button stays disabled until a field changes. | Verified | DF-028-E004 | DF-028-F005 |
| NS-3 Submission without a required document | DS-240 | Validation | Source-derived | Refused, naming the missing documents | Refused by the client before any upload, and by the server with `VendorDocumentsMissingException` | Partially Collected | DF-028-E003, DF-028-E006 | — |
| NS-4 Document of an unsupported type or size | DS-240 | Validation | Source-derived | Refused before upload, with a reason | The picker allows images and PDF only, and the client has no size check. The server refuses by extension and size at submission (configured limit not read), after which NS-2 applies. | Partially Collected | DF-028-E003, DF-028-E010 | — |
| NS-5 Duplicate shop name | DS-241 | Conflict | Source-derived | A clear message | The server refuses with a duplicate-name error, and the app shows the server's message | Partially Collected | DF-028-E006 | — |
| NS-6 The client sends `APPROVED`, a rating, a commission or another user's ID | DS-241 | Permission | Source-derived | Proposed: the server sets the review state and owner itself | The server stores review status, rating and commission from the body. Another user's ID skips the document rule. | Verified | DF-028-E006 | DF-028-F003 |
| NS-7 A non-administrator approves, rejects, toggles, rates, deletes or lists pending stores | DS-241 | Permission | Source-derived | Proposed: only an administrator | Accepted for any authenticated caller, including a guest token | Verified | DF-028-E008 | DF-028-F001 |
| NS-8 Unauthenticated download of a registration document | DS-240 | Privacy | Source-derived | Proposed: only administrators and the owner | `/uploads/**` is public. The file name is random, but the link appears in responses that any caller can read. | Verified | DF-028-E009, DF-028-E010 | DF-028-F002 |
| NS-9 Rejection without a reason | DS-241 | Communication | Source-derived | The applicant learns why | The CMS always sends an empty reason. The app shows *No reason was recorded for this decision.*, and the e-mail carries no reason. | Verified | DF-028-E007, DF-028-E011, DF-028-E012 | DF-028-F010 |
| NS-10 Another vendor edits or deletes my categories, products, variants or images | DS-245, DS-247 | Permission | Source-derived | Refused | Refused: every such change requires an administrator or the store owner | Partially Collected | DF-028-E018, DF-028-E020 | — |
| NS-11 Another party overwrites my product's attribute values | DS-245 | Permission | Source-derived | Refused | Accepted for any authenticated caller, including a guest token | Verified | DF-028-E019 | DF-028-F004 |
| NS-12 Photo upload or attribute save fails after the product is created | DS-245 | Partial failure | Source-derived | Proposed: the product is not visible to customers until complete | The product exists and is active. A retry reuses its ID. Whether customers see it is unverified. | Verified | DF-028-E018 | DF-028-F009 |
| NS-13 A category gains a product while deletion is in progress | DS-247 | Concurrency | Source-derived | Deletion refused | The row lock and the constraint catch it, and deletion is refused with a message | Partially Collected | DF-028-E020 | — |
| NS-14 Deleting a category with subcategories, attribute templates or archived products | DS-247 | Validation | Source-derived | Refused with a reason | The client blocks products and subcategories. The server refuses all four cases with a reason code. | Partially Collected | DF-028-E020 | — |
| NS-15 *Add product* with no category | DS-242 | Validation | Source-derived | The vendor is told to create a category | A snackbar appears and My Shop stays open | Partially Collected | DF-028-E013 | — |
| NS-16 Offline or timeout during submission or creation | DS-241, DS-245 | Offline | Unverified | A clear message and a retry | Only the generic error path was traced; not observed | Not Collected | — | — |
| NS-17 Category template fails to load | DS-243 | Network | Source-derived | The vendor can retry | A retry control appears; creation is not blocked | Partially Collected | DF-028-E014 | — |
| NS-18 Files uploaded before a refused registration | DS-241 | Data | Source-derived | Proposed: no orphaned personal files | The logo and documents are uploaded before the registration call. After a refusal they remain in the uploads folder; no clean-up was traced. | Partially Collected | DF-028-E005, DF-028-E010 | — |
| NS-19 A pending applicant calls the catalogue endpoints directly | DS-242 | Permission | Source-derived | Undecided (Q-011) | The ownership check has no approval condition. The app shows the catalogue only after approval. | Partially Collected | DF-028-E001, DF-028-E018 | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-028-E001 | Source citation | Flutter | mobile: `lib/presentation/screens/account/widget/personal_widget.dart:69-95`; `lib/presentation/screens/account/bloc/account_bloc.dart:48-50`; `lib/utils/account_landing_route.dart:12-26`; `lib/application/app_router.dart:526-548` | 2026-12-23 | Yes | DS-239, UI-180, NS-19 |
| DF-028-E002 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/become_vendor/become_vendor_screen.dart:26-32`; `lib/presentation/screens/vendor_flow/complete_profile/complete_profile_screen.dart:94-107, 322-340`; `lib/presentation/screens/vendor_flow/complete_profile/views/basic_information_view.dart:46-76, 230-249`; `lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart:611-657` | 2026-12-23 | Yes | DS-239, DS-240, UI-180, UI-209 |
| DF-028-E003 | Source citation | Flutter, API, Backend | mobile: `lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart:322-387`; `lib/presentation/screens/vendor_flow/complete_profile/views/physical_address_view.dart:106-129`; `lib/utils/vendor_registration_documents.dart:17-46`; `lib/data/repository/vendor/vendor_document_repository_imp.dart:32-61`; `lib/presentation/widgets/document_placeholder_widget.dart:211-250`; `lib/data/api_services/alababee_api.dart:821-822`. backend: `main/shops/controller/doc/DocumentTypeController.kt:25-43` | 2026-12-23 | Yes | DS-240, UI-253, DF-028-F002, DF-028-F005 |
| DF-028-E004 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_state.dart:104-144`; `lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart:322-363, 504-547`; `lib/presentation/screens/vendor_flow/complete_profile/views/physical_address_view.dart:68-94`; `assets/translations/en.json:1784` | 2026-12-23 | Yes | DS-240, DS-241, UI-253, DF-028-F005 |
| DF-028-E005 | Source citation | Flutter, API | mobile: `lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart:396-501`; `lib/presentation/screens/vendor_flow/complete_profile/complete_profile_screen.dart:68-81`; `lib/data/api_services/alababee_api.dart:832-833` | 2026-12-23 | Yes | DS-241, UI-253, AC-1, DF-028-F003 |
| DF-028-E006 | Source citation | Backend | backend: `main/shops/controller/provider/ProviderController.kt:53-80`; `main/shops/services/provider/ProviderService.kt:100-194, 205-215`; `main/shops/domain/provider/dto/ProviderCrudDto.kt:56-74` | 2026-12-23 | Yes | DS-241, DR-200, DF-028-F003 |
| DF-028-E007 | Source citation | Backend, DB, External | backend: `main/shops/controller/provider/ProviderController.kt:83-110`; `main/shops/services/provider/ProviderService.kt:217-278`; `main/notifications/AppPushNotificationService.kt:238-300`; `main/shops/services/provider/ProviderReviewEmailDispatcher.kt:51-79`. resources: `db/migration/V106__provider_review_audit.sql:6-9` | 2026-12-23 | Yes | DS-241, UI-181, DR-200, DF-028-F010 |
| DF-028-E008 | Source citation and recorded search | Backend | backend: `main/config/SecurityConfig.kt:201-231`; `main/config/JwtAuthenticationFilter.kt:56-74`; `main/auth/service/AuthServices.kt:832-858`; `main/shops/controller/provider/ProviderController.kt:83-110, 184-287, 424-497`; `main/shops/controller/doc/DocumentTypeController.kt:56-91`. Search for `PreAuthorize`, `Secured` and `RolesAllowed` in `main/shops`, `main/category` and `FileUploadController.kt`: found only in the stock-management, attribute-admin and catalogue-statistics controllers. | 2026-12-23 | Yes: no credential value reproduced | DS-240, DS-241, DF-028-F001 |
| DF-028-E009 | Source citation | Backend | backend: `main/shops/services/provider/ProviderService.kt:945-1060`; `main/shops/domain/provider/dto/ProviderCrudDto.kt:280-283, 438-455` | 2026-12-23 | Yes | DS-241, DF-028-F001, DF-028-F002 |
| DF-028-E010 | Source citation | Backend | backend: `FileUploadController.kt:27-88`; `main/shops/services/product/ImageStorageService.kt:57, 258-288, 324-346`; `main/config/WebMvcConfig.kt:15-26`; `main/config/SecurityConfig.kt:201-225`. Configured values not read. | 2026-12-23 | Yes: no host or address reproduced | DS-240, UI-253, DF-028-F002 |
| DF-028-E011 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/under_review/under_review_screen.dart:74-123, 154-160, 189-287`; `assets/translations/en.json:2133-2144, 3224-3229`; `assets/translations/ar.json:2143-2144` | 2026-12-23 | Yes | DS-241, UI-181, DR-200, AC-1, DF-028-F010 |
| DF-028-E012 | Source citation | CMS | cms: `src/app/dashboard/shop/providers/pending/page.tsx:52-65`; `src/app/dashboard/shop/providers/rejected/page.tsx:58-66`; `src/app/dashboard/shop/providers/[providerId]/page.tsx:77-82, 262-322`; `src/app/dashboard/shop/providers/document-types/page.tsx:31`; `src/infrastructure/services/shop-admin.service.ts:377-385` | 2026-12-23 | Yes | DS-240, DS-241, UI-181, DR-200, DF-028-F002, DF-028-F010 |
| DF-028-E013 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_shop/vendor_shop_screen.dart:342-372, 462-505`; `lib/presentation/screens/vendor_flow/create_product/create_product_screen.dart:65-89, 157-191`; `lib/application/app_router.dart:624-637` | 2026-12-23 | Yes | DS-242, DS-243, UI-232, UI-244, UI-189, UI-231 |
| DF-028-E014 | Source citation | Flutter, API, Backend | mobile: `lib/presentation/screens/vendor_flow/create_product/views/product_info_view.dart:217-240`; `lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart:473-491, 511-533`; `lib/data/api_services/alababee_api.dart:249-250`. backend: `main/shops/attributes/api/ProductAttributeTemplateController.kt:26-31` | 2026-12-23 | Yes | DS-243, UI-244, DR-208 |
| DF-028-E015 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/create_product/views/product_variants_view.dart:171-240`; `lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart:538-549` | 2026-12-23 | Yes | DS-243, DS-244, UI-229 |
| DF-028-E016 | Source citation and recorded search | Flutter, Backend, CMS | mobile: `lib/presentation/screens/vendor_flow/create_product/views/product_images_view.dart:27-56`; `lib/presentation/screens/vendor_flow/widgets/product_images_upload_section.dart:12, 38-67`; `assets/translations/en.json:2038`; `lib/utils/vendor_product_image_upload.dart:52-60`. Photo-guidance search, completed: en.json (blur, clean or plain or white background, too dark, lighting, photo tip, photo or image guidance, good or clear photo); ar.json (Arabic terms for blur, background, dark and clear); `lib/**/*.dart` (blurry, cleanBackground, photoGuid, photo_guidance, ImageGuid, PhotoTips); the vendor flow (guid, tip, photo_, guidance); backend Kotlin, migrations and CMS `src` (blurry, clean background, photo guidance, photo tips, image guideline). The only matches concern receipts, payment proofs, order proofs and avatars. No guidance asset was found. | 2026-12-23 | Yes | DS-244, DS-365, UI-190, UI-230, DR-205, AC-2, DF-028-F006 |
| DF-028-E017 | Source citation and recorded search | Flutter, Backend | mobile: `lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart:840-855`; `lib/utils/vendor_product_image_upload.dart:12-22`; `lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart:14-21, 115-120`; `assets/translations/en.json:493, 2116`. backend: `main/shops/services/product/ProductImageService.kt:279-305`. Search of the vendor flow for rotation, 360 and is360: the create path has no rotation upload; the edit path only keeps an existing 360 flag. | 2026-12-23 | Yes | DS-244, UI-230, AC-2, DF-028-F007, DF-028-F008 |
| DF-028-E018 | Source citation | Flutter, API, Backend | mobile: `lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart:741-930`; `lib/presentation/screens/vendor_flow/create_product/create_product_screen.dart:118-121`; `lib/data/api_services/alababee_api.dart:861-873`. backend: `main/shops/controller/product/ProductController.kt:342-357`; `main/shops/services/product/ProductMutationAuthorizer.kt:22-43`; `main/shops/services/product/ProductService.kt:691-745, 865-873`; `main/shops/controller/product/ProductImageUploadController.kt:136-150, 293-314`; `main/shops/repo/provider/ProviderOwnershipOperations.kt:76-97` | 2026-12-23 | Yes | DS-245, UI-230, NS-10, NS-19, DF-028-F009 |
| DF-028-E019 | Source citation | Flutter, API, Backend | mobile: `lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart:932-958`; `lib/data/api_services/alababee_api.dart:259-260`. backend: `main/shops/attributes/api/ProductAttributeValueController.kt:33-41`; `main/shops/attributes/service/ProductAttributeValueService.kt:59-84` | 2026-12-23 | Yes | DS-245, DR-208, DF-028-F004 |
| DF-028-E020 | Source citation and recorded search | Flutter, API, Backend | mobile: `lib/presentation/screens/vendor_flow/manage_categories/manage_categories_screen.dart:102-125`; `lib/presentation/screens/vendor_flow/manage_categories/widget/category_item.dart:147-169`; `lib/presentation/screens/vendor_flow/manage_categories/widget/delete_category_dialog.dart:12-29, 192-200`; `lib/presentation/screens/vendor_flow/edit_category/edit_category_screen.dart:20` (no delete action found in the file); `lib/application/app_router.dart:572-581`; `lib/data/api_services/alababee_api.dart:181-182, 848-855`. backend: `main/category/controller/CategoryController.kt:133-199`; `main/category/service/CategoryMutationAuthorizer.kt:21-24`; `main/category/service/CategoryService.kt:190-247` | 2026-12-23 | Yes | DS-246, DS-247, UI-233, UI-227, UI-228, DR-201, AC-3 |
| DF-028-E021 | Source citation | Flutter | mobile: `lib/presentation/screens/vendor_flow/vendor_settings/vendor_settings_screen.dart:54-70` | 2026-12-23 | Yes | UI-235, DR-207 |
| DF-028-E022 | Source citation and recorded search | Backend, CMS | backend: `main/shops/attributes/api/ProductAttributeAdminController.kt:18-21`. cms: search of `src/**/*.ts` and `src/**/*.tsx` for attribute (case-insensitive), product-attributes, productAttributes, AttributeDefinition, attribute-template and attribute-definitions. Only variant helpers and 360 viewer or upload components match; no page manages category attribute templates. | 2026-12-23 | Yes | DR-208, SYS-F004 |

Session evidence RTB-E014 (session 1, the sign-in screen) is registered in [RUNTIME.md](../RUNTIME.md). It is cited here as the access boundary only, never as evidence of this flow.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-011 | DS-239 and UI-180 (eligibility and invitation: who may start registration). DS-240 and UI-253 (which documents, who verifies). DS-241, UI-181 and DR-200 (who approves, timing, how rejection is communicated). DF-028's context is shop registration and document review. DF-024 (verification and error handling) and DF-011 (captains) carry their own contexts. | DS-239, DS-240 and DS-241, UI-180, UI-253 (both steps), UI-181 and DR-200 stay *Notes only* until it is decided. It is the flow's blocking decision. | [Q-011](../QUESTIONS_AND_CONFLICTS.md#q-011) | Drafted |
| Q-016 | DS-243, UI-244 and DR-208 (category-specific fields and required flags; store-wide delivery fee and tax). DS-244, UI-230 and DR-205 (which photo requirements block; vendor rotation imagery). DS-245 and UI-231 (publication and hiding). DS-247 and DR-201 (deletion rules; a product added during deletion). The DF-004 and DF-005 service rules carry their own contexts. | DS-243, DS-244 and DS-245, UI-244 (both steps), UI-230 (all steps), UI-231 and DR-208 stay *Notes only*. DR-201, DR-205, DS-247, DS-365, UI-190 and UI-228 are approved, because their designed behaviour stands under any answer. | [Q-016](../QUESTIONS_AND_CONFLICTS.md#q-016) | Drafted |

## 12. Findings

### DF-028-F001 · Provider review and administration endpoints accept any signed-in or guest caller

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-028 · DS-240, DS-241 · UI-253, UI-181 · DR-200 |
| Affected actor | Vendor applicants and vendors, whose data and store state are exposed; administrators, whose decisions can be overridden |
| Preconditions | The caller holds any valid access token. A guest token is issued without credentials by a public endpoint. |
| Reproduction steps | Not reproducible at runtime: the isolated environment has no backend. Source-derived: a caller with a guest token calls the provider approval endpoint, the pending list or the provider detail. The request passes the rule *any authenticated request*, and the controller has no role check. |
| Expected behaviour | Proposed (security baseline): only an administrator can approve, reject, activate, rate or delete a store, read the pending list or maintain document types. A provider's detail, with contact data and document links, is visible only to administrators and the store's owner. Implemented (declared in the code): the security rule restricts `/api/v1/admin/**` to ADMIN, with the comment that it matches the CMS admin portal, and the attribute administration API uses an ADMIN method check. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `/api/v1/providers/{id}/approve`, `/toggle-status`, `/rating`, `DELETE /{id}`, `/pending-approval` and `GET /{id}` have no role or ownership check. The same holds for creating, changing and deleting document types ([`approveProvider` ProviderController.kt:83-110](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/provider/ProviderController.kt#L83-L110), [`documentTypeService` DocumentTypeController.kt:56-91](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/controller/doc/DocumentTypeController.kt#L56-L91)). Only `/api/v1/admin/**` needs ADMIN, and everything else needs any authentication ([`anyRequest` SecurityConfig.kt:201-231](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L201-L231)). Guest tokens are authenticated ([`isGuest` JwtAuthenticationFilter.kt:56-74](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/JwtAuthenticationFilter.kt#L56-L74)). The pending list returns applicants' contact e-mail and phone, and the detail returns document links and the tax number (DF-028-E009). The reviewer is always recorded as *System*. |
| Evidence IDs | DF-028-E008, DF-028-E009, DF-028-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The provider administration operations live under `/api/v1/providers` rather than the administrator path, and neither the controller nor the service checks the caller's role. The CMS uses these same endpoints. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Applicants' personal contact data and document links are readable by an unauthenticated party: a guest token needs no account (README 29.2, Critical (c)). Any party can approve, reject, deactivate, re-rate or delete a store. |
| Business impact | Applications can be approved without review, legitimate stores can be disabled or deleted, and the published document requirements can be removed. This is a privacy-law and trust exposure. |
| Operational impact | Decisions cannot be traced to a person because the reviewer is always *System*. Repairing a deleted or re-rated store needs engineering. |
| Recommendation type | Correct |
| Recommended correction | Require the ADMIN role on approval, toggle, rating, delete, pending list and document-type changes, through a method check or by moving them under the administrator path (and updating the CMS). Restrict provider detail to administrators and the owner. Record the authenticated reviewer. Exclude guest tokens from every non-public endpoint. |
| Alternatives | A gateway rule in front of the API. This is weaker, because the application stays unsafe if the rule is bypassed. |
| Acceptance criteria | Each listed endpoint returns 403 for a guest, a customer and a vendor, and succeeds for an administrator. The provider detail returns 403 to a vendor who does not own the store. The stored reviewer is the administrator's identity. |
| Retest requirements | Call each endpoint on the non-production backend with guest, customer, vendor, owner and administrator tokens. Approve and reject from the CMS. |
| Shared reference | [SYS-F012](../SHARED_FINDINGS.md#sys-f012--non-admin-endpoints-accept-any-authenticated-caller-including-anonymous-guests-and-unverified-accounts) is the root cause across the backend; this finding records the DF-028 instance and its impact and is not counted again |
| Status | Draft |

### DF-028-F002 · Shop registration documents are stored in the publicly served uploads folder

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-028 · DS-240 · UI-253 |
| Affected actor | Vendor applicants |
| Preconditions | An applicant has uploaded shop documents. The client recognizes codes for a trade licence, a tax certificate and an identity proof; the published set is CMS data and was not seen. |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: a request for the document URL needs no token. |
| Expected behaviour | Proposed (privacy baseline): registration documents are readable only by administrators and the store's owner, through an authorized download. Implemented (declared in the code): captain proof files are already denied (`/uploads/captain-proofs/**` is `denyAll`). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: documents are uploaded through the generic file endpoint into folder `docs` and saved under a random name in the storage folder. That folder is served at `/uploads/**`, which is public ([`persistFile` ImageStorageService.kt:258-288](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ImageStorageService.kt#L258-L288), [`addResourceHandler` WebMvcConfig.kt:15-26](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/WebMvcConfig.kt#L15-L26), [`anyRequest` SecurityConfig.kt:201-231](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L201-L231)). The CMS opens documents with a direct link (DF-028-E012). |
| Evidence IDs | DF-028-E003, DF-028-E010, DF-028-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | One public storage location serves both catalogue images and private documents. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Anyone who obtains a link can download an applicant's documents without signing in. Random names prevent guessing, but DF-028-F001 makes the links readable by any caller; that combined exposure is rated in DF-028-F001. Exposure cannot be reversed. |
| Business impact | Personal-data protection exposure for every applicant. |
| Operational impact | Existing files need moving, and the CMS document view needs an authorized download. |
| Recommendation type | Correct |
| Recommended correction | Store registration documents in a private location, not under `/uploads/**`. Serve them through an endpoint that checks administrator or owner. Change the CMS *Open document* to use it. Migrate the existing files. |
| Alternatives | Short-lived signed URLs issued to administrators. |
| Acceptance criteria | A document URL without a valid administrator or owner token returns 401 or 403, while catalogue images stay public. |
| Retest requirements | Upload a fictional document on the non-production backend. Request it anonymously, as another vendor, as the owner and as an administrator. |
| Shared reference | [SYS-F014](../SHARED_FINDINGS.md#sys-f014--uploaded-documents-and-payment-receipts-are-publicly-served-and-the-generic-upload-accepts-any-caller-and-directory) is the root cause across upload purposes; this finding records the DF-028 registration documents |
| Status | Draft |

### DF-028-F003 · Self-registration stores review status, rating and commission from the request body

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-028 · DS-241 · UI-181 · DR-200 |
| Affected actor | Vendor applicant; administrators |
| Preconditions | A signed-in user registers a store with a modified request |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: post a registration with review status `APPROVED`, or with another user's ID. |
| Expected behaviour | Designed: the applicant awaits review after submission (DR-200, workbook). Proposed: the server sets the review status to `UNDER_REVIEW` and the owner to the caller, and ignores client-sent rating and commission. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the store is saved with `reviewStatus = payload.reviewStatus`, plus rating, commission and owner from the body; only `isActive` is forced to false ([`reviewStatus` ProviderService.kt:147-175](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L147-L175)). A body naming another user skips the document rule ([`isVendorOnboarding` ProviderService.kt:115-117](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/provider/ProviderService.kt#L115-L117)). The pending list shows only `UNDER_REVIEW` stores, so an `APPROVED` store never reaches the review queue. The app then treats it as approved and opens the vendor home (DF-028-E001). |
| Evidence IDs | DF-028-E005, DF-028-E006 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The administrator create form and the self-registration share one request type, and the server copies administrative fields from it without checking the caller's role. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | An unreviewed store may set its own rating. Whether an inactive store's rating or products reach customers is unverified. |
| Business impact | The review step can be bypassed in the queue. `isActive` = false contains store listing. The commission is also taken from the body at creation, while the update path reserves it for administrators; no order or settlement calculation reads it in this snapshot (search for `commissionPercentage` across the backend: only provider persistence, sorting, filtering and responses), so the money effect is latent. If a release charges vendors by it, decision D02 raises this finding to at least High. |
| Operational impact | Administrators may not see such stores in the pending page. |
| Recommendation type | Correct |
| Recommended correction | For a non-administrator caller, force `UNDER_REVIEW`, owner = caller, rating = 0 and the default commission. Refuse a body that names another owner. |
| Alternatives | Separate request types for self-registration and for administrator creation. |
| Acceptance criteria | A self-registration that sends `APPROVED`, a rating, a commission or another user's ID is stored as `UNDER_REVIEW`, owned by the caller, with default values, and appears in the CMS pending page. |
| Retest requirements | Post modified registrations on the non-production backend and check the stored values and the CMS pending page. |
| Shared reference | None |
| Status | Draft |

### DF-028-F004 · Any signed-in or guest caller can overwrite another shop's product attribute values

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-028 · DS-245 · UI-230 · DR-208 |
| Affected actor | Vendors; customers who read product details |
| Preconditions | The caller holds any valid token and knows a product ID. Product IDs appear in public catalogue responses (not verified here). |
| Reproduction steps | Not reproducible at runtime: no backend. Source-derived: `PUT /api/v1/products/{productId}/attributes` with any token. |
| Expected behaviour | Implemented (declared in the code): every other product, variant and image change requires an administrator or the store owner (`ProductMutationAuthorizer`). The controller's own comment calls these the provider's writes. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the controller and service validate values against the category template, delete all of the product's values and save the new set, with no caller check ([`replaceProductAttributes` ProductAttributeValueController.kt:33-41](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/attributes/api/ProductAttributeValueController.kt#L33-L41), [`deleteByProductId` ProductAttributeValueService.kt:59-84](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/attributes/service/ProductAttributeValueService.kt#L59-L84)). |
| Evidence IDs | DF-028-E018, DF-028-E019 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The attribute endpoint was added without the product ownership check used by its sibling endpoints. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Customers may see false product facts (for example size or material) on any shop's product. |
| Business impact | Any party can alter any listing without an account. The vendor can recover by re-saving, but nothing prevents the change. |
| Operational impact | Vendors' complaints need investigation, and no audit identifies the writer. |
| Recommendation type | Correct |
| Recommended correction | Call the product ownership check (administrator or owner) before the replace, as the other product endpoints do. |
| Alternatives | None better |
| Acceptance criteria | The write returns 403 for a guest, a customer and another vendor, and succeeds for the owner and an administrator. |
| Retest requirements | Write attributes on the non-production backend with each token type. |
| Shared reference | [SYS-F013](../SHARED_FINDINGS.md#sys-f013--object-level-authorization-trusts-the-identity-the-client-sends) is the root cause across the backend; this finding records the DF-028 instance |
| Status | Draft |

### DF-028-F005 · The shop-documents section can show "No documents required" when documents are required

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-028 · DS-240, DS-241 · UI-253 |
| Affected actor | Vendor applicant |
| Preconditions | The document-type list fails to load, or any submission attempt starts (loading), fails or is refused |
| Reproduction steps | Not reproducible at runtime. Source-derived: submit with a server-refused value (for example a duplicate shop name). After the error, the documents section reads *No documents required* and *Complete info* is disabled. |
| Expected behaviour | Implemented (declared in the code): every published document is mandatory, and the section says which document is outstanding rather than failing silently ([`areAllShopDocumentsUploaded` complete_profile_bloc.dart:365-387](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart#L365-L387)). No design statement covers this state. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the loading and hide-loading states carry no document list. The error state is emitted without it, and its default is an empty list with the button disabled ([`ShowLoadingState` complete_profile_state.dart:104-144](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_state.dart#L104-L144), [`completeProviderProfileUseCase` complete_profile_bloc.dart:504-547](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart#L504-L547)). An empty list shows *No documents required* ([`no_documents_required` physical_address_view.dart:68-94](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/views/physical_address_view.dart#L68-L94)). When the type list fails to load, the catalogue stays empty, the client counts it as complete, and only the server refuses ([`loadVendorDocument` complete_profile_bloc.dart:322-363](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/complete_profile/bloc/complete_profile_bloc.dart#L322-L363)). |
| Evidence IDs | DF-028-E003, DF-028-E004 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The document list is not carried through the loading, hide-loading and error states, and a failed type-list load leaves the catalogue empty with no retry. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | After an error the applicant is told no documents are needed and cannot press *Complete info* until a field changes. The selected files stay held but are not shown. |
| Business impact | Abandoned registrations; support contacts. |
| Operational impact | Support may hear of applicants who cannot submit. |
| Recommendation type | Correct |
| Recommended correction | Carry the document list, the selected files and the button state through every state. Show a retry when the type list fails to load, instead of the empty state. |
| Alternatives | Treat a failed load as blocking, with a clear message. |
| Acceptance criteria | After a refused submission the documents and selected files stay visible and *Complete info* stays enabled. A failed type-list load shows an error with retry, never *No documents required*. |
| Retest requirements | On the non-production backend: refuse a submission (duplicate name), fail the type-list call, and check both languages. |
| Shared reference | None |
| Status | Draft |

### DF-028-F006 · The designed product photo guidance is not implemented

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-028 · DS-244, DS-365 · UI-190 · DR-205 |
| Affected actor | Vendor |
| Preconditions | The vendor reaches the media section of Create product |
| Reproduction steps | Not reproducible at runtime: behind sign-in |
| Expected behaviour | Designed: guidance asks for clear photos with a clean background and asks the vendor to avoid blurry or dark photos (DR-205, UI-190). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the media section shows only *Supported formats: JPEG, PNG, WebP • Max size: 5MB* ([`supported_formats` product_images_upload_section.dart:38-67](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/product_images_upload_section.dart#L38-L67)). The completed search in DF-028-E016 found no guidance in any layer. |
| Evidence IDs | DF-028-E016 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | Unverified until traced: the guidance appears never to have been built. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Indirect: lower-quality product photos in the catalogue. |
| Business impact | Catalogue quality depends on each vendor's judgement. |
| Operational impact | None |
| Recommendation type | Implement |
| Recommended correction | Add the guidance text, in both languages, to the media section or as a panel before the picker. |
| Alternatives | A help link to a photo guide. |
| Acceptance criteria | The media section shows the DR-205 guidance in English and Arabic. |
| Retest requirements | Open Create product in both languages and check the guidance. |
| Shared reference | None |
| Status | Draft |

### DF-028-F007 · Vendors cannot add the designed optional rotation imagery

| Field | Value |
|---|---|
| Category | Missing Functionality |
| Affected flow, steps, screens and rules | DF-028 · DS-244 · UI-230 |
| Affected actor | Vendor |
| Preconditions | The vendor creates a product |
| Reproduction steps | Not reproducible at runtime: behind sign-in |
| Expected behaviour | Designed: *Continue to images and optional rotation imagery*, leading to *Product image and rotation upload* (DS-244, UI-230). |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: vendor uploads keep regular gallery photos only and filter out rotation, 360 and AR media ([`ROTATION360` vendor_product_image_upload.dart:12-22](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_product_image_upload.dart#L12-L22)). The product is created with `is360Enabled` false ([`CreateProductBody` create_product_bloc.dart:840-855](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L840-L855)). The backend accepts rotation media from vendors and reserves only immersive video to administrators ([`ROTATION_360` ProductImageService.kt:279-305](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductImageService.kt#L279-L305)). |
| Evidence IDs | DF-028-E016, DF-028-E017 |
| Evidence status | Verified |
| Implementation assessment | Missing |
| Root cause | A deliberate client choice ("not 360°" in the upload section's comment) that differs from the design and from the backend's capability |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Products show rotation views only when administrators add them. |
| Business impact | Administrator workload for rotation media; the design's vendor capability is unavailable. |
| Operational impact | Rotation media depends on administrators. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide under Q-016 whether vendors may supply rotation imagery. If yes, add an optional rotation upload to the media section, using the existing backend support. If no, update the design. |
| Alternatives | Keep rotation imagery administrator-only and remove it from the vendor design. |
| Acceptance criteria | Per the decision: a vendor can attach optional rotation frames that the product page shows, or the design no longer offers them. |
| Retest requirements | Create a product with and without rotation frames on the non-production backend. |
| Shared reference | None |
| Status | Draft |

### DF-028-F008 · The media section tells vendors to upload a promo video they cannot upload

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-028 · DS-244, DS-365 · UI-230 |
| Affected actor | Vendor |
| Preconditions | The vendor opens Create product |
| Reproduction steps | Not reproducible at runtime: behind sign-in |
| Expected behaviour | Implemented (declared in the code): administrators create promo videos and vendors cannot upload them ([`VendorAdminVideoNotice` vendor_admin_video_notice.dart:14-21](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart#L14-L21)). The design does not mention video in this flow. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the notice displays *Upload a short promo clip for your product. Video is optional — at least one product photo is required.* and offers no upload control ([`cms_hint` vendor_admin_video_notice.dart:115-120](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/widgets/vendor_admin_video_notice.dart#L115-L120), [`cms_hint` en.json:2116](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2116)). The form subtitle promises *an optional promo video* ([`subtitle` en.json:493](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L493)). |
| Evidence IDs | DF-028-E017 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The copy predates the decision that administrators create videos. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None |
| Business impact | Vendor confusion and support questions. |
| Operational impact | Possible support contacts |
| Recommendation type | Correct |
| Recommended correction | Change the hint and the subtitle in both languages to say that the store team adds videos, or point vendors to AI Reels. |
| Alternatives | Offer a vendor video upload, which needs a product decision. |
| Acceptance criteria | No vendor-facing copy asks the vendor to upload a video. |
| Retest requirements | Read Create product in both languages. |
| Shared reference | None |
| Status | Draft |

### DF-028-F009 · A new product is published before its photos and attributes are saved

| Field | Value |
|---|---|
| Category | Data Integrity Concern |
| Affected flow, steps, screens and rules | DF-028 · DS-245 · UI-230 |
| Affected actor | Vendor; customers |
| Preconditions | The photo upload or the attribute save fails after the product is created, and the vendor leaves the form |
| Reproduction steps | Not reproducible at runtime. Source-derived: create a product while the image upload fails. |
| Expected behaviour | Implemented (declared in the code): at least one photo is required before *Create* ([`_validateStep3` create_product_bloc.dart:538-549](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L538-L549)), and the copy says *at least one product photo is required*. The design leaves the state after *Create* off-screen. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the server saves the product with `isActive = true` on the create call, before any photo exists ([`createProduct` ProductService.kt:691-745](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/services/product/ProductService.kt#L691-L745)). The app uploads photos and attributes in later calls and stops at the first error ([`uploadGalleryImages` create_product_bloc.dart:886-930](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/create_product/bloc/create_product_bloc.dart#L886-L930)). A retry reuses the product ID. |
| Evidence IDs | DF-028-E018 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Product creation spans several non-atomic calls, and the product is activated on the first one. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | An active product may exist without photos or required attributes. Whether customers see it is unverified. |
| Business impact | Rare: this needs an upload failure and an abandoned retry. Rated one level below Medium for rarity. |
| Operational impact | The vendor can edit the product to add photos. |
| Recommendation type | Correct |
| Recommended correction | Create the product inactive and activate it after the photos (and required attributes) are saved. Alternatively, accept photos in the create call. |
| Alternatives | A server rule that hides active products without a photo. |
| Acceptance criteria | A product with no photo is never active. A failed upload leaves an inactive draft that the vendor can complete. |
| Retest requirements | On the non-production backend, force a photo upload failure and check the product's state and customer visibility. |
| Shared reference | None |
| Status | Draft |

### DF-028-F010 · The CMS cannot record a rejection reason, so a rejected applicant is not told why

| Field | Value |
|---|---|
| Category | Operational Gap |
| Affected flow, steps, screens and rules | DF-028 · DS-241 · UI-181 · DR-200 |
| Affected actor | Vendor applicant; administrators |
| Preconditions | An administrator rejects an application in the CMS |
| Reproduction steps | Not reproducible at runtime: neither the CMS nor the backend was run |
| Expected behaviour | Implemented (declared in the code): the backend stores the rejection reason and sends it in the decision e-mail. The app shows it under *Reason for rejection* (DF-028-E007, DF-028-E011). How rejection is communicated is open under Q-011. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: both CMS confirmation dialogs send `notes: ''`, with no field for a reason ([`mutateAsync` page.tsx:52-65](../../local/source/3lababee-cms-portal-only/src/app/dashboard/shop/providers/pending/page.tsx#L52-L65)). The server stores an empty reason as none, and the app then shows *No reason was recorded for this decision.* ([`provider_review_rejected_no_reason` en.json:3224-3229](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L3224-L3229)). |
| Evidence IDs | DF-028-E007, DF-028-E011, DF-028-E012 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The CMS confirmation dialog has no reason input. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A rejected applicant does not know what to correct before resubmitting. |
| Business impact | Repeated rejections and lost vendors. |
| Operational impact | Reasons have to be sent outside the system, and there is no record of them. |
| Recommendation type | Implement |
| Recommended correction | Add a required reason field to the CMS reject dialog and send it as `notes`. |
| Alternatives | A list of standard reasons plus free text. |
| Acceptance criteria | Rejecting from the CMS requires a reason. The reason appears in the app's rejection state and in the e-mail. |
| Retest requirements | Reject a fictional application on the non-production CMS and check the app and the e-mail. |
| Shared reference | None |
| Status | Draft |

Shared findings that apply to this flow: [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) covers registration, document and product uploads. [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) applies to every API call. [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration) covers the providers and products tables. [SYS-F004](../SHARED_FINDINGS.md#sys-f004--the-cms-snapshot-has-no-page-for-several-administrative-apis) applies to category attribute templates only (DR-208); the CMS has pages for provider approval and document types.

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-028-R01 | F. Improvement | Implement | Make the application review a controlled loop. Only administrators decide, a reason is required on rejection, the reviewer is recorded, documents are visible only to administrators and the owner, and the applicant can correct and resubmit. | Corrects DF-028-F001, DF-028-F002, DF-028-F003 and DF-028-F010 together (DF-028-E007, DF-028-E008, DF-028-E010, DF-028-E012) | Yes: review policy and target time (Q-011) |
| DF-028-R02 | B. Product | Requires Product Decision | Decide whether new products go live at once or after review, and give vendors a hide or publish control in My Shop. | The build publishes on create and has no hide control (DF-028-E013, DF-028-E018) | Yes (Q-016) |
| DF-028-R03 | C. UI/UX | Clarify | Show the required documents, and the review steps that follow, on *Become a vendor* before the applicant starts. | The document list appears only on page 2 (DF-028-E002, DF-028-E003) | Yes: the documents and review time (Q-011) |

### DF-028-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: any authenticated caller, including a guest token, can approve, reject or list applications. The CMS sends no reason. The reviewer is stored as *System*. Documents are publicly served. The client sets its own review status. |
| Intended behaviour | Designed: the applicant awaits review and is notified after approval (DR-200). The reviewer and the timing are unspecified (workbook). |
| Identified problem | The review is neither controlled nor traceable, and applicants' documents and contact data are exposed. |
| Supporting evidence (IDs) | DF-028-E006, DF-028-E007, DF-028-E008, DF-028-E009, DF-028-E010, DF-028-E011, DF-028-E012 |
| Root cause | See DF-028-F001, DF-028-F002, DF-028-F003 and DF-028-F010. |
| User impact | Applicants' data is protected, and a rejected applicant knows what to fix. |
| Business impact | Hypothesis: fewer unreviewed stores and fewer repeated rejections. Not measured. |
| Operational impact | Each decision is attributable and has a recorded reason. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: self-registration creates a store that the server forces to `UNDER_REVIEW`. Documents are stored privately. An administrator opens them through an authorized download and approves or rejects with a required reason. The decision records the administrator. The applicant receives a push and an e-mail and sees the reason in the app. *Edit store details* resubmits the store to review. |
| Alternatives, with advantages and disadvantages | (a) Role checks only: smallest change, but documents stay public. (b) Role checks plus private storage: closes both exposures, but the CMS must change. (c) Gateway rules: no code change, but the application stays unsafe behind any bypass. |
| Dependencies and implementation considerations | Q-011 for the policy and the target review time. CMS changes (reason field, authorized document view). A migration of existing document files. Resubmission belongs to the store-profile editor (DF-031). |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: fewer repeated submissions after rejection. Measure resubmissions per applicant and the time from submission to decision before and after the change. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-028-F001, DF-028-F002, DF-028-F003 and DF-028-F010 |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: Q-011 review policy) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["Applicant submits"] --> a2["Store saved with client-sent status"]
    a2 --> a3["Any token can approve or reject"]
    a3 --> a4["Reviewer System, empty reason"]
    a2 -.-> a5["Documents public under uploads"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Applicant submits"] --> b2["Server forces UNDER_REVIEW"]
    b2 --> b3["Administrator opens private documents"]
    b3 --> b4["Approve, or reject with required reason"]
    b4 --> b5["Push, e-mail and in-app reason"]
    b5 --> b6["Edit store details resubmits to review"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-028 (whole flow) | Notes only | Unverified | Partially Collected | DF-028-E001, DF-028-E005, DF-028-E007, DF-028-E008, DF-028-E013, DF-028-E016, DF-028-E020 | Implemented end to end in source; not observed (sign-in boundary, no backend). Provider review endpoints accept any caller, documents are publicly served, and the CMS sends no rejection reason. Design waits for Q-011 and Q-016. |
| `DF-028/DS-239` | Approve | Unverified | Partially Collected | DF-028-E001, DF-028-E002 | *Switch to vendor* routes by store state, and *Become a vendor* opens the wizard. Whether open self-registration stays depends on Q-011. |
| `DF-028/DS-239/UI-180` | Notes only | Unverified | Partially Collected | DF-028-E001, DF-028-E002 | The landing screen is implemented. Its role depends on Q-011 eligibility and invitation. |
| `DF-028/DS-239/UI-209` | Approve | Unverified | Partially Collected | DF-028-E002 | Contact channels and shop identity fields are required before *Next*. |
| `DF-028/DS-240` | Approve | Unverified | Partially Collected | DF-028-E002, DF-028-E003, DF-028-E004, DF-028-E008, DF-028-E010 | The address and CMS-published mandatory documents are implemented. Which documents and who verifies them is open under Q-011. Documents are publicly served, and the section can show *No documents required*. |
| `DF-028/DS-240/UI-209` | Approve | Unverified | Partially Collected | DF-028-E002 | Page 1 leads to page 2 once complete. |
| `DF-028/DS-240/UI-253` | Notes only | Unverified | Partially Collected | DF-028-E003, DF-028-E004, DF-028-E010 | Document slots follow the CMS list. The empty-state defect needs a fix. The required documents are open under Q-011. |
| `DF-028/DS-241` | Notes only | Unverified | Partially Collected | DF-028-E004, DF-028-E005, DF-028-E006, DF-028-E007, DF-028-E008, DF-028-E009, DF-028-E011, DF-028-E012 | Submission opens the under-review state, and the decision sends a push and an e-mail. The review endpoints need an administrator check, the server must set the review status, and the CMS must send a reason. Q-011 is open. |
| `DF-028/DS-241/UI-253` | Approve | Unverified | Partially Collected | DF-028-E004, DF-028-E005 | After a refused submission the documents disappear and the button is disabled. |
| `DF-028/DS-241/UI-181` | Notes only | Unverified | Partially Collected | DF-028-E007, DF-028-E011 | The pending copy matches DR-200. How rejection is communicated is open under Q-011, and the reason is always empty today. |
| `DF-028/DS-242` | Approve | Unverified | Partially Collected | DF-028-E013 | *Add product* opens Create product once a category exists. |
| `DF-028/DS-242/UI-232` | Approve | Unverified | Partially Collected | DF-028-E013 | The *+* menu offers *Add product* and *Add category*. |
| `DF-028/DS-242/UI-244` | Approve | Unverified | Partially Collected | DF-028-E013, DF-028-E014 | The basic fields are implemented. Which fields apply by category is open under Q-016. |
| `DF-028/DS-243` | Approve | Unverified | Partially Collected | DF-028-E013, DF-028-E014, DF-028-E015 | One form with sections replaces *Continue*. Category fields come from templates. Q-016 is open. |
| `DF-028/DS-243/UI-244` | Notes only | Unverified | Partially Collected | DF-028-E014 | Dynamic category fields with retry. The field set depends on Q-016. |
| `DF-028/DS-243/UI-229` | Approve | Unverified | Partially Collected | DF-028-E015 | The variants empty state is implemented, and at least one variant is required. |
| `DF-028/DS-243/UI-189` | Approve | Unverified | Partially Collected | DF-028-E013 | Create product is one scrolling form with three sections. |
| `DF-028/DS-244` | Notes only | Unverified | Partially Collected | DF-028-E015, DF-028-E016, DF-028-E017 | Photos are implemented. Rotation imagery is not offered to vendors (Q-016), and the video copy is misleading. |
| `DF-028/DS-244/UI-229` | Approve | Unverified | Partially Collected | DF-028-E015 | As above |
| `DF-028/DS-244/UI-230` | Notes only | Unverified | Partially Collected | DF-028-E016, DF-028-E017 | No vendor rotation upload. Vendor scope is open under Q-016. |
| `DF-028/DS-365` | Approve | Unverified | Partially Collected | DF-028-E016 | The image input exists, but the guidance panel does not. |
| `DF-028/DS-365/UI-190` | Approve | Missing | Verified | DF-028-E016 | A completed search found no product photo guidance. |
| `DF-028/DS-365/UI-230` | Notes only | Unverified | Partially Collected | DF-028-E016, DF-028-E017 | As at DS-244 |
| `DF-028/DS-245` | Notes only | Unverified | Partially Collected | DF-028-E017, DF-028-E018, DF-028-E019 | The product is created active before photos and attributes are saved. Attribute writes lack an ownership check. Publication is open under Q-016. |
| `DF-028/DS-245/UI-230` | Notes only | Unverified | Partially Collected | DF-028-E018 | *Create* returns to My Shop. The design leaves the result off-screen. |
| `DF-028/DS-246` | Approve | Unverified | Partially Collected | DF-028-E020 | Row menu *Edit* opens Edit category. Updates are ownership-checked. |
| `DF-028/DS-246/UI-233` | Approve | Unverified | Partially Collected | DF-028-E020 | The category list has *Edit* and *Delete*. |
| `DF-028/DS-246/UI-227` | Approve | Unverified | Partially Collected | DF-028-E020 | Reached as designed. |
| `DF-028/DS-247` | Approve | Unverified | Partially Collected | DF-028-E020 | A blocked deletion disables *Delete*, and the server refuses under a lock. Deletion starts from the list, not from Edit category. |
| `DF-028/DS-247/UI-227` | Approve | Unverified | Partially Collected | DF-028-E020 | Edit category has no delete action. Whether the design puts it there is inferred and unconfirmed. |
| `DF-028/DS-247/UI-228` | Approve | Unverified | Partially Collected | DF-028-E020 | *Delete* is disabled, with the reason, for a non-empty category. |
| `DF-028/UI-231` | Notes only | Unverified | Partially Collected | DF-028-E013 | The product grid has edit, duplicate, QR and delete, but no hide or publish control (Q-016). |
| `DF-028/UI-235` | Notes only | Unverified | Partially Collected | DF-028-E021 | Vendor settings is shared with DF-031. Its profile header is a DR-207 candidate. |
| `DF-028/DR-200` | Notes only | Unverified | Partially Collected | DF-028-E007, DF-028-E011, DF-028-E012 | The copy matches, and a push and an e-mail are sent on the decision. Who approves and how rejection is told is open under Q-011. |
| `DF-028/DR-201` | Approve | Unverified | Partially Collected | DF-028-E020 | Client and server block the deletion, and a concurrent product is caught. |
| `DF-028/DR-205` | Approve | Missing | Verified | DF-028-E016 | Not implemented in any layer (completed search). |
| `DF-028/DR-207` | Notes only | Unverified | Partially Collected | DF-028-E021 | The note content is unavailable. The vendor settings profile header is a candidate only. |
| `DF-028/DR-208` | Notes only | Unverified | Partially Collected | DF-028-E014, DF-028-E019, DF-028-E022 | Category templates drive the fields, and the server validates them. Templates have no CMS page. Fields per category are open under Q-016. |

## 15. Remaining limitations

- No runtime evidence. The entry is behind sign-in, build 19 has no guest entry, and the isolated environment has no backend (RTB-E014, access boundary only). Verifying the flow needs an approved non-production backend, a fictional applicant account and a CMS administrator account.
- Figma is unavailable (D06). The node IDs are kept, no visual equivalence is claimed, and the placement of the delete control in the design (UI-227) is unconfirmed.
- The source declares build 16 and the runtime reference is build 19. Code equivalence is not assumed (D07).
- Configuration files were not read. The upload size limit, the extension list in force, the storage location and the base URL are unknown beyond the code defaults.
- The published shop document types and category templates are CMS data and were not seen.
- Whether customers see products of an inactive or unapproved store, or active products without photos, was not traced (DF-028-F003, DF-028-F009).
- Deployment controls in front of the API (a gateway or network rules) are unknown. The findings assume the application is reachable as written.
- Push and e-mail delivery were not verified.
- The Arabic copy was not reviewed by a native editor.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 38 of 38 flow items and 2 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-028 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:34:04.906Z) |
| Native submission status | Submitted in the explorer and exported natively; 40 records in the flow export |
| Expected scoped decision items | 38 |
| Submitted scoped decision items | 38 |
| Approved count | 22 |
| Rejected count | 0 |
| Notes-only count | 16 |
| Linked questions answered | 2 (Q-011, Q-016) |
| Linked conflicts answered | 0 |
| Missing review items | 0 |
| Pending management decisions | Q-011, Q-016 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `a229ac5111f68a43d13ec36c576146ee03f775584a7caf67ffa29fe0d4a6ba63`) |

### Submission summary

- **Overall engineering assessment.** The registration and catalogue journeys are designed clearly enough to build most steps, and the supplied source implements them end to end; nothing was observed in build 19 because the flow sits behind sign-in and no isolated test backend exists. Twenty-two of the 37 components are approved; fifteen wait for open decisions or for clearer design content.
- **Main strengths.** a two-page registration with documents enforced on client and server; an under-review screen that refreshes itself; a product form driven by category templates with variant and photo validation; category deletion blocked on client and server, including a product added during deletion.
- **Main concerns.** the provider review and administration endpoints accept any caller, including guest tokens (DF-028-F001, Critical); registration documents are publicly served (DF-028-F002) and product attributes can be overwritten by any caller (DF-028-F004), both High; the server stores a client-sent review status (DF-028-F003); the CMS cannot record a rejection reason (DF-028-F010); photo guidance is missing and vendors cannot add rotation imagery (DF-028-F006, DF-028-F007).
- **Remaining implementation risks.** runtime behaviour, push and e-mail delivery, upload limits and the customer visibility of incomplete or unapproved products are unverified; build 19 equivalence with the build 16 source is unproven.
- **Remaining business decisions.** Q-011 (who may register, which documents, who approves, how a rejection is communicated) and Q-016 (category fields, vendor rotation imagery, whether new products go live at once, and a hide control).
- **Recommended improvements.** restrict the provider and document-type endpoints to administrators and move registration documents to private storage before release; then decide Q-011 and Q-016 and retest on an isolated backend with fictional accounts. Evidence: source verified (build 16); runtime pending; business decision pending: Q-011, Q-016.
- **Outstanding evidence limitations.** Source verified (build 16); runtime pending: behind sign-in, no approved test backend or accounts. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 6 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-028/DS-239` | Notes only | Approve | The draft held the step for Q-011, but the profile and contact-channel collection stands under every Q-011 option; the eligibility and invitation question belongs to the entry screen UI-180, which stays Notes only. |
| `DF-028/DS-240` | Notes only | Approve | The step's structure stands under every Q-011 option because the document list is configurable data; the draft's other concerns are implementation defects, and the document content is judged on the screen at this step, which stays Notes only. |
| `DF-028/DS-241/UI-253` | Notes only | Approve | The draft held this item for an implementation defect (DF-028-F005); a defect does not make a valid design unclear, and the document-content question is decided at DS-240. |
| `DF-028/DS-242/UI-244` | Notes only | Approve | At DS-242 the screen is judged as the destination of Add product, which no open decision changes; the category field set that Q-016 governs is assessed where it applies, at DS-243. |
| `DF-028/DS-243` | Notes only | Approve | The step's sequence is clear under every Q-016 option; the open field-set question belongs to DR-208 and to the information screen at this step, which stay Notes only. |
| `DF-028/DS-247/UI-227` | Notes only | Approve | The draft withheld a verdict because the transition is inferred and Figma is unavailable; every transition in this flow carries the same qualifier and Figma alone must not downgrade an item, so the designed placement is approved and the different entry in the build is recorded as an implementation gap. |
