# Vendor banking: supplementary area review

Internal draft for Mahmoud Hamam under decisions D10 and D12. Vendor banking has no flow ticket and no DF identifier; it is reviewed here as a supplementary area. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer. Findings are defined in [SHARED_FINDINGS.md](SHARED_FINDINGS.md) as SYS-Fnnn because bank details affect several payment flows.

## Summary

| Field | Value |
|---|---|
| Business purpose | *Intended* ([FLOWS.md](../FLOWS.md#vendor-banking), D10): a vendor publishes the bank or CliQ account into which customers transfer money for shop orders, gifts and subscription services. Customers pay the vendor directly and the vendor confirms receipt in the app. |
| Main users | Vendors, who enter and change the details. Customers, who read them to pay. Operations and administrators, who can read readiness through administrative APIs but have no CMS page. |
| Current implementation | *Implemented*: two vendor forms write two separate records. The delivery *Payment details* screen (Delivery menu, and the prompt shown when accepting a bank-transfer order is refused) writes one row per store in `provider_payment_details`: bank, holder, IBAN, CliQ number. The subscription service setup writes bank, holder, IBAN, account number and payment note into each `vendor_services` row. Both servers use one closed list of 23 Jordanian banks and one IBAN rule (ISO shape and MOD-97 checksum). Customers read the current values live on the order payment page and the subscription detail page. The company's own account is used only for locker purchases and is maintained by administrators. |
| Main observations | 1. A vendor can change the account customers pay into at any time. The change reaches customers at once, with no verification, history or notice, and the platform keeps no record of which account a customer was shown (SYS-F007, High). 2. The two forms are not synchronised and collect different fields, so customers of one surface can be shown an account the vendor has replaced on the other (SYS-F008, High under decision D02). 3. The holder, IBAN, account-number and note rules differ from the board (SYS-F009). 4. The bank's name, not an ID, is stored, and the list is a single-country code constant (SYS-F010). 5. There is no saved-account confirmation with masked identifiers, and masking differs between administrative views (SYS-F011). Access control on every read path is sound in source. |
| Evidence limitations | No runtime evidence: both forms sit behind sign-in and a vendor account; RTB-E014 marks the access boundary only. Every statement is source-derived from the build 16 snapshot; build 19 equivalence is unproven, although the build 19 library and bundled strings carry the same endpoints and validation messages (SYS-E023). Figma is unavailable (D06). Database encryption at rest and log configuration were not inspected, because configuration files were not opened. The CMS in use today is unverified; only the snapshot was searched. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 3 Approve, 0 Reject, 8 Notes only. Draft before revalidation: The bank board's core intent is implemented: a closed bank list, a searchable picker, IBAN checks, and loading and error states. The money-control layer around it is not: account changes are unverified, unaudited and silent, the two forms diverge, and the field rules and success state differ from the board. Five draft findings, one of them High. |
| Draft status | Review Draft Complete, Static Assessment Complete, Evidence Blocked, Awaiting Mahmoud Approval |
| Coverage | Rules 12/12 · bank-board screens 6/6 · linked Q and CF 3 · findings 5 |

## 1. Scope and record sets

From [FLOWS.md](../FLOWS.md#vendor-banking).

| Record set | IDs | Count |
|---|---|---:|
| Rules in the area | DR-052, DR-146, DR-147, DR-148, DR-149, DR-150, DR-209, DR-210, DR-211, DR-212, DR-213, DR-214 | 12 |
| Rules linked to no flow (rule-library items) | DR-052, DR-146, DR-147, DR-148, DR-149, DR-209, DR-210, DR-211, DR-212, DR-213, DR-214 | 11 |
| Rules linked to flows | DR-150 (DF-004, DF-005) | 1 |
| Bank-board screens | UI-048, UI-264, UI-265, UI-266, UI-267, UI-268 | 6 |
| Questions and conflicts | Q-017, Q-022 and CF-025 (Q-010 and Q-021 reach the area only through DR-150; Q-010 is answered in DF-004 and DF-005, and Q-021 has a programme-level record) | 3 |
| Customer-facing bank payment screens in flows | UI-013, UI-056 (DF-001, DF-003, DF-007, DF-008) | 2 |

UI-013 and UI-056 are context only. They show where customers meet the vendor's bank details; their decisions belong to their flows.

## 2. Business definition

| Field | Value |
|---|---|
| Objective | *Intended*: a customer who chooses bank transfer can pay the vendor directly, and the vendor confirms receipt (FLOWS.md, D10; the learn-more translation entries say so, although no screen reads them, [`vendor_learn_breakfast_point3` en.json:2834-2840](../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2834-L2840); acceptance gate [`requireVendorCanBePaid` OrderWorkflowService.kt:82-94](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L82-L94)). No business statement says who verifies the account (CF-025). |
| Actors | Vendor: the store owner; an owner of several stores acts on the active store ([`findByUserId` ProviderOwnershipOperations.kt:28-42](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderOwnershipOperations.kt#L28-L42)). Customer: the owner of the order or subscription. Operations and administrators: read-only administrative APIs, no CMS page (SYS-F004). |
| Where it is used | Vendor: dashboard, Delivery menu, *Payment details*; the accept-order prompt on a bank-transfer order (DF-009); the Service info step of service setup (DF-004, DF-005). Customer: the order payment page after the vendor accepts (DF-007, DF-008, DF-020) and the subscription detail while payment is required (DF-001, DF-002, DF-003). |
| Inputs | Delivery form: bank (from the list), account holder, IBAN, CliQ number. Service form: bank, account holder, IBAN, account number (optional), payment note (optional). No bank field exists in vendor registration, profile or settings (SYS-E010). |
| Outputs | A payout record per store (delivery) or per service (subscriptions); the acceptance gate for bank-transfer orders; payment instructions for customers; a readiness flag and masked IBAN in the administrative delivery API; a bank summary in the administrative subscription API. |
| Dependencies on flows | IL-11 in [TRACEABILITY.md](../TRACEABILITY.md#vendor-banking): Vendor banking feeds DF-007, DF-008, DF-009 and DF-020; DF-004 and DF-005 feed DF-001, DF-002 and DF-003. DR-150 belongs to DF-004 and DF-005. The company's own account for locker purchases (DF-027) is a separate record outside this area. |

### Current journey (As-Is)

1. *Implemented*: the vendor opens the Delivery menu from the dashboard ([`vendorDeliveryMenuScreen` vendor_dashboard_screen.dart:88-89](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart#L88-L89)) and taps *Payment details* ([`vendorPaymentDetailsScreen` vendor_delivery_menu_screen.dart:49-58](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_menu_screen.dart#L49-L58)). Alternatively, accepting a bank-transfer order is refused with `VENDOR_PAYMENT_DETAILS_REQUIRED` ([`VENDOR_PAYMENT_DETAILS_REQUIRED` OrderExceptionHandler.kt:78-95](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/OrderExceptionHandler.kt#L78-L95)); the app opens the same form and retries the accept after a save ([`vendorPaymentDetailsScreen` order_details_screen.dart:73-79](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L73-L79)).
2. *Implemented*: the form loads the stored values in full into editable fields ([`_loadDetails` vendor_payment_details_screen.dart:101-124](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L101-L124)) and loads the bank list, showing a loading row, an error row with Retry, or the picker ([`bank_picker_load_failed` bank_name_field.dart:183-229](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L183-L229)).
3. *Implemented*: *Save* stays enabled; pressing it shows every field error ([`onPressed` vendor_payment_details_form.dart:103-112](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_form.dart#L103-L112)). The server validates again and overwrites the store's single active row ([`updatePaymentDetails` VendorDeliveryService.kt:113-176](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L113-L176)). A short message confirms and the screen closes ([`_save` vendor_payment_details_screen.dart:126-165](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L126-L165)).
4. *Implemented*: separately, the Service info step of service setup embeds its own bank form ([`BankDetailsForm` service_info_view.dart:258-280](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L258-L280)). *Continue* is enabled only when the bank details are complete ([`serviceInfoComplete` vendor_service_setup_screen.dart:222](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L222)). Creating a service requires bank details; an edit that sends a bank block replaces the stored one ([`normalizedBankDetails` VendorServiceSetupService.kt:160-179](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L160-L179)).
5. *Implemented*: when a customer opens the payment page of an accepted bank-transfer order, the server reads the store's current row ([`paymentInstructions` OrderPaymentGateService.kt:56-89](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L56-L89)) and the app shows bank, holder, IBAN, CliQ and a reference note ([`_paymentInformationCard` order_payment_screen.dart:396-447](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L396-L447)). The subscription detail shows the service's current bank columns while payment is required ([`bankDetailsIfPayable` SubscriptionServiceMappers.kt:591-599](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L591-L599); [`paymentNote` bank_details_card.dart:60-88](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/bank_details_card.dart#L60-L88)). This is the implemented counterpart of UI-013. For UI-056, the build offers one merged *CliQ / Bank Transfer* option ([`df_cliq_sub` choose_payment_method_screen.dart:137-144](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L137-L144)); the design shows them separately, which DF-008 judges.
6. *Implemented*: the vendor, not the platform, confirms the customer's transfer proof ([`confirm` OrderPaymentGateService.kt:165-175](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L165-L175)). No step verifies the account, records its history or notifies anyone of a change (SYS-E021).

## 3. Rule assessment

One block per rule of the area. The eleven unlinked rules are rule-library items (explorer key `DR-xxx`); DR-150 is judged within DF-004 and DF-005 and summarized here.

### DR-052 · The bank board directs the vendor to choose from a supported list and disallows custom bank names.

| Field | Value |
|---|---|
| Requirement | *Designed*: the vendor chooses the bank from a supported list; custom bank names are not allowed. Approval pending. |
| Supporting evidence | Handoff DR-052 (explicit design text); UI-048 and UI-264 (node Design 4695:861). Product decision attached: where vendors enter banking details and who maintains the list (Q-017, Q-022). |
| Enforced at | Server: [`canonicalName` JordanBanks.kt:73-89](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L73-L89), applied by [`updatePaymentDetails` VendorDeliveryService.kt:113-176](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L113-L176) and [`bankDetailsProblems` VendorServiceSetupService.kt:482-536](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L482-L536). Client: [`_openPicker` bank_name_field.dart:125-135](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L125-L135). |
| Implementation behaviour | *Implemented*: a closed list of 23 Jordanian banks ([`ALL` JordanBanks.kt:36-61](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L36-L61)) is served to signed-in users ([`listBanks` BankDirectoryController.kt:22-45](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/api/BankDirectoryController.kt#L22-L45)). Both services refuse a name that matches no listed bank and store the canonical English spelling. Matching ignores only case and spacing. |
| User-facing behaviour | *Implemented*: the bank row opens a picker; there is no free-text entry. A stored name that is no longer listed is cleared and named in a notice ([`bank_picker_unrecognized` bank_name_field.dart:161-171](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L161-L171)). |
| Exceptions | A CliQ-only delivery record needs no bank. Adding a bank is a code change and a deployment ([`JordanBanks` JordanBanks.kt:3-27](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L3-L27)). |
| Consistency | Source-derived reading: Consistent. Both forms and both services use the same list. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E013, SYS-E014, SYS-E015, SYS-E016 |
| Rationale | A closed list stops misspelled or meaningless bank names from reaching paying customers; code comments state that such values reached customers before the list existed. Q-017 and Q-022 (drafted) settle where the details are entered and who maintains the list; neither changes the rule that names come from a list. The assessment stays Unverified because no build 19 observation exists. |
| Findings | — |

### DR-146 · The account holder should match the bank-registered name. The board specifies letters/spaces, a full name and at least three characters.

| Field | Value |
|---|---|
| Requirement | *Designed*: the holder name should match the bank-registered name; letters and spaces only, a full name, at least three characters. Approval pending. |
| Supporting evidence | Handoff DR-146; UI-048, UI-265. Product decision attached: who checks the bank-registered name and how name variations are handled (Q-017, Q-022). |
| Enforced at | Service form: [`bankAccountHolderErrorKey` vendor_service_bank_details.dart:51-59](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_service_bank_details.dart#L51-L59) and [`bankDetailsProblems` VendorServiceSetupService.kt:482-536](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L482-L536). Delivery form: [`vendorPaymentDetailsErrors` vendor_payment_details_validators.dart:108-136](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_payment_details_validators.dart#L108-L136) and [`updatePaymentDetails` VendorDeliveryService.kt:113-176](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L113-L176). Storage: [`provider_payment_details` V96__delivery_flow_enhancement.sql:26-40](../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L26-L40). |
| Implementation behaviour | *Implemented*: service form: required, 2 to 160 characters, any characters ([`MAX_PAYMENT_NOTE_LENGTH` VendorServiceSetupService.kt:76-83](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L76-L83)). Delivery form: required only with an IBAN; no minimum, no character rule and no maximum in the app, the request type ([`ProviderPaymentDetailsDto` DeliveryFlowDtos.kt:86-92](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/DeliveryFlowDtos.kt#L86-L92)) or the service, while the column holds 120 characters. Nothing compares the name with bank records. |
| User-facing behaviour | *Implemented*: an error appears for an empty holder (both forms) or a length outside 2 to 160 (service form). Digits, symbols and two-character names are accepted. |
| Exceptions | A CliQ-only delivery record needs no holder. |
| Consistency | Source-derived reading: Inconsistent. The minimum is 2, not 3; there is no letters-and-spaces rule; the two forms differ; the bank-registered name is not checked. The board's letters-only rule would also refuse company names with digits or punctuation, which vendors that are companies may hold (Unverified: no vendor data examined). |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E011, SYS-E012, SYS-E015, SYS-E016, SYS-E017 |
| Rationale | The design verdict waits for Q-017: whether company names are allowed and which characters apply. The mismatch rests on exact source citations; build 19 equivalence is unproven. Matching the name against the bank is part of the verification question (CF-025, SYS-F007). |
| Findings | SYS-F009 |

### DR-147 · IBAN guidance specifies no spaces, uppercase letters and digits, and country-specific format and length.

| Field | Value |
|---|---|
| Requirement | *Designed*: the IBAN has no spaces, uses uppercase letters and digits, and follows a country-specific format and length. Approval pending. |
| Supporting evidence | Handoff DR-147; UI-048, UI-265. Product decision attached: which country-specific IBAN rules apply (Q-017, Q-022). |
| Enforced at | Client: [`_ibanRegExp` vendor_payment_details_validators.dart:20-57](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_payment_details_validators.dart#L20-L57); service input filter [`LengthLimitingTextInputFormatter` bank_details_form.dart:190-274](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/bank_details_form.dart#L190-L274). Server: [`IBAN_SHAPE` BankAccountRules.kt:3-42](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L3-L42) and [`mod97` BankAccountRules.kt:54-67](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L54-L67). |
| Implementation behaviour | *Implemented*: spaces are removed and letters upper-cased before checking and storing. An IBAN is valid when it has the generic ISO 13616 shape (two letters, two digits, 11 to 30 letters or digits) and passes the MOD-97 checksum. There is no country-specific length: a valid IBAN of any country passes, and the Jordanian format is not required. |
| User-facing behaviour | *Implemented*: the service field accepts letters, digits and spaces up to 42 characters; the delivery field has no input limit. An invalid IBAN shows a "does not look right" error. |
| Exceptions | Delivery form: the IBAN is optional when a CliQ number is given. |
| Consistency | Source-derived reading: Partly consistent. Normalisation and the checksum go beyond the board; the country-specific format and length are not implemented. Because the bank list is Jordanian only, the gap matters only when a foreign IBAN is entered. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E011, SYS-E012, SYS-E014 |
| Rationale | Which countries are supported is open (Q-017, CF-025); "country-specific" cannot be judged until then. *Proposed*: accepting spaces and removing them is friendlier than the board's "no spaces" rule and should become the expected behaviour. |
| Findings | SYS-F009 |

### DR-148 · The account number accepts digits. Length limits depend on the bank.

| Field | Value |
|---|---|
| Requirement | *Designed*: the account number accepts digits; length limits depend on the bank. Approval pending. |
| Supporting evidence | Handoff DR-148; UI-048, UI-265. Product decision attached: which lengths apply to each bank (Q-017, Q-022). |
| Enforced at | Service form only: [`accountNumberMaxLength` vendor_service_bank_details.dart:16-41](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_service_bank_details.dart#L16-L41); server [`ACCOUNT_NUMBER_LENGTH_RANGE` BankAccountRules.kt:27-52](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L27-L52), applied by [`bankDetailsProblems` VendorServiceSetupService.kt:482-536](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L482-L536). |
| Implementation behaviour | *Implemented*: optional; spaces and dashes are removed; 4 to 34 digits for every bank. The delivery form has no account-number field. |
| User-facing behaviour | *Implemented*: the field accepts digits, spaces and dashes up to 42 characters; the error says "4 to 34 digits", a text also bundled in build 19 (SYS-E023). |
| Exceptions | Not collected by the delivery form. |
| Consistency | Source-derived reading: Partly consistent. The digits rule matches; one range applies to all banks instead of per-bank limits; the field is optional, while the board depicts it among the entries that enable *Continue* (DR-211). |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E012, SYS-E014, SYS-E016, SYS-E023 |
| Rationale | Per-bank limits need data the business has not supplied (Q-017). A Jordanian IBAN already contains the account number, so whether the separate field is needed at all is a product decision. |
| Findings | SYS-F009 |

### DR-149 · Payment note is optional with a 250-character limit. The board also mentions unsupported special characters without defining them.

| Field | Value |
|---|---|
| Requirement | *Designed*: an optional note of at most 250 characters; unsupported special characters are mentioned but not defined. Approval pending. |
| Supporting evidence | Handoff DR-149; UI-048, UI-265. Product decision attached: which special characters a note may contain (Q-017, Q-022). |
| Enforced at | Client: [`paymentNoteMaxLength` vendor_service_bank_details.dart:16-28](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_service_bank_details.dart#L16-L28). Server: [`MAX_PAYMENT_NOTE_LENGTH` VendorServiceSetupService.kt:76-83](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L76-L83). Column: [`vendor_services` V80__subscription_services_vendor_setup.sql:6-23](../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L6-L23). |
| Implementation behaviour | *Implemented*: optional, at most 500 characters, no character restriction, trimmed. Service form only. Customers see it verbatim on the subscription bank card ([`paymentNote` bank_details_card.dart:60-88](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/bank_details_card.dart#L60-L88)). |
| User-facing behaviour | *Implemented*: input capped at 500 characters; the error text "at most 500 characters" ([`vendor_bank_payment_note_too_long` en.json:2811-2818](../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2811-L2818)) is also bundled in build 19 (SYS-E023). |
| Exceptions | The delivery form has no note. |
| Consistency | Source-derived reading: Inconsistent. The limit is 500, not 250; special characters are not restricted. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E012, SYS-E016, SYS-E017, SYS-E023 |
| Rationale | The limit and the character set are product choices (Q-017). The mismatch is exact in source and in the build 19 strings; the runtime cap was not observed. The note is vendor free text shown to customers, so its content rules belong in the Q-017 answer. |
| Findings | SYS-F009 |

### DR-150 · The vendor setup help includes providing bank transfer details. An entry into the separate bank form is unverified.

| Field | Value |
|---|---|
| Requirement | *Designed*: the vendor setup help mentions providing bank transfer details; whether setup leads into the separate bank form is unverified (DF-004, DF-005; UI-151; Q-010, Q-021). |
| Supporting evidence | Handoff DR-150; DF-004 and DF-005 workbooks. |
| Enforced at | Help text (screen and the unread entries): [`prefix` vendor_service_learn_more_screen.dart:24-26](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L24-L26) and [`vendor_learn_breakfast_point3` en.json:2834-2840](../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L2834-L2840). Inline form: [`BankDetailsForm` service_info_view.dart:258-280](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L258-L280). |
| Implementation behaviour | *Implemented*: the learn-more screen shows only the headline and body for the service type; the translation entries that say customers pay by bank transfer to the vendor's account (`vendor_learn_breakfast_point1` to `point3`) are read by no Dart file, so the help shown does not mention bank details (corrected at the DF-004 integration; DF-004 review). Setup collects bank details inline in the Service info step; it does not open the bank board's form or the delivery *Payment details* screen. |
| User-facing behaviour | *Implemented*: *Continue* stays disabled until the bank details are complete ([`serviceInfoComplete` vendor_service_setup_screen.dart:222](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L222)). |
| Exceptions | — |
| Consistency | Source-derived reading: Partly consistent. The help shown does not mention bank transfer details; the entries that do are not displayed. No entry into a separate bank form exists; the inline form is a second, unsynchronised copy (SYS-F008). |
| Design decision | Pending |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E010, SYS-E012, SYS-E016, SYS-E019 |
| Rationale | Informational here. The decision belongs to DF-004 and DF-005, together with Q-010 and Q-021. |
| Findings | SYS-F008 |

### DR-209 · Bank selection uses a searchable supported list and shows a selected-bank state.

| Field | Value |
|---|---|
| Requirement | *Designed*: a searchable list of supported banks and a selected-bank state. Approval pending. |
| Supporting evidence | Handoff DR-209; UI-048, UI-264. Product decision attached: who maintains the list for each country (Q-017). |
| Enforced at | [`showBankPickerSheet` bank_name_field.dart:272-289](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L272-L289), [`isSelected` bank_name_field.dart:380-419](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L380-L419), [`searchBanks` bank_directory.dart:85-94](../local/source/mobile-codex-release-feedback-20261025/lib/utils/bank_directory.dart#L85-L94), [`findBank` bank_directory.dart:57-75](../local/source/mobile-codex-release-feedback-20261025/lib/utils/bank_directory.dart#L57-L75). |
| Implementation behaviour | *Implemented*: a bottom sheet lists the banks with a search box that matches English and Arabic names. The selected bank is shown in bold with a check mark. A search without a match shows an empty-result message. |
| User-facing behaviour | *Implemented*: Arabic-speaking vendors see Arabic names; the canonical English name is submitted. |
| Exceptions | An empty list opens nothing (DR-213). |
| Consistency | Source-derived reading: Consistent. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E013 |
| Rationale | The pattern is clear and suits a closed list. Who maintains the list (Q-017, CF-025, drafted) does not change how the vendor searches and selects. No build 19 observation exists. |
| Findings | — |

### DR-210 · The bank-list reference instructs storage of the bank ID and refreshes the available list when country changes.

| Field | Value |
|---|---|
| Requirement | *Designed*: store the bank ID; refresh the available list when the country changes. Approval pending. |
| Supporting evidence | Handoff DR-210; UI-048, UI-264. Product decision attached: which system owns bank IDs and refreshes the list after a country change (Q-017). |
| Enforced at | [`JordanBanks` JordanBanks.kt:3-27](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L3-L27), [`listBanks` BankDirectoryController.kt:22-45](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/api/BankDirectoryController.kt#L22-L45), [`_onSetBankDetails` vendor_service_setup_bloc.dart:257-271](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L257-L271), [`ProviderPaymentDetails` DeliveryFlowEntities.kt:104-136](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L104-L136), [`bankIban` VendorService.kt:76-89](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/VendorService.kt#L76-L89). |
| Implementation behaviour | *Implemented*: each bank has a platform code, but the stored value is the canonical English name in `bank_name` (120 characters); the code comment says this was chosen so existing readers need no change. The list covers one country and lives in code; the endpoint takes no country, and the bank widgets have no country field. |
| User-facing behaviour | *Implemented*: no country selector; the list never changes during entry. |
| Exceptions | — |
| Consistency | Source-derived reading: Inconsistent on both points. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E013, SYS-E014, SYS-E016, SYS-E017 |
| Rationale | Whether more than one country is needed is open (Q-017, CF-025). Storing a name works only while names never change: a renamed or removed bank leaves stored names that no longer match, and the vendor's form clears them on the next edit (NS-3). |
| Findings | SYS-F010 |

### DR-211 · The bank board depicts Continue disabled until a bank is selected and the required holder, IBAN and account-number entries are valid.

| Field | Value |
|---|---|
| Requirement | *Designed*: *Continue* is disabled until a bank is selected and the holder, IBAN and account number are valid. The board leaves to a product decision which checks also run on submission and who verifies the account. Approval pending. |
| Supporting evidence | Handoff DR-211; UI-048, UI-265. Product decision attached (Q-017); the verifier is CF-025. |
| Enforced at | Service form: [`bankDetailsComplete` vendor_service_setup_state.dart:136-152](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart#L136-L152), [`serviceInfoComplete` vendor_service_setup_screen.dart:222](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L222). Delivery form: [`onPressed` vendor_payment_details_form.dart:103-112](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_form.dart#L103-L112), [`VendorPaymentDetailsScreen` vendor_payment_details_screen.dart:15-33](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L15-L33). |
| Implementation behaviour | *Implemented*: service setup keeps *Continue* disabled until bank, holder and IBAN are valid and any optional field is valid. The delivery form keeps *Save* always enabled by deliberate choice: the code cites ticket 20/8-FA-004, in which a silently disabled button blocked vendors; pressing it shows every field error. Both servers validate again on submission. Nothing verifies the account. |
| User-facing behaviour | *Implemented*: two different submission patterns for the same data. |
| Exceptions | The account number is optional (DR-148). |
| Consistency | Source-derived reading: Partly consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E011, SYS-E012 |
| Rationale | The board itself defers the submission checks and the verifier (Q-017, CF-025); Q-022 covers the disabled state by subject. The delivery pattern reflects a later ticket and is proposed as the better one (VB-R04). |
| Findings | SYS-F008 |

### DR-212 · The bank-list error state displays Try Again. The loading state uses a separate status.

| Field | Value |
|---|---|
| Requirement | *Designed*: a bank-list error state with *Try Again*; a separate loading status. Approval pending. |
| Supporting evidence | Handoff DR-212; UI-048, UI-266, UI-267. Product decision attached: which retry and recovery behaviour follows a failure (Q-017). |
| Enforced at | [`_loadFromApi` bank_name_field.dart:71-102](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L71-L102), [`bank_picker_load_failed` bank_name_field.dart:183-229](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L183-L229), [`getBanks` alababee_api.dart:767-777](../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L767-L777). |
| Implementation behaviour | *Implemented*: while loading, the bank row shows a spinner and a loading label. On failure it shows an error label and a *Retry* button that reloads; the failure is logged on the device. |
| User-facing behaviour | *Implemented*: the picker cannot open while the list is loading or has failed. |
| Exceptions | — |
| Consistency | Source-derived reading: Consistent. The button reads *Retry* rather than *Try Again*, a wording difference only. |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E013 |
| Rationale | The two states are distinct and recoverable by the vendor. The recovery question attached to the rule is answered by the existing retry; the Q-017 draft does not change it. No build 19 observation exists. |
| Findings | — |

### DR-213 · The board shows separate feedback for a removed bank, a duplicate account and no banks available for the country.

| Field | Value |
|---|---|
| Requirement | *Designed*: separate feedback for a removed bank, a duplicate account and no banks available for the country. Approval pending. |
| Supporting evidence | Handoff DR-213; UI-048. Product decision attached: which recovery path each exception offers (Q-017). |
| Enforced at | [`_reconcileStoredValue` bank_name_field.dart:104-123](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L104-L123), [`_openPicker` bank_name_field.dart:125-135](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L125-L135); server [`updatePaymentDetails` VendorDeliveryService.kt:113-176](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L113-L176), [`findFirstByProviderIdAndIsActiveTrue` DeliveryFlowRepositories.kt:19-21](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/repo/DeliveryFlowRepositories.kt#L19-L21). |
| Implementation behaviour | *Implemented*: removed bank: a stored name no longer in the list is cleared and named in a notice, and the server refuses it. Duplicate account: no check; the repository has only a per-store lookup, and searches found no IBAN lookup anywhere (SYS-E021). No banks for the country: there is no country concept; a successfully loaded empty list is not distinguished, and the row opens nothing. |
| User-facing behaviour | *Implemented*: only the removed-bank notice exists. |
| Exceptions | — |
| Consistency | Source-derived reading: Partly consistent. |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E013, SYS-E021 |
| Rationale | "Duplicate" needs a definition first (Q-017): an owner of several stores may use one account for all of them, while the same IBAN on unrelated vendors is a fraud signal. The empty-list state is a small client change (VB-R04). |
| Findings | SYS-F007 |

### DR-214 · The success example displays a saved account and masked banking identifiers.

| Field | Value |
|---|---|
| Requirement | *Designed*: a success state shows the saved account with masked banking identifiers. Approval pending. |
| Supporting evidence | Handoff DR-214; UI-048, UI-268. Product decision attached: which event permits a saved confirmation and which identifiers stay masked (Q-017). |
| Enforced at | [`_save` vendor_payment_details_screen.dart:126-165](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L126-L165), [`_loadDetails` vendor_payment_details_screen.dart:101-124](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L101-L124); administration [`ibanMasked` VendorDeliveryConfigAdminService.kt:96-100](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt#L96-L100), [`mask` VendorDeliveryConfigAdminService.kt:123-128](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt#L123-L128), [`bankDetailsSummary` SubscriptionAdminQueryService.kt:585-592](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminQueryService.kt#L585-L592). |
| Implementation behaviour | *Implemented*: after a save, a short message confirms and the screen closes; no saved-account summary exists. Reopening shows the full IBAN, holder and CliQ number in editable fields. Masking exists only in the administrative delivery API (IBAN reduced to its last four characters; holder and CliQ in full). The administrative subscription API returns the full IBAN or account number. |
| User-facing behaviour | *Implemented*: a short confirmation message. Customers see full identifiers, which they need to make the transfer. |
| Exceptions | Service setup shows no separate bank confirmation; the wizard moves on. |
| Consistency | Source-derived reading: Inconsistent. |
| Design decision | Notes only |
| Implementation assessment | Confirmed Mismatch |
| Evidence status | Verified |
| Evidence confidence | Medium |
| Evidence IDs | SYS-E009, SYS-E011, SYS-E020, SYS-E021 |
| Rationale | Which event permits the confirmation and which identifiers are masked on which surface are open (Q-017; saved account status in CF-025). The missing success summary is exact in source. |
| Findings | SYS-F011 |

## 4. Screen assessment

Visual claims rest on screenshots only; Figma is unavailable. None of these screens is linked to a flow.

| UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|
| UI-048 | Design 4695:861 | "Add Bank Account": Bank, Account Holder, IBAN, Account Number, Payment Note | Notes only | Unverified | Partially Collected | SYS-E009, SYS-E011, SYS-E012 | Mock reference image; no visual comparison (no screenshot; Figma unavailable). *Implemented*: no single screen carries the board's five fields. The delivery form has bank, holder, IBAN and CliQ; the service form has bank, holder, IBAN, account number and note. The board has no CliQ field. The verdict waits for Q-017 (field set) and Q-022. Source-derived reading: Partly consistent. SYS-F008, SYS-F009. |
| UI-264 | Design 4695:861 | Supported-bank search and selection sheet | Approve | Unverified | Partially Collected | SYS-E009, SYS-E013 | *Implemented*: bottom sheet with English and Arabic search and a checked, bold selected row (DR-052, DR-209). Not observed. Source-derived reading: Consistent. |
| UI-265 | Design 4695:861 | Invalid bank, holder, IBAN, account number or note | Notes only | Unverified | Partially Collected | SYS-E009, SYS-E011, SYS-E012 | *Implemented*: each field has an error, under rules that differ from the board (DR-146 to DR-149). The delivery form shows all errors on *Save*; the service form shows an error once a field has been touched. The verdict waits for the Q-017 rules. Source-derived reading: Partly consistent. SYS-F009. |
| UI-266 | Design 4695:861 | Bank-list loading state | Approve | Unverified | Partially Collected | SYS-E009, SYS-E013 | *Implemented*: spinner and loading label in the bank row (DR-212). Source-derived reading: Consistent. |
| UI-267 | Design 4695:861 | Bank-list error with retry | Approve | Unverified | Partially Collected | SYS-E009, SYS-E013 | *Implemented*: error label and *Retry* button (DR-212). The *Retry* or *Try Again* wording is left to Q-022. Source-derived reading: Consistent. |
| UI-268 | Design 4695:861 | Bank account added confirmation | Notes only | Confirmed Mismatch | Verified | SYS-E009, SYS-E011, SYS-E021 | *Implemented*: a short message and the screen closes; no saved-account card and no masked identifiers (DR-214). Masking choices wait for Q-017 and CF-025. SYS-F011. |

## 5. Technical traceability

| Area | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| Bank board | Figma | Unverified: Figma unavailable (D06); node Design 4695:861 kept | — | — | Mock reference image UI-048 and its regions UI-264 to UI-268 | SYS-E009 |
| Runtime | APK | Not reachable: sign-in and a vendor account are required; RTB-E014 marks the access boundary only | — | — | — | — |
| Runtime | APK | Build 19 library and bundled strings, read-only inspection | — | — | Bank-list and payment-details endpoint paths, the HTTP logger package and 62 bank-related strings are present | SYS-E023 |
| Entry | Flutter | [`vendorDeliveryMenuScreen` vendor_dashboard_screen.dart:88-89](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart#L88-L89) | `vendorDeliveryMenuScreen` | 88-89 | The dashboard opens the Delivery menu | SYS-E010 |
| Entry | Flutter | [`vendorPaymentDetailsScreen` vendor_delivery_menu_screen.dart:49-58](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_menu_screen.dart#L49-L58) | `vendorPaymentDetailsScreen` | 49-58 | *Payment details* tile; the comment ties it to accepting bank-transfer orders | SYS-E010 |
| Entry | Flutter | [`vendorPaymentDetailsScreen` app_router.dart:1378-1381](../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L1378-L1381) | `vendorPaymentDetailsScreen` | 1378-1381 | Route to the delivery form | SYS-E010 |
| Entry | Flutter | [`vendorPaymentDetailsScreen` order_details_screen.dart:73-79](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/order_details_screen.dart#L73-L79) | `vendorPaymentDetailsScreen` | 73-79 | Opens the form after a refused accept and retries the accept | SYS-E010 |
| Entry | Flutter | [`isVendorPaymentDetailsRequired` order_details_bloc.dart:689-692](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/order_details/bloc/order_details_bloc.dart#L689-L692) | `isVendorPaymentDetailsRequired` | 689-692 | The bloc recognises the refusal | SYS-E010 |
| Entry | Flutter | [`isVendorPaymentDetailsRequired` vendor_payment_details_required.dart:13-25](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_payment_details_required.dart#L13-L25) | `isVendorPaymentDetailsRequired` | 13-25 | Status 422 with the error code | SYS-E010 |
| Entry | Backend | [`requireVendorCanBePaid` OrderWorkflowService.kt:82-94](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L82-L94) | `requireVendorCanBePaid` | 82-94 | Accept refused without payable details | SYS-E010 |
| Entry | Backend | [`isBankTransferGate` OrderWorkflowService.kt:120-127](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/service/OrderWorkflowService.kt#L120-L127) | `isBankTransferGate` | 120-127 | The gate applies to bank-transfer orders only | SYS-E010 |
| Entry | Backend | [`VENDOR_PAYMENT_DETAILS_REQUIRED` OrderExceptionHandler.kt:78-95](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/OrderExceptionHandler.kt#L78-L95) | `VENDOR_PAYMENT_DETAILS_REQUIRED` | 78-95 | Maps the refusal to 422 and a code | SYS-E010 |
| Entry | Flutter | [`vendorServiceSetupScreen` vendor_service_apply_screen.dart:60-65](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart#L60-L65) | `vendorServiceSetupScreen` | 60-65 | Service application opens setup | SYS-E010 |
| Entry | Flutter | [`BankDetailsForm` service_info_view.dart:258-280](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart#L258-L280) | `BankDetailsForm` | 258-280 | Inline bank form in the Service info step | SYS-E012 |
| Delivery form | Flutter | [`VendorPaymentDetailsScreen` vendor_payment_details_screen.dart:15-33](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L15-L33) | `VendorPaymentDetailsScreen` | 15-33 | Documented choice: button stays enabled, all errors shown | SYS-E011 |
| Delivery form | Flutter | [`_loadDetails` vendor_payment_details_screen.dart:101-124](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L101-L124) | `_loadDetails` | 101-124 | Full stored values loaded into the fields | SYS-E011 |
| Delivery form | Flutter | [`_save` vendor_payment_details_screen.dart:126-165](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart#L126-L165) | `_save` | 126-165 | Save, short message, close; double-submit guard | SYS-E011 |
| Delivery form | Flutter | [`_Field` vendor_payment_details_form.dart:79-99](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_form.dart#L79-L99) | `_Field` | 79-99 | Fields: bank, holder, IBAN, CliQ | SYS-E011 |
| Delivery form | Flutter | [`onPressed` vendor_payment_details_form.dart:103-112](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_form.dart#L103-L112) | `onPressed` | 103-112 | *Save* always enabled | SYS-E011 |
| Delivery form | Flutter | [`TextField` vendor_payment_details_form.dart:183-211](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_form.dart#L183-L211) | `TextField` | 183-211 | No length limit or input filter | SYS-E011 |
| Delivery form | Flutter | [`_ibanRegExp` vendor_payment_details_validators.dart:20-57](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_payment_details_validators.dart#L20-L57) | `_ibanRegExp` | 20-57 | IBAN shape and checksum, CliQ 5 to 40 | SYS-E011 |
| Delivery form | Flutter | [`vendorPaymentDetailsErrors` vendor_payment_details_validators.dart:108-136](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_payment_details_validators.dart#L108-L136) | `vendorPaymentDetailsErrors` | 108-136 | Destination required; bank and holder required with an IBAN | SYS-E011 |
| Service form | Flutter | [`BankDetailsForm` bank_details_form.dart:10-24](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/bank_details_form.dart#L10-L24) | `BankDetailsForm` | 10-24 | Service bank form (ticket 003-RA-16.8) | SYS-E012 |
| Service form | Flutter | [`_touched` bank_details_form.dart:84-91](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/bank_details_form.dart#L84-L91) | `_touched` | 84-91 | Errors shown after a field is touched | SYS-E012 |
| Service form | Flutter | [`LengthLimitingTextInputFormatter` bank_details_form.dart:190-274](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/bank_details_form.dart#L190-L274) | `LengthLimitingTextInputFormatter` | 190-274 | Input caps: holder 160, IBAN 42, account 42, note 500 | SYS-E012 |
| Service form | Flutter | [`accountNumberMaxLength` vendor_service_bank_details.dart:16-41](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_service_bank_details.dart#L16-L41) | `accountNumberMaxLength` | 16-41 | Holder 2 to 160, account 4 to 34, note 500 | SYS-E012 |
| Service form | Flutter | [`bankAccountHolderErrorKey` vendor_service_bank_details.dart:51-59](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_service_bank_details.dart#L51-L59) | `bankAccountHolderErrorKey` | 51-59 | Holder check: length only | SYS-E012 |
| Service form | Flutter | [`vendorServiceBankDetailsErrorKey` vendor_service_bank_details.dart:81-94](../local/source/mobile-codex-release-feedback-20261025/lib/utils/vendor_service_bank_details.dart#L81-L94) | `vendorServiceBankDetailsErrorKey` | 81-94 | Order of field errors | SYS-E012 |
| Service form | Flutter | [`bankDetailsComplete` vendor_service_setup_state.dart:136-152](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart#L136-L152) | `bankDetailsComplete` | 136-152 | Completeness for *Continue* | SYS-E012 |
| Service form | Flutter | [`serviceInfoComplete` vendor_service_setup_screen.dart:222](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart#L222) | `serviceInfoComplete` | 222 | *Continue* enabled only when complete | SYS-E012 |
| Service form | Flutter | [`_onSetBankDetails` vendor_service_setup_bloc.dart:257-271](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L257-L271) | `_onSetBankDetails` | 257-271 | Bank details held in setup state | SYS-E012 |
| Service form | Flutter | [`BankDetailsDto` vendor_service_setup_bloc.dart:355-363](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart#L355-L363) | `BankDetailsDto` | 355-363 | Bank block always sent | SYS-E012 |
| Service form | Flutter | [`prefix` vendor_service_learn_more_screen.dart:24-26](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart#L24-L26) | `prefix` | 24-26 | Learn-more headline and body keys only; the `_point` entries are not read (DR-150) | SYS-E012 |
| Bank list | Flutter | [`BankNameField` bank_name_field.dart:15-28](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L15-L28) | `BankNameField` | 15-28 | Shared bank widget for both forms | SYS-E013 |
| Bank list | Flutter | [`_loadFromApi` bank_name_field.dart:71-102](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L71-L102) | `_loadFromApi` | 71-102 | Load, error capture, device log | SYS-E013 |
| Bank list | Flutter | [`_reconcileStoredValue` bank_name_field.dart:104-123](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L104-L123) | `_reconcileStoredValue` | 104-123 | Unlisted stored name cleared | SYS-E013 |
| Bank list | Flutter | [`_openPicker` bank_name_field.dart:125-135](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L125-L135) | `_openPicker` | 125-135 | Empty list: nothing opens | SYS-E013 |
| Bank list | Flutter | [`bank_picker_unrecognized` bank_name_field.dart:161-171](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L161-L171) | `bank_picker_unrecognized` | 161-171 | Removed-bank notice | SYS-E013 |
| Bank list | Flutter | [`bank_picker_load_failed` bank_name_field.dart:183-229](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L183-L229) | `bank_picker_load_failed` | 183-229 | Loading row; error row with *Retry* | SYS-E013 |
| Bank list | Flutter | [`showBankPickerSheet` bank_name_field.dart:272-289](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L272-L289) | `showBankPickerSheet` | 272-289 | Bottom-sheet picker | SYS-E013 |
| Bank list | Flutter | [`isSelected` bank_name_field.dart:380-419](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/bank_name_field.dart#L380-L419) | `isSelected` | 380-419 | Selected state; empty search result | SYS-E013 |
| Bank list | Flutter | [`findBank` bank_directory.dart:57-75](../local/source/mobile-codex-release-feedback-20261025/lib/utils/bank_directory.dart#L57-L75) | `findBank` | 57-75 | Client-side matching | SYS-E013 |
| Bank list | Flutter | [`searchBanks` bank_directory.dart:85-94](../local/source/mobile-codex-release-feedback-20261025/lib/utils/bank_directory.dart#L85-L94) | `searchBanks` | 85-94 | Search in English and Arabic | SYS-E013 |
| Bank list | API | [`getBanks` alababee_api.dart:767-777](../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L767-L777) | `getBanks` | 767-777 | Bank list and vendor payment-details calls | SYS-E013 |
| Bank list | Backend | [`JordanBanks` JordanBanks.kt:3-27](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L3-L27) | `JordanBanks` | 3-27 | Closed list; name stored, not code; no IBAN-to-bank check | SYS-E014 |
| Bank list | Backend | [`ALL` JordanBanks.kt:36-61](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L36-L61) | `ALL` | 36-61 | 23 banks of one country | SYS-E014 |
| Bank list | Backend | [`canonicalName` JordanBanks.kt:73-89](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/JordanBanks.kt#L73-L89) | `canonicalName` | 73-89 | Matching and canonical spelling | SYS-E014 |
| Validation | Backend | [`IBAN_SHAPE` BankAccountRules.kt:3-42](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L3-L42) | `IBAN_SHAPE` | 3-42 | Generic ISO shape; normalisation | SYS-E014 |
| Validation | Backend | [`ACCOUNT_NUMBER_LENGTH_RANGE` BankAccountRules.kt:27-52](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L27-L52) | `ACCOUNT_NUMBER_LENGTH_RANGE` | 27-52 | Account 4 to 34 digits; CliQ 5 to 40 | SYS-E014 |
| Validation | Backend | [`mod97` BankAccountRules.kt:54-67](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/BankAccountRules.kt#L54-L67) | `mod97` | 54-67 | Checksum | SYS-E014 |
| Bank list | Backend | [`listBanks` BankDirectoryController.kt:22-45](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/payments/api/BankDirectoryController.kt#L22-L45) | `listBanks` | 22-45 | Authenticated list endpoint; no country parameter | SYS-E014 |
| Delivery API | Backend | [`VendorDeliveryController` OrderDeliveryFlowControllers.kt:262-270](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L262-L270) | `VendorDeliveryController` | 262-270 | Vendor delivery controller | SYS-E015 |
| Delivery API | Backend | [`updatePaymentDetails` OrderDeliveryFlowControllers.kt:349-371](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L349-L371) | `updatePaymentDetails` | 349-371 | Read and update endpoints, signed-in vendor | SYS-E015 |
| Delivery API | Backend | [`getPaymentDetails` VendorDeliveryService.kt:97-111](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L97-L111) | `getPaymentDetails` | 97-111 | Returns full stored values to the vendor | SYS-E015 |
| Delivery API | Backend | [`updatePaymentDetails` VendorDeliveryService.kt:113-176](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L113-L176) | `updatePaymentDetails` | 113-176 | Validation; in-place overwrite; no history or notice | SYS-E015 |
| Delivery API | Backend | [`requireProvider` VendorDeliveryService.kt:527-529](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/VendorDeliveryService.kt#L527-L529) | `requireProvider` | 527-529 | Store resolved from the signed-in user | SYS-E015 |
| Delivery API | Backend | [`findByUserId` ProviderOwnershipOperations.kt:28-42](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/shops/repo/provider/ProviderOwnershipOperations.kt#L28-L42) | `findByUserId` | 28-42 | Active store only if owned | SYS-E015 |
| Delivery API | Backend | [`ProviderPaymentDetailsDto` DeliveryFlowDtos.kt:86-92](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/dto/DeliveryFlowDtos.kt#L86-L92) | `ProviderPaymentDetailsDto` | 86-92 | No size constraints | SYS-E015 |
| Delivery API | Backend | [`anyRequest` SecurityConfig.kt:228-231](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L228-L231) | `anyRequest` | 228-231 | Administrative paths need the admin role; the rest need sign-in | SYS-E015 |
| Service API | Backend | [`updateService` VendorSubscriptionServiceController.kt:31-73](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/VendorSubscriptionServiceController.kt#L31-L73) | `updateService` | 31-73 | Signed-in vendor endpoints | SYS-E016 |
| Service API | Backend | [`resolveArgument` CurrentUserIdArgumentResolver.kt:13-37](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/CurrentUserIdArgumentResolver.kt#L13-L37) | `resolveArgument` | 13-37 | User taken from the token, not from a header | SYS-E016 |
| Service API | API | [`updateVendorSubscriptionService` alababee_api.dart:1479-1496](../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L1479-L1496) | `updateVendorSubscriptionService` | 1479-1496 | The app also sends a user-ID header that the server ignores | SYS-E016 |
| Service API | Backend | [`MAX_PAYMENT_NOTE_LENGTH` VendorServiceSetupService.kt:76-83](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L76-L83) | `MAX_PAYMENT_NOTE_LENGTH` | 76-83 | Holder 2 to 160; note 500 | SYS-E016 |
| Service API | Backend | [`requireBankDetails` VendorServiceSetupService.kt:122-125](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L122-L125) | `requireBankDetails` | 122-125 | Bank details required on create | SYS-E016 |
| Service API | Backend | [`normalizedBankDetails` VendorServiceSetupService.kt:160-179](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L160-L179) | `normalizedBankDetails` | 160-179 | Update replaces the bank columns when sent | SYS-E016 |
| Service API | Backend | [`bankDetailsProblems` VendorServiceSetupService.kt:482-536](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L482-L536) | `bankDetailsProblems` | 482-536 | Server field rules | SYS-E016 |
| Service API | Backend | [`normalizedBankDetails` VendorServiceSetupService.kt:538-556](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/VendorServiceSetupService.kt#L538-L556) | `normalizedBankDetails` | 538-556 | Stored form of each value | SYS-E016 |
| Service API | Backend | [`BankDetailsUpsert` VendorServiceDtos.kt:18-24](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/api/dto/VendorServiceDtos.kt#L18-L24) | `BankDetailsUpsert` | 18-24 | No validation annotations | SYS-E016 |
| Service API | Backend | [`bankDetails` SubscriptionServiceMappers.kt:353](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L353) | `bankDetails` | 353 | Vendor service response carries full bank details | SYS-E016 |
| Storage | Backend | [`ProviderPaymentDetails` DeliveryFlowEntities.kt:104-136](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L104-L136) | `ProviderPaymentDetails` | 104-136 | Plain text columns; no converter | SYS-E017 |
| Storage | Backend | [`isPayable` DeliveryFlowEntities.kt:138-145](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L138-L145) | `isPayable` | 138-145 | Payable when an IBAN or CliQ exists | SYS-E017 |
| Storage | Backend | [`bankIban` VendorService.kt:76-89](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/domain/VendorService.kt#L76-L89) | `bankIban` | 76-89 | Service bank columns | SYS-E017 |
| Storage | Backend | [`findFirstByProviderIdAndIsActiveTrue` DeliveryFlowRepositories.kt:19-21](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/repo/DeliveryFlowRepositories.kt#L19-L21) | `findFirstByProviderIdAndIsActiveTrue` | 19-21 | Only lookup: per store | SYS-E017 |
| Storage | DB | [`provider_payment_details` V96__delivery_flow_enhancement.sql:26-40](../local/source/3lababee-new/src/main/resources/db/migration/V96__delivery_flow_enhancement.sql#L26-L40) | `provider_payment_details` | 26-40 | VARCHAR columns; one active row per store; no history or editor column | SYS-E017 |
| Storage | DB | [`vendor_services` V80__subscription_services_vendor_setup.sql:6-23](../local/source/3lababee-new/src/main/resources/db/migration/V80__subscription_services_vendor_setup.sql#L6-L23) | `vendor_services` | 6-23 | Bank columns per service; note 500 | SYS-E017 |
| Customer | Backend | [`paymentInstructions` OrderDeliveryFlowControllers.kt:56-65](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt#L56-L65) | `paymentInstructions` | 56-65 | Customer payment-instructions endpoint | SYS-E018 |
| Customer | Backend | [`paymentInstructions` OrderPaymentGateService.kt:56-89](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L56-L89) | `paymentInstructions` | 56-89 | Owner, bank transfer and accepted state required; live read | SYS-E018 |
| Customer | Backend | [`authorizeOrderOwner` OrderPaymentGateService.kt:235-238](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L235-L238) | `authorizeOrderOwner` | 235-238 | Owner check; administrators bypass it | SYS-E018 |
| Customer | Backend | [`referenceNote` OrderPaymentGateService.kt:263-268](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L263-L268) | `referenceNote` | 263-268 | Transfer reference built from the order number | SYS-E018 |
| Customer | Backend | [`confirm` OrderPaymentGateService.kt:165-175](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/service/OrderPaymentGateService.kt#L165-L175) | `confirm` | 165-175 | The vendor confirms the proof | SYS-E018 |
| Customer | Backend | [`OrderPaymentProof` DeliveryFlowEntities.kt:147-181](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/domain/DeliveryFlowEntities.kt#L147-L181) | `OrderPaymentProof` | 147-181 | No copy of the destination shown | SYS-E018 |
| Customer | Backend | [`bankDetails` SubscriptionServiceMappers.kt:245-251](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L245-L251) | `bankDetails` | 245-251 | Subscription bank details mapping | SYS-E018 |
| Customer | Backend | [`bankDetailsIfPayable` SubscriptionServiceMappers.kt:591-599](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/mapper/SubscriptionServiceMappers.kt#L591-L599) | `bankDetailsIfPayable` | 591-599 | Shown only while payment is required or being verified | SYS-E018 |
| Customer | Backend | [`bankDetailsIfPayable` SubscriptionRequestService.kt:166-170](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionRequestService.kt#L166-L170) | `bankDetailsIfPayable` | 166-170 | Subscription owner only | SYS-E018 |
| Customer | API | [`getOrderPaymentInstructions` alababee_api.dart:483-485](../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L483-L485) | `getOrderPaymentInstructions` | 483-485 | Client call | SYS-E019 |
| Customer | Flutter | [`getOrderPaymentInstructions` order_payment_screen.dart:79-93](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L79-L93) | `getOrderPaymentInstructions` | 79-93 | Loaded when the page opens | SYS-E019 |
| Customer | Flutter | [`_paymentInformationCard` order_payment_screen.dart:396-447](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L396-L447) | `_paymentInformationCard` | 396-447 | Full bank, holder, IBAN, CliQ, reference | SYS-E019 |
| Customer | Flutter | [`_missingPaymentDetailsNotice` order_payment_screen.dart:449-452](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/order_payment_screen.dart#L449-L452) | `_missingPaymentDetailsNotice` | 449-452 | Notice when no destination exists | SYS-E019 |
| Customer | Flutter | [`BankDetailsCard` bank_details_card.dart:10-27](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/bank_details_card.dart#L10-L27) | `BankDetailsCard` | 10-27 | Subscription bank card with copy actions | SYS-E019 |
| Customer | Flutter | [`paymentNote` bank_details_card.dart:60-88](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/widgets/bank_details_card.dart#L60-L88) | `paymentNote` | 60-88 | Bank, holder, IBAN, account number, note shown | SYS-E019 |
| Customer | Flutter | [`BankDetailsCard` subscription_detail_screen.dart:296-299](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart#L296-L299) | `BankDetailsCard` | 296-299 | Card placed on the subscription detail (UI-013 context) | SYS-E019 |
| Customer | Flutter | [`df_cliq_sub` choose_payment_method_screen.dart:137-144](../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart#L137-L144) | `df_cliq_sub` | 137-144 | One merged *CliQ / Bank Transfer* option (UI-056 context) | SYS-E019 |
| Customer | Flutter | [`df_cliq_sub` en.json:612-615](../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L612-L615) | `df_cliq_sub` | 612-615 | "Transfer the payment directly to the vendor" | SYS-E019 |
| Customer | Flutter | [`df_payment_details_intro` en.json:719-724](../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L719-L724) | `df_payment_details_intro` | 719-724 | Vendor form introduction copy | SYS-E019 |
| Administration | Backend | [`listVendorSettings` DeliveryAdminController.kt:256-274](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/api/DeliveryAdminController.kt#L256-L274) | `listVendorSettings` | 256-274 | Admin vendor settings list | SYS-E020 |
| Administration | Backend | [`update` VendorDeliveryConfigAdminService.kt:61-75](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt#L61-L75) | `update` | 61-75 | Admin can edit delivery settings only, not payment details | SYS-E020 |
| Administration | Backend | [`ibanMasked` VendorDeliveryConfigAdminService.kt:96-100](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt#L96-L100) | `ibanMasked` | 96-100 | Readiness, masked IBAN; holder and CliQ in full | SYS-E020 |
| Administration | Backend | [`mask` VendorDeliveryConfigAdminService.kt:123-128](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt#L123-L128) | `mask` | 123-128 | Last four characters visible | SYS-E020 |
| Administration | Backend | [`bankDetailsSummary` SubscriptionAdminQueryService.kt:585-592](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/subscriptionservices/service/SubscriptionAdminQueryService.kt#L585-L592) | `bankDetailsSummary` | 585-592 | Bank name and full IBAN or account number | SYS-E020 |
| Administration | Backend | [`AdminPlatformPaymentDetailsController` AdminPlatformPaymentDetailsController.kt:22-33](../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/settings/payment/api/AdminPlatformPaymentDetailsController.kt#L22-L33) | `AdminPlatformPaymentDetailsController` | 22-33 | Company's own account, admin only | SYS-E020 |
| Administration | DB | [`platform_payment_details` V158__locker_request_payment.sql:3-8](../local/source/3lababee-new/src/main/resources/db/migration/V158__locker_request_payment.sql#L3-L8) | `platform_payment_details` | 3-8 | Lockers are paid to the company | SYS-E020 |
| Administration | DB | [`platform_payment_details` V158__locker_request_payment.sql:55-66](../local/source/3lababee-new/src/main/resources/db/migration/V158__locker_request_payment.sql#L55-L66) | `platform_payment_details` | 55-66 | Company table records who changed it | SYS-E020 |
| Logging | Flutter | [`PrettyDioLogger` network_module.dart:23-35](../local/source/mobile-codex-release-feedback-20261025/lib/application/di/network_module.dart#L23-L35) | `PrettyDioLogger` | 23-35 | HTTP logger set to log headers and bodies, no build-mode condition | SYS-E021 |
| Administration | CMS | Recorded search of the CMS snapshot: no page, component or route for vendor bank details | — | — | No operator tool (SYS-F004) | SYS-E022 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the area serve its commercial purpose and protect revenue, cost, trust and legal position? | *Implemented*: customers pay vendors directly for orders, gifts and subscriptions; the platform does not hold that money. The closed bank list and the IBAN checksum reduce honest mistakes. The trust exposure is the destination itself: the vendor account, or anyone who controls it, can redirect future customer transfers at once and silently, and the platform keeps no record of which account a customer was shown. | SYS-E015, SYS-E018, SYS-E021 | SYS-F007, VB-R02 |
| B. Product | Is the area complete and coherent with the flows that use it and with product decisions? | One business object, the payout account, is captured by two forms into two records with different field sets. CliQ exists in the delivery form and in the customer option *CliQ / Bank Transfer*, but not on the board or in subscription setup; the board's account number and note exist only in subscription setup. Q-017 needs one field set. | SYS-E011, SYS-E012, SYS-E019 | SYS-F008, VB-R01 |
| C. UI/UX | Can the vendor complete it clearly, accessibly and without avoidable effort or error? | The picker, search, loading and retry are complete and bilingual. The two forms submit differently (always enabled against disabled until valid). There is no confirmation of what was saved, no empty-list message, and the holder field accepts digits. | SYS-E011, SYS-E012, SYS-E013 | SYS-F009, SYS-F011, VB-R04 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | *Implemented*: server validation mirrors the client and normalises values; every vendor endpoint takes the user from the token and the store from ownership; customers can read bank details only for their own payable order or subscription. Weaknesses: no length check on the delivery holder against a 120-character column; the bank stored by name; no history or editor columns; plain VARCHAR storage (encryption at rest unverified); an HTTP logger configured for headers and bodies with no build-mode condition (whether it prints in release builds is unverified). Transport exposure is covered by SYS-F001 and SYS-F002 and is not counted again. | SYS-E015, SYS-E016, SYS-E017, SYS-E018, SYS-E021 | SYS-F009, SYS-F010, SYS-F001, SYS-F002 |
| E. Operational | Can operations, support and vendors run, monitor and recover it? | Operations cannot see, verify or correct vendor bank details from the CMS snapshot. The administrative delivery API reads readiness and a masked IBAN but cannot edit; the administrative subscription API returns the full IBAN. Adding a bank needs a deployment. Code comments say meaningless bank names reached customers before the closed list; whether stored records still hold such values is unverified. | SYS-E014, SYS-E020, SYS-E022 | SYS-F004, SYS-F007, VB-R03 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | *Proposed*: one payout profile per store, used by every payment surface, with a change history, a vendor notice for each change, and a verification status set by operations if the business chooses verification. | SYS-E017, SYS-E021 | VB-R01, VB-R02 |

## 7. Negative scenarios

| Scenario | Rule | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 Bank list fails to load | DR-212 | Network | Source-derived | *Designed*: error state with *Try Again* | Error label and *Retry*; the picker stays closed until a reload succeeds | Partially Collected | SYS-E013 | — |
| NS-2 Bank list loads empty | DR-213 | Data | Source-derived | *Designed*: "no banks available" feedback | No distinct state; the row opens nothing | Partially Collected | SYS-E013 | — (VB-R04) |
| NS-3 Stored bank no longer listed | DR-213 | Data | Source-derived | *Designed*: removed-bank feedback | The stored name is cleared and named in a notice; the server refuses the old name | Partially Collected | SYS-E013, SYS-E015 | — |
| NS-4 Same IBAN saved by unrelated vendors | DR-213 | Fraud | Source-derived | *Designed*: duplicate-account feedback | Accepted; no lookup by IBAN exists | Verified | SYS-E017, SYS-E021 | SYS-F007 |
| NS-5 IBAN typed with spaces or lower case | DR-147 | Validation | Source-derived | *Designed*: no spaces, upper case | Spaces removed and letters upper-cased by client and server | Partially Collected | SYS-E011, SYS-E014 | — |
| NS-6 Checksum-valid foreign IBAN | DR-147 | Validation | Source-derived | *Designed*: country-specific format and length | Accepted: only the generic ISO shape and checksum are checked | Partially Collected | SYS-E014 | SYS-F009 |
| NS-7 Holder name with digits or two characters | DR-146 | Validation | Source-derived | *Designed*: letters and spaces, at least three characters | Accepted by both forms and both servers | Verified | SYS-E011, SYS-E012, SYS-E015, SYS-E016 | SYS-F009 |
| NS-8 Delivery holder name over 120 characters | DR-146 | Validation | Source-derived | *Proposed*: a field error | No check in the app or the service; the column holds 120 characters, so the save is expected to fail with a generic error (runtime outcome not observed) | Partially Collected | SYS-E011, SYS-E015, SYS-E017 | SYS-F009 |
| NS-9 Payment note of 251 to 500 characters | DR-149 | Validation | Source-derived | *Designed*: at most 250 | Accepted | Verified | SYS-E012, SYS-E016, SYS-E023 | SYS-F009 |
| NS-10 Vendor changes the account while a customer still has to pay | — | Concurrency | Source-derived | *Proposed*: change recorded, vendor notified, the destination shown kept with the proof | Customers see the new account at their next page load; no history, notice or destination copy | Verified | SYS-E015, SYS-E018, SYS-E021 | SYS-F007 |
| NS-11 Vendor accepts a bank-transfer order without details | — | Validation | Source-derived | *Implemented (declared in the code)*: accept refused until a destination exists | Refused with 422 and a code; the app opens the form and retries after a save | Partially Collected | SYS-E010 | — |
| NS-12 Vendor updates only one of the two forms | DR-150 | Data | Source-derived | *Proposed*: one payout profile for every surface | The other record keeps the old values; customers of that surface see them | Verified | SYS-E015, SYS-E016, SYS-E017 | SYS-F008 |
| NS-13 Another user requests a vendor's bank details | — | Permission | Source-derived | *Proposed*: only the vendor, the paying customer and authorised administrators | Vendor endpoints use the token's user and the owned store; customers only for their own payable order or subscription; administrators bypass the owner check | Partially Collected | SYS-E015, SYS-E016, SYS-E018 | — |
| NS-14 Double tap on *Save* | — | Concurrency | Source-derived | *Proposed*: one save | A saving flag blocks a second submit; the server overwrite is repeatable | Partially Collected | SYS-E011, SYS-E015 | — |

## 8. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| SYS-E009 | Handoff records | Design | `local/handoff/BUSINESS_RULES.md`: DR-052, DR-146 to DR-150, DR-209 to DR-214, CF-025, Q-017, Q-022; `local/handoff/SCREEN_INDEX.md`: UI-013, UI-048, UI-056, UI-264 to UI-268 (node Design 4695:861) | 2026-12-23 | Yes | All rules and screens of the area, CF-025, Q-017, Q-022 |
| SYS-E010 | Source citation and search | Flutter, Backend | Mobile snapshot: `lib/presentation/screens/vendor_flow/vendor_dashboard/vendor_dashboard_screen.dart:88-89`; `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_delivery_menu_screen.dart:49-58`; `lib/presentation/screens/order_details/order_details_screen.dart:73-79`; `lib/presentation/screens/order_details/bloc/order_details_bloc.dart:689-692`; `lib/utils/vendor_payment_details_required.dart:13-25`; `lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_apply_screen.dart:60-65`; `lib/application/app_router.dart:1378-1381`. Backend root: `main/order/service/OrderWorkflowService.kt:82-94, 120-127`; `main/globalExceptions/OrderExceptionHandler.kt:78-95`. Search: no bank or IBAN field in vendor registration, profile completion, profile update or vendor settings, and none in the backend shops package; the delivery form and the service bank form are opened only from the Delivery menu, order details and the Service info step. | 2026-12-23 | Yes | DR-150, NS-11, SYS-F008 |
| SYS-E011 | Source citation | Flutter | Mobile snapshot: `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_screen.dart:15-33, 101-124, 126-165`; `lib/presentation/screens/vendor_flow/vendor_delivery/vendor_payment_details_form.dart:79-99, 103-112, 183-211`; `lib/utils/vendor_payment_details_validators.dart:20-57, 108-136` | 2026-12-23 | Yes | DR-146, DR-147, DR-211, DR-214, UI-048, UI-265, UI-268, SYS-F008, SYS-F009, SYS-F011 |
| SYS-E012 | Source citation | Flutter | Mobile snapshot: `lib/presentation/screens/vendor_flow/vendor_services/setup/views/service_info_view.dart:258-280`; `lib/presentation/screens/vendor_flow/vendor_services/setup/widgets/bank_details_form.dart:10-24, 84-91, 190-274`; `lib/utils/vendor_service_bank_details.dart:16-41, 51-59, 81-94`; `lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_state.dart:136-152`; `lib/presentation/screens/vendor_flow/vendor_services/setup/vendor_service_setup_screen.dart:222`; `lib/presentation/screens/vendor_flow/vendor_services/setup/bloc/vendor_service_setup_bloc.dart:257-271, 355-363`; `lib/presentation/screens/vendor_flow/vendor_services/apply/vendor_service_learn_more_screen.dart:24-26` | 2026-12-23 | Yes | DR-146 to DR-150, DR-211, UI-048, UI-265, SYS-F008, SYS-F009 |
| SYS-E013 | Source citation | Flutter | Mobile snapshot: `lib/presentation/widgets/bank_name_field.dart:15-28, 71-102, 104-123, 125-135, 161-171, 183-229, 272-289, 380-419`; `lib/utils/bank_directory.dart:57-75, 85-94`; `lib/data/api_services/alababee_api.dart:767-777` | 2026-12-23 | Yes | DR-052, DR-209, DR-210, DR-212, DR-213, UI-264, UI-266, UI-267, SYS-F010 |
| SYS-E014 | Source citation | Backend | Backend root: `main/payments/JordanBanks.kt:3-27, 36-61, 73-89`; `main/payments/BankAccountRules.kt:3-67`; `main/payments/api/BankDirectoryController.kt:22-45` | 2026-12-23 | Yes: bank names in code comments not reproduced | DR-052, DR-147, DR-148, DR-210, SYS-F009, SYS-F010 |
| SYS-E015 | Source citation | Backend | Backend root: `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:262-270, 349-371`; `main/order/deliveryflow/service/VendorDeliveryService.kt:97-176, 527-529`; `main/order/deliveryflow/dto/DeliveryFlowDtos.kt:86-92`; `main/config/SecurityConfig.kt:228-231`; `main/shops/repo/provider/ProviderOwnershipOperations.kt:28-42` | 2026-12-23 | Yes | DR-052, DR-146, NS-13, SYS-F007, SYS-F008, SYS-F009 |
| SYS-E016 | Source citation | Backend, API | Backend root: `main/subscriptionservices/api/VendorSubscriptionServiceController.kt:31-73`; `main/config/CurrentUserIdArgumentResolver.kt:13-37`; `main/subscriptionservices/service/VendorServiceSetupService.kt:76-83, 122-125, 160-179, 482-556`; `main/subscriptionservices/api/dto/VendorServiceDtos.kt:18-24`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:353`. Mobile snapshot: `lib/data/api_services/alababee_api.dart:1479-1496` | 2026-12-23 | Yes | DR-052, DR-146, DR-148, DR-149, DR-150, DR-210, SYS-F007, SYS-F008, SYS-F009 |
| SYS-E017 | Source citation and search | Backend, DB | Backend root: `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:104-145`; `main/subscriptionservices/domain/VendorService.kt:76-89`; `main/order/deliveryflow/repo/DeliveryFlowRepositories.kt:19-21`. Resources root: `db/migration/V96__delivery_flow_enhancement.sql:26-40`; `db/migration/V80__subscription_services_vendor_setup.sql:6-23`. Search: no later migration alters these bank columns; no attribute converter or encryption applies to them (encryption code exists only for mail settings and locker access). | 2026-12-23 | Yes | DR-146, DR-149, DR-210, SYS-F007, SYS-F008, SYS-F009, SYS-F010 |
| SYS-E018 | Source citation | Backend | Backend root: `main/order/deliveryflow/service/OrderPaymentGateService.kt:56-89, 165-175, 235-238, 263-268`; `main/order/deliveryflow/api/OrderDeliveryFlowControllers.kt:56-65`; `main/order/deliveryflow/domain/DeliveryFlowEntities.kt:147-181`; `main/subscriptionservices/mapper/SubscriptionServiceMappers.kt:245-251, 591-599`; `main/subscriptionservices/service/SubscriptionRequestService.kt:166-170` | 2026-12-23 | Yes | UI-013 and UI-056 (context), NS-10, NS-13, SYS-F007 |
| SYS-E019 | Source citation | Flutter | Mobile snapshot: `lib/data/api_services/alababee_api.dart:483-485`; `lib/presentation/screens/checkout_flow/order_payment_screen.dart:79-93, 396-452`; `lib/presentation/screens/services_flow/subscription_detail/widgets/bank_details_card.dart:10-27, 60-88`; `lib/presentation/screens/services_flow/subscription_detail/subscription_detail_screen.dart:296-299`; `lib/presentation/screens/checkout_flow/choose_payment_method_screen.dart:137-144`; `assets/translations/en.json:612-615, 719-724, 2811-2818, 2834-2840` | 2026-12-23 | Yes | DR-149, DR-150, UI-013 and UI-056 (context) |
| SYS-E020 | Source citation | Backend, DB | Backend root: `main/order/deliveryflow/admin/api/DeliveryAdminController.kt:256-274`; `main/order/deliveryflow/admin/service/VendorDeliveryConfigAdminService.kt:61-75, 96-100, 123-128`; `main/subscriptionservices/service/SubscriptionAdminQueryService.kt:585-592`; `main/settings/payment/api/AdminPlatformPaymentDetailsController.kt:22-33`. Resources root: `db/migration/V158__locker_request_payment.sql:3-8, 55-66` | 2026-12-23 | Yes | DR-214, UI-268, SYS-F007, SYS-F011 |
| SYS-E021 | Search record and source citation | Backend, Flutter | Layers: backend main source and mobile `lib`. Terms: logger and log calls near bank fields; audit, history, `updatedBy`, `updated_by`, verified, verification and status on the two bank tables; `findByIban`, `existsByIban`, duplicate; mask and obscure in the vendor bank files; country in the bank widget and directory. Results: the backend logs no bank field; no audit, history, verification, notification or duplicate check exists for vendor bank details; masking exists only in `VendorDeliveryConfigAdminService`; the bank widgets have no country concept. Mobile snapshot: `lib/application/di/network_module.dart:23-35` (HTTP logger set to log request and response headers and bodies). | 2026-12-23 | Yes | DR-213, DR-214, NS-4, NS-10, SYS-F007, SYS-F011 |
| SYS-E022 | Recorded CMS search | CMS | CMS snapshot: 288 files outside `node_modules` (lock and build-info files excluded) in `src`, `docs`, `public`, `kubernetes` and the root. Terms: iban, bank, bankName, bank_name, cliq, payout, payment-details, paymentDetails, vendor-settings, vendorSettings, accountName, account_name, account holder, accountHolder, settlement, subscription-services. Result: no match; `admin/delivery` appears only as the prefix of the delivery-ratings service. Repeats `review_matrix.csv` row 1955 (layer `cms`, status `missing`). | 2026-12-23 | Yes | SYS-F004, SYS-F007 |
| SYS-E023 | Binary inspection of build 19 (read-only, output not saved) | APK | `local/originals/alababee-1.0.0-19-release.apk`: the strings of `lib/x86_64/libapp.so` include the bank-list and payment-details endpoint paths and the HTTP logger package; the bundled `assets/flutter_assets/assets/translations/en.json` holds 62 bank-related keys whose texts match the source (500-character note, 4-to-34-digit account number, saved message, picker states). | 2026-12-23 | Yes: no values recorded | DR-148, DR-149, SYS-F009 |

## 9. Questions and conflicts

| Q / CF | Where it arises (DR, UI) | Effect on this area's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| CF-025 | Bank board as a whole: who supplies the list (DR-052, DR-209, DR-210), who verifies (DR-211, DR-213), saved account status (DR-214); UI-048, UI-268 | Keeps DR-211, DR-213 and DR-214 at *Notes only*; defines the expected behaviour behind SYS-F007 and SYS-F010 | [CF-025](QUESTIONS_AND_CONFLICTS.md#cf-025) | Drafted |
| Q-017 | All eleven unlinked rules (each carries a Q-017 product decision); UI-048, UI-265 | Keeps DR-146 to DR-149, DR-210, DR-211, DR-213 and DR-214 at *Notes only*; shown not to affect DR-052, DR-209 and DR-212 | [Q-017](QUESTIONS_AND_CONFLICTS.md#q-017) | Drafted |
| Q-022 | Formally DR-052 and DR-146 to DR-149 through UI-048; by subject (states, overlays, destinations) also UI-264 to UI-268 | Wording of UI-267, the empty and success states (DR-213, DR-214, UI-268) and the submission pattern (DR-211) | [Q-022](QUESTIONS_AND_CONFLICTS.md#q-022) | Drafted |

## 10. Findings

Defined in [SHARED_FINDINGS.md](SHARED_FINDINGS.md); listed here.

| Finding | Title | Severity (proposed) | Rules and screens |
|---|---|---|---|
| SYS-F007 | Changes to a vendor's payout account take effect for customers at once, with no verification, audit trail or notice | High | DR-211, DR-213, DR-214; UI-048, UI-268; CF-025, Q-017 |
| SYS-F008 | Bank details are collected in two unsynchronised places with different field sets | High | DR-150, DR-211; UI-048, UI-265 |
| SYS-F009 | Bank field rules differ from the bank board | Medium | DR-146, DR-147, DR-148, DR-149; UI-265 |
| SYS-F010 | The bank list is a single-country code constant and the stored value is the bank's name, not its ID | Low | DR-210; UI-264 |
| SYS-F011 | Saved-account confirmation and masking of banking identifiers are not implemented consistently | Low | DR-214; UI-268 |

**Sprint 9 consolidation.** Both bank forms have now been seen in their flows, as the plan requires (IL-11). The flow reviews confirm the findings above and add no new Vendor banking finding:

- Order acceptance ([DF-009](DF-009/REVIEW.md)): accepting a bank-transfer order requires payable bank details, otherwise the app opens the delivery *Payment details* form and retries. The gate checks presence, not verification (SYS-F007).
- Service setup ([DF-004](DF-004/REVIEW.md), [DF-005](DF-005/REVIEW.md)): the setup wizard sends the whole bank block on every page-1 *Continue* and on every service edit, and the server overwrites the stored account at once, so any service edit can change the account customers pay into (SYS-F007, SYS-F008). The learn-more help shows only a headline and body; its `_point` entries, which mention bank transfer, are not read by any screen (DR-150, corrected at the DF-004 and DF-005 integrations).
- Customer payment ([DF-001](DF-001/REVIEW.md), [DF-002](DF-002/REVIEW.md), [DF-007](DF-007/REVIEW.md), [DF-008](DF-008/REVIEW.md), [DF-020](DF-020/REVIEW.md)): the subscription detail serves the service's live bank details while payment is required or under verification, and the order payment page reads the store's live row, so an account change after acceptance redirects a pending transfer (SYS-F007).
- Money outcomes: paid subscription requests can expire during proof review without a refund record ([DF-001-F001](DF-001/REVIEW.md#12-findings)), and the order flows have the matching receipt-window finding (DF-008-F001). Neither is a bank-details defect; both are instances of [SYS-F024](SHARED_FINDINGS.md#sys-f024--receipt-outcomes-do-not-govern-the-payment-window-so-a-customer-who-has-paid-can-lose-the-order-or-subscription), recorded at the sprint 9 consolidation.
- Shared answers: Q-017 and CF-025 remain the bank-specific records; no flow context changes them. The payment-outcome questions that touch the transfer (Q-002, Q-003) were reconciled across the order and subscription flows in sprint 8, and the receipt screens and wording are requested from the design owner under Q-019.

## 11. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| VB-R01 | B. Product | Requires Product Decision | *Proposed*: one payout profile per store, used by order and subscription payment alike, with one field set (bank from the list, holder, IBAN, optional CliQ) | Two records with different fields (SYS-E011, SYS-E012, SYS-E017); SYS-F008; [Q-017](QUESTIONS_AND_CONFLICTS.md#q-017) | Yes |
| VB-R02 | A. Business | Requires Product Decision | *Proposed*: decide who verifies payout accounts; as a minimum, keep a change history, notify the vendor of each change and keep the destination shown with each transfer proof | Silent, unrecorded changes (SYS-E017, SYS-E018, SYS-E021); SYS-F007; [CF-025](QUESTIONS_AND_CONFLICTS.md#cf-025) | Yes |
| VB-R03 | E. Operational | Clarify | *Proposed*: the data owner runs a read-only quality check of stored bank and holder names, because code comments state that meaningless names reached customers before the closed list | SYS-E014, SYS-E015 | No |
| VB-R04 | C. UI/UX | Clarify | *Proposed*: the board specifies an enabled button with visible errors (the delivery pattern), an empty-list state, a masked saved-account summary, and the *Retry* or *Try Again* wording | SYS-E011, SYS-E013; [Q-022](QUESTIONS_AND_CONFLICTS.md#q-022) | Yes |

## 12. Proposed decisions

The rule-library items of the area (unlinked rules), once each; values equal those in section 3. DR-150 is decided within DF-004 and DF-005. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in the consolidated export [Mahmoud-Hamam-Final-Reviews.json](../submissions/Mahmoud-Hamam-Final-Reviews.json).

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| `DR-052` | Approve | Unverified | Partially Collected | SYS-E009, SYS-E013, SYS-E014, SYS-E015, SYS-E016 | Closed bank list enforced by the picker and both servers (source, build 16). Not observed in build 19. |
| `DR-146` | Notes only | Confirmed Mismatch | Verified | SYS-E009, SYS-E011, SYS-E012, SYS-E015, SYS-E016, SYS-E017 | Holder: 2 to 160 characters of any kind (services); no length or character rule (delivery). Board: letters and spaces, minimum 3. Company names need a Q-017 answer. |
| `DR-147` | Notes only | Unverified | Partially Collected | SYS-E009, SYS-E011, SYS-E012, SYS-E014 | IBAN normalised and checked for ISO shape and checksum; no country-specific length. Country scope open (Q-017). |
| `DR-148` | Notes only | Unverified | Partially Collected | SYS-E009, SYS-E012, SYS-E014, SYS-E016, SYS-E023 | Account number optional, 4 to 34 digits for every bank, services form only. Per-bank limits need data (Q-017). |
| `DR-149` | Notes only | Confirmed Mismatch | Verified | SYS-E009, SYS-E012, SYS-E016, SYS-E017, SYS-E023 | Note limit 500, not 250; no character rule. |
| `DR-209` | Approve | Unverified | Partially Collected | SYS-E009, SYS-E013 | Searchable bilingual list with a selected state (source). Not observed in build 19. |
| `DR-210` | Notes only | Confirmed Mismatch | Verified | SYS-E009, SYS-E013, SYS-E014, SYS-E016, SYS-E017 | Bank name stored, not an ID; one country, no refresh by country. |
| `DR-211` | Notes only | Unverified | Partially Collected | SYS-E009, SYS-E011, SYS-E012 | Services: Continue disabled until valid. Delivery: Save always enabled with all errors shown, by a later ticket. Verifier open (CF-025). |
| `DR-212` | Approve | Unverified | Partially Collected | SYS-E009, SYS-E013 | Separate loading and error states with Retry (source). Not observed in build 19. |
| `DR-213` | Notes only | Unverified | Partially Collected | SYS-E009, SYS-E013, SYS-E021 | Removed bank handled; no duplicate check; no empty-list state. Duplicate definition open (Q-017). |
| `DR-214` | Notes only | Confirmed Mismatch | Verified | SYS-E009, SYS-E011, SYS-E020, SYS-E021 | Short message only; no saved-account summary or masked identifiers. |

## 13. Remaining limitations

- No runtime evidence. Both forms need sign-in and a vendor account; RTB-E014 is the access boundary only. Every behaviour above is source-derived from the build 16 snapshot; build 19 equivalence is unproven, apart from the strings and endpoint paths in SYS-E023.
- Figma is unavailable (D06). Node Design 4695:861 is kept; no visual claim is made.
- Configuration files were not opened. Database encryption at rest, database connection security, log levels and backup handling of bank data are unverified.
- Whether the HTTP logger prints request and response bodies in release builds is unverified: the package source is not in the workspace, and the logger is present in the build 19 library (SYS-E023).
- Only the CMS snapshot was searched. The CMS in use today, and any manual verification by operations outside the system, are unknown. *Missing* in SYS-F007 refers to the system as built.
- Stored production data was not examined. The code comments about meaningless bank names in live data are unverified.
- The SYS-E023 inspection output was not saved, because this draft was prepared under a read-only rule; it can be repeated from the APK in `local/originals`.

## 14. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [Mahmoud-Hamam-Final-Reviews.json](../submissions/Mahmoud-Hamam-Final-Reviews.json), the whole-system export; the rule-library rules belong to no flow, so no flow export contains them |
| Export check (exported count equals approved items) | 11 of 11 rule-library rules exported (3 Approve, 0 Reject, 8 Notes only); native import validation passed |
