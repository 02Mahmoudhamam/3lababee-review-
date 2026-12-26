# DF-024 · Sign in or recover an account: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Let an existing customer sign in with a mobile number and password, recover a forgotten password with an SMS code, or start a new account. Implemented: the same sign-in also serves the vendor and captain roles of the same account. |
| Main users | Existing and new customers. Implemented: vendors and captains sign in on the same screens. |
| Current implementation | A Flutter sign-in screen with two steps (phone, then password), a forgot-password screen, a reset screen with a 6-digit SMS code, and a sign-up form. Kotlin auth endpoints with an in-memory code store, login rate limits and lockout, and BCrypt password hashes. The app keeps tokens in shared preferences. |
| Main observations | Observed offline in build 19, in English, Arabic and at 130 % font size: the phone step, its validation and offline message, the country picker, the sign-up form with all five fields marked required, the leave confirmation, and the Terms of use and Privacy policy pages, which show placeholder text. Source-derived: the reset code can be checked with no attempt limit; three failed reset submissions block recovery for a number until the server restarts; the app accepts passwords the server rejects; wrong reset codes return HTTP 500; check-phone reveals registered numbers with no request limit; Remember me stores the password in plain preferences; phone-code verification reactivates deactivated accounts. |
| Evidence limitations | No backend or test accounts, so the password step, authentication results, recovery and sign-up submission could not be reached ([RUNTIME.md](../RUNTIME.md)). Figma is unavailable (D06). iOS was not tested. TalkBack was not exercised. Any gateway or proxy controls in front of the API are unknown. |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 13 Approve, 0 Reject, 2 Notes only; whole flow Notes only. Draft before revalidation: Design: Notes only. Q-011 must settle verification and error handling (DS-198, DS-200). The screens and the three rules are approved. Implementation: Partial Match. The entry screen and the sign-up branch match in build 19. The rest is source-derived, and recovery has confirmed defects in source. Fifteen findings: one Critical, six High, four Medium, four Low. |
| Draft status | Review Draft Complete, Static Assessment Complete, Runtime Partially Verified, Awaiting Mahmoud Approval |
| Coverage | Steps 4/4 · screen-at-step items 8/8 · rules 3/3 · acceptance criteria 3/3 · linked Q 1 · linked CF 0 · findings 15 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-024 · Sign in or recover an account |
| Domain | Account and onboarding |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-024 · `local/workbooks/DF-024.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-024) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Sign in or recover an account. |
| Business area | Account and onboarding |
| Actors | Primary: Customer · others: none |
| Trigger | Open Welcome Back. |
| Preconditions | Existing customer has a registered mobile number for recovery. New accounts use the sign-up branch. |
| Inputs | Not stated in the ticket. Implemented: a mobile number with a dialling code and a password, with optional Remember me; for recovery, the registered number, a 6-digit SMS code, a new password and its confirmation; for sign-up, name, e-mail, password, confirmation, mobile number and agreement to the terms; or a Google account. |
| Outputs | Not stated in the ticket. Implemented: access and refresh tokens and the profile stored on the device, then the home screen or the account's last vendor or captain view. Recovery changes the password and ends all sessions. Sign-up creates an inactive account and sends one verification code by e-mail and SMS. |
| Completion condition | The customer reaches the applicable sign-in, reset or registration form. Authentication success and error routing need confirmation. |
| Upstream dependencies | None |
| Downstream handoffs | None |
| Blocking decision | Branch · Q-011 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-199 requests the registered mobile for recovery. | Source-derived: the forgot-password screen asks for *the phone number registered on your account* and says a 6-digit code will be sent by SMS. Not observed in build 19: the password step that leads there needs a backend answer. Met in source. | Partially Collected | DF-024-E022, DF-024-E024 |
| AC-2 | DS-200 shows code, new password and confirmation. | Source-derived: the reset screen takes a 6-digit code, then shows the new password and confirmation fields once the server accepts the code. Not observed. Met in source, in sequence. | Partially Collected | DF-024-E026 |
| AC-3 | DS-201 displays required registration fields. | Observed in build 19 in English and Arabic: Name, Email, Password, Confirm Password and Phone each carry a required asterisk. Traced to `TextFieldName` and the form validators. Met. | Verified | DF-024-E007, DF-024-E017, DF-024-E030 |

### Current journey (As-Is)

Observed in build 19, offline: a signed-out start after onboarding opens the phone step (*Welcome back*). *Continue* validates the number on the device; with a valid number the app sends it to the server and, offline, shows a red *No internet connection* banner and keeps the number. *Register here* opens the sign-up form; system Back asks *Leave sign up?*, and *Leave* returns to the phone step with the number kept. The Google button opens the system Google account flow.

Implemented, not observed: with a registered number the same screen switches to the password step, which offers *Login*, *Forgot Password?*, Remember me and, when enabled, biometric sign-in. *Forgot Password?* opens recovery: the registered number, *Send code*, then the reset screen (code, then new password and confirmation), a success screen and *Login*. A submitted sign-up opens account verification, outside the mapped steps.

```mermaid
flowchart LR
  A["Phone step UI-163 (Observed)"] -- "Continue, valid number" --> C{"check-phone (Implemented)"}
  A -- "Continue offline" --> O["Red banner, number kept (Observed)"]
  C -- "registered, verified, active" --> P["Password step UI-160"]
  C -- "otherwise" --> N["Message: not registered"]
  P -- "Login" --> H["Home, vendor or captain view"]
  P -- "Forgot Password?" --> F["Forgot password UI-161"]
  F -- "Send code" --> R["Reset UI-188: code, then new password and confirmation"]
  R -- "Continue" --> S["Success screen"] -- "Login" --> A
  A -- "Register here" --> U["Sign up UI-187 (Observed)"]
  U -- "Sign Up" --> V["Verify account (outside this flow)"]
  U -. "Back, Leave (Observed)" .-> A
  A -- "Google (Observed)" --> G["System Google account flow"]
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-198 · Continue with the entered mobile number

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Continue with the entered mobile number — Existing customer |
| Expected system response (Designed) | Welcome and mobile sign-in → Password login (Depicted states • transition inferred) |
| Observed in build 19 | Observed: sign-in opens on the phone step: *Welcome back*, *What's your mobile number?*, Phone* with +962 and the hint 7XXXXXXXX, *Continue*, *Don't have an account? Register here*, *Or continue with* and a Google button. There is no guest entry and no language control. *Continue* with an empty field shows *This field is required* (Arabic *هذا الحقل مطلوب*); with five digits, *Please enter valid phone number*; with a fictional nine-digit number, the red banner *No internet connection. Check your network and try again.*, and the number stays. The password step was not reached: it follows a server check that needs a backend. |
| Source-derived behaviour (Implemented) | Implemented: one screen with two steps (`_LoginStep`). *Continue* checks for 7 to 15 digits and then calls `POST auth/check-phone`. A registered number switches the screen to the password step (UI-160); otherwise the field shows *This phone number is not registered. Please create an account first.* The password step calls `POST auth/login`, then `GET auth/profile`, and routes to the home screen or to the account's last vendor or captain view (DF-024-E020, DF-024-E022). Server: check-phone treats a number as registered only when the account is verified and active. Login allows 5 attempts per 15 minutes per number and 20 per IP, and locks the number for 30 minutes after 5 wrong passwords (DF-024-E023). |
| Source-derived reading | Consistent |
| Next state | Password step (UI-160), when check-phone reports the number as registered |
| Alternative branches | *Register here* (DS-201). Google sign-in through the system account flow (DF-024-E014). With Remember me on, the saved number and password are filled in and the screen opens on the password step (DF-024-F006). |
| Error scenarios | Empty or short number, and no network (observed). Implemented: an unregistered, unverified or inactive account all get the same *not registered* message, and a correct password during lockout is reported as wrong (DF-024-F008). A 7- or 8-digit Jordanian number passes the app and fails at the server with English text (DF-024-F012). Bulk number lookups are not limited (DF-024-F005). |
| Screens | UI-163, UI-160 |
| Rules | — |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-024-E001, DF-024-E002, DF-024-E003, DF-024-E004, DF-024-E005, DF-024-E006, DF-024-E014, DF-024-E015, DF-024-E016, DF-024-E020, DF-024-E021, DF-024-E022, DF-024-E023, RTB-E014 |
| Findings | DF-024-F005, DF-024-F006, DF-024-F008, DF-024-F010, DF-024-F011, DF-024-F012, DF-024-F013, DF-024-F014 |
| Outstanding questions | Q-011: which message and route apply to unregistered, unverified, inactive and locked accounts, and whether the phone step may reveal that a number is registered |

