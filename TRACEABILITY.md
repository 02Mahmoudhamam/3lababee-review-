# Technical Traceability

**Status:** architecture-level map for all 29 reviewable flows and the Vendor banking area, built in Phase 2 (2026-12-23) for Mahmoud Hamam's review. It records where each flow is implemented and how certain each link is. It is **not an assessment**: it contains no design verdicts, implementation findings or severities.

**Baseline.** Mapped from the source snapshots in `local/source/`: the Flutter app declares build 16, while the runtime reference is APK build 19 (decision D07). Equivalence between them is not established, so every link here is a source relationship until runtime evidence confirms it. Only DF-025, and the DF-024 entry screens, have been observed in build 19 so far ([README Section 27.5](README.md#275-android-emulator-baseline)).

**How it was built.** Read-only inspection of the source by flow groups; nothing was built or run, and no configuration value was read. Every row in [review_matrix.csv](review_matrix.csv) names a file that exists, a line range inside it and a symbol that occurs literally within those lines. `python3 tools/validate_workspace.py` re-checks all rows on every run, and fails if a flow lacks any layer or if the counts below drift from the CSV. The per-flow working notes behind this map, including *observations for later review (not findings)*, are kept privately in `local/evidence/traceability/` (TRC-G1 to TRC-G6) and are not tracked.

Use it with the flow's workbook (`local/workbooks/DF-xxx.md`) and ticket. Documented dependencies are listed in [FLOWS.md](FLOWS.md#dependencies); the review order is in [PLAN.md](PLAN.md).

## How to read the map

| Column | Meaning |
|---|---|
| `flow` | `DF-xxx`, or `vendor-banking` for the supplementary area (no DF number is invented) |
| `layer` | `entry`, `route`, `screen`, `state`, `usecase`, `repository`, `api_client` (Flutter); `controller`, `service`, `entity` (Kotlin); `migration` (Flyway; the symbol is the table); `cms`; `external` (FCM, SMS, SMTP, Maps, Firebase Auth, social login); `device` (locker gateway or board client) |
| `status` | **confirmed**: the relationship was read in code (an import or call chain; API and controller rows begin with the same `METHOD /path`) · **probable**: a strong structural candidate, with what still needs inspection in `detail` · **unverified**: could not be decided · **missing**: searched and not found; `detail` records the search · **n/a**: the layer does not apply, with the reason |
| `root` | `mobile` = `local/source/mobile-codex-release-feedback-20261025/` · `backend` = `local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/` · `resources` = `local/source/3lababee-new/src/main/resources/` · `cms` = `local/source/3lababee-cms-portal-only/` · `none` for missing and n/a rows |
| `path`, `symbol`, `lines` | File relative to the root, the class, function, route, endpoint method or table name, and the 1-based line range where it appears |
| `detail` | Short note: the endpoint, the DS steps served, or the search performed |

*Missing* means not found in this source snapshot. It never means missing from build 19, which can only be shown at runtime.

## Coverage

| Flow | Title | Rows | Confirmed | Probable | Unverified | Missing | N/A |
|---|---|---:|---:|---:|---:|---:|---:|
| [DF-001](#df-001) | Breakfast subscription request | 61 | 58 | 0 | 0 | 2 | 1 |
| [DF-002](#df-002) | Dry-clean subscription request | 68 | 64 | 2 | 0 | 2 | 0 |
| [DF-003](#df-003) | Manage subscriptions and requests | 51 | 43 | 4 | 0 | 3 | 1 |
| [DF-004](#df-004) | Offer a breakfast service | 54 | 50 | 0 | 0 | 3 | 1 |
| [DF-005](#df-005) | Offer a dry-clean service | 45 | 41 | 0 | 0 | 3 | 1 |
| [DF-006](#df-006) | Manage service requests and subscriptions | 83 | 79 | 2 | 0 | 2 | 0 |
| [DF-007](#df-007) | Check out to a locker | 86 | 82 | 3 | 0 | 0 | 1 |
| [DF-008](#df-008) | Check out to an address | 70 | 66 | 2 | 0 | 1 | 1 |
| [DF-009](#df-009) | Process a shop order | 96 | 93 | 0 | 0 | 2 | 1 |
| [DF-010](#df-010) | Manage the delivery team | 55 | 50 | 1 | 0 | 3 | 1 |
| [DF-011](#df-011) | Join by vendor invitation | 61 | 54 | 0 | 1 | 5 | 1 |
| [DF-012](#df-012) | Pick up and deliver an order | 106 | 101 | 1 | 0 | 4 | 0 |
| [DF-013](#df-013) | Review history, earnings and profile | 40 | 34 | 0 | 1 | 3 | 2 |
| [DF-014](#df-014) | Receive an external delivery | 86 | 80 | 3 | 0 | 3 | 0 |
| [DF-015](#df-015) | Schedule a locker-to-locker dispatch | 79 | 72 | 4 | 0 | 3 | 0 |
| [DF-016](#df-016) | Move a parcel between lockers | 80 | 76 | 1 | 0 | 3 | 0 |
| [DF-017](#df-017) | Route a dispatch by recipient status | 36 | 31 | 1 | 0 | 2 | 2 |
| [DF-018](#df-018) | Change an assigned captain | 53 | 48 | 1 | 0 | 3 | 1 |
| [DF-019](#df-019) | Handle a pending locker purchase | 26 | 23 | 0 | 0 | 1 | 2 |
| [DF-020](#df-020) | Send or receive a gift | 163 | 154 | 4 | 0 | 5 | 0 |
| [DF-021](#df-021) | Manage and share locker access | 64 | 64 | 0 | 0 | 0 | 0 |
| [DF-022](#df-022) | Contact a vendor about a completed order | 22 | 19 | 1 | 0 | 1 | 1 |
| [DF-024](#df-024) | Sign in or recover an account | 78 | 75 | 1 | 1 | 0 | 1 |
| [DF-025](#df-025) | Explore the introductory slides | 30 | 21 | 0 | 1 | 1 | 7 |
| [DF-026](#df-026) | Browse a store and add to cart | 69 | 64 | 1 | 0 | 2 | 2 |
| [DF-027](#df-027) | Buy, schedule and track a locker | 63 | 60 | 1 | 0 | 1 | 1 |
| [DF-028](#df-028) | Register a shop and manage its catalogue | 92 | 87 | 4 | 0 | 0 | 1 |
| [DF-029](#df-029) | Apply for AI Reels | 34 | 30 | 2 | 0 | 1 | 1 |
| [DF-031](#df-031) | Open account settings or contact support | 49 | 42 | 5 | 0 | 1 | 1 |
| [vendor-banking](#vendor-banking) | Vendor banking (supplementary area) | 56 | 52 | 0 | 0 | 2 | 2 |
| **Total** | 29 flows and Vendor banking | **1956** | **1813** | **44** | **4** | **62** | **33** |

Every flow has at least one row for each of the 14 layers. Counts differ by flow because each distinct API call, door leg or table has its own row.

## Shared technical services

Services that several flows rely on. Paths are relative to the roots above.

| Service | Implementation | Used by |
|---|---|---|
| Authentication and session | Backend JWT filter `main/config/JwtAuthenticationFilter.kt`; app `TokenInterceptor` and `AuthInterceptor` with refresh (`lib/application/network/auth_interceptor.dart:19`, `POST /api/auth/refresh`) | Every signed-in flow |
| Account view | `AccountViewPrefs` and `accountLandingRoute` (`lib/utils/account_landing_route.dart:32`): one app serves customer, vendor and captain views | Every flow; switched in DF-013, DF-028, DF-031 |
| Push notifications | `AppPushNotificationService` → `FirebaseNotificationService` (FCM); subscription outbox (`SubscriptionPushDispatcher`); app routing in `notification_navigation.dart` | Most flows |
| SMS | `UnifiedSmsService` (`main/auth/service/UnifiedSmsService.kt`), gateway settings in `main/settings/sms`; delivery unconfirmable without the gateway contract | DF-010, DF-011, DF-014, DF-016, DF-024 |
| One-time codes | `OtpService` (`main/auth/verficationService/OtpService.kt`), held in process memory | DF-014, DF-016, DF-024 |
| Media upload | `POST /api/v1/files/upload` (`FileUploadController.kt`) → `LocalImageStorageService`; product images through `ProductImageUploadController` | DF-001, DF-002, DF-004, DF-005, DF-007, DF-008, DF-011, DF-012, DF-015, DF-028 |
| Payment proof (no payment gateway) | Orders: `OrderPaymentGateService` (upload, confirm, reject). Subscriptions: `PaymentProofService`. Locker purchases: CliQ proof endpoints in `LockerSubscriptionRequestController`. Methods: cash on delivery, bank transfer or CliQ with a manual proof | DF-001, DF-002, DF-003, DF-006, DF-007, DF-008, DF-009, DF-020, DF-027 |
| Bank directory and rules | `GET /api/v1/banks` (`BankDirectoryController.kt`), `JordanBanks`, `BankAccountRules`; shared `BankNameField` widget | Vendor banking, DF-004, DF-005 |
| Locker reservations | `ReservationService` (`main/locker/service/ReservationService.kt`), table `locker_reservations` | IL-08 |
| Locker door opening | `LockerServiceClientImpl.openLocker` → device gateway or legacy board client | IL-10 |
| Maps and places | `google_maps_flutter`, geocoding, `lib/utils/google_places_client.dart`; external maps launcher `lib/utils/delivery_maps.dart` | DF-004, DF-005, DF-008, DF-012, DF-017, DF-027, DF-028 |
| External hand-off | `url_launcher` for `tel:` and WhatsApp links; support numbers from compile-time constants | DF-018, DF-022, DF-031 |
| E-mail | `JavaMailSender` for support tickets (`CustomerSupportService.kt`); provider review e-mails (`ProviderReviewEmailDispatcher.kt`) | DF-028, DF-031 |
| Scheduled jobs | `DeliveryFlowScheduledJobs`, `SubscriptionServiceScheduledJobs`, `DispatchCourierScheduledJobs`, `OrderScheduler` (expiry, reminders, auto-completion) | DF-001 to DF-003, DF-006, DF-009, DF-012, DF-016, DF-022 |

## Implementation dependencies

Relationships observed in the source, kept separate from the 16 documented dependencies in [FLOWS.md](FLOWS.md#dependencies). They are inferred from code, not approved product relationships, and carry no verdict. Each is cited by ID in the flow sections below.

| ID | Relationship | Evidence |
|---|---|---|
| IL-01 | DF-024 → every signed-in flow | Session tokens and refresh (`auth_interceptor.dart:19`, `AuthController.kt:546`); the post-login landing follows the saved account view (`auth_navigation.dart:26-46`). |
| IL-02 | DF-025 → DF-024 | *Done* and *Skip* mark onboarding complete and open login; the splash decides between intro and login (`onboarding_screen.dart:44-52`, `splash_screen.dart:125-139`). |
| IL-03 | DF-031 → DF-028 | *Switch to vendor account* is the only app entry to shop registration found (`personal_widget.dart:69-95`); it writes the account view (`account_bloc.dart:48`). |
| IL-04 | DF-028 → DF-029 | AI Reels requires a registered provider (`ai_reels_info_screen.dart:36-43`); the product images step links to it (`vendor_admin_video_notice.dart:79`). |
| IL-05 | DF-028 → DF-026, DF-007, DF-008 | The catalogue built in DF-028 is what DF-026 browses; `products.required_locker_size` (V130) feeds locker sizing at checkout (`CheckoutService.kt:1113`). |
| IL-06 | DF-027 → DF-007, DF-015, DF-017, DF-021, DF-001, DF-002 | Activation creates the ACTIVE `user_subscriptions` row (`LockerSubscriptionRequestService.kt:223`). Locker checkout requires it (`AccessibleSubscriptionResolver.kt:55`); sender locations (`LockerController.kt:469-474`), recipient lookup (`DispatchRecipientLookup.kt:63`) and the subscription locker gate (`subscription_setup_bloc.dart:171`) read it. DF-019 reads the same request list. |
| IL-07 | DF-007, DF-020, DF-001, DF-002 → DF-027 | No-locker gates open the buy flow (`no_locker_gate_screen.dart:165`, `gift_send_details_screen.dart:334`, `setup_review_view.dart:79`). |
| IL-08 | Locker reservations: DF-007, DF-015, DF-017, DF-020, DF-006, DF-003 | `ReservationService.createOrderReservation` (`ReservationService.kt:85`) from checkout (`CheckoutService.kt:244`), dispatch (`UserDispatchService.kt:163`, `DispatchLockerCheckSupport.kt:474`) and gifts (`PersonalGiftService.kt:152`); subscription cycle holds on vendor acceptance (`CycleReservationOrchestrator.kt:155` → `ReservationService.kt:237`), released on pause or cancel (`CycleReservationOrchestrator.kt:113`). |
| IL-09 | Availability check: DF-014, DF-015, DF-016, DF-020, DF-007 | `QrOrderService.checkAvailability` (`QrOrderService.kt:322`) is reused by dispatch (`DispatchLockerCheckSupport.kt:56`) and gifts (`GiftLockerService.kt:317`); the app uses the same best-match endpoint as DF-007. |
| IL-10 | Door opening: DF-002, DF-006, DF-012, DF-014, DF-015, DF-016, DF-020, DF-021 | Every door action goes through `LockerServiceClientImpl.openLocker` (`LockerServiceClientImpl.kt:88`) to the device gateway or the legacy board client ([Device boundary](#device-boundary)). |
| IL-11 | Vendor banking → DF-009, DF-007, DF-008, DF-020; DF-004, DF-005 → DF-001, DF-003 | Accepting a bank-transfer order is refused without payable details (`OrderWorkflowService.kt:87`); customers see them through `OrderPaymentGateService.kt:69`. Subscription bank columns written in DF-004/DF-005 are shown on DF-001/DF-003 payment (`SubscriptionServiceMappers.kt:591`). |
| IL-12 | DF-026, DF-007 → DF-020 → DF-009 | Store gifts use the cart and smart checkout, and the vendor accepts them in the order flow. |
| IL-13 | DF-020 → DF-016 | Personal-locker gifts reuse the courier relay (`PersonalGiftService.kt:328` → `DispatchCourierService.onSenderDepositConfirmed`). |
| IL-14 | DF-010 → DF-009, DF-018, DF-012 | The roster supplies the captain picker (`assign_captain_screen.dart:106`); shared-delivery settings open the matching window on assignment (`OrderDeliveryFlowService.kt:163-166`, `SharedDeliveryMatchingJob.kt:111`). |
| IL-15 | DF-018 → DF-012 | `replaceCaptain` (`OrderDeliveryFlowService.kt:414`) triggers handover rules (`CaptainHandoverRules.kt:23`) that gate the replacement captain's locker scan and delivery (`CaptainOrderService.kt:458`). |
| IL-16 | DF-007 → DF-012 | The reservation access code is copied to the order at checkout (`CheckoutService.kt:294`) and used when the captain opens the locker (`OrderService.kt:894`). |
| IL-17 | DF-012 and locker pickup → DF-022 | The return and exchange card appears only for COMPLETED orders (`order_return_disclaimer.dart:8`), set by receipt confirmation, locker collection or auto-completion (`OrderWorkflowService.kt:600`, `OrderLockerPickupService.kt:166`, `OrderScheduler.kt:171`). |
| IL-18 | DF-006 → DF-012 (captain shell), DF-010 | Vendors can assign subscription cycle legs to their captains (`ServiceCycleDeliveryService.kt:114`), worked through captain service jobs (`CaptainServiceJobController.kt`); outside the DF-006 steps. |
| IL-19 | DF-014 ↔ DF-016 | Both use the in-memory OTP store with type `DELIVERY_LOCKER_ACCESS` (`OtpService.kt:69`, `:102`). |

## Cross-cutting gaps

Architecture-level gaps that affect several flows. Flow-specific gaps are listed in each flow section.

| Gap | Evidence | Flows affected |
|---|---|---|
| Core tables are not created by Flyway | `V1__baseline.sql` is empty; `app_users`, `providers`, `products`, `categories`, `orders`, `order_status_history`, `carts`, `cart_items`, `locker_reservations` and `user_subscriptions` have no `CREATE TABLE` in `db/migration` (README RD-13). Most appear only in later `ALTER` migrations, which the migration rows cite; `carts`, `cart_items` and `order_status_history` appear in none, so those rows read *missing*. | Most flows |
| Mobile use-case layer often bypassed | No use-case row was found for these flows: screens or blocs call a repository, `AlaBabeeApi` or Dio directly. The subscription use cases are registered in dependency injection but never called. | DF-003 to DF-006, DF-010 to DF-012, DF-014 to DF-017, DF-019, Vendor banking |
| Admin APIs without a CMS client | No CMS page calls the admin APIs for subscription services, gifts, AI Reels, delivery and captains, locker-request fulfilment and activation, dispatch or receive tokens, or vendor bank details. The CMS SMS settings page keeps local state only. The flows listed have no confirmed or probable CMS touchpoint at all. | DF-001 to DF-006, DF-010 to DF-013, DF-017, DF-018, DF-025, DF-029, Vendor banking |
| No device gateway contract | Only the backend Feign clients exist ([Device boundary](#device-boundary)); no specification, simulator, firmware or recorded traffic is in the workspace | Every flow with a door action (IL-10) |

### Device boundary

The app never contacts a locker. Every door action reaches `LockerServiceClient.openLocker(LockerOpenRequest)` (`main/order/client/LockerServiceClientImpl.kt:88`). It locks the compartment row, claims the door through `LockerDoorOpenGuard` (which first reads the live door state), unlocks, and records the opening.

| Path | Call | Selected when |
|---|---|---|
| Device gateway | `POST /api/v1/devices/{hardwareId}/unlock` with `hardware_id` and `cabinet_number`; status `GET /api/v1/lockers/{hardwareId}/status` returning `door_status` and `infrared_status` (`LockerDeviceGatewayFeignClient.kt:52-69`); wrapped by `ReliableDeviceGatewayUnlocker` (busy retry and verification read) | Properties `locker.device-gateway.enabled` and `use-for-locker-flows` are true (code default `false`, `DeviceGatewayProperties.kt:16`) |
| Legacy board | `POST /api/v1/lockers/{locationMappingId}/{lockerMappingId}/unlock` with a `reason` (`LockerHardwareBoardFeignClient.kt:22-31`); door state reported as UNKNOWN | Otherwise |

Deployment property values were not read, so the live path per environment is unverified. Unknown without the contract or a simulator: the meaning of `door_status` and `infrared_status` values, cabinet numbering, acknowledgement timing against the physical latch, busy and timeout behaviour, and whether closed-door events are pushed or polled. Under D09 none of this is inferred.

## Scheduled services

### DF-001

**Breakfast subscription request** · Customer · also Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Choose a package and schedule, review the request, acknowledge store policy and submit proof after vendor approval. |
| Completion (ticket) | The customer has submitted proof. The vendor receives it for verification. The help text places activation and notification after verification. |
| Entry point | Customer view: Home *My services* → Services hub → *Breakfast* → packages → package detail → setup wizard (`services_hub_screen.dart:114`, `subscription_setup_screen.dart`); push route `service_subscription`. |
| Mobile | Route `servicesHubScreen`, `servicePackagesScreen`, `subscriptionSetupScreen` and 2 more · screens `services_hub_screen`, `service_how_it_works_screen`, `service_packages_screen`, `service_package_detail_screen`, `breakfast_setup_view` and 4 more · state `_restrictToUserLocations`, `_onSubmit`, `SubscriptionSetupNoLocker`, `_onUploadProof` · use cases `LockerDashboardUseCase`, `GetUserProfileUseCase` · repositories `submitSubscription`, `uploadPaymentProof`, `loadLockerDashboard` |
| API | 8 endpoint(s): `GET /api/v1/subscription-services/packages`, `GET /api/v1/subscription-services/packages/{id}`, `POST /api/v1/subscription-services/subscriptions/validate`, `POST /api/v1/subscription-services/subscriptions`, `GET /api/v1/subscription-services/subscriptions/{id}` and 3 more |
| Backend | Controllers `SubscriptionServiceCatalogController`, `ServiceSubscriptionController`, `FileUploadController`, `UserLockerDashboardController` · services `SubscriptionValidationService`, `SubscriptionRequestService`, `VendorDecisionService`, `CycleReservationOrchestrator`, `PaymentProofService` and 1 more · entities `ServiceSubscription`, `ServicePackage`, `SubscriptionPaymentProof`, `VendorService` |
| Persistence | `service_subscriptions` (V81), `subscription_payment_proofs` (V81), `service_packages` (V80), `locker_reservations` (V83) |
| CMS, external, device | CMS *not found* · external `SubscriptionPushDispatcher` · device *not applicable* |
| Documented dependencies | Upstream DF-004 · Downstream DF-003, DF-006 |
| Implementation dependencies | [IL-06, IL-07, IL-08, IL-11](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-009, Q-003, Q-015, Q-008, Q-006 · CF-001, CF-003, CF-004, CF-018 · Q-009 (Branch) |
| Runtime resources | Mandatory: accounts (vendor); locker data (customers with and without an active locker); payment test mode (transfer proof). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | Nothing emits the no-locker prompt state (DS-006 to DS-008; `subscription_setup_state.dart:57`). No vendor policy field (DR-011, DR-132). The catalogue request sends no location filter (DR-036). Subscription use cases are registered but never called. No CMS client for `/api/v1/admin/subscription-services`. |
| Rows | 61: 58 confirmed, 0 probable, 0 unverified, 2 missing, 1 n/a |

### DF-002

**Dry-clean subscription request** · Customer · also Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Configure a one-time or recurring service, submit the request and follow the weekly schedule, approval and proof path. |
| Completion (ticket) | The customer sees proof instructions after approval. Help describes drop-off, processing and collection at the pickup locker. |
| Entry point | Customer view: Services hub → *Dry Clean* (`services_hub_screen.dart:127`) → dry-clean setup views → review → payment; cycles list in subscription detail (`subscription_cycles_list.dart:26`). |
| Mobile | Route `subscriptionSetupScreen`, `serviceSubscriptionDetailScreen` · screens `services_hub_screen`, `service_how_it_works_screen`, `service_packages_screen`, `service_package_detail_screen`, `dry_clean_details_view` and 6 more · state `_restrictToUserLocations`, `_onToggleDeliveryDay`, `_onSubmit`, `_onUploadProof` and 1 more · use cases `LockerDashboardUseCase` · repositories `submitSubscription`, `uploadPaymentProof`, `unlockCycle` and 1 more |
| API | 9 endpoint(s): `GET /api/v1/subscription-services/packages`, `GET /api/v1/subscription-services/packages/{id}`, `POST /api/v1/subscription-services/subscriptions/validate`, `POST /api/v1/subscription-services/subscriptions`, `GET /api/v1/subscription-services/subscriptions/{id}` and 4 more |
| Backend | Controllers `SubscriptionServiceCatalogController`, `ServiceSubscriptionController`, `FileUploadController`, `UserLockerDashboardController` · services `SubscriptionValidationService`, `SubscriptionRequestService`, `VendorDecisionService`, `CycleReservationOrchestrator`, `PaymentProofService` and 2 more · entities `ServiceSubscription`, `ServiceCycle`, `SubscriptionPaymentProof`, `ServicePackage` |
| Persistence | `service_subscriptions` (V81), `service_cycles` (V81), `subscription_payment_proofs` (V81), `service_packages` (V86), `locker_reservations` (V83) |
| CMS, external, device | CMS *not found* · external `SubscriptionPushDispatcher` · device `VendorOperationsService`, `LockerDeviceGatewayFeignClient` (probable), `LockerDoorOpening` (probable) |
| Documented dependencies | Upstream DF-005 · Downstream DF-003, DF-006 |
| Implementation dependencies | [IL-06, IL-07, IL-08, IL-10](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-010, Q-009, Q-003 · CF-001, CF-004, CF-021 · Q-010 (Branch) |
| Runtime resources | Mandatory: accounts (vendor); locker data (pickup locker); payment test mode (transfer proof). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | The mobile entry that opens the customer drop-off door was not located (DS-184, probable). No push for the intermediate notices (DR-021). The DF-001 gaps apply through shared code. |
| Rows | 68: 64 confirmed, 2 probable, 0 unverified, 2 missing, 0 n/a |

### DF-003

**Manage subscriptions and requests** · Customer

| Item | Record |
|---|---|
| Objective (ticket scope) | Inspect subscriptions and requests, change a schedule, continue payment or initiate cancellation. |
| Completion (ticket) | The selected branch reaches its depicted state, such as a paused card with Resume, or sends a cancellation request. |
| Entry point | Customer view: Services hub *My active subscriptions* card → My subscriptions (`my_subscriptions_screen.dart:18`) → card actions and detail; also from the locker reservation list (`customer_order_flow.dart:202`). |
| Mobile | Route `myServiceSubscriptionsScreen`, `serviceSubscriptionDetailScreen` · screens `my_active_subscriptions_card`, `my_subscriptions_screen`, `subscription_card`, `subscription_actions_sheet`, `payment_required_view` · state `MySubscriptionsBloc`, `MySubscriptionsFilter`, `_onPause`, `_onCancel` · use cases *not found* · repositories `loadMySubscriptions`, `pauseSubscription`, `resumeSubscription` and 2 more |
| API | 5 endpoint(s): `GET /api/v1/subscription-services/subscriptions/my`, `POST /api/v1/subscription-services/subscriptions/{id}/pause`, `POST /api/v1/subscription-services/subscriptions/{id}/resume`, `POST /api/v1/subscription-services/subscriptions/{id}/cancel`, `GET /api/v1/subscription-services/subscriptions/{id}` |
| Backend | Controllers `ServiceSubscriptionController`, `SubscriptionServiceAdminOpsController` (probable) · services `SubscriptionRequestService`, `SubscriptionLifecycleService`, `CycleReservationOrchestrator`, `SubscriptionStateMachine`, `SubscriptionAdminOpsService` (probable) · entities `ServiceSubscription`, `ServiceCycle`, `ServiceRefundCase` (probable) |
| Persistence | `service_subscriptions` (V81), `service_cycles` (V81), `service_refund_cases` (V88) (probable), `locker_reservations` (V83) |
| CMS, external, device | CMS *not found* · external `SubscriptionPushDispatcher` · device *not applicable* |
| Documented dependencies | Upstream DF-001, DF-002 · Downstream DF-006 |
| Implementation dependencies | [IL-08, IL-11](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-008, Q-009 · CF-002, CF-003, CF-017 · Q-008 (Branch) |
| Runtime resources | Mandatory: payment test mode (continue-payment branch); test data (active and paused subscriptions). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No resume screen with a new schedule (UI-023; resume takes no body). No vendor approval step for cancellation (DR-025, CF-003). Refund handling exists only as an admin API without a CMS client (DR-136). |
| Rows | 51: 43 confirmed, 4 probable, 0 unverified, 3 missing, 1 n/a |

### DF-004

**Offer a breakfast service** · Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Set service area, days, time slots and capacity, configure the breakfast package and review it. |
| Completion (ticket) | The dashboard displays Package Created Successfully. |
| Entry point | Vendor view: dashboard *Services* promo or *My services* card → apply (`vendor_service_apply_screen.dart:141`) → learn more → setup wizard (`vendor_service_setup_screen.dart:20`): service info with map and bank form, package, summary. |
| Mobile | Route `vendorServiceApplyScreen`, `vendorServiceSetupScreen` · screens `vendor_service_apply_screen`, `vendor_service_learn_more_screen`, `vendor_service_setup_screen`, `service_info_view`, `bank_details_form` and 2 more · state `VendorServiceSetupBloc`, `_onSubmitServiceInfo`, `_onSubmitServicePackage`, `_onPickPackagePhoto` · use cases *not found* · repositories `createVendorService`, `createVendorPackage`, `previewServiceAreaCoverage` and 1 more |
| API | 6 endpoint(s): `POST /api/v1/vendor/subscription-services/services`, `PUT /api/v1/vendor/subscription-services/services/{id}`, `POST /api/v1/vendor/subscription-services/services/{id}/packages`, `POST /api/v1/vendor/subscription-services/coverage/preview`, `GET /api/v1/vendor/subscription-services/services` and 1 more |
| Backend | Controllers `VendorSubscriptionServiceController`, `FileUploadController` · services `VendorServiceSetupService`, `ServiceAreaCoverageService` · entities `VendorService`, `VendorServiceTimeSlot`, `VendorServiceCoverageZone`, `ServicePackage`, `ServicePackageAddon` |
| Persistence | `vendor_services` (V80), `vendor_service_time_slots` (V80), `service_packages` (V80), `service_package_addons` (V80), `vendor_service_coverage_zones` (V107) |
| CMS, external, device | CMS *not found* · external `service_area_map_picker` · device *not applicable* |
| Documented dependencies | Downstream DF-001 |
| Implementation dependencies | [IL-11](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-010, Q-009, Q-023 · CF-001, CF-012, CF-014 · Q-010 (Branch) |
| Runtime resources | No flow-specific resource beyond the common prerequisites. Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No notification on service or package creation (DR-045). Completion is a snackbar, not a dashboard banner. No setup use case. No CMS client. |
| Rows | 54: 50 confirmed, 0 probable, 0 unverified, 3 missing, 1 n/a |

### DF-005

**Offer a dry-clean service** · Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Set areas, plans and availability, define the package and return slot, then review creation. |
| Completion (ticket) | The dashboard displays the package-created state. |
| Entry point | Vendor view: as DF-004 with the dry-clean branch (`vendor_service_apply_screen.dart:156`): return slots in service info and the return configuration in the package form (`dry_clean_return_config.dart:15`). |
| Mobile | Route `vendorServiceSetupScreen`, `vendorServiceLearnMoreScreen` · screens `vendor_service_learn_more_screen`, `vendor_service_setup_screen`, `service_info_view`, `bank_details_form`, `vendor_package_form` and 2 more · state `_onSubmitServiceInfo`, `_onSubmitServicePackage`, `toBody` · use cases *not found* · repositories `createVendorService`, `createVendorPackage`, `previewServiceAreaCoverage` |
| API | 4 endpoint(s): `POST /api/v1/vendor/subscription-services/services`, `POST /api/v1/vendor/subscription-services/services/{id}/packages`, `POST /api/v1/vendor/subscription-services/coverage/preview`, `POST /api/v1/files/upload` |
| Backend | Controllers `VendorSubscriptionServiceController`, `FileUploadController` · services `VendorServiceSetupService`, `SubscriptionValidationService` · entities `VendorService`, `VendorServiceTimeSlot`, `ServicePackage`, `VendorServiceCoverageZone` |
| Persistence | `vendor_services` (V80), `vendor_service_time_slots` (V80), `service_packages` (V86), `vendor_service_coverage_zones` (V107) |
| CMS, external, device | CMS *not found* · external `service_area_map_picker` · device *not applicable* |
| Documented dependencies | Downstream DF-002 |
| Implementation dependencies | [IL-11](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-010, Q-009 · CF-001, CF-012, CF-021 · Q-010 (Branch) |
| Runtime resources | No flow-specific resource beyond the common prerequisites. Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | As DF-004; no dry-clean-specific gap. |
| Rows | 45: 41 confirmed, 0 probable, 0 unverified, 3 missing, 1 n/a |

### DF-006

**Manage service requests and subscriptions** · Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | List services, review new requests and proofs, inspect cancellation requests, orders and subscribers. |
| Completion (ticket) | The vendor reaches the relevant list or records the depicted request/proof choice. Resulting notifications and state changes are partly off-screen. |
| Entry point | Vendor view: *My services → Manage* (`my_services_card.dart:78`) → Requests, Request detail, Payment review, Today operations, Subscribers; push routes `vendor_subscription_requests` and `vendor_subscription_ops`. |
| Mobile | Route `vendorServicesEntryScreen`, `vendorSubscriptionRequestsScreen`, `vendorPaymentReviewDetailScreen` and 1 more · screens `vendor_services_entry_screen`, `vendor_requests_screen`, `vendor_request_detail_screen`, `vendor_payment_review_detail_screen`, `vendor_operations_today_screen` and 2 more · state `VendorServicesEntryBloc`, `kVendorRequestStatusTabs`, `_onAccept`, `_onConfirm` and 2 more · use cases *not found* · repositories `loadSubscriptionRequests`, `acceptSubscriptionRequest`, `loadPaymentReviews` and 5 more |
| API | 14 endpoint(s): `GET /api/v1/vendor/subscription-services/services`, `GET /api/v1/vendor/subscription-services/requests`, `GET /api/v1/vendor/subscription-services/requests/{id}`, `POST /api/v1/vendor/subscription-services/requests/{id}/accept`, `POST /api/v1/vendor/subscription-services/requests/{id}/reject` and 9 more |
| Backend | Controllers `VendorSubscriptionServiceController`, `VendorSubscriptionRequestController`, `VendorSubscriptionOperationsController` · services `VendorDecisionService`, `CycleReservationOrchestrator`, `PaymentProofService`, `SubscriptionActivationService`, `VendorOperationsService` and 2 more · entities `ServiceSubscription`, `SubscriptionPaymentProof`, `ServiceCycle`, `ServicePackage`, `ServiceCycleCaptainAssignment` |
| Persistence | `service_subscriptions` (V81), `subscription_payment_proofs` (V81), `service_cycles` (V81), `locker_reservations` (V83), `service_cycle_captain_assignments` (V129) |
| CMS, external, device | CMS *not found* · external `SubscriptionPushDispatcher` · device `VendorOperationsService`, `LockerDeviceGatewayFeignClient` (probable) |
| Documented dependencies | Upstream DF-001, DF-002, DF-003 |
| Implementation dependencies | [IL-08, IL-10, IL-18](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-003, Q-008, Q-009 · CF-001, CF-003, CF-004 · Q-003 (Branch) |
| Runtime resources | Mandatory: payment test mode (submitted proofs); test data (requests and cancellation requests). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | Service order details appear inline on the operations card, with no separate screen (UI-046, probable). Accept and confirm-proof use cases are unused. No CMS client. The device hop behind the locker facade is traced as probable. |
| Rows | 83: 79 confirmed, 2 probable, 0 unverified, 2 missing, 0 n/a |

## Shopping and orders

### DF-007

**Check out to a locker** · Customer · also System, Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Select locker delivery, check a slot, confirm the order and follow the response or transfer-proof branch. |
| Completion (ticket) | The customer sees confirmation, expiry or rejection. On the accepted transfer path the customer submits proof for vendor review. |
| Entry point | Customer view: My Cart *Go To Checkout* (`cart_screen.dart:154`) → *Deliver to My Locker* (`choose_delivery_method_sheet.dart:196`) → Select Locker → payment method → summary → `POST /api/v1/smart-checkout/checkout`; payment proof after vendor acceptance (`order_payment_screen.dart:53`). |
| Mobile | Route `noLockerGateScreen`, `selectLockerScreen`, `checkoutSummaryScreen` and 3 more · screens `360_shop_screen`, `cart_screen`, `choose_delivery_method_sheet`, `no_locker_gate_screen`, `select_locker_screen` and 6 more · state `SelectLockerBloc`, `paymentMethod: BANK_TRANSFER`, `CheckoutDraft`, `OrderConfirmedBloc` and 1 more · use cases `LockerDashboardUseCase`, `LockerSlotCalendarUseCase`, `CheckAvailabilityUseCase` and 3 more · repositories `alaBabeeApi.loadLockerDashboard`, `alaBabeeApi.checkAvailability`, `alaBabeeApi.getLockerSlotCalendar` and 2 more |
| API | 8 endpoint(s): `GET /api/v1/locker-dashboard/user/{userId}`, `POST /api/v1/lockers/availability/calendar`, `GET /api/v1/lockers/locations/{locationsId}/best-match-locker`, `POST /api/v1/smart-checkout/prepare`, `POST /api/v1/smart-checkout/checkout` and 3 more |
| Backend | Controllers `UserLockerDashboardController`, `LockerController`, `EnhancedCheckoutController`, `OrderDeliveryFlowControllers` and 1 more · services `UserLockerDashboardService`, `AccessibleSubscriptionResolver`, `AdminLockerServiceImpl`, `MemberDoorBudgetGate`, `LockerSlotCalendarService` and 7 more · entities `Order`, `LockerReservation`, `UserSubscription`, `Locker`, `LockerLocation` and 1 more |
| Persistence | `orders` (V96), `order_payment_proofs` (V96), `locker_reservations` (V43), `user_subscriptions` (V55) |
| CMS, external, device | CMS `dashboard/settings/app-configs` (probable), `dashboard/admin/orders` (probable) · external `AppPushNotificationService` · device *not applicable* |
| Documented dependencies | Upstream DF-026 · Downstream DF-009 |
| Implementation dependencies | [IL-05, IL-06, IL-07, IL-08, IL-09, IL-11, IL-12, IL-16](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-006, Q-002 · CF-005, CF-018 · Q-006 (Branch) |
| Runtime resources | Mandatory: accounts (vendor); locker data (locker with a free slot); payment test mode (transfer branch). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | Locker-unavailable wording (DS-210, DR-194) only probable. `orders`, `locker_reservations` and `user_subscriptions` are not created by Flyway. CMS vendor-deadline save path not traced. Three vendor-timeout code paths; the active one was not determined. |
| Rows | 86: 82 confirmed, 3 probable, 0 unverified, 0 missing, 1 n/a |

### DF-008

**Check out to an address** · Customer · also System, Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Collect the address, show payment methods and transfer instructions, then review and submit the order. |
| Completion (ticket) | The order awaits a vendor response. The accepted transfer branch shows payment details. Rejection and no-response outcomes appear separately. |
| Entry point | Customer view: the same sheet, *Deliver to an Address* (`choose_delivery_method_sheet.dart:234`) → address map and Places search → payment method (cash allowed) → summary → checkout; no locker check. |
| Mobile | Route `selectDeliveryAddressScreen`, `choosePaymentMethodScreen`, `checkoutSummaryScreen` and 2 more · screens `360_shop_screen`, `cart_screen`, `select_delivery_address_screen`, `choose_payment_method_screen`, `checkout_summary_screen` and 3 more · state `CheckoutDraft`, `_CheckoutSummaryScreenState`, `CartBloc`, `OrderConfirmedBloc` · use cases `LoadCartItemUseCase`, `UpdateQuantityUseCase`, `PrepareCheckoutUseCase` and 1 more · repositories `alaBabeeApi.updateQuantity`, `alaBabeeApi.prepareCheckout`, `_checkoutIdempotencyKey(user.id!, body)` and 1 more |
| API | 6 endpoint(s): `PUT /api/v1/cart/items/{itemId}`, `POST /api/v1/smart-checkout/prepare`, `POST /api/v1/smart-checkout/checkout`, `GET /api/v1/orders/{orderId}/payment-instructions`, `POST /api/v1/files/upload` and 1 more |
| Backend | Controllers `CartController`, `EnhancedCheckoutController`, `OrderDeliveryFlowControllers`, `FileUploadController` · services `CheckoutService`, `VendorDeliveryCoverageService`, `OrderService`, `DeliveryFlowScheduledJobs`, `OrderWorkflowService` and 2 more · entities `Order`, `OrderPaymentProof`, `ProviderPaymentDetails`, `ProviderDeliveryZone` |
| Persistence | `orders` (V96), `order_payment_proofs` (V96), `provider_delivery_zones` (V133) |
| CMS, external, device | CMS `dashboard/settings/app-configs` (probable), `dashboard/admin/orders` (probable) · external `select_delivery_address_screen`, `google_places_client`, `AppPushNotificationService` · device *not applicable* |
| Documented dependencies | Upstream DF-026 · Downstream DF-009 |
| Implementation dependencies | [IL-05, IL-11](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-002, Q-006 · CF-005, CF-018, CF-019 · Q-002 (Branch) |
| Runtime resources | Mandatory: accounts (vendor); payment test mode (payment methods and transfer). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No Fast Delivery (DS-211, DR-195; chip removed, `product_feature_tags.dart:197`). Vendor delivery zones are configured outside the flow (V133). CMS save path not traced. |
| Rows | 70: 66 confirmed, 2 probable, 0 unverified, 1 missing, 1 n/a |

### DF-009

**Process a shop order** · Vendor · also Customer

| Item | Record |
|---|---|
| Objective (ticket scope) | Review the order, handle rejection or proof review, prepare the order and assign a captain. |
| Completion (ticket) | A rejection reason is sent, replacement proof is requested, or the ready order reaches the captain-assigned state. |
| Entry point | Vendor view: dashboard *Pending orders* (`ongoing_orders_grid.dart:101`) → orders → Order Details in vendor mode with actions (`action_widget.dart:68`); vendor push opens the same screen. |
| Mobile | Route `ordersScreen`, `orderDetailsScreen`, `vendorOrderProofReviewScreen` and 2 more · screens `vendor_dashboard_screen`, `vendor_orders_screen`, `order_details_screen`, `action_widget`, `payment_gate_widget` and 4 more · state `VendorDashboardBloc`, `VendorOrdersBloc`, `OrderDetailsBloc`, `rejectOrder` and 3 more · use cases `LoadVendorDashboardUseCase`, `GetVendorOrdersUseCase`, `GetOrderUseCase` and 4 more · repositories `alaBabeeApi.loadVendorDashboard`, `alaBabeeApi.getVendorOrders`, `alaBabeeApi.getOrderById` and 4 more |
| API | 14 endpoint(s): `GET /api/v1/orders/dashboard/status-counts`, `GET /api/v1/orders/dashboard/provider/orders`, `GET /api/v1/orders/{orderId}/details`, `POST /api/v1/orders/workflow/vendor/accept`, `POST /api/v1/orders/workflow/vendor/reject` and 9 more |
| Backend | Controllers `OrderDashboardController`, `OrderController`, `OrderWorkflowController`, `OrderDeliveryFlowControllers` · services `OrderWorkflowService`, `OrderPaymentGateService`, `OrderService`, `OrderDeliveryFlowService`, `DeliveryFlowScheduledJobs` · entities `OrderStatus`, `Order`, `OrderStatusHistory`, `OrderPaymentProof`, `OrderProofRejectReason` and 2 more |
| Persistence | `order_payment_proofs` (V96), `vendor_captains` (V96), `order_captain_assignments` (V96), `orders` (V96) |
| CMS, external, device | CMS `dashboard/admin/orders`, `infrastructure/services/orders.service.ts` · external `AppPushNotificationService`, `FirebaseNotificationService` · device *not applicable* |
| Documented dependencies | Upstream DF-007, DF-008 · Downstream DF-012, DF-018 |
| Implementation dependencies | [IL-11, IL-12, IL-14](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-003, Q-002, Q-007, Q-012 · CF-006, CF-007, CF-011, CF-016 · Q-003 (Branch) |
| Runtime resources | Mandatory: accounts (customer, captain); payment test mode (proof review); test data (incoming orders). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No reject-reason dialog (DS-080, DS-081, UI-063, DR-072; fixed note at `order_details_bloc.dart:704`). The CMS uses different prepare and ready endpoints; whether they reach the same service methods was not traced. `orders` and `order_status_history` are created outside Flyway. |
| Rows | 96: 93 confirmed, 0 probable, 0 unverified, 2 missing, 1 n/a |

### DF-022

**Contact a vendor about a completed order** · Customer

| Item | Record |
|---|---|
| Objective (ticket scope) | Expose vendor contact options for return or exchange. |
| Completion (ticket) | Customer reaches phone or WhatsApp contact information. |
| Entry point | Customer view: My Orders → Order Details → return and exchange card, shown only for a COMPLETED order (`order_details_screen.dart:159`, `return_exchange_card.dart:16`) → phone or WhatsApp outside the app. |
| Mobile | Route `orderDetailsScreen` · screens `order_details_screen`, `return_exchange_card`, `order_return_disclaimer` · state `getOrderUseCase.execute(orderId: orderId)`, `_ReturnExchangeCardState` · use cases `GetOrderUseCase` · repositories `alaBabeeApi.getOrderById` |
| API | 1 endpoint(s): `GET /api/v1/orders/{orderId}/details` |
| Backend | Controllers `OrderController` · services `OrderService`, `OrderReturnExchangePolicy` · entities `returnExchangeWindowHours`, `Order` |
| Persistence | `providers` (V159) |
| CMS, external, device | CMS `dashboard/shop/providers/[providerId]/edit` (probable) · external `vendor_return_contact`, `return_exchange_card` · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-17](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-008 · CF-017 · Q-008 (Branch) |
| Runtime resources | Mandatory: test data (completed order). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | The return window cannot be edited in the CMS. The CMS contact-phone save path was not traced. The conversation itself is outside the system. |
| Rows | 22: 19 confirmed, 1 probable, 0 unverified, 1 missing, 1 n/a |

### DF-026

**Browse a store and add to cart** · Customer

| Item | Record |
|---|---|
| Objective (ticket scope) | Show product details and variants, present the reel caption and add the selected product to the cart. |
| Completion (ticket) | Customer can review the selected item in My Cart. |
| Entry point | Customer view: Discover *Smart shops* (`shop_item.dart:61`) → store → product → add to cart; AI reels tab (`home_screen.dart:58`). |
| Mobile | Route `shopScreen`, `productScreen`, `shoppingCartScreen` and 1 more · screens `discover_screen`, `shop_screen`, `product_screen`, `cart_screen`, `reel_product_details_sheet` · state `DiscoverBloc`, `ShopBloc`, `addItemToCart`, `CartBloc` · use cases `LoadProviderUseCase`, `CategoriesUseCase`, `LoadSearchProductsUseCase` and 4 more · repositories `alaBabeeApi.loadProviders`, `alaBabeeApi.loadCategories`, `alaBabeeApi.loadSearchProducts` and 4 more |
| API | 8 endpoint(s): `GET /api/v1/providers`, `GET /api/v1/providers/{providerId}/categories`, `GET /api/v1/products/search`, `GET /api/v1/products/{productId}`, `POST /api/v1/cart/items` and 3 more |
| Backend | Controllers `ProviderController`, `CategoryController`, `ProductController`, `CartController` and 1 more · services `ProviderService`, `CategoryService`, `ProductService`, `CartService`, `ProviderProductService` · entities `Product`, `ProductVariant`, `Cart`, `CartItem`, `Provider` |
| Persistence | `product_variants` (V153), `products` (V130) |
| CMS, external, device | CMS `dashboard/shop/providers/[providerId]/products` (probable) · external *not applicable* · device *not applicable* |
| Documented dependencies | Downstream DF-007, DF-008 |
| Implementation dependencies | [IL-05, IL-12](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-006 · CF-018 · Q-006 (Downstream checkout) |
| Runtime resources | Mandatory: test data (store, products, variants and reel). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No background-dependent reel caption colour (DR-196). `carts` and `cart_items` are not created by Flyway. CMS catalogue write endpoints not traced. |
| Rows | 69: 64 confirmed, 1 probable, 0 unverified, 2 missing, 2 n/a |

## Delivery operations

### DF-010

**Manage the delivery team** · Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Configure shared-delivery settings or invite a captain by name and mobile number. |
| Completion (ticket) | The invitation branch shows confirmation and a Pending Activation roster entry. The destination after Save Settings is open. |
| Entry point | Vendor view: dashboard *Deliveries* (`vendor_dashboard_screen.dart:78-89`) → Delivery menu → Delivery settings or Delivery team → Add captain → Invitation sent. |
| Mobile | Route `vendorDeliveryMenuScreen`, `vendorDeliverySettingsScreen`, `vendorDeliveryTeamScreen` and 2 more · screens `vendor_delivery_menu_screen`, `vendor_delivery_settings_screen`, `vendor_delivery_team_screen`, `vendor_add_captain_screen`, `captain_invite_sent_screen` · state `_saveSettings`, `_loadCaptains`, `_pendingCaptains`, `_sendInvitation` and 1 more · use cases *not found* · repositories `VendorDeliverySettingsRepository`, `VendorCaptainRepository` |
| API | 6 endpoint(s): `GET /api/v1/vendor/delivery/settings`, `PUT /api/v1/vendor/delivery/settings`, `GET /api/v1/vendor/delivery/captains`, `POST /api/v1/vendor/delivery/captains/invite`, `POST /api/v1/vendor/delivery/captains/{captainId}/resend-invite` and 1 more |
| Backend | Controllers `OrderDeliveryFlowControllers`, `DeliveryAdminController` (probable) · services `VendorDeliveryService`, `CaptainInviteSmsDispatcher`, `CaptainWaitingWindowService` · entities `VendorDeliverySettings`, `VendorCaptain`, `CaptainStatus`, `CaptainAvailability` |
| Persistence | `vendor_delivery_settings` (V96), `vendor_captains` (V96) |
| CMS, external, device | CMS *not found* · external `UnifiedSmsService` · device *not applicable* |
| Documented dependencies | Downstream DF-011 |
| Implementation dependencies | [IL-14, IL-18](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-012, Q-007, Q-023 · CF-011, CF-014, CF-016 · Q-012 (Branch) |
| Runtime resources | No flow-specific resource beyond the common prerequisites. Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No CMS page. No use case or repository. The backend admin API for vendor settings and captain suspension has no client. Screens UI-087 to UI-093 are implemented in the DF-011 activation screen. |
| Rows | 55: 50 confirmed, 1 probable, 0 unverified, 3 missing, 1 n/a |

### DF-011

**Join by vendor invitation** · Captain

| Item | Record |
|---|---|
| Objective (ticket scope) | Walk through verification, password creation, profile details and supporting documents. |
| Completion (ticket) | The captain submits the profile and documents. Activation authority and its timing require a decision. |
| Entry point | External person (invited captain, no account): SMS web link `/activate/{token}` (`CaptainInviteLandingController.kt:34`) → app deep link (`product_deep_link_handler.dart:110`) → activation wizard (`captain_activation_screen.dart`); a pending captain resumes after sign-in. |
| Mobile | Route `captainActivationScreen`, `handlePlatformRoute` · screens `captain_activation_screen` · state `_verifyPhone`, `_startResendCountdown`, `_savePasswordAndContinue`, `_submitActivation` · use cases *not found* · repositories `VendorCaptainRepository`, `UserRepository` |
| API | 7 endpoint(s): `GET /api/v1/public/captains/activation/{token}`, `POST /api/v1/public/captains/activation/{token}/verify-phone`, `POST /api/v1/public/captains/activation/{token}/set-password`, `POST /api/v1/public/captains/activation/{token}/complete`, `GET /api/v1/captain/activation` and 2 more |
| Backend | Controllers `CaptainControllers`, `CaptainInviteLandingController` · services `CaptainActivationService`, `CaptainInvitePageRenderer`, `UserManagementService` · entities `VendorCaptain`, `AppUser` |
| Persistence | `vendor_captains` (V96) |
| CMS, external, device | CMS `dashboard/shop/providers/document-types/drivers` (unverified) · external `product_deep_link_handler`, `UnifiedSmsService` · device *not applicable* |
| Documented dependencies | Upstream DF-010 |
| Implementation dependencies | — |
| Questions · conflicts · blocking | Q-011, Q-024 · CF-013 · Q-011 (Branch) |
| Runtime resources | Mandatory: accounts (inviting vendor); SMS or push (verification); test data (fictional documents). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No notification on verification (DS-111, DR-164). No approval state (DS-114; activation sets ACTIVE directly). The three-month document validity exists only as copy (DR-166). CMS document types not linked (unverified). |
| Rows | 61: 54 confirmed, 0 probable, 1 unverified, 5 missing, 1 n/a |

### DF-012

**Pick up and deliver an order** · Captain · also Vendor, System, Customer

| Item | Record |
|---|---|
| Objective (ticket scope) | Handle shared matching, pickup verification, transit, delivery verification or failure reporting. |
| Completion (ticket) | The delivered dashboard is shown on success. The alternative records the failure reason and acknowledgement in the revised layout. |
| Entry point | Captain view: captain shell (account switch `account_switch.dart:16`, delivery entry, push route `captain_orders`); work starts when a vendor assigns the order (DF-009, DF-018). |
| Mobile | Route `captainHomeScreen`, `captainWaitingSharedScreen`, `captainVerifyPickupScreen` and 3 more · screens `captain_home_screen`, `captain_waiting_shared_screen`, `captain_verify_pickup_screen`, `captain_order_row`, `captain_order_details_screen` and 3 more · state `_fetchBucket`, `_closeExpiredWindow`, `captainVerifyPickup`, `captainOutForDelivery` and 2 more · use cases *not found* · repositories `OrderCaptainAssignmentRepository`, `VendorCaptainRepository` |
| API | 16 endpoint(s): `GET /api/v1/captain/me`, `POST /api/v1/captain/availability`, `GET /api/v1/captain/orders?bucket=`, `GET /api/v1/captain/orders/{orderId}`, `POST /api/v1/captain/orders/{orderId}/proofs/pickup` and 11 more |
| Backend | Controllers `CaptainControllers`, `DispatchCourierController` · services `OrderDeliveryFlowService`, `CaptainOrderService`, `CaptainParcelProofService`, `SharedDeliveryMatchingJob`, `CaptainWaitingWindowService` and 2 more · entities `OrderCaptainAssignment`, `DeliveryFailureReason`, `deliveryPin`, `VendorCaptain` |
| Persistence | `order_captain_assignments` (V96), `package_code` (V96), `delivery_pin` (V97) |
| CMS, external, device | CMS *not found* · external `FirebaseNotificationService`, `AppPushEventType`, `fcm_push_navigation`, `delivery_maps` and 2 more · device `LockerServiceClientImpl`, `ReliableDeviceGatewayUnlocker`, `LockerDeviceGatewayFeignClient` and 2 more |
| Documented dependencies | Upstream DF-009 · Downstream DF-013 |
| Implementation dependencies | [IL-10, IL-14, IL-15, IL-16, IL-17, IL-18](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-004, Q-013 · CF-008, CF-023 · Q-004 (Branch) |
| Runtime resources | Mandatory: accounts (vendor, customer); test data (order assigned to the captain). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No live captain location. UI-096 shared-order notice exists only as a push. Home delivery accepts the PIN only (DR-099). No cash prompt before confirming (DR-102). |
| Rows | 106: 101 confirmed, 1 probable, 0 unverified, 4 missing, 0 n/a |

### DF-013

**Review history, earnings and profile** · Captain

| Item | Record |
|---|---|
| Objective (ticket scope) | Inspect order history, order-level earnings and profile actions. |
| Completion (ticket) | The chosen tab opens and an earnings detail can return to the earnings list. |
| Entry point | Captain view: bottom navigation in `CaptainHomeScreen` (`captain_home_screen.dart:436-460`): Orders (History chip), Earnings with detail, Profile with account switch and logout. |
| Mobile | Route `captainHomeScreen`, `captainEarningDetailScreen` · screens `captain_home_screen`, `captain_earning_detail_screen`, `captain_earnings_filter_sheet` · state `_loadEarnings`, `_loadBucket`, `switchToUserAccount`, `_logout` · use cases `LogoutUseCase` · repositories `OrderCaptainAssignmentRepository` |
| API | 3 endpoint(s): `GET /api/v1/captain/orders?bucket=HISTORY`, `GET /api/v1/captain/earnings`, `GET /api/v1/captain/me` |
| Backend | Controllers `CaptainControllers` · services `CaptainOrderService`, `CaptainEarningsFilter` · entities `OrderCaptainAssignment`, `VendorCaptain` |
| Persistence | `order_captain_assignments` (V96) |
| CMS, external, device | CMS `dashboard/settings/app-configs` (unverified) · external *not applicable* · device *not applicable* |
| Documented dependencies | Upstream DF-012 |
| Implementation dependencies | — |
| Questions · conflicts · blocking | Q-018 · — · Q-018 (Branch) |
| Runtime resources | Mandatory: test data (delivery history and earnings). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No contact-support action in the profile (DR-106). No shared-order tag on earnings (DR-105). No CMS earnings or payout page; the CMS captain share ratio is not read by the earnings service (unverified). |
| Rows | 40: 34 confirmed, 0 probable, 1 unverified, 3 missing, 2 n/a |

### DF-018

**Change an assigned captain** · Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Keep or unassign the current captain, choose a replacement, or open the contact action. |
| Completion (ticket) | Keep returns to the assigned order. Change reaches the selection and assignment state. Contact opens a Call/Cancel sheet. |
| Entry point | Vendor view: Order Details timeline actions *Change captain*, *Unassign* and *Contact* (`vendor_captain_timeline_actions.dart:37-73`); the picker reuses `AssignCaptainScreen` in reassign mode. |
| Mobile | Route `assignCaptainScreen`, `captainAssignedScreen` · screens `vendor_captain_timeline_actions`, `change_delivery_person_dialog`, `assign_captain_screen`, `captain_assigned_screen`, `order_details_screen` · state `_confirmChange`, `_confirmUnassign`, `_assignCaptain`, `ReassignCaptainEvent` and 3 more · use cases `GetOrderUseCase` · repositories `getOrderById`, `OrderCaptainAssignmentRepository` |
| API | 6 endpoint(s): `POST /api/v1/orders/{orderId}/reassign-captain`, `POST /api/v1/orders/{orderId}/unassign-captain`, `GET /api/v1/orders/{orderId}/available-captains`, `GET /api/v1/orders/{orderId}/details`, `GET /api/v1/vendor/delivery/captains` |
| Backend | Controllers `OrderDeliveryFlowControllers`, `OrderController`, `DeliveryAdminActionService` (probable) · services `OrderDeliveryFlowService`, `OrderService`, `CaptainHandoverRules`, `AppPushNotificationService` · entities `OrderCaptainAssignment`, `VendorCaptain`, `deliveryPersonId` |
| Persistence | `order_captain_assignments` (V96), `vendor_captains` (V96) |
| CMS, external, device | CMS *not found* · external `AppPushEventType`, `captain_common` · device *not applicable* |
| Documented dependencies | Upstream DF-009 |
| Implementation dependencies | [IL-14, IL-15](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-012 · CF-016 · Q-012 (Branch) |
| Runtime resources | Mandatory: accounts (two captains); test data (order with an assigned captain). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No CMS page. No use case or repository (raw Dio `OrderReassignCaptainApi`). DR-089 scheduled-service reassignment is a separate implementation for service agents. |
| Rows | 53: 48 confirmed, 1 probable, 0 unverified, 3 missing, 1 n/a |

## Lockers and parcels

### DF-014

**Receive an external delivery** · Locker owner · also External driver, System

| Item | Record |
|---|---|
| Objective (ticket scope) | Reserve space, share order credentials, verify driver entry and guide deposit with a separate locker OTP. |
| Completion (ticket) | The driver reaches the deposit completion state. The design describes an owner notification and collection. |
| Entry point | Customer (owner) view: My Orders & Lockers *Receive new order* (`locker_dashboard_screen.dart:903-914`) → QR and security-code screens; the external driver has no app and uses an SMS link to server pages under `/api/v1/public/delivery-unlock`. |
| Mobile | Route `qrCodeGeneratorScreen`, `unlockOrderWithQrScreen`, `PATH` · screens `qr_code_generator_screen`, `unlock_order_with_qr_screen`, `locker_qr_share_sheet`, `DeliveryUnlockService` · state `QrCodeGeneratorBloc`, `QrCodeGeneratorShowDisclaimer`, `QrCodeGeneratorReserved` · use cases *not found* · repositories `reserveLocker`, `alaBabeeApi.reserveQrOrderLocker`, `alaBabeeApi.getQrCode` and 1 more |
| API | 9 endpoint(s): `GET /api/v1/qr-orders/order-types`, `GET /api/v1/qr-orders/order-sizes`, `GET /api/v1/lockers/locations/{locationsId}/best-match-locker`, `POST /api/v1/qr-orders/reserve`, `POST /api/v1/qr-orders/qr-code` and 4 more |
| Backend | Controllers `QrOrderController`, `LockerController`, `DeliveryUnlockPublicController`, `OrderDeliveryFlowControllers` and 1 more · services `QrOrderService`, `DeliveryUnlockService`, `DeliverySecurityCodeService`, `AdminLockerServiceImpl`, `OrderLockerPickupService` · entities `LockerReservation`, `Order`, `DeliverySecurityCode`, `LockerDoorOpening` |
| Persistence | `locker_reservations` (V43), `delivery_security_codes` (V97), `locker_door_openings` (V138) |
| CMS, external, device | CMS `infrastructure/services/locker-operations.service.ts` (probable), `presentation/components/lockers/LockerDetailOverview.tsx` (probable) · external `DeliveryUnlockService`, `QrOrderService`, `AppPushNotificationService`, `OtpService` · device `DeliveryUnlockService`, `LockerServiceClientImpl`, `ReliableDeviceGatewayUnlocker` and 3 more |
| Documented dependencies | — |
| Implementation dependencies | [IL-09, IL-10, IL-19](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-004, Q-005, Q-020 · CF-010, CF-015 · Q-004 (Branch) |
| Runtime resources | Mandatory: accounts (external-driver access); locker data; locker hardware or gateway contract; SMS or push (credentials, locker OTP, owner notice). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | The driver page has no driver, order or map steps (UI-121 to UI-123). The order security code is generated but never consumed (`DeliverySecurityCodeService.kt:56`). Push to registered drivers is a TODO (`QrOrderService.kt:1245-1250`). No CMS view. |
| Rows | 86: 80 confirmed, 3 probable, 0 unverified, 3 missing, 0 n/a |

### DF-015

**Schedule a locker-to-locker dispatch** · Sender

| Item | Record |
|---|---|
| Objective (ticket scope) | Enter parcel details, check both lockers, review, deposit and record placement. |
| Completion (ticket) | Sender confirms placement in the sender locker. A missing hardware mapping has its own error state. |
| Entry point | Customer (sender) view: My Orders & Lockers *Schedule order dispatch* (`locker_dashboard_screen.dart:419-428`) → Dispatch intro → wizard (`schedule_order_dispatch_screen.dart:34`, user mode); the deposit resumes from the orders list. |
| Mobile | Route `scheduleDispatchDepositScreen`, `scheduleOrderDispatchScreen` (probable) · screens `schedule_order_dispatch_screen`, `schedule_dispatch_deposit_screen`, `dispatch_courier_sender_card` · state `_ScheduleOrderDispatchScreenState`, `isUserLockerFlow`, `_ScheduleDispatchDepositScreenState` · use cases *not found* · repositories *not found* |
| API | 11 endpoint(s): `GET /api/v1/user/dispatch/lookup-recipient`, `GET /api/v1/lockers/users/{userId}/accessible-locations`, `POST /api/v1/user/dispatch/check-lockers`, `POST /api/v1/user/dispatch/create`, `POST /api/v1/user/dispatch/{orderId}/open-sender-locker` and 6 more |
| Backend | Controllers `UserDispatchController`, `LockerController`, `FileUploadController`, `VendorDispatchController` · services `UserDispatchService`, `DispatchLockerCheckSupport`, `ReservationService`, `VendorDispatchService` · entities `Order`, `dispatchProofImageUrl`, `recipientLockerReservationId`, `LockerReservation`, `LockerDoorOpening` |
| Persistence | `orders` (V46), `dispatch_delivery_invitations` (V113), `locker_door_openings` (V138) |
| CMS, external, device | CMS `dashboard/locker-operations` (probable), `dashboard/admin/orders` (probable) · external `AppPushNotificationService`, `DispatchCourierNotifier`, `SmsService` · device `UserDispatchService`, `LockerServiceClientImpl`, `ReliableDeviceGatewayUnlocker` and 2 more |
| Documented dependencies | Downstream DF-016 |
| Implementation dependencies | [IL-06, IL-08, IL-09, IL-10](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-006, Q-005 · CF-009, CF-024 · Q-006 (Branch) |
| Runtime resources | Mandatory: locker data (sender and recipient lockers); locker hardware or gateway contract (deposit and hardware mapping). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No dispatch QR or access code after deposit (DS-155). No use case or repository. No CMS dispatch view. |
| Rows | 79: 72 confirmed, 4 probable, 0 unverified, 3 missing, 0 n/a |

### DF-016

**Move a parcel between lockers** · External driver · also System

| Item | Record |
|---|---|
| Objective (ticket scope) | Verify the order, navigate to pickup, collect from the sender locker and deposit at the recipient locker. |
| Completion (ticket) | After deposit, Done leads to a delivered-notification placeholder. |
| Entry point | External courier: SMS link `/d/{token}` (`DispatchCourierNotifier.kt:303-308`) to server-rendered guest pages, or an app deep link to `DispatchCourierScreen` for registered couriers; also from the locker dashboard and the captain view. |
| Mobile | Route `dispatchCourierScreen`, `RequestMapping` · screens `dispatch_courier_screen`, `dispatch_courier_job`, `DispatchGuestPageRenderer`, `DispatchInvitePageRenderer` · state `_DispatchCourierScreenState` · use cases *not found* · repositories *not found* |
| API | 6 endpoint(s): `GET /api/v1/user/dispatch/courier/jobs`, `POST /api/v1/user/dispatch/courier/invitations/{invitationId}/accept`, `POST /api/v1/user/dispatch/courier/orders/{orderId}/open-pickup-locker`, `POST /api/v1/user/dispatch/courier/orders/{orderId}/confirm-pickup`, `POST /api/v1/user/dispatch/courier/orders/{orderId}/open-dropoff-locker` and 1 more |
| Backend | Controllers `DispatchCourierController`, `DispatchInviteLandingController` · services `DispatchCourierService`, `DispatchCourierScheduledJobs` · entities `DispatchDeliveryInvitation`, `dispatchPickedUpAt`, `LockerReservation`, `LockerDoorOpening` |
| Persistence | `dispatch_delivery_invitations` (V113), `orders` (V113), `locker_door_openings` (V138) |
| CMS, external, device | CMS `dashboard/admin/orders` (probable) · external `DispatchCourierNotifier`, `AppPushNotificationService`, `OtpService`, `DispatchGuestPageRenderer` · device `DispatchCourierService`, `LockerServiceClientImpl`, `ReliableDeviceGatewayUnlocker` and 2 more |
| Documented dependencies | Upstream DF-015 |
| Implementation dependencies | [IL-09, IL-10, IL-13, IL-19](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-004, Q-005 · CF-010, CF-015 · Q-004 (Branch) |
| Runtime resources | Mandatory: accounts (external-driver access); locker data; locker hardware or gateway contract (collection and deposit); test data (scheduled dispatch). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No dispatch QR generation or scan (DS-156, DS-157). The driver does not enter a phone number (DR-114). One OTP covers both legs (DS-167). Recipient collection for dispatch orders not traced. No CMS view. |
| Rows | 80: 76 confirmed, 1 probable, 0 unverified, 3 missing, 0 n/a |

### DF-017

**Route a dispatch by recipient status** · Sender · also System · **whole flow blocked**

| Item | Record |
|---|---|
| Objective (ticket scope) | Implement the selected recipient-routing design, including the stop message and the destination choice. |
| Completion (ticket) | The unregistered path stops with a message. Eligible paths reach review and send. |
| Entry point | Customer (sender) view: the DF-015 wizard; routing happens after the recipient phone lookup (`schedule_order_dispatch_screen.dart:327-400`). There is no separate wizard. |
| Mobile | Route `MaterialPageRoute`, `scheduleOrderDispatchScreen` (probable) · screens `schedule_order_dispatch_screen`, `dispatch_recipient_map_picker` · state `_recipientDestination`, `DispatchRecipientDestination` · use cases *not found* · repositories *not found* |
| API | 3 endpoint(s): `GET /api/v1/user/dispatch/lookup-recipient`, `POST /api/v1/user/dispatch/check-lockers`, `POST /api/v1/user/dispatch/create` |
| Backend | Controllers `UserDispatchController` · services `DispatchRecipientLookup`, `UserDispatchService`, `DispatchRecipientDestinationRules`, `DispatchLockerCheckSupport`, `DispatchCourierService` · entities `deliveryMethod`, `recipientPhone` |
| Persistence | `orders` (V96) |
| CMS, external, device | CMS *not applicable* · external `dispatch_recipient_map_picker` · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-06, IL-08](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-006 · CF-009, CF-024 · Q-006 (Whole flow) |
| Runtime resources | Mandatory: locker data; Whole flow blocked (Q-006). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No stop message for an unregistered recipient (DS-171); the code lets the sender continue. The six-stage order (CF-024) cannot be matched one to one. |
| Rows | 36: 31 confirmed, 1 probable, 0 unverified, 2 missing, 2 n/a |

### DF-019

**Handle a pending locker purchase** · Customer

| Item | Record |
|---|---|
| Objective (ticket scope) | Show the existing-request prompt and its two choices. |
| Completion (ticket) | Customer can select Buy Another Locker or View Previous Request. The two destination screens are unverified. |
| Entry point | Customer view: Home *Buy your locker* tile (`dashboard_screen.dart:161-168`); the buy screen loads earlier requests and shows `PendingLockerPurchasePrompt` (`buy_locker_subscription_screen.dart:306`). |
| Mobile | Route `buyLockerSubscriptionScreen` · screens `buy_locker_subscription_screen` · state `_buyAnotherConfirmed`, `lockerOrderStageOf` · use cases *not found* · repositories `getMySubscriptionRequests`, `alaBabeeApi.getMySubscriptionRequests` |
| API | 2 endpoint(s): `GET /api/v1/locker-subscriptions/requests/my`, `POST /api/v1/locker-subscriptions/requests` |
| Backend | Controllers `LockerSubscriptionRequestController` · services `LockerSubscriptionRequestService` · entities `SubscriptionRequestStatus` |
| Persistence | `locker_subscription_requests` (V37) |
| CMS, external, device | CMS `presentation/components/lockers/LockerManagementDashboard.tsx`, `dashboard/locker-subscriptions` · external *not applicable* · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-06](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-014 · — · Q-014 (Branch) |
| Runtime resources | Mandatory: locker data (pending locker purchase). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No use case layer; the screen calls the repository directly. |
| Rows | 26: 23 confirmed, 0 probable, 0 unverified, 1 missing, 2 n/a |

### DF-021

**Manage and share locker access** · Locker owner · **whole flow blocked**

| Item | Record |
|---|---|
| Objective (ticket scope) | Present locker status and implement the approved door or full-access sharing behavior. |
| Completion (ticket) | Owner can choose a phone recipient and the intended access level described in help. |
| Entry point | Customer (owner) view: My Orders & Lockers *Manage my lockers* → members (`manage_my_lockers_screen.dart:237`); delegates arrive through a push invitation (`notification_navigation.dart:306-307`). |
| Mobile | Route `lockerMembersScreen`, `manageMyLockersScreen` · screens `manage_my_lockers_screen`, `manage_my_lockers_content`, `locker_door_control_button`, `personal_locker_door_control`, `locker_members_screen` and 3 more · state `ManageMyLockersBloc`, `LockerMembersBloc` · use cases `InviteLockerMemberUseCase`, `UpdateLockerMemberUseCase`, `LockerDashboardUseCase` · repositories `inviteMember`, `alaBabeeApi.inviteLockerMember`, `alaBabeeApi.loadLockerDashboard` |
| API | 8 endpoint(s): `GET /api/v1/locker-dashboard/user/{userId}`, `GET /api/v1/locker-dashboard/lockers/{lockerId}/door-control`, `POST /api/v1/locker-dashboard/lockers/{lockerId}/door-control/open`, `POST /api/v1/locker-dashboard/lockers/{lockerId}/door-control/confirm-closed`, `POST /api/v1/locker-subscriptions/{subscriptionId}/members` and 3 more |
| Backend | Controllers `UserLockerDashboardController`, `LockerMembershipController`, `EnhancedLockerSubscriptionController` · services `UserLockerDashboardService`, `PersonalLockerDoorControlService`, `LockerMembershipService`, `SharingLockerEnums` · entities `LockerSharing`, `UserSubscription`, `LockerDoorOpening` |
| Persistence | `locker_sharing` (V51), `locker_join_requests` (V142), `locker_door_openings` (V138) |
| CMS, external, device | CMS `presentation/components/lockers/LockerManagementDashboard.tsx`, `infrastructure/services/locker-subscription.service.ts`, `dashboard/lockers` · external `LockerMembershipNotifier`, `notification_navigation` · device `PersonalLockerDoorControlService`, `LockerServiceClientImpl`, `ReliableDeviceGatewayUnlocker` and 2 more |
| Documented dependencies | — |
| Implementation dependencies | [IL-06, IL-10](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-005, Q-004 · CF-010 · Q-005 (Whole flow) |
| Runtime resources | Mandatory: accounts (recipient account); locker data; locker hardware or gateway contract (door-level access); Whole flow blocked (Q-005). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No per-door selection for a delegate (DR-183); sharing grants a door count or owner access. No QR sharing. |
| Rows | 64: 64 confirmed, 0 probable, 0 unverified, 0 missing, 0 n/a |

### DF-027

**Buy, schedule and track a locker** · Customer · also Operations reviewer

| Item | Record |
|---|---|
| Objective (ticket scope) | Review the installation and payment method, submit the reservation and inspect order-to-activation progress. |
| Completion (ticket) | The reservation reaches confirmation. Tracking shows progress through the final operations stage. |
| Entry point | Customer view: Home *Buy your locker / Add new locker* (`dashboard_screen.dart:161-168`) → map flow → plan → CliQ payment proof → tracking; the admin approves in the CMS `locker-subscriptions` page. |
| Mobile | Route `buyLockerSubscriptionScreen`, `manageMyLockersScreen` · screens `buy_locker_subscription_screen`, `buy_locker_subscription_map_flow`, `manage_my_lockers_screen`, `manage_my_lockers_content`, `locker_order_tracking_card` · state `BuyLockerSubscriptionBloc`, `_onSubmitSubscriptionRequest`, `estimatedDeliveryDate`, `ManageMyLockersBloc` and 1 more · use cases `LockerDashboardUseCase` · repositories `createSubscriptionRequest`, `alaBabeeApi.createSubscriptionRequest`, `alaBabeeApi.getMySubscriptionRequests` and 1 more |
| API | 5 endpoint(s): `POST /api/v1/locker-subscriptions/requests`, `GET /api/v1/locker-subscriptions/requests/my`, `GET /api/v1/locker-subscriptions/plans`, `GET /api/v1/locker-locations`, `POST /api/v1/locker-subscriptions/requests/{requestId}/withdraw` |
| Backend | Controllers `LockerSubscriptionRequestController`, `EnhancedLockerSubscriptionController`, `LockerLocationController` · services `LockerSubscriptionRequestService`, `LockerRequestTracking` · entities `LockerSubscriptionRequest`, `LockerSubscriptionRequestEvent`, `LockerRequestPaymentProof` |
| Persistence | `locker_subscription_requests` (V37), `locker_subscription_request_events` (V134), `locker_request_payment_proofs` (V158) |
| CMS, external, device | CMS `dashboard/locker-subscriptions`, `presentation/components/lockers/LockerManagementDashboard.tsx`, `infrastructure/services/locker-subscription.service.ts` · external `AppPushNotificationService`, `buy_locker_subscription_map_flow` · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-06, IL-07](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-014, Q-002 · CF-019 · Q-014 (Branch) |
| Runtime resources | Mandatory: accounts (operations reviewer); locker data (locker catalogue and reservation); payment test mode (payment method); CMS access. Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | Fulfilment, activation and payment-proof admin endpoints have no CMS or app caller (DS-228). No exact date or time slot (DS-224; *within N days* chips). |
| Rows | 63: 60 confirmed, 1 probable, 0 unverified, 1 missing, 1 n/a |

## Gifts

### DF-020

**Send or receive a gift** · Gift sender · also Gift recipient, System

| Item | Record |
|---|---|
| Objective (ticket scope) | Handle gift origin, lookup, checkout or locker deposit, and the received-gift entry point. |
| Completion (ticket) | A sender reaches place-order confirmation or deposit instructions. A received gift is shown to the recipient. |
| Entry point | Customer view, as sender or recipient: dashboard *My Gifts* (`dashboard_screen.dart:170-176`) → My Gifts → send from a personal locker or a store; cart *Send as gift* (`cart_screen.dart:158-180`); profile QR scan. A courier joins the locker branch by phone or SMS link. |
| Mobile | Route `giftFlowEntryScreen`, `giftDepositFlowScreen`, `giftIncomingDetailScreen` and 3 more · screens `my_gifts_screen`, `gift_surprise_screen`, `gift_source_selection_sheet`, `gift_intro_cat_screen`, `gift_recipient_phone_sheet` and 10 more · state `_MyGiftsScreenState`, `_GiftSendDetailsScreenState`, `_GiftCartCheckoutScreenState`, `_GiftDepositFlowScreenState` and 2 more · use cases `SmartCheckoutUseCase` · repositories `smartCheckout`, `GiftInboxNotificationRepository` |
| API | 28 endpoint(s): `GET /api/v1/gifts/incoming/summary`, `POST /api/v1/gifts/incoming/read-all`, `GET /api/v1/gifts/incoming`, `GET /api/v1/gifts/incoming/{notificationId}`, `POST /api/v1/gifts/incoming/{notificationId}/read` and 23 more |
| Backend | Controllers `GiftLockerController`, `EnhancedCheckoutController`, `OrderDeliveryFlowControllers`, `FileUploadController` and 6 more · services `GiftRecipientResolutionService`, `GiftRecipientLookup`, `GiftLockerService`, `PersonalGiftService`, `GiftInboxService` and 11 more · entities `orders`, `giftSource`, `GiftSource`, `gift_inbox_notifications`, `gift_preferences` and 3 more |
| Persistence | `gift_inbox_notifications` (V52), `gift_preferences` (V76), `orders` (V79), `gift_incidents` (V74), `gift_configuration` (V75) |
| CMS, external, device | CMS `dashboard/admin/orders` (probable) · external `AppPushNotificationService`, `PushNotificationServiceImpl`, `FcmPushRoutes`, `fcm_push_navigation` and 1 more · device `LockerServiceClientImpl`, `ReliableDeviceGatewayUnlocker`, `LockerDeviceGatewayClient` and 3 more |
| Documented dependencies | — |
| Implementation dependencies | [IL-07, IL-08, IL-09, IL-10, IL-11, IL-12, IL-13](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-006, Q-002 · CF-020 · Q-006 (Branch) |
| Runtime resources | Mandatory: accounts (gift recipient); locker data; locker hardware or gateway contract (deposit branch); payment test mode (gift checkout). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No CMS gift administration; the admin gift APIs have no client. The recipient is notified by push and inbox only; the gift SMS setting is unused. No help screen (UI-149). Deposit records the door opening without a closure check. |
| Rows | 163: 154 confirmed, 4 probable, 0 unverified, 5 missing, 0 n/a |

## Account and onboarding

### DF-024

**Sign in or recover an account** · Customer

| Item | Record |
|---|---|
| Objective (ticket scope) | Present mobile sign-in, registration fields and SMS password recovery. |
| Completion (ticket) | The customer reaches the applicable sign-in, reset or registration form. Authentication success and error routing need confirmation. |
| Entry point | Pre-login visitor: splash → login (intro first on first launch); two-step login, phone then password (`login_screen.dart:28`); forgot and reset password; sign-up with OTP verification. |
| Mobile | Route `loginScreen`, `forgetPasswordScreen`, `resetPasswordScreen` and 2 more · screens `login_screen`, `login_and_rest_now`, `forget_password_screen`, `reset_password_screen`, `create_account_screen` and 2 more · state `LoginBloc`, `on<CheckPhoneBeforePasswordEvent>`, `ForgetPasswordBloc`, `ResetPasswordBloc` and 2 more · use cases `LoginUseCase`, `CheckPhoneUseCase`, `ForgotPasswordUseCase` and 5 more · repositories `login(LoginBody body)`, `checkPhoneRegistered`, `forgotPassword` and 5 more |
| API | 8 endpoint(s): `POST /api/auth/login`, `POST /api/auth/check-phone`, `POST /api/auth/forgot-password`, `POST /api/auth/verify-reset-code`, `POST /api/auth/reset-password` and 3 more |
| Backend | Controllers `AuthController` · services `AuthServices`, `OtpService` · entities `AppUser`, `UserSession` |
| Persistence | `app_users` (V112) |
| CMS, external, device | CMS `dashboard/admin/users` (probable), `dashboard/settings/sms` (unverified) · external `social_login_repository_imp`, `AuthServices`, `UnifiedSmsService`, `firebase_messaging_service` and 2 more · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-01, IL-02](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-011 · — · Q-011 (Branch) |
| Runtime resources | Mandatory: SMS or push (SMS password recovery); test data (unregistered number). Build 19: entry screens observable offline (sign-in, registration form); later steps need a backend. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | SMS delivery cannot be confirmed without the gateway contract. The CMS SMS settings page keeps local state only. UI-163 and UI-160 map structurally to one two-step screen. Only sign-up OTP verification was found for Q-011. |
| Rows | 78: 75 confirmed, 1 probable, 1 unverified, 0 missing, 1 n/a |

### DF-025

**Explore the introductory slides** · Customer

| Item | Record |
|---|---|
| Objective (ticket scope) | Navigate locker, gift and shopping slides with their pictured controls. |
| Completion (ticket) | The final slide offers Done. The destination after exit is unverified. |
| Entry point | Pre-login visitor on first launch: splash → language sheet → intro (`intro_screen.dart`) → *Get Started* → three-page carousel (`onboarding_screen.dart:24-42`) → *Done* → login. Observed in build 19 (RTB-E004 to RTB-E012). |
| Mobile | Route `introScreen`, `onboardingScreen` · screens `intro_screen`, `onboarding_screen`, `onboarding_nav_buttons`, `onboarding_view`, `first_run_language_screen` (unverified) · state `_OnboardingScreenState`, `OnboardingPrefs`, `LocalePrefs` · use cases `SharedPreferenceSaveDataUseCase`, `SharedPreferenceGetDataUseCase` · repositories `SharedPreferenceRepositoryImp` |
| API | *not applicable* |
| Backend | Controllers *not applicable* · services *not applicable* · entities *not applicable* |
| Persistence | *not applicable* |
| CMS, external, device | CMS *not found* · external *not applicable* · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-02](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-018 · — · Q-018 (Branch) |
| Runtime resources | No flow-specific resource beyond the common prerequisites. Build 19: fully observable in the isolated build 19 baseline. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No Next or Previous controls; slides change by swipe. `FirstRunLanguageScreen` has no route. No CMS management of the slides. |
| Rows | 30: 21 confirmed, 0 probable, 1 unverified, 1 missing, 7 n/a |

### DF-031

**Open account settings or contact support** · Customer or vendor · also Customer, Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Show issue/contact options and account preferences or role switching. |
| Completion (ticket) | Phone or WhatsApp support is offered, or the user sees the requested account action. |
| Entry point | Customer view: Account tab or drawer → AccountScreen; full *Contact support* screen; locker subscriber: Manage my lockers *Status & issues* sheet with phone and WhatsApp (`manage_my_lockers_screen.dart:344`). |
| Mobile | Route `manageMyLockersScreen`, `contactSupportScreen`, `accountScreen` and 1 more · screens `manage_my_lockers_screen`, `manage_my_lockers_content`, `contact_support_screen`, `account_widget`, `account_screen` and 5 more · state `ManageMyLockersBloc`, `AccountBloc`, `on<SetVendorViewEvent>`, `AccountViewPrefs` · use cases `LockerDashboardUseCase`, `LoadProfileUseCase` · repositories `loadLockerDashboard`, `loadProfile()` |
| API | 5 endpoint(s): `GET /api/v1/locker-dashboard/user/{userId}`, `GET /api/auth/profile`, `GET /api/v1/gifts/preferences`, `PUT /api/v1/gifts/preferences`, `POST /api/v1/support/tickets` |
| Backend | Controllers `UserLockerDashboardController`, `AuthController`, `GiftLockerController`, `CustomerSupportController` · services `UserLockerDashboardService`, `GiftPreferenceServiceImpl`, `CustomerSupportService` · entities `GiftPreference`, `AppUser` |
| Persistence | `gift_preferences` (V76) |
| CMS, external, device | CMS `dashboard/locker-support` (probable) · external `manage_my_lockers_screen`, `contact_support_screen`, `CustomerSupportService` · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-03](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-018 · — · Q-018 (Branch) |
| Runtime resources | No flow-specific resource beyond the common prerequisites. Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | The gift preferences screen has a route but no caller (UI-252, DR-204). *Status & issues* shows no status list. No vendor route to it. Support numbers are compile-time constants, not CMS-configurable. |
| Rows | 49: 42 confirmed, 5 probable, 0 unverified, 1 missing, 1 n/a |

## Merchant tools

### DF-028

**Register a shop and manage its catalogue** · Vendor · also Vendor applicant

| Item | Record |
|---|---|
| Objective (ticket scope) | Submit shop details and documents, create a product with variants and images, or manage a category. |
| Completion (ticket) | Application shows under review, product creation is offered, or category deletion reaches its confirmation state. |
| Entry point | Customer applying as vendor: Account *Switch to vendor account* without a provider → Become a vendor → Complete profile → Under review (`personal_widget.dart:69-95`). Approved vendor: My Shop *+* menu → product or category (`vendor_shop_screen.dart:342-372`). |
| Mobile | Route `becomeVendorScreen`, `completeProfileScreen`, `underReviewScreen` and 3 more · screens `become_vendor_screen`, `complete_profile_screen`, `basic_information_view`, `physical_address_view`, `under_review_screen` and 9 more · state `CompleteProfileBloc`, `completeProviderProfileUseCase.execute`, `CreateProductBloc`, `ManageCategoriesBloc` and 2 more · use cases `VendorDocumentUseCase`, `UploadLogoUseCase`, `CompleteProviderProfileUseCase` and 6 more · repositories `loadDocument()`, `uploadFile(File file)`, `completeProviderProfile` and 5 more |
| API | 10 endpoint(s): `GET /api/v1/document-types?ownerType=PROVIDER`, `POST /api/v1/files/upload`, `POST /api/v1/providers`, `GET /api/v1/product-categories/{categoryId}/attribute-template`, `POST /api/v1/products` and 5 more |
| Backend | Controllers `DocumentTypeController`, `FileUploadController`, `ProviderController`, `ProductAttributeTemplateController` and 4 more · services `ProviderService`, `ProductService`, `CategoryService`, `ProviderReviewEmailDispatcher` · entities `Provider`, `provider_documents`, `Product`, `ProductVariant`, `ProductImage` and 1 more |
| Persistence | `providers` (V106), `document_types` (V100), `products` (V130), `categories` (V143) |
| CMS, external, device | CMS `dashboard/shop/providers/pending`, `infrastructure/services/shop-admin.service.ts`, `dashboard/shop/providers/document-types` (probable) and 1 more · external `vendor_store_map_panel`, `AppPushNotificationService` (probable) · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-03, IL-04, IL-05](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-011, Q-016 · — · Q-011 (Branch) |
| Runtime resources | Mandatory: accounts (vendor applicant); test data (fictional documents and images). Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No photo-guidance screen (UI-190, DR-205). No vendor rotation or 360° upload (DS-244). DR-207 not mapped. CMS category and product write calls not traced. Registration collects no bank details. |
| Rows | 92: 87 confirmed, 4 probable, 0 unverified, 0 missing, 1 n/a |

### DF-029

**Apply for AI Reels** · Vendor

| Item | Record |
|---|---|
| Objective (ticket scope) | Present the application action and review acknowledgement. |
| Completion (ticket) | The application-under-review confirmation is visible. |
| Entry point | Vendor view: dashboard *AI Reels* promo card (`vendor_dashboard_screen.dart:64`) → info → apply → submitted; a second entry from the DF-028 product images step. |
| Mobile | Route `aiReelsInfoScreen`, `aiReelsApplicationSubmittedScreen` · screens `ai_reels_info_screen`, `ai_reels_application_submitted_screen`, `ai_reels_promo_card`, `vendor_admin_video_notice` · state `_AiReelsInfoScreenState`, `AiReelsCardState`, `_AiReelsPromoCardState` · use cases `SubmitAiReelApplicationUseCase`, `GetCurrentAiReelApplicationUseCase` · repositories `submitAiReelApplication`, `getCurrentAiReelApplication` |
| API | 2 endpoint(s): `POST /api/v1/providers/{providerId}/ai-reel-applications`, `GET /api/v1/providers/{providerId}/ai-reel-applications/current` |
| Backend | Controllers `ProviderController`, `AdminAiReelApplicationController` (file `ProviderAiReelApplicationController.kt`) · services `AiReelApplicationService` · entities `ProviderAiReelApplication` |
| Persistence | `provider_ai_reel_applications` (V68) |
| CMS, external, device | CMS *not found* · external `AppPushNotificationService` (probable) · device *not applicable* |
| Documented dependencies | — |
| Implementation dependencies | [IL-04](#implementation-dependencies) |
| Questions · conflicts · blocking | Q-018 · — · Q-018 (After submission) |
| Runtime resources | No flow-specific resource beyond the common prerequisites. Build 19: not observable offline beyond the sign-in screen. See [README 27.3](README.md#273-flow-specific-resources). |
| Gaps | No CMS reviewer page for the admin AI-reel API (Q-018). Vendor handling of the review push not traced. |
| Rows | 34: 30 confirmed, 2 probable, 0 unverified, 1 missing, 1 n/a |

## Vendor banking

Supplementary cross-flow area (decision D10). It has no flow ticket and no DF number, and the flow count stays 29. Its records are reconciled in [FLOWS.md](FLOWS.md#vendor-banking).

| Item | Record |
|---|---|
| Records | 12 rules (11 linked to no flow; DR-150 linked to DF-004, DF-005); 6 bank-board screens (UI-048, UI-264, UI-265, UI-266, UI-267, UI-268); Q-017; CF-025 |
| Entry point | Vendor view: Delivery menu *Payment details* (`vendor_delivery_menu_screen.dart:52-58`); the same form opens as a recovery path when accepting a bank-transfer order is refused (422). A separate bank form sits in the DF-004/DF-005 service setup (`service_info_view.dart:264`). |
| Two separate forms | **Delivery payment details**: bank, holder, IBAN, CliQ; `GET/PUT /api/v1/vendor/delivery/payment-details`; table `provider_payment_details` (V96); used by order payment. **Service setup bank details**: bank, holder, IBAN, account number, payment note; table `vendor_services` bank columns (V80); used by subscription payment. Both share `BankNameField`, `GET /api/v1/banks`, `JordanBanks` and `BankAccountRules`. |
| Not reachable from | Shop registration and vendor onboarding (DF-028), vendor settings and profile; customer screens only display the saved details (DF-001, DF-003, DF-008, gift checkout) |
| Mobile | Route `vendorPaymentDetailsScreen`, `vendorServiceSetupScreen` · screens `vendor_payment_details_screen`, `vendor_payment_details_form`, `bank_name_field`, `bank_details_form`, `bank_details_card` and 1 more · state `_VendorPaymentDetailsScreenState`, `vendorPaymentDetailsErrors`, `vendorServiceBankDetailsErrorKey`, `_onSetBankDetails` and 1 more · use cases *not found* · repositories `createVendorService`, `updateVendorService` |
| API | 6 endpoint(s): `GET /api/v1/banks`, `GET /api/v1/vendor/delivery/payment-details`, `PUT /api/v1/vendor/delivery/payment-details`, `POST /api/v1/vendor/subscription-services/services`, `PUT /api/v1/vendor/subscription-services/services/{id}` and 1 more |
| Backend | Controllers `BankDirectoryController`, `OrderDeliveryFlowControllers`, `VendorSubscriptionServiceController`, `DeliveryAdminController` and 1 more · services `JordanBanks`, `BankAccountRules`, `VendorDeliveryService`, `VendorServiceSetupService`, `OrderWorkflowService` and 1 more · entities `ProviderPaymentDetails`, `bankName`, `platform_payment_details` |
| Persistence | `provider_payment_details` (V96), `vendor_services` (V80), `platform_payment_details` (V158) |
| CMS, external, device | CMS *not found* · external *not applicable* · device *not applicable* |
| Implementation dependencies | [IL-11](#implementation-dependencies) |
| Not to be confused with | `platform_payment_details` (`main/settings/payment`, the platform's own CliQ and bank details for locker purchases) and `locker_banks` (device cabinet banks) |
| Gaps | No CMS view or verification of vendor bank details. The bank list is a fixed backend constant (`JordanBanks`). No duplicate-account check (DR-213) and no masking (DR-214). No use case layer. |
| Rows | 56: 52 confirmed, 0 probable, 0 unverified, 2 missing, 2 n/a |
