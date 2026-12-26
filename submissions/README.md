# Flow Explorer Review Submissions: Mahmoud Hamam

## Purpose

This folder holds the official engineering review submissions recorded by Mahmoud Hamam in the original 3lababee Flow Explorer, as native explorer exports, with the records that describe and verify them. Anyone with the original `FLOW_EXPLORER.html` can import the files and see every decision and answer under Mahmoud Hamam's name.

The submissions are engineering review decisions. They are not management approvals, product decisions, commercial decisions or release certifications. Every final commercial and product decision belongs to the authorized company decision-maker; an answer to a question or conflict is an engineering recommendation until that decision-maker decides it.

## Submission identity

| Field | Value |
|---|---|
| Reviewer | Mahmoud Hamam (explorer profile *Mahmoud Hamam*) |
| Submission date | 2026-12-26 |
| Explorer | Original handoff `FLOW_EXPLORER.html`, unmodified (SHA-256 `db3cda4fab848c9cc16f8b890f8aaca1dbe1bd85b0c0adfbc2a28fdf12fa81f7`) |
| Export format | `3lababee-flow-reviews`, version 1, produced by the explorer's own **Export reviews** function |
| Consolidated export | [Mahmoud-Hamam-Final-Reviews.json](Mahmoud-Hamam-Final-Reviews.json): Export scope *Whole system*, Include *My reviews*; exported 2026-12-26T16:34:09.055Z |
| Per-flow exports | 29 files, one per flow, at `reviews/DF-xxx/SUBMISSION.json`: Export scope *the flow*, Include *My reviews* |
| Recommended import | **[Mahmoud-Hamam-Final-Reviews.json](Mahmoud-Hamam-Final-Reviews.json)**: one file with all 1,311 records |
| Authorization | Mahmoud Hamam's Phase 7 authorization (2026-12-26): revalidation, local native submission, native export, import validation and publication |

## Scope and reviewed areas

- **29 business flows** (DF-001 to DF-022, DF-024 to DF-029 and DF-031): each whole flow, its steps, the screens at each step, the flow screens not used at a step, and its rules.
- **Vendor banking**: the 11 bank-board rules that belong to no flow (DR-052, DR-146 to DR-149, DR-209 to DR-214). DR-150 is reviewed inside DF-004 and DF-005.
- **All 31 product questions (Q-001 to Q-031) and 25 design conflicts (CF-001 to CF-025)**, each answered once with an engineering recommendation, its decision owner and its status.
- **Not submitted**: the prototype groups DF-023 and DF-030 (supporting references only) and the 268 standalone screen-library entries; every screen is reviewed in its flow context instead, at the step that uses it or as a flow screen.

## Inventory and decision distribution

All 1,244 flow-bound items of the 29 flows have a decision (29 whole flows, 257 steps, 563 screens at a step, 92 flow screens and 303 rules), as do the 11 rule-library rules, and all 56 questions and conflicts are answered. No item is missing.

| Item type | Records | Approve | Reject | Notes only | Answers |
|---|---|---|---|---|---|
| Whole flows | 29 | 0 | 0 | 29 | — |
| Steps | 257 | 135 | 0 | 122 | — |
| Screens at a step | 563 | 276 | 4 | 283 | — |
| Flow screens not used at a step | 92 | 7 | 0 | 85 | — |
| Rules in a flow | 303 | 98 | 5 | 200 | — |
| Rule-library rules (Vendor banking) | 11 | 3 | 0 | 8 | — |
| Answers to Q and CF | 56 | — | — | — | 56 answered |
| **Total** | **1,311** | **519** | **9** | **727** | **56** |

Decisions follow the handoff's definitions. *Approve*: the design is clear enough to implement; implementation gaps are stated separately in the note and do not change the design decision. *Reject*: the item itself has a material, demonstrable problem that must change. *Notes only*: a verdict is not yet possible because a product decision is unresolved, the evidence is insufficient, the design is ambiguous or a dependency blocks it. No decision was derived from a finding's severity, and none was set by default.

Each note states its evidence basis in a closing sentence, using the terms *Runtime observed*, *Source verified*, *Partially observed*, *Runtime pending* and *Business decision pending*. Evidence confidence is never a severity.

## Files