### DS-199 · Select Forget password

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Select Forget password — Cannot recall password |
| Expected system response (Designed) | Password login → Forgot password (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: the password step needs a check-phone answer from a backend, which the isolated session does not have. |
| Source-derived behaviour (Implemented) | Implemented: the password step shows *Forgot Password?* (`reset_now`), which opens the forgot-password screen. That screen asks for the phone number registered on the account (+962 by default, nine digits starting 77, 78 or 79 for Jordan) and says a 6-digit code will be sent by SMS. *Send code* is enabled only for a valid number (DF-024-E022, DF-024-E024). |
| Source-derived reading | Consistent |
| Next state | Forgot password (UI-161) |
| Alternative branches | System Back returns to the password step. |
| Error scenarios | Implemented: an invalid number keeps *Send code* disabled. Nothing else can fail at this step; the request is sent at DS-200. |
| Screens | UI-160, UI-161 |
| Rules | DR-191 |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-024-E022, DF-024-E024 |
| Findings | — |
| Outstanding questions | — |

### DS-200 · Enter the SMS code and choose a new password

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Enter the SMS code and choose a new password — Recovery requested |
| Expected system response (Designed) | Forgot password → Reset password (Depicted states • transition inferred) |
| Observed in build 19 | Not observed: recovery is reached from the password step, which needs a backend. |
| Source-derived behaviour (Implemented) | Implemented: *Send code* calls `POST auth/forgot-password`; on success the app opens the reset screen with the masked number. The server sends a 6-digit SMS code, valid for 15 minutes, only to an active account, and answers the same way for unknown numbers. The reset screen takes the code and checks it with `POST auth/verify-reset-code`, then shows the new password and confirmation fields. *Continue* calls `POST auth/reset-password`, which ends all sessions, and the app opens a success screen with *Login*. The app allows five resends, 90 seconds apart (DF-024-E024 to DF-024-E027). |
| Source-derived reading | Partly consistent |
| Next state | Success screen, then sign-in |
| Alternative branches | Resend the code; system Back to the forgot-password screen. |
| Error scenarios | Implemented: a wrong or expired code returns HTTP 500 and the app shows *INTERNAL_SERVER_ERROR* (DF-024-F004). Code checks have no attempt limit (DF-024-F001). A password the server rejects spends the code (DF-024-F003). Three failed submissions block recovery for the number until the server restarts (DF-024-F002). An SMS failure, a rate limit and an inactive account all receive the success reply (DF-024-F008). |
| Screens | UI-161, UI-188 |
| Rules | DR-192 |
| Design decision | Notes only |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence confidence | Medium |
| Evidence IDs | DF-024-E021, DF-024-E024, DF-024-E025, DF-024-E026, DF-024-E027, DF-024-E028, DF-024-E029 |
| Findings | DF-024-F001, DF-024-F002, DF-024-F003, DF-024-F004, DF-024-F008 |
| Outstanding questions | Q-011: the SMS delivery and retry contract, code expiry, attempt limits and the message for each failure |

### DS-201 · Choose sign-up

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Choose sign-up — New account |
| Expected system response (Designed) | Welcome and mobile sign-in → Sign up (Depicted states • transition inferred) |
| Observed in build 19 | Observed: *Register here* opens *Sign Up* with Name*, Email*, Password*, Confirm Password*, Phone* (+962), the agreement *I agree to the Terms of use and Privacy policy* and a disabled *Sign Up*; in Arabic, *إنشاء حساب* (English translation: "Create account"). Invalid values show field messages. System Back opens *Leave sign up?* / *Your information will be lost if you leave now.*; *Leave* returns to sign-in with the number kept. Session 1 agrees (RT-11, RT-12). |
| Source-derived behaviour (Implemented) | Implemented: the link pushes `createAccountScreen`. *Sign Up* is enabled only when the terms are ticked and every field is valid. Submitting calls `POST auth/register` and opens the verify-account screen (DF-024-E030, DF-024-E031). |
| Source-derived reading | Consistent |
| Next state | Sign up (UI-187) |
| Alternative branches | Leave confirmation; the Terms of use and Privacy policy pages; Google sign-up, which skips the agreement (DF-024-F007). |
| Error scenarios | Invalid inputs (observed). Implemented: the server's password rule is stricter than the app's (DF-024-F003); names shorter than 10 characters are refused (DF-024-F015); server errors appear as raw English text or *Error* (DF-024-F008). |
| Screens | UI-163, UI-187 |
| Rules | DR-193 |
| Design decision | Approve |
| Implementation assessment | Verified Match |
| Evidence status | Verified |
| Evidence confidence | High |
| Evidence IDs | DF-024-E001, DF-024-E007, DF-024-E012, DF-024-E013, DF-024-E017, DF-024-E018, DF-024-E030, RTB-E015, RTB-E016, RTB-E017 |
| Findings | DF-024-F003, DF-024-F007, DF-024-F015 |
| Outstanding questions | — |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-198 | UI-163 | Sites 93:872 | Welcome and mobile sign-in: Screen | Approve | Verified Match | Verified | DF-024-E001, DF-024-E002, DF-024-E003, DF-024-E004, DF-024-E005, DF-024-E006, DF-024-E015, DF-024-E016, DF-024-E019, DF-024-E020 | The phone step is built as the handoff describes: number entry with a dialling code, *Continue*, the sign-up link and Google. Validation and the offline message are observed in both languages and at 130 %. Visual equivalence with the node is not claimed. In Arabic the code reads 962+ (DF-024-F011); icon controls have no labels (DF-024-F010); no language control (DF-025-F001). |
| DS-198 | UI-160 | Sites 70:552 | Password login: Screen | Approve | Unverified | Partially Collected | DF-024-E022 | Implemented as the second state of the sign-in screen: password field, Remember me, biometric button, *Forgot Password?* and *Login*; the guest button is switched off (DF-025-E031). Not reached offline. |
| DS-199 | UI-160 | Sites 70:552 | Password login: Screen | Approve | Unverified | Partially Collected | DF-024-E022 | The *Forgot Password?* link exists in source. Not reached offline. |
| DS-199 | UI-161 | Sites 70:734 | Forgot password · Status or form state | Approve | Unverified | Partially Collected | DF-024-E024 | Asks for the registered number and announces a 6-digit SMS code. Source only. |
| DS-200 | UI-161 | Sites 70:734 | Forgot password · Status or form state | Approve | Unverified | Partially Collected | DF-024-E024, DF-024-E025 | *Send code* leads to the reset screen. The server's reply is the same whether or not a code was sent (DF-024-F008). |
| DS-200 | UI-188 | Sites 639:652 | Reset password · Screen | Approve | Unverified | Partially Collected | DF-024-E026 | Code entry first; new password and confirmation after the code is accepted. The handoff links DR-192 to UI-161 as well; whether the design puts the code on UI-161 or UI-188 is unverified (Figma). |
| DS-201 | UI-163 | Sites 93:872 | Welcome and mobile sign-in: Screen | Approve | Verified Match | Verified | DF-024-E001, DF-024-E013, DF-024-E015, DF-024-E030 | *Register here* is present in both languages and opens sign-up. |
| DS-201 | UI-187 | Sites 620:906 | Sign up: Screen | Approve | Verified Match | Verified | DF-024-E007, DF-024-E008, DF-024-E009, DF-024-E017, DF-024-E030 | Five required fields with asterisks, the terms agreement, and *Sign Up* disabled until the form is valid. The linked Terms and Privacy pages are placeholders (DF-024-F007). |

### Screen observations

- **Language.** Sign-in, sign-up and the leave dialog are fully translated and mirrored in Arabic. The dialling code is reversed to 962+ (DF-024-F011). Neither screen offers a language control (DF-025-F001). The country picker lists country names in their own languages: the Arab favourites appear in Arabic script even in the English app, followed by entries such as Åland, Shqipëria and an Armenian-script name.
- **Hierarchy and copy.** The phone step has one field and one primary button. The separator *or* is followed by *Or continue with*, which repeats the word.
- **Feedback.** Validation messages appear under the field, and the offline error appears as a red banner. The number is kept after an error and after leaving sign-up.
- **Required fields and disabled state.** All five sign-up fields carry an asterisk. *Sign Up* stays disabled until every field is valid and the terms are ticked. The only password guidance is the 8-character minimum (DF-024-F003).
- **Accessibility.** At 130 % font size in Arabic nothing is clipped. The Google button, the back button, both password toggles and the picker's close button expose no label, and the picker's search field has no hint (DF-024-F010). TalkBack itself was not exercised.

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

### DR-191 · Password recovery asks for the account’s registered phone number.

| Field | Value |
|---|---|
| Requirement | Password recovery asks for the account’s registered phone number. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Cannot recall password |
| Enforced at | Client (forgot-password screen) and server (recovery is keyed by phone number) |
| Implementation behaviour | Implemented: the forgot-password screen asks for a phone number, with the subtitle *Enter the phone number registered on your account. We'll text you a 6-digit code.* Jordanian numbers need nine digits starting 77, 78 or 79. The server normalizes the number and sends a code only to an active account (DF-024-E024, DF-024-E025). |
| User-facing behaviour | Unverified: not reached in build 19. |
| Exceptions | Implemented: unknown and inactive numbers receive the same success reply and no SMS (DF-024-F008). Non-Jordanian dialling codes can be chosen. |
| Consistency | The same phone field is used on sign-in and sign-up. Sign-in accepts 7 to 15 digits for +962, while recovery requires exactly nine (DF-024-F012). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-024-E022, DF-024-E024, DF-024-E025 |
| Rationale | The rule is clear and fits phone-first accounts. Q-011 decides verification and error handling, not which identifier recovery asks for, so it does not affect this rule. The source reading is consistent with the rule. |
| Findings | DF-024-F008 |

### DR-192 · The reset screen requests a code, a new password and confirmation.

| Field | Value |
|---|---|
| Requirement | The reset screen requests a code, a new password and confirmation. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when Recovery requested |
| Enforced at | Client (reset screen) and server (reset-password requires the code and a new password) |
| Implementation behaviour | Implemented: 6-digit code entry with SMS autofill. Once the server accepts the code, the new password and confirmation fields appear, and *Continue* requires at least 8 characters and matching values (DF-024-E026). The server compares the code with the stored reset code and the in-memory code, then applies its password rule (DF-024-E027). |
| User-facing behaviour | Unverified: not reached in build 19. |
| Exceptions | The password fields appear only after the code is accepted. The error handling is defective (DF-024-F001 to DF-024-F004). |
| Consistency | The confirmation is checked on the client only, which is normal. The client password rule is weaker than the server's (DF-024-F003). |
| Design decision | Approve |
| Implementation assessment | Unverified |
| Evidence status | Partially Collected |
| Evidence IDs | DF-024-E026, DF-024-E027 |
| Rationale | All three inputs are requested. Q-011 does not change which inputs the reset screen asks for. The source reading is consistent with the rule. |
| Findings | DF-024-F001, DF-024-F002, DF-024-F003, DF-024-F004 |

### DR-193 · The sign-up form marks name, email, password, confirmation and mobile number as required.

| Field | Value |
|---|---|
| Requirement | The sign-up form marks name, email, password, confirmation and mobile number as required. |
| Supporting evidence | Handoff: Explicit design text · UI presentation · Approval pending; actor Customer; when New account |
| Enforced at | Client (asterisks, validators and the disabled button) and server (input validation and password rule) |
| Implementation behaviour | Implemented: `TextFieldName` adds a red asterisk unless a field is marked optional, and all five fields use it. Validators: name at least 10 characters, e-mail format, password at least 8 characters, matching confirmation, and the Jordanian nine-digit rule for +962 (DF-024-E030). The server validates the same fields and the full password rule (DF-024-E031). |
| User-facing behaviour | Observed: all five labels show an asterisk in English and Arabic (DF-024-E007, DF-024-E017). Invalid values show field messages (DF-024-E008, DF-024-E009). |
| Exceptions | Google sign-up does not use the form. |
| Consistency | The client password rule is weaker than the server's (DF-024-F003). The 10-character name minimum is not in the handoff (DF-024-F015). |
| Design decision | Approve |
| Implementation assessment | Verified Match |
| Evidence status | Verified |
| Evidence IDs | DF-024-E007, DF-024-E008, DF-024-E009, DF-024-E017, DF-024-E030, DF-024-E031 |
| Rationale | The required markings match the rule in build 19 and in source. Q-011 concerns verification and error handling after submission and does not change which fields are marked required. |
| Findings | DF-024-F003, DF-024-F015 |

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Sign-in and recovery guard access to customers' orders, lockers, gifts and personal data. Three business risks: an unauthenticated party can take over an account by guessing the reset code; every new customer agrees to placeholder terms and no acceptance is recorded; and the list of registered numbers can be harvested. | DF-024-E010, DF-024-E011, DF-024-E023, DF-024-E027, DF-024-E029, DF-024-E031 | DF-024-F001, DF-024-F005, DF-024-F007, DF-024-R03 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Sign-in, recovery and sign-up exist as designed. The design has no error states, and the ticket leaves error routing to Q-011. The same sign-in serves vendor and captain roles, which is why Q-011 is linked here. Phone-code verification undoes administrator deactivation. The sign-in screen has no guest entry (DF-025-E031) and no language control (DF-025-F001). Two implementation rules have no product basis: a 10-character name minimum, and an Apple button with no action. | DF-024-E022, DF-024-E030, DF-024-E035, DF-024-E037 | DF-024-F008, DF-024-F009, DF-024-F013, DF-024-F015, DF-024-R02 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | The phone-first entry is clear. Validation messages are precise, input is kept after errors and after leaving sign-up, Arabic is complete, and text stays readable at 130 %. Friction: password rules are revealed one server refusal at a time, in English; reset failures show technical codes; the dialling code is reversed in Arabic; icon controls have no labels; short names are refused; and sign-in uses a looser number rule than sign-up and recovery. | DF-024-E002, DF-024-E004, DF-024-E005, DF-024-E008, DF-024-E009, DF-024-E013, DF-024-E015, DF-024-E019 | DF-024-F003, DF-024-F004, DF-024-F010, DF-024-F011, DF-024-F012, DF-024-F015 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Sound parts: BCrypt hashing, login rate limits and lockout, refresh-token rotation with replay detection, all sessions ended after a reset, a 5-attempt limit and resend cooldown on the consuming code check, and inactive accounts refused at refresh. Weaknesses: the reset code is checked outside the attempt limit; the reset counter never expires; the password rule runs after the code is spent; auth exceptions are bound to the wrong class and become HTTP 500; credentials sit in plain preferences; and phone verification reactivates accounts. Credentials, codes and tokens travel over the transport described in SYS-F001 and SYS-F002. The users and sessions tables are not created by migrations (SYS-F003). The start-up exception SYS-F005 occurs before this flow. | DF-024-E027, DF-024-E028, DF-024-E033, DF-024-E034, DF-024-E035, RTB-E027 | DF-024-F001, DF-024-F002, DF-024-F003, DF-024-F004, DF-024-F006, DF-024-F009, SYS-F001, SYS-F002, SYS-F003, SYS-F005 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | Codes, reset counters and rate limits live in server memory. A restart voids every outstanding code and clears the limits, and several server instances would not share them; the deployment topology is unverified. An SMS failure during recovery is only logged, while the customer is told a code was sent. The CMS SMS settings page cannot save or test. Support can unlock a user and e-mail a temporary password from the CMS users page, which is the only remedy for DF-024-F002. Every wrong reset code is logged as an unhandled server error, which will hide real faults in monitoring. | DF-024-E025, DF-024-E027, DF-024-E028, DF-024-E038 | DF-024-F002, DF-024-F004, DF-024-F008 |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Make recovery one guarded transaction: one attempt limit per issued code across the check and the reset, reset by a new code; the password rule checked before the code is spent; 4xx answers with stable error codes mapped to localized messages; and limits kept in a shared store. | DF-024-E026, DF-024-E027, DF-024-E028 | DF-024-R01 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Partly observed, offline. DS-198 stopped at the server phone check: *Continue* with a valid number showed the offline banner. DS-201 was observed fully: sign-up form, validation, Terms and Privacy pages, leave confirmation. DS-199 and DS-200 could not be reached, because the password step needs a check-phone answer. Session 2, 21:39 to 21:45, network isolated (RTB-E026). Session 1 corroborates the entry screens (RT-10 to RT-12, RT-16). |
| Entry point | Cold start after onboarding was completed, signed out: the app opens sign-in directly |
| Evidence still needed | An approved non-production backend with fictional test accounts and an SMS test sink, to observe check-phone, password login (wrong password, lockout, inactive account), recovery (SMS, wrong and expired codes, weak password), sign-up submission and verification; Remember me storage on a test device; a TalkBack walk-through; an iOS build for the Apple button. |

#### OBS-1 · Phone step on first display, English and Arabic

<img src="screenshots/DF-024_DS-198_UI-163_01_Sign-In-Phone-Step-Initial-EN.png" width="200" alt="Sign-in phone step in English with +962, Continue, Register here and Google"> <img src="screenshots/DF-024_DS-198_UI-163_15_Sign-In-Phone-Step-Initial-AR.png" width="200" alt="Sign-in phone step in Arabic with the dialling code shown as 962+">

- **Evidence** DF-024-E001 (English), DF-024-E015 (Arabic) · DS-198, DS-201 · UI-163
- **Action** Cold start, signed out, after onboarding was completed.
- **Expected** Designed: a welcome screen with mobile sign-in that leads to password login, and a sign-up branch.
- **Observed** *Welcome back*, *What's your mobile number?*, Phone* with the Jordan flag, +962 and the hint 7XXXXXXXX, *Continue*, *Don't have an account? Register here*, *or*, *Or continue with* and a Google button. There is no guest entry and no language control. In Arabic (*مرحباً بعودتك* (English translation: "Welcome back"), *متابعة* (English translation: "Continue"), *سجّل هنا* (English translation: "Register here")) the code reads 962+. The UI hierarchy shows the Google button without a label.
- **Establishes** The UI-163 content (DS-198, DS-201); the reversed code (DF-024-F011); the unlabeled Google button (DF-024-F010). Session 1 shows the same screen as the app's access boundary (RTB-E014) and the same 962+ display (RTB-E022).
- **Limitations** Nothing beyond the phone step could be reached offline.

#### OBS-2 · Client validation of the number

<img src="screenshots/DF-024_DS-198_UI-163_02_Continue-With-Empty-Phone-EN.png" width="200" alt="This field is required under the empty phone field"> <img src="screenshots/DF-024_DS-198_UI-163_03_Continue-With-Five-Digits-EN.png" width="200" alt="Please enter valid phone number after five digits"> <img src="screenshots/DF-024_DS-198_UI-163_16_Continue-With-Empty-Phone-AR.png" width="200" alt="Arabic required-field message under the empty phone field">

- **Evidence** DF-024-E002 (empty, English), DF-024-E003 (five digits), DF-024-E016 (empty, Arabic) · DS-198 · UI-163
- **Action** *Continue* with an empty field; then with 12345.
- **Expected** No design statement. Implemented: required, 7 to 15 digits.
- **Observed** *This field is required* (Arabic *هذا الحقل مطلوب*); *Please enter valid phone number*.
- **Establishes** The client validation runs before any request.
- **Limitations** 7- and 8-digit inputs were not tried; their path is source-derived (DF-024-F012).

#### OBS-3 · Continue without a network

<img src="screenshots/DF-024_DS-198_UI-163_04_Offline-Error-Banner-After-Continue-EN.png" width="200" alt="Red banner: No internet connection after Continue"> <img src="screenshots/DF-024_DS-198_UI-163_05_After-Banner-Number-Retained-EN.png" width="200" alt="Phone step after the banner with the number kept">

- **Evidence** DF-024-E004 (banner), DF-024-E005 (after the banner) · DS-198 · UI-163
- **Action** *Continue* with a fictional nine-digit number while the device is network-isolated.
- **Expected** No design statement. Implemented: connection errors map to `login_no_internet`.
- **Observed** A red banner, *No internet connection. Check your network and try again.* After it closes, the number is still in the field.
- **Establishes** The check-phone request is attempted only after client validation; the offline message is clear and localized; input is kept.
- **Limitations** Shows the offline case only. Server answers (registered, not registered, errors) need a backend.

#### OBS-4 · Country code picker

<img src="screenshots/DF-024_DS-198_UI-163_06_Country-Code-Picker-EN.png" width="200" alt="Select Country list with Arab favourites in Arabic script">

- **Evidence** DF-024-E006 · DS-198 · UI-163 · English
- **Action** Tap the +962 code.
- **Expected** No design statement.
- **Observed** *Select Country* lists the favourites +20, +962, +966 and +971 with names in Arabic script, then all countries with names in their own languages (for example Åland, Shqipëria and an Armenian-script name). The close button has no label and the search field has no hint.
- **Establishes** Non-Jordanian codes can be chosen; picker accessibility gaps (DF-024-F010).
- **Limitations** No code other than +962 was submitted.

#### OBS-5 · Google button without a Google account and offline

<img src="screenshots/DF-024_DS-198_UNMAPPED_14_Google-Button-Opens-System-Add-Account-Offline-Error.png" width="200" alt="Google Play services add-account error: no network connection">

- **Evidence** DF-024-E014 · DS-198 (alternative branch) · system screen · English
- **Action** Tap the Google button.
- **Expected** No design statement. Implemented: `LoginByGoogleEvent` starts Google sign-in.
- **Observed** The Google Play services add-account screen opens with *Something went wrong / You don't have a network connection.* No account was added.
- **Establishes** The button reaches the system Google account flow.
- **Limitations** Sign-in with a Google account was not attempted; personal accounts are not allowed and no test account exists.

#### OBS-6 · Sign-up form, English and Arabic

<img src="screenshots/DF-024_DS-201_UI-187_07_Sign-Up-Form-Initial-EN.png" width="200" alt="Sign Up form with five required fields and the terms agreement"> <img src="screenshots/DF-024_DS-201_UI-187_17_Sign-Up-Form-Initial-AR.png" width="200" alt="Sign-up form in Arabic">

- **Evidence** DF-024-E007 (English), DF-024-E017 (Arabic) · DS-201 · UI-187 · DR-193
- **Action** *Register here* on the phone step.
- **Expected** Designed: the sign-up screen marks name, e-mail, password, confirmation and mobile number as required.
- **Observed** *Sign Up* / *Please sign up to get started*; Name*, Email*, Password*, Confirm Password*, Phone* (+962); the checkbox *I agree to the Terms of use and Privacy policy*; *Sign Up* disabled. In Arabic, *إنشاء حساب* (English translation: "Create account") with the same fields. The UI hierarchy shows the back button and both password toggles without labels.
- **Establishes** DS-201, DR-193 and AC-3 are met; unlabeled controls (DF-024-F010). Session 1 shows the same form (RTB-E015).
- **Limitations** Nothing was submitted.

#### OBS-7 · Sign-up validation

<img src="screenshots/DF-024_DS-201_UI-187_08_Sign-Up-Invalid-Placeholder-Values-EN.png" width="200" alt="Full name must be at least 10 characters and invalid e-mail messages"> <img src="screenshots/DF-024_DS-201_UI-187_09_Sign-Up-Password-Rule-EN.png" width="200" alt="Password must be at least 8 characters and confirmation required">

- **Evidence** DF-024-E008 (name and e-mail), DF-024-E009 (password) · DS-201 · UI-187 · DR-193
- **Action** Fictional invalid values typed into the fields.
- **Expected** No design statement on validation rules.
- **Observed** *Full name must be at least 10 characters.*, *Please enter a valid email address*, *Password must be at least 8 characters*; the empty confirmation shows *This field is required*. *Sign Up* stays disabled.
- **Establishes** The client rules: a 10-character name minimum (DF-024-F015) and an 8-character password minimum with no other guidance (DF-024-F003).
- **Limitations** Server-side refusals need a backend.

#### OBS-8 · Terms of use and Privacy policy pages

<img src="screenshots/DF-024_DS-201_UNMAPPED_10_Terms-Of-Use-Placeholder-Text-EN.png" width="200" alt="Terms of use page with Lorem Ipsum filler text"> <img src="screenshots/DF-024_DS-201_UNMAPPED_11_Privacy-Policy-Placeholder-Text-EN.png" width="200" alt="Privacy policy page with filler text">

- **Evidence** DF-024-E010 (Terms of use), DF-024-E011 (Privacy policy) · DS-201 · screens not in the handoff
- **Action** Tap *Terms of use*, return, then tap *Privacy policy*.
- **Expected** No design statement. The agreement on the form implies real documents.
- **Observed** Both pages show Lorem Ipsum filler text.
- **Establishes** Customers are asked to agree to placeholder documents (DF-024-F007).
- **Limitations** Arabic versions of the pages were not captured; the source shows the same hard-coded text.

#### OBS-9 · Leaving sign-up

<img src="screenshots/DF-024_DS-201_UNMAPPED_12_Leave-Sign-Up-Confirmation-EN.png" width="200" alt="Leave sign up? confirmation with Cancel and Leave"> <img src="screenshots/DF-024_DS-201_UNMAPPED_18_Leave-Sign-Up-Confirmation-AR.png" width="200" alt="Arabic leave confirmation"> <img src="screenshots/DF-024_DS-198_UI-163_13_After-Leave-Sign-In-Keeps-Phone-EN.png" width="200" alt="Sign-in after Leave with the number kept">

- **Evidence** DF-024-E012 (English dialog), DF-024-E018 (Arabic dialog), DF-024-E013 (after *Leave*) · DS-201, DS-198 · UI-163
- **Action** System Back on the sign-up form, then *Leave*.
- **Expected** No design statement. Implemented: a confirmation before discarding the form.
- **Observed** *Leave sign up?* / *Your information will be lost if you leave now.* with *Cancel* and *Leave* (Arabic *مغادرة التسجيل؟*). *Leave* returns to the phone step with the earlier number kept.
- **Establishes** Accidental exits are guarded. Session 1 agrees, including a second Back closing the dialog (RTB-E016, RTB-E017).
- **Limitations** None.

#### OBS-10 · Arabic at 130 % font size

<img src="screenshots/DF-024_DS-198_UI-163_19_Sign-In-Font-Scale-130-AR.png" width="200" alt="Arabic sign-in at 130 percent font size with the required-field message">

- **Evidence** DF-024-E019 · DS-198 · UI-163 · Arabic
- **Action** System font scale 1.3, then *Continue* with an empty field.
- **Expected** No design statement. Platform practice: text stays readable and unclipped.
- **Observed** Text grows and nothing is clipped. The required-field message shows. The code still reads 962+.
- **Establishes** Readable at a common large-text setting.
- **Limitations** Larger scales and English at 130 % were not captured.

## 8. Source traceability

One row per layer used by a step. Roots: mobile `mobile-codex-release-feedback-20261025`, backend `3lababee-new/src/main/kotlin/org/cyber/alababee`, CMS `3lababee-cms-portal-only`.

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-198 | Figma | Unverified: Figma unavailable (D06); nodes Sites 93:872 (UI-163) and 70:552 (UI-160) kept | — | — | — | — |
| DS-198 | APK | Build 19 observations OBS-1 to OBS-5 and OBS-10 | — | — | Phone step, validation, offline banner, country picker, Google button, Arabic, 130 % | DF-024-E001 to DF-024-E006, DF-024-E014 to DF-024-E016, DF-024-E019 |
| DS-198 | Flutter | [`_LoginStep` login_screen.dart:28](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/login_screen.dart#L28) | `_LoginStep` | 28 | One screen with a phone step and a password step | DF-024-E020 |
| DS-198 | Flutter | [`_tryAdvanceToPassword` login_screen.dart:42-50](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/login_screen.dart#L42-L50) | `_tryAdvanceToPassword` | 42-50 | *Continue* dispatches the phone check | DF-024-E020 |
| DS-198 | Flutter | [`loginContinueButton` login_screen.dart:208-217](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/login_screen.dart#L208-L217) | `loginContinueButton` | 208-217 | The *Continue* button | DF-024-E020 |
| DS-198 | Flutter | [`PhoneCheckSucceededState` login_screen.dart:122-125](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/login_screen.dart#L122-L125) | `PhoneCheckSucceededState` | 122-125 | A registered number switches the screen to the password step | DF-024-E020 |
| DS-198 | Flutter | [`CheckPhoneBeforePasswordEvent` login_bloc.dart:181-205](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/bloc/login_bloc.dart#L181-L205) | `CheckPhoneBeforePasswordEvent` | 181-205 | Client check, the check-phone call, the *not registered* message and failure mapping | DF-024-E020 |
| DS-198 | Flutter | [`phoneInternationalRequired` validator.dart:88-104](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/helper/validator.dart#L88-L104) | `phoneInternationalRequired` | 88-104 | Sign-in uses the generic 7 to 15 digit rule for every code | DF-024-E020 |
| DS-198 | Flutter | [`CountryCodePicker` phone_with_country_field.dart:39-78](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/phone_with_country_field.dart#L39-L78) | `CountryCodePicker` | 39-78 | Nine-digit limit and hint for +962; favourite codes; no left-to-right wrapper around the code | DF-024-E020 |
| DS-198 | Flutter | [`mapLoginFailureMessage` login_error_message.dart:108-148](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/helper/login_error_message.dart#L108-L148) | `mapLoginFailureMessage` | 108-148 | Offline gives *No internet connection*; any 401 gives *Incorrect phone number or password*; otherwise the server text | DF-024-E021 |
| DS-198 | Flutter | [`navigateAfterAuthenticatedLogin` auth_navigation.dart:12-47](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/auth_navigation.dart#L12-L47) | `navigateAfterAuthenticatedLogin` | 12-47 | After sign-in, the shopper, vendor or captain view of the same account | DF-024-E022 |
| DS-198 | API | [`checkPhone` alababee_api.dart:131-146](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L131-L146) | `checkPhone` | 131-146 | Client methods for register, login, check-phone, profile and forgot-password | DF-024-E020 |
| DS-198 | Backend | [`checkPhone` AuthController.kt:83-97](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/AuthController.kt#L83-L97) | `checkPhone` | 83-97 | Public endpoint answering *registered* or *not registered* | DF-024-E023 |
| DS-198 | Backend | [`checkPhoneRegistered` AuthServices.kt:1214-1222](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L1214-L1222) | `checkPhoneRegistered` | 1214-1222 | Registered only if verified and active; no rate-limit call | DF-024-E023 |
| DS-198 | Backend | [`login` AuthController.kt:117-192](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/AuthController.kt#L117-L192) | `login` | 117-192 | Inactive gives 401 `ACCOUNT_INACTIVE`; unverified gives 403; invalid or locked gives 401; others give 400 with the message | DF-024-E023 |
| DS-198 | Backend | [`loginByPhone` AuthServices.kt:178-290](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L178-L290) | `loginByPhone` | 178-290 | Rate limits, lockout, BCrypt check, then session and tokens for active accounts | DF-024-E023 |
| DS-198 | Backend | [`recordFailedPasswordAndMaybeLock` LoginThrottleRegistry.kt:42-49](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/LoginThrottleRegistry.kt#L42-L49) | `recordFailedPasswordAndMaybeLock` | 42-49 | In-memory lock after the maximum number of wrong passwords | DF-024-E023 |
| DS-198 | Backend | [`checkLoginLimit` AuditService.kt:249-257](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuditService.kt#L249-L257) | `checkLoginLimit` | 249-257 | Per-identifier login limit with a hard-coded exemption (DF-024-F014) | DF-024-E023 |
| DS-198 | DB | [`isActive` AppUser.kt:14-33](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/domain/AppUser.kt#L14-L33) | `isActive` | 14-33 | `app_users`: password hash and status; the table is not created by a migration (SYS-F003) | DF-024-E023 |
| DS-198 | External | Google sign-in through Google Play services; observed opening the system add-account flow (OBS-5) | — | — | — | DF-024-E014 |
| DS-198 | CMS | Not applicable to the step: account status, unlock and password reset are on the CMS users page (rows below) | — | — | — | — |
| DS-199 | Figma | Unverified: nodes Sites 70:552 (UI-160) and 70:734 (UI-161) kept | — | — | — | — |
| DS-199 | APK | Unverified: the password step needs a check-phone answer from a backend | — | — | — | — |
| DS-199 | Flutter | [`forgetPasswordScreen` login_and_rest_now.dart:95-116](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/widgets/login_and_rest_now.dart#L95-L116) | `forgetPasswordScreen` | 95-116 | *Forgot Password?* on the password step opens recovery | DF-024-E022 |
| DS-199 | Flutter | [`forgetPasswordScreen` app_router.dart:219-226](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L219-L226) | `forgetPasswordScreen` | 219-226 | Route to the forgot-password screen | DF-024-E022 |
| DS-199 | Flutter | [`forget_password_sms_sup` forget_password_screen.dart, lines 80-99](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/forget_password/forget_password_screen.dart#L80-L99) | `forget_password_sms_sup` | 80-99 | Title and *Enter the phone number registered on your account...* | DF-024-E024 |
| DS-199 | Flutter | [`jordan_phone_nine_digits` forget_password_screen.dart, lines 101-134](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/forget_password/forget_password_screen.dart#L101-L134) | `jordan_phone_nine_digits` | 101-134 | Phone field with the nine-digit hint for Jordan | DF-024-E024 |
| DS-199 | Flutter | [`enableButton` forget_password_bloc.dart, lines 50-55](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/forget_password/bloc/forget_password_bloc.dart#L50-L55) | `enableButton` | 50-55 | *Send code* enabled only for a valid number | DF-024-E024 |
| DS-199 | API | Not applicable: the step only navigates; the recovery request is sent at DS-200 | — | — | — | — |
| DS-199 | Backend | Not applicable: as for API | — | — | — | — |
| DS-200 | Figma | Unverified: nodes Sites 70:734 (UI-161) and 639:652 (UI-188) kept | — | — | — | — |
| DS-200 | APK | Unverified: not reachable offline | — | — | — | — |
| DS-200 | Flutter | [`sendForgetPassword` forget_password_bloc.dart, lines 73-90](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/forget_password/bloc/forget_password_bloc.dart#L73-L90) | `sendForgetPassword` | 73-90 | Calls forgot-password; on failure shows the first server error or *Error* | DF-024-E024 |
| DS-200 | Flutter | [`resetPasswordScreen` forget_password_screen.dart, lines 54-60](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/forget_password/forget_password_screen.dart#L54-L60) | `resetPasswordScreen` | 54-60 | On success, opens the reset screen with the number | DF-024-E024 |
| DS-200 | Flutter | [`Pinput` reset_password_screen.dart, lines 160-174](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/reset_password/reset_password_screen.dart#L160-L174) | `Pinput` | 160-174 | Six-digit code entry with SMS autofill | DF-024-E026 |
| DS-200 | Flutter | [`SetPinCodeEvent` reset_password_bloc.dart, lines 81-123](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/reset_password/bloc/reset_password_bloc.dart#L81-L123) | `SetPinCodeEvent` | 81-123 | Client 15-minute window, then verify-reset-code; the error is taken from the response | DF-024-E026 |
| DS-200 | Flutter | [`isOtpVerified` reset_password_screen.dart, lines 192-232](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/reset_password/reset_password_screen.dart#L192-L232) | `isOtpVerified` | 192-232 | New password and confirmation appear after the code is accepted | DF-024-E026 |
| DS-200 | Flutter | [`changePassword` reset_password_bloc.dart, lines 211-229](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/reset_password/bloc/reset_password_bloc.dart#L211-L229) | `changePassword` | 211-229 | Calls reset-password; the error is the first server entry | DF-024-E026 |
| DS-200 | Flutter | [`_messageFromDioException` reset_password_bloc.dart, lines 23-36](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/reset_password/bloc/reset_password_bloc.dart#L23-L36) | `_messageFromDioException` | 23-36 | Shows `errors[0]`, then `message`, then the Dio text, then *Error* | DF-024-E021 |
| DS-200 | Flutter | [`maxResendAttempts` resend_otp_button.dart:17-22](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/reset_password/widget/resend_otp_button.dart#L17-L22) | `maxResendAttempts` | 17-22 | Five resends, 90 seconds apart | DF-024-E026 |
| DS-200 | Flutter | [`passwordResetValiditySeconds` otp_validity_window.dart:5-9](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/otp_validity_window.dart#L5-L9) | `passwordResetValiditySeconds` | 5-9 | Client reset window of 15 minutes | DF-024-E026 |
| DS-200 | Flutter | [`successScreen` reset_password_screen.dart, lines 78-84](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/reset_password/reset_password_screen.dart#L78-L84) | `successScreen` | 78-84 | Success replaces the stack with the success screen | DF-024-E026 |
| DS-200 | Flutter | [`loginScreen` success_screen.dart:65-76](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/success_screen/success_screen.dart#L65-L76) | `loginScreen` | 65-76 | *Login* returns to sign-in | DF-024-E026 |
| DS-200 | API | [`verifyResetCode` alababee_api.dart:783-789](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L783-L789) | `verifyResetCode` | 783-789 | Client methods for verify-reset-code and reset-password | DF-024-E026 |
| DS-200 | Backend | [`forgotPasswordByPhone` AuthController.kt:670-693](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/AuthController.kt#L670-L693) | `forgotPasswordByPhone` | 670-693 | Any exception, a rate limit included, still answers 200 success | DF-024-E025 |
| DS-200 | Backend | [`forgotPasswordByPhone` AuthServices.kt:786-827](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L786-L827) | `forgotPasswordByPhone` | 786-827 | Code only for active accounts; an SMS failure is logged; the same reply in every case | DF-024-E025 |
| DS-200 | Backend | [`PASSWORD_RESET_LIMIT` AuditService.kt:234-242](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuditService.kt#L234-L242) | `PASSWORD_RESET_LIMIT` | 234-242 | Limits: reset requests 3 per 60 minutes; login window 15 minutes; IP 20 per 15 minutes | DF-024-E023 |
| DS-200 | Backend | [`checkPasswordResetLimit` AuditService.kt:269-274](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuditService.kt#L269-L274) | `checkPasswordResetLimit` | 269-274 | Reset-request limit per number and per IP | DF-024-E025 |
| DS-200 | Backend | [`verifyResetCode` AuthController.kt:61-80](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/AuthController.kt#L61-L80) | `verifyResetCode` | 61-80 | verify-reset-code and reset-password with no exception handling | DF-024-E027 |
| DS-200 | Backend | [`verifyResetCodeByPhone` AuthServices.kt:110-128](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L110-L128) | `verifyResetCodeByPhone` | 110-128 | Compares the stored code and the in-memory code; no attempt is counted | DF-024-E027 |
| DS-200 | Backend | [`isOtpValid` OtpService.kt:366-374](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L366-L374) | `isOtpValid` | 366-374 | Checks a code without counting attempts | DF-024-E027 |
| DS-200 | Backend | [`resetPasswordByPhone` AuthServices.kt:130-173](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L130-L173) | `resetPasswordByPhone` | 130-173 | Number-level counter of 3; code spent before the password rule; all sessions ended on success | DF-024-E027 |
| DS-200 | Backend | [`verifyOtp` OtpService.kt:237-316](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/verficationService/OtpService.kt#L237-L316) | `verifyOtp` | 237-316 | Five wrong attempts per code; the code is removed on success | DF-024-E027 |
| DS-200 | Backend | [`validatePasswordStrength` AuthServices.kt:1042-1064](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L1042-L1064) | `validatePasswordStrength` | 1042-1064 | Server password rule | DF-024-E027 |
| DS-200 | Backend | [`AuthenticationException` GlobalExceptionHandler.kt:56](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L56) | `AuthenticationException` | 56 | The handler imports `javax.naming.AuthenticationException` | DF-024-E028 |
| DS-200 | Backend | [`handleRuntimeException` GlobalExceptionHandler.kt:924-940](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/globalExceptions/GlobalExceptionHandler.kt#L924-L940) | `handleRuntimeException` | 924-940 | Auth-module exceptions end here as HTTP 500 | DF-024-E028 |
| DS-200 | Backend | [`permitAll` SecurityConfig.kt:205-225](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/config/SecurityConfig.kt#L205-L225) | `permitAll` | 205-225 | Sign-in, sign-up and recovery endpoints are public | DF-024-E029 |
| DS-200 | DB | [`resetCode` AppUser.kt:63-65](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/domain/AppUser.kt#L63-L65) | `resetCode` | 63-65 | Reset code and expiry stored in plain text on the user row | DF-024-E025 |
| DS-200 | External | [`sendSms` UnifiedSmsService.kt:20-27](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UnifiedSmsService.kt#L20-L27) | `sendSms` | 20-27 | Returns false when SMS is not configured; recovery only logs it | DF-024-E038 |
| DS-200 | CMS | [`disabled` page.tsx:135-150](../../local/source/3lababee-cms-portal-only/src/app/dashboard/settings/sms/page.tsx#L135-L150) | `disabled` | 135-150 | SMS settings: *Test SMS* and *Save Configuration* are disabled | DF-024-E038 |
| DS-200 | CMS | [`handleResetPassword` page.tsx:465-480](../../local/source/3lababee-cms-portal-only/src/app/dashboard/admin/users/page.tsx#L465-L480) | `handleResetPassword` | 465-480 | Support can trigger an e-mailed temporary password | DF-024-E038 |
| DS-201 | Figma | Unverified: nodes Sites 93:872 (UI-163) and 620:906 (UI-187) kept | — | — | — | — |
| DS-201 | APK | Build 19 observations OBS-6 to OBS-9 | — | — | Sign-up form, validation, Terms and Privacy pages, leave confirmation | DF-024-E007 to DF-024-E013, DF-024-E017, DF-024-E018 |
| DS-201 | Flutter | [`createAccountScreen` login_screen.dart:315-360](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/login_screen.dart#L315-L360) | `createAccountScreen` | 315-360 | *Register here* | DF-024-E030 |
| DS-201 | Flutter | [`createAccountScreen` app_router.dart:210-217](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L210-L217) | `createAccountScreen` | 210-217 | Route to sign-up | DF-024-E030 |
| DS-201 | Flutter | [`phoneForSignup` create_account_screen.dart:173-283](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/create_account/create_account_screen.dart#L173-L283) | `phoneForSignup` | 173-283 | Five fields with validators; the Jordan rule for +962 | DF-024-E030 |
| DS-201 | Flutter | [`notRequired` text_field_name.dart:27-35](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/text_field_name.dart#L27-L35) | `notRequired` | 27-35 | Red asterisk unless the field is optional | DF-024-E030 |
| DS-201 | Flutter | [`enableButton` create_account_bloc.dart:113-128](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/create_account/bloc/create_account_bloc.dart#L113-L128) | `enableButton` | 113-128 | Terms ticked and all fields valid | DF-024-E030 |
| DS-201 | Flutter | [`createNewAccount` create_account_bloc.dart:130-160](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/create_account/bloc/create_account_bloc.dart#L130-L160) | `createNewAccount` | 130-160 | Sends `acceptTerms` true; the error is `errors[0]` or *Error* | DF-024-E030 |
| DS-201 | Flutter | [`continueWithGoogle` create_account_bloc.dart:162-187](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/create_account/bloc/create_account_bloc.dart#L162-L187) | `continueWithGoogle` | 162-187 | Google sign-up without the terms check | DF-024-E030 |
| DS-201 | Flutter | [`passwordValidate` validator.dart:28-35](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/helper/validator.dart#L28-L35) | `passwordValidate` | 28-35 | Client password rule: required, at least 8 characters | DF-024-E030 |
| DS-201 | Flutter | [`fullNameValidate` validator.dart:121-131](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/helper/validator.dart#L121-L131) | `fullNameValidate` | 121-131 | Name at least 10 characters | DF-024-E030 |
| DS-201 | Flutter | [`_confirmLeave` create_account_screen.dart:43-74](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/create_account/create_account_screen.dart#L43-L74) | `_confirmLeave` | 43-74 | Leave confirmation | DF-024-E030 |
| DS-201 | Flutter | [`verifyAccountScreen` create_account_screen.dart:117-131](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/create_account/create_account_screen.dart#L117-L131) | `verifyAccountScreen` | 117-131 | After registration, the verify-account screen | DF-024-E030 |
| DS-201 | Flutter | [`termsOfUseScreen` terms_privacy_acceptance_row.dart:67-92](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/terms_privacy_acceptance_row.dart#L67-L92) | `termsOfUseScreen` | 67-92 | Terms of use and Privacy policy links | DF-024-E032 |
| DS-201 | Flutter | [`Lorem` terms_of_use_screen.dart:23-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/terms_of_use/terms_of_use_screen.dart#L23-L37) | `Lorem` | 23-37 | Hard-coded filler text | DF-024-E032 |
| DS-201 | Flutter | [`Lorem` privacy_policy_screen.dart:23-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/privacy_policy/privacy_policy_screen.dart#L23-L37) | `Lorem` | 23-37 | Hard-coded filler text | DF-024-E032 |
| DS-201 | API | [`checkPhone` alababee_api.dart:131-146](../../local/source/mobile-codex-release-feedback-20261025/lib/data/api_services/alababee_api.dart#L131-L146) | `checkPhone` | 131-146 | The register client method is in the same block | DF-024-E020 |
| DS-201 | Backend | [`createAccount` AuthController.kt:213-260](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/AuthController.kt#L213-L260) | `createAccount` | 213-260 | Any failure gives 400 with the exception message | DF-024-E031 |
| DS-201 | Backend | [`createAccount` AuthServices.kt:296-398](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L296-L398) | `createAccount` | 296-398 | Validation, rate limit, password rule, inactive account, one code by e-mail and SMS | DF-024-E031 |
| DS-201 | Backend | [`acceptTerms` Dto.kt:67-68](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/dto/Dto.kt#L67-L68) | `acceptTerms` | 67-68 | The field is received but never read | DF-024-E031 |
| DS-201 | DB | [`isActive` AppUser.kt:14-33](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/domain/AppUser.kt#L14-L33) | `isActive` | 14-33 | New rows are created inactive; no consent column (SYS-F003 for migrations) | DF-024-E031 |
| DS-201 | CMS | Not applicable: sign-up has no CMS function | — | — | — | — |
| — | Flutter | [`_persistRememberMeCredentials` login_bloc.dart:366-374](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/bloc/login_bloc.dart#L366-L374) | `_persistRememberMeCredentials` | 366-374 | Remember me saves the number and the plain password | DF-024-E033 |
| — | Flutter | [`LoadRememberedCredentialsEvent` login_bloc.dart:53-71](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/bloc/login_bloc.dart#L53-L71) | `LoadRememberedCredentialsEvent` | 53-71 | The saved password is filled into the password field | DF-024-E033 |
| — | Flutter | [`BiometricLoginEvent` login_bloc.dart:91-119](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/bloc/login_bloc.dart#L91-L119) | `BiometricLoginEvent` | 91-119 | Biometric sign-in reads the stored password and submits it | DF-024-E033 |
| — | Flutter | [`logout` auth_repository_imp.dart:264-298](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/auth_repository_imp.dart#L264-L298) | `logout` | 264-298 | The remembered password is restored after sign-out | DF-024-E033 |
| — | Flutter | [`_saveAuthTokens` auth_repository_imp.dart:47-64](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/auth_repository_imp.dart#L47-L64) | `_saveAuthTokens` | 47-64 | Access and refresh tokens saved in preferences | DF-024-E033 |
| — | Flutter | [`saveData` shared_preferences_repository_imp.dart:22-35](../../local/source/mobile-codex-release-feedback-20261025/lib/data/repository/shared_preferences_repository_imp.dart#L22-L35) | `saveData` | 22-35 | Plain `setString`, no encryption | DF-024-E033 |
| — | Flutter | [`application` AndroidManifest.xml:24-31](../../local/source/mobile-codex-release-feedback-20261025/android/app/src/main/AndroidManifest.xml#L24-L31) | `application` | 24-31 | No `allowBackup` attribute; cleartext allowed (SYS-F001) | DF-024-E033 |
| — | Flutter | [`onError` auth_interceptor.dart:50-107](../../local/source/mobile-codex-release-feedback-20261025/lib/application/network/auth_interceptor.dart#L50-L107) | `onError` | 50-107 | One shared token refresh on 401, public auth paths excluded | DF-024-E034 |
| — | Backend | [`refreshToken` AuthServices.kt:875-900](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L875-L900) | `refreshToken` | 875-900 | Rotation with replay detection; inactive accounts refused | DF-024-E034 |
| — | Backend | [`verifyPhoneOtp` AuthServices.kt:613-665](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/AuthServices.kt#L613-L665) | `verifyPhoneOtp` | 613-665 | A valid phone code activates any account with the number and issues tokens | DF-024-E035 |
| — | Backend | [`toggleUserStatus` UserAdminService.kt:590-602](../../local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/main/auth/service/UserAdminService.kt#L590-L602) | `toggleUserStatus` | 590-602 | Administrator status change | DF-024-E035 |
| — | CMS | [`handleLockToggle` page.tsx:417-439](../../local/source/3lababee-cms-portal-only/src/app/dashboard/admin/users/page.tsx#L417-L439) | `handleLockToggle` | 417-439 | The CMS lock sets the account inactive and locked for 24 hours | DF-024-E035 |
| — | Flutter | [`IconButton` auth_flow_header.dart:30-46](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/auth_flow_header.dart#L30-L46) | `IconButton` | 30-46 | Back button with no tooltip or semantics label | DF-024-E036 |
| — | Flutter | [`suffixIcon` password_field.dart, lines 89-105](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/password_field.dart#L89-L105) | `suffixIcon` | 89-105 | Visibility toggle with no label | DF-024-E036 |
| — | Flutter | [`AuthFlowSocialButton` auth_flow_style.dart:43-82](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/auth_flow_style.dart#L43-L82) | `AuthFlowSocialButton` | 43-82 | Social button with no label | DF-024-E036 |
| — | Flutter | [`isIOS` login_screen.dart:411-426](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/login_screen.dart#L411-L426) | `isIOS` | 411-426 | iOS Apple button with an empty handler | DF-024-E037 |
| — | Flutter | [`isIOS` create_account_screen.dart:358-374](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/create_account/create_account_screen.dart#L358-L374) | `isIOS` | 358-374 | The same on sign-up | DF-024-E037 |
| — | Flutter | [`PrettyDioLogger` network_module.dart:26-34](../../local/source/mobile-codex-release-feedback-20261025/lib/application/di/network_module.dart#L26-L34) | `PrettyDioLogger` | 26-34 | Request headers and bodies are logged; release behaviour unverified | DF-024-E039 |
| — | External | Firebase at start-up, before DS-198 (SYS-F005) | — | — | — | RTB-E027 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 *Continue* with an empty number | DS-198 | Validation | Observed | Required-field message | *This field is required*, in English and Arabic | Verified | DF-024-E002, DF-024-E016, DF-024-E020 | — |
| NS-2 *Continue* with five digits | DS-198 | Validation | Observed | Invalid-number message | *Please enter valid phone number* | Verified | DF-024-E003, DF-024-E020 | — |
| NS-3 *Continue* with 7 or 8 digits for +962 | DS-198 | Validation | Source-derived | The Jordan rule used by sign-up and recovery | Passes the app; the server answers 400 *Invalid Jordan phone number format*, shown in English | Partially Collected | DF-024-E020, DF-024-E023 | DF-024-F012 |
| NS-4 *Continue* with no network | DS-198 | Offline | Observed | Clear message; input kept | Red banner *No internet connection*; number kept | Verified | DF-024-E004, DF-024-E005, DF-024-E021 | — |
| NS-5 Number unregistered, unverified or inactive | DS-198 | Business | Source-derived | Undefined (Q-011) | One *not registered* message for all three; registration with an inactive account's number says *Phone number already registered* | Partially Collected | DF-024-E020, DF-024-E023, DF-024-E031 | DF-024-F008 |
| NS-6 Wrong password | DS-198 | Authentication | Source-derived | Proposed: a generic message and throttling | 401 gives *Incorrect phone number or password*; 5 attempts per 15 minutes per number, 20 per IP; 30-minute lock after 5 wrong passwords | Partially Collected | DF-024-E021, DF-024-E023 | — |
| NS-7 Correct password during a lockout | DS-198 | Authentication | Source-derived | The lockout explained | The 401 for a locked account is shown as *Incorrect phone number or password* | Partially Collected | DF-024-E021, DF-024-E023 | DF-024-F008 |
| NS-8 Bulk number lookups on check-phone | DS-198 | Enumeration | Source-derived | Proposed: throttled per client and number | No limit in the application | Verified | DF-024-E023, DF-024-E029 | DF-024-F005 |
| NS-9 Google sign-in without network or account | DS-198 | External | Observed | — | The system add-account flow opens and fails; no account added | Verified | DF-024-E014 | — |
| NS-10 Recovery for an unknown, inactive or rate-limited number | DS-199, DS-200 | Business | Source-derived | Undefined (Q-011) | The same success reply; no SMS; the app opens the code screen | Partially Collected | DF-024-E024, DF-024-E025 | DF-024-F008 |
| NS-11 SMS gateway fails or is not configured during recovery | DS-200 | External | Source-derived | The customer is told | The failure is only logged; success reply | Partially Collected | DF-024-E025, DF-024-E038 | DF-024-F008 |
| NS-12 Wrong reset code entered | DS-200 | Validation | Source-derived | Clear message; attempt counted | HTTP 500, shown as *INTERNAL_SERVER_ERROR*; no attempt counted at the check | Verified | DF-024-E026, DF-024-E027, DF-024-E028 | DF-024-F001, DF-024-F004 |
| NS-13 Repeated code guesses through verify-reset-code | DS-200 | Security | Source-derived | Proposed: a few attempts, then the code is void | No limit in the application | Verified | DF-024-E027, DF-024-E029 | DF-024-F001 |
| NS-14 Code older than 15 minutes | DS-200 | Timeout | Source-derived | Advice to request a new code | The app shows *This code has expired. Please request a new OTP.* from its own clock; the server answers 500 | Partially Collected | DF-024-E026, DF-024-E027, DF-024-E028 | DF-024-F004 |
| NS-15 New password meets the app rule but not the server rule | DS-200, DS-201 | Validation | Source-derived | The rule shown before submission | The server refuses with English text; at reset the code is already spent | Verified | DF-024-E026, DF-024-E027, DF-024-E030, DF-024-E031 | DF-024-F003 |
| NS-16 Three failed reset submissions, then a new code | DS-200 | Lockout | Source-derived | A new code restores recovery | Blocked until the server restarts | Verified | DF-024-E027 | DF-024-F002 |
| NS-17 Resending the code | DS-200 | Retry | Source-derived | Limited resends | App: 5 resends, 90 seconds apart. Server: 90-second cooldown, at most 6 sends per code window, 3 reset requests per hour per number and per IP | Partially Collected | DF-024-E025, DF-024-E026, DF-024-E027 | — |
| NS-18 Server restart while a code is outstanding | DS-200 | Availability | Source-derived | The code still works | The in-memory code is lost, so the stored code no longer verifies; a new code is needed | Partially Collected | DF-024-E027 | — |
| NS-19 Sessions after a password reset | DS-200 | Session | Source-derived | Old sessions end | All sessions invalidated; refresh refused for ended sessions and inactive accounts | Partially Collected | DF-024-E027, DF-024-E034 | — |
| NS-20 Invalid sign-up input | DS-201 | Validation | Observed | Field messages; button disabled | Messages shown; *Sign Up* stays disabled | Verified | DF-024-E008, DF-024-E009 | DF-024-F015 |
| NS-21 Leaving sign-up with data entered | DS-201 | Cancellation | Observed | Confirmation | *Leave sign up?*; *Leave* returns; number kept | Verified | DF-024-E012, DF-024-E013, DF-024-E018, RTB-E017 | — |
| NS-22 Sign-up submitted without a network | DS-201 | Offline | Source-derived | Localized offline message | *Error* (no response body) | Partially Collected | DF-024-E021, DF-024-E030 | DF-024-F008 |
| NS-23 Deactivated account verifies a phone code | — | Permission | Source-derived | The account stays inactive | Reactivated and tokens issued | Verified | DF-024-E035 | DF-024-F009 |
| NS-24 Arabic at 130 % font size | DS-198 | Accessibility | Observed | Readable, not clipped | Readable, not clipped | Verified | DF-024-E019 | — |
| NS-25 Controls read by a screen reader | DS-198, DS-201 | Accessibility | Observed | Every control named | Google, back, password toggles and picker close button unnamed (UI hierarchy) | Verified | DF-024-E001, DF-024-E006, DF-024-E007, DF-024-E036 | DF-024-F010 |
| NS-26 Unhandled exception at start-up | — | Start-up | Observed | No unhandled exception | Sign-out before Firebase is ready (shared) | Verified | RTB-E027 | SYS-F005 |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-024-E001 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_01_Sign-In-Phone-Step-Initial-EN.png` | 2026-12-23 | Yes: no personal data | DS-198, DS-201, UI-163, DF-024-F010 |
| DF-024-E002 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_02_Continue-With-Empty-Phone-EN.png` | 2026-12-23 | Yes | DS-198, UI-163 |
| DF-024-E003 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_03_Continue-With-Five-Digits-EN.png` | 2026-12-23 | Yes | DS-198, UI-163, DF-024-F012 |
| DF-024-E004 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_04_Offline-Error-Banner-After-Continue-EN.png` | 2026-12-23 | Yes: fictional number only | DS-198, UI-163, DF-024-F008 |
| DF-024-E005 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_05_After-Banner-Number-Retained-EN.png` | 2026-12-23 | Yes: fictional number only | DS-198, UI-163 |
| DF-024-E006 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_06_Country-Code-Picker-EN.png` | 2026-12-23 | Yes | DS-198, UI-163, DF-024-F010 |
| DF-024-E007 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-201_UI-187_07_Sign-Up-Form-Initial-EN.png` | 2026-12-23 | Yes | DS-201, UI-187, DR-193, AC-3, DF-024-F010 |
| DF-024-E008 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-201_UI-187_08_Sign-Up-Invalid-Placeholder-Values-EN.png` | 2026-12-23 | Yes: fictional values only | DS-201, UI-187, DR-193, DF-024-F015 |
| DF-024-E009 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-201_UI-187_09_Sign-Up-Password-Rule-EN.png` | 2026-12-23 | Yes: fictional values only | DS-201, UI-187, DR-193, DF-024-F003 |
| DF-024-E010 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-201_UNMAPPED_10_Terms-Of-Use-Placeholder-Text-EN.png` | 2026-12-23 | Yes | DS-201, DF-024-F007 |
| DF-024-E011 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-201_UNMAPPED_11_Privacy-Policy-Placeholder-Text-EN.png` | 2026-12-23 | Yes | DS-201, DF-024-F007 |
| DF-024-E012 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-201_UNMAPPED_12_Leave-Sign-Up-Confirmation-EN.png` | 2026-12-23 | Yes | DS-201 |
| DF-024-E013 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_13_After-Leave-Sign-In-Keeps-Phone-EN.png` | 2026-12-23 | Yes: fictional number only | DS-198, DS-201, UI-163 |
| DF-024-E014 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UNMAPPED_14_Google-Button-Opens-System-Add-Account-Offline-Error.png` | 2026-12-23 | Yes: no account data | DS-198 |
| DF-024-E015 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_15_Sign-In-Phone-Step-Initial-AR.png` | 2026-12-23 | Yes | DS-198, DS-201, UI-163, DF-024-F011 |
| DF-024-E016 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_16_Continue-With-Empty-Phone-AR.png` | 2026-12-23 | Yes | DS-198, UI-163 |
| DF-024-E017 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-201_UI-187_17_Sign-Up-Form-Initial-AR.png` | 2026-12-23 | Yes | DS-201, UI-187, DR-193, AC-3 |
| DF-024-E018 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-201_UNMAPPED_18_Leave-Sign-Up-Confirmation-AR.png` | 2026-12-23 | Yes | DS-201 |
| DF-024-E019 | Screenshot and UI hierarchy | APK | `local/evidence/DF-024/screenshots/DF-024_DS-198_UI-163_19_Sign-In-Font-Scale-130-AR.png` | 2026-12-23 | Yes | DS-198, UI-163, DF-024-F011 |
| DF-024-E020 | Source citation | Flutter | mobile: `lib/presentation/screens/login_screen/login_screen.dart:28, 42-50, 79-125, 174-217`; `lib/presentation/screens/login_screen/bloc/login_bloc.dart:28-30, 181-205, 227-231`; `lib/utils/helper/validator.dart:88-119`; `lib/presentation/widgets/phone_with_country_field.dart:39-78`; `lib/data/api_services/alababee_api.dart:128-146` | 2026-12-23 | Yes | DS-198, UI-163, DF-024-F011, DF-024-F012 |
| DF-024-E021 | Source citation | Flutter | mobile: `lib/utils/helper/login_error_message.dart:108-148`; `lib/presentation/screens/reset_password/bloc/reset_password_bloc.dart:23-36`; `lib/presentation/screens/forget_password/bloc/forget_password_bloc.dart:73-90`; `lib/presentation/screens/create_account/bloc/create_account_bloc.dart:130-160`; `lib/presentation/screens/login_screen/bloc/login_bloc.dart:341-357`; `assets/translations/en.json:1700-1702` | 2026-12-23 | Yes | DS-198, DS-200, DS-201, DF-024-F004, DF-024-F008 |
| DF-024-E022 | Source citation | Flutter | mobile: `lib/presentation/screens/login_screen/login_screen.dart:99-108, 219-314`; `lib/presentation/screens/login_screen/widgets/login_and_rest_now.dart:95-116, 157-166`; `lib/presentation/screens/login_screen/bloc/login_bloc.dart:138-150, 283-302`; `lib/utils/auth_navigation.dart:12-47`; `lib/application/app_router.dart:190-208, 219-226`; `assets/translations/en.json:2247` | 2026-12-23 | Yes | DS-198, DS-199, UI-160, AC-1, Q-011 |
| DF-024-E023 | Source citation | Backend | backend: `main/auth/AuthController.kt:83-97, 117-192`; `main/auth/service/AuthServices.kt:86-90, 178-290, 1007-1017, 1066-1081, 1214-1222`; `main/auth/service/LoginThrottleRegistry.kt:14-52`; `main/auth/service/AuditService.kt:226-303`; `main/auth/domain/AppUser.kt:14-33` | 2026-12-23 | Yes: identifiers in `AuditService.kt:249-257` not reproduced | DS-198, DF-024-F005, DF-024-F008, DF-024-F012, DF-024-F014 |
| DF-024-E024 | Source citation | Flutter | mobile: `lib/presentation/screens/forget_password/forget_password_screen.dart:54-62, 80-144`; `lib/presentation/screens/forget_password/bloc/forget_password_bloc.dart:39-55, 73-90`; `assets/translations/en.json:1233` | 2026-12-23 | Yes | DS-199, DS-200, UI-161, DR-191, AC-1 |
| DF-024-E025 | Source citation | Backend | backend: `main/auth/AuthController.kt:670-693`; `main/auth/service/AuthServices.kt:786-827`; `main/auth/service/AuditService.kt:269-274`; `main/auth/domain/AppUser.kt:63-65` | 2026-12-23 | Yes | DS-200, UI-161, DR-191, DF-024-F008 |
| DF-024-E026 | Source citation | Flutter | mobile: `lib/presentation/screens/reset_password/reset_password_screen.dart:78-84, 158-260`; `lib/presentation/screens/reset_password/bloc/reset_password_bloc.dart:23-57, 81-123, 175-229, 250-269`; `lib/presentation/screens/reset_password/widget/resend_otp_button.dart:17-22, 96-116`; `lib/utils/otp_validity_window.dart:3-9`; `lib/presentation/screens/success_screen/success_screen.dart:41-76`; `lib/application/app_router.dart:246-257, 484-488`; `lib/data/api_services/alababee_api.dart:783-789` | 2026-12-23 | Yes | DS-200, UI-188, DR-192, AC-2, DF-024-F003, DF-024-F004 |
| DF-024-E027 | Source citation | Backend | backend: `main/auth/AuthController.kt:61-80`; `main/auth/service/AuthServices.kt:56-60, 74-75, 93, 110-173, 1042-1064, 1128-1134`; `main/auth/verficationService/OtpService.kt:102-138, 162-223, 237-316, 366-374, 407-411` | 2026-12-23 | Yes | DS-200, DR-192, DF-024-F001, DF-024-F002, DF-024-F003 |
| DF-024-E028 | Source citation and search | Backend | backend: `main/globalExceptions/GlobalExceptionHandler.kt:56, 74-75, 327-337, 443-453, 455-478, 514-523, 924-940`; `main/auth/exception/Exception.kt:4-50`. Search: no `@ExceptionHandler` in any advice class handles `InvalidCredentialsException`, `TooManyAttemptsException` or the auth-module `AuthenticationException`; rate-limit, SMS and validation exceptions have handlers. | 2026-12-23 | Yes | DS-200, DF-024-F004 |
| DF-024-E029 | Source citation and search | Backend | backend: `main/config/SecurityConfig.kt:205-225`. Search of the backend source for request-rate controls: servlet filters are `CorrelationIdFilter`, `JwtAuthenticationFilter`, `DriverJwtAuthenticationFilter` and a debug probe; no `RateLimiter` annotation or bucket library; only the resilience4j circuit-breaker starter is declared in the build file. Gateway or proxy controls outside the source were not inspected. | 2026-12-23 | Yes | DF-024-F001, DF-024-F005 |
| DF-024-E030 | Source citation | Flutter | mobile: `lib/presentation/screens/login_screen/login_screen.dart:315-360`; `lib/application/app_router.dart:210-217, 228-244`; `lib/presentation/screens/create_account/create_account_screen.dart:43-133, 173-304, 349-374`; `lib/presentation/screens/create_account/bloc/create_account_bloc.dart:106-187`; `lib/presentation/widgets/text_field_name.dart:27-35`; `lib/utils/helper/validator.dart:13-35, 121-131`; `assets/translations/en.json:2421` | 2026-12-23 | Yes | DS-201, UI-163, UI-187, DR-193, AC-3, DF-024-F003, DF-024-F007, DF-024-F015 |
| DF-024-E031 | Source citation | Backend | backend: `main/auth/AuthController.kt:213-260`; `main/auth/service/AuthServices.kt:296-398, 1029-1040`; `main/auth/dto/Dto.kt:46-71` | 2026-12-23 | Yes | DS-201, DR-193, DF-024-F003, DF-024-F007, DF-024-F015 |
| DF-024-E032 | Source citation and search | Flutter | mobile: `lib/presentation/widgets/terms_privacy_acceptance_row.dart:67-92`; `lib/presentation/screens/terms_of_use/terms_of_use_screen.dart:23-37`; `lib/presentation/screens/privacy_policy/privacy_policy_screen.dart:23-37`. Search: backend `acceptTerms` appears only in `main/auth/dto/Dto.kt`. | 2026-12-23 | Yes | DS-201, DF-024-F007 |
| DF-024-E033 | Source citation and search | Flutter | mobile: `lib/presentation/screens/login_screen/bloc/login_bloc.dart:53-71, 91-119, 359-374`; `lib/presentation/screens/login_screen/login_screen.dart:79-96`; `lib/data/repository/auth_repository_imp.dart:47-64, 264-298`; `lib/data/repository/shared_preferences_repository_imp.dart:22-35`; `lib/presentation/widgets/password_field.dart:89-105`; `android/app/src/main/AndroidManifest.xml:24-31`; `pubspec.yaml:8, 34-42`. Search: no secure-storage package in `pubspec.yaml` or `pubspec.lock`; no `allowBackup`, `dataExtractionRules` or `fullBackupContent` under `android/app/src`. | 2026-12-23 | Yes | DS-198, UI-160, DF-024-F006 |
| DF-024-E034 | Source citation | Flutter and Backend | mobile: `lib/application/network/token_interceptor.dart:14-30`; `lib/application/network/auth_interceptor.dart:25-42, 50-107, 116-162`. backend: `main/auth/AuthController.kt:557-604`; `main/auth/service/AuthServices.kt:875-900, 1128-1134` | 2026-12-23 | Yes | DS-198, DS-200 |
| DF-024-E035 | Source citation | Backend and CMS | backend: `main/auth/AuthController.kt:375-414`; `main/auth/service/AuthServices.kt:554-592, 613-665`; `main/auth/service/UserAdminService.kt:590-602`. cms: `src/app/dashboard/admin/users/page.tsx:417-439` | 2026-12-23 | Yes | DF-024-F009 |
| DF-024-E036 | Source citation | Flutter | mobile: `lib/presentation/widgets/auth_flow_header.dart:30-46`; `lib/presentation/widgets/password_field.dart:89-105`; `lib/utils/auth_flow_style.dart:43-82`; with the UI hierarchy files of DF-024-E001, DF-024-E006 and DF-024-E007 | 2026-12-23 | Yes | DF-024-F010 |
| DF-024-E037 | Source citation | Flutter | mobile: `lib/presentation/screens/login_screen/login_screen.dart:411-426`; `lib/presentation/screens/create_account/create_account_screen.dart:358-374`; `pubspec.yaml:42` | 2026-12-23 | Yes | DF-024-F013 |
| DF-024-E038 | Source citation | Backend and CMS | backend: `main/auth/service/UnifiedSmsService.kt:11-27`; `main/settings/sms/api/AdminSmsConfigController.kt:22`; `main/auth/UserAdminController.kt:176-206`. cms: `src/app/dashboard/settings/sms/page.tsx:135-150`; `src/app/dashboard/admin/users/page.tsx:465-480`. Search: no call to the admin SMS settings API under cms `src`. | 2026-12-23 | Yes | DS-200, section 6 (E) |
| DF-024-E039 | Source citation | Flutter | mobile: `lib/application/di/network_module.dart:15-36` | 2026-12-23 | Yes | Section 15 |

Each screenshot has a UI hierarchy file with the same base name under `local/evidence/DF-024/runtime/`; the capture log is `local/evidence/DF-024/runtime/capture-log.csv`. Session evidence (RTB-E014 to RTB-E017, RTB-E022, RTB-E026, RTB-E027) is registered in [RUNTIME.md](../RUNTIME.md) and cited here as corroboration. DF-025-E031 (guest entry switched off) is registered in DF-025.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-011 | DS-198 (routing and messages for unregistered, unverified, inactive and locked accounts; whether the phone step may reveal registration), DS-200 (SMS delivery and retry, code expiry, attempt limits, failure messages); linked by the handoff to DR-191, DR-192 and DR-193. Vendors and captains use the same sign-in and recovery. | DS-198, DS-200 and the whole flow stay *Notes only* until it is decided. The screens and the three rules are approved, because Q-011 does not change which inputs are requested or which fields are marked required. | [Q-011](../QUESTIONS_AND_CONFLICTS.md#q-011) | Drafted |

## 12. Findings

### DF-024-F001 · The reset code can be checked without an attempt limit

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-024 · DS-200 · UI-188 · DR-192 |
| Affected actor | Customer (the account owner); an unauthenticated third party |
| Preconditions | A reset code has been requested for the target number. Anyone can request one, within 3 requests per hour per number and per IP. |
| Reproduction steps | Not reproducible at runtime: it needs a backend, and it must never be attempted against a live service. Source-derived path: request a code for a number; call `verify-reset-code` with successive 6-digit values until it answers success; call `reset-password` with that code and a new password. |
| Expected behaviour | Proposed (authentication security baseline, for example OWASP ASVS): a one-time code accepts a small number of wrong attempts and is then void. Implemented (declared in the code): the code service limits each code to 5 wrong attempts. No design or business statement covers attempt limits. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `verifyResetCodeByPhone` compares the code with the stored reset code and then calls `isOtpValid`. Neither counts a wrong attempt. The 5-attempt limit lives only in `verifyOtp`, which reset-password uses, and the number-level reset counter is used only by reset-password. The endpoint is public and the application has no request-rate filter. A code has one million possible values and stays valid for 15 minutes (DF-024-E027, DF-024-E029). |
| Evidence IDs | DF-024-E027, DF-024-E029 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The check-before-reset endpoint was added without the attempt accounting of the consuming path. Basis: source-derived; equivalence with the deployed server is unproven. |
| Severity (proposed) | Critical |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | An account can be taken over. Orders, lockers, gifts and stored personal data become reachable by the attacker, and the owner is signed out by the reset. |
| Business impact | Account takeover, fraud and privacy incidents. Severity basis: README 29.2 Critical (c), credentials changeable by an unauthenticated party with no preventive control found in the application. It would drop to High if a rate limit in a gateway or proxy in front of the API is confirmed. |
| Operational impact | Takeovers can be traced only through the audit log, and restoring an account needs support. |
| Recommendation type | Correct |
| Recommended correction | Count wrong attempts at `verify-reset-code` against the same per-code limit as `reset-password`, void the code at the limit, and add per-number and per-IP request limits on the public auth endpoints. |
| Alternatives | (a) Drop the separate check and verify the code only at reset-password. (b) Have verify-reset-code return a short-lived, single-use reset token that reset-password requires. |
| Acceptance criteria | After 5 wrong values for one issued code, every further check, the correct code included, fails until a new code is issued. Requests beyond the per-IP limit receive 429. |
| Retest requirements | Non-production backend, fictional account: 6 wrong checks then the correct code; the same through reset-password; the audit log entries. |
| Shared reference | None |
| Status | Draft |

### DF-024-F002 · Three failed reset submissions block recovery for a number until the server restarts

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-024 · DS-200 · UI-188 · DR-192 |
| Affected actor | Customer recovering a password |
| Preconditions | Three failed `reset-password` calls for the number, by the customer or by anyone else |
| Reproduction steps | Not reproducible at runtime: it needs a backend. Source-derived: call reset-password three times with a wrong code for a number; request a new code and submit it with a valid password; the call fails. |
| Expected behaviour | Implemented (declared in the code): the refusal says *Too many reset attempts. Please request a new code.*, so a new code is meant to restore recovery. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `resetPasswordByPhone` keeps an in-memory counter per number. It increments on an unknown number, a wrong or expired stored code, or a failed code check, and is removed only after a successful reset. A new code does not reset it and it never expires. At three, every call throws `TooManyAttemptsException`, which the app receives as HTTP 500 (DF-024-F004). The counter is lost on restart and not shared between server instances (DF-024-E027). |
| Evidence IDs | DF-024-E027, DF-024-E028 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The counter is keyed by number instead of by issued code and has no reset path except success. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | The customer cannot reset the password in the app, sees *INTERNAL_SERVER_ERROR*, and has to contact support. Together with DF-024-F003, a customer can reach this state in ordinary use. |
| Business impact | Locked-out customers, and targeted denial of recovery for chosen numbers. Severity basis: README 29.2 High (c), the only workaround is support intervention for every occurrence. |
| Operational impact | Support must send a temporary password from the CMS users page, which relies on the customer's e-mail, or engineering must restart the service. |
| Recommendation type | Correct |
| Recommended correction | Count attempts per issued code; drop the counter when a new code is issued or the code expires. |
| Alternatives | Rely on the code service's per-code limit alone and remove the number-level counter. |
| Acceptance criteria | After three failed submissions, a newly requested code allows a successful reset. |
| Retest requirements | Non-production backend: three wrong submissions, a new code, a correct submission. |
| Shared reference | None |
| Status | Draft |

### DF-024-F003 · The app accepts passwords that the server rejects

| Field | Value |
|---|---|
| Category | API Contract Mismatch |
| Affected flow, steps, screens and rules | DF-024 · DS-200, DS-201 · UI-188, UI-187 · DR-192, DR-193 |
| Affected actor | Customer creating an account or resetting a password |
| Preconditions | A password of 8 or more characters that lacks an upper-case letter, a lower-case letter, a digit or a special character, or that is on the server's weak list |
| Reproduction steps | Partly observed: the sign-up form gives only the 8-character guidance (DF-024-E009). Submission not reproduced (no backend). |
| Expected behaviour | Implemented (declared in the code): the server requires 8 to 128 characters with at least one upper-case letter, lower-case letter, digit and special character, and rejects five common passwords. No design or business statement sets a password policy. |
| Observed behaviour | Observed: the only password message on sign-up is *Password must be at least 8 characters* (DF-024-E009). |
| Source-derived behaviour | Implemented: the app's `passwordValidate` checks presence and length only, and enables *Sign Up* and the reset *Continue* on that basis. The server applies the full rule at registration and at reset and answers with English text such as *Password must contain at least one uppercase letter*, which the app shows as received. At reset the rule runs after the code has been spent, so the next attempt with the same code fails as an invalid code (HTTP 500, DF-024-F004) and counts towards the three-attempt block (DF-024-F002). A password written only in Arabic letters cannot satisfy the upper- and lower-case checks (DF-024-E026, DF-024-E027, DF-024-E030, DF-024-E031). |
| Evidence IDs | DF-024-E009, DF-024-E026, DF-024-E027, DF-024-E030, DF-024-E031 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Two password rules exist, and the reset service checks strength after spending the code. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Customers learn the rule one refusal at a time, in English. At reset they also lose the code and must request another. |
| Business impact | Abandoned sign-ups and recoveries. Severity basis: README 29.2 High (a), the primary path fails for a common case; a retry recovers it, but at reset the retry needs a new code and can end in the DF-024-F002 block. |
| Operational impact | More support contacts; not measured. |
| Recommendation type | Correct |
| Recommended correction | Check strength before spending the code. Show the full rule on the sign-up and reset forms and apply the same rule on the device. Return a stable error code per failed rule and map it to localized text. |
| Alternatives | Align the server rule with the app rule. This is a security and product decision. |
| Acceptance criteria | Any password the app accepts is accepted by the server, and a refused password at reset leaves the code usable. |
| Retest requirements | Sign-up and reset with passwords missing each character class, in English and Arabic. |
| Shared reference | None |
| Status | Draft |

### DF-024-F004 · Wrong or expired reset codes return HTTP 500 and show INTERNAL_SERVER_ERROR

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-024 · DS-200 · UI-188 · DR-192 |
| Affected actor | Customer recovering a password |
| Preconditions | A wrong, expired or already used code, or the three-attempt block |
| Reproduction steps | Not reproducible at runtime: it needs a backend. Source-derived. |
| Expected behaviour | Implemented (declared in the code): `handleAuthenticationException` answers 401 with the exception message for authentication failures. Proposed: a 4xx status with a stable error code that the app maps to a localized message. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the global handler imports `javax.naming.AuthenticationException`, so its 401 handler never matches the auth module's own `AuthenticationException` family (`InvalidCredentialsException`, `TooManyAttemptsException` and others). When those are thrown outside a controller try/catch, as in verify-reset-code and reset-password, they reach the generic `RuntimeException` handler: HTTP 500, *An unexpected error occurred*, errors [`INTERNAL_SERVER_ERROR`]. The reset screen shows the first error entry, so the customer reads *INTERNAL_SERVER_ERROR*. Rate-limit, SMS and validation exceptions have their own handlers and are not affected (DF-024-E026, DF-024-E028). |
| Evidence IDs | DF-024-E026, DF-024-E027, DF-024-E028 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The wrong class was imported for the handler's exception type. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A technical code instead of advice to retry or request a new code. |
| Business impact | Lower recovery completion, and the app looks broken. Severity basis: a secondary path gives a wrong message; retry and a new code remain possible; no money, access or data effect. |
| Operational impact | Every wrong code is logged as an unhandled error with a stack trace, which hides real faults in monitoring. |
| Recommendation type | Correct |
| Recommended correction | Bind the handler to the auth module's `AuthenticationException`, or add handlers for its subclasses, with explicit statuses (401, and 429 for too many attempts). Map the codes to messages in the app. |
| Alternatives | Catch the exceptions in the two controllers. |
| Acceptance criteria | A wrong code gets a 4xx with a stable code and a localized message, and no 500 appears in the log. |
| Retest requirements | Wrong, expired and used codes on the non-production backend. Also check other endpoints that throw auth exceptions outside a try/catch. |
| Shared reference | None (proposed as a shared finding: the handler is global) |
| Status | Draft |

### DF-024-F005 · check-phone reveals whether a number has an account, with no request limit

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-024 · DS-198 · UI-163 |
| Affected actor | Unauthenticated party; customers whose numbers are queried |
| Preconditions | None: the endpoint is public |
| Reproduction steps | Not reproducible at runtime: it needs a backend, and it must not be attempted against a live service. Source-derived. |
| Expected behaviour | Proposed (security baseline): unauthenticated endpoints that reveal whether an account exists are rate limited per client and per number. Implemented (declared in the code): forgot-password deliberately answers the same way for unknown numbers. No design statement or business decision covers disclosure. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `POST auth/check-phone` returns `registered` true or false, with *Phone number is registered* or *Phone number is not registered*. The service makes no rate-limit call, the endpoint is public, and the application has no request-rate filter. Login, by contrast, is limited per number and per IP. Registration also reveals that an e-mail address or number is taken (DF-024-E023, DF-024-E029). |
| Evidence IDs | DF-024-E023, DF-024-E029 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Phone-first sign-in needs an existence check, and it was added without the throttling the login endpoint has. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Anyone holding a customer's number can confirm that the customer uses the service. Harvested lists can feed targeted phishing, SMS fraud and attempts on DF-024-F001. |
| Business impact | Privacy exposure. Severity basis: README 29.2, a personal-data defect is never below High; the exposure is limited to whether a number has an account, so Critical is not proposed. |
| Operational impact | No alerting on bulk lookups was found. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Decide under Q-011 whether the phone step may reveal registration. If it may, rate limit check-phone per IP and per number, as login is. If it may not, go straight to the password step and give one message for a wrong number or password. |
| Alternatives | A challenge (for example CAPTCHA or device attestation) after a threshold. |
| Acceptance criteria | Bulk lookups are refused after the agreed threshold, or the response no longer reveals registration. |
| Retest requirements | Non-production backend: repeated check-phone requests from one client and for one number. |
| Shared reference | None |
| Status | Draft |

### DF-024-F006 · Session tokens and the remembered password are kept in plain shared preferences

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-024 · DS-198 · UI-160 |
| Affected actor | Every signed-in customer (tokens); customers who enable Remember me (password) |
| Preconditions | Signed in; for the password, Remember me enabled |
| Reproduction steps | Not reproducible at runtime: it needs a signed-in session. Source-derived. |
| Expected behaviour | Proposed (mobile storage baseline, for example OWASP MASVS): tokens are kept in keystore-backed storage, the password is never stored, and credential storage is excluded from backup. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: access and refresh tokens are saved with plain `SharedPreferences.setString`. With Remember me on, the plain password is saved too and restored after sign-out. On the next start it is filled into the password field, where the visibility toggle can show it, and biometric sign-in reads it from storage and submits it, so the biometric prompt only gates the app's own use of the stored password. No secure-storage package is declared. The manifest does not set `android:allowBackup`, so the platform default applies; whether build 19's merged manifest differs is unverified (DF-024-E033). |
| Evidence IDs | DF-024-E033 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | Remember me and biometric sign-in were built on the general preferences store. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Anyone with the unlocked phone can reveal the password. A backup copy or a compromised device exposes it with the tokens. Reused passwords put other services at risk. |
| Business impact | Account takeover and credential-reuse risk. Severity basis: README 29.2 High (b), credential exposure contained by a preventive control (the app sandbox); it needs device access, a backup copy or another compromise. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Keep tokens in keystore-backed secure storage. Replace the stored password with a biometric unlock of a refresh token. Exclude credential storage from backup. |
| Alternatives | Limit Remember me to the number. |
| Acceptance criteria | No password in app storage; tokens not readable from the preferences file; backup rules exclude them. |
| Retest requirements | Test device, fictional account: sign in with Remember me, inspect app storage by an approved method, sign out and inspect again. |
| Shared reference | None (token storage applies to every authenticated flow; see notes) |
| Status | Draft |

### DF-024-F007 · Terms of use and Privacy policy show placeholder text, and acceptance is not recorded

| Field | Value |
|---|---|
| Category | Business Logic Gap |
| Affected flow, steps, screens and rules | DF-024 · DS-201 · UI-187 |
| Affected actor | New customer |
| Preconditions | Sign-up screen open |
| Reproduction steps | Observed in build 19: on *Sign Up*, tap *Terms of use*, return, tap *Privacy policy*. Both pages show filler text (DF-024-E010, DF-024-E011). That acceptance is not recorded is source-derived. |
| Expected behaviour | No design or business statement defines the documents or the acceptance record. The open question on policy versions and acceptance is Q-015, which is not linked to this flow. Implemented (declared in the code): the form cannot be submitted without ticking the agreement. |
| Observed behaviour | Claim 1 (placeholder legal content), observed in build 19 offline: the English Terms of use and Privacy policy pages show Lorem Ipsum filler text (DF-024-E010, DF-024-E011); the Arabic pages were not captured. Claim 2 (acceptance record) cannot be observed in the app and was not observed. |
| Source-derived behaviour | Claim 1, source verified (build 16): both screens hard-code the same filler text for every language (DF-024-E032). Claim 2, source-derived only (build 16 app and backend snapshot; the deployed server is unverified): the app sends `acceptTerms: true` with the registration, but the backend declares the field and never reads it, and the user record has no consent column, so no acceptance, version or time is stored (DF-024-E030, DF-024-E031). Google sign-up and Google sign-in create accounts without the agreement (DF-024-E030 to DF-024-E032). |
| Evidence IDs | DF-024-E010, DF-024-E011, DF-024-E030, DF-024-E031, DF-024-E032 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The legal documents and the consent record were never defined. Not Applicable: there is no designed behaviour to compare with; the gap needs a business decision. |
| Severity (proposed) | High |
| Business priority (proposed) | P1 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Customers cannot read the terms or the privacy policy they agree to. |
| Business impact | Legal and regulatory exposure. Claim 1: customers give personal data at sign-up while the terms and privacy notice they agree to are filler text. Claim 2: the business cannot show what each customer accepted, including for the processing of personal data. Severity basis: README 29.2, a confirmed personal-data defect is never rated below High. Claim 1 alone meets this, because personal data is collected under a privacy notice that does not exist; the High rating therefore does not depend on the source-only claim 2, which would support High on its own if confirmed on the deployed server. |
| Operational impact | None until a dispute or a data-protection request. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Claim 1: publish company-approved Terms of use and Privacy policy in English and Arabic. Claim 2: record acceptance with document version and time for every sign-up route, Google included. Proposed for decision under Q-015: require acceptance again when the version changes. |
| Alternatives | Link to documents hosted on the web instead of bundling them. |
| Acceptance criteria | Both pages show approved text in both languages, and the account record holds the accepted version and time. |
| Retest requirements | Claim 1: open both pages from Sign Up in English and Arabic on a device; no backend is needed. Claim 2: sign up by form and by Google on the non-production backend and inspect the stored record for the accepted version and time. |
| Shared reference | None |
| Status | Draft |

### DF-024-F008 · Sign-in and recovery have no defined error contract

| Field | Value |
|---|---|
| Category | Missing Requirement |
| Affected flow, steps, screens and rules | DF-024 · DS-198, DS-200, DS-201 · UI-163, UI-160, UI-161, UI-188, UI-187 · DR-191 |
| Affected actor | Customer |
| Preconditions | Any failed sign-in, recovery or sign-up request |
| Reproduction steps | Partly observed: the offline case gives a clear, localized banner (DF-024-E004). Other cases are not reproducible at runtime (no backend). |
| Expected behaviour | Not designed: the handoff has no error states, and the ticket says error routing needs confirmation under Q-011. |
| Observed behaviour | Observed: offline *Continue* gives *No internet connection. Check your network and try again.* and keeps the number (DF-024-E004, DF-024-E005). |
| Source-derived behaviour | Implemented, case by case. An unverified or inactive account is told the number is not registered, while registration with the same number says *Phone number already registered*. A correct password during lockout is reported as *Incorrect phone number or password*, because every 401 maps to that text. Forgot-password answers success for unknown and inactive numbers, after an SMS failure, and when rate limited, although its own API description declares 429; the app then waits for a code that will not come. Other server messages appear in English as received, and sign-up, forgot-password and profile loading fall back to *Error* when there is no response body (DF-024-E021, DF-024-E023, DF-024-E025). |
| Evidence IDs | DF-024-E004, DF-024-E005, DF-024-E021, DF-024-E023, DF-024-E025 |
| Evidence status | Partially Collected |
| Implementation assessment | Not Applicable |
| Root cause | No agreed list of error cases, codes and messages between design, app and server. Not Applicable: nothing was designed to compare with. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | Locked, deactivated and unverified customers receive misleading advice (register again, check the password), and English text appears in the Arabic app. |
| Business impact | Support contacts and abandoned recoveries. Severity basis: wrong or unclear messages on secondary paths; retry and support remain; no money, access or data effect. |
| Operational impact | Support cannot tell from a customer's report which case occurred. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Define under Q-011 the error cases and their messages; return stable codes from the server; map them to localized strings in the app. |
| Alternatives | As a minimum, translate the existing server messages. |
| Acceptance criteria | Each defined case shows its agreed message in English and Arabic. |
| Retest requirements | Each case on the non-production backend, in both languages. |
| Shared reference | SYS-F025. Flow-specific impact: sign-in and recovery, where no error states were designed to compare with |
| Status | Draft |

### DF-024-F009 · Phone-code verification reactivates an account that an administrator deactivated or locked

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-024 · account verification after DS-201 (outside the mapped steps); it changes the account status that DS-198 relies on |
| Affected actor | Customer whose account was deactivated; CMS administrator |
| Preconditions | Account deactivated or locked from the CMS, with its phone number kept |
| Reproduction steps | Not reproducible at runtime. Source-derived: request `send-phone-otp` for the number, then call `verify-phone-otp` with the received code. |
| Expected behaviour | Proposed: an account deactivated or locked by an administrator stays so until an administrator restores it. Implemented (declared in the code): password login, token refresh and check-phone all refuse inactive accounts. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `sendPhoneOtp` does not check the account status. `verifyPhoneOtp` sets e-mail verified, phone verified and active to true for any account with the number, ignores `lockedUntil`, and issues access and refresh tokens. The CMS lock action sets the account inactive and locked for 24 hours (DF-024-E035). |
| Evidence IDs | DF-024-E035 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The activation step for new accounts does not tell an unverified account from a deactivated one. |
| Severity (proposed) | High |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None for customers in good standing. |
| Business impact | Deactivations and locks, for example for fraud or abuse, can be undone by the customer. Severity basis: README 29.2 High (b), an access defect that needs the owner's own phone and stays within the owner's account. |
| Operational impact | Administrators may believe an account is blocked when it is not. |
| Recommendation type | Correct |
| Recommended correction | Activate only accounts pending verification; refuse deactivated or locked accounts with an agreed message. |
| Alternatives | Separate status values for *pending verification* and *deactivated*. |
| Acceptance criteria | A deactivated or locked account stays so after a phone code is verified, and no tokens are issued. |
| Retest requirements | Non-production backend: deactivate and lock a fictional account in the CMS, request and verify a phone code. |
| Shared reference | SYS-F023. Flow-specific impact: phone-code verification at sign-in, which also ignores the lock |
| Status | Draft |

### DF-024-F010 · Icon-only controls on sign-in and sign-up have no accessible names

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-024 · DS-198, DS-201 · UI-163, UI-187 |
| Affected actor | Customer using a screen reader |
| Preconditions | TalkBack or another accessibility service on |
| Reproduction steps | Observed in the build 19 UI hierarchy: the Google button on sign-in, the back button and both password visibility toggles on sign-up, and the country picker's close button expose no label; the picker's search field has no hint (DF-024-E001, DF-024-E006, DF-024-E007). |
| Expected behaviour | Proposed (Android accessibility guidance; WCAG 2.1 success criterion 4.1.2): every interactive control exposes a name. No design statement. |
| Observed behaviour | Observed: as in the reproduction steps. |
| Source-derived behaviour | Implemented: the back `IconButton` has no tooltip or semantics label; the password toggle and the social button are `InkWell` widgets around an icon or image with no label (DF-024-E036). The country picker is a third-party widget. |
| Evidence IDs | DF-024-E001, DF-024-E006, DF-024-E007, DF-024-E036 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | Icon controls were built without semantics labels. Not Applicable: no designed behaviour to compare with. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | High |
| Implementation effort (estimate) | Small |
| Customer impact | Screen-reader users hear unnamed buttons and cannot identify Google sign-in, Back or the password toggle. |
| Business impact | Accessibility exposure. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Add labels (tooltip or semantics) to the back, toggle and social buttons in both languages; set the picker's labels and hint. |
| Alternatives | None |
| Acceptance criteria | Every clickable node on these screens has a label in both languages. |
| Retest requirements | UI hierarchy check and a TalkBack walk-through of sign-in, sign-up and the picker. |
| Shared reference | None (the header and password widgets are shared; see notes) |
| Status | Draft |

### DF-024-F011 · In Arabic the dialling code is shown as 962+

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-024 · DS-198, DS-201 · UI-163, UI-187 (and the forgot-password screen, same widget) |
| Affected actor | Customer using Arabic |
| Preconditions | App language Arabic |
| Reproduction steps | Observed: switch to Arabic and open sign-in; the code reads 962+ (DF-024-E015, DF-024-E019; session 1, RTB-E022). |
| Expected behaviour | Proposed (bidirectional text practice): dialling codes and phone numbers keep left-to-right order (+962) inside right-to-left layouts. |
| Observed behaviour | Observed: 962+ in sessions 1 and 2. |
| Source-derived behaviour | Implemented: the `CountryCodePicker` label sits in the row with no left-to-right direction, so the plus sign moves to the end in right-to-left (DF-024-E020). |
| Evidence IDs | DF-024-E015, DF-024-E019, DF-024-E020, RTB-E022 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | No left-to-right isolation around the code label. Not Applicable: no designed behaviour to compare with. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | High |
| Implementation effort (estimate) | Small |
| Customer impact | The code looks wrong and may make customers doubt the expected number format. |
| Business impact | Minor. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Give the code label and the number field left-to-right directionality. |
| Alternatives | None |
| Acceptance criteria | Arabic shows +962 on sign-in, sign-up and forgot-password. |
| Retest requirements | The three screens in Arabic. |
| Shared reference | None |
| Status | Draft |

### DF-024-F012 · Sign-in accepts Jordanian numbers that sign-up and recovery reject

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-024 · DS-198 · UI-163 |
| Affected actor | Customer |
| Preconditions | +962 selected; 7 or 8 digits entered |
| Reproduction steps | Not reproduced (no backend). Observed only that five digits are refused (DF-024-E003). |
| Expected behaviour | Implemented (declared in the code): sign-up and recovery require nine digits starting 77, 78 or 79 for +962. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: the sign-in phone step uses the generic 7 to 15 digit rule for every code. A 7- or 8-digit Jordanian entry is sent to check-phone, where the server refuses it as *Invalid Jordan phone number format* (HTTP 400); the app shows that English text (DF-024-E020, DF-024-E023, DF-024-E030). |
| Evidence IDs | DF-024-E003, DF-024-E020, DF-024-E023, DF-024-E030 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The Jordan rule was applied to sign-up and recovery but not to sign-in. Not Applicable: no designed validation rule to compare with. |
| Severity (proposed) | Low |
| Business priority (proposed) | P4 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A mistyped number gets an English server message instead of the local hint. |
| Business impact | Minor. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Apply the Jordan rule on the sign-in phone step when +962 is selected. |
| Alternatives | None |
| Acceptance criteria | Sign-in, sign-up and recovery validate +962 numbers the same way. |
| Retest requirements | 7, 8 and 9 digits on the three screens. |
| Shared reference | None |
| Status | Draft |

### DF-024-F013 · The Apple sign-in button on iOS does nothing

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-024 · DS-198, DS-201 · UI-163, UI-187 |
| Affected actor | Customer on iOS |
| Preconditions | iOS build |
| Reproduction steps | Not reproducible at runtime: no iOS build or device was tested. |
| Expected behaviour | Implemented (declared in the code): a visible Apple button offers Sign in with Apple, and the `sign_in_with_apple` package is declared. Proposed: Apple's App Store Review Guidelines (4.8, Login Services) call for an equivalent login option when a third-party sign-in such as Google is offered; whether this app is exempt is unverified. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: on iOS, sign-in and sign-up both render an Apple button whose `onTap` is empty (DF-024-E037). |
| Evidence IDs | DF-024-E037 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The Apple sign-in flow was never connected. Basis: source-derived; the iOS build is unverified. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P2 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Medium |
| Customer impact | iOS customers tap a button that does nothing; phone and Google sign-in remain. |
| Business impact | Risk at App Store review. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Connect Sign in with Apple through the backend's social endpoint, or hide the button until it works. |
| Alternatives | Remove Google sign-in on iOS. This is a product decision. |
| Acceptance criteria | On iOS the Apple button signs the customer in, or it is not shown. |
| Retest requirements | iOS build with a test Apple ID on the non-production backend. |
| Shared reference | None |
| Status | Draft |

### DF-024-F014 · The login rate limit exempts a hard-coded administrator account

| Field | Value |
|---|---|
| Category | Permission or Role Concern |
| Affected flow, steps, screens and rules | DF-024 · DS-198 · UI-160 |
| Affected actor | The exempted administrator account; an unauthenticated party trying its password |
| Preconditions | Login attempts with that account's identifier |
| Reproduction steps | Not reproducible at runtime. Source-derived. |
| Expected behaviour | Proposed: rate limits apply to every account, and no personal identifiers are written in source code. |
| Observed behaviour | Not observed |
| Source-derived behaviour | Implemented: `checkLoginLimit` returns early for one hard-coded administrator e-mail address and phone number (not reproduced here). The separate lockout after five wrong passwords still applies to that account (DF-024-E023). |
| Evidence IDs | DF-024-E023 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | A development or support convenience left in the code. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | None |
| Business impact | The most privileged account has weaker throttling, and a person's contact details sit in the source. The lockout still prevents sustained guessing. |
| Operational impact | None |
| Recommendation type | Remove |
| Recommended correction | Remove the identifier-based exemption. |
| Alternatives | Make any exemption a configured, audited setting. |
| Acceptance criteria | No identifier-based exemption in the login limit. |
| Retest requirements | Code review; repeated logins for that account on the non-production backend. |
| Shared reference | None |
| Status | Draft |

### DF-024-F015 · Sign-up refuses full names shorter than 10 characters

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-024 · DS-201 · UI-187 · DR-193 |
| Affected actor | New customer |
| Preconditions | A name shorter than 10 characters after trimming |
| Reproduction steps | Observed: a short name shows *Full name must be at least 10 characters.* and *Sign Up* stays disabled (DF-024-E008). |
| Expected behaviour | No design or business statement sets a minimum length; DR-193 only requires a name. |
| Observed behaviour | Observed: as in the reproduction steps. |
| Source-derived behaviour | Implemented: the app's `fullNameValidate` and the server's `validateCreateAccountInput` both require at least 10 characters (DF-024-E030, DF-024-E031). |
| Evidence IDs | DF-024-E008, DF-024-E030, DF-024-E031 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | An implementation choice with no product rule behind it. Not Applicable: nothing was designed to compare with. |
| Severity (proposed) | Medium |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | Short two-part names, for example written in Arabic script, are refused; the customer has to add another name to register. |
| Business impact | Sign-up friction for a segment. Severity basis: one segment is affected and a workaround is known. |
| Operational impact | None |
| Recommendation type | Requires Product Decision |
| Recommended correction | Set the rule with the product owner (for example a minimum of two characters, or two words), then apply it in the app and on the server. |
| Alternatives | Separate first and last name fields with their own minimums. |
| Acceptance criteria | The agreed rule is enforced identically in the app and on the server. |
| Retest requirements | Short Latin and Arabic names on sign-up. |
| Shared reference | None |
| Status | Draft |

Already defined elsewhere and cited, not restated: [SYS-F001](../SHARED_FINDINGS.md#sys-f001--api-traffic-defaults-to-unencrypted-http) and [SYS-F002](../SHARED_FINDINGS.md#sys-f002--tls-certificate-validation-is-disabled-for-the-whole-app) carry this flow's passwords, codes and tokens; [SYS-F003](../SHARED_FINDINGS.md#sys-f003--core-tables-are-not-created-by-any-database-migration) covers the users and sessions tables; [SYS-F005](../SHARED_FINDINGS.md#sys-f005--start-up-sign-out-runs-before-firebase-is-initialized) occurs at start-up before DS-198; [DF-025-F001](../DF-025/REVIEW.md#df-025-f001--the-first-run-language-choice-can-be-bypassed) records that sign-in and sign-up offer no language control.

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-024-R01 | D. Technical | Correct | Make recovery one guarded transaction: per-code attempt limit across check and reset, reset by a new code; password rule before the code is spent; 4xx answers with stable codes; limits in a shared store | Corrects DF-024-F001 to DF-024-F004 together (DF-024-E026, DF-024-E027, DF-024-E028, DF-024-E029) | Yes: the limit values and messages (Q-011) |
| DF-024-R02 | B. Product | Requires Product Decision | Settle under Q-011 the customer verification and error contract: messages for unregistered, unverified, inactive and locked accounts; whether the phone step may reveal registration; what deactivation means for phone verification | Resolves DF-024-F005, DF-024-F008 and DF-024-F009 (DF-024-E023, DF-024-E025, DF-024-E035) | Yes |
| DF-024-R03 | A. Business | Requires Product Decision | Publish approved Terms of use and Privacy policy in both languages and record acceptance with version and time for every sign-up route, through Q-015 | Resolves DF-024-F007 (DF-024-E010, DF-024-E011, DF-024-E031, DF-024-E032) | Yes |

### DF-024-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Implemented: forgot-password always answers success. The code check counts no attempts. The reset call spends the code, then checks the password rule. A number-level counter blocks recovery after three failures until the server restarts. Auth failures return HTTP 500 and the app shows the raw error code. Codes and counters live in server memory. |
| Intended behaviour | Designed: the reset screen requests a code, a new password and confirmation (DR-192). The ticket leaves verification and error handling to Q-011. No business statement sets limits. |
| Identified problem | An unauthenticated party can guess a reset code. Ordinary customers can lock themselves out of recovery. Failures are reported as server errors. |
| Supporting evidence (IDs) | DF-024-E025, DF-024-E026, DF-024-E027, DF-024-E028, DF-024-E029 |
| Root cause | See DF-024-F001 to DF-024-F004. |
| User impact | Recovery that completes or fails with a clear, localized reason, and accounts that cannot be taken over through the reset path. |
| Business impact | Hypothesis: fewer takeovers and fewer support contacts about recovery. Not measured. |
| Operational impact | Fewer manual password resets and cleaner error monitoring. |
| Recommended future behaviour (To-Be, Proposed) | Proposed: forgot-password returns a uniform reply but a 429 when rate limited. Each issued code carries one attempt counter shared by verify-reset-code and reset-password, voided at the limit and replaced when a new code is issued. verify-reset-code returns a short-lived reset token. reset-password checks the password rule before using the token and the code. Every failure returns a 4xx with a stable code that the app maps to a localized message. Codes, counters and limits live in a store shared by all server instances. |
| Alternatives, with advantages and disadvantages | (a) Minimal fixes to the current endpoints: smallest change, but two endpoints still share one secret. (b) A reset token from verify-reset-code: cleaner and limits exposure of the code, but changes the API contract. (c) A single reset call with no separate check: fewest requests, but the customer types a new password before learning whether the code is right. |
| Dependencies and implementation considerations | Q-011 for the limit values and messages. App and server change together. A shared store (database or cache) for codes and counters. The global exception handler fix (DF-024-F004) helps every flow that throws auth exceptions. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: a higher share of started recoveries end in a reset, and no 500 responses on recovery endpoints. Measure the completion rate and 4xx/5xx counts per endpoint before and after. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-024-F001 to DF-024-F004. |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: limits and messages under Q-011) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Implemented)"]
    a1["forgot-password endpoint: always success"] --> a2["verify-reset-code: no attempt count"]
    a2 --> a3["reset-password endpoint: spends the code, then checks the password"]
    a3 -- "weak password" --> a4["code spent; retry fails with 500"]
    a3 -- "3 failures" --> a5["number blocked until restart"]
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["forgot-password endpoint: uniform reply, 429 when limited"] --> b2["verify-reset-code: per-code limit, returns reset token"]
    b2 --> b3["reset-password endpoint: checks the password first, then the token"]
    b3 -- "weak password" --> b4["4xx with rule code; token still valid"]
    b2 -- "limit reached" --> b5["code void; new code resets the counter"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-024 (whole flow) | Notes only | Partial Match | Partially Collected | DF-024-E001, DF-024-E007, DF-024-E017, DF-024-E022, DF-024-E026, DF-024-E027, DF-024-E028, DF-024-E030 | The phone step and sign-up are built and observed offline in English and Arabic. Password sign-in and recovery could not be reached without a backend. Source review found recovery defects: code checks without an attempt limit, a reset block until restart, a password rule mismatch and HTTP 500 on wrong codes. The design verdict waits for Q-011 (verification and error handling). |
| `DF-024/DS-198` | Notes only | Unverified | Partially Collected | DF-024-E001, DF-024-E004, DF-024-E020, DF-024-E022, DF-024-E023 | The phone-first step is built as designed. The move to the password step depends on a server check not observable offline. Messages for unregistered, inactive and locked accounts are undefined (Q-011). |
| `DF-024/DS-198/UI-163` | Approve | Verified Match | Verified | DF-024-E001, DF-024-E002, DF-024-E003, DF-024-E004, DF-024-E005, DF-024-E006, DF-024-E015, DF-024-E016, DF-024-E019, DF-024-E020 | Number entry, Continue, the sign-up link and Google are observed in English, Arabic and at 130 %. Arabic shows 962+, and icon controls lack labels. |
| `DF-024/DS-198/UI-160` | Approve | Unverified | Partially Collected | DF-024-E022 | The password step exists in source (password, Remember me, biometric, Forgot Password?, Login) but was not reached offline. |
| `DF-024/DS-199` | Approve | Unverified | Partially Collected | DF-024-E022, DF-024-E024 | Forgot Password? opens recovery, which asks for the registered number. Source only. |
| `DF-024/DS-199/UI-160` | Approve | Unverified | Partially Collected | DF-024-E022 | The Forgot Password? link is present in source; not reached offline. |
| `DF-024/DS-199/UI-161` | Approve | Unverified | Partially Collected | DF-024-E024 | Asks for the registered phone number and announces a 6-digit SMS code. Source only. |
| `DF-024/DS-200` | Notes only | Unverified | Partially Collected | DF-024-E024, DF-024-E025, DF-024-E026, DF-024-E027, DF-024-E028, DF-024-E029 | Code, then new password and confirmation, then success and sign-in. Source only. Retry, expiry, attempt limits and failure messages need a decision (Q-011); recovery defects are recorded. |
| `DF-024/DS-200/UI-161` | Approve | Unverified | Partially Collected | DF-024-E024, DF-024-E025 | Send code leads to the reset screen. The server reply is the same whether or not a code was sent. |
| `DF-024/DS-200/UI-188` | Approve | Unverified | Partially Collected | DF-024-E026 | Code entry, then new password and confirmation once the code is accepted. Source only. |
| `DF-024/DS-201` | Approve | Verified Match | Verified | DF-024-E001, DF-024-E007, DF-024-E012, DF-024-E013, DF-024-E017, DF-024-E018, DF-024-E030 | Register here opens sign-up, observed in both languages together with the leave confirmation. |
| `DF-024/DS-201/UI-163` | Approve | Verified Match | Verified | DF-024-E001, DF-024-E013, DF-024-E015, DF-024-E030 | Register here is present and opens sign-up. |
| `DF-024/DS-201/UI-187` | Approve | Verified Match | Verified | DF-024-E007, DF-024-E008, DF-024-E009, DF-024-E017, DF-024-E030 | Five required fields with asterisks, the terms agreement and validation are observed. The Terms and Privacy pages are placeholders. |
| `DF-024/DR-191` | Approve | Unverified | Partially Collected | DF-024-E022, DF-024-E024, DF-024-E025 | Recovery asks for the registered phone number. Source only. |
| `DF-024/DR-192` | Approve | Unverified | Partially Collected | DF-024-E026, DF-024-E027 | Code, new password and confirmation are requested, the password fields after the code is accepted. Source only. |
| `DF-024/DR-193` | Approve | Verified Match | Verified | DF-024-E007, DF-024-E008, DF-024-E009, DF-024-E017, DF-024-E030, DF-024-E031 | All five fields are marked required in build 19 in both languages. |

## 15. Remaining limitations

- No approved non-production backend or fictional test accounts exist, so check-phone, password sign-in, lockout, recovery, sign-up submission, account verification and Google sign-in with an account were not observed. Every statement about them is source-derived.
- The backend source is a snapshot. Whether the deployed server matches it is unverified, and any gateway, proxy or firewall limits in front of the API are unknown; DF-024-F001's severity depends on them.
- The source declares build 16 and the runtime is build 19. Every source-derived statement that could be checked agrees with build 19, but code equivalence is not proven (D07). The merged manifest of build 19 was not inspected for `allowBackup` (DF-024-F006).
- `PrettyDioLogger` is configured to log request headers and bodies, which include passwords, codes and bearer tokens, on every request (DF-024-E039). Whether it prints in release builds is unverified: the package source is not available locally and no device log of an authenticated request exists.
- Figma is unavailable (D06). Node IDs are kept, and no visual equivalence is claimed. The handoff links DR-192 to UI-161 and UI-188; where the code entry sits in the design is unverified.
- TalkBack was not exercised; accessibility statements rest on UI hierarchy dumps.
- One device profile (1080 × 2400, Android 16). iOS was not tested (DF-024-F013).
- The Arabic copy was not reviewed by a native editor. The Arabic Terms and Privacy pages were not captured.
- The deployment topology (number of server instances, restart policy) is unknown, so the effect of in-memory codes, counters and limits is stated as a risk only.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 16 of 16 flow items and 1 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-024 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:33:59.389Z) |
| Native submission status | Submitted in the explorer and exported natively; 17 records in the flow export |
| Expected scoped decision items | 16 |
| Submitted scoped decision items | 16 |
| Approved count | 13 |
| Rejected count | 0 |
| Notes-only count | 3 |
| Linked questions answered | 1 (Q-011) |
| Linked conflicts answered | 0 |
| Missing review items | 0 |
| Pending management decisions | Q-011 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Partially observed: phone step, sign-up form and legal pages observed offline; password step and recovery not reached |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `23c933941658f31e86657cbe35b31f5eed2e32888ef201fb98728b7f363e9812`) |

### Submission summary

- **Overall engineering assessment.** The phone-first sign-in step, the sign-up form and the leave confirmation are built and were observed offline in build 19 in English and Arabic. Password sign-in and SMS recovery could not be reached without a non-production backend and are assessed from the build 16 source. The design is coherent and implementable, but the verdict on the flow waits for the verification and error-handling decision.
- **Main strengths.** One phone-first entry for existing customers, a clear route to sign-up, all five registration fields marked required in both languages, a terms agreement that gates form submission, and a recovery path that asks for the registered number as designed.
- **Main concerns.** The reset code can be checked without an attempt limit (DF-024-F001, Critical unless a gateway limit is confirmed). Three failed reset submissions block recovery for a number until the server restarts (DF-024-F002). The app accepts passwords the server rejects, and at reset the code is already spent (DF-024-F003). Wrong or expired codes return a server error (DF-024-F004). The Terms of use and Privacy policy pages show placeholder text, observed at runtime, and the source shows that acceptance is not recorded (DF-024-F007).
- **Remaining implementation risks.** Account enumeration through the phone check (DF-024-F005), plain storage of tokens and the remembered password (DF-024-F006), reactivation of accounts deactivated by an administrator (DF-024-F009, SYS-F023) and the hard-coded administrator exemption from the login limit (DF-024-F014). Authentication success and error routing remain runtime pending.
- **Remaining business decisions.** Q-011 decides verification, attempt limits, the error contract, registration disclosure and the handling of deactivated accounts. Q-015 governs policy versions and the acceptance record, although it is not linked to this flow.
- **Recommended improvements.** Decide Q-011, then correct recovery as one guarded server transaction with a per-code attempt limit, aligned password rules and a defined error contract. Publish company-approved legal documents and record acceptance. Retest sign-in, recovery and sign-up on a non-production backend with fictional accounts.
- **Outstanding evidence limitations.** Partially observed: phone step, sign-up form and legal pages observed offline; password step and recovery not reached. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

None: every submitted decision equals the draft decision.
