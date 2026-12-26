# DF-025 · Explore the introductory slides: flow review

Internal draft for Mahmoud Hamam under decision D12. Every decision, finding and answer below is a proposal awaiting approval; nothing has been submitted to the Flow Explorer.

## Summary

| Field | Value |
|---|---|
| Business purpose | Introduce a new customer to the three propositions of the app (smart-locker access, gifting, shopping with locker delivery) before the first sign-in. |
| Main users | New customers on the first launch of the app |
| Current implementation | An introduction screen and a three-slide carousel in the Flutter app; content, copy and images are bundled in the app; completion and language choice are stored on the device; no network call. |
| Main observations | The flow works end to end offline in English and Arabic and at 130 % font size. Skip and Done both lead to phone sign-in, and the introduction is not shown again. The slides have no Next or Previous control: they move by swiping only. The first-run language sheet can be closed with system Back. |
| Evidence limitations | Figma is unavailable, so the pictured controls and visual design are known only from the handoff text. TalkBack was not exercised. One device profile (1080 × 2400, Android 16). |
| Overall draft assessment | Submitted to the explorer after the Phase 7 revalidation (2026-12-26): 9 Approve, 0 Reject, 2 Notes only; whole flow Notes only. Draft before revalidation: Implemented and usable. Implementation: Partial Match, because the designed Next and Previous controls are absent. Design: Notes only until Q-018 settles the first-run entry and the destination after Skip and Done. Four Low findings; one product check on third-party brand marks. |
| Draft status | Review Draft Complete, Static Assessment Complete, Runtime Fully Verified, Awaiting Mahmoud Approval |
| Coverage | Steps 4/4 · screen-at-step items 7/7 · rules 0/0 · acceptance criteria 3/3 · linked Q 1 · linked CF 0 · findings 4 |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-025 · Explore the introductory slides |
| Domain | Account and onboarding |
| Review owner | Mahmoud Hamam |
| Assignment evidence | [SCOPE.md](../../SCOPE.md#confirmed-review-scope): Confirmed · Direct owner instruction · 2026-12-23 |
| Original ticket assignee | Unassigned (preserved unchanged) |
| Implementation owner | Not recorded |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-025 · `local/workbooks/DF-025.md` · [TRACEABILITY.md](../../TRACEABILITY.md#df-025) |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · AVD `3lababee_Review_API36`, `emulator-5584` · Android 16 (API 36) · isolated: no backend ([RUNTIME.md](../RUNTIME.md)) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable (D06) |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed (D07) |
| Review dates | Started 2026-12-23 · last updated 2026-12-23 |
| Review status | Awaiting approval |

## 2. Flow definition

Taken from the ticket. Statements that later evidence contradicts are noted in the assessment sections.

| Field | Value |
|---|---|
| Objective | Explore the introductory slides. |
| Business area | Account and onboarding |
| Actors | Primary: Customer · others: none |
| Trigger | Open the new-user introduction. |
| Preconditions | The introduction is visible. |
| Inputs | Not stated in the ticket. Implemented: a language choice on first run, taps on *Skip*, *Get Started* and *Done*, and horizontal swipes. |
| Outputs | Not stated in the ticket. Implemented: the app language, a stored *onboarding completed* flag, and navigation to phone sign-in. |
| Completion condition | The final slide offers Done. The destination after exit is unverified. |
| Upstream dependencies | None |
| Downstream handoffs | None |
| Blocking decision | Branch · Q-018 |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | DS-202 shows the locker introduction. | Observed in build 19 in English, Arabic and at 130 % font size; met | Verified | DF-025-E003, DF-025-E015, DF-025-E020 |
| AC-2 | DS-203–DS-204 include gift and shopping slides. | Observed: slide 2 is the gift slide and slide 3 the shopping slide, in both languages; met | Verified | DF-025-E006, DF-025-E007, DF-025-E017, DF-025-E018 |
| AC-3 | DS-205 exposes Done. | Observed: *Done* (Arabic *تم*) appears on slide 3 only; met | Verified | DF-025-E007, DF-025-E018 |

### Current journey (As-Is)

Observed in build 19 on a fresh install. Android asks for notification permission over the splash. The introduction (UI-168) opens with a language sheet over it. After a language is chosen, *Get Started* opens the carousel: locker access (UI-191), gift (UI-167) and shopping (UI-170). The customer moves through it by swiping. *Done* on the last slide, or *Skip* on the introduction, opens phone sign-in, and later starts go straight to sign-in.

```mermaid
flowchart LR
  S["Cold start, signed out"] --> P["System dialog: notification permission"]
  P --> I["Introduction UI-168 with language sheet"]
  I -- "choose language, Get Started" --> A["Slide 1 UI-191"]
  A -- swipe --> B["Slide 2 UI-167"]
  B -- swipe --> C["Slide 3 UI-170 with Done"]
  C -- Done --> L["Phone sign-in"]
  I -- Skip --> L
  A -. "system Back" .-> I
```

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-202 · Go through the locker introduction

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Go through the locker introduction — Next or Get Started |
| Expected system response (Designed) | Locker onboarding → Locker access onboarding (Depicted states • transition inferred) |
| Observed in build 19 | Observed: on first launch the introduction shows *Smart lockers, made simple.*, a subtitle, an illustration, four feature chips (*Secure*, *Nearby*, *24/7 Access*, *Easy & Quick*), *Skip* and *Get Started*. A *Change Language* sheet (English, العربية (English translation: "Arabic")) opens over it first. *Get Started* opens slide 1 of the carousel in English and Arabic; if no language was chosen it shows the language sheet again first. Horizontal swipes do not move the introduction (session 1, RT-06). |
| Source-derived behaviour (Implemented) | Implemented: `IntroScreen` opens the language sheet after the first frame when no language has been chosen; *Get Started* checks the choice again and pushes the onboarding route; *Skip* marks onboarding complete and replaces the navigation stack with sign-in (DF-025-E022). |
| Source-derived reading | Consistent |
| Next state | Slide 1, locker access (UI-191); or phone sign-in after *Skip* |
| Alternative branches | *Skip* opens phone sign-in directly and skips the slides (DF-025-E013). The language sheet offers English or العربية (English translation: "Arabic"). |
| Error scenarios | System Back closes the language sheet without a choice (DF-025-F001). No network is involved. |
| Screens | UI-168, UI-191 |
| Rules | — |
| Design decision | Notes only |
| Implementation assessment | Verified Match |
| Evidence status | Verified |
| Evidence confidence | High |
| Evidence IDs | DF-025-E002, DF-025-E003, DF-025-E004, DF-025-E005, DF-025-E013, DF-025-E015, DF-025-E016, DF-025-E022, RTB-E008, RTB-E010 |
| Findings | DF-025-F001, DF-025-F003 |
| Outstanding questions | Q-018: whether the introduction is the first-run entry, and where *Skip* leads |

### DS-203 · Move between introductory slides

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Move between introductory slides — Next or Previous |
| Expected system response (Designed) | Locker access onboarding → Gift onboarding (Depicted states • transition inferred) |
| Observed in build 19 | Observed: slides 1 and 2 show a title, body text, an illustration and a three-dot page indicator. There is no *Next*, *Previous* or *Skip* control. A forward swipe moves to the next slide and a backward swipe returns to the previous one; in Arabic the direction is mirrored (RT-15). System Back on a slide returns to the introduction, not to the previous slide. |
| Source-derived behaviour (Implemented) | Implemented: a three-page `PageView`; the navigation widget renders nothing except on the last page, and the page dots are not interactive (DF-025-E024). |
| Source-derived reading | Partly consistent |
| Next state | Slide 2, gift (UI-167) |
| Alternative branches | Backward swipe to the previous slide; system Back to the introduction (DF-025-E009) |
| Error scenarios | None: static content, no network |
| Screens | UI-191, UI-167 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Partial Match |
| Evidence status | Verified |
| Evidence confidence | High |
| Evidence IDs | DF-025-E005, DF-025-E006, DF-025-E008, DF-025-E009, DF-025-E016, DF-025-E017, DF-025-E024, RTB-E011, RTB-E013 |
| Findings | DF-025-F002, DF-025-F003 |
| Outstanding questions | — |

### DS-204 · Read shopping introduction

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Read shopping introduction — Next |
| Expected system response (Designed) | Gift onboarding → Shopping onboarding (Depicted states • transition inferred) |
| Observed in build 19 | Observed: slide 3, *Shop from one place*, is reached by swiping from slide 2; there is no *Next* control. Slide 3 shows *Done*. Its illustration includes store tiles marked ZARA, H&M, SEPHORA and a swoosh-style logo (DF-025-R02). |
| Source-derived behaviour (Implemented) | Implemented: as DS-203. Slide 3 uses the bundled image `onboarding_3.png`, which carries the same store tiles (DF-025-E024, DF-025-E028). |
| Source-derived reading | Partly consistent |
| Next state | Slide 3, shopping (UI-170), with *Done* |
| Alternative branches | Backward swipe to slide 2; system Back to the introduction |
| Error scenarios | None: static content, no network |
| Screens | UI-167, UI-170 |
| Rules | — |
| Design decision | Approve |
| Implementation assessment | Partial Match |
| Evidence status | Verified |
| Evidence confidence | High |
| Evidence IDs | DF-025-E006, DF-025-E007, DF-025-E018, DF-025-E021, DF-025-E024, DF-025-E028, RTB-E012 |
| Findings | DF-025-F002 |
| Outstanding questions | — |

### DS-205 · Finish onboarding

| Field | Value |
|---|---|
| Actor | Customer |
| User action | Finish onboarding — Done |
| Expected system response (Designed) | Shopping onboarding → off-screen or unverified (Depicted states • transition inferred) |
| Observed in build 19 | Observed: *Done* is a full-width button on slide 3 only. It opens phone sign-in (*Welcome back*) in English and Arabic. On the next cold start the app opens sign-in directly, so completion persists (also session 1, RT-10 and RT-14). |
| Source-derived behaviour (Implemented) | Implemented: `_goToLogin` marks onboarding complete and replaces the stack with sign-in; at start-up a signed-out user goes to sign-in when onboarding is complete, otherwise to the introduction (DF-025-E024, DF-025-E025). `markCompleted` starts the save without waiting for it; no effect was observed. |
| Source-derived reading | Consistent |
| Next state | Phone sign-in (DF-024). The design leaves the destination open (Q-018). |
| Alternative branches | System Back to the introduction, then *Skip*: same destination |
| Error scenarios | None observed. Source-derived: if the app is killed within the moment the flag is being written, the introduction could appear again on the next start; not reproduced. |
| Screens | UI-170 |
| Rules | — |
| Design decision | Notes only |
| Implementation assessment | Verified Match |
| Evidence status | Verified |
| Evidence confidence | High |
| Evidence IDs | DF-025-E007, DF-025-E010, DF-025-E014, DF-025-E018, DF-025-E019, DF-025-E024, DF-025-E025, RTB-E014, RTB-E018 |
| Findings | — |
| Outstanding questions | Q-018: destination after *Done* |

## 4. Screen assessment

One row per screen at each step; screens linked to the flow but not to a step have DS "—". Visual claims rest on screenshots only; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-202 | UI-168 | Sites 432:1816 | Locker onboarding: Screen | Approve | Verified Match | Verified | DF-025-E003, DF-025-E012, DF-025-E015, DF-025-E020, DF-025-E022 | The introduction shows the locker proposition, four feature chips, *Skip* and *Get Started* in both languages and at 130 % font size. Its content fits its role; visual equivalence with the node is not claimed. Status-bar icons are white on the light background (DF-025-F003). |
| DS-202 | UI-191 | Sites 1341:637 | Locker access onboarding: Screen | Approve | Verified Match | Verified | DF-025-E005, DF-025-E016, DF-025-E022 | Reached from *Get Started* as designed. |
| DS-203 | UI-191 | Sites 1341:637 | Locker access onboarding: Screen | Approve | Partial Match | Verified | DF-025-E005, DF-025-E016, DF-025-E024 | Slide 1 content matches its role (*Always open, Always ready*). It has no *Next* or *Previous* control (DF-025-F002). |
| DS-203 | UI-167 | Sites 430:744 | Gift onboarding: Screen | Approve | Partial Match | Verified | DF-025-E006, DF-025-E008, DF-025-E017, DF-025-E024 | Slide 2 (*Make every surprise special*). It is reached and left by swiping only (DF-025-F002). |
| DS-204 | UI-167 | Sites 430:744 | Gift onboarding: Screen | Approve | Partial Match | Verified | DF-025-E006, DF-025-E017, DF-025-E024 | There is no *Next* control to move on to the shopping slide (DF-025-F002). |
| DS-204 | UI-170 | Sites 435:954 | Shopping onboarding: Screen | Approve | Verified Match | Verified | DF-025-E007, DF-025-E018, DF-025-E021, DF-025-E028 | Slide 3 (*Shop from one place*) is observed in both languages and at 130 %. Its illustration shows third-party store marks; whether the designed node shows them is unverified, so the design verdict waits for DF-025-R02. |
| DS-205 | UI-170 | Sites 435:954 | Shopping onboarding: Screen | Approve | Verified Match | Verified | DF-025-E007, DF-025-E018, DF-025-E024 | *Done* is present, which meets AC-3. Where it leads is open (Q-018), and the store marks are as above. |

### Screen observations

- **Language.** The Arabic run mirrors every screen, including the slide order and the swipe direction, and uses an Arabic font. The language sheet's title reads *Change Language* (Arabic *تغيير اللغة*), wording meant for changing a language later rather than choosing one on first run.
- **Text size.** At 130 % font size the introduction title and subtitle grow and nothing is clipped. The slide titles grow less than the body text.
- **Accessibility tree.** Buttons expose labels. Each slide is exposed as one image node whose label holds the title and body (session 1, RT-20). The page dots expose no label. TalkBack itself was not exercised.
- **Orientation.** The app is locked to portrait (RT-17).

## 5. Rule assessment

One block per DR linked to this flow; the decision applies to the rule within this flow only.

None: the handoff assigns no rule to this flow.

## 6. Six-perspective analysis

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | The slides present the three propositions plainly in both languages. The flow handles no money or personal data. One legal exposure: the shopping illustration shows the marks of third-party retailers, and whether the business may display them is unknown. | DF-025-E007, DF-025-E028 | DF-025-R02 |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | The slides match the locker, gift and shopping journeys (DF-014 to DF-021, DF-026 to DF-028). The design leaves the first-run entry and the exit destination open (Q-018); the build sends both exits to sign-in. A guest entry exists in the code but is switched off. Language choice is part of the built first run but absent from the design. | DF-025-E013, DF-025-E010, DF-025-E031 | Q-018, DF-025-F001 |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Clear copy, full right-to-left layout, readable at 130 %. Effort and clarity suffer in four places: swiping is the only way between slides and the slides have no *Skip*; the first-run language choice can be bypassed; the status-bar icons are hard to read; and the system asks for notification permission before the app has shown anything. | DF-025-E001, DF-025-E003, DF-025-E005, DF-025-E009, DF-025-E011, DF-025-E020 | DF-025-F001, DF-025-F002, DF-025-F003, DF-025-F004 |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | Simple and local, with no network dependency, and onboarding completion persists. Three weaknesses: the language sheet is meant to be non-dismissible but system Back closes it; the completion flag is saved without being awaited; and a full-screen first-run language screen exists in the code but is not routed. At start-up, sign-out runs before Firebase is ready (SYS-F005), observed on the first launch of this flow. | DF-025-E022, DF-025-E023, DF-025-E025, RTB-E027 | DF-025-F001, SYS-F005 |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | No concern. The slides are static and bundled, so changing copy or images needs an app release; no CMS function manages them, which is acceptable for static onboarding. | DF-025-E029 | — |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | Make the first run explicit: a language choice that cannot be skipped, visible *Next* and *Skip* on every slide, and the notification request moved to the moment it is needed. | DF-025-E001, DF-025-E003, DF-025-E024 | DF-025-R01 |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](../RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Fully observed offline: all four steps, both exits (*Skip* and *Done*), relaunch after completion, English and Arabic, and 130 % font size. Session 1 (Phase 2, RTB-E004 to RTB-E023) and session 2 (W0, 2026-12-23, these screenshots) agree. |
| Entry point | Cold start after clearing the app's data (`pm clear`), signed out, network isolated (RTB-E026) |
| Evidence still needed | A TalkBack walk-through of the carousel; a second screen size (small phone or tablet) |

#### OBS-1 · Notification permission dialog over the splash (first launch)

<img src="screenshots/DF-025_PRE_UNMAPPED_01_Notification-Prompt-Over-Splash.png" width="240" alt="System dialog asking to allow notifications, over the splash">

- **Evidence** DF-025-E001 · before DS-202 · system dialog, no UI record · English
- **Action** Cold start after clearing the app's data.
- **Expected** Not designed: the handoff has no permission step.
- **Observed** Android's *Allow 3lababee to send you notifications?* dialog appears over the splash before any app screen. The operator chose *Don't allow*.
- **Establishes** The app asks for notification permission at start-up, without context (DF-025-F004).
- **Limitations** Android 16 behaviour; older Android versions have no runtime notification permission.

#### OBS-2 · Language sheet on first launch

<img src="screenshots/DF-025_PRE_UNMAPPED_02_Language-Picker-First-Launch.png" width="240" alt="Change Language bottom sheet with English and Arabic over the introduction">

- **Evidence** DF-025-E002 · DS-202 · UI-168 with a sheet not in the handoff · English
- **Action** Permission dialog answered.
- **Expected** Not designed. Implemented (declared in the code): a non-dismissible first-run language choice.
- **Observed** A bottom sheet titled *Change Language* offers *English* and *العربية* (English translation: "Arabic") over the introduction.
- **Establishes** Language choice is part of the built first run.
- **Limitations** None.

#### OBS-3 · System Back closes the language sheet

<img src="screenshots/DF-025_DS-202_UI-168_03_Intro-After-Back-Dismissed-Picker.png" width="240" alt="Introduction screen after the language sheet was closed with Back">

- **Evidence** DF-025-E003 · DS-202 · UI-168 · English (device language)
- **Action** System Back while the language sheet is open.
- **Expected** Implemented (declared in the code): the sheet stays until a language is chosen.
- **Observed** The sheet closes and the introduction remains, in the device language, with no language recorded.
- **Establishes** The non-dismissible sheet can be dismissed (DF-025-F001). It also shows the introduction content (AC-1).
- **Limitations** Observed once, in session 2.

#### OBS-4 · Get Started asks for the language again

<img src="screenshots/DF-025_DS-202_UI-168_04_Get-Started-Reprompts-Language.png" width="240" alt="Language sheet shown again after Get Started">

- **Evidence** DF-025-E004 · DS-202 · UI-168 · English
- **Action** *Get Started* after the sheet was closed without a choice.
- **Expected** Implemented: the carousel opens only after a language is chosen.
- **Observed** The language sheet opens again; after *English*, slide 1 opens.
- **Establishes** *Get Started* guards the language choice; *Skip* does not (DF-025-F001).
- **Limitations** None.

#### OBS-5 · The three slides in English

<img src="screenshots/DF-025_DS-203_UI-191_05_Slide1-Locker-Access-EN.png" width="200" alt="Slide 1: Always open, Always ready"> <img src="screenshots/DF-025_DS-203_UI-167_06_Slide2-Gift-EN.png" width="200" alt="Slide 2: Make every surprise special"> <img src="screenshots/DF-025_DS-204_UI-170_07_Slide3-Shopping-With-Done-EN.png" width="200" alt="Slide 3: Shop from one place, with Done">

- **Evidence** DF-025-E005 (slide 1, UI-191), DF-025-E006 (slide 2, UI-167), DF-025-E007 (slide 3, UI-170) · DS-202 to DS-205 · English
- **Action** *Get Started*, then forward swipes.
- **Expected** Designed: locker access, gift and shopping slides, moved through with *Next* or *Previous*; *Done* on the last slide.
- **Observed** The three slides appear in the designed order with a page indicator. Slides 1 and 2 have no control at all; slide 3 has *Done*. The slide 3 illustration shows store tiles marked ZARA, H&M, SEPHORA and a swoosh-style logo.
- **Establishes** AC-2 and AC-3 are met; there are no *Next* or *Previous* controls (DF-025-F002); the brand marks (DF-025-R02).
- **Limitations** Visual comparison with the Figma nodes is not possible.

#### OBS-6 · Backward swipe and system Back on the carousel

<img src="screenshots/DF-025_DS-203_UI-167_08_Backward-Swipe-Returns-To-Slide2-EN.png" width="200" alt="Slide 2 after a backward swipe from slide 3"> <img src="screenshots/DF-025_DS-203_UNMAPPED_09_System-Back-On-Carousel-Returns-To-Intro-EN.png" width="200" alt="Introduction after system Back on the carousel">

- **Evidence** DF-025-E008 (backward swipe, UI-167), DF-025-E009 (system Back) · DS-203 · English
- **Action** Backward swipe from slide 3, then system Back on slide 2.
- **Expected** Designed: *Previous* returns to the previous slide.
- **Observed** The backward swipe returns to slide 2. System Back leaves the carousel and returns to the introduction.
- **Establishes** Backward movement exists only as a swipe (DF-025-F002).
- **Limitations** None.

#### OBS-7 · Done and Skip both open phone sign-in

<img src="screenshots/DF-025_DS-205_UNMAPPED_10_After-Done-Sign-In-EN.png" width="200" alt="Sign-in screen after Done"> <img src="screenshots/DF-025_DS-202_UI-168_12_Intro-Language-Already-Chosen-EN.png" width="200" alt="Introduction with the language already chosen"> <img src="screenshots/DF-025_DS-202_UNMAPPED_13_Skip-Opens-Sign-In-EN.png" width="200" alt="Sign-in screen after Skip">

- **Evidence** DF-025-E010 (after *Done*), DF-025-E012 (introduction, language chosen), DF-025-E013 (after *Skip*) · DS-205, DS-202 · English
- **Action** *Done* on slide 3. Then, after clearing data and choosing a language, *Skip* on the introduction.
- **Expected** Designed: destination open (Q-018).
- **Observed** Both open the phone sign-in screen (*Welcome back*, +962, *Continue*, *Register here*, Google). Once a language is chosen, the sheet closes and the introduction remains (DF-025-E012).
- **Establishes** Both exits lead to the same destination.
- **Limitations** This is the access boundary of the app; nothing beyond sign-in was attempted.

#### OBS-8 · Second launch and relaunch after completion

<img src="screenshots/DF-025_PRE_UNMAPPED_11_Second-Launch-Notification-Prompt-Again.png" width="200" alt="Notification permission dialog again on the second launch"> <img src="screenshots/DF-025_DS-205_UNMAPPED_14_Relaunch-After-Onboarding-Opens-Sign-In-EN.png" width="200" alt="Sign-in opens directly on relaunch after onboarding">

- **Evidence** DF-025-E011 (second-launch dialog), DF-025-E014 (relaunch) · before DS-202, DS-205 · English
- **Action** Cold starts after the first denial, and after completing onboarding.
- **Expected** Designed: no statement. Implemented: the introduction is shown once.
- **Observed** The permission dialog appears again on the second launch; Android stops asking after the second denial (RT-04). After completion, the app opens sign-in directly.
- **Establishes** Completion persists; the permission request repeats once (DF-025-F004).
- **Limitations** During this session the permission was granted by an unplanned click on the emulator window and revoked at once ([RUNTIME.md](../RUNTIME.md)); E011 was captured before that event.

#### OBS-9 · Arabic run

<img src="screenshots/DF-025_DS-202_UI-168_15_Intro-AR.png" width="160" alt="Introduction in Arabic"> <img src="screenshots/DF-025_DS-203_UI-191_16_Slide1-Locker-Access-AR.png" width="160" alt="Slide 1 in Arabic"> <img src="screenshots/DF-025_DS-203_UI-167_17_Slide2-Gift-AR.png" width="160" alt="Slide 2 in Arabic"> <img src="screenshots/DF-025_DS-204_UI-170_18_Slide3-Shopping-With-Done-AR.png" width="160" alt="Slide 3 in Arabic with Done"> <img src="screenshots/DF-025_DS-205_UNMAPPED_19_After-Done-Sign-In-AR.png" width="160" alt="Sign-in in Arabic after Done">

- **Evidence** DF-025-E015 (introduction), DF-025-E016 (slide 1), DF-025-E017 (slide 2), DF-025-E018 (slide 3), DF-025-E019 (sign-in) · DS-202 to DS-205 · Arabic
- **Action** Cleared data, chose العربية (English translation: "Arabic"), then went through the same path.
- **Expected** Designed: the same content in Arabic.
- **Observed** Every screen is mirrored and translated (*خزائن ذكية، بكل بساطة.* (English translation: "Smart lockers, simply."), *ابدأ الآن* (English translation: "Start now"), *تخطّي* (English translation: "Skip"), *تم* (English translation: "Done")). *Done* leads to Arabic sign-in.
- **Establishes** AC-1 to AC-3 in Arabic.
- **Limitations** The Arabic copy was not reviewed by a native editor.

#### OBS-10 · 130 % font size

<img src="screenshots/DF-025_DS-202_UI-168_20_Intro-Font-Scale-130-EN.png" width="200" alt="Introduction at 130 percent font size"> <img src="screenshots/DF-025_DS-204_UI-170_21_Slide3-Font-Scale-130-EN.png" width="200" alt="Slide 3 at 130 percent font size">

- **Evidence** DF-025-E020 (introduction), DF-025-E021 (slide 3) · DS-202, DS-204 · English
- **Action** System font scale 1.3, then the introduction and slide 3.
- **Expected** No design statement. Platform accessibility practice: text stays readable and unclipped.
- **Observed** Introduction text grows and nothing is clipped. The slide 3 title grows less than the body text.
- **Establishes** Readable at a common large-text setting.
- **Limitations** Font scale restored to 1.0 afterwards; larger scales not tested.

## 8. Source traceability

One row per layer used by a step. Paths are in the mobile source snapshot (`mobile-codex-release-feedback-20261025`).

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-202 | Figma | Unverified: Figma unavailable (D06); nodes Sites 432:1816 and 1341:637 kept | — | — | — | — |
| DS-202 | APK | Build 19 observations, OBS-1 to OBS-4, OBS-7 | — | — | Introduction, language sheet, *Get Started*, *Skip* | DF-025-E001 to DF-025-E004, DF-025-E013 |
| DS-202 | Flutter | [`addPostFrameCallback` intro_screen.dart:24-27](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/intro_screen.dart#L24-L27) | `addPostFrameCallback` | 24-27 | The language check runs after the first frame | DF-025-E022 |
| DS-202 | Flutter | [`didPopNext` intro_screen.dart:42-47](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/intro_screen.dart#L42-L47) | `didPopNext` | 42-47 | The comment states the sheet is *deliberately non-dismissible* | DF-025-E022 |
| DS-202 | Flutter | [`_maybeShowLanguagePicker` intro_screen.dart:49-56](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/intro_screen.dart#L49-L56) | `_maybeShowLanguagePicker` | 49-56 | Opens the sheet with `isDismissible: false` when no language is chosen | DF-025-E022 |
| DS-202 | Flutter | [`markCompleted` intro_screen.dart:71-91](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/intro_screen.dart#L71-L91) | `markCompleted` | 71-91 | *Skip*: marks onboarding complete and opens sign-in, without checking the language choice | DF-025-E022 |
| DS-202 | Flutter | [`showLanguagePickerDialog` intro_screen.dart:124-134](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/intro_screen.dart#L124-L134) | `showLanguagePickerDialog` | 124-134 | *Get Started*: asks for the language if needed, then pushes the onboarding route | DF-025-E022 |
| DS-202 | Flutter | [`showModalBottomSheet` language_picker_dialog.dart:6-10](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/widgets/language_picker_dialog.dart#L6-L10) | `showModalBottomSheet` | 6-10 | `isDismissible` controls only scrim taps and dragging; no back-button guard | DF-025-E023 |
| DS-202 | Flutter | [`switchAppLocale` locale_switch.dart:7-14](../../local/source/mobile-codex-release-feedback-20261025/lib/utils/locale_switch.dart#L7-L14) | `switchAppLocale` | 7-14 | The language is recorded as chosen only when one is picked | DF-025-E023 |
| DS-202 | Flutter | [`FirstRunLanguageScreen` first_run_language_screen.dart:11-24](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/first_run_language_screen.dart#L11-L24) | `FirstRunLanguageScreen` | 11-24 | A full-screen first-run language choice exists but no route or screen refers to it | DF-025-E023 |
| DS-202 | Flutter | [`showLanguagePickerDialog` account_widget.dart:58](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/account/widget/account_widget.dart#L58) | `showLanguagePickerDialog` | 58 | The other language controls are in Account and Settings; sign-in and registration have none | DF-025-E023 |
| DS-202 | Flutter | [`introScreen` app_router.dart:490-499](../../local/source/mobile-codex-release-feedback-20261025/lib/application/app_router.dart#L490-L499) | `introScreen` | 490-499 | Routes for the introduction and the carousel | DF-025-E025 |
| DS-203 | Flutter | [`_pages` onboarding_screen.dart:26-42](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/onboarding_screen.dart#L26-L42) | `_pages` | 26-42 | Three pages: locker access, gift, shopping | DF-025-E024 |
| DS-203 | Flutter | [`PageView.builder` onboarding_screen.dart:68-81](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/onboarding_screen.dart#L68-L81) | `PageView.builder` | 68-81 | Swipe navigation between pages | DF-025-E024 |
| DS-203 | Flutter | [`AnimatedContainer` onboarding_screen.dart:83-103](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/onboarding_screen.dart#L83-L103) | `AnimatedContainer` | 83-103 | Page dots: decoration only, no tap handler | DF-025-E024 |
| DS-203 | Flutter | [`SizedBox.shrink` onboarding_nav_buttons.dart:18-37](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/widget/onboarding_nav_buttons.dart#L18-L37) | `SizedBox.shrink` | 18-37 | No control on pages 1 and 2; *Done* on the last page only | DF-025-E024 |
| DS-203 | Flutter | [`onboarding_shop_title` en.json:1838-1846](../../local/source/mobile-codex-release-feedback-20261025/assets/translations/en.json#L1838-L1846) | `onboarding_shop_title` | 1838-1846 | Slide copy in English; the same keys exist in `ar.json` | DF-025-E030 |
| DS-204 | Flutter | [onboarding_3.png](../../local/source/mobile-codex-release-feedback-20261025/assets/images/onboarding/onboarding_3.png) | — | — | Bundled slide 3 image with the third-party store tiles (also at 2.0x and 3.0x) | DF-025-E028 |
| DS-205 | Flutter | [`_goToLogin` onboarding_screen.dart:44-52](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/onboarding/onboarding_screen.dart#L44-L52) | `_goToLogin` | 44-52 | *Done*: marks completion and opens sign-in | DF-025-E024 |
| DS-205 | Flutter | [`markCompleted` onboarding_prefs.dart:17-22](../../local/source/mobile-codex-release-feedback-20261025/lib/application/onboarding_prefs.dart#L17-L22) | `markCompleted` | 17-22 | The save is started but not awaited | DF-025-E025 |
| DS-205 | Flutter | [`onboardingDone` splash_screen.dart:125-139](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/splash_screen.dart#L125-L139) | `onboardingDone` | 125-139 | Signed-out start: sign-in if onboarding is complete or a captain invite is pending, otherwise the introduction | DF-025-E025 |
| DS-205 | Flutter | [`showGuestButton` login_screen.dart:308-312](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/login_screen.dart#L308-L312) | `showGuestButton` | 308-312 | The guest entry on sign-in is switched off | DF-025-E031 |
| — | Flutter | [`overlayStyle` splash_brand_view.dart:19-24](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/splash_screen/widget/splash_brand_view.dart#L19-L24) | `overlayStyle` | 19-24 | The splash sets light status-bar icons; the introduction and carousel set none, so the light icons remain | DF-025-E026 |
| — | Flutter | [`SystemUiOverlayStyle.dark` login_screen.dart:65-69](../../local/source/mobile-codex-release-feedback-20261025/lib/presentation/screens/login_screen/login_screen.dart#L65-L69) | `SystemUiOverlayStyle.dark` | 65-69 | Sign-in sets dark icons for its light background | DF-025-E026 |
| — | Flutter | [`Permission.notification` firebase_messaging_service.dart:180-183](../../local/source/mobile-codex-release-feedback-20261025/lib/managers/firebase_messaging_service.dart#L180-L183) | `Permission.notification` | 180-183 | The Android notification permission request | DF-025-E027 |
| — | Flutter | [`initializeFirebaseMessaging` startup_bootstrap.dart:36-58](../../local/source/mobile-codex-release-feedback-20261025/lib/application/startup_bootstrap.dart#L36-L58) | `initializeFirebaseMessaging` | 36-58 | Messaging, and with it the permission request, starts in the background start-up task | DF-025-E027 |
| — | Flutter | [`startBackgroundBootstrap` main.dart:58-62](../../local/source/mobile-codex-release-feedback-20261025/lib/main.dart#L58-L62) | `startBackgroundBootstrap` | 58-62 | The background start-up task runs after the first frame, so the dialog appears over the splash | DF-025-E027 |
| All | API | Not applicable: the flow makes no network call | — | — | — | — |
| All | Backend | Not applicable: no server behaviour | — | — | — | — |
| All | DB | Not applicable: the two flags are stored on the device in shared preferences | — | — | — | — |
| All | CMS | Searched: no CMS management of the slides; none is needed for static content | — | — | Recorded search, `review_matrix.csv` | DF-025-E029 |
| — | External | Firebase Messaging at start-up, outside the flow's steps (SYS-F005, DF-025-F004) | — | — | — | RTB-E027 |

## 9. Negative scenarios

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 System Back on the first-run language sheet | DS-202 | Navigation | Observed | Declared in the code: the sheet stays until a language is chosen | The sheet closes; the introduction stays in the device language | Verified | DF-025-E002, DF-025-E003, DF-025-E023 | DF-025-F001 |
| NS-2 *Skip* without a language chosen | DS-202 | Navigation | Source-derived | A language is chosen before onboarding ends | *Skip* opens sign-in without checking; sign-in and registration offer no language control | Partially Collected | DF-025-E022, DF-025-E023 | DF-025-F001 |
| NS-3 *Get Started* without a language chosen | DS-202 | Validation | Observed | The carousel waits for a choice | The sheet opens again; the carousel opens after a choice | Verified | DF-025-E004, DF-025-E022 | — |
| NS-4 System Back on a slide | DS-203 | Navigation | Observed | Designed: *Previous* returns one slide | Returns to the introduction (also RT-09) | Verified | DF-025-E009, RTB-E013 | DF-025-F002 |
| NS-5 Notification permission denied twice | — | Permission | Observed | Not designed | Android stops asking (`USER_FIXED`); the app continues normally (RT-04) | Verified | DF-025-E001, DF-025-E011, RTB-E024 | DF-025-F004 |
| NS-6 No network | All | Offline | Observed | The introduction needs no network | The whole flow works offline | Verified | RTB-E026, DF-025-E010 | — |
| NS-7 App killed just after *Done* | DS-205 | Persistence | Source-derived | Completion is stored before leaving | The save is not awaited; a kill inside the write could show the introduction again; not reproduced | Partially Collected | DF-025-E025 | — |
| NS-8 Rotation to landscape | All | Device | Observed | — | Portrait lock; the screen does not rotate (RT-17) | Verified | RTB-E023 | — |
| NS-9 Large font (130 %) | DS-202, DS-204 | Accessibility | Observed | Text readable, not clipped | Readable, not clipped | Verified | DF-025-E020, DF-025-E021 | — |
| NS-10 Unhandled exception at first start | — | Start-up | Observed | No unhandled exception | `[core/no-app]` from sign-out before Firebase is ready; no visible effect | Verified | RTB-E027 | SYS-F005 |
| NS-11 TalkBack navigation of the carousel | DS-203 | Accessibility | Unverified | Slides can be moved with TalkBack scroll actions | Not exercised | Not Collected | — | — |

## 10. Evidence register

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-025-E001 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_PRE_UNMAPPED_01_Notification-Prompt-Over-Splash.png` | 2026-12-23 | Yes: no personal data | DF-025-F004 |
| DF-025-E002 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_PRE_UNMAPPED_02_Language-Picker-First-Launch.png` | 2026-12-23 | Yes | DS-202, DF-025-F001 |
| DF-025-E003 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-202_UI-168_03_Intro-After-Back-Dismissed-Picker.png` | 2026-12-23 | Yes | DS-202, UI-168, DF-025-F001, DF-025-F003 |
| DF-025-E004 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-202_UI-168_04_Get-Started-Reprompts-Language.png` | 2026-12-23 | Yes | DS-202 |
| DF-025-E005 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-203_UI-191_05_Slide1-Locker-Access-EN.png` | 2026-12-23 | Yes | DS-202, DS-203, UI-191 |
| DF-025-E006 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-203_UI-167_06_Slide2-Gift-EN.png` | 2026-12-23 | Yes | DS-203, DS-204, UI-167 |
| DF-025-E007 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-204_UI-170_07_Slide3-Shopping-With-Done-EN.png` | 2026-12-23 | Yes | DS-204, DS-205, UI-170 |
| DF-025-E008 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-203_UI-167_08_Backward-Swipe-Returns-To-Slide2-EN.png` | 2026-12-23 | Yes | DS-203 |
| DF-025-E009 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-203_UNMAPPED_09_System-Back-On-Carousel-Returns-To-Intro-EN.png` | 2026-12-23 | Yes | DS-203, DF-025-F002 |
| DF-025-E010 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-205_UNMAPPED_10_After-Done-Sign-In-EN.png` | 2026-12-23 | Yes | DS-205, Q-018 |
| DF-025-E011 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_PRE_UNMAPPED_11_Second-Launch-Notification-Prompt-Again.png` | 2026-12-23 | Yes | DF-025-F004 |
| DF-025-E012 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-202_UI-168_12_Intro-Language-Already-Chosen-EN.png` | 2026-12-23 | Yes | DS-202, UI-168 |
| DF-025-E013 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-202_UNMAPPED_13_Skip-Opens-Sign-In-EN.png` | 2026-12-23 | Yes | DS-202, Q-018 |
| DF-025-E014 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-205_UNMAPPED_14_Relaunch-After-Onboarding-Opens-Sign-In-EN.png` | 2026-12-23 | Yes | DS-205 |
| DF-025-E015 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-202_UI-168_15_Intro-AR.png` | 2026-12-23 | Yes | DS-202, UI-168 |
| DF-025-E016 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-203_UI-191_16_Slide1-Locker-Access-AR.png` | 2026-12-23 | Yes | DS-202, DS-203, UI-191 |
| DF-025-E017 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-203_UI-167_17_Slide2-Gift-AR.png` | 2026-12-23 | Yes | DS-203, DS-204, UI-167 |
| DF-025-E018 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-204_UI-170_18_Slide3-Shopping-With-Done-AR.png` | 2026-12-23 | Yes | DS-204, DS-205, UI-170 |
| DF-025-E019 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-205_UNMAPPED_19_After-Done-Sign-In-AR.png` | 2026-12-23 | Yes | DS-205 |
| DF-025-E020 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-202_UI-168_20_Intro-Font-Scale-130-EN.png` | 2026-12-23 | Yes | DS-202, UI-168 |
| DF-025-E021 | Screenshot and UI hierarchy | APK | `local/evidence/DF-025/screenshots/DF-025_DS-204_UI-170_21_Slide3-Font-Scale-130-EN.png` | 2026-12-23 | Yes | DS-204, UI-170 |
| DF-025-E022 | Source citation | Flutter | `lib/presentation/screens/onboarding/intro_screen.dart:24-27, 42-56, 71-91, 124-134` | 2026-12-23 | Yes | DS-202, DF-025-F001 |
| DF-025-E023 | Source citation and search | Flutter | `lib/presentation/widgets/language_picker_dialog.dart:6-10`; `lib/utils/locale_switch.dart:7-14`; `lib/presentation/screens/onboarding/first_run_language_screen.dart:11-24`; `lib/presentation/screens/account/widget/account_widget.dart:58`. Search: `switchAppLocale` and `showLanguagePickerDialog` are called only from the language sheet, Account, Settings and the unrouted first-run screen. | 2026-12-23 | Yes | DS-202, DF-025-F001 |
| DF-025-E024 | Source citation | Flutter | `lib/presentation/screens/onboarding/onboarding_screen.dart:26-52, 68-111`; `lib/presentation/screens/onboarding/widget/onboarding_nav_buttons.dart:18-37` | 2026-12-23 | Yes | DS-203, DS-204, DS-205, DF-025-F002 |
| DF-025-E025 | Source citation | Flutter | `lib/application/onboarding_prefs.dart:17-22`; `lib/presentation/screens/splash_screen/splash_screen.dart:125-139`; `lib/application/app_router.dart:490-499` | 2026-12-23 | Yes | DS-205, Q-018 |
| DF-025-E026 | Source citation and search | Flutter | `lib/presentation/screens/splash_screen/widget/splash_brand_view.dart:19-24`; `lib/presentation/screens/login_screen/login_screen.dart:65-69`. Search: no `SystemUiOverlayStyle` in the intro or onboarding screens. | 2026-12-23 | Yes | DF-025-F003 |
| DF-025-E027 | Source citation | Flutter | `lib/managers/firebase_messaging_service.dart:180-183`; `lib/application/startup_bootstrap.dart:36-58`; `lib/main.dart:58-62` | 2026-12-23 | Yes | DF-025-F004 |
| DF-025-E028 | Bundled asset (viewed) | Flutter | `assets/images/onboarding/onboarding_3.png` and its 2.0x and 3.0x variants | 2026-12-23 | Yes | DS-204, UI-170, DF-025-R02 |
| DF-025-E029 | Recorded CMS search | CMS | `review_matrix.csv`, row DF-025, layer `cms` | 2026-12-23 | Yes | Section 6 (E) |
| DF-025-E030 | Source citation | Flutter | `assets/translations/en.json:1838-1846` and the same keys in `ar.json` | 2026-12-23 | Yes | DS-203, DS-204 |
| DF-025-E031 | Source citation | Flutter | `lib/presentation/screens/login_screen/login_screen.dart:308-312`; `lib/presentation/screens/login_screen/widgets/login_and_rest_now.dart:167` | 2026-12-23 | Yes | Q-018 |

Session 1 evidence (RTB-E008 to RTB-E024) and the session 2 records (RTB-E026, RTB-E027) are registered in [RUNTIME.md](../RUNTIME.md) and cited here as corroboration.

## 11. Questions and conflicts

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-018 | DS-202 (first-run entry, *Skip* on UI-168), DS-205 (destination after *Done*) | DS-202 and DS-205 stay *Notes only* until it is decided. The build sends both exits to phone sign-in. | [Q-018](../QUESTIONS_AND_CONFLICTS.md#q-018) | Drafted |

## 12. Findings

### DF-025-F001 · The first-run language choice can be bypassed

| Field | Value |
|---|---|
| Category | Incorrect Implementation |
| Affected flow, steps, screens and rules | DF-025 · DS-202 · UI-168 |
| Affected actor | Customer on first launch |
| Preconditions | Fresh install; no language chosen yet |
| Reproduction steps | 1. Clear the app's data and start it. 2. When the *Change Language* sheet opens, press system Back. 3. Tap *Skip*. Result: sign-in opens in the device language and no language is recorded. Steps 1 and 2 were observed in build 19; step 3 is source-derived. |
| Expected behaviour | Implemented (declared in the code): the first-run sheet cannot be dismissed until a language is chosen (`isDismissible: false`, *deliberately non-dismissible*). No design or business statement covers the first-run language choice. A mandatory language choice is therefore the implementation's declared intent, not an approved requirement; whether the first run must include one is part of the first-run entry decision under Q-018. The finding rests on the inconsistency within the build: *Get Started* enforces the choice, while system Back and *Skip* bypass it. |
| Observed behaviour | Observed: system Back closes the sheet (DF-025-E003). *Get Started* asks again (DF-025-E004). |
| Source-derived behaviour | Implemented: `isDismissible` blocks only scrim taps and dragging, and nothing intercepts Back. *Skip* does not check the choice. Sign-in and registration have no language control; the others are in Account and Settings, after sign-in. A full-screen first-run language screen exists but is not routed (DF-025-E022, DF-025-E023). |
| Evidence IDs | DF-025-E002, DF-025-E003, DF-025-E004, DF-025-E022, DF-025-E023 |
| Evidence status | Verified |
| Implementation assessment | Confirmed Mismatch |
| Root cause | The bottom sheet's back-button behaviour was not guarded, and *Skip* was not given the same language check as *Get Started*. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | Medium |
| Implementation effort (estimate) | Small |
| Customer impact | A customer whose phone language differs from their preferred language (for example an Arabic speaker with an English phone) goes through sign-in and registration in that language, with no way to change it until signed in. |
| Business impact | Minor: friction at registration for part of the audience. |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Guard system Back on the first-run sheet, or route the existing full-screen first-run language screen before the introduction. Apply the language check to *Skip* as well. |
| Alternatives | Add a language control to the sign-in screen, so that the first-run choice is no longer critical. |
| Acceptance criteria | Proposed, subject to the Q-018 decision: on a fresh install the customer cannot reach the slides or sign-in without choosing a language, or can change the language on the sign-in screen. As a minimum, system Back and *Skip* follow the same rule as *Get Started*. |
| Retest requirements | Fresh install: Back on the sheet, *Skip*, and *Get Started*; in English and Arabic device languages. |
| Shared reference | None |
| Status | Draft |

### DF-025-F002 · The slides have no Next or Previous controls

| Field | Value |
|---|---|
| Category | Partial Implementation |
| Affected flow, steps, screens and rules | DF-025 · DS-203, DS-204 · UI-191, UI-167 |
| Affected actor | Customer on first launch |
| Preconditions | The carousel is open |
| Reproduction steps | 1. Fresh install, choose a language, tap *Get Started*. 2. Look for a control to move to the next slide. Result: none on slides 1 and 2; only swiping moves between slides. System Back returns to the introduction. |
| Expected behaviour | Designed: DS-203 *Move between introductory slides — Next or Previous*; DS-204 *Read shopping introduction — Next*; the ticket's scope says the slides are navigated *with their pictured controls*. |
| Observed behaviour | Observed in sessions 1 and 2, in English and Arabic: no *Next*, *Previous* or *Skip* control on slides 1 and 2; swiping works both ways (DF-025-E005, DF-025-E006, DF-025-E008, DF-025-E009, DF-025-E016, DF-025-E017). |
| Source-derived behaviour | Implemented: the navigation widget returns an empty box except on the last page, and the page dots have no tap handler (DF-025-E024). |
| Evidence IDs | DF-025-E005, DF-025-E006, DF-025-E008, DF-025-E009, DF-025-E016, DF-025-E017, DF-025-E024 |
| Evidence status | Verified |
| Implementation assessment | Partial Match |
| Root cause | Implementation choice: swipe-only navigation. Whether the Figma nodes picture these controls is unverified (D06), but the step text names them. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | High |
| Implementation effort (estimate) | Small |
| Customer impact | A customer who does not think of swiping sees no way forward and may leave with Back. To skip the slides, the customer must go back to the introduction. Screen-reader users depend on scroll gestures (unverified). |
| Business impact | Possible drop-off during first-run onboarding; not measured. |
| Operational impact | None |
| Recommendation type | Implement |
| Recommended correction | Add a *Next* button on slides 1 and 2 and keep *Done* on slide 3, as the step text requires. Add *Previous* on slides 2 and 3, or have the design owner confirm that the backward swipe replaces it (system Back returns to the introduction, not to the previous slide). *Skip* on each slide is a usability proposal beyond the design. |
| Alternatives | Make the page dots tappable and add a visible swipe hint. This is weaker for accessibility. |
| Acceptance criteria | Slides 1 and 2 offer a visible *Next* control and slide 3 offers *Done*; *Previous* is present on slides 2 and 3 unless the design owner waives it; TalkBack can move between slides. Proposed, beyond the design: a way to leave from every slide. |
| Retest requirements | English and Arabic; TalkBack on; 130 % font size. |
| Shared reference | None |
| Status | Draft |

### DF-025-F003 · Status-bar icons are white on the light introduction and slides

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-025 · DS-202 to DS-205 · UI-168, UI-191, UI-167, UI-170 |
| Affected actor | Customer on first launch |
| Preconditions | Arriving from the splash screen |
| Reproduction steps | Fresh install; look at the clock and battery icons on the introduction and on any slide. |
| Expected behaviour | Implemented elsewhere in the app: light screens set dark status-bar icons, as sign-in does (DF-025-E026). No design statement is available (Figma unavailable). |
| Observed behaviour | Observed in sessions 1 and 2: white status-bar icons on the light background are barely visible (DF-025-E003, DF-025-E007; RT-08). |
| Source-derived behaviour | Implemented: the splash sets light icons for its dark background; the introduction and carousel set no style, so the splash style remains (DF-025-E026). |
| Evidence IDs | DF-025-E003, DF-025-E007, DF-025-E026, RTB-E010 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | No status-bar style is set on the two onboarding screens. Implementation assessment *Not Applicable*: no design statement exists to compare with; the expectation comes from the sign-in screen and platform legibility practice, so the finding is a usability recommendation. |
| Severity (proposed) | Low |
| Business priority (proposed) | P4 |
| Evidence confidence | High |
| Implementation effort (estimate) | Small |
| Customer impact | The time and battery level are hard to read during onboarding. |
| Business impact | Cosmetic; slightly less polished first impression |
| Operational impact | None |
| Recommendation type | Correct |
| Recommended correction | Wrap both onboarding screens in the same dark-icon status-bar style that sign-in uses. |
| Alternatives | Set a default dark-icon style in the app theme and override it only on dark screens such as the splash. |
| Acceptance criteria | Status-bar icons are dark on the introduction and every slide, in both languages. |
| Retest requirements | Fresh install, introduction and three slides. |
| Shared reference | None |
| Status | Draft |

### DF-025-F004 · Notification permission is requested before any context

| Field | Value |
|---|---|
| Category | UX Friction |
| Affected flow, steps, screens and rules | DF-025 · before DS-202 (system dialog over the splash) |
| Affected actor | Customer on first and second launch |
| Preconditions | Android 13 or later; fresh install |
| Reproduction steps | Clear the app's data and start it: the system dialog appears over the splash. Deny, and start again: it appears a second time; after the second denial Android stops asking. |
| Expected behaviour | Proposed (Android platform guidance): ask for notification permission when the user can see why it is needed. No handoff rule or business decision covers the permission. |
| Observed behaviour | Observed in sessions 1 and 2: the dialog appears over the splash on the first launch and again on the second (DF-025-E001, DF-025-E011; RT-03, RT-04). |
| Source-derived behaviour | Implemented: the background start-up task initializes messaging, which requests the Android notification permission, right after the first frame (DF-025-E027). |
| Evidence IDs | DF-025-E001, DF-025-E011, DF-025-E027, RTB-E005, RTB-E024 |
| Evidence status | Verified |
| Implementation assessment | Not Applicable |
| Root cause | The permission request is part of messaging start-up rather than of a user action. Implementation assessment *Not Applicable*: no designed or intended behaviour exists to compare with; the finding is UX friction. |
| Severity (proposed) | Low |
| Business priority (proposed) | P3 |
| Evidence confidence | High |
| Implementation effort (estimate) | Small |
| Customer impact | Customers are asked before they know what the app does. Two denials block the prompt for good, and enabling notifications then requires the system settings. |
| Business impact | Fewer customers may receive push notifications. Which order, locker and gift events are sent by push rather than SMS is verified in the locker and order flows. |
| Operational impact | Possibly more support contacts about missed notices; not measured. |
| Recommendation type | Requires Product Decision |
| Recommended correction | Initialize messaging at start-up without requesting the permission. Request it after sign-in, or at the first order, reservation or gift, with a short explanation first. |
| Alternatives | Keep the start-up request but precede it with an in-app explanation screen. |
| Acceptance criteria | On a fresh install no permission dialog appears before the app has explained why notifications are needed. |
| Retest requirements | Fresh install on Android 13 or later: the first launch shows no dialog; the dialog follows the chosen trigger. |
| Shared reference | None |
| Status | Draft |

The start-up exception observed during this flow's first launch is a shared finding: [SYS-F005](../SHARED_FINDINGS.md#sys-f005--start-up-sign-out-runs-before-firebase-is-initialized).

## 13. Recommendations

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-025-R01 | F. Improvement | Implement | Make the first run explicit: a language choice that cannot be skipped, *Next* and *Skip* on every slide, and the notification request moved to a moment of need | Corrects DF-025-F001, DF-025-F002 and DF-025-F004 together (DF-025-E001, DF-025-E003, DF-025-E024) | Yes: the permission moment and the destination (Q-018) |
| DF-025-R02 | A. Business | Requires Product Decision | Confirm the right to show ZARA, H&M, SEPHORA and the swoosh-style mark in the shopping slide; if no right is recorded, replace them with generic or partner-store tiles | The bundled image and build 19 both show the marks (DF-025-E007, DF-025-E028); the legal position is unknown to this review | Yes |

### DF-025-R01 · As-Is / To-Be

| Field | Value |
|---|---|
| Current behaviour (As-Is) | Observed: a permission dialog over the splash, a language sheet that Back can close, an introduction with *Skip* and *Get Started*, three slides that move only by swiping, and *Done* to sign-in. |
| Intended behaviour | Designed: the slides are navigated with *Next* and *Previous*. Declared in the code: the language choice cannot be skipped. No business statement covers the language choice or the permission moment. |
| Identified problem | The first run lets a customer skip the language choice, hides the way forward between slides, and asks for a permission before any context. |
| Supporting evidence (IDs) | DF-025-E001, DF-025-E003, DF-025-E004, DF-025-E005, DF-025-E009, DF-025-E011, DF-025-E022, DF-025-E024, DF-025-E027 |
| Root cause | See DF-025-F001, DF-025-F002 and DF-025-F004 |
| User impact | Less effort and fewer dead ends on first launch, especially for customers who do not swipe and for those whose phone language differs from their own. |
| Business impact | Hypothesis: more first-run customers reach sign-in and keep notifications enabled. Not measured. |
| Operational impact | None |
| Recommended future behaviour (To-Be, Proposed) | Proposed: a full-screen language choice on first launch, using the existing unrouted screen; the introduction; slides with *Next*, and *Skip* on each; *Done* to the destination decided under Q-018; the notification request with an explanation at the first order, reservation or gift. |
| Alternatives, with advantages and disadvantages | (a) Guard the existing sheet: smallest change, but the sheet still sits over the introduction. (b) Full-screen language step: clearer and already written, but adds one screen. (c) Language control on sign-in: lowers the stakes of the first choice; one more control on that screen. |
| Dependencies and implementation considerations | Q-018 for the destination. The permission trigger depends on which events are sent by push (locker and order flows). Copy for the explanation needs translation. |
| Expected improvement (hypothesis and proposed measurement) | Hypothesis: a lower drop-off between first launch and sign-in, and a higher share of customers with notifications enabled. Measure both with privacy-safe analytics events before and after the change. |
| Acceptance and retest criteria | As in the acceptance criteria of DF-025-F001, DF-025-F002 and DF-025-F004 |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product: permission moment and Q-018) |

```mermaid
flowchart LR
  subgraph AsIs["As-Is (Observed)"]
    a1["Cold start"] --> a2["Notification dialog over splash"] --> a3["Introduction + language sheet (Back closes it)"]
    a3 -- "Get Started" --> a4["Slides 1-3, swipe only"] -- Done --> a5["Sign-in"]
    a3 -- Skip --> a5
  end
  subgraph ToBe["To-Be (Proposed)"]
    b1["Cold start"] --> b2["Language choice, required"] --> b3["Introduction"]
    b3 -- "Get Started" --> b4["Slides 1-3 with Next and Skip"] -- Done --> b5["Destination per Q-018"]
    b3 -- Skip --> b5
    b5 -.-> b6["Notification request with explanation at first order, reservation or gift"]
  end
```

## 14. Proposed decisions

Every explorer item of the flow, once; values equal those in sections 3 to 5. *Draft explorer note* is the text proposed for the explorer. Design decisions show the decision submitted to the explorer after the Phase 7 revalidation (2026-12-26); the *Draft explorer note* column keeps the Phase 3 to 6 draft text. The submitted notes are in [SUBMISSION.json](SUBMISSION.json), and the decisions changed at revalidation are listed under *Flow Explorer Submission*.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-025 (whole flow) | Notes only | Partial Match | Verified | DF-025-E003, DF-025-E005, DF-025-E007, DF-025-E010, DF-025-E024 | The flow is built and works offline in English and Arabic. The slides move by swiping only (no Next or Previous). Skip and Done both lead to phone sign-in. The design verdict waits for Q-018. |
| `DF-025/DS-202` | Notes only | Verified Match | Verified | DF-025-E003, DF-025-E005, DF-025-E013, DF-025-E022 | *Get Started* opens the locker-access slide as designed. First-run entry is open under Q-018. The language sheet can be closed with Back (DF-025-F001). |
| `DF-025/DS-202/UI-168` | Approve | Verified Match | Verified | DF-025-E003, DF-025-E012, DF-025-E015, DF-025-E020, DF-025-E022 | The introduction content fits its role in both languages and at 130 % font size. Status-bar icons need dark styling. |
| `DF-025/DS-202/UI-191` | Approve | Verified Match | Verified | DF-025-E005, DF-025-E016, DF-025-E022 | Reached from *Get Started* as designed. |
| `DF-025/DS-203` | Approve | Partial Match | Verified | DF-025-E005, DF-025-E006, DF-025-E008, DF-025-E009, DF-025-E024 | Slides move by swiping only; *Next* and *Previous* are not implemented. |
| `DF-025/DS-203/UI-191` | Approve | Partial Match | Verified | DF-025-E005, DF-025-E016, DF-025-E024 | The slide has no *Next* or *Previous* control. |
| `DF-025/DS-203/UI-167` | Approve | Partial Match | Verified | DF-025-E006, DF-025-E008, DF-025-E017, DF-025-E024 | The slide has no *Next* or *Previous* control. |
| `DF-025/DS-204` | Approve | Partial Match | Verified | DF-025-E006, DF-025-E007, DF-025-E018, DF-025-E024 | The shopping slide is reached by swiping; there is no *Next* control. |
| `DF-025/DS-204/UI-167` | Approve | Partial Match | Verified | DF-025-E006, DF-025-E017, DF-025-E024 | There is no *Next* control to the shopping slide. |
| `DF-025/DS-204/UI-170` | Approve | Verified Match | Verified | DF-025-E007, DF-025-E018, DF-025-E021, DF-025-E028 | The content is built as described. The illustration shows third-party store marks; their use needs confirmation before approval. |
| `DF-025/DS-205` | Notes only | Verified Match | Verified | DF-025-E007, DF-025-E010, DF-025-E014, DF-025-E025 | *Done* ends onboarding and opens phone sign-in; completion persists. The destination is open under Q-018. |
| `DF-025/DS-205/UI-170` | Approve | Verified Match | Verified | DF-025-E007, DF-025-E018, DF-025-E024 | *Done* is present. The store marks need confirmation. |

## 15. Remaining limitations

- Figma is unavailable (D06). The pictured controls and the visual design of the four nodes are known only from the handoff text, and no visual equivalence is claimed.
- The source declares build 16 and the runtime is build 19. Every source-derived statement here agrees with the build 19 observations, but code equivalence is not proven (D07).
- TalkBack was not exercised. The accessibility tree was read from UI hierarchy dumps only.
- One device profile was used (1080 × 2400, 420 dpi, Android 16). Small screens, tablets and Android versions before 13 (no runtime notification permission) were not tested.
- NS-7 (app killed while the completion flag is written) is source-derived and was not reproduced.
- The Arabic copy was not reviewed by a native editor.
- Whether the third-party marks are licensed is outside the evidence available to this review (DF-025-R02).

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Submitted in the local explorer under the Mahmoud Hamam profile, 2026-12-26, on Mahmoud's Phase 7 authorization |
| Export file | [SUBMISSION.json](SUBMISSION.json) |
| Export check (exported count equals approved items) | 12 of 12 flow items and 1 linked answers exported; native import validation passed |

## Flow Explorer Submission

Engineering review decisions recorded in the original explorer under the Mahmoud Hamam profile and exported with its native Export reviews function (Export scope: this flow; Include: My reviews). This is an engineering submission: it is not a management approval, a product decision or a release certification.

| Field | Value |
|---|---|
| Flow ID | DF-025 |
| Reviewer | Mahmoud Hamam |
| Submission date | 2026-12-26 (export 2026-12-26T16:34:00.772Z) |
| Native submission status | Submitted in the explorer and exported natively; 13 records in the flow export |
| Expected scoped decision items | 12 |
| Submitted scoped decision items | 12 |
| Approved count | 9 |
| Rejected count | 0 |
| Notes-only count | 3 |
| Linked questions answered | 1 (Q-018) |
| Linked conflicts answered | 0 |
| Missing review items | 0 |
| Pending management decisions | Q-018 (answered with engineering recommendations; each decision remains with its owner) |
| Runtime limitations | Runtime observed: fully observed offline in build 19 |
| Native import validation status | Passed. Imported into a clean browser profile with the native importer; all records identical after reload; native re-export semantically equal |
| Submission file | [SUBMISSION.json](SUBMISSION.json) (SHA-256 `5d74b58ff453de56021c57e4db1aa619de565684eaec4d268143d00dc86d9c73`) |

### Submission summary

- **Overall engineering assessment.** The introduction, the three slides and the move to sign-in are built and were observed offline in build 19 in English and Arabic, including at 130 percent font size. The content of each slide is clear and implementable. The verdict on the flow waits for the first-run entry and exit decision under Q-018.
- **Main strengths.** Locker, gift and shopping slides are complete in both languages, with page indicators, swipe navigation in both directions and a final Done. Completion persists, so the introduction does not reappear after Done.
- **Main concerns.** The slides have no Next or Previous controls, although the step text names them (DF-025-F002, Low). The first-run language sheet can be bypassed with system Back or Skip while Get Started enforces it, an internal inconsistency in the build (DF-025-F001, Low). Whether a mandatory language choice is required at all is not an approved requirement; it belongs to the Q-018 decision.
- **Remaining implementation risks.** White status-bar icons on the light introduction and slides reduce legibility (DF-025-F003, usability recommendation). The notification permission is requested at start-up before any context (DF-025-F004, usability recommendation pending the product choice of permission moment). The shopping illustration shows third-party retailer marks whose right of use should be confirmed before release.
- **Remaining business decisions.** Q-018 decides the first-run entry, the destination after Skip on the introduction (DS-202) and the destination after Done (DS-205). The build sends both to phone sign-in, and guest entry is not offered.
- **Recommended improvements.** Decide Q-018. Add Next on slides 1 and 2, and Previous unless the design owner confirms that the swipe replaces it. Apply one language rule to Back, Skip and Get Started. Confirm or replace the retailer marks before release.
- **Outstanding evidence limitations.** Runtime observed: fully observed offline in build 19. Figma was unavailable, and build 19 equivalence with the build 16 source is not established.

### Decisions changed at revalidation

The Phase 7 revalidation (2026-12-26) changed 2 draft design decisions. Sections 3 to 5 and 14 show the submitted decision; the draft is kept here for the record.

| Item | Draft decision | Submitted decision | Reason |
|---|---|---|---|
| `DF-025/DS-204/UI-170` | Notes only | Approve | The draft held the screen for a confirmation of third-party marks in the illustration. That is an asset and legal clearance on the build, not an ambiguity in the designed screen and not an open Q or CF that changes it. The screen role and content are clear, so it is approved with the clearance recorded as an implementation gap. |
| `DF-025/DS-205/UI-170` | Notes only | Approve | Done, the control the step requires, is present and clear. The open Q-018 destination is assessed on DS-205, and the brand-mark clearance is an asset check on the build, so neither governs the screen design. |