| Flow | Name | Records | Flow items | Approve | Reject | Notes only | Q answered | CF answered | File | SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| [DF-001](../reviews/DF-001/REVIEW.md#flow-explorer-submission) | Breakfast subscription request | 92 | 83 | 39 | 0 | 44 | 5 | 4 | [SUBMISSION.json](../reviews/DF-001/SUBMISSION.json) | `fbb4842b7d2d45e5` |
| [DF-002](../reviews/DF-002/REVIEW.md#flow-explorer-submission) | Dry-clean subscription request | 85 | 79 | 26 | 0 | 53 | 3 | 3 | [SUBMISSION.json](../reviews/DF-002/SUBMISSION.json) | `764daec23fc1ceef` |
| [DF-003](../reviews/DF-003/REVIEW.md#flow-explorer-submission) | Manage subscriptions and requests | 46 | 41 | 26 | 0 | 15 | 2 | 3 | [SUBMISSION.json](../reviews/DF-003/SUBMISSION.json) | `7b5c305354aa0a37` |
| [DF-004](../reviews/DF-004/REVIEW.md#flow-explorer-submission) | Offer a breakfast service | 51 | 45 | 23 | 2 | 20 | 3 | 3 | [SUBMISSION.json](../reviews/DF-004/SUBMISSION.json) | `1b63c46288d84909` |
| [DF-005](../reviews/DF-005/REVIEW.md#flow-explorer-submission) | Offer a dry-clean service | 46 | 41 | 20 | 2 | 19 | 2 | 3 | [SUBMISSION.json](../reviews/DF-005/SUBMISSION.json) | `f0b2d177b2edcd87` |
| [DF-006](../reviews/DF-006/REVIEW.md#flow-explorer-submission) | Manage service requests and subscriptions | 52 | 46 | 31 | 0 | 15 | 3 | 3 | [SUBMISSION.json](../reviews/DF-006/SUBMISSION.json) | `3b02a8504619cbfd` |
| [DF-007](../reviews/DF-007/REVIEW.md#flow-explorer-submission) | Check out to a locker | 97 | 93 | 29 | 0 | 64 | 2 | 2 | [SUBMISSION.json](../reviews/DF-007/SUBMISSION.json) | `d8981e5e44755507` |
| [DF-008](../reviews/DF-008/REVIEW.md#flow-explorer-submission) | Check out to an address | 88 | 83 | 17 | 2 | 64 | 2 | 3 | [SUBMISSION.json](../reviews/DF-008/SUBMISSION.json) | `cfa1c81f34ac502e` |
| [DF-009](../reviews/DF-009/REVIEW.md#flow-explorer-submission) | Process a shop order | 110 | 102 | 47 | 1 | 54 | 4 | 4 | [SUBMISSION.json](../reviews/DF-009/SUBMISSION.json) | `bd8a4f3c46d3e75d` |
| [DF-010](../reviews/DF-010/REVIEW.md#flow-explorer-submission) | Manage the delivery team | 43 | 37 | 14 | 0 | 23 | 3 | 3 | [SUBMISSION.json](../reviews/DF-010/SUBMISSION.json) | `1d93253e42ea844a` |
| [DF-011](../reviews/DF-011/REVIEW.md#flow-explorer-submission) | Join by vendor invitation | 42 | 39 | 14 | 0 | 25 | 2 | 1 | [SUBMISSION.json](../reviews/DF-011/SUBMISSION.json) | `9289d1199deb8ed0` |
| [DF-012](../reviews/DF-012/REVIEW.md#flow-explorer-submission) | Pick up and deliver an order | 77 | 73 | 23 | 1 | 49 | 2 | 2 | [SUBMISSION.json](../reviews/DF-012/SUBMISSION.json) | `d5fa232314a62189` |
| [DF-013](../reviews/DF-013/REVIEW.md#flow-explorer-submission) | Review history, earnings and profile | 23 | 22 | 12 | 0 | 10 | 1 | 0 | [SUBMISSION.json](../reviews/DF-013/SUBMISSION.json) | `013be6e05ca98127` |
| [DF-014](../reviews/DF-014/REVIEW.md#flow-explorer-submission) | Receive an external delivery | 96 | 91 | 16 | 0 | 75 | 3 | 2 | [SUBMISSION.json](../reviews/DF-014/SUBMISSION.json) | `5fb9d56ef6038c13` |
| [DF-015](../reviews/DF-015/REVIEW.md#flow-explorer-submission) | Schedule a locker-to-locker dispatch | 66 | 62 | 30 | 0 | 32 | 2 | 2 | [SUBMISSION.json](../reviews/DF-015/SUBMISSION.json) | `b4707c57cd534cdc` |
| [DF-016](../reviews/DF-016/REVIEW.md#flow-explorer-submission) | Move a parcel between lockers | 56 | 52 | 16 | 1 | 35 | 2 | 2 | [SUBMISSION.json](../reviews/DF-016/SUBMISSION.json) | `e258f95f51c9409a` |
| [DF-017](../reviews/DF-017/REVIEW.md#flow-explorer-submission) | Route a dispatch by recipient status | 27 | 24 | 6 | 0 | 18 | 1 | 2 | [SUBMISSION.json](../reviews/DF-017/SUBMISSION.json) | `2d6d29b873dfd447` |
| [DF-018](../reviews/DF-018/REVIEW.md#flow-explorer-submission) | Change an assigned captain | 28 | 26 | 17 | 0 | 9 | 1 | 1 | [SUBMISSION.json](../reviews/DF-018/SUBMISSION.json) | `c9b5d447ee5683bf` |
| [DF-019](../reviews/DF-019/REVIEW.md#flow-explorer-submission) | Handle a pending locker purchase | 9 | 8 | 2 | 0 | 6 | 1 | 0 | [SUBMISSION.json](../reviews/DF-019/SUBMISSION.json) | `382473f70be6a995` |
| [DF-020](../reviews/DF-020/REVIEW.md#flow-explorer-submission) | Send or receive a gift | 58 | 55 | 34 | 0 | 21 | 2 | 1 | [SUBMISSION.json](../reviews/DF-020/SUBMISSION.json) | `71004a9bc03403e1` |
| [DF-021](../reviews/DF-021/REVIEW.md#flow-explorer-submission) | Manage and share locker access | 11 | 8 | 2 | 0 | 6 | 2 | 1 | [SUBMISSION.json](../reviews/DF-021/SUBMISSION.json) | `fcff38d4d1a94db3` |
| [DF-022](../reviews/DF-022/REVIEW.md#flow-explorer-submission) | Contact a vendor about a completed order | 10 | 8 | 2 | 0 | 6 | 1 | 1 | [SUBMISSION.json](../reviews/DF-022/SUBMISSION.json) | `b0888ebda6c11627` |
| [DF-024](../reviews/DF-024/REVIEW.md#flow-explorer-submission) | Sign in or recover an account | 17 | 16 | 13 | 0 | 3 | 1 | 0 | [SUBMISSION.json](../reviews/DF-024/SUBMISSION.json) | `23c933941658f31e` |
| [DF-025](../reviews/DF-025/REVIEW.md#flow-explorer-submission) | Explore the introductory slides | 13 | 12 | 9 | 0 | 3 | 1 | 0 | [SUBMISSION.json](../reviews/DF-025/SUBMISSION.json) | `5d74b58ff453de56` |
| [DF-026](../reviews/DF-026/REVIEW.md#flow-explorer-submission) | Browse a store and add to cart | 23 | 21 | 9 | 0 | 12 | 1 | 1 | [SUBMISSION.json](../reviews/DF-026/SUBMISSION.json) | `58cf0cf944280ad0` |
| [DF-027](../reviews/DF-027/REVIEW.md#flow-explorer-submission) | Buy, schedule and track a locker | 25 | 22 | 9 | 0 | 13 | 2 | 1 | [SUBMISSION.json](../reviews/DF-027/SUBMISSION.json) | `133706e7c8442f41` |
| [DF-028](../reviews/DF-028/REVIEW.md#flow-explorer-submission) | Register a shop and manage its catalogue | 40 | 38 | 22 | 0 | 16 | 2 | 0 | [SUBMISSION.json](../reviews/DF-028/SUBMISSION.json) | `a229ac5111f68a43` |
| [DF-029](../reviews/DF-029/REVIEW.md#flow-explorer-submission) | Apply for AI Reels | 6 | 5 | 4 | 0 | 1 | 1 | 0 | [SUBMISSION.json](../reviews/DF-029/SUBMISSION.json) | `f012ed4fe178a3b9` |
| [DF-031](../reviews/DF-031/REVIEW.md#flow-explorer-submission) | Open account settings or contact support | 13 | 12 | 4 | 0 | 8 | 1 | 0 | [SUBMISSION.json](../reviews/DF-031/SUBMISSION.json) | `7a74df9ef7157d17` |

A flow file also contains the answers to the questions and conflicts linked to that flow, so a shared answer appears in each flow file that links it. It is identical in every file and in the consolidated export (30 shared answers checked). Full checksums are in [CHECKSUMS.sha256](CHECKSUMS.sha256); per-flow figures are in [SUBMISSION_REGISTER.csv](SUBMISSION_REGISTER.csv); each flow review summarizes its submission under *Flow Explorer Submission*.

## How to import

1. Verify the file before importing it: from the repository root, run `sha256sum -c submissions/CHECKSUMS.sha256`; every line must end in `OK`.
2. Open the original `FLOW_EXPLORER.html` from the CEO handoff in a current desktop browser (Google Chrome was used for validation). The file works offline; nothing is sent anywhere.
3. Expand **Team reviews** at the top of the page. Before an import, a new browser shows "Choose a reviewer · 0 saved reviews".
4. Select **Import reviews** and choose `submissions/Mahmoud-Hamam-Final-Reviews.json` (recommended: all 1,311 records in one file) or one flow file, `reviews/DF-xxx/SUBMISSION.json`.
5. Check the status line. In a browser with no earlier copy it reads "Imported 1311 reviews for the whole system. 0 already current or newer. Select a reviewer to read their submissions." Under the explorer's import rule, which keeps the newest record per reviewer and item, importing the same file again adds nothing.
6. Open any flow from the flow directory and select **Compare** on an item. The dialog lists each reviewer's decision and notes; for the whole flow of DF-001 it reads "1 reviewer submitted · 0 approved · 0 rejected · 1 notes only". Until a reviewer profile is chosen, the labels on the page read "Awaiting review", because they show the selected profile's own decisions.
7. To read Mahmoud Hamam's decision on every item in place, choose **Mahmoud Hamam** under **Reviewer profile**. Each item then shows the decision (DF-001 whole flow: "Notes submitted"), and **Submitted reviews** shows (1311). Do not submit or edit reviews under this profile unless you are Mahmoud Hamam; to record your own review, choose your own profile.
8. To share a review set further, use **Export reviews** in the same panel. Never edit an exported file: the explorer validates every record on import and rejects a file that does not match its format.

These steps were run against the original explorer in a clean browser profile, and every quoted message is the one the interface showed.

## Integrity verification

- [CHECKSUMS.sha256](CHECKSUMS.sha256) lists the SHA-256 of the consolidated export and of the 29 flow exports. Run `sha256sum -c submissions/CHECKSUMS.sha256` from the repository root.
- Every published file is the explorer's download, byte for byte. None was edited after export; the workspace validator checks the format, the scope, every record, the agreement between the flow files and the consolidated file, and these checksums.
- [VALIDATION_REPORT.md](VALIDATION_REPORT.md) records the native import validation of all 30 files.

## Outstanding decisions

The answers below are engineering recommendations. Each decision stays open until its owner decides it; none is an approved requirement.

| Item | Linked flows | Decision owner | Status |
|---|---|---|---|
| [CF-001](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-001) | DF-001, DF-002, DF-004, DF-005, DF-006 | The authorized company decision-maker (product and copy) | Open |
| [CF-002](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-002) | DF-003 | The authorized company decision-maker (product) | Open |
| [CF-003](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-003) | DF-001, DF-003, DF-006 | The authorized company decision-maker (cancellation and refund policy) | Open |
| [CF-004](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-004) | DF-001, DF-002, DF-006 | The authorized company decision-maker (product) | Open |
| [CF-005](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-005) | DF-007, DF-008 | The authorized company decision-maker (product) | Open |
| [CF-006](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-006) | DF-009 | The authorized company decision-maker (product) | Open |
| [CF-007](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-007) | DF-009 | The authorized company decision-maker (product) | Open |
| [CF-008](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-008) | DF-012 | The authorized company decision-maker (product) | Open |
| [CF-009](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-009) | DF-015, DF-017 | The authorized company decision-maker (product) | Open |
| [CF-010](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-010) | DF-014, DF-016, DF-021 | The authorized company decision-maker (product and copy) | Open |
| [CF-011](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-011) | DF-009, DF-010 | The authorized company decision-maker (product, with Q-018) | Open |
| [CF-012](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-012) | DF-004, DF-005 | The authorized company decision-maker (product), together with Q-010 | Open |
| [CF-013](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-013) | DF-011 | The authorized company decision-maker (product and SMS cost) | Open |
| [CF-014](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-014) | DF-004, DF-010 | The authorized company decision-maker (market scope) | Open |
| [CF-015](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-015) | DF-014, DF-016 | The authorized company decision-maker (product) | Open |
| [CF-016](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-016) | DF-009, DF-010, DF-018 | The authorized company decision-maker (product) | Open |
| [CF-017](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-017) | DF-003, DF-022 | The authorized company decision-maker (product) | Open |
| [CF-018](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-018) | DF-001, DF-007, DF-008, DF-026 | The authorized company decision-maker (product) | Open |
| [CF-019](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-019) | DF-008, DF-027 | The authorized company decision-maker (commercial and product) | Open |
| [CF-020](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-020) | DF-020 | The authorized company decision-maker (product) | Open |
| [CF-021](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-021) | DF-002, DF-005 | The authorized company decision-maker (product: who selects the return time; copy in both languages) | Open |
| [CF-022](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-022) | None in the explorer | The authorized company decision-maker (product owner) | Open |
| [CF-023](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-023) | DF-012 | The authorized company decision-maker (copy) | Open |
| [CF-024](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-024) | DF-015, DF-017 | The authorized company decision-maker (product) | Open |
| [CF-025](../reviews/QUESTIONS_AND_CONFLICTS.md#cf-025) | Vendor banking | The authorized company decision-maker (product and commercial: verification model, operator capacity, delay for new vendors) | Open |
| [Q-001](../reviews/QUESTIONS_AND_CONFLICTS.md#q-001) | None in the explorer | The authorized company decision-maker (product owner) decides the build, the languages, the journeys and the approved boards | Open |
| [Q-002](../reviews/QUESTIONS_AND_CONFLICTS.md#q-002) | DF-007, DF-008, DF-009, DF-020, DF-027 | The authorized company decision-maker (commercial) decides methods, due times, windows and settlement | Open |
| [Q-003](../reviews/QUESTIONS_AND_CONFLICTS.md#q-003) | DF-001, DF-002, DF-006, DF-009 | The authorized company decision-maker (product and commercial) | Open |
| [Q-004](../reviews/QUESTIONS_AND_CONFLICTS.md#q-004) | DF-012, DF-014, DF-016, DF-021 | The authorized company decision-maker (verification methods, attempt numbers, customer experience) | Open |
| [Q-005](../reviews/QUESTIONS_AND_CONFLICTS.md#q-005) | DF-014, DF-015, DF-016, DF-021 | The authorized company decision-maker (roles and proof) | Open |
| [Q-006](../reviews/QUESTIONS_AND_CONFLICTS.md#q-006) | DF-001, DF-007, DF-008, DF-015, DF-017, DF-020, DF-026 | The authorized company decision-maker (product and commercial: routes, fallback, Fast Delivery) | Open |
| [Q-007](../reviews/QUESTIONS_AND_CONFLICTS.md#q-007) | DF-009, DF-010 | The authorized company decision-maker (product and commercial) | Open |
| [Q-008](../reviews/QUESTIONS_AND_CONFLICTS.md#q-008) | DF-001, DF-003, DF-006, DF-022 | The authorized company decision-maker (commercial and legal) | Open |
| [Q-009](../reviews/QUESTIONS_AND_CONFLICTS.md#q-009) | DF-001, DF-002, DF-003, DF-004, DF-005, DF-006 | The authorized company decision-maker (product and commercial) | Open |
| [Q-010](../reviews/QUESTIONS_AND_CONFLICTS.md#q-010) | DF-002, DF-004, DF-005 | The authorized company decision-maker (product: capacity basis and edit policy) | Open |
| [Q-011](../reviews/QUESTIONS_AND_CONFLICTS.md#q-011) | DF-011, DF-024, DF-028 | The authorized company decision-maker (product: registration disclosure, messages, deactivation; vendor eligibility and review time; captain reviewer, timing and consent) | Open |
| [Q-012](../reviews/QUESTIONS_AND_CONFLICTS.md#q-012) | DF-009, DF-010, DF-018 | The authorized company decision-maker (product and operations) | Open |
| [Q-013](../reviews/QUESTIONS_AND_CONFLICTS.md#q-013) | DF-012 | The authorized company decision-maker (operations policy) | Open |
| [Q-014](../reviews/QUESTIONS_AND_CONFLICTS.md#q-014) | DF-019, DF-027 | The authorized company decision-maker (product and operations ownership) | Open |
| [Q-015](../reviews/QUESTIONS_AND_CONFLICTS.md#q-015) | DF-001 | The authorized company decision-maker (legal and commercial wording, policy ownership), who also names the owner of the platform text and the reviewer of vendor texts | Open |
| [Q-016](../reviews/QUESTIONS_AND_CONFLICTS.md#q-016) | DF-028 | The authorized company decision-maker (catalogue policy: publication, review, rotation imagery, store-wide fee and tax) | Open |
| [Q-017](../reviews/QUESTIONS_AND_CONFLICTS.md#q-017) | Vendor banking | The authorized company decision-maker (product) | Open |
| [Q-018](../reviews/QUESTIONS_AND_CONFLICTS.md#q-018) | DF-013, DF-025, DF-029, DF-031 | The authorized company decision-maker (product; operations for support and role switching; commercial for AI Reels and captain earnings) | Open |
| [Q-019](../reviews/QUESTIONS_AND_CONFLICTS.md#q-019) | None in the explorer | The design owner (screens and copy) and the authorized company decision-maker (payment outcomes) | Open |
| [Q-020](../reviews/QUESTIONS_AND_CONFLICTS.md#q-020) | DF-014 | The authorized company decision-maker (product) | Open |
| [Q-021](../reviews/QUESTIONS_AND_CONFLICTS.md#q-021) | None in the explorer | The design owner (copy) and the authorized company decision-maker (product) | Open |
| [Q-022](../reviews/QUESTIONS_AND_CONFLICTS.md#q-022) | Vendor banking | The authorized company decision-maker (product), with design | Open |
| [Q-023](../reviews/QUESTIONS_AND_CONFLICTS.md#q-023) | DF-004, DF-010 | The authorized company decision-maker (product and copy) | Open |
| [Q-024](../reviews/QUESTIONS_AND_CONFLICTS.md#q-024) | DF-011 | The authorized company decision-maker (copy, link lifetime, review screen) | Open |
| [Q-025](../reviews/QUESTIONS_AND_CONFLICTS.md#q-025) | None in the explorer | This is an engineering position: Mahmoud Hamam approves only the engineering reading as reviewer | Open |
| [Q-026](../reviews/QUESTIONS_AND_CONFLICTS.md#q-026) | None in the explorer | This is an engineering position: Mahmoud Hamam approves only the engineering reading | Open |
| [Q-027](../reviews/QUESTIONS_AND_CONFLICTS.md#q-027) | None in the explorer | This is an engineering position: Mahmoud Hamam approves only the engineering reading | Open |
| [Q-028](../reviews/QUESTIONS_AND_CONFLICTS.md#q-028) | None in the explorer | The authorized company decision-maker (release owner) | Open |
| [Q-029](../reviews/QUESTIONS_AND_CONFLICTS.md#q-029) | None in the explorer | The design owner | Open |
| [Q-030](../reviews/QUESTIONS_AND_CONFLICTS.md#q-030) | None in the explorer | The design owner | Open |
| [Q-031](../reviews/QUESTIONS_AND_CONFLICTS.md#q-031) | None in the explorer | The owner of the handoff | The card claims the question is resolved and the export included |

## Limitations

- **Runtime evidence.** APK build 19 was run offline and signed out. It reached only the introduction and language choice (DF-025, fully observed), sign-in and sign-up with the legal pages (DF-024, partly observed), and three signed-out links (DF-011, DF-016 and DF-026). Every other statement rests on the build 16 source and is marked *Source verified; runtime pending*. Build 19 is not assumed to equal the source.
- **Design evidence.** Figma was unavailable. Node references are kept, and visual equivalence is not claimed.
- **Browser profile.** The submissions were made in a dedicated, network-isolated browser profile on the review workstation, not in Mahmoud Hamam's everyday Chrome profile. They become visible in another browser, including Mahmoud's own, only after the native import described above.
- **Supplied independent review.** The independent review file named in the Phase 7 directive was not present in the workspace. The revalidation used the supervisory observations listed in that directive.
- **Engineering scope.** No security testing, production access, payment, locker operation or credential use took place.
