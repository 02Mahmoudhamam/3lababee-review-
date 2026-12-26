# 3lababee Business-Flow Review Workspace

Engineering review workspace for assessing the 3lababee application ecosystem against the CEO's business-flow handoff.

| | |
|---|---|
| **Review owner** | Mahmoud Hamam |
| **Current phase** | Phases 3 to 6 drafted under D12 (Phase 2 accepted 2026-12-23); Phase 7 completed 2026-12-26 under Mahmoud's authorization: revalidation, native explorer submission, exports and import validation ([Official Flow Explorer Review Submissions](#official-flow-explorer-review-submissions)) |
| **Phase status** | W0 runtime walkthrough done · 29 of 29 flows drafted in the PLAN.md order (sprints S1 to S9) · Vendor banking, 25 shared findings and 56 Q/CF answers drafted · cross-flow analysis and internal reports drafted in [reports/](reports/) · progress and the continuation record are in [reviews/README.md](reviews/README.md) · engineering decisions and answers submitted in the explorer and exported natively (2026-12-26); findings await Mahmoud's approval |
| **Runtime reference** | Android APK `alababee.app` 1.0.0 (versionCode 19), SHA-256 `2e09d6a8…7f81`, approved as the runtime baseline (D07) and installed on the dedicated emulator `3lababee_Review_API36` |
| **Implementation reference** | Source snapshots in `local/source/`: Flutter app (`1.0.0+16`), Kotlin/Spring Boot backend, Next.js CMS; approved as review baselines (D07, D08), equivalence with build 19 not established |
| **Version control** | Git, branch `main`, initialized 2026-12-24 and published to the private GitHub repository `02Mahmoudhamam/3lababee-review-` as authorized by Mahmoud; the completed Phases 3 to 6 drafts, reports and review screenshots followed on 2026-12-26. `local/` and every original stay untracked ([Section 32](#32-git-and-confidentiality-guidelines)) |
| **Last verified** | 2026-12-26 (Phase 7 revalidation, explorer submission, native exports and import validation); source statistics recomputed 2026-12-21 |

> **Reading this document.** Links into `local/` resolve only in a local copy of the workspace, because `local/` is excluded from Git. Statements are labelled *verified* (checked against files or by execution), *inferred* (reasoned from verified facts) or *unverified*. Implementation assessments exist only as drafts in `reviews/` and `reports/`; none is approved.

## Official Flow Explorer Review Submissions

Mahmoud Hamam's engineering review decisions and answers were submitted in the original Flow Explorer on 2026-12-26 and exported with its native **Export reviews** function. The exports are published unmodified. They are engineering decisions, not management approvals or product decisions.

| Measure | Value |
|---|---|
| Flows submitted | 29 of 29, each exported to `reviews/DF-xxx/SUBMISSION.json` (for example [DF-001](reviews/DF-001/SUBMISSION.json)); all 29 files are linked in [submissions/README.md](submissions/README.md#files) |
| Flow-bound items decided | 1,244 of 1,244: 516 Approve, 9 Reject, 719 Notes only |
| Vendor banking rule-library rules | 11 of 11: 3 Approve, 0 Reject, 8 Notes only |
| Questions and conflicts answered | 56 of 56 (31 Q, 25 CF); every decision remains with its owner |
| Consolidated export | [submissions/Mahmoud-Hamam-Final-Reviews.json](submissions/Mahmoud-Hamam-Final-Reviews.json), 1,311 records, SHA-256 `3d2cf4a63e40546505b3ce90f0df0278164b082520fbc50dd0f4c944368a3317` |
| Native import validation | All 30 files passed ([submissions/VALIDATION_REPORT.md](submissions/VALIDATION_REPORT.md)) |
| Register and checksums | [SUBMISSION_REGISTER.csv](submissions/SUBMISSION_REGISTER.csv), [CHECKSUMS.sha256](submissions/CHECKSUMS.sha256) |
| Full description | [submissions/README.md](submissions/README.md) |

**Import guide** (recommended file: `submissions/Mahmoud-Hamam-Final-Reviews.json`):

1. Verify the file before importing it: from the repository root, run `sha256sum -c submissions/CHECKSUMS.sha256`; every line must end in `OK`.
2. Open the original `FLOW_EXPLORER.html` from the CEO handoff in a current desktop browser (Google Chrome was used for validation). The file works offline; nothing is sent anywhere.
3. Expand **Team reviews** at the top of the page. Before an import, a new browser shows "Choose a reviewer · 0 saved reviews".
4. Select **Import reviews** and choose `submissions/Mahmoud-Hamam-Final-Reviews.json` (recommended: all 1,311 records in one file) or one flow file, `reviews/DF-xxx/SUBMISSION.json`.
5. Check the status line. In a browser with no earlier copy it reads "Imported 1311 reviews for the whole system. 0 already current or newer. Select a reviewer to read their submissions." Under the explorer's import rule, which keeps the newest record per reviewer and item, importing the same file again adds nothing.
6. Open any flow from the flow directory and select **Compare** on an item. The dialog lists each reviewer's decision and notes; for the whole flow of DF-001 it reads "1 reviewer submitted · 0 approved · 0 rejected · 1 notes only". Until a reviewer profile is chosen, the labels on the page read "Awaiting review", because they show the selected profile's own decisions.
7. To read Mahmoud Hamam's decision on every item in place, choose **Mahmoud Hamam** under **Reviewer profile**. Each item then shows the decision (DF-001 whole flow: "Notes submitted"), and **Submitted reviews** shows (1311). Do not submit or edit reviews under this profile unless you are Mahmoud Hamam; to record your own review, choose your own profile.
8. To share a review set further, use **Export reviews** in the same panel. Never edit an exported file: the explorer validates every record on import and rejects a file that does not match its format.

## Table of Contents

**Orientation**
1. [Repository Title and Identity](#3lababee-business-flow-review-workspace)
2. [Project Background](#2-project-background)
3. [Review Owner](#3-review-owner)
4. [Purpose and Objectives](#4-purpose-and-objectives)
5. [Scope and Non-Scope](#5-scope-and-non-scope)
6. [Current Review Status](#6-current-review-status)

**Materials and inventory**
7. [Available Reference Materials](#7-available-reference-materials)
8. [Repository Structure](#8-repository-structure)
9. [Verified Repository Inventory](#9-verified-repository-inventory)
10. [Technology Stack](#10-technology-stack)

**System architecture**
11. [System Architecture](#11-system-architecture)
12. [Application Components](#12-application-components)
13. [Integration Boundaries](#13-integration-boundaries)

**Handoff, assignment and flows**
14. [CEO Handoff Methodology](#14-ceo-handoff-methodology)
15. [Flow Explorer Usage](#15-flow-explorer-usage)
16. [Reviewer Profile and Assignment Verification](#16-reviewer-profile-and-assignment-verification)
17. [Mahmoud Hamam's Confirmed Responsibilities](#17-mahmoud-hamams-confirmed-responsibilities)
18. [Complete Business Flow Inventory](#18-complete-business-flow-inventory)
19. [Assigned Flow Breakdown](#19-assigned-flow-breakdown)
20. [Cross-Flow Dependencies](#20-cross-flow-dependencies)
21. [Business Rules and Design Evidence](#21-business-rules-and-design-evidence)

**Baselines and evidence**
22. [APK and Source Code Baselines](#22-apk-and-source-code-baselines)
23. [Known Reference Discrepancies](#23-known-reference-discrepancies)
24. [Evidence and Traceability Requirements](#24-evidence-and-traceability-requirements)

**Review plan**
25. [Proposed Review Methodology](#25-proposed-review-methodology)
26. [Proposed Review Execution Order](#26-proposed-review-execution-order)
27. [Future Testing Requirements](#27-future-testing-requirements)
28. [Review Status Tracking](#28-review-status-tracking)
29. [Findings Classification](#29-findings-classification)
30. [Decision Management](#30-decision-management)

**Operations**
31. [Local Workspace Instructions](#31-local-workspace-instructions)
32. [Git and Confidentiality Guidelines](#32-git-and-confidentiality-guidelines)
33. [Decision Register and Open Items](#33-decision-register-and-open-items)
34. [Recommended Next Steps](#34-recommended-next-steps)

## 2. Project Background

3lababee is a smart-locker commerce platform. Its customers buy from shops and scheduled services (breakfast, dry cleaning) and receive goods in personal smart lockers or at an address. Vendors run shops and service subscriptions, captains (delivery drivers) collect and deliver orders, and lockers also support parcel dispatch, external deliveries, gifts and shared access. The system is made up of a Flutter mobile app (customer, vendor and captain roles in one app), a Kotlin/Spring Boot backend and a Next.js administrative CMS.

The CEO has raised concerns about the product's implementation, business logic, user experience and readiness. In response, a structured **business-flow review package** (the *Team handoff*) was distributed to the engineering team. It contains 29 flow tickets, 365 step records, 268 screen and state records, 214 design rules, 30 open product questions and 25 design conflicts. Reviewers record decisions in an offline Flow Explorer and return JSON exports to a coordinator.

Every rule and flow in the package is marked **approval pending**. The package therefore documents *proposed* behaviour drawn from Figma designs. It is not an approved specification.

## 3. Review Owner

| | |
|---|---|
| Name | Mahmoud Hamam |
| Role in this workspace | Owner and reviewer. Approves draft findings before anything is submitted to the explorer. |
| Explorer identity | `Mahmoud Hamam` is one of 10 hard-coded reviewer profiles in the Flow Explorer |
| Review scope | All 29 reviewable flows, the Vendor banking area and the supporting references DF-023 and DF-030, confirmed 2026-12-23 by direct owner instruction ([SCOPE.md](SCOPE.md), [Section 17](#17-mahmoud-hamams-confirmed-responsibilities)) |
| Decision authority | Mahmoud owns and approves the engineering review, assessment drafts and recommendations. Final commercial policy and product decisions rest with the authorized company decision-maker (D04). Recommendations and proposed Q/CF answers are never promoted to approved requirements automatically. |

## 4. Purpose and Objectives

1. Establish a verified, traceable baseline of everything supplied: the handoff, source snapshots, APK and workbooks.
2. Record Mahmoud Hamam's review scope from explicit sources only. All 29 flows were confirmed on 2026-12-23 ([SCOPE.md](SCOPE.md)).
3. For each confirmed flow, compare **intended**, **designed**, **implemented** and **observed** behaviour, and record discrepancies with evidence.
4. Record design decisions (Pending / Approve / Reject / Notes only) separately from implementation assessments (Unverified / Verified Match / Partial Match / Confirmed Mismatch / Missing / Not Applicable), each with its evidence status ([Section 29](#29-findings-classification)).
5. Propose answers to the open questions (Q) and design conflicts (CF) linked to the confirmed flows.
6. Deliver the approved results to the coordinator through the explorer's JSON export.

## 5. Scope and Non-Scope

| In scope | Out of scope |
|---|---|
| **Phase 0 (complete):** read-only discovery, integrity verification, APK metadata inspection, explorer inspection with Mahmoud's profile, and this README | Any flow assessment or verdict (pending direction) |
| **Phase 1 (accepted 2026-12-23):** review framework: methodology, decision dimensions, template, tracking, workbook link repair, derived-artifact validation and redaction tooling | Recording an assignment without an explicit source |
| **Phase 2 (current):** scope confirmation and explorer verification, technical traceability ([TRACEABILITY.md](TRACEABILITY.md)), dependency analysis and execution plan ([PLAN.md](PLAN.md)), isolated Android runtime baseline | Full flow assessments and the pilot itself (Mahmoud selects the pilot); transactions or state-changing operations against any backend |
| **Later phases:** the flows confirmed in [SCOPE.md](SCOPE.md), traced through design, APK, Flutter, API, Kotlin, persistence, CMS and device boundary | Flows not assigned to Mahmoud (used only as dependency context) |
| Draft findings in `reviews/` using [reviews/TEMPLATE.md](reviews/TEMPLATE.md) | Changing application source, migrations, handoff files, the explorer or the reference manifest; changing AGENTS.md, CLAUDE.md or `.vscode/tasks.json` beyond the Phase 2 authorization |
| Explorer submissions **after** Mahmoud's approval | Submitting, approving, rejecting, importing or exporting reviews without authorization |
| Controlled runtime inspection on the dedicated, network-isolated emulator; later, an approved non-production backend | Production operations, real payments, physical locker actions, production or personal credentials |
| Static source analysis in an extracted copy | Commits, branches, pushes, or publication of data |

## 6. Current Review Status

| Workstream | Status | Evidence |
|---|---|---|
| Workspace inventory and integrity | **Complete** | 4,121 files after Phase 2; `tools/verify.py` → 3,992 references, 0 missing or changed |
| Review framework (Phase 1) | **Accepted 2026-12-23**; severity refined per D02 | Perspectives and phases ([Section 25](#25-proposed-review-methodology)); decision dimensions and severity ([Section 29](#29-findings-classification)); [reviews/TEMPLATE.md](reviews/TEMPLATE.md) |
| Workbook links | **Repaired** | 1,434 link paths rebased; all 2,024 internal links resolve ([Section 9.5](#95-change-record)) |
| Derived-artifact validation | **In place** | `python3 tools/validate_workspace.py`: 13 checks, including the Phase 7 submissions check, none failing; one warning on version numbers in private evidence ([Section 9.3](#93-integrity-verification)). `python3 tools/test_validate_workspace.py`: 71 of 71 seeded defects caught |
| Original archives vs. extracted copies | **Complete** | Handoff identical; 3,969 source files byte-identical to the archive |
| Handoff analysis and count reconciliation | **Complete** | [Section 14](#14-ceo-handoff-methodology) |
| Explorer profile and assignment verification | **Complete:** profile verified in Chrome; tickets still *Unassigned* | [Section 16](#16-reviewer-profile-and-assignment-verification); SCP-E001–E005 |
| Mahmoud's review scope | **Confirmed: 29 of 29 flows** plus Vendor banking and DF-023/DF-030 (2026-12-23) | [SCOPE.md](SCOPE.md) |
| Technical traceability | **Complete (architecture level, source build 16)** | [TRACEABILITY.md](TRACEABILITY.md), [review_matrix.csv](review_matrix.csv) |
| Dependency analysis and execution plan | **Executed under D12:** DF-025 pilot, then all 29 flows in the primary order (sprints S1 to S9) | [PLAN.md](PLAN.md) |
| Architecture discovery | **Complete (structural)** | [Sections 10–13](#10-technology-stack) |
| APK baseline | **Installed and launched** on the isolated emulator; static metadata from Phase 0 | [Section 22](#22-apk-and-source-code-baselines), [Section 27.5](#275-android-emulator-baseline) |
| Runtime testing | **Offline only:** two isolated sessions (Phase 2 and W0) covering first launch, onboarding, sign-in and sign-up entry, and signed-out deep links; no backend, no accounts | [Section 27.5](#275-android-emulator-baseline); [reviews/RUNTIME.md](reviews/RUNTIME.md); RTB-E001–E027 |
| Figma verification | **Unavailable (D06):** recorded as a limitation; node references kept | [Section 33](#33-decision-register-and-open-items) |
| Flow assessments and findings | **Drafts complete:** 29 of 29 flows (sprints S1 to S9) and Vendor banking; 233 findings (208 flow, 25 shared); 31 Q and 25 CF answers drafted; nothing approved | [reviews/README.md](reviews/README.md), [reports/FINDINGS_REGISTER.csv](reports/FINDINGS_REGISTER.csv) |
| Cross-flow analysis and internal reports | **Drafted (Phases 5 and 6):** seven reports and the findings register, awaiting Mahmoud's review; not sent to anyone | [reports/EXECUTIVE_SUMMARY.md](reports/EXECUTIVE_SUMMARY.md), [reports/REVIEW_COVERAGE.md](reports/REVIEW_COVERAGE.md) |
| Explorer submissions (Phase 7) | **Submitted and exported 2026-12-26:** 29 of 29 flows, Vendor banking and 56 answers; native import validation passed for all 30 files | 1,311 records under *Mahmoud Hamam* (516 Approve, 9 Reject, 719 Notes only on the 1,244 flow-bound items); [submissions/](submissions/README.md) |

## 7. Available Reference Materials

| Material | Location | Size | Purpose | Limitations |
|---|---|---:|---|---|
| Team handoff archive (original) | `local/originals/TEAM_HANDOFF(1).zip` | 2.3 MB | Source of `local/handoff/` | 21 entries, CRC-verified |
| Flow Explorer | [local/handoff/FLOW_EXPLORER.html](local/handoff/FLOW_EXPLORER.html) | 7.1 MB | Flows, steps, screens, rules, Q/CF; review recording and export | Browser-local storage; no assignment model |
| Business flows | [local/handoff/BUSINESS_FLOWS.md](local/handoff/BUSINESS_FLOWS.md) | 782 KB | 29 tickets, step evidence, journey overview | Approval pending |
| Business rules | [local/handoff/BUSINESS_RULES.md](local/handoff/BUSINESS_RULES.md) | 485 KB | 214 rules, 30 Q, 25 CF | No Q-029 anchor |
| Screen index | [local/handoff/SCREEN_INDEX.md](local/handoff/SCREEN_INDEX.md) | 477 KB | 268 screens and states with Figma links | Figma requires access |
| Handoff guide and Arabic manual | [local/handoff/README.md](local/handoff/README.md), [TEAM_MANUAL_AR.html](local/handoff/TEAM_MANUAL_AR.html), `manual.css`, 12 images | — | Explorer usage, export and import | Screenshots are training examples |
| Application archive (original) | `local/originals/01-3lababee-APP.zip` | 57.6 MB | Source of `local/source/` | 5,061 entries (3,969 files), CRC-verified |
| Mobile source | `local/source/mobile-codex-release-feedback-20261025/` | 65.2 MB | Flutter implementation reference | Declares `1.0.0+16`; no Git history |
| Backend source | `local/source/3lababee-new/` | 12.2 MB | Kotlin/Spring Boot implementation reference | No Git history |
| CMS source | `local/source/3lababee-cms-portal-only/` | 3.4 MB | Next.js administrative portal; adopted as the CMS review baseline (D08) | Snapshot dated 2026-04-13 (kept as metadata); contains unrelated template files |
| Release APK | `local/originals/alababee-1.0.0-19-release.apk` | 158.7 MB | Approved runtime baseline (D07) | Installed unchanged on the dedicated emulator only (Phase 2); never on a personal device |
| Explorer screenshot | `local/originals/image.webp` | 58 KB | Shows the explorer with Mahmoud's profile selected | Contains a personal bookmarks bar; no assignment data |
| Flow workbooks | [local/workbooks/](local/workbooks) | 29 files | Ticket plus review checklist per flow | Derived; not covered by `references.json`; links repaired in Phase 1; content checked against the explorer by `tools/validate_workspace.py` |
| Root review files | [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md), [SCOPE.md](SCOPE.md), [FLOWS.md](FLOWS.md), [reviews/TEMPLATE.md](reviews/TEMPLATE.md) | — | Reviewer instructions; confirmed scope and review tracker; flow directory and Vendor banking reconciliation; flow review template | AGENTS.md and CLAUDE.md are identical |
| Technical map and plan (Phase 2) | [TRACEABILITY.md](TRACEABILITY.md), [review_matrix.csv](review_matrix.csv), [PLAN.md](PLAN.md) | — | Architecture-level source traceability for every flow; dependency and complexity analysis; milestones, sprints, pilot recommendation and the collaborative workflow | Structural map, not an assessment; every mapping row is checked against the source by `tools/validate_workspace.py` |
| Phase 2 evidence | `local/evidence/scope-verification/` (SCP-E001–E005), `local/evidence/runtime-baseline/` (RTB-E001–E025), `local/evidence/traceability/` (TRC-G1–G6) | — | Explorer verification in Chrome; emulator set-up, isolation, installation and smoke-test evidence; working notes behind the traceability map | Private and sanitized; never tracked |
| Integrity tooling | [tools/verify.py](tools/verify.py), [references.json](references.json), [.vscode/tasks.json](.vscode/tasks.json) | — | SHA-256 verification of 3,992 reference files | See [Section 9.3](#93-integrity-verification) |
| Review tooling (Phase 1) | [tools/validate_workspace.py](tools/validate_workspace.py), [tools/redact.py](tools/redact.py) | — | Derived-artifact validation; redaction of sensitive values in inspection output | Standard-library Python 3; read-only |

## 8. Repository Structure

```text
3lababee-review/
├── README.md                 This document
├── AGENTS.md / CLAUDE.md     Reviewer instructions (identical; updated in Phases 2 and 3)
├── SCOPE.md                  Confirmed review scope (29 of 29), roles, supporting references, review tracker
├── FLOWS.md                  Available flows, supporting references, Vendor banking, dependencies, blocked decisions
├── TRACEABILITY.md           Architecture-level source map per flow (Phase 2; one correction in Phase 3)
├── review_matrix.csv         Row-level mappings with path, symbol, lines and status (Phase 2)
├── PLAN.md                   Dependency analysis, sprints, pilot recommendation, collaborative workflow (Phase 2; workflow updated for D12)
├── references.json           SHA-256 manifest of 3,992 reference files
├── tools/
│   ├── verify.py             Integrity check against references.json (original)
│   ├── validate_workspace.py Derived-artifact validation (Phase 1; review checks rewritten in Phase 3; submissions check in Phase 7)
│   ├── test_validate_workspace.py  Mutation tests for the review and submission checks (Phases 3 and 7)
│   ├── findings_register.py  Builds reports/FINDINGS_REGISTER.csv from the reviews (Phase 6)
│   └── redact.py             Redaction filter for inspection output (Phase 1)
├── reviews/
│   ├── README.md             Flow index, progress and continuation record
│   ├── TEMPLATE.md           Flow review template and shared answer record
│   ├── DF-xxx/REVIEW.md      One review per flow (optional EVIDENCE, FINDINGS, RECOMMENDATIONS, DECISIONS files)
│   ├── DF-xxx/screenshots/   Publication copies of the screenshots the review embeds (DF-011, DF-016, DF-024, DF-025, DF-026)
│   ├── DF-xxx/SUBMISSION.json  The flow's native explorer export, unmodified (Phase 7)
│   ├── QUESTIONS_AND_CONFLICTS.md  One answer record per Q and CF
│   ├── SHARED_FINDINGS.md    Shared findings (SYS-Fnnn) and their evidence
│   ├── VENDOR_BANKING.md     Supplementary Vendor banking review (D10)
│   └── RUNTIME.md            Emulator sessions, evidence naming, reachability per flow
├── reports/                  Internal management reports (Phases 5 and 6, drafts): EXECUTIVE_SUMMARY, PRODUCT_AND_BUSINESS_REVIEW,
│                             TECHNICAL_REVIEW, CROSS_FLOW_ANALYSIS, MANAGEMENT_DECISIONS, IMPROVEMENT_ROADMAP, REVIEW_COVERAGE (.md), FINDINGS_REGISTER.csv
├── submissions/              Mahmoud Hamam's consolidated native explorer export, its README, register, validation report and checksums (Phase 7)
├── .vscode/tasks.json        VS Code tasks: verify references, validate derived workspace, both in sequence
├── .gitignore                Excludes local/, handoff and source copies, packages, archives, logs, keys, secrets and local state
└── local/                    Git-ignored private material
    ├── originals/            The 4 supplied files: 2 ZIP archives, APK, screenshot
    ├── handoff/              Extracted CEO handoff (19 files, identical to its archive)
    ├── source/               Extracted application archive (3,969 files)
    │   ├── mobile-codex-release-feedback-20261025/   Flutter app
    │   ├── 3lababee-new/                             Kotlin / Spring Boot backend
    │   ├── 3lababee-cms-portal-only/                 Next.js CMS
    │   └── README.md                                 Snapshot note from the archive
    ├── workbooks/            DF-xxx.md: one workbook per flow (29), derived; links repaired in Phase 1
    ├── evidence/             Sanitized raw evidence: scope-verification/, runtime-baseline/, traceability/, integrity/, shared/, DF-xxx/ per flow
    ├── exports/              Explorer JSON exports (empty except README)
    └── phase-7/              Phase 7 working area: harness, checkpoints, native exports, validation results and browser profiles (never published)
```

## 9. Verified Repository Inventory

### 9.1 File counts

| Area | Files | Size | Notes |
|---|---:|---:|---|
| Root, `.vscode/`, `reviews/`, `tools/` | 15 | 1.52 MB | `references.json` is 714 KB; Phase 1 added two tools; Phase 2 added TRACEABILITY.md, PLAN.md and review_matrix.csv |
| `local/originals/` | 4 | 218.6 MB | APK 158.7 MB; application ZIP 57.6 MB; handoff ZIP 2.3 MB; screenshot 58 KB |
| `local/handoff/` | 19 | 9.2 MB | 6 documents, 1 stylesheet, 12 manual images |
| `local/workbooks/` | 29 | 0.57 MB | One per reviewable flow; links repaired in Phase 1 |
| `local/source/` | 3,969 | 80.8 MB | 2,143 mobile + 1,536 backend + 289 CMS + 1 README |
| `local/evidence/`, `local/exports/` | 85 | 8.3 MB | Two placeholder READMEs; Phase 2 evidence: 35 scope-verification, 42 runtime-baseline, 6 traceability files |
| **Total** | **4,121** | **323.6 MB** | 1,086 subdirectories (counts as of 2026-12-23, end of Phase 2) |

### 9.2 Source distribution

| Snapshot | Files | Principal languages (files / lines) | Tests | Empty files |
|---|---:|---|---|---:|
| Mobile (Flutter) | 2,143 | Dart 1,692 / 285,259 (lib 1,248 files, 212,185 lines, of which 119 generated `*.g.dart`); assets 326 | 413 `*_test.dart` + 11 integration tests | 2 (Gradle cache) |
| Backend (Kotlin) | 1,536 | Kotlin 1,287 / 213,745; SQL 169 / 6,154 | 350 test files, 2,405 `@Test` | 3 (incl. `V1__baseline.sql`) |
| CMS (Next.js) | 289 | TS 136 + TSX 133 / 64,399 | None | 24 (unrelated medical-claims scaffold) |

### 9.3 Integrity verification

| Check | Method | Result |
|---|---|---|
| Reference manifest | `python3 tools/verify.py` (SHA-256 of each listed file) | **3,992 checked, 0 missing or changed** (run at the end of each phase, most recently on 2026-12-26 after Phase 7) |
| APK fingerprint | Independent `sha256sum` | `2e09d6a83dca5a6f3785f4fce8f06e09a212bcd99de16244dabf8a9554057f81`, which matches the manifest; unchanged after installation on the emulator |
| Archive integrity | `unzip -t` | Both ZIP archives and the APK: no CRC errors |
| Handoff extraction | Re-extracted archive vs. `local/handoff/` (`diff -r`) | Identical |
| Source extraction | Re-extracted archive vs. `local/source/` | All 3,969 files identical. Only empty directories were omitted (`.qa-tmp/`, two Gradle cache folders). |
| Workspace change control | SHA-256 snapshot of all files before and after each phase | Only the authorized files changed ([Section 9.5](#95-change-record)) |
| Derived artifacts | `python3 tools/validate_workspace.py` | **13 checks, 0 failed**: inventory, handoff, workbooks, links, FLOWS.md, SCOPE.md, traceability, plan, template, reviews, submissions and protected pass; confidentiality warns on six lines of private evidence where version numbers (Java, emulator, SwiftShader) and the public test address used for the first isolation check resemble IPv4 addresses. The pattern is not relaxed. |

**Limitations of `tools/verify.py`.** It detects missing or modified listed files only. It does not detect added files. It does not cover the 29 workbooks or the root files. The manifest is self-referential: nothing external anchors its hashes. The independent archive comparison above partly compensates.

**What `tools/validate_workspace.py` adds.** It is a separate, read-only check; it does not replace `verify.py` and never changes the baseline. It reports paths, line numbers, record IDs and categories only, never file content. Exit status 1 means at least one check failed.

| Check | What it verifies |
|---|---|
| inventory | Explorer data is internally consistent: flow, step, screen, rule, Q and CF links point to existing records of the right type; no duplicate IDs |
| handoff | BUSINESS_FLOWS.md flow titles and step headings, BUSINESS_RULES.md anchors and SCREEN_INDEX.md anchors match the explorer. Known gaps Q-029 and Q-031 (RD-06, RD-07) are reported, not failed |
| workbooks | Exactly one workbook per flow; sections complete and in order; content equal to the explorer ticket once handoff link paths are normalized; steps, step evidence, rules and checklists match the flow; each screen in the *Direct Figma evidence* column belongs to its step |
| links | Every relative link and embedded image in the root documents, `reviews/`, `reports/`, `submissions/` and the workbooks reaches an existing file and, for Markdown targets, an existing heading or explicit anchor (GitHub and VS Code slug rules); link text and anchor name the same record ID. Figma links are counted, not fetched |
| FLOWS.md | Every row agrees with the explorer and with SCOPE.md: counts, ticket assignee, review responsibility, supporting references, the 16 dependencies, each flow's blocking question and the seven Vendor banking record sets |
| SCOPE.md | Each confirmed row names a reviewable flow once, with the explorer's title, domain and actor, the review owner, a source and an ISO date; the status line matches the count; supporting references and Vendor banking are listed without a DF number; one tracker row per confirmed flow, with its documented dependencies, blocking decision, defined values and totals |
| traceability | Every [review_matrix.csv](review_matrix.csv) row names a known flow, layer and status; confirmed and probable rows point at an existing file under their root, a valid line range and a symbol present in those lines; API and controller rows begin with `METHOD /path`; every flow has all 14 layers; no duplicates; [TRACEABILITY.md](TRACEABILITY.md) has a section per flow and coverage counts equal to the CSV |
| plan | [PLAN.md](PLAN.md) lists each of the 29 flows exactly once in the primary order, with its explorer title; every documented upstream flow comes first; the sprint table matches the order; the complexity profile counts equal the explorer |
| template | The Summary, the 16 numbered sections and the shared answer record present (18 sections); no concrete record IDs; every decision cell at its neutral value; the values table identical to [Section 29.3](#293-decision-dimensions-and-evidence-requirements) |
| reviews | One `DF-xxx/` folder per confirmed flow (`REVIEW.md`, optional `screenshots/` and `SUBMISSION.json`) and the shared records only; known IDs; valid decision values and evidence pairings; step, screen, rule and question relationships; unique finding and evidence IDs; every cited evidence ID registered; screenshot folders (file names, valid PNG without metadata chunks, embedded by the review, image data equal to the raw capture); the progress index in [reviews/README.md](reviews/README.md) and [reports/FINDINGS_REGISTER.csv](reports/FINDINGS_REGISTER.csv) agree with the reviews |
| submissions | Each flow's `SUBMISSION.json` is a native explorer export (format, version, flow scope, reviewer Mahmoud Hamam; five fields per record; known, unique keys; valid decisions; non-empty notes) holding exactly the flow's decision items and linked answers; its decisions equal section 14 of the review, whose *Flow Explorer Submission* section links it; `submissions/` holds only its five files; the consolidated export covers the whole scope and agrees record for record with every flow export; `CHECKSUMS.sha256` lists and matches all 30 exports; [SUBMISSION_REGISTER.csv](submissions/SUBMISSION_REGISTER.csv) counts, names and hashes agree |
| protected | No file added to `local/originals/`, `local/handoff/` or `local/source/` beyond `references.json`; six control files outside the manifest (including `references.json` itself) match pinned hashes; the three VS Code tasks run the right commands; root and `tools/` layout unchanged |
| confidentiality | No credential, token, key, connection string, e-mail address, phone number or IP address pattern in tracked text files, including the reports, the tools and the 30 submission exports (failure) or in text files under `local/evidence/` and `local/exports/` (warning) |

### 9.4 Coverage levels

| Level | What was covered |
|---|---|
| **Inventoried** | All 4,033 files present at the end of Phase 0 (path, size, type, hash) |
| **Structurally inspected** | Directory structure, configuration and build files of all three snapshots; explorer data model (all 539 cards, 365 steps, 31 review groups); APK contents, manifest and signing block |
| **Reviewed semantically** | Root instruction and index files; handoff README and Arabic manual; explorer review-store and filtering logic; DF-001 workbook in full and the other 28 by parser; selected source files that support statements in Sections 10–13 and 22–23 |
| **Verified by execution** | `tools/verify.py`; explorer in headless Chrome (profile selection, reload, all 29 tickets with every record, Phases 0 and 2); archive CRC tests and re-extraction diffs; APK manifest decoding, signer extraction and asset comparison; build 19 installed and launched offline on the dedicated emulator (Phase 2); Mermaid diagrams rendered offline |
| **Unverified** | Runtime behaviour of build 19 beyond the offline first-launch, onboarding and sign-in entry screens; backend and CMS behaviour; Figma content; source-to-APK code equivalence; build provenance; device and gateway behaviour |

No file has been semantically reviewed end to end for correctness. Architecture statements are structural and cite the files that support them. The Phase 2 traceability map is structural as well: 1,956 rows, each checked for file, lines and symbol, but no behaviour is judged.

### 9.5 Change record

#### Phase 0 (2026-12-21): discovery and planning

| File | Change | Basis |
|---|---|---|
| `README.md` | Rewritten. The previous Arabic quick-start was replaced by this English document. Its verified content (explorer procedure, scope register, evidence boundaries, local-storage warning, Git instructions) is carried forward in Sections 15, 22, 27, 30, 31 and 32. | Authorized for Phase 0 |
| All other 4,032 files | Unchanged | SHA-256 comparison of every file before and after the phase; no files added or removed; `tools/verify.py` passes |

#### Phase 1 (2026-12-23): review framework and workspace preparation

| File | Change | Basis |
|---|---|---|
| `local/workbooks/DF-*.md` (29) | Link paths only: 1,434 targets `./BUSINESS_RULES.md` (966), `./SCREEN_INDEX.md` (374) and `./BUSINESS_FLOWS.md` (94) rebased to `../handoff/`. No other byte changed; every file still equals its explorer ticket once handoff link paths are normalized. | Authorized: derived files |
| `FLOWS.md` | Restructured into available flows, prototype references, dependencies and blocked decisions. All 29 flows kept; none marked as assigned. | Authorized |
| `SCOPE.md` | Explanation and an empty review tracker added below the unchanged title, status line and assignment table. No rows. | Authorized, without assignments |
| `reviews/TEMPLATE.md` | Replaced by one reusable flow review template with neutral defaults only | Authorized |
| `tools/validate_workspace.py` | Added: derived-artifact validation | Authorized: lightweight script |
| `tools/redact.py` | Added: redaction filter for inspection output | Authorized: lightweight script |
| `README.md` | Sections aligned with the Phase 1 framework (identity, 4–9, 14.2, 16.3, 19, 23–25, 27–34) | Authorized where needed |
| All other files | Unchanged | SHA-256 comparison against a snapshot taken at the start of the phase; `tools/verify.py` passes |

#### Phase 2 (2026-12-23): scope confirmation, traceability, runtime preparation and planning

| File | Change | Basis |
|---|---|---|
| `SCOPE.md` | Rewritten: 29 confirmed rows (source, date), roles, supporting references and Vendor banking, 29 tracker rows with dependencies and blocking decisions | D01, D04, D10 |
| `FLOWS.md` | Review responsibility column (Mahmoud Hamam), supporting references renamed, Vendor banking reconciliation (7 record sets), links to the new files | D01, D06, D10 |
| `TRACEABILITY.md`, `review_matrix.csv` | Added: architecture-level source map, 1,956 rows for 29 flows and Vendor banking | Directive Section 8 |
| `PLAN.md` | Added: dependency and complexity analysis, sprints S1–S9, primary order, pilot comparison, collaborative workflow | Directive Sections 9–13 |
| `reviews/TEMPLATE.md` | Section 1 records review owner, assignment evidence, implementation owner and decision authority; Section 13 gains the As-Is / To-Be block | D04, Directive Section 13 |
| `CLAUDE.md`, `AGENTS.md` | Rewritten (identical): confirmed scope, decision authority, emulator rules; every earlier safeguard kept. SHA-256 `983f0410…6315b` → `01fdfe68…e610c` | Directive Section 6 |
| `.vscode/tasks.json` | Tasks *Validate derived workspace* and *Validate workspace (all)* (default test task) added beside *Verify references*. SHA-256 `9c4568d1…bc4d` → `8c10ddca…6b27` | D11 |
| `tools/validate_workspace.py` | Scope, FLOWS, Vendor banking and task checks updated; traceability and plan checks added; pinned hashes of the three control files above updated, each with its old value in a comment | D11, Directive Section 15 |
| `README.md` | Sections aligned with Phase 2 (identity, 3–9, 16, 17, 19, 20, 22, 23, 25–34; new 27.5) | Directive Section 6 |
| `local/evidence/` (private) | 83 files added: SCP-E001–E005, RTB-E001–E025, TRC-G1–G6 | D05, Directive Sections 2, 7, 8 |
| All other files | Unchanged, including source, handoff, explorer, APK and `references.json` | SHA-256 comparison against the Phase 1 final snapshot; `tools/verify.py` passes |

Outside the workspace, the Android SDK was installed in `~/Android/Sdk` and the virtual device `3lababee_Review_API36` was created in `~/.android/avd/`. No existing virtual device, system setting or personal device was changed.

No phase modified source, handoff, explorer or manifest files; instruction files changed only in Phase 2, as authorized. No review was submitted, imported or exported, and no Git repository was initialized. Temporary analysis took place outside the workspace.

**Root cause of the workbook links (RD-04).** The explorer tickets use paths relative to `local/handoff/`: same-page `#ds-…` anchors and `./BUSINESS_*.md` or `./SCREEN_INDEX.md` files. When the workbooks were generated in `local/workbooks/`, the 590 same-page anchors were rebased to `../handoff/BUSINESS_FLOWS.md` but the 1,434 file-relative links were copied unchanged, so they pointed at files that do not exist beside the workbooks.

#### GitHub publication (2026-12-24): repository initialization

| File | Change | Basis |
|---|---|---|
| `.gitignore` | All eight earlier patterns kept. Added: stray copies of handoff documents, workbooks and source snapshots; further package and archive types; emulator and virtual-device artifacts; raw logs and network captures; build outputs; temporary files; Python bytecode; IDE-local state (except `.vscode/tasks.json`); keys, certificates and credential files; database files. SHA-256 `68074003…5d3f` → `4a98d797…5421` | Mahmoud's publication directive (Section 8) |
| `tools/validate_workspace.py` | Pinned `.gitignore` hash updated, with the old value in a comment. `.git` added to the agreed root layout. No check relaxed | Mahmoud's publication directive (Sections 6 and 8) |
| `README.md` | Identity table (version control), Section 6 (plan and assessment status), Section 8 (structure), this record, Section 32 (Git) | Mahmoud's publication directive (Section 11) |
| All other files | Unchanged, including `local/`, `references.json`, the instruction files and every review | `tools/verify.py` and `tools/validate_workspace.py` before and after |

#### Phases 3 to 6 (2026-12-23 to 2026-12-24): assessment drafts and internal reports

| File | Change | Basis |
|---|---|---|
| `CLAUDE.md`, `AGENTS.md` | Drafting authorization (D12) and the per-session isolation rule added; files identical; every earlier safeguard kept. SHA-256 `01fdfe68…610c` → `69b0e685…89481d` | D12 |
| `PLAN.md` | Workflow and deliverables updated for D12 and the `reviews/DF-xxx/REVIEW.md` layout | D12 |
| `reviews/TEMPLATE.md` | Rewritten for one folder per flow, with the shared answer record; refined after the DF-025 pilot | Phase 3 directive |
| `tools/validate_workspace.py` | Review checks rewritten: findings and vocabulary, evidence locations, source links, Q and CF records, shared findings, Vendor banking, the flow index and the findings register. Pinned instruction-file hashes updated, each with its old value in a comment. No earlier safeguard removed or relaxed | Phase 3 directive, section 22 |
| `tools/test_validate_workspace.py` | Added: 46 seeded defects, each of which the validator must catch | Phase 3 directive, section 22 |
| `tools/findings_register.py` | Added: builds `reports/FINDINGS_REGISTER.csv` from the reviews | Phase 6 |
| `reviews/` | 29 flow reviews; `QUESTIONS_AND_CONFLICTS.md` (56 records), `SHARED_FINDINGS.md` (SYS-F001 to SYS-F025), `VENDOR_BANKING.md`, `RUNTIME.md`; `README.md` (flow index, sprint summaries, continuation record, 43 reference corrections) | D12 |
| `reports/` | `CROSS_FLOW_ANALYSIS.md`, `EXECUTIVE_SUMMARY.md`, `PRODUCT_AND_BUSINESS_REVIEW.md`, `TECHNICAL_REVIEW.md`, `MANAGEMENT_DECISIONS.md`, `IMPROVEMENT_ROADMAP.md`, `REVIEW_COVERAGE.md`, `FINDINGS_REGISTER.csv` | D12 |
| `SCOPE.md` | Tracker rows completed for all 29 flows | D12 |
| `TRACEABILITY.md` | One correction: the DF-029 administrator controller class name. Later corrections are recorded in `reviews/README.md` only, because the file mirrors the protected matrix | Recorded in `reviews/README.md` |
| `README.md` | Header, sections 6 and 8, this record | D12 |
| `local/evidence/` (private) | Runtime session 2 (RTB-E026, RTB-E027); per-flow evidence for DF-011, DF-016, DF-024, DF-025, DF-026 and DF-027; shared evidence (SYS-E003, SYS-E004, SYS-E008, SYS-E024, SYS-E026); the Phase 3 integrity baseline and one discrepancy note | D05, D12 |
| All other files | Unchanged, including source, handoff, explorer, APK, `references.json` and `review_matrix.csv` | `tools/verify.py`; comparison with the Phase 3 integrity baseline after every sprint |

**Integrity discrepancy.** The after-sprint check of sprint 7 found `.gitignore` changed and a `.git` directory created outside the review session. Both came from the separately authorized GitHub publication recorded above. The discrepancy was recorded in `local/evidence/integrity/` and nothing was reverted. The baseline was not regenerated. Every later check found no other change outside the review layer.

**Publication scope.** The published snapshot contains sprints S1 to S6 and the findings register as it stood then. Sprints S7 to S9, the updated register and the Phases 5 and 6 reports exist only in the working tree; the review session committed and pushed nothing.

#### GitHub publication (2026-12-26): completed drafts, reports and review screenshots

| File | Change | Basis |
|---|---|---|
| `reviews/DF-xxx/screenshots/` (43 PNG files) | Added: publication copies of the screenshots the reviews embed, for DF-011 (1), DF-016 (1), DF-024 (19), DF-025 (21) and DF-026 (1). The raw captures carried no metadata chunks, so each copy is byte-identical to its capture. Each was checked visually and against its UI dump for personal data, codes and infrastructure details | Mahmoud's publication directive, section 7.3 |
| `reviews/DF-011`, `DF-016`, `DF-024`, `DF-025`, `DF-026` (`REVIEW.md`) | 43 image tags repointed from `local/evidence/DF-xxx/screenshots/` to `screenshots/`; evidence registers still cite the raw captures | Section 7.3 |
| `reviews/TEMPLATE.md`, `reviews/RUNTIME.md` | The embedding convention and the publication copies described | Section 7.3 |
| `tools/validate_workspace.py` | A flow folder may hold `screenshots/`. Each file there must follow the evidence naming, be a valid PNG holding image chunks only, be embedded by the flow's review, and match the raw capture's image data when `local/` is present. A tracked document may not embed an image from `local/`. No earlier check removed or relaxed | Section 7.3; Phase 3 directive, section 22 |
| `tools/test_validate_workspace.py` | Nine cases added for these rules (55 in all) | Phase 3 directive, section 22 |
| `README.md`, `reports/REVIEW_COVERAGE.md` | Header, sections 6, 8, 24 and 32, the coverage report's runtime section, and this record | Section 7 |
| Not published | All of `local/`: originals, handoff, source, workbooks, raw evidence and logs. Also the 20 runtime-baseline captures (raw Phase 2 evidence that no report embeds, repeated by session 2) and the 5 scope-verification captures (they reproduce the original Flow Explorer and handoff tickets) | Section 7.4 |

`CLAUDE.md` and `AGENTS.md` are unchanged. Their rule against committing binaries stands, and the screenshot copies are the exception this directive authorized. The commits of this publication are listed by `git log`.

#### Language policy and quotation translations (2026-12-26)

| File | Change | Basis |
|---|---|---|
| `CLAUDE.md`, `AGENTS.md` | Language policy added. Every deliverable and message is written in professional English. Arabic stays only where accuracy requires it. An English translation follows a quotation directly, in the form (English translation: "…"), and the quotation itself is never altered. The policy replaces the earlier rule on Arabic explanations and progress updates, including the conversation steps in `PLAN.md`. The two files are identical and every earlier safeguard is kept. SHA-256 `69b0e685…89481d` → `5b719ffa…5f5b6` | Mahmoud's language policy directives (2026-12-26) |
| `reviews/DF-005`, `DF-012`, `DF-017`, `DF-020`, `DF-024`, `DF-025`, `DF-029` (`REVIEW.md`) | 36 English translations inserted after Arabic quotations that had none. The changes are insertions only: every quotation, identifier, source reference, classification, severity, priority, finding and conclusion is unchanged | Same directives |
| `reviews/README.md` | Continuation record: this maintenance step | Same directives |
| `tools/validate_workspace.py` | Pinned instruction-file hashes updated, with the old value in a comment. No check changed | Same directives |
| `README.md` | This record | Same directives |
| All other files | Unchanged. No document holds Arabic narrative. The remaining Arabic is quoted application UI text, design-board titles and search terms. Each is given beside its English UI text or translation. The 29 workbooks keep the original ticket text verbatim, because the validator requires each to equal its ticket | Same directives |

The commits of this change are listed by `git log`.

#### Screenshot publication rule (2026-12-26)

| File | Change | Basis |
|---|---|---|
| `CLAUDE.md`, `AGENTS.md` | In the section on evidence and secrets, the rule against committing binaries is now explicit. No secrets, credentials, customer data, original application binaries, archives, APK files, raw evidence, logs, private screenshots or generated build outputs. One exception: reviewed and sanitized PNG screenshots under `reviews/DF-xxx/screenshots/`. Each must be genuine runtime evidence, be embedded by its flow review and registered there under an evidence ID, pass a visual confidentiality inspection, contain no credentials or sensitive personal data, hold image chunks only, and pass the validator's screenshot checks. This resolves the conflict noted at the 2026-12-26 publication. SHA-256 `5b719ffa…5f5b6` → `94a3cdfc…dbf34` | Mahmoud's directive (2026-12-26), section 3 |
| `tools/validate_workspace.py` | Pinned instruction-file hashes updated, with the old value in a comment. No check changed | Same directive |
| `README.md` | Section 32 rules and this record | Same directive |
| `reviews/DF-xxx/screenshots/` | Unchanged. All 43 published screenshots meet the conditions. The validator enforces naming, embedding, PNG validity, image-only chunks and the match with the raw capture. Evidence-ID registration (43 of 43) and the visual inspection were checked at publication | Same directive |

#### Phase 7 (2026-12-26): revalidation, explorer submission and native exports

Authorized by Mahmoud Hamam on 2026-12-26 (CLAUDE.md and AGENTS.md, *Phase 7 authorization*).

- **Revalidation.** All 233 findings were checked against twelve questions and classified; 1,255 review items were re-decided under the decision policy; 184 decisions changed from the drafts; 75 text corrections were applied with an audit trail ([reports/REVIEW_COVERAGE.md](reports/REVIEW_COVERAGE.md#9-phase-7-revalidation)). The executive summary now separates source-derived findings from build 19 observations and defines the evidence terms.
- **Submission.** Every item of the 29 flows, the 11 Vendor banking rule-library rules and all 56 questions and conflicts were submitted in the original explorer under the Mahmoud Hamam profile, using only its review dialog, answer forms and Submit buttons, in a dedicated network-isolated browser profile. Each flow was verified after a reload and exported natively as a checkpoint.
- **Exports.** 29 native flow exports, published unmodified as `reviews/DF-xxx/SUBMISSION.json`, and the native whole-system export, published as `submissions/Mahmoud-Hamam-Final-Reviews.json` (1,311 records). Each flow review gained a *Flow Explorer Submission* section; `submissions/` holds the README, register, validation report and checksums.
- **Validation.** Each of the 30 files was imported natively into a clean browser profile, compared record for record after reload, checked on the flow pages and re-exported; all were semantically identical. The flow files together equal the consolidated export.
- **Tooling.** `tools/validate_workspace.py`: `submissions` joined the root layout and `SUBMISSION.json` the review-folder files; a new `submissions` check reproduces the explorer's import validation and reconciles the exports with section 14, the *Flow Explorer Submission* sections, the register and the checksums; the submission files joined the strict confidentiality scan and `submissions/*.md` the link check; the pinned hashes of CLAUDE.md and AGENTS.md were updated for the authorization paragraph. `tools/test_validate_workspace.py` gained mutation cases for the submission rules. No existing check was weakened and no integrity baseline was regenerated.
- **Unchanged.** Source snapshots, the APK, the handoff, `FLOW_EXPLORER.html`, the workbooks, `references.json` and the ticket metadata (still *Unassigned*).

#### Final synchronization (2026-12-26)

A full comparison of the working tree with GitHub found every authorized deliverable already published and no review-layer file left only in `local/`. Statements that predated Phase 7 were corrected. No decision, finding, export or validation baseline changed.

- **README.md.** Sections 9.3 and 28 to 34: the thirteen validator checks, with the `submissions` check described; the export locations; the Phase 7 submission in the decision process; the expected validator result; the published-exports exception; open items 6 to 8; the next steps after Phase 7.
- **reviews/VENDOR_BANKING.md.** Section 14 now records the explorer submission of the 11 rule-library rules and their export in the consolidated file, as section 16 of each flow review does.

## 10. Technology Stack

| Layer | Mobile app | Backend | CMS |
|---|---|---|---|
| Snapshot folder | `mobile-codex-release-feedback-20261025/` | `3lababee-new/` | `3lababee-cms-portal-only/` |
| Language and runtime | Dart (`pubspec.lock`: Dart ≥ 3.10.3, Flutter ≥ 3.38.4); Kotlin for the Android host | Kotlin 1.9.25 on Java 17 | TypeScript (`strict: false`), Node 20 image |
| Framework | Flutter; Android `alababee.app` (Gradle 8.12); iOS bundle `alababee.app` (deployment target 15.1) | Spring Boot 3.5.5 (Spring MVC; WebFlux excluded), single module, Gradle wrapper 8.14.3 | Next.js 14.2 (App Router), React 18.3 |
| State and DI | `flutter_bloc` (~54 Blocs, no Cubits) plus extensive `setState`; `get_it` + `injectable` | Spring DI; package-by-feature | `@tanstack/react-query`, `zustand` (auth store) |
| Navigation | Navigator 1.0 named routes: about 110 route constants in `lib/common/constants/routes.dart` and 111 `case` branches in `lib/application/app_router.dart` | — | App Router: 52 pages |
| API surface | Dio + Retrofit client `lib/data/api_services/alababee_api.dart` with 260 endpoint declarations, plus 5 raw Dio clients | 137 controller classes with 816 active endpoint mappings (GET 358, POST 344, PUT 56, PATCH 21, DELETE 37) | 43 API route handlers, almost all pass-through proxies to the backend |
| Persistence | `SharedPreferences` (tokens included; no secure storage) | PostgreSQL via Spring Data JPA (144 `@Entity`, 139 repository interfaces); Flyway (158 migrations, V1–V160) | Browser `localStorage` for the auth token |
| Security | Bearer token interceptor with single-flight refresh | Stateless JWT (two filters), Spring method security, in-memory OTP store | Client-side guard only; middleware is a no-op |
| Messaging and notifications | Firebase Cloud Messaging; native Android channel for sounds | Firebase Admin (FCM), HTTP SMS gateway, SMTP, SSE, Kafka producer (no consumers) | — |
| Localization | `easy_localization`, `en` and `ar`, 3,360 keys each | — | — |
| Device and maps | `mobile_scanner` (QR scanning), `qr_flutter`, Google Maps, Places API | OpenFeign HTTP clients to a locker device gateway and a legacy board API | Leaflet; OpenStreetMap Nominatim |
| Build and deployment | Release signing needs `android/key.properties` (absent) | Docker (`eclipse-temurin:17-jre`), Kubernetes manifests (backend, NodePort, ingress, PV/PVC, Kafka), GitLab CI deploying branch `new` | Docker (node:20-alpine), Kubernetes, GitLab CI |
| Automated tests | 413 `*_test.dart` files (mocktail, bloc_test) and 11 integration tests; 3 integration tests target the live backend | 350 test files, 2,405 `@Test` (JUnit 5, mockito-kotlin); integration flows bound to the `local` profile, which points at a remote database: **do not run** | None |

## 11. System Architecture

The diagram shows relationships **confirmed in source code**. Dashed edges are configured endpoints whose counterpart is outside the workspace.

```mermaid
flowchart LR
  subgraph Clients
    APP["Flutter app<br/>customer · vendor · captain views"]
    CMSUI["CMS in browser<br/>Next.js pages"]
    EXT["External driver or courier<br/>SMS link and web unlock"]
  end
  subgraph CMSsrv["CMS server"]
    PROXY["Next.js API routes<br/>proxy to backend"]
  end
  subgraph Backend["Kotlin / Spring Boot (one deployable)"]
    MAIN["main: orders, lockers, shops,<br/>subscription services, gifts, auth,<br/>notifications, payments (manual proof)"]
    CONNECT["connect: logistics engine,<br/>drivers, shifts, routing"]
  end
  DB[("PostgreSQL<br/>Flyway migrations")]
  KAFKA[["Kafka<br/>producer only"]]
  GW["Locker device gateway<br/>and legacy board API"]
  LOCK["Physical lockers"]
  FCM["Firebase FCM"]
  SMS["SMS gateway"]
  SMTP["SMTP server"]
  GOOG["Google Maps, Places,<br/>OAuth token info"]
  GHB["Avatar worker"]

  APP -->|"REST over HTTP, Bearer JWT"| MAIN
  APP -->|"HTTP"| GHB
  APP --> GOOG
  CMSUI --> PROXY -->|"REST over HTTP"| MAIN
  CMSUI -->|"direct image upload"| MAIN
  EXT -->|"web pages and public unlock API"| MAIN
  MAIN <--> CONNECT
  MAIN --> DB
  CONNECT --> DB
  MAIN --> KAFKA
  MAIN -.->|"Feign over HTTP"| GW -.-> LOCK
  MAIN --> FCM --> APP
  MAIN --> SMS
  MAIN --> SMTP
  MAIN --> GOOG
  MAIN -.-> GHB
```

**Key architectural facts (verified in source):**

- **One mobile app serves three roles.** The active view (user, vendor or captain) is chosen client-side (`lib/common/enums/account_view.dart`). Authorization is enforced, if at all, by the backend.
- **One backend deployable holds two subsystems.** `main` (734 files) is the marketplace and locker platform. `connect` (198 files) is a logistics engine with its own driver authentication and database schema. The two are coupled in both directions (24 and 18 cross-imports).
- **The app never talks to locker hardware directly.** There is no BLE, NFC, MQTT or local-network library. Every door action is a backend call that the backend forwards over HTTP to an external device gateway.
- **There is no payment gateway.** Payment is cash on delivery or bank transfer/CliQ with a manual proof upload and vendor review.
- **There are three parallel courier models:** Connect drivers, vendor captains and dispatch couriers.

## 12. Application Components

**Path conventions.** Mobile paths are relative to `local/source/mobile-codex-release-feedback-20261025/`. Backend Kotlin paths beginning `main/`, `connect/` or naming a class file are relative to `local/source/3lababee-new/src/main/kotlin/org/cyber/alababee/`. Backend resource files (`application-*.properties`) are in `local/source/3lababee-new/src/main/resources/`. CMS paths are relative to `local/source/3lababee-cms-portal-only/`.

### 12.1 Mobile app (`lib/`, 1,248 files)

| Folder | Files | Role |
|---|---:|---|
| `presentation/` | 620 | Screens (567) and shared widgets (53) |
| `data/` | 282 | Request and response models (250), repository implementations (25), API clients (7) |
| `utils/` | 170 | Flat helper and rule files |
| `domain/` | 110 | Use cases (84), repository interfaces (25). 100 of 110 files import `data/`, so the layering is nominal. |
| `application/` | 43 | Bootstrap, DI, routing, network interceptors, notifiers |
| `common/`, `managers/`, `generated/` | 21 | Constants, routes, keys, FCM manager, locale keys |

Entry point: `lib/main.dart` → `configureDependencies()` → `EasyLocalization` → `Application` (`lib/application/application.dart`). Firebase initializes after the first frame (`lib/application/startup_bootstrap.dart`). No global error handler is installed (`FlutterError.onError`, `runZonedGuarded` and `PlatformDispatcher.onError` are all absent).

### 12.2 Backend (`src/main/kotlin/org/cyber/alababee/`)

| Package | Files | Main responsibility |
|---|---:|---|
| `main/order` | 162 | Orders, checkout, workflow, delivery flow (captains), dispatch, QR orders, payment proofs, locker hardware clients (`client/hardware/`) |
| `main/locker` | 155 | Lockers, reservations, subscriptions, sharing and membership, door access, operations centre |
| `main/shops` | 103 | Providers, products, cart, inventory, favourites, search, media, AI reels |
| `main/subscriptionservices` | 78 | Breakfast and dry-cleaning subscriptions, cycles, cancellation, refunds, state machine |
| `main/auth` | 52 | Login, OTP, sessions, social login, admin roles (71 permission keys) |
| `main/gifts` | 51 | Gifts, claim states, incidents |
| `main/notifications`, `settings`, `realtime` | 55 | FCM, inbox, templates, SMS/SMTP/map/payment settings, SSE |
| `main/payments` | 3 | Bank-account rules (IBAN, CliQ), Jordanian bank list |
| `connect/*` | 198 | Logistics engine: customers, drivers, nodes, orders, shifts, routing, settlements |

Entry point: `AlababeeApplication.kt` (single `@SpringBootApplication`). The core state enums are in `main/order/domain/OrderEnums.kt` (`OrderStatus`, 16 values), `subscriptionservices/domain` (`ServiceSubscriptionStatus`, 11 values, plus a state machine) and `locker/domain` (`LockerStatus`, `ReservationStatus`).

### 12.3 CMS (`src/`, 272 files)

| Area | Implemented | Placeholder, stub or dead |
|---|---|---|
| Users, providers/shops, products, categories, document types | Yes, via backend proxies | Three near-identical document-type pages |
| Lockers, locations, subscriptions, reservations, support | Yes; 5 overlapping entry points | Fallback and mock data shown on API failure |
| Marketplace orders | Yes, including admin "vendor simulation" tools | — |
| Connect operations map, drivers, shifts, tickets | Yes | — |
| Roles, legal content, app configuration | Yes | Roles fall back to mock data |
| Email/SMTP, SMS, Stripe, Firebase, Map, Localization settings | — | Six "Coming Soon" pages with controls disabled |
| Dashboard announcements | — | Hard-coded array |
| Unrelated scaffold | — | 24 empty and 5 non-empty medical-claims files, all unreachable |

### 12.4 Candidate traceability by business area

*Structural candidates for Phases E–H, kept from Phase 0. Superseded by the row-level map in [TRACEABILITY.md](TRACEABILITY.md) (Phase 2), which is still not verified per step.*

| Business area (flows) | Mobile | Backend | CMS |
|---|---|---|---|
| Scheduled services (DF-001–DF-006) | `screens/services_flow/`, `screens/vendor_flow/vendor_services/` | `main/subscriptionservices` | None in this snapshot. The backend exposes `/api/v1/admin/subscription-services`, but no CMS page calls it. |
| Shopping and orders (DF-007–DF-009, DF-022, DF-026) | `cart/`, `checkout_flow/`, `shop_screen/`, `product/`, `order_details/`, `vendor_flow/vendor_orders/` | `main/order`, `main/shops`, `main/payments` | `admin/orders`, `shop/*` |
| Delivery operations (DF-010–DF-013, DF-018) | `captain_flow/`, `vendor_flow/vendor_delivery/` | `main/order/deliveryflow` (and `connect/drivers`) | `operations-map/drivers` (Connect drivers) |
| Lockers and parcels (DF-014–DF-017, DF-019, DF-021, DF-027) | `lockers_flow/`, `vendor_flow/schedule_dispatch/` | `main/locker`, `main/order/dispatch`, `recieveOrder` | `admin/lockers`, `locker-operations`, `locker-support`, `locker-subscriptions` |
| Gifts (DF-020) | `gift_flow/` | `main/gifts` | Only a gift-surcharge setting. The backend exposes `/api/v1/admin/gifts`, `gift-incidents` and `gift-configuration`, but no CMS page calls them. |
| Account and onboarding (DF-024, DF-025, DF-031) | `login_screen/`, `create_account/`, `verify_account/`, `forget_password/`, `reset_password/`, `onboarding/`, `customer_support/` | `main/auth`, `main/support` | `admin/users` |
| Merchant tools (DF-028, DF-029) | `vendor_flow/` (shop, products, categories, `become_vendor`, `ai_reels`) | `main/shops` | `shop/providers`, products, categories |
| Vendor banking (rules only) | `widgets/bank_name_field.dart`, vendor payment-details screens | `main/payments`, `settings/payment` | None identified |

## 13. Integration Boundaries

| Boundary | Mechanism | Evidence | Status |
|---|---|---|---|
| App → backend | REST over **plain HTTP** to a raw IPv4 host (default), overridable with `--dart-define`; app-wide TLS certificate validation disabled | `lib/common/constants/app_strings.dart:9-16`; `lib/application/network/my_http_overrides.dart:7`, installed at `lib/main.dart:43` | Confirmed in code |
| App → avatar worker | HTTP to a second raw IPv4 host, hard-coded | `app_strings.dart:21` | Confirmed in code |
| App → Google Maps / Places, Firebase | SDKs and REST | `lib/utils/google_places_client.dart`, `lib/managers/firebase_messaging_service.dart` | Confirmed in code |
| CMS → backend | Next.js API routes proxy to the backend. When the configured URL contains the in-cluster service name, 19 route files substitute a hard-coded public IP over HTTP. | `src/app/api/v1/[...path]/route.ts:9-11` | Confirmed in code |
| Backend → PostgreSQL | JPA with `ddl-auto=validate`; Flyway `baseline-on-migrate=true`, `validate-on-migrate=false` | `application-database.properties:5`, `application-flyway.properties:7,11` | Confirmed; schema not reproducible from migrations ([Section 23](#23-known-reference-discrepancies)) |
| Backend → locker device gateway / legacy board API | OpenFeign over HTTP; bearer token empty by default | `main/order/client/hardware/devicegateway/LockerDeviceGatewayFeignClient.kt`, `main/order/client/hardware/LockerHardwareBoardFeignClient.kt`, `application-order-locker.properties` | Client confirmed; **gateway and firmware unavailable** |
| Backend → SMS, SMTP, FCM, Google token info and geocoding | HTTP gateway, Spring Mail, Firebase Admin, REST | `main/settings/sms`, `main/settings/smtp`, `main/notifications` | Confirmed in code; providers unavailable |
| Backend → avatar worker, with a public file-host fallback | HTTP; on fallback, uploads user images to public anonymous hosts (enabled by default) | `main/ghibli/GhibliMirrorPublisher.kt:28-46`, `GhibliAvatarService.kt:43` | Confirmed in code |
| Backend → Kafka | Producer `OrderEventPublisher`; no listeners | `main/order/events/OrderEventPublisher.kt` | Confirmed; no consumer in workspace |
| Backend → `delivery-service`, `vendor-service`, `notification-service` | Feign clients with no URL and no service discovery | `main/order/service/AutoAssignmentService.kt`, `main/order/service/OrderHistoryService.kt` | Referenced; **target unavailable** (likely to fail at runtime, inferred) |
| External driver → backend | SMS link with OTP; public unlock and dispatch web pages | `main/order/recieveOrder/service/DeliveryUnlockService.kt`; `/public/delivery-unlock`, `/dispatch`, `/d` | Confirmed in code (structural) |
| Payment providers | None. Manual proof review. A legacy checkout path simulates success for non-cash payments. | `main/order/service/payment/PaymentService.kt:79-87, 136-138` | Confirmed in code |

## 14. CEO Handoff Methodology

The CEO handoff ([local/handoff/README.md](local/handoff/README.md), [TEAM_MANUAL_AR.html](local/handoff/TEAM_MANUAL_AR.html)) defines a decision-recording method, not an implementation audit method. Each reviewer opens a flow, judges the documented design behaviour item by item, answers open decisions, and exports a JSON file to the person collecting reviews. The handoff states that **product approval is pending** for every flow and that **all 214 rules await product approval** ([BUSINESS_RULES.md](local/handoff/BUSINESS_RULES.md), introduction). The handoff therefore asks reviewers to approve or reject the documented design. It does not claim that the design is already approved or that the implementation matches it.

### 14.1 Record types and relationships

```mermaid
flowchart LR
  DF["DF · Business flow ticket<br/>29 reviewable + 2 prototype groups"]
  DS["DS · Step<br/>365 records"]
  UI["UI · Screen or state<br/>268 records"]
  DR["DR · Design or business rule<br/>214 records"]
  Q["Q · Open product question<br/>30 records + Q-031 added at runtime"]
  CF["CF · Design conflict<br/>25 records"]
  FIG["Figma node<br/>Design file and Sites file"]
  DF -->|"ordered steps"| DS
  DS -->|"shown on"| UI
  DF -->|"rules for this ticket"| DR
  DR -->|"evidenced by"| FIG
  UI -->|"evidenced by"| FIG
  DF -->|"open decisions"| Q
  DF -->|"open decisions"| CF
  CF -->|"governed by exactly one"| Q
  DF -->|"dependency or handoff"| DF
```

| Record | Meaning in the handoff | Where it is defined | Review action in the explorer |
|---|---|---|---|
| DF | A flow ticket: objective, trigger, preconditions, scope, completion condition, steps, handoffs, acceptance criteria, dependencies, open decisions, proposed work items, rules and screens | [BUSINESS_FLOWS.md](local/handoff/BUSINESS_FLOWS.md), explorer flow page, [local/workbooks](local/workbooks) | Whole flow review (one decision per reviewer) |
| DS | One actor action with condition and next state, plus its evidence basis (for example *Canvas annotation*, *Depicted states • transition inferred*, *Control only*) | Steps table of each ticket; step evidence in BUSINESS_FLOWS.md | Step review (`DF/DS`) |
| UI | A screen or state with Figma links | [SCREEN_INDEX.md](local/handoff/SCREEN_INDEX.md) | Screen-at-step review (`DF/DS/UI`) or flow-level screen review (`DF/UI`) |
| DR | A design or business rule with actor, trigger, applicability, screens and direct Figma evidence | [BUSINESS_RULES.md](local/handoff/BUSINESS_RULES.md) | Rule review within a flow (`DF/DR`); rules with no flow use *Rule library review* (`DR`) |
| Q | A product question that blocks a branch or a whole flow | BUSINESS_RULES.md, *Open questions* | Free-text answer (`Q-xxx`, decision `answered`) |
| CF | A conflict between design artefacts, each mapped to one governing Q | BUSINESS_RULES.md, *Product disagreements and evidence* | Free-text answer (`CF-xxx`) |
| Prototype group | DF-023 (Design file) and DF-030 (Sites file) list stored Figma prototype interactions (hover, click, navigate) as DS records | Explorer *References*, BUSINESS_FLOWS.md | Reviewable in the explorer, but outside the 29-ticket directory |

### 14.2 Reconciled handoff counts

All counts were computed from the explorer's embedded data and cross-checked against the three Markdown references, [FLOWS.md](FLOWS.md) and the workbooks.

| Measure | Value | Reconciliation |
|---|---:|---|
| Reviewable flow tickets | 29 | DF-001 to DF-031 except DF-023 and DF-030. Identical across the explorer, BUSINESS_FLOWS.md, FLOWS.md (29 available-flow rows; titles, counts and blocking status all match) and 29 workbooks. Rechecked on every run of `tools/validate_workspace.py`. |
| Prototype binding groups | 2 | DF-023 (70 DS) and DF-030 (40 DS). Present in the explorer's review data and export scope list (32 options = whole system + 31 groups). |
| Step records (DS) | 365 | DS-001 to DS-365 with no gaps. 255 belong to the 29 flows plus 110 prototype interactions. Flow step slots total 257 because DS-181 and DS-182 appear in both DF-007 and DF-008. |
| Screen and state records (UI) | 268 | UI-001 to UI-268. 250 are referenced by the 29 flows, 8 only by prototype groups, and 10 by no flow or group (UI-048, UI-173, UI-215, UI-217, UI-261, UI-264 to UI-268). |
| Rules (DR) | 214 | DR-001 to DR-214. 203 are linked to at least one of the 29 flows (303 flow-rule links). The 11 unlinked rules are all *Vendor banking* (DR-052, DR-146 to DR-149, DR-209 to DR-214). |
| Open questions (Q) | 30 + 1 | Q-001 to Q-030 in the data. The explorer script injects **Q-031** at runtime; it is absent from all Markdown references. 19 questions are linked to flows (58 links). BUSINESS_RULES.md has no anchor for Q-029. |
| Design conflicts (CF) | 25 | CF-001 to CF-025, each mapped to one governing Q. 23 are linked to flows (48 links). CF-022 and CF-025 are not linked to any flow. |
| Acceptance criteria | 89 | Sum of the *Acceptance criteria* bullets across the 29 tickets. |
| Proposed work items | 39 | Present in 15 of the 29 tickets. |
| Whole-flow-blocked tickets | 2 | DF-017 and DF-021. The other 27 are *Check branches*. |
| Explorer decision items in the 29 flows | 1,244 | Flow, step, screen-at-step, flow-screen and flow-rule items. Q and CF answers are global (one answer per reviewer per ID) and are counted separately. |
| Figma sources | 2 files, 450 node IDs | One Figma *Design* file and one Figma *Sites* file. The links require network access and file permissions. |

### 14.3 Decision semantics defined by the handoff

| Explorer choice | Stored value | Handoff meaning |
|---|---|---|
| Approve | `approved` | The behaviour is clear enough to implement. |
| Reject | `rejected` | Something must change; the note must name the missing behaviour or decision. |
| Notes only | `notes` | Feedback without a verdict; a note is mandatory. |
| *(no submission)* | none | Shown as *Awaiting review*. |
| Answer to Q or CF | `answered` | Free text describing the preferred behaviour and why. |

The handoff states that a step and each of its screens carry separate decisions, that a rule can receive a different decision in each flow, and that the whole-flow decision is a separate submission.

## 15. Flow Explorer Usage

The explorer is a single offline HTML file (7.1 MB). It contains a 7.0 MB embedded JSON data block and a 54 KB application script. Static inspection found no `fetch` or `XMLHttpRequest` calls. The only external links are Figma links, which open in a new tab, and one example deep link. A headless-browser run with DNS resolution disabled recorded no network requests.

**Operating procedure (from the handoff, verified against the script):**

1. Open `local/handoff/FLOW_EXPLORER.html` directly from the file system in a regular browser window that allows local storage.
2. Expand **Team reviews** → **Reviewer profile** → choose **Mahmoud Hamam**. Confirm that the panel header reads `Mahmoud Hamam · N saved reviews` before recording anything.
3. Open a flow from **Flows** (search by ID or keyword; filter by *Business area*, *Actor*, *Blocking decision*). Read the ticket and diagram before reviewing items.
4. Record decisions only after the evidence work described in [Section 25](#25-proposed-review-methodology) is complete and Mahmoud has approved the draft (see [Section 30](#30-decision-management)).
5. Export with **Export flow reviews → My reviews → Export reviews** for one flow, or **Team reviews → Export scope: Whole system → Include: My reviews** for all work. Save each export under `local/exports/`.

**Storage and data-safety facts (from the script):**

| Aspect | Behaviour |
|---|---|
| Storage | Browser `localStorage`, key prefix `3lababee.flow-review.v1.`, with keys `active`, `name:<reviewer>`, `record:["<reviewer>","<item key>"]` and `import:<uuid>`. Reviews exist only in the browser profile that recorded them until exported. |
| Item keys | `DF-xxx` (whole flow), `DF-xxx/DS-xxx` (step), `DF-xxx/DS-xxx/UI-xxx` (screen at step), `DF-xxx/UI-xxx` (flow screen not tied to a step), `DF-xxx/DR-xxx` (rule in flow), `DR-xxx` (rule with no flow), `UI-xxx` (screen library), `Q-xxx` / `CF-xxx` (answers). |
| Export format | JSON `{"format":"3lababee-flow-reviews","version":1,"exportedAt","scope":{"type":"flow","flowId"} or {"type":"system"},"reviewer","reviews":[{key,reviewer,decision,notes,updatedAt}]}`. File name pattern: `3lababee-<reviewer>-<DF-xxx or system>-reviews-<timestamp>.json`. |
| Import | Validates the whole file before writing. For each reviewer and item it keeps the newest record by `updatedAt`, with a deterministic tie-break. A flow-scoped import skips records outside the flow. |
| Profiles | 10 hard-coded reviewer profiles, plus any other names previously saved in the same browser. |
| Purge behaviour | On load, the script deletes stored records and profile entries belonging to one removed reviewer name. Records under other names are unaffected. |
| Runtime-only content | The script adds card **Q-031** ("Resolved for this package. The native Sites export is included in the consolidated evidence kit."). No Sites export is present in this workspace. |
| Loss risk | Clearing site data, using a private window, or switching browsers or profiles hides or loses unexported reviews. Export after each session. |

## 16. Reviewer Profile and Assignment Verification

### 16.1 Method

The assignment question was tested in three independent ways:

1. **Static analysis** of the explorer script and embedded data (`teamProfiles`, `setReviewer`, `filterFlows`, `exportData`, the ticket `Assignee` fields).
2. **Runtime observation** in headless Google Chrome. The run used an isolated, disposable profile, DNS resolution disabled and the original HTML opened read-only. The sequence was: expand *Team reviews* → select *Mahmoud Hamam* → observe → reload → open all 29 flow pages → inspect *Submitted reviews*. Nothing was submitted, imported or exported.
3. **Workspace-wide search** for assignment evidence: reviewer names in English and Arabic, `Assignee`, assignment vocabulary and the provided screenshot `local/originals/image.webp`, across all handoff files, workbooks, root files and source snapshots.

### 16.2 Observations

| Observation | Before selection | After selecting *Mahmoud Hamam* | After reload |
|---|---|---|---|
| Panel header | `Choose a reviewer · 0 saved reviews` | `Mahmoud Hamam · 0 saved reviews` | `Mahmoud Hamam · 0 saved reviews` |
| Flow directory | `29 of 29` | `29 of 29` (identical list) | `29 of 29` |
| Business-area, actor and blocking filters | Unchanged | Unchanged (filters never read the reviewer) | Unchanged |
| *Include* (export audience) | `All reviewers`; *My reviews* disabled | `My reviews` enabled and selected | `My reviews` |
| *Submitted reviews* | `(0)` | `(0)` — "No submissions from Mahmoud Hamam yet." | `(0)` |
| Local storage | empty | `active = Mahmoud Hamam`, `name:Mahmoud Hamam` | persisted |
| Ticket `Assignee` on all 29 flow pages | `Unassigned` | `Unassigned` | `Unassigned` |
| Name on flow pages | — | Only in Q/CF answer forms ("answering as" label and author selector) | — |

The supplied screenshot `local/originals/image.webp` shows the same state: profile *Mahmoud Hamam*, 0 saved reviews, *29 of 29* flows. It contains no assignment information.

### 16.3 Conclusion

- Selecting a reviewer profile **sets the author identity** attached to submissions and preselects *My reviews* for export. It **does not** filter, assign, hide or reveal flows. It does not change ticket content, and it does not create ownership.
- Every ticket carries `**Assignee** Unassigned`: 29 in the explorer data, 29 in BUSINESS_FLOWS.md and 29 in the workbooks (58 Markdown occurrences in total). No other assignee value exists anywhere in the workspace.
- The BUSINESS_FLOWS.md columns *Flow to assign* and *Assignment decision* describe whether a flow can be **handed off for implementation** while product questions are open (for example, "Whole flow Q-005 … before assigning live access"). They do not assign reviewers.
- The name *Mahmoud Hamam* occurs in the explorer only once, inside the hard-coded profile list. Elsewhere it appears only in the workspace's own root files (AGENTS.md, CLAUDE.md, README.md, SCOPE.md; since Phase 1 also FLOWS.md and reviews/TEMPLATE.md, and since Phase 2 TRACEABILITY.md and PLAN.md, as the review owner's name).
- **The expectation that Team reviews identifies Mahmoud's assigned flows is not supported by the evidence.** The feature records who submitted a review, not who owns a flow.
- **Phase 2 resolution (2026-12-23).** Mahmoud confirmed in writing that all 29 reviewable flows are his review responsibility (D01). A second browser run selected *Mahmoud Hamam*, read *29 of 29* flows and opened all 29 tickets: title, domain and primary actor match the confirmed list, every DS, UI, DR, Q and CF record renders, every ticket still reads *Assignee Unassigned*, and nothing was submitted (evidence SCP-E001 to SCP-E005). Profile selection still establishes attribution only; the written confirmation establishes responsibility.

### 16.4 Classification vocabulary

| Class | Definition used in this repository | Current members |
|---|---|---|
| Confirmed Assigned | Listed in [SCOPE.md](SCOPE.md) with an explicit source and a date, or directly instructed by Mahmoud | **All 29 reviewable flows** (direct owner instruction, 2026-12-23) |
| Confirmed Assigned to Another Reviewer | Explicit evidence assigns the flow to someone else | None found |
| Unassigned | The ticket's `Assignee` field reads *Unassigned* | All 29 flows (ticket level) |
| Assignment Unknown | No evidence confirms or excludes Mahmoud's ownership | None since 2026-12-23 |
| Supporting Reference | Material used as evidence, not reviewed as a flow | DF-023, DF-030 (prototype bindings); BUSINESS_RULES.md; SCREEN_INDEX.md. Vendor banking is a supplementary review area, not a flow ([FLOWS.md](FLOWS.md#vendor-banking)) |
| Cross-Flow Dependency | A flow that supplies or receives state from an assigned flow | 16 documented links ([Section 20](#20-cross-flow-dependencies)); implementation dependencies in [TRACEABILITY.md](TRACEABILITY.md#implementation-dependencies) |

## 17. Mahmoud Hamam's Confirmed Responsibilities

> **Status: CONFIRMED: all 29 reviewable flows (direct owner instruction, 2026-12-23).**

| Item | Record |
|---|---|
| Confirmed flows | DF-001 to DF-022, DF-024 to DF-029 and DF-031: all 29 tickets, listed one per row in [SCOPE.md](SCOPE.md) |
| Also in scope | DF-023 and DF-030 as supporting references (not counted as flows); Vendor banking as a supplementary cross-flow area (D10) |
| Source | Mahmoud Hamam's direct written confirmation in the Phase 2 directive, dated 2026-12-23 (decision D01) |
| Ticket metadata | Every ticket still reads `Assignee: Unassigned`; the CEO-provided metadata is preserved unchanged |
| Distinctions kept | Original ticket assignee · confirmed review responsibility · implementation ownership (not recorded) · product decision authority (authorized company decision-maker). See [SCOPE.md](SCOPE.md#roles). |
| Blocked flows | DF-017 (Q-006) and DF-021 (Q-005) are in scope. Their blockers stay visible and unresolved; concept, evidence, missing requirements, boundaries and alternatives can still be reviewed. |

## 18. Complete Business Flow Inventory

This is a **general inventory of all available flows**. It is not a list of Mahmoud's responsibilities. Column *Decision scope* reproduces the handoff's blocking classification. Upstream and downstream links come from each ticket's *Dependencies* and *Alternatives and handoffs* sections.

| Flow | Title | Business area | Primary actor | DS | UI | DR | Q | CF | Decision scope | Upstream | Downstream | Assignment status |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| [DF-001](local/workbooks/DF-001.md) | Breakfast subscription request | Scheduled services | Customer | 14 | 19 | 21 | 5 | 4 | Check branches | DF-004 | DF-003, DF-006 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-002](local/workbooks/DF-002.md) | Dry-clean subscription request | Scheduled services | Customer | 12 | 16 | 23 | 3 | 3 | Check branches | DF-005 | DF-003, DF-006 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-003](local/workbooks/DF-003.md) | Manage subscriptions and requests | Scheduled services | Customer | 11 | 9 | 9 | 2 | 3 | Check branches | DF-001, DF-002 | DF-006 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-004](local/workbooks/DF-004.md) | Offer a breakfast service | Scheduled services | Vendor | 6 | 12 | 20 | 3 | 3 | Check branches | — | DF-001 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-005](local/workbooks/DF-005.md) | Offer a dry-clean service | Scheduled services | Vendor | 5 | 11 | 19 | 2 | 3 | Check branches | — | DF-002 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-006](local/workbooks/DF-006.md) | Manage service requests and subscriptions | Scheduled services | Vendor | 12 | 12 | 8 | 3 | 3 | Check branches | DF-001, DF-002, DF-003 | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-007](local/workbooks/DF-007.md) | Check out to a locker | Shopping and orders | Customer | 15 | 29 | 27 | 2 | 2 | Check branches | DF-026 | DF-009 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-008](local/workbooks/DF-008.md) | Check out to an address | Shopping and orders | Customer | 11 | 29 | 28 | 2 | 3 | Check branches | DF-026 | DF-009 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-009](local/workbooks/DF-009.md) | Process a shop order | Shopping and orders | Vendor | 22 | 31 | 22 | 4 | 4 | Check branches | DF-007, DF-008 | DF-012, DF-018 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-010](local/workbooks/DF-010.md) | Manage the delivery team | Delivery operations | Vendor | 7 | 12 | 11 | 3 | 3 | Check branches | — | DF-011 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-011](local/workbooks/DF-011.md) | Join by vendor invitation | Delivery operations | Captain | 8 | 13 | 10 | 2 | 1 | Check branches | DF-010 | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-012](local/workbooks/DF-012.md) | Pick up and deliver an order | Delivery operations | Captain | 18 | 17 | 16 | 2 | 2 | Check branches | DF-009 | DF-013 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-013](local/workbooks/DF-013.md) | Review history, earnings and profile | Delivery operations | Captain | 6 | 5 | 4 | 1 | 0 | Check branches | DF-012 | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-014](local/workbooks/DF-014.md) | Receive an external delivery | Lockers and parcels | Locker owner | 19 | 27 | 23 | 3 | 2 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-015](local/workbooks/DF-015.md) | Schedule a locker-to-locker dispatch | Lockers and parcels | Sender | 14 | 17 | 15 | 2 | 2 | Check branches | — | DF-016 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-016](local/workbooks/DF-016.md) | Move a parcel between lockers | Lockers and parcels | External driver | 14 | 14 | 9 | 2 | 2 | Check branches | DF-015 | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-017](local/workbooks/DF-017.md) | Route a dispatch by recipient status | Lockers and parcels | Sender | 5 | 4 | 5 | 1 | 2 | **Whole flow blocked** | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-018](local/workbooks/DF-018.md) | Change an assigned captain | Delivery operations | Vendor | 5 | 7 | 5 | 1 | 1 | Check branches | DF-009 | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-019](local/workbooks/DF-019.md) | Handle a pending locker purchase | Lockers and parcels | Customer | 2 | 2 | 2 | 1 | 0 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-020](local/workbooks/DF-020.md) | Send or receive a gift | Gifts | Gift sender | 15 | 23 | 6 | 2 | 1 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-021](local/workbooks/DF-021.md) | Manage and share locker access | Lockers and parcels | Locker owner | 2 | 2 | 2 | 2 | 1 | **Whole flow blocked** | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-022](local/workbooks/DF-022.md) | Contact a vendor about a completed order | Shopping and orders | Customer | 2 | 4 | 1 | 1 | 1 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-024](local/workbooks/DF-024.md) | Sign in or recover an account | Account and onboarding | Customer | 4 | 5 | 3 | 1 | 0 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-025](local/workbooks/DF-025.md) | Explore the introductory slides | Account and onboarding | Customer | 4 | 4 | 0 | 1 | 0 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-026](local/workbooks/DF-026.md) | Browse a store and add to cart | Shopping and orders | Customer | 4 | 10 | 4 | 1 | 1 | Check branches | — | DF-007, DF-008 | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-027](local/workbooks/DF-027.md) | Buy, schedule and track a locker | Lockers and parcels | Customer | 6 | 9 | 2 | 2 | 1 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-028](local/workbooks/DF-028.md) | Register a shop and manage its catalogue | Merchant tools | Vendor | 10 | 15 | 5 | 2 | 0 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-029](local/workbooks/DF-029.md) | Apply for AI Reels | Merchant tools | Vendor | 1 | 2 | 1 | 1 | 0 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |
| [DF-031](local/workbooks/DF-031.md) | Open account settings or contact support | Account and onboarding | Customer or vendor | 3 | 5 | 2 | 1 | 0 | Check branches | — | — | Unassigned (ticket) · Unknown for Mahmoud |

| Business area | Flows | Count |
|---|---|---:|
| Scheduled services | DF-001, DF-002, DF-003, DF-004, DF-005, DF-006 | 6 |
| Shopping and orders | DF-007, DF-008, DF-009, DF-022, DF-026 | 5 |
| Delivery operations | DF-010, DF-011, DF-012, DF-013, DF-018 | 5 |
| Lockers and parcels | DF-014, DF-015, DF-016, DF-017, DF-019, DF-021, DF-027 | 7 |
| Gifts | DF-020 | 1 |
| Account and onboarding | DF-024, DF-025, DF-031 | 3 |
| Merchant tools | DF-028, DF-029 | 2 |
| *Vendor banking (rules only, no flow ticket)* | — | 0 |

**Per-flow reference dossiers.** These are extracted from the tickets, and every value can be traced to the ticket or workbook. Expand a flow to see its full identifiers.

<details>
<summary><strong>DF-001 · Breakfast subscription request</strong> — Scheduled services · Customer · 14 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer, Vendor |
| Step actors (DS count) | Customer (13), Vendor → customer (1) |
| Objective | Breakfast subscription request. |
| Trigger | Open Services from Home and choose Daily Breakfast. |
| Preconditions | A breakfast package is listed. Continuing through setup requires an active locker. |
| Scope | Choose a package and schedule, review the request, acknowledge store policy and submit proof after vendor approval. |
| Completion condition | The customer has submitted proof. The vendor receives it for verification. The help text places activation and notification after verification. |
| Step IDs (14) | DS-001–DS-014 |
| Screens (19) | UI-001, UI-003, UI-005–UI-013, UI-021, UI-040–UI-043, UI-150, UI-157, UI-245 |
| Rules (21) | DR-001, DR-002, DR-004–DR-015, DR-030, DR-031, DR-131–DR-134, DR-138 |
| Open questions | Q-009, Q-003, Q-015, Q-008, Q-006 |
| Design conflicts | CF-001, CF-003, CF-004, CF-018 |
| Blocking decision | No whole-flow block. Branch Q-009: confirm the sellable plans. Q-003 and Q-015 affect proof review and consent. |
| Upstream / downstream flows | DF-004 / DF-003, DF-006 |
| Acceptance criteria / proposed work items | 4 / 3 |
| Workbook | [local/workbooks/DF-001.md](local/workbooks/DF-001.md) |

</details>

<details>
<summary><strong>DF-002 · Dry-clean subscription request</strong> — Scheduled services · Customer · 12 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer, Vendor |
| Step actors (DS count) | Customer (11), Vendor → customer (1) |
| Objective | Dry-clean subscription request. |
| Trigger | Choose Dry Cleaning in Scheduled Services. |
| Preconditions | A cleaning package and drop-off/pickup lockers are available for selection. |
| Scope | Configure a one-time or recurring service, submit the request and follow the weekly schedule, approval and proof path. |
| Completion condition | The customer sees proof instructions after approval. Help describes drop-off, processing and collection at the pickup locker. |
| Step IDs (12) | DS-015–DS-024, DS-184, DS-185 |
| Screens (16) | UI-003, UI-011, UI-012, UI-014–UI-020, UI-040–UI-043, UI-150, UI-245 |
| Rules (23) | DR-004, DR-006, DR-010–DR-021, DR-031–DR-033, DR-132–DR-135, DR-138, DR-139 |
| Open questions | Q-010, Q-009, Q-003 |
| Design conflicts | CF-001, CF-004, CF-021 |
| Blocking decision | No whole-flow block. Branch Q-010: identify who sets the return time. Q-009 covers one-time and weekly terms. |
| Upstream / downstream flows | DF-005 / DF-003, DF-006 |
| Acceptance criteria / proposed work items | 3 / 3 |
| Workbook | [local/workbooks/DF-002.md](local/workbooks/DF-002.md) |

</details>

<details>
<summary><strong>DF-003 · Manage subscriptions and requests</strong> — Scheduled services · Customer · 11 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer |
| Step actors (DS count) | Customer (11) |
| Objective | Manage subscriptions and requests. |
| Trigger | Open My Services from the chooser or active subscriptions card. |
| Preconditions | An active, paused, pending-approval or awaiting-payment item exists for the corresponding branch. |
| Scope | Inspect subscriptions and requests, change a schedule, continue payment or initiate cancellation. |
| Completion condition | The selected branch reaches its depicted state, such as a paused card with Resume, or sends a cancellation request. |
| Step IDs (11) | DS-025–DS-035 |
| Screens (9) | UI-003, UI-004, UI-013, UI-021–UI-026 |
| Rules (9) | DR-022–DR-028, DR-136, DR-137 |
| Open questions | Q-008, Q-009 |
| Design conflicts | CF-002, CF-003, CF-017 |
| Blocking decision | No whole-flow block. Branch Q-008: approve cancellation and refunds by status. Q-009 covers balance units and resumption. |
| Upstream / downstream flows | DF-001, DF-002 / DF-006 |
| Acceptance criteria / proposed work items | 3 / 3 |
| Workbook | [local/workbooks/DF-003.md](local/workbooks/DF-003.md) |

</details>

<details>
<summary><strong>DF-004 · Offer a breakfast service</strong> — Scheduled services · Vendor · 6 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Vendor / Vendor |
| Step actors (DS count) | Vendor (6) |
| Objective | Offer a breakfast service. |
| Trigger | Open the services promotion on the vendor dashboard. |
| Preconditions | Vendor has access to the service setup area. |
| Scope | Set service area, days, time slots and capacity, configure the breakfast package and review it. |
| Completion condition | The dashboard displays Package Created Successfully. |
| Step IDs (6) | DS-036–DS-041 |
| Screens (12) | UI-028–UI-038, UI-151 |
| Rules (20) | DR-034–DR-039, DR-041–DR-045, DR-053, DR-140–DR-145, DR-150, DR-151 |
| Open questions | Q-010, Q-009, Q-023 |
| Design conflicts | CF-001, CF-012, CF-014 |
| Blocking decision | No whole-flow block. Branch Q-010: choose day or slot capacity. Q-009 covers plan durations. |
| Upstream / downstream flows | — / DF-001 |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-004.md](local/workbooks/DF-004.md) |

</details>

<details>
<summary><strong>DF-005 · Offer a dry-clean service</strong> — Scheduled services · Vendor · 5 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Vendor / Vendor |
| Step actors (DS count) | Vendor (5) |
| Objective | Offer a dry-clean service. |
| Trigger | Choose Dry Cleaning in the vendor service chooser. |
| Preconditions | Vendor has access to service creation. |
| Scope | Set areas, plans and availability, define the package and return slot, then review creation. |
| Completion condition | The dashboard displays the package-created state. |
| Step IDs (5) | DS-042–DS-046 |
| Screens (11) | UI-029–UI-038, UI-151 |
| Rules (19) | DR-035, DR-036, DR-038–DR-045, DR-053, DR-140–DR-145, DR-150, DR-151 |
| Open questions | Q-010, Q-009 |
| Design conflicts | CF-001, CF-012, CF-021 |
| Blocking decision | No whole-flow block. Branch Q-010: settle capacity and return slots. Q-009 covers plan vocabulary. |
| Upstream / downstream flows | — / DF-002 |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-005.md](local/workbooks/DF-005.md) |

</details>

<details>
<summary><strong>DF-006 · Manage service requests and subscriptions</strong> — Scheduled services · Vendor · 12 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Vendor / Vendor |
| Step actors (DS count) | Vendor (12) |
| Objective | Manage service requests and subscriptions. |
| Trigger | Select Manage Services on the vendor dashboard. |
| Preconditions | The vendor has a service. Request review requires a request in the relevant status. |
| Scope | List services, review new requests and proofs, inspect cancellation requests, orders and subscribers. |
| Completion condition | The vendor reaches the relevant list or records the depicted request/proof choice. Resulting notifications and state changes are partly off-screen. |
| Step IDs (12) | DS-047–DS-058 |
| Screens (12) | UI-028, UI-029, UI-039–UI-047, UI-152 |
| Rules (8) | DR-034, DR-046–DR-051, DR-054 |
| Open questions | Q-003, Q-008, Q-009 |
| Design conflicts | CF-001, CF-003, CF-004 |
| Blocking decision | No whole-flow block. Branch Q-003: distinguish rejecting proof from requesting a replacement. Q-008 covers cancellation authority. |
| Upstream / downstream flows | DF-001, DF-002, DF-003 / — |
| Acceptance criteria / proposed work items | 3 / 3 |
| Workbook | [local/workbooks/DF-006.md](local/workbooks/DF-006.md) |

</details>

<details>
<summary><strong>DF-007 · Check out to a locker</strong> — Shopping and orders · Customer · 15 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer, System, Vendor |
| Step actors (DS count) | Customer (12), System (1), Vendor (2) |
| Objective | Check out to a locker. |
| Trigger | Choose Go To Checkout in the shopping cart. |
| Preconditions | The cart contains an item. Locker selection depends on ownership and availability. |
| Scope | Select locker delivery, check a slot, confirm the order and follow the response or transfer-proof branch. |
| Completion condition | The customer sees confirmation, expiry or rejection. On the accepted transfer path the customer submits proof for vendor review. |
| Step IDs (15) | DS-059–DS-069, DS-181, DS-182, DS-209, DS-210 |
| Screens (29) | UI-049–UI-059, UI-065–UI-067, UI-069, UI-072, UI-074, UI-075, UI-077–UI-079, UI-146, UI-158, UI-159, UI-164, UI-174, UI-194, UI-197, UI-198 |
| Rules (27) | DR-055–DR-060, DR-062–DR-068, DR-074, DR-076, DR-079, DR-080, DR-154–DR-157, DR-160, DR-161, DR-187, DR-194–DR-196 |
| Open questions | Q-006, Q-002 |
| Design conflicts | CF-005, CF-018 |
| Blocking decision | No whole-flow block. Branch Q-006: determine fallback when the locker is unavailable. Q-002 governs payment by destination. |
| Upstream / downstream flows | DF-026 / DF-009 |
| Acceptance criteria / proposed work items | 3 / 2 |
| Workbook | [local/workbooks/DF-007.md](local/workbooks/DF-007.md) |

</details>

<details>
<summary><strong>DF-008 · Check out to an address</strong> — Shopping and orders · Customer · 11 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer, System, Vendor |
| Step actors (DS count) | Customer (8), System (1), Vendor (2) |
| Objective | Check out to an address. |
| Trigger | Select Deliver to an Address from the delivery-method sheet. |
| Preconditions | A cart is ready for checkout. The customer can enter an address. |
| Scope | Collect the address, show payment methods and transfer instructions, then review and submit the order. |
| Completion condition | The order awaits a vendor response. The accepted transfer branch shows payment details. Rejection and no-response outcomes appear separately. |
| Step IDs (11) | DS-070–DS-077, DS-181, DS-182, DS-211 |
| Screens (29) | UI-049–UI-051, UI-053–UI-059, UI-065–UI-067, UI-069, UI-072, UI-074, UI-075, UI-077–UI-079, UI-146, UI-154, UI-158, UI-159, UI-164, UI-174, UI-194, UI-197, UI-198 |
| Rules (28) | DR-055–DR-057, DR-059–DR-067, DR-069, DR-074, DR-076, DR-079, DR-080, DR-152–DR-156, DR-160, DR-161, DR-187, DR-194–DR-196 |
| Open questions | Q-002, Q-006 |
| Design conflicts | CF-005, CF-018, CF-019 |
| Blocking decision | No whole-flow block. Branch Q-002: select payment methods and correct the locker wording in address checkout. Q-006 covers Fast Delivery eligibility. |
| Upstream / downstream flows | DF-026 / DF-009 |
| Acceptance criteria / proposed work items | 4 / 2 |
| Workbook | [local/workbooks/DF-008.md](local/workbooks/DF-008.md) |

</details>

<details>
<summary><strong>DF-009 · Process a shop order</strong> — Shopping and orders · Vendor · 22 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Vendor / Vendor, Customer |
| Step actors (DS count) | Vendor (21), Customer → vendor (1) |
| Objective | Process a shop order. |
| Trigger | Open Pending Orders from the vendor dashboard. |
| Preconditions | A customer has submitted a shop order. Proof review requires a transfer receipt. |
| Scope | Review the order, handle rejection or proof review, prepare the order and assign a captain. |
| Completion condition | A rejection reason is sent, replacement proof is requested, or the ready order reaches the captain-assigned state. |
| Step IDs (22) | DS-078–DS-099 |
| Screens (31) | UI-058–UI-079, UI-208, UI-219–UI-225, UI-234 |
| Rules (22) | DR-034, DR-065, DR-070–DR-082, DR-154, DR-156, DR-158–DR-161, DR-189 |
| Open questions | Q-003, Q-002, Q-007, Q-012 |
| Design conflicts | CF-006, CF-007, CF-011, CF-016 |
| Blocking decision | No whole-flow block. Branch Q-003: select the consequence of Reject Payment and Request Re-upload. Q-002 covers cash versus proof. |
| Upstream / downstream flows | DF-007, DF-008 / DF-012, DF-018 |
| Acceptance criteria / proposed work items | 4 / 3 |
| Workbook | [local/workbooks/DF-009.md](local/workbooks/DF-009.md) |

</details>

<details>
<summary><strong>DF-010 · Manage the delivery team</strong> — Delivery operations · Vendor · 7 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Vendor / Vendor |
| Step actors (DS count) | Vendor (7) |
| Objective | Manage the delivery team. |
| Trigger | Open Deliveries on the vendor dashboard. |
| Preconditions | A vendor can access delivery settings or the team roster. |
| Scope | Configure shared-delivery settings or invite a captain by name and mobile number. |
| Completion condition | The invitation branch shows confirmation and a Pending Activation roster entry. The destination after Save Settings is open. |
| Step IDs (7) | DS-100–DS-106 |
| Screens (12) | UI-060, UI-080–UI-085, UI-087–UI-089, UI-092, UI-093 |
| Rules (11) | DR-034, DR-083–DR-086, DR-091, DR-093, DR-162, DR-163, DR-165, DR-166 |
| Open questions | Q-012, Q-007, Q-023 |
| Design conflicts | CF-011, CF-014, CF-016 |
| Blocking decision | No whole-flow block. Branch Q-012: settle matching parameters and availability labels. |
| Upstream / downstream flows | — / DF-011 |
| Acceptance criteria / proposed work items | 3 / 2 |
| Workbook | [local/workbooks/DF-010.md](local/workbooks/DF-010.md) |

</details>

<details>
<summary><strong>DF-011 · Join by vendor invitation</strong> — Delivery operations · Captain · 8 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Captain / Captain |
| Step actors (DS count) | Captain (8) |
| Objective | Join by vendor invitation. |
| Trigger | Open the vendor invitation link. |
| Preconditions | The vendor has registered the invited mobile number. |
| Scope | Walk through verification, password creation, profile details and supporting documents. |
| Completion condition | The captain submits the profile and documents. Activation authority and its timing require a decision. |
| Step IDs (8) | DS-107–DS-114 |
| Screens (13) | UI-082–UI-094 |
| Rules (10) | DR-086, DR-090–DR-095, DR-164–DR-166 |
| Open questions | Q-011, Q-024 |
| Design conflicts | CF-013 |
| Blocking decision | No whole-flow block. Branch Q-011 and Q-024: resolve registered-phone digits versus a resent code and approval after submission. |
| Upstream / downstream flows | DF-010 / — |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-011.md](local/workbooks/DF-011.md) |

</details>

<details>
<summary><strong>DF-012 · Pick up and deliver an order</strong> — Delivery operations · Captain · 18 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Captain / Captain, Vendor, System, Customer |
| Step actors (DS count) | Vendor → captain (1), System (2), Captain (13), Customer → captain (1), Design reference (1) |
| Objective | Pick up and deliver an order. |
| Trigger | Receive a vendor assignment on the captain dashboard. |
| Preconditions | An order is assigned and the applicable pickup credential is available. |
| Scope | Handle shared matching, pickup verification, transit, delivery verification or failure reporting. |
| Completion condition | The delivered dashboard is shown on success. The alternative records the failure reason and acknowledgement in the revised layout. |
| Step IDs (18) | DS-115–DS-129, DS-183, DS-360, DS-361 |
| Screens (17) | UI-094–UI-110 |
| Rules (16) | DR-069, DR-078, DR-092, DR-095–DR-104, DR-167–DR-169 |
| Open questions | Q-004, Q-013 |
| Design conflicts | CF-008, CF-023 |
| Blocking decision | No whole-flow block. Branch Q-004: assign the verification error and distinguish credentials. Q-013 covers the bilingual failure checklist. |
| Upstream / downstream flows | DF-009 / DF-013 |
| Acceptance criteria / proposed work items | 4 / 3 |
| Workbook | [local/workbooks/DF-012.md](local/workbooks/DF-012.md) |

</details>

<details>
<summary><strong>DF-013 · Review history, earnings and profile</strong> — Delivery operations · Captain · 6 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Captain / Captain |
| Step actors (DS count) | Captain (6) |
| Objective | Review history, earnings and profile. |
| Trigger | Open the relevant dashboard tab. |
| Preconditions | Captain can access the dashboard. |
| Scope | Inspect order history, order-level earnings and profile actions. |
| Completion condition | The chosen tab opens and an earnings detail can return to the earnings list. |
| Step IDs (6) | DS-130–DS-135 |
| Screens (5) | UI-094, UI-111–UI-114 |
| Rules (4) | DR-095, DR-104–DR-106 |
| Open questions | Q-018 |
| Design conflicts | — |
| Blocking decision | No whole-flow block. Branch Q-018: confirm the destination of Switch to user account. |
| Upstream / downstream flows | DF-012 / — |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-013.md](local/workbooks/DF-013.md) |

</details>

<details>
<summary><strong>DF-014 · Receive an external delivery</strong> — Lockers and parcels · Locker owner · 19 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Locker owner / Locker owner, External driver, System |
| Step actors (DS count) | Locker owner (8), External driver (10), System (1) |
| Objective | Receive an external delivery. |
| Trigger | Reserve a locker for a new incoming order. |
| Preconditions | Owner has a smart locker. The driver is external to the app. |
| Scope | Reserve space, share order credentials, verify driver entry and guide deposit with a separate locker OTP. |
| Completion condition | The driver reaches the deposit completion state. The design describes an owner notification and collection. |
| Step IDs (19) | DS-136–DS-148, DS-187–DS-189, DS-229–DS-231 |
| Screens (27) | UI-115–UI-127, UI-132–UI-134, UI-148, UI-185, UI-186, UI-249, UI-254–UI-260 |
| Rules (23) | DR-107–DR-119, DR-125, DR-170–DR-176, DR-188, DR-190 |
| Open questions | Q-004, Q-005, Q-020 |
| Design conflicts | CF-010, CF-015 |
| Blocking decision | No whole-flow block. Branch Q-004 and Q-005: settle credential issuer and door authority. Q-020 covers notification versus completion screen. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 4 / 3 |
| Workbook | [local/workbooks/DF-014.md](local/workbooks/DF-014.md) |

</details>

<details>
<summary><strong>DF-015 · Schedule a locker-to-locker dispatch</strong> — Lockers and parcels · Sender · 14 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Sender / Sender |
| Step actors (DS count) | Sender (14) |
| Objective | Schedule a locker-to-locker dispatch. |
| Trigger | Select Start Now and look up the recipient by mobile. |
| Preconditions | The pictured four-step route uses a registered recipient with a locker. |
| Scope | Enter parcel details, check both lockers, review, deposit and record placement. |
| Completion condition | Sender confirms placement in the sender locker. A missing hardware mapping has its own error state. |
| Step IDs (14) | DS-149–DS-155, DS-232–DS-238 |
| Screens (17) | UI-115, UI-128–UI-134, UI-185, UI-186, UI-249, UI-255–UI-260 |
| Rules (15) | DR-107, DR-120–DR-125, DR-127, DR-128, DR-177–DR-182 |
| Open questions | Q-006, Q-005 |
| Design conflicts | CF-009, CF-024 |
| Blocking decision | No whole-flow block. Branch Q-006: choose routes for recipients without a locker. Q-005 covers deposit evidence. |
| Upstream / downstream flows | — / DF-016 |
| Acceptance criteria / proposed work items | 4 / 2 |
| Workbook | [local/workbooks/DF-015.md](local/workbooks/DF-015.md) |

</details>

<details>
<summary><strong>DF-016 · Move a parcel between lockers</strong> — Lockers and parcels · External driver · 14 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | External driver / External driver, System |
| Step actors (DS count) | External driver (13), System (1) |
| Objective | Move a parcel between lockers. |
| Trigger | Scan the sender’s dispatch QR. |
| Preconditions | Sender has deposited the parcel. An order code and access to the two lockers are needed for the depicted path. |
| Scope | Verify the order, navigate to pickup, collect from the sender locker and deposit at the recipient locker. |
| Completion condition | After deposit, Done leads to a delivered-notification placeholder. |
| Step IDs (14) | DS-156–DS-169 |
| Screens (14) | UI-115, UI-117–UI-119, UI-121, UI-124–UI-126, UI-135–UI-140 |
| Rules (9) | DR-111–DR-114, DR-116, DR-117, DR-126, DR-172, DR-173 |
| Open questions | Q-004, Q-005 |
| Design conflicts | CF-010, CF-015 |
| Blocking decision | No whole-flow block. Branch Q-004 and Q-005: specify credential renewal and proof for each door. |
| Upstream / downstream flows | DF-015 / — |
| Acceptance criteria / proposed work items | 4 / 2 |
| Workbook | [local/workbooks/DF-016.md](local/workbooks/DF-016.md) |

</details>

<details>
<summary><strong>DF-017 · Route a dispatch by recipient status</strong> — Lockers and parcels · Sender · 5 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Sender / Sender, System |
| Step actors (DS count) | Sender (4), System (1) |
| Objective | Route a dispatch by recipient status. |
| Trigger | Search for the recipient’s phone number. |
| Preconditions | Lookup can return registered with locker, registered without locker or unregistered. |
| Scope | Implement the selected recipient-routing design, including the stop message and the destination choice. |
| Completion condition | The unregistered path stops with a message. Eligible paths reach review and send. |
| Step IDs (5) | DS-170–DS-173, DS-186 |
| Screens (4) | UI-129, UI-130, UI-141, UI-262 |
| Rules (5) | DR-127, DR-128, DR-179–DR-181 |
| Open questions | Q-006 |
| Design conflicts | CF-009, CF-024 |
| Blocking decision | **Whole flow blocked.** Whole flow Q-006: select the applicable dispatch board and field order before assigning the revised wizard for implementation. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-017.md](local/workbooks/DF-017.md) |

</details>

<details>
<summary><strong>DF-018 · Change an assigned captain</strong> — Delivery operations · Vendor · 5 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Vendor / Vendor |
| Step actors (DS count) | Vendor (5) |
| Objective | Change an assigned captain. |
| Trigger | Open the actions on an assigned order. |
| Preconditions | The order already has a captain. |
| Scope | Keep or unassign the current captain, choose a replacement, or open the contact action. |
| Completion condition | Keep returns to the assigned order. Change reaches the selection and assignment state. Contact opens a Call/Cancel sheet. |
| Step IDs (5) | DS-174–DS-178 |
| Screens (7) | UI-079, UI-142–UI-145, UI-153, UI-263 |
| Rules (5) | DR-081, DR-082, DR-087–DR-089 |
| Open questions | Q-012 |
| Design conflicts | CF-016 |
| Blocking decision | No whole-flow block. Branch Q-012: decide availability and reassignment eligibility. |
| Upstream / downstream flows | DF-009 / — |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-018.md](local/workbooks/DF-018.md) |

</details>

<details>
<summary><strong>DF-019 · Handle a pending locker purchase</strong> — Lockers and parcels · Customer · 2 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer |
| Step actors (DS count) | Customer (2) |
| Objective | Handle a pending locker purchase. |
| Trigger | Choose Buy Your Locker from Home. |
| Preconditions | A previous locker purchase request is awaiting approval. |
| Scope | Show the existing-request prompt and its two choices. |
| Completion condition | Customer can select Buy Another Locker or View Previous Request. The two destination screens are unverified. |
| Step IDs (2) | DS-179, DS-180 |
| Screens (2) | UI-001, UI-002 |
| Rules (2) | DR-001, DR-003 |
| Open questions | Q-014 |
| Design conflicts | — |
| Blocking decision | No whole-flow block. Branch Q-014: decide repeat-purchase and previous-request behavior. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 2 / 0 |
| Workbook | [local/workbooks/DF-019.md](local/workbooks/DF-019.md) |

</details>

<details>
<summary><strong>DF-020 · Send or receive a gift</strong> — Gifts · Gift sender · 15 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Gift sender / Gift sender, Gift recipient, System |
| Step actors (DS count) | Gift recipient (1), Gift sender (13), System (1) |
| Objective | Send or receive a gift. |
| Trigger | Choose Send As Gift, or open My Gifts as a recipient. |
| Preconditions | Sending requires a recipient lookup. The pictured locker delivery path requires an eligible recipient. |
| Scope | Handle gift origin, lookup, checkout or locker deposit, and the received-gift entry point. |
| Completion condition | A sender reaches place-order confirmation or deposit instructions. A received gift is shown to the recipient. |
| Step IDs (15) | DS-190–DS-194, DS-213–DS-222 |
| Screens (23) | UI-049, UI-149, UI-169, UI-171, UI-172, UI-175, UI-178, UI-179, UI-202–UI-206, UI-218, UI-236–UI-243, UI-250 |
| Rules (6) | DR-130, DR-184–DR-186, DR-197, DR-198 |
| Open questions | Q-006, Q-002 |
| Design conflicts | CF-020 |
| Blocking decision | No whole-flow block. Branch Q-006: specify recipient eligibility and alternate delivery routes. Q-002 covers store-gift payment. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 4 / 3 |
| Workbook | [local/workbooks/DF-020.md](local/workbooks/DF-020.md) |

</details>

<details>
<summary><strong>DF-021 · Manage and share locker access</strong> — Lockers and parcels · Locker owner · 2 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Locker owner / Locker owner |
| Step actors (DS count) | Locker owner (2) |
| Objective | Manage and share locker access. |
| Trigger | Open My Lockers. |
| Preconditions | An owner has a locker and the delegate’s phone number when sharing. |
| Scope | Present locker status and implement the approved door or full-access sharing behavior. |
| Completion condition | Owner can choose a phone recipient and the intended access level described in help. |
| Step IDs (2) | DS-195, DS-196 |
| Screens (2) | UI-147, UI-214 |
| Rules (2) | DR-129, DR-183 |
| Open questions | Q-005, Q-004 |
| Design conflicts | CF-010 |
| Blocking decision | **Whole flow blocked.** Whole flow Q-005: authorize door-level and full-access grants, enforcement and revocation before assigning live access. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 2 / 0 |
| Workbook | [local/workbooks/DF-021.md](local/workbooks/DF-021.md) |

</details>

<details>
<summary><strong>DF-022 · Contact a vendor about a completed order</strong> — Shopping and orders · Customer · 2 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer |
| Step actors (DS count) | Customer (2) |
| Objective | Contact a vendor about a completed order. |
| Trigger | Choose Request Return or Exchange on a completed order. |
| Preconditions | The customer is viewing an order marked completed. |
| Scope | Expose vendor contact options for return or exchange. |
| Completion condition | Customer reaches phone or WhatsApp contact information. |
| Step IDs (2) | DS-197, DS-248 |
| Screens (4) | UI-027, UI-156, UI-166, UI-201 |
| Rules (1) | DR-029 |
| Open questions | Q-008 |
| Design conflicts | CF-017 |
| Blocking decision | No whole-flow block. Branch Q-008: decide ownership of the subsequent return or refund. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 2 / 0 |
| Workbook | [local/workbooks/DF-022.md](local/workbooks/DF-022.md) |

</details>

<details>
<summary><strong>DF-024 · Sign in or recover an account</strong> — Account and onboarding · Customer · 4 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer |
| Step actors (DS count) | Customer (4) |
| Objective | Sign in or recover an account. |
| Trigger | Open Welcome Back. |
| Preconditions | Existing customer has a registered mobile number for recovery. New accounts use the sign-up branch. |
| Scope | Present mobile sign-in, registration fields and SMS password recovery. |
| Completion condition | The customer reaches the applicable sign-in, reset or registration form. Authentication success and error routing need confirmation. |
| Step IDs (4) | DS-198–DS-201 |
| Screens (5) | UI-160, UI-161, UI-163, UI-187, UI-188 |
| Rules (3) | DR-191–DR-193 |
| Open questions | Q-011 |
| Design conflicts | — |
| Blocking decision | No whole-flow block. Branch Q-011: decide verification and error handling. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-024.md](local/workbooks/DF-024.md) |

</details>

<details>
<summary><strong>DF-025 · Explore the introductory slides</strong> — Account and onboarding · Customer · 4 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer |
| Step actors (DS count) | Customer (4) |
| Objective | Explore the introductory slides. |
| Trigger | Open the new-user introduction. |
| Preconditions | The introduction is visible. |
| Scope | Navigate locker, gift and shopping slides with their pictured controls. |
| Completion condition | The final slide offers Done. The destination after exit is unverified. |
| Step IDs (4) | DS-202–DS-205 |
| Screens (4) | UI-167, UI-168, UI-170, UI-191 |
| Rules (0) | — |
| Open questions | Q-018 |
| Design conflicts | — |
| Blocking decision | No whole-flow block. Branch Q-018: decide first-run entry and the destination after Skip or Done. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-025.md](local/workbooks/DF-025.md) |

</details>

<details>
<summary><strong>DF-026 · Browse a store and add to cart</strong> — Shopping and orders · Customer · 4 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer |
| Step actors (DS count) | Customer (4) |
| Objective | Browse a store and add to cart. |
| Trigger | Open a store from Smart Shops. |
| Preconditions | A store has products to browse. |
| Scope | Show product details and variants, present the reel caption and add the selected product to the cart. |
| Completion condition | Customer can review the selected item in My Cart. |
| Step IDs (4) | DS-206–DS-208, DS-212 |
| Screens (10) | UI-158, UI-159, UI-164, UI-174, UI-177, UI-194, UI-197–UI-199, UI-216 |
| Rules (4) | DR-187, DR-194–DR-196 |
| Open questions | Q-006 |
| Design conflicts | CF-018 |
| Blocking decision | No whole-flow block. Downstream checkout Q-006: decide locker eligibility. Store browsing and adding to the cart can be assigned now. |
| Upstream / downstream flows | — / DF-007, DF-008 |
| Acceptance criteria / proposed work items | 3 / 0 |
| Workbook | [local/workbooks/DF-026.md](local/workbooks/DF-026.md) |

</details>

<details>
<summary><strong>DF-027 · Buy, schedule and track a locker</strong> — Lockers and parcels · Customer · 6 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer / Customer, Operations reviewer |
| Step actors (DS count) | Customer (5), Operations reviewer (1) |
| Objective | Buy, schedule and track a locker. |
| Trigger | Select Buy Your Locker. |
| Preconditions | Customer can select a locker, installation location and available slot. Tracking requires an existing purchase. |
| Scope | Review the installation and payment method, submit the reservation and inspect order-to-activation progress. |
| Completion condition | The reservation reaches confirmation. Tracking shows progress through the final operations stage. |
| Step IDs (6) | DS-223–DS-228 |
| Screens (9) | UI-182–UI-184, UI-195, UI-210, UI-211, UI-226, UI-248, UI-251 |
| Rules (2) | DR-199, DR-206 |
| Open questions | Q-014, Q-002 |
| Design conflicts | CF-019 |
| Blocking decision | No whole-flow block. Branch Q-014: assign delivery confirmation and activation authority. Q-002 covers locker payment methods. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 3 / 2 |
| Workbook | [local/workbooks/DF-027.md](local/workbooks/DF-027.md) |

</details>

<details>
<summary><strong>DF-028 · Register a shop and manage its catalogue</strong> — Merchant tools · Vendor · 10 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Vendor / Vendor, Vendor applicant |
| Step actors (DS count) | Vendor applicant (3), Vendor (7) |
| Objective | Register a shop and manage its catalogue. |
| Trigger | Select Become a Vendor, Add Product or category editing. |
| Preconditions | Registration is for an applicant. Catalogue maintenance assumes access to the shop menu. |
| Scope | Submit shop details and documents, create a product with variants and images, or manage a category. |
| Completion condition | Application shows under review, product creation is offered, or category deletion reaches its confirmation state. |
| Step IDs (10) | DS-239–DS-247, DS-365 |
| Screens (15) | UI-180, UI-181, UI-189, UI-190, UI-209, UI-227–UI-233, UI-235, UI-244, UI-253 |
| Rules (5) | DR-200, DR-201, DR-205, DR-207, DR-208 |
| Open questions | Q-011, Q-016 |
| Design conflicts | — |
| Blocking decision | No whole-flow block. Branch Q-011: decide registration approval. Q-016 covers category fields and deletion policy. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 3 / 3 |
| Workbook | [local/workbooks/DF-028.md](local/workbooks/DF-028.md) |

</details>

<details>
<summary><strong>DF-029 · Apply for AI Reels</strong> — Merchant tools · Vendor · 1 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Vendor / Vendor |
| Step actors (DS count) | Vendor (1) |
| Objective | Apply for AI Reels. |
| Trigger | Open the AI Reels promotion and choose Apply. |
| Preconditions | Vendor can access the promotion. |
| Scope | Present the application action and review acknowledgement. |
| Completion condition | The application-under-review confirmation is visible. |
| Step IDs (1) | DS-249 |
| Screens (2) | UI-212, UI-213 |
| Rules (1) | DR-202 |
| Open questions | Q-018 |
| Design conflicts | — |
| Blocking decision | No whole-flow block. After submission Q-018: identify the reviewer and how the vendor receives a decision. The application and acknowledgement can be assigned now. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 1 / 0 |
| Workbook | [local/workbooks/DF-029.md](local/workbooks/DF-029.md) |

</details>

<details>
<summary><strong>DF-031 · Open account settings or contact support</strong> — Account and onboarding · Customer or vendor · 3 DS</summary>

| Attribute | Ticket content (verbatim or derived from the ticket) |
|---|---|
| Assignee field | Unassigned |
| Primary actor / all actors | Customer or vendor / Customer, Vendor |
| Step actors (DS count) | Customer or vendor (3) |
| Objective | Open account settings or contact support. |
| Trigger | Open locker status and issues or account settings. |
| Preconditions | Customer or vendor can reach the relevant settings entry. |
| Scope | Show issue/contact options and account preferences or role switching. |
| Completion condition | Phone or WhatsApp support is offered, or the user sees the requested account action. |
| Step IDs (3) | DS-362–DS-364 |
| Screens (5) | UI-196, UI-235, UI-246, UI-247, UI-252 |
| Rules (2) | DR-203, DR-204 |
| Open questions | Q-018 |
| Design conflicts | — |
| Blocking decision | No whole-flow block. Branch Q-018: settle support ownership and role-switch routing. |
| Upstream / downstream flows | — / — |
| Acceptance criteria / proposed work items | 2 / 0 |
| Workbook | [local/workbooks/DF-031.md](local/workbooks/DF-031.md) |

</details>

## 19. Assigned Flow Breakdown

The per-flow breakdown is not duplicated here. It is held where each part is maintained and checked:

| Field | Where |
|---|---|
| Flow ID, official title, domain, primary actor, assignment source and date | [SCOPE.md](SCOPE.md#confirmed-review-scope) |
| Steps, screens, rules, Q, CF, decision items, ticket assignee | [FLOWS.md](FLOWS.md#available-flows) |
| Upstream and downstream dependencies, blocking decisions | [FLOWS.md](FLOWS.md#dependencies), [SCOPE.md](SCOPE.md#review-tracker) |
| Business objective, actors, entry point, source modules, gaps | [TRACEABILITY.md](TRACEABILITY.md) and [review_matrix.csv](review_matrix.csv) |
| Review status, progress, approval and submission | [SCOPE.md](SCOPE.md#review-tracker) |
| Sprint, complexity and runtime prerequisites | [PLAN.md](PLAN.md) and [Section 27.3](#273-flow-specific-resources) |

## 20. Cross-Flow Dependencies

The 29 tickets declare 16 upstream-to-downstream links. Every link is reciprocal: the upstream ticket names the downstream flow in its handoffs. The set matches the *Journey overview* diagram in BUSINESS_FLOWS.md. DF-017 is an **alternative** to DF-015 (a different dispatch wizard), not a dependency. Implementation dependencies found in the source are kept separate, in [TRACEABILITY.md](TRACEABILITY.md#implementation-dependencies); the combined analysis is in [PLAN.md](PLAN.md#1-dependency-and-complexity-analysis).

```mermaid
flowchart LR
  subgraph SS["Scheduled services"]
    DF004["DF-004 Offer breakfast"] --> DF001["DF-001 Breakfast request"]
    DF005["DF-005 Offer dry clean"] --> DF002["DF-002 Dry-clean request"]
    DF001 --> DF003["DF-003 Manage subscriptions"]
    DF002 --> DF003
    DF001 --> DF006["DF-006 Vendor service requests"]
    DF002 --> DF006
    DF003 --> DF006
  end
  subgraph SO["Shopping, orders and delivery"]
    DF026["DF-026 Browse and add to cart"] --> DF007["DF-007 Locker checkout"]
    DF026 --> DF008["DF-008 Address checkout"]
    DF007 --> DF009["DF-009 Process shop order"]
    DF008 --> DF009
    DF009 --> DF012["DF-012 Pick up and deliver"]
    DF009 --> DF018["DF-018 Change captain"]
    DF012 --> DF013["DF-013 Captain history"]
    DF010["DF-010 Delivery team"] --> DF011["DF-011 Captain invitation"]
  end
  subgraph LP["Lockers and parcels"]
    DF015["DF-015 Schedule dispatch"] --> DF016["DF-016 Move parcel"]
    DF017["DF-017 Route by recipient status"] -. "alternative wizard" .-> DF015
  end
```

**Flows with no declared flow-level dependency:** DF-014, DF-019, DF-020, DF-021, DF-022, DF-024, DF-025, DF-027, DF-028, DF-029, DF-031.

**Shared decision hubs.** These questions recur across flows, so one answer affects several reviews. Q-006 (delivery and gift routes) is linked to 7 flows, Q-009 (plans) to 6, and Q-002 (payment methods) to 5. Q-003 (payment-proof verification), Q-004 (credentials), Q-005 (door authority), Q-008 (cancellation and refunds) and Q-018 (navigation and ownership) are linked to 4 flows each.

**Shared steps.** DS-181 and DS-182 (browse reels → cart) belong to both DF-007 and DF-008. The step anchors are flow-qualified (`ds-181-in-df-007`).

**Dependency layers (for planning only):**

| Layer | Flows |
|---|---|
| 0 — no upstream flow | DF-004, DF-005, DF-010, DF-014, DF-015, DF-017, DF-019, DF-020, DF-021, DF-022, DF-024, DF-025, DF-026, DF-027, DF-028, DF-029, DF-031 |
| 1 | DF-001, DF-002, DF-007, DF-008, DF-011, DF-016 |
| 2 | DF-003, DF-009 |
| 3 | DF-006, DF-012, DF-018 |
| 4 | DF-013 |

## 21. Business Rules and Design Evidence

| Rule attribute | Distribution (214 rules) |
|---|---|
| Approval state | 214 *Approval pending* |
| Evidence basis | 114 *Explicit design text* · 92 *Depicted example* · 8 *Uncertain interpretation* |
| Category | 117 *UI presentation* · 94 *Business policy* · 3 *Policy described in design* |
| Business area | Scheduled services 67 · Shopping and orders 44 · Lockers and parcels 42 · Delivery operations 32 · Vendor banking 12 · Merchant tools 6 · Gifts 6 · Account and onboarding 5 |
| Not linked to any flow | 11 (all Vendor banking) |

**How to read rule evidence.** *Explicit design text* is written copy or an annotation. A *depicted example* is a particular screen, value or control and may be mock data (see CF-014). *Uncertain interpretation* marks a disputed implication. BUSINESS_RULES.md also notes that server-side validation and physical device behaviour need a separate contract. Rules therefore describe the **design**, not the backend contract or locker firmware behaviour.

**Design sources.** Two Figma files are referenced (one *Design* file and one *Sites* file), with 450 distinct node IDs across the handoff. Figma is unavailable to this engagement (D06): node references are kept, and no visual equivalence is claimed. The explorer data identifies prototype bindings for both files (DF-023, DF-030). Q-029 and Q-030 ask for protected annotations and unresolved arrow endpoints, which indicates that some design intent is still missing from the handoff.

<details>
<summary><strong>Open questions (Q-001 to Q-030) and linked flows</strong></summary>

| ID | Question (abridged) | Linked flows |
|---|---|---|
| Q-001 | Which native revision, languages and journeys constitute the first release? Which reference boards, annotations and inherited screenshot states have approval? | — (not linked to a flow) |
| Q-002 | For each order type and destination, which payment methods are available, when is money due and which human or external evidence makes it paid? | DF-007, DF-008, DF-009, DF-020, DF-027 |
| Q-003 | Who verifies payment proof, may reject it or request replacement, and which state, retry, notification and preparation transition follows each outcome? | DF-001, DF-002, DF-006, DF-009 |
| Q-004 | Who can issue, share, regenerate or invalidate each order QR, order security code, delivery PIN and locker OTP? Specify expiry, recipient, retry limits and reassignment. | DF-012, DF-014, DF-016, DF-021 |
| Q-005 | Which locker owners, delegates, external drivers and captains may see, reserve or open which doors? Which proof confirms deposit, collection and transfer? | DF-014, DF-015, DF-016, DF-021 |
| Q-006 | Which delivery and gift routes apply to each product, registration status and locker ownership state? What is the approved fallback when a locker is unavailable? | DF-001, DF-007, DF-008, DF-015, DF-017, DF-020, DF-026 |
| Q-007 | What is the canonical order state machine, including expiry, cash collection, failed handoff, returns, cancellation and the authorized actor for each change? | DF-009, DF-010 |
| Q-008 | Which cancellation and refund rules apply before approval, before payment and during an active subscription? Who approves and communicates each decision? | DF-001, DF-003, DF-006, DF-022 |
| Q-009 | Which service plans, durations, remaining-balance units and pause/resume rules should customers buy and vendors configure? | DF-001, DF-002, DF-003, DF-004, DF-005, DF-006 |
| Q-010 | What capacity applies per service, slot or day? Who chooses return times, reserves capacity and handles edits affecting existing subscriptions? | DF-002, DF-004, DF-005 |
| Q-011 | What are the eligibility, invitation, verification and document-review policies for vendors and captains? | DF-011, DF-024, DF-028 |
| Q-012 | Who may assign or replace a captain, enable shared delivery and determine radius, time window and status meanings? | DF-009, DF-010, DF-018 |
| Q-013 | What must a captain do before declaring delivery failure? Which reason codes and escalation steps apply in each language? | DF-012 |
| Q-014 | Who approves purchase, installation, delivery and activation of lockers? What can a customer do while a purchase is pending? | DF-019, DF-027 |
| Q-015 | Who owns store policies, liability wording, notices and consent? Which policy version and action constitute acceptance? | DF-001 |
| Q-016 | Which catalogue fields, prices, paid extras and category deletion rules apply by product or service? Who can change them? | DF-028 |
| Q-017 | Which bank identifiers, validation checks and supported banks must the vendor supply, and who accepts those details? | — (not linked to a flow) |
| Q-018 | Which navigation entries, promotion and support features are in scope, and which role owns their operation? | DF-013, DF-025, DF-029, DF-031 |
| Q-019 | Supply the approved screen and wording for each proof decision, payment status, confirmation action and placeholder value. | — (not linked to a flow) |
| Q-020 | Show the approved sequence and visual states for dispatch, driver verification, door opening, deposit proof and completion notification, including each failure. | DF-014 |
| Q-021 | Identify the approved plan vocabulary, balance units, capacity helper text and editable schedule in both languages. | — (not linked to a flow) |
| Q-022 | Specify selected, disabled, loading, error and empty states, overlay boundaries and control destinations on the unresolved boards. | — (not linked to a flow) |
| Q-023 | Align Arabic and English copy, mock values, status labels, tabs and entity names. identify deliberate language-specific variants. | DF-004, DF-010 |
| Q-024 | Define invitations, masking, timers, password fields, document errors and registration completion feedback. | DF-011 |
| Q-025 | Which system owns authoritative payment, reservation, order and locker transitions, retries and proof of completion? | — (not linked to a flow) |
| Q-026 | Distinguish UI-only access messages from identity checks, server authorization, credential lifecycle and physical device acknowledgements. | — (not linked to a flow) |
| Q-027 | How should support, provider, map, bank and notification dependencies expose failure, recovery and duplicate events? | — (not linked to a flow) |
| Q-028 | Provide version-pinned, approved files or a signed release baseline and decisions identifying applicable variants. | — (not linked to a flow) |
| Q-029 | Provide protected annotations, comments or their authorized export; supply Fable’s optional raw evidence folder if available. | — (not linked to a flow) |
| Q-030 | Provide the unresolved arrow endpoints, authored click destinations, full composite frames and targeted original renders for the remaining unrendered controls. | — (not linked to a flow) |

Q-019 to Q-024 and Q-028 to Q-030 request approved artefacts or specifications (screens, states, copy, version-pinned files, annotations). Q-025 to Q-027 ask which system owns authoritative transitions and how failures and identity checks are handled. Q-001 (release scope) and Q-017 (vendor banking) are not linked to any flow.

</details>

<details>
<summary><strong>Design conflicts (CF-001 to CF-025), governing questions and linked flows</strong></summary>

| ID | Conflict (abridged) | Governing Q | Linked flows |
|---|---|---|---|
| CF-001 | Plan vocabulary differs everywhere: customer breakfast set-up "One-Time / 2 Weeks / Full Month" (with "One-Time" captioned "Try the service for… | Q-009 | DF-001, DF-002, DF-004, DF-005, DF-006 |
| CF-002 | Remaining balance shown as "5 days left / 1 Week" versus "5 Packages / 1 Package" | Q-009 | DF-003 |
| CF-003 | Badge "Cancel Anytime" versus a cancellation that must be sent to the vendor for approval, versus a vendor Cancel Requests tab with no… | Q-008 | DF-001, DF-003, DF-006 |
| CF-004 | "Payment Proof — Approval Need" appears on a request still Pending Approval, although payment is requested only after approval | Q-003 | DF-001, DF-002, DF-006 |
| CF-005 | Locker checkout shows "Payment Method: Online Payment", the confirmation picture shows "Cash on delivery", and the payment-method screen is drawn… | Q-002 | DF-007, DF-008 |
| CF-006 | Vendor order detail shows Payment Method "Cash" while waiting for and reviewing a payment proof | Q-002 | DF-009 |
| CF-007 | Re-upload pop-up ends in "Submit". the full-length variant ends in "Reject Payment" | Q-003 | DF-009 |
| CF-008 | Three versions of Failed to Deliver. the Arabic revision lists seven reasons, the English revision five | Q-013 | DF-012 |
| CF-009 | Dispatch wizard has four steps on the screenshots and six in the journey diagram, which also adds a destination choice. step-2 field is "Order… | Q-006 | DF-015, DF-017 |
| CF-010 | Who supplies the driver's code: "shared by the order owner" (screen), "gets from vendor" (note), "a link containing a verification code" (earlier… | Q-004 | DF-014, DF-016, DF-021 |
| CF-011 | Vendor dashboard counter "Packaging Orders" versus "Preparing Orders". three bottom tabs versus four. Assign Captain shows a different tab bar… | Q-007 | DF-009, DF-010 |
| CF-012 | Heading "Capacity per Day" with helper "Per individual time slot" | Q-010 | DF-004, DF-005 |
| CF-013 | Captain step 1 asks for "the last 4 digits of the mobile number registered by your vendor" yet offers "Didn't receive the code? resend in 00:45" | Q-011 | DF-011 |
| CF-014 | Mock leftovers: JOD / JD / PKR in one cart. "IOD 20.00". account name "Istanbul Bites" under vendor "Amman Food". breakfast Create Package filled… | Q-023 | DF-004, DF-010 |
| CF-015 | "Delivery Completed!" is drawn as a screen. the note beside it says it must not be a screen | Q-005 | DF-014, DF-016 |
| CF-016 | Captain availability words: "online / Busy / Offline / waiting for shared order" in the team list, "Available / Busy / Offline" in the assign list | Q-012 | DF-009, DF-010, DF-018 |
| CF-017 | Dashboard counts "Returned" and "Cancelled" orders, but the only return path shown is "contact the vendor directly" | Q-008 | DF-003, DF-022 |
| CF-018 | When a shop locker is unavailable, one cart blocks purchase and another offers Fast Delivery. The delivery sheet offers an address path. The… | Q-006 | DF-001, DF-007, DF-008, DF-026 |
| CF-019 | The locker purchase review offers CliQ and Visa. The shop checkout offers cash or CliQ / bank transfer. Which methods apply to each product? | Q-002 | DF-008, DF-027 |
| CF-020 | Gift lookup calls for an active recipient locker. The parcel dispatch board also supports a recipient address. Decide whether any address route… | Q-006 | DF-020 |
| CF-021 | The Arabic dry-clean instructions say the vendor sets the return time. The English instructions omit that qualification. | Q-010 | DF-002, DF-005 |
| CF-022 | The Sites note identifies inherited screens. The Design file also contains alternative editable screens and reference boards. The approved release… | Q-028 | — |
| CF-023 | The inline verification message can be read as a pickup failure or a delivery-PIN failure. The message itself does not identify the trigger. | Q-004 | DF-012 |
| CF-024 | For a registered recipient without a locker, UI-262 collects the address before parcel details. UI-141 collects parcel details first. | Q-006 | DF-015, DF-017 |
| CF-025 | The bank board specifies field checks, loading, retry and saved states. The responsible verifier, bank list and country-specific policy require a… | Q-017 | — |

</details>

## 22. APK and Source Code Baselines

### 22.1 Runtime reference: release APK

| Attribute | Verified value | Method |
|---|---|---|
| File | `local/originals/alababee-1.0.0-19-release.apk`, 158,654,558 bytes, 1,225 ZIP entries | `stat`, `zipinfo` |
| SHA-256 | `2e09d6a83dca5a6f3785f4fce8f06e09a212bcd99de16244dabf8a9554057f81` | `sha256sum`; matches `references.json` |
| Package / label | `alababee.app` / `3lababee` | Binary `AndroidManifest.xml` decoded |
| versionName / versionCode | `1.0.0` / `19` | Manifest |
| SDK levels | minSdk 24, targetSdk 36, compileSdk 36 | Manifest |
| Signing | APK Signature Scheme **v2 only** (no v1 JAR signature, no v3 block). Self-signed certificate `CN=Alababee Upload, O=Alababee`, valid 2026-10-25 to 2054-03-12, certificate SHA-256 `03c71d847d69f492…c5d86fb`. Not the Android debug key. | APK Signing Block parsed |
| Native ABIs | `arm64-v8a`, `armeabi-v7a`, `x86_64` (Flutter AOT `libapp.so` per ABI) | Archive listing |
| Build tooling | Gradle 8.12, Kotlin Gradle plugin 2.3.10, Java source/target 11 | `kotlin-tooling-metadata.json` |
| Notable manifest flags | `usesCleartextTraffic=true`, `requestLegacyExternalStorage=true`; permissions include camera, fine and coarse location, biometrics, notifications and legacy external storage | Manifest |
| Deep links | `alababee://` and `3lababee://` (product, captain, dispatch); `https://3lababee.com` (`/activate`, `/dispatch`, `/d/`); a raw IPv4 host on port 32080 over **http and https** (`/app/product`, `/activate`, `/dispatch`, `/d/`) | Manifest |

**Phase 2.** The APK is the approved runtime baseline (D07). It was installed unchanged on the dedicated emulator and launched in network isolation on 2026-12-23. The installed package reports `alababee.app`, label *3lababee*, versionName 1.0.0 and versionCode 19 ([Section 27.5](#275-android-emulator-baseline)). Approval as a review baseline is not proof of deployment equivalence.

### 22.2 Implementation reference: Flutter source

| Attribute | Value | Evidence |
|---|---|---|
| Package and version | `alababee`, `version: 1.0.0+16` | `pubspec.yaml:8` |
| Android version source | `versionCode = flutter.versionCode`, `versionName = flutter.versionName`; no override, no flavors | `android/app/build.gradle.kts:37-38` |
| Build-number mechanism | No CI configuration, no `--build-number` usage in scripts or docs; `android/local.properties` absent | Repository search |
| Release signing | Requires `android/key.properties`; only `key.properties.example` exists, and a guard task blocks release builds without it | `build.gradle.kts:13-18, 41-54, 67-76` |
| Toolchain constraint | Flutter ≥ 3.38.4, Dart ≥ 3.10.3; project created on the `stable` channel | `pubspec.lock`, `.metadata` |
| Provenance | No Git metadata; folder name suggests a snapshot from 2026-10-25; file timestamps run 2026-11-01 to 2026-12-21 | Archive timestamps |

### 22.3 Correspondence assessment

| Evidence | Result | Weight |
|---|---|---|
| Application ID | `alababee.app` in both | Necessary, not sufficient |
| Compiled Dart libraries | All 1,173 `package:alababee/…` library URIs in the arm64 AOT snapshot exist as source paths; **0** libraries are absent from the source | Strong for structure, not for content |
| Source files without a compiled URI | 62 (for example constant-only files such as `keys.dart` and `routes.dart`, which AOT compilation can fold away) | Inconclusive |
| Bundled app assets | All **326** app assets in the APK are **byte-identical** to `assets/` in the source; none missing, none extra | Strong for assets |
| Deep-link declarations | Identical to the source `AndroidManifest.xml`; the only extra APK entries come from Firebase Auth library manifests | Supporting |
| Gradle version | 8.12 in the APK metadata and in the source's `android/.gradle/8.12` cache | Supporting |
| versionCode | 19 in the APK vs `+16` in `pubspec.yaml` | **Unexplained** |
| String-literal sampling | Inconclusive (comment text and AOT string encoding confound the test) | None |

**Conclusion.** The APK is structurally consistent with this source snapshot, but **code equivalence is not established**. Three explanations fit the evidence, and none is verified:

1. The APK was built from this code with `flutter build apk --build-number=19`.
2. It was built from a different revision whose `pubspec.yaml` declared `+19`.
3. It was built with Gradle directly, using a `local.properties` left over from another build.

Distinguishing them requires the build log or CI record, or a reproducible build with the same toolchain whose `libapp.so` is compared. Until then, build 19 is the runtime reference, the source is the implementation reference, and any divergence is recorded as such. Mahmoud accepted this position as decision D07 (2026-12-23).

### 22.4 Backend and CMS baselines

| Snapshot | Declared version | Provenance | Observation |
|---|---|---|---|
| Backend `3lababee-new/` | No application version. Group `org.dsoft`, description "koora", both inherited from another project. | Timestamps 2026-10-25 to 2026-12-21; no Git metadata | The deployed backend version used by build 19 is unknown |
| CMS `3lababee-cms-portal-only/` | `3lababee-admin` 0.1.0 | All files stamped 2026-04-13 | About eight months older than the other snapshots. Confirmed by Mahmoud as the CMS review baseline (D08); the age is kept as metadata, not treated as a blocker. |

## 23. Known Reference Discrepancies

### 23.1 Reference and documentation discrepancies

| ID | Discrepancy | Evidence | Handling |
|---|---|---|---|
| RD-01 | The expectation that *Team reviews* identifies assigned flows is not supported | All 29 tickets `Unassigned`; no assignment model in the explorer | **Resolved in Phase 2:** direct owner instruction (D01); [SCOPE.md](SCOPE.md) |
| RD-02 | APK versionCode 19 vs source `+16` | [Section 22](#22-apk-and-source-code-baselines) | Accepted limitation (D07): build 19 is the runtime baseline and the source the implementation reference; equivalence is never claimed |
| RD-03 | `local/source/README.md` calls the folders "byte-for-byte copies of the three archives" and cites `SNAPSHOT_MANIFEST.json` | The folders are extractions of **one** archive; `SNAPSHOT_MANIFEST.json` exists neither in the workspace nor in the archive | Rely on `references.json` and the re-extraction comparison |
| RD-04 | Workbooks contained 1,434 broken relative links | `./BUSINESS_RULES.md` (966), `./SCREEN_INDEX.md` (374), `./BUSINESS_FLOWS.md` (94) resolved inside `local/workbooks/`; only the 590 `../handoff/` links resolved | **Resolved in Phase 1:** paths rebased; all 2,024 internal links resolve and land on the heading of the record they name ([Section 9.5](#95-change-record)) |
| RD-05 | Workbooks are not integrity-protected | Not listed in `references.json` | **Checked on every run of `tools/validate_workspace.py`:** all 29 equal their explorer ticket once handoff link paths are normalized, plus a generated checklist that matches the flow data. This supersedes the Phase 0 statement that DF-007 and DF-008 differed, which came from a narrower normalization of the flow-qualified DS-181/DS-182 anchors. |
| RD-06 | Q-031 exists only at runtime and asserts that a Sites export is included | Injected by the explorer script; absent from all Markdown files and from the workspace | Treat the Sites export as unavailable |
| RD-07 | Q-029 has no anchor in BUSINESS_RULES.md | 29 Q anchors for 30 Q records | Use the explorer's References for Q-029 |
| RD-08 | Vendor banking has 12 rules (11 unlinked) and 6 screens (UI-048, UI-264–UI-268) but no flow ticket; Q-017 and CF-025 are also unlinked | Explorer data; BUSINESS_RULES.md | **Resolved in Phase 2:** 12 is the area total and 11 the unlinked subset; DR-150 is linked to DF-004 and DF-005. In scope as a supplementary area (D10); reconciled in [FLOWS.md](FLOWS.md#vendor-banking) |
| RD-09 | 10 screens are referenced by no flow or prototype group | UI-048, UI-173, UI-215, UI-217, UI-261, UI-264–UI-268 | Context only |
| RD-10 | *Flow to assign* / *Assignment decision* columns could be read as reviewer assignment | BUSINESS_FLOWS.md domain tables | They concern implementation hand-off under open questions |
| RD-11 | The CMS snapshot is much older than the backend and mobile snapshots and contains an unrelated medical-claims scaffold | Timestamps; 24 empty plus 5 non-empty unreachable files; `src/setup-structure.sh`; stale `tsconfig.tsbuildinfo` | Adopted as the CMS baseline (D08); the medical-claims scaffold stays out of scope |
| RD-12 | Backend `README.md` is the README of an unrelated Kubernetes CLI tool; the build metadata names another project | `3lababee-new/README.md`; `build.gradle.kts:14-16` | Ignore as documentation |
| RD-13 | Backend schema is not reproducible from migrations | `V1__baseline.sql` is 0 bytes; no migration creates the core tables (users, orders, lockers, providers); `baseline-on-migrate=true`, `validate-on-migrate=false`; test tables and seed data in the migration path; a second, unmanaged `database/migrations/` folder whose README does not match its files | Phase G must rely on entities plus migrations, marked partially unverified |
| RD-14 | Mobile documentation is partly stale | Stock Flutter README and pubspec description; tests reference `docs/3lababee_flow_test_report_2026-06-20.xlsx`, which is absent; `docs/INCOMING_TICKETS_WORKLIST.md` states a start locale that differs from the code | Use code as the implementation reference |
| RD-15 | Gradle problem reports dated 2026-12-21 record a task-less Gradle run on JVM ≤ 16; the backend report also shows a dependency-variant resolution failure | `build/reports/problems/problems-report.html` in both snapshots | No successful local build is on record |
| RD-16 | The explorer deletes stored reviews of one removed reviewer name on every load | `removedReviewer()` in the explorer script | Do not rely on that profile; unaffected for Mahmoud |
| RD-17 | Archive entries `.qa-tmp/` and two Gradle cache folders were omitted from `local/source/` | All are empty directories | No impact |

### 23.2 Preliminary technical observations (static, not findings)

These items were seen during architecture discovery. They are **not** flow findings and carry no severity. Each must be re-verified in Phases E–I for the flows it affects. Credential values are deliberately omitted. Locations follow the path conventions in [Section 12](#12-application-components); backend `kubernetes/`, `src/` and resource paths are relative to `local/source/3lababee-new/`.

| Area | Observation | Location |
|---|---|---|
| Transport security | App-wide TLS certificate validation is disabled; the default API base URL is plain HTTP; cleartext traffic is allowed on Android, and arbitrary loads on iOS | Mobile: `lib/application/network/my_http_overrides.dart:7`; `lib/main.dart:43`; `lib/common/constants/app_strings.dart:9-16`; `ios/Runner/Info.plist:91-92` |
| Credential storage | Access and refresh tokens and the "remember me" password are stored in plain `SharedPreferences` | Mobile: `lib/presentation/screens/login_screen/bloc/login_bloc.dart:370` |
| Backend authentication | An in-memory `admin` account with a literal password, plus HTTP Basic, is configured alongside JWT | Backend: `main/config/SecurityConfig.kt:49-57, 252` |
| Secrets in source | JWT signing secret, SMS, SMTP, encryption and database credentials as literals in tracked properties; seeded admin credentials in migrations | Backend: `src/main/resources/application*.properties`; `src/main/resources/db/migration/` (V38, V39) |
| Payment | A legacy checkout path returns success for non-cash payments, and webhook signature verification returns `true` | Backend: `main/order/service/payment/PaymentService.kt:79-87, 136-138` |
| Authorization | `GET /api/v1/users/{userId}/orders` takes the user ID from the path; no ownership check was seen in the controller (service not yet traced) | Backend: `main/order/controller/UserOrderListController.kt:45-70` |
| Unfinished features | Two-factor verification and backup codes are `TODO()` while their endpoints are exposed | Backend: `main/auth/service/TwoFactorAuthService.kt:65, 121` |
| CORS | The production CORS configuration is bound to profile `production`, but the deployment activates `prod` | Backend: `main/config/ProductionCorsConfig.kt:34`; `kubernetes/deployment.yaml:62-63` |
| Privacy | The avatar fallback can upload user images to public anonymous file hosts and is enabled by default | Backend: `main/ghibli/GhibliMirrorPublisher.kt`, `main/ghibli/GhibliAvatarService.kt:43` |
| CMS access control | Middleware exempts every page (`'/'` is a public prefix) and excludes `/api`; the auth token is in `localStorage`; no role gating in the UI | CMS: `src/middleware.ts:7-15`; `src/presentation/contexts/auth-store.ts` |
| CMS deployment | Non-master branches deploy automatically (`when: always`) to the same namespace | CMS: `.gitlab-ci.yml:36-39` |
| Content | Terms of Use, Privacy Policy and Refund Policy screens contain Lorem Ipsum | Mobile: `lib/presentation/screens/terms_of_use/`, `privacy_policy/`, `refund_policy/` |
| Tests that touch shared systems | Backend integration flows use profile `local` (remote database); 3 mobile integration tests target the live backend | Backend: `src/test/kotlin/org/cyber/alababee/flows/FlowTestSupport.kt:25`; Mobile: `integration_test/` |

## 24. Evidence and Traceability Requirements

### 24.1 Authority of each reference

No source is presumed correct. Each source is authoritative only for the question it can answer:

| # | Reference | Authoritative for | Not authoritative for |
|---:|---|---|---|
| 1 | CEO instructions and confirmed business decisions | Scope, assignment, approved product behaviour (once recorded with source and date) | Implementation facts |
| 2 | Business Flow Explorer | The documented intended journey, record IDs, and the review recording format | Approval: everything is *approval pending* |
| 3 | Business rules and acceptance criteria | The design behaviour proposed for approval | Server contracts and device behaviour (stated explicitly in BUSINESS_RULES.md) |
| 4 | Figma (Design and Sites files) | Designed screens, copy, states and prototype links | Business policy where it conflicts with a confirmed decision; mock values (CF-014) |
| 5 | APK 1.0.0 (19) runtime | What users of build 19 actually experience | Intended behaviour; server behaviour not reachable from the client |
| 6 | Flutter source (`1.0.0+16`) | How the client is built to behave | What build 19 does, until correspondence is proven |
| 7 | Kotlin backend source | Server rules, authorization, state transitions, contracts | What is deployed |
| 8 | Database migrations and persistence logic | Data model, constraints, state storage | Production data state |
| 9 | CMS source (April 2026 snapshot) | Administrative capabilities in that snapshot | The CMS currently in use |
| 10 | Hardware and external integration evidence | Device and third-party behaviour | Anything not observed or documented by the owner of the device |

### 24.2 Behaviour categories

Every statement in a finding must be labelled with exactly one category:

| Category | Meaning | Typical source |
|---|---|---|
| **Intended** | What the business wants | CEO decision, ticket objective |
| **Designed** | What the design shows or states | Figma, DR, UI |
| **Approved** | Intended or designed behaviour with recorded approval (source and date) | CEO or product decision log; none exists yet |
| **Implemented** | What the source code does, by static reading | Flutter, Kotlin, SQL, CMS, with path, symbol and lines |
| **Observed** | What build 19 did on a named device and environment | Screen recording or screenshot, logs |
| **Proposed** | A recommended change or answer | Reviewer, marked as proposal |
| **Unverified** | A plausible claim without sufficient evidence | Anything not covered by the rows above |

### 24.3 Handling conflicting evidence

1. Record each source's claim separately with its own citation. Never merge conflicting claims into one statement.
2. If design conflicts with design, the issue belongs to the matching CF or Q. Answer it there, or propose a new question, rather than choosing silently.
3. If implementation conflicts with design, the finding is an implementation assessment. The design verdict stays separate.
4. If the APK conflicts with the source, record an *APK/source divergence*. Do not infer which is newer without build provenance.
5. If client and server conflict, cite both sides of the contract (request or response model and controller or DTO). The server governs enforcement; the client governs presentation.
6. Any conflict involving payment, authorization, credentials or physical door access is escalated in the finding, whatever its apparent size.

### 24.4 Citation standard

| Evidence | Minimum citation |
|---|---|
| Handoff | Record ID (DF/DS/UI/DR/Q/CF) and file anchor |
| Figma | File (Design or Sites) and node ID; frame name; access date |
| APK | Build `1.0.0 (19)`, APK SHA-256 prefix `2e09d6a8`, device model, OS version, backend environment, account role, timestamp, reproduction steps, evidence file path under `local/evidence/` |
| Source | Snapshot folder, relative path, symbol, line range (for example `local/source/3lababee-new/src/main/kotlin/…/OrderService.kt:120-168`) |
| Database | Migration file and version; table or column; constraint |
| Unavailable evidence | The word **Unverified**, plus what would verify it |

Raw evidence (screenshots, recordings, logs, exports) stays under `local/evidence/` and `local/exports/`. Draft findings in `reviews/` cite these paths and do not embed raw customer data. Since 2026-12-26 a review embeds its screenshots from `reviews/DF-xxx/screenshots/`, which holds checked publication copies of the raw captures.

### 24.5 Traceability model

Each step is traced along one chain, but the relationships are many-to-many. A flow has many steps; a step shows several screens; a screen appears at several steps and in several flows; a rule applies to many flows; a question governs several conflicts and flows; and one piece of evidence can support many items.

```text
DF → DS → UI → DR → Q / CF → Figma → APK → Flutter → API → Backend → DB → CMS → External
```

| Level | Identity | Cardinality in the handoff | Recorded in the review file |
|---|---|---|---|
| Flow | `DF-xxx` | 29 reviewable flows | Sections 1–2 |
| Step | `DS-xxx` within `DF-xxx` | 257 flow-step slots; DS-181 and DS-182 belong to both DF-007 and DF-008 | Section 3, one row per step |
| Screen | `UI-xxx` at `DS-xxx` within `DF-xxx`, or at flow level | One or more per step; screens recur across steps and flows | Section 4, one row per screen at each step |
| Rule | `DR-xxx` within `DF-xxx` | 303 flow-rule links over 203 rules | Section 5, one row per rule |
| Question, conflict | `Q-xxx`, `CF-xxx` (global) | 58 Q and 48 CF links to flows | Shared answer file; context row in section 11 |
| Design | Figma file and node ID | One or more nodes per screen | Sections 4 and 10 |
| Runtime | Build 19 observation | Per step, role and environment | Sections 7 and 10 |
| Client | Flutter `path:symbol:lines` | Route, screen, BLoC, repository, request model | Sections 8 and 10 |
| API | Method, path, request and response models | Client call to controller | Sections 8 and 10 |
| Backend | Kotlin `path:symbol:lines` | Controller, service, authorization, state transition | Sections 8 and 10 |
| Database | Entity, enum, migration version | Table, column, constraint | Sections 8 and 10 |
| CMS | Page or proxy API route | Operator touchpoint | Sections 8 and 10 |
| External | Device gateway, payment, SMS or push interface | Code boundary; device behaviour Unverified unless observed | Sections 8 and 10 |

**Contextual identity.** The unit of judgement is an item in its context, exactly as the explorer keys it: `DF-007/DS-181` and `DF-008/DS-181` are two items, `DF-xxx/DS-xxx/UI-xxx` is a screen at a step, and `DF-xxx/DR-xxx` is a rule within a flow. A shared item is judged separately in each context, but its evidence is collected once and cited by ID. Q and CF are global. Each is answered once, in [reviews/QUESTIONS_AND_CONFLICTS.md](reviews/QUESTIONS_AND_CONFLICTS.md), and each flow records only where the question arises and how the answer affects it. One answer per ID rules out duplicated or contradictory answers.

| Identifier | Format | Defined in | Rule |
|---|---|---|---|
| Finding | `DF-xxx-F001` | `reviews/DF-xxx/REVIEW.md`, section 12 | Numbered per flow and never reused. A finding that spans flows is recorded in the flow where it was first confirmed and cited from the others. |
| Shared finding | `SYS-F001` | [reviews/SHARED_FINDINGS.md](reviews/SHARED_FINDINGS.md) | One root cause at architecture level with no single owning flow; defined once and cited by every affected flow, so it is never counted as several defects |
| Evidence | `DF-xxx-E001`, `SYS-E001` | `reviews/DF-xxx/REVIEW.md`, section 10; shared evidence in `reviews/SHARED_FINDINGS.md` | Registered once; any flow may cite it. The raw file is stored under `local/evidence/DF-xxx/` or `local/evidence/shared/`. |
| Baseline evidence | `RTB-E001`, `SCP-E001`, `TRC-G1` | `local/evidence/runtime-baseline/`, `local/evidence/scope-verification/`, `local/evidence/traceability/` | Shared by all flows: runtime baseline (RTB), scope and explorer verification (SCP) and traceability working notes (TRC). Cited by ID in any flow's evidence register. |
| Recommendation | `DF-xxx-R01` | `reviews/DF-xxx/REVIEW.md`, section 13 | Improvements that are not defects |
| Observation, negative scenario | `OBS-n`, `NS-n` | Sections 7 and 9 | Local to the file |

**Minimum content of a finding:** a stable ID; the affected flow, steps, screens and rules; the expected behaviour (Intended, Designed or Approved, with its reference; where no business or design statement exists, the finding says so and uses Implemented (declared in the code) or a Proposed baseline); the observed or source-derived behaviour (Observed or Implemented, with its reference); evidence IDs and evidence status; user and business impact; root cause, or *Unverified*; the recommended correction; an alternative; and retest criteria. Severity, priority, confidence and effort are rated separately ([Section 29.2](#292-severity-priority-confidence-and-effort)).

**Evidence storage.** Raw evidence stays local and private: `local/evidence/DF-xxx/` for media and logs, `local/exports/` for explorer exports. Both are git-ignored. Evidence is sanitized before it is stored (no credentials, tokens, personal data or real customer data). Tracked files cite evidence by ID and path only.

## 25. Proposed Review Methodology

The methodology applies per **confirmed** flow and is proposed for Mahmoud's approval. Execution has not started. It has two parts. Six perspectives (25.1) define *what* is judged. Thirteen phases (25.2) define *how* evidence is gathered, following the CLAUDE.md trace order: Figma → APK → Flutter → API → Kotlin → persistence → CMS → device. Perspective letters (A–F) and phase letters (A–M) are separate sequences.

### 25.1 Six review perspectives

Every confirmed flow is judged from six independent perspectives. They ask different questions of the same evidence. Evidence is therefore collected once (template sections 3–10), and each perspective cites it by ID and adds only its own judgement (template section 6).

| Perspective | Core question | Main evidence | Kind of conclusion only this perspective reaches (generic illustration) |
|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | Ticket objective; payment, fee, refund and cancellation rules; Q answers | The flow works as designed, but its refund rule costs more than the service earns |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | Dependencies, handoffs, Q/CF, acceptance criteria, rules across flows | A branch the business needs is not defined anywhere |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | Figma nodes, build 19 observations, copy, states, error messages | Each screen is correct, but the sequence makes users re-enter data |
| D. Technical | Is the behaviour implemented correctly, securely and consistently across the layers? | Flutter, API, backend, persistence and device-boundary traces | The client enforces a limit that the server does not |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | CMS capabilities, notifications, manual steps, failure recovery | A failed handover can only be fixed by an engineer |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | The conclusions of A–E | Merging two steps would remove a common drop-off point |

**Rules.**

1. **Evidence once, judgement six times.** A perspective that needs new evidence adds it to the evidence register; it never restates evidence in its own words.
2. **Verdicts are independent.** A flow can match its design (Technical: *Verified Match*) and still be commercially or operationally unsuitable (Business or Operational: *Redesign*). A design can be sound (*Approve*) while its implementation is incomplete (*Partial Match* or *Missing*). Neither verdict may be inferred from the other.
3. **Every perspective concludes.** Each ends with *No concern* (with the evidence it rests on), a finding, or a recommendation.
4. **Perspectives propose; Mahmoud decides.** Business and product conclusions that need a policy choice become *Requires Product Decision* and are routed to the matching Q, or proposed as a new question.

| Perspective | Fed mainly by phases |
|---|---|
| A. Business | A, L |
| B. Product | A, C, L |
| C. UI/UX | B, C, D |
| D. Technical | E, F, G, I, J |
| E. Operational | H, I, J |
| F. Improvement | L, drawing on all |

### 25.2 Review phases

| Phase | Objective | Key inputs | Completion criterion |
|---|---|---|---|
| A — Business understanding | State the flow's purpose, actors, trigger, preconditions, completion and handoffs in plain terms | Ticket, workbook, linked Q/CF, upstream and downstream tickets | One-paragraph flow statement and actor map agreed by Mahmoud |
| B — Design and UX review | Judge each DS, UI and DR as design, independent of the implementation | Figma nodes, SCREEN_INDEX.md, BUSINESS_RULES.md | Draft design verdict per DS, per UI at step and per DR in this flow |
| C — Step decomposition | Expand each DS into preconditions, actor action, system response, next state, negative paths and handoffs | Ticket steps, step evidence basis | Step matrix with every DS present and every negative path named |
| D — APK runtime validation | Observe build 19 for each DS on an authorized device and environment | APK, test accounts, device | Observed result per DS, or Unverified with reason |
| E — Flutter traceability | Map each DS and UI to screens, BLoC/state, routes, repositories and API calls | Mobile source | DS → file:symbol:lines map |
| F — Backend and API traceability | Map each client call to controller, service, authorization and state transition | Backend source | Endpoint → service → state table per DS |
| G — Database and state validation | Confirm persisted states, constraints and transition legality | Migrations, entities, enums | State-transition table with storage evidence |
| H — CMS and operational validation | Identify administrative actions the flow depends on (approvals, support, configuration) | CMS source | Operator touchpoints listed with implemented or missing status |
| I — Hardware and integration validation | Trace locker, notification, payment and other external interactions to their boundary | Backend integration code, available device docs | Boundary contract documented; device behaviour marked Unverified unless observed |
| J — Edge cases and failure scenarios | Test retries, cancellations, timeouts, permissions, concurrency and offline behaviour | Outputs of C–I | Negative-path table with outcome per case |
| K — Findings consolidation | Turn evidence into classified findings using [reviews/TEMPLATE.md](reviews/TEMPLATE.md); complete the six-perspective analysis | All phase outputs | Draft findings with category, evidence and proposed severity, priority, confidence and effort; every perspective concluded |
| L — Product recommendations | Propose answers to Q and CF and improvements, separately from findings | Findings, Q/CF | One proposed answer per linked Q and CF in its shared answer file, with trade-offs |
| M — Final Flow Explorer review | After Mahmoud approves, record decisions and answers in the explorer and export | Approved drafts | Explorer submissions match drafts; JSON exported to `local/exports/` |

<details>
<summary><strong>Phase details: activities, expected evidence, dependencies and limitations</strong></summary>

| Phase | Activities | Expected evidence | Dependencies | Limitations |
|---|---|---|---|---|
| A | Read the ticket and workbook; list actors and state handed in and out; read linked Q/CF | Flow statement; actor and handoff map | Confirmed assignment | Ticket text is itself *approval pending* |
| B | Compare each DS, UI and DR with the handoff text and build 19 observations; keep the Figma node references | Figma node references; design verdict draft | Handoff; build 19 where observable | Figma is unavailable (D06): never claim visual equivalence and never downgrade a flow for that reason alone; annotations may be protected (Q-029) |
| C | Build the step matrix; mark inferred transitions (*transition inferred*, *Control only*) | Step matrix | A, B | Off-screen destinations are documented as unverified in the ticket |
| D | Execute each DS with the correct role; record video or screenshots; capture backend environment | Evidence files under `local/evidence/DF-xxx/` | Authorized device, accounts and environment ([Section 27](#27-future-testing-requirements)) | Build 19 may not match the source; some steps need hardware or a second actor |
| E | Locate route, screen, BLoC or cubit, repository and request model for each DS | Path, symbol and line citations | Architecture map ([Section 12](#12-application-components)) | Source declares build 16 |
| F | Locate endpoint, security rule, service logic, events and notifications | Path, symbol and line citations | E | Deployed backend version is unknown |
| G | Locate entity, enum and migration; check constraints and transition guards | Migration and entity citations | F | Two migration locations ([Section 23](#23-known-reference-discrepancies)) |
| H | Identify the CMS page or API route supporting the flow, if any | CMS citations | F | CMS snapshot dates from April 2026 |
| I | Trace device gateway calls, SMS, FCM and payment interfaces to the code boundary | Interface citations; device behaviour Unverified | F | Gateway and firmware are not in the workspace |
| J | Enumerate failure paths per DS; test where authorized | Negative-path table | C–I | Destructive or physical actions need explicit authorization |
| K | Classify and rate findings; cross-link evidence; write the six-perspective conclusions | Draft findings in `reviews/DF-xxx/REVIEW.md` | J | Ratings remain proposals until Mahmoud approves them |
| L | Draft Q and CF answers with options and trade-offs | Proposed answers in `reviews/QUESTIONS_AND_CONFLICTS.md` | K | Answers are proposals, not decisions |
| M | Enter only Mahmoud-approved items; export; verify the export count | Export JSON; *Submitted reviews* check | Mahmoud's approval | Browser-local storage; export immediately |

**Not Applicable rule.** A phase is marked *N/A* only with a one-line justification tied to evidence. For example: "Phase I N/A: no DS in DF-025 calls the backend or a device; verified by E/F trace." Absence of evidence is recorded as *Unverified*, never as *N/A*.

</details>

## 26. Proposed Review Execution Order

### 26.1 Strategy evaluation

| Strategy | Advantages | Limitations in this project |
|---|---|---|
| Dependency-first | Upstream states (packages, carts, orders) are understood before consumers; avoids re-work | Only 16 dependency links; 17 flows have no upstream flow, so ordering helps only inside the three chains |
| Business-criticality-first | Focuses on revenue, payment and physical-access risk that drove the CEO's concern | Criticality is not ranked in the handoff; ranking would be the reviewer's opinion |
| Customer-journey-first | Mirrors how users experience the product | Many flows are vendor-, captain- or driver-side; the journey crosses assignment boundaries |
| Risk-based | Targets payments (Q-002/Q-003), credentials (Q-004), door authority (Q-005) and order states (Q-007) | Requires architecture knowledge first; risk evidence is mostly unverified today |
| End-to-end vertical | One flow is traced through every layer, exposing integration gaps early | Slow per flow; needs runtime access to be complete |
| Sequential flow-by-flow | Simple tracking that matches the explorer | Ignores shared decisions (Q-006 spans 7 flows) and duplicates effort |

### 26.2 Recommendation

Use a **dependency-aware, risk-weighted, vertical-slice** approach:

1. **Before any flow:** finish two enabling activities that every flow needs. (a) Build a **traceability index** from route to screen, BLoC, repository, endpoint, controller, service, entity and migration, at architecture level. *Done in Phase 2:* [TRACEABILITY.md](TRACEABILITY.md). (b) Agree the **runtime test set-up** ([Section 27](#27-future-testing-requirements)). *Partly done in Phase 2:* the isolated emulator baseline; a non-production backend and test accounts are still needed.
2. **Pilot:** one flow validates the method end to end before the rest. [PLAN.md](PLAN.md) compares the candidates and recommends one; Mahmoud selects it.
3. **Then:** review the remaining flows in the milestone order of [PLAN.md](PLAN.md): dependency-layer order within each chain, with payment, credential and locker-door flows prioritised.
4. **Shared decisions:** draft answers to hub questions (Q-006, Q-009, Q-002, Q-003) once, and reference them from each affected flow.

## 27. Future Testing Requirements

Phase 2 authorized one part of this set-up (D05): build 19 on a dedicated emulator, network-isolated, until an approved non-production backend and test accounts exist. That baseline is recorded in [Section 27.5](#275-android-emulator-baseline). The rest of this section remains a proposal; nothing beyond D05 is authorized.

### 27.1 Proposed approach

| Element | Proposal |
|---|---|
| Backend | An authorized staging backend that build 19 can reach, never production. Identify which backend build 19 calls first: the deep-link configuration references both a public domain and a raw IP host over HTTP, and cleartext traffic is enabled ([Section 22](#22-apk-and-source-code-baselines)). |
| Database | An isolated test database for that backend, seeded with fictional data and resettable between runs. No copy of production data. |
| Accounts | Fictional test accounts per role: **customer**, **vendor**, **captain** and **admin** (CMS operator), plus the flow-specific roles in 27.3 (locker owner, sender, gift recipient, vendor applicant, external-driver access) |
| Runtime reference | Build 19 only (`alababee-1.0.0-19-release.apk`, SHA-256 `2e09d6a8…7f81`, verified before installation) on the dedicated emulator `3lababee_Review_API36` (serial `emulator-5584`), never a personal phone. In place since Phase 2. |
| Design reference | Figma is unavailable (D06). Node IDs stay in every record; design verdicts rest on the handoff text and build 19 observations, without visual-equivalence claims. If access is granted later, record the access date and revisit design verdicts only. |
| Lockers | A locker simulator or authorized test hardware, together with the device-gateway contract that the backend calls (`main/order/client/hardware/devicegateway/`). No real door command without explicit, per-session permission. Without these, locker behaviour stays *Unverified* beyond the code boundary. |
| Payments | Test mode only, with fictional transfer proofs. No real transfers, CliQ or card payments. |
| Messaging | SMS to a controlled test number; push notifications to the test device only |
| Evidence | Sanitized capture as described in 27.4 |

### 27.2 Mandatory prerequisites for every flow

| Prerequisite | Current state |
|---|---|
| Written authorization naming the environment, accounts, devices and permitted actions | Granted for the isolated emulator only (D05); not granted for any backend |
| Authorized staging backend and isolated test database | Not identified |
| Build 19 installed on a dedicated device, hash verified | **Done:** installed on `3lababee_Review_API36`; hash verified before and after |
| Test account for the flow's primary actor | None |
| Figma access for design decisions | Unavailable (D06); a limitation, not a blocker |
| Sanitized evidence capture | Procedure defined (27.4); `tools/redact.py` in place |

**Optional for every flow:** backend logs from the staging environment; a network capture of the app's API calls on the test environment; static checks (`flutter analyze`, Gradle tests, CMS type-checks) in an extracted copy outside `local/source/`, with approval, because they download dependencies. Integration tests that target live or shared environments are never run.

### 27.3 Flow-specific resources

*Proposed:* derived from each ticket's actors, scope and completion condition, and to be confirmed in Phase A for each confirmed flow. **M** means the flow's steps cannot be completed or verified without the resource. **O** means it strengthens evidence for a branch or follow-on state. **—** means the ticket does not indicate it.

| Flow | Further accounts or actors | Locker data or simulator | Physical locker or gateway contract | Payment test mode | SMS or push delivery | CMS or operator access | Other test data |
|---|---|---|---|---|---|---|---|
| DF-001 | M: vendor | M: customers with and without an active locker | — | M: transfer proof | O | — | — |
| DF-002 | M: vendor | M: pickup locker | O: drop-off and collection | M: transfer proof | O | — | — |
| DF-003 | — | O | — | M: continue-payment branch | — | — | M: active and paused subscriptions |
| DF-004 | — | — | — | — | O | — | — |
| DF-005 | — | — | — | — | O | — | — |
| DF-006 | O: customer | — | — | M: submitted proofs | O | — | M: requests and cancellation requests |
| DF-007 | M: vendor | M: locker with a free slot | O | M: transfer branch | O | — | — |
| DF-008 | M: vendor | — | — | M: payment methods and transfer | O | — | O: location services |
| DF-009 | M: customer, captain | — | — | M: proof review | O | — | M: incoming orders |
| DF-010 | O: invited captain | — | — | — | O: invitation | — | — |
| DF-011 | M: inviting vendor | — | — | — | M: verification | O: activation | M: fictional documents |
| DF-012 | M: vendor, customer | O | O | — | O | O | M: order assigned to the captain |
| DF-013 | — | — | — | — | — | — | M: delivery history and earnings |
| DF-014 | M: external-driver access | M | M | — | M: credentials, locker OTP, owner notice | — | — |
| DF-015 | — | M: sender and recipient lockers | M: deposit and hardware mapping | — | — | — | — |
| DF-016 | M: external-driver access | M | M: collection and deposit | — | O | — | M: scheduled dispatch |
| DF-017 | — | M | O | — | — | — | Whole flow blocked (Q-006) |
| DF-018 | M: two captains | — | — | — | — | — | M: order with an assigned captain |
| DF-019 | — | M: pending locker purchase | — | — | — | O | — |
| DF-020 | M: gift recipient | M | M: deposit branch | M: gift checkout | O | — | — |
| DF-021 | M: recipient account | M | M: door-level access | — | O | — | Whole flow blocked (Q-005) |
| DF-022 | — | — | — | — | — | — | M: completed order |
| DF-024 | — | — | — | — | M: SMS password recovery | — | M: unregistered number |
| DF-025 | — | — | — | — | — | — | — |
| DF-026 | — | — | — | — | — | — | M: store, products, variants and reel |
| DF-027 | M: operations reviewer | M: locker catalogue and reservation | O: installation | M: payment method | — | M | — |
| DF-028 | M: vendor applicant | — | — | — | O | O: application review | M: fictional documents and images |
| DF-029 | — | — | — | — | — | O: application review | — |
| DF-031 | O: vendor (role switch) | — | — | — | — | — | — |

Phone, WhatsApp and support contact steps (DF-018, DF-022, DF-031) are verified up to the hand-off to the dialler or messaging app, never by contacting a real person.

### 27.4 Sanitized evidence collection

1. Use fictional names, phone numbers, addresses and documents only. Never capture real customer data.
2. Before saving, crop or mask anything personal that still appears, including notification shades and status bars.
3. Pass logs and API captures through `python3 tools/redact.py` before storing them. Never store credentials, tokens or connection strings.
4. Store files as `local/evidence/DF-xxx/DF-xxx-E001-short-name.ext` and register each one once in the flow's evidence register. Shared baseline evidence keeps its own IDs (`RTB-E…`, `SCP-E…`) and is cited, not copied.
5. Record the build, device, OS, environment, account role and timestamp for every observation.
6. Reset or clean up the test data after each session.

### 27.5 Android emulator baseline

**Status: APP LAUNCHED (offline).** Phase 2, 2026-12-23. The log of record is `local/evidence/runtime-baseline/RTB-E025-runtime-baseline-log.md` (private).

| Item | Record |
|---|---|
| Host | Ubuntu 22.04.5, x86_64, hardware virtualization through KVM |
| SDK | Google Android SDK in `~/Android/Sdk`: command-line tools 24.0, platform-tools 37.0.3, emulator 37.3.10, system image `android-36;google_apis;x86_64` r07. Only the SDK licence was accepted, by Mahmoud. |
| Virtual device | `3lababee_Review_API36`, Android 16 (API 36), x86_64, 4 vCPU, 4 GB RAM, 1080 × 2400 at 420 dpi, no Play Store, no Google account, no camera or audio |
| Network isolation | Host DNS disabled for the emulator; inside the guest, airplane mode on, Wi-Fi and mobile data off. `ping` returned *Network is unreachable* before the APK was installed and launched, and again at the end of the session (RTB-E002). |
| Installation | Supplied APK, unmodified (SHA-256 checked before and after): `alababee.app`, label *3lababee*, 1.0.0 (19), minSdk 24, targetSdk 36, signature scheme v2. Six runtime permissions requested, none granted. |
| Observed offline | Notification prompt at first launch; language sheet (English and Arabic); intro screen; three-page onboarding carousel; sign-in entry; registration form (nothing entered) with a leave confirmation; full Arabic right-to-left layout; portrait lock; cold start 0.65 to 1.1 s |
| Not observable offline | Anything after sign-in or registration: every flow except DF-025, which is fully observable, and the DF-024 entry screens |
| Stability | No crash, ANR or native fault in four app processes. One of four launches logged an unhandled Firebase initialization exception; the screen was unaffected (observation RT-19, for later review, not a finding). |
| Evidence | RTB-E001 to RTB-E025 in `local/evidence/runtime-baseline/`: environment, isolation proof, installation record, 20 screenshots, UI hierarchy dumps, sanitized log (raw values redacted with `tools/redact.py`) |

**Starting the emulator for a review session.**

```sh
~/Android/Sdk/emulator/emulator -avd 3lababee_Review_API36 -port 5584 -no-snapshot -dns-server 127.0.0.1
~/Android/Sdk/platform-tools/adb -s emulator-5584 shell cmd connectivity airplane-mode enable
~/Android/Sdk/platform-tools/adb -s emulator-5584 shell svc wifi disable
~/Android/Sdk/platform-tools/adb -s emulator-5584 shell svc data disable
~/Android/Sdk/platform-tools/adb -s emulator-5584 shell ping -c 1 -W 2 10.0.2.2   # must print: Network is unreachable
```

Launch the app only after the last command prints *Network is unreachable*. The emulator's `restrict=on` network options did **not** block outbound traffic on this host, so isolation relies on the guest settings above plus the disabled DNS. Close the emulator with `adb -s emulator-5584 emu kill`.

**Limitations.** Offline observation shows screens and client-side behaviour only. Build 19 equivalence with source build 16 is not established (D07). Sign-in, OTP, registration, orders, payments and every locker action stay unobserved until an approved non-production backend and fictional test accounts exist; inaccessible functionality is recorded as *Unverified*, never as missing.

## 28. Review Status Tracking

Tracking is deliberately light: the confirmed scope table and one tracker row per confirmed flow, both in [SCOPE.md](SCOPE.md), plus the flow's review file. [FLOWS.md](FLOWS.md) lists what is available and never tracks progress. Since 2026-12-23 all 29 flows have a tracker row.

| Level | Where tracked | States |
|---|---|---|
| Review scope | [SCOPE.md](SCOPE.md), confirmed review scope | Confirmed (source, date), or Withdrawn |
| Flow | [SCOPE.md](SCOPE.md), review tracker; `reviews/DF-xxx/REVIEW.md`; index in [reviews/README.md](reviews/README.md) | Review status values below |
| Step, screen, rule | `reviews/DF-xxx/REVIEW.md`, sections 3–5 | Design decision, implementation assessment and evidence status per row ([Section 29.3](#293-decision-dimensions-and-evidence-requirements)) |
| Q / CF | [reviews/QUESTIONS_AND_CONFLICTS.md](reviews/QUESTIONS_AND_CONFLICTS.md), one record per ID | Not drafted → Drafted → Approved by Mahmoud → Submitted, or Superseded by decision |
| Explorer | *Team reviews → Submitted reviews*; working exports in `local/`; the validated native exports in `reviews/DF-xxx/SUBMISSION.json` and [submissions/](submissions/README.md) | Exported records per flow equal its decision items plus its linked answers (Phase 7, 2026-12-26: 1,311 records in all) |

**Review tracker columns.** Counts read *n / N*; no percentages are reported. `tools/validate_workspace.py` checks the values and totals.

| Column | Values | Rule |
|---|---|---|
| Flow ID | `DF-xxx` | Must also appear in the confirmed scope table |
| Review status | Not started · In progress · Evidence complete · Draft findings · Awaiting approval · Approved · Submitted · Exported | One value, optionally followed by a date in parentheses |
| Dependencies | `Upstream … · Downstream …`, or — | The documented links of [Section 20](#20-cross-flow-dependencies), exactly as FLOWS.md lists them |
| Blocking decision | `Q-xxx (scope)`, or — | The flow's blocking question and scope from FLOWS.md; it stays visible until a decision is recorded |
| Steps reviewed / total | *n / N* | N is the flow's step count. A step counts once its row has a design decision other than *Pending* and finished evidence work (*Verified*, *Conflicting* or *Unavailable*). |
| Design decisions completed | *n / N* | N is the flow's explorer decision items (FLOWS.md). Counts items whose decision is not *Pending*. |
| Implementation assessments completed | *n / N* | N is the decision items minus the whole-flow item. Counts items whose evidence work is finished, whatever the resulting assessment. |
| Evidence coverage | *None*, or the layers with Verified evidence: Figma, APK, Flutter, API, Backend, DB, CMS, External | A list of layers, not a percentage |
| Open Q | Count | Linked Q and CF without an approved answer |
| Unresolved findings | Count | Findings not yet approved, withdrawn or closed |
| Mahmoud approval | Pending · Approved · Returned | Optionally followed by a date |
| Explorer submission | Not submitted · Submitted | Optionally followed by date and count |
| Export status | Not exported · Exported · Re-export needed | Optionally followed by the file name |

## 29. Findings Classification

*Proposed for discussion. No verdicts have been assigned.*

### 29.1 Finding categories

| Category | Use when |
|---|---|
| Business Logic Gap | A rule or decision needed to run the business is undefined in design and code |
| Missing Requirement | The handoff omits behaviour that the flow evidently needs (for example an error state) |
| Missing Functionality | The design specifies behaviour that has no implementation |
| Partial Implementation | Implemented for some states, roles or branches only |
| Incorrect Implementation | Implemented behaviour contradicts the design or a confirmed decision |
| Design Inconsistency | Design artefacts disagree (often an existing CF) |
| UX Friction | Behaviour works but causes avoidable effort, confusion or error |
| Navigation Issue | Wrong, missing or dead-end transition between screens |
| API Contract Mismatch | Client and server disagree on fields, types, status codes or semantics |
| Data Integrity Concern | Persistence permits invalid, duplicated or orphaned data |
| State Transition Issue | Illegal, missing or unguarded state change (order, subscription, locker, payment) |
| Permission or Role Concern | An actor can act or see beyond their role, or cannot act within it |
| Hardware Integration Gap | Missing or unsafe handling at the locker or device boundary |
| Operational Gap | No CMS or operational means to perform a required administrative action |
| Documentation Discrepancy | References disagree on IDs, counts, links or facts |
| Unverified Behaviour | Evidence is insufficient; states what would verify it |
| Product Improvement Opportunity | Not a defect; a recommended enhancement |

### 29.2 Severity, priority, confidence and effort

Each finding carries four independent ratings. None is derived from another, and none has been assigned yet. Mahmoud accepted the framework on 2026-12-23 with one refinement (D02): detecting a defect after the event is not, by itself, containment.

| Rating | Measures | Scale | Set by |
|---|---|---|---|
| Severity | Impact on users and the business if the defect occurs | Not rated · Critical · High · Medium · Low · Informational | Proposed by the reviewer; approved by Mahmoud |
| Business priority | When the correction should happen | Not set · P1 · P2 · P3 · P4 | Proposed by the reviewer; decided by Mahmoud or the CEO |
| Evidence confidence | How strongly the evidence supports the finding | Not assessed · High · Medium · Low | Reviewer, by the rules below |
| Implementation effort | Rough cost of the correction | Not estimated · Small · Medium · Large | Reviewer's estimate; engineering may revise it |

**Severity factors.** Start from the impact domain, then weigh actual harm, potential harm, prevention, reversibility, affected users and operational consequences, together with the other factors.

| Factor | Question |
|---|---|
| Customer impact | Can the customer reach the goal? Are they misled, charged or blocked? |
| Actual harm | What harm occurs, or has occurred, when the defect is triggered under normal use? |
| Potential harm | What is the worst credible outcome, even if it has not been observed? |
| Prevention | Does a control stop the harm **before** money, goods, access or data are affected? A control that only detects it afterwards (reconciliation, a report, an alert) is not prevention. |
| Financial | Is money charged, refunded, recorded or reconciled wrongly, or revenue lost? |
| Physical locker access | Can a door open for the wrong party, or fail to open for the right one? Can goods be lost or exposed? |
| Privacy and data | Can personal data, credentials or tokens be exposed or changed across accounts? |
| Availability | Is the flow or service unusable? |
| Reach (affected users) | All users, a segment, or an edge case? Which roles are affected? |
| Frequency | Every time, under common conditions, or rarely? |
| Reversibility and recoverability | Can the effect be fully undone (money returned, goods recovered, data restored), and by whom: the user, support, or only engineering? Exposure of data or goods is usually irreversible. |
| Operational consequence | How much manual work, escalation or data repair does each occurrence cause? |
| Workaround | None, known to users, or only through support or engineering? |

| Severity | Criteria: any one, when confirmed by evidence |
|---|---|
| Critical | (a) A locker door can open for an unauthorized party, or goods can be lost or exposed, without an unusual chain of events. (b) Money is moved, charged, refunded or recorded wrongly and no control prevents it before it takes effect, including a payment marked successful that did not happen. Detection afterwards does not lower the rating unless the effect is also fully reversible without engineering work. (c) Personal data, credentials or tokens are exposed to, or changeable by, another account or an unauthenticated party. (d) A primary flow is unusable for all or most of its users with no workaround, or it leaves orders or data in a state that only engineering can repair. |
| High | (a) The primary path fails or gives a wrong result for a common case or a significant segment, and the damage is recoverable by retry, support or CMS action. (b) A money, access or privacy defect is contained by an existing preventive control: it requires an authenticated actor acting within their own account, or a control stops it before money, goods or data are affected. (c) The only workaround is support or operator intervention for every occurrence. (d) Operations need routine manual work to keep the flow running. |
| Medium | A secondary path, branch or role behaves wrongly. Users have a known workaround. Reach or frequency is limited, and money, access and privacy are unaffected. |
| Low | Cosmetic, copy or minor usability issue; the flow completes correctly. |
| Informational | An observation or improvement with no defect. |

**Critical versus High.** The dividing line is containment, meaning prevention before harm. A Critical defect causes harm that no existing control prevents, or that only engineering can undo. A High defect is materially wrong but prevented from causing harm, fully reversible without engineering, or limited to a segment. Detection after the event (reconciliation, a support report, an alert) is not containment by itself; it is weighed only through reversibility, recoverability and operational consequence. Reach, frequency, recoverability and workaround move a rating by at most one level from what the impact domain suggests. A confirmed money, physical-access or personal-data defect is never rated below High.

| Business priority | Criterion |
|---|---|
| P1 | Resolve before release or before the flow can be approved |
| P2 | Resolve in the next planned iteration |
| P3 | Schedule when convenient |
| P4 | Track only |

| Evidence confidence | Criterion |
|---|---|
| High | Observed in build 19 and traced in source (or verified on the staging API for server-only behaviour), and reproduced |
| Medium | One strong source: source-derived only (build 19 equivalence unproven), or observed without a source trace |
| Low | Indirect: inferred from design, from logs, or from a single unreproduced observation |

| Implementation effort | Criterion |
|---|---|
| Small | One layer, localized change, no data migration |
| Medium | Several files or two layers; no data migration or contract change |
| Large | Several layers, a data migration, an API or gateway contract change, or a product redesign |

### 29.3 Decision dimensions and evidence requirements

Four dimensions are recorded for every step, screen-at-step and rule-in-flow item, and for findings and recommendations. The first value of each dimension (and of each rating in 29.2) is the neutral default. `tools/validate_workspace.py` checks that the template and this table agree.

| Dimension | Values |
|---|---|
| Design decision | Pending · Approve · Reject · Notes only |
| Implementation assessment | Unverified · Verified Match · Partial Match · Confirmed Mismatch · Missing · Not Applicable |
| Evidence status | Not Collected · Partially Collected · Verified · Conflicting · Unavailable |
| Recommendation type | Not selected · Keep · Clarify · Simplify · Redesign · Implement · Correct · Remove · Defer · Requires Product Decision |
| Severity | Not rated · Critical · High · Medium · Low · Informational |
| Business priority | Not set · P1 · P2 · P3 · P4 |
| Evidence confidence | Not assessed · High · Medium · Low |
| Implementation effort | Not estimated · Small · Medium · Large |

**Design decision.** Judges the designed behaviour in its context. It maps to the explorer's `approved`, `rejected` and `notes`; *Pending* means no submission.

| Value | Meaning | Evidence required |
|---|---|---|
| Pending | Not yet decided | None |
| Approve | The designed behaviour is clear and suitable in this context, from all six perspectives | The design reference examined (Figma node or handoff anchor); linked Q and CF answered or shown not to affect the item |
| Reject | Something must change before implementation | The design reference; the perspective and reason; the expected behaviour; the Q, CF or proposed question that carries it. The explorer requires a note naming the missing behaviour or decision. |
| Notes only | Feedback without a verdict, typically while a question is open or design evidence is unavailable | A note stating what prevents a verdict |

**Implementation assessment.** Judges what was built against the expected behaviour. *Unverified* is always available and is the honest answer whenever the evidence is insufficient.

| Value | Meaning | Evidence required |
|---|---|---|
| Unverified | Evidence is insufficient to conclude | What would verify it |
| Verified Match | The behaviour matches in every relevant layer | A build 19 observation of user-visible behaviour (or the staging API for server-only behaviour), plus a source citation of the responsible logic; evidence status *Verified* |
| Partial Match | Some states, roles or branches match; others are confirmed not to | Evidence for both the matching and the non-matching parts; parts without evidence listed as unverified; evidence status *Verified* or *Partially Collected* |
| Confirmed Mismatch | Implemented or observed behaviour contradicts the expected behaviour | A reproduction or an exact citation (`path:symbol:lines`) and the expected-behaviour reference. State the basis: *Observed* in build 19, or *Source-derived*, noting that build 19 equivalence is unproven. Evidence status *Verified*. |
| Missing | The capability does not exist where it must | A completed search record: the layers searched, the entry points examined (routes, screens, endpoints, entities, CMS pages) and, where reachable, a negative runtime observation; evidence status *Verified*. Failing to find something during an incomplete inspection is *Unverified*, never *Missing*. |
| Not Applicable | The item has no implementation in this layer or flow | A one-line justification tied to evidence, for example a design annotation with no runtime behaviour |

**Evidence status.** Describes the evidence behind the assessment, not the verdict.

| Value | Meaning |
|---|---|
| Not Collected | Nothing gathered yet |
| Partially Collected | Some layers or contexts covered; the gaps are listed |
| Verified | Everything the chosen assessment requires is collected, cited and re-checked (citation reopened or observation reproduced) |
| Conflicting | Sources disagree (for example APK and source, or Figma and a rule); each claim is recorded with its own citation and a resolution route is named ([Section 24.3](#243-handling-conflicting-evidence)) |
| Unavailable | Cannot be obtained under current access or authorization; what would provide it is stated. The assessment stays *Unverified* unless other evidence suffices. |

**Recommendation type.** States what should happen next.

| Value | Use when | Required basis |
|---|---|---|
| Not selected | No recommendation yet | — |
| Keep | No change is needed | *Approve* and *Verified Match* (or *Not Applicable*) |
| Clarify | The requirement or design is ambiguous | The ambiguous reference and the question it raises |
| Simplify | It works, but with avoidable effort or complexity | Friction evidence: steps, observations, error rates |
| Redesign | The design is unsuitable for business, product, users or operations | *Reject* or *Notes only*, with the perspective and rationale |
| Implement | Designed or approved behaviour is absent | *Missing*, or the missing part of a *Partial Match* |
| Correct | The implementation contradicts the expected behaviour | *Confirmed Mismatch* or *Partial Match* |
| Remove | The step, screen or rule adds no value or causes harm | Rationale; needs a product decision |
| Defer | Valid, but not now | Priority rationale and the dependency it waits for |
| Requires Product Decision | No progress without a policy choice | The linked Q or CF, or a proposed new question |

**Pairing rules checked by the validator** in `reviews/`: *Verified Match*, *Confirmed Mismatch* and *Missing* require *Verified* evidence; *Partial Match* requires *Verified* or *Partially Collected*; *Unverified* never pairs with *Verified*; any design decision other than *Pending*, or any assessment other than *Unverified*, needs evidence IDs.

### 29.4 Combining the dimensions

The design decision and the implementation assessment are separate verdicts, recorded side by side and never merged.

| Design decision | Implementation assessment | Typical recommendation | Reading |
|---|---|---|---|
| Approve | Verified Match | Keep | Sound design, correctly built |
| Approve | Partial Match or Missing | Implement | Sound design, incomplete implementation |
| Approve | Confirmed Mismatch | Correct | Sound design, wrongly built |
| Reject | Verified Match | Redesign | Built as designed, but the design is unsuitable commercially, operationally or for users |
| Reject or Notes only | Any | Clarify or Requires Product Decision | A policy or design question must be settled first |
| Pending | Any | Not selected | Not yet judged |

## 30. Decision Management

**Authority (D04).** Mahmoud owns and approves the engineering review, assessment drafts and recommendations. Final commercial policy and product decisions belong to the authorized company decision-maker. A recommendation is never presented, recorded or submitted as an approved requirement.

1. **Drafting.** Design decisions, implementation assessments and findings are drafted in `reviews/DF-xxx/REVIEW.md`, built from the template when the flow's review starts. Under D12 the drafts for all 29 flows are written in the PLAN.md order without approval between flows. Q and CF answers are drafted once each, in [reviews/QUESTIONS_AND_CONFLICTS.md](reviews/QUESTIONS_AND_CONFLICTS.md). Every draft cites evidence by ID.
2. **Approval.** Mahmoud reviews the drafts. Only approved items move to the explorer.
3. **Recording.** In the explorer, with profile *Mahmoud Hamam*, enter the approved decisions: DS, UI-at-step, DR-in-flow, whole flow, and Q/CF answers. A rejection note names the missing behaviour and the expected result.
4. **Export and handover.** Export *My reviews* for the flow, save the JSON under `local/exports/`, verify the exported count against the drafts, and send it to the review coordinator through the normal channel.
5. **Revision.** Edit in the explorer (*Edit review* / *Update answer*) and re-export. On import, the newest `updatedAt` wins per reviewer and item.
6. **Decision log.** Product decisions received from the authorized company decision-maker (answers to Q/CF, approvals) are recorded with source and date in the *Decision source* field of the shared answer record, or in section 16 of the flow review. Only these upgrade *Designed* behaviour to *Approved*.

**Phase 7 (2026-12-26).** Under Mahmoud's Phase 7 authorization, the revalidated engineering decisions and answers were submitted in the explorer and exported natively while the findings were still drafts. The validated exports are published unmodified as `reviews/DF-xxx/SUBMISSION.json` and in [submissions/](submissions/README.md); nothing was sent to the review coordinator or to management. A submitted engineering decision is not a management approval, a product decision or a release certification. When Mahmoud approves or returns an item, or a product decision changes one, the item is revised in the explorer (step 5), and the affected flow exports and the consolidated export are regenerated and validated again.

## 31. Local Workspace Instructions

1. Open this folder in VS Code.
2. Verify reference integrity: `python3 tools/verify.py` from the repository root, or run the VS Code task **Verify references**. Expected output: `3992 references checked, 0 missing or changed`. The default test task **Validate workspace (all)** runs this step and the next in sequence.
3. Validate the derived artifacts: `python3 tools/validate_workspace.py` (add `-v` to list every problem). Expected last line: `Result: 12 passed, 1 with warnings, 0 failed`; the warning lists version numbers and a public test address in private evidence ([Section 9.3](#93-integrity-verification)). A failure names the file, line and record ID; fix the derived file, never the baseline. `python3 -I -B tools/test_validate_workspace.py` checks the review rules themselves: it changes review text in memory only and expects each of its cases to be caught. To check the published explorer exports, run `sha256sum -c submissions/CHECKSUMS.sha256` from the repository root; all 30 lines must end in `OK`.
4. Open `local/handoff/FLOW_EXPLORER.html` in your usual browser and select your profile ([Section 15](#15-flow-explorer-usage)).
5. Read the flow workbook in `local/workbooks/DF-xxx.md`. Its step, rule, screen, question and conflict links open the matching headings in `local/handoff/`.
6. For static analysis, **extract or copy source into a separate working directory**. Never edit `local/source/`, `local/originals/` or `local/handoff/`; any change breaks verification.
7. Store sanitized screenshots, recordings and logs in `local/evidence/DF-xxx/`, and working explorer exports in `local/exports/` ([Section 27.4](#274-sanitized-evidence-collection)). Only the validated native exports are published ([Section 32](#32-git-and-confidentiality-guidelines)).
8. When a flow's review starts (all 29 are confirmed in SCOPE.md), build `reviews/DF-xxx/REVIEW.md` from [reviews/TEMPLATE.md](reviews/TEMPLATE.md); start from the flow's section in [TRACEABILITY.md](TRACEABILITY.md) and its rows in [review_matrix.csv](review_matrix.csv). Answer shared questions in [reviews/QUESTIONS_AND_CONFLICTS.md](reviews/QUESTIONS_AND_CONFLICTS.md), record shared findings in [reviews/SHARED_FINDINGS.md](reviews/SHARED_FINDINGS.md), and keep progress in [reviews/README.md](reviews/README.md).
9. When inspecting source or logs, pipe the output through `python3 tools/redact.py` (or pass file names to it). Prefer commands that print only paths and line numbers.
10. For runtime observation, start the dedicated emulator and confirm isolation first ([Section 27.5](#275-android-emulator-baseline)). Use no other device.

## 32. Git and Confidentiality Guidelines

No repository existed in Phases 0 to 2 (verified 2026-12-21 and 2026-12-23). On 2026-12-24 Mahmoud authorized the GitHub publication. The workspace was initialized as a Git repository on branch `main` and pushed over SSH to the private repository `github.com/02Mahmoudhamam/3lababee-review-` (note the trailing hyphen). Private visibility was confirmed through the authenticated GitHub API before anything was uploaded.

**What is tracked.** The root documents (including `review_matrix.csv` and `references.json`), `.gitignore`, `.vscode/tasks.json`, `tools/`, `reviews/`, `reports/` and `submissions/`. Files were staged from an explicit allowlist after a confidentiality scan, never with `git add .` or `git add -f`.

**What [.gitignore](.gitignore) excludes.** All of `local/`, plus stray copies of handoff documents, workbooks or source snapshots. It also excludes application packages and archives, emulator and virtual-device artifacts, raw logs and network captures, build outputs, temporary files, Python bytecode, IDE-local state (except `.vscode/tasks.json`), environment files, keys, certificates, credential files and database files.

**What a clone does not contain.** A `git clone` contains no handoff, source, APK, workbooks or raw evidence. Of the screenshots, it holds only the checked publication copies of the 43 review screenshots (`reviews/DF-xxx/screenshots/`). Of the explorer exports, it holds only the 30 validated native exports (`reviews/DF-xxx/SUBMISSION.json` and `submissions/Mahmoud-Hamam-Final-Reviews.json`). Links into `local/` therefore resolve only in a full local workspace. To work from a clone, copy `local/` from the authorized package and run `python3 tools/verify.py`. Raw captures, logs and UI dumps stay in `local/evidence/`. The reviews cite each one by its evidence identifier and file name.

**Further commits.** Review the staged list (`git diff --cached --name-only`) before committing. Push only to the private remote above. Never force-add `local/` and never force-push.

**Sensitive material present in `local/` (categories and locations only; values deliberately not reproduced):**

| Category | Location |
|---|---|
| Hard-coded JWT signing secret (64-character literal) | `local/source/3lababee-new/src/main/resources/application.properties` (line 11) and `application-security.properties` (line 5) |
| Example database password literal | `local/source/3lababee-new/db-local.properties.example` |
| Example auth secret literal | `local/source/3lababee-cms-portal-only/.env.example` |
| Google API key literals | Mobile `lib/common/constants/keys.dart` (line 5), `android/app/src/main/res/values/strings.xml` (line 5), `ios/Runner/AppDelegate.swift` (line 12) |
| Firebase client configuration | Mobile `lib/firebase_options.dart`, `android/app/google-services.json`, duplicate `android/app/src/google-services (1).json`, `ios/Runner/GoogleService-Info.plist` |
| Internal infrastructure address | APK manifest deep links (raw IPv4 host and port) |
| Personal browser data | `local/originals/image.webp` shows a personal bookmarks bar |

Rules: never copy these values into `reviews/`, README or exports. Do not commit customer data, screenshots containing personal data, binaries or archives. Two exceptions are authorized. The first is the checked publication copies of review screenshots in `reviews/DF-xxx/screenshots/` (Mahmoud's publication directive, 2026-12-26). The second is the validated native explorer exports, tracked unmodified as `reviews/DF-xxx/SUBMISSION.json` and `submissions/Mahmoud-Hamam-Final-Reviews.json`, with the records in `submissions/` that describe them (Mahmoud's Phase 7 authorization, 2026-12-26). `tools/validate_workspace.py` checks both. `CLAUDE.md` and `AGENTS.md` (Evidence and secrets) state the exceptions and their conditions. Explorer exports contain reviewer names and free-text notes: every other export, the browser profiles and browser storage stay under `local/`.

**Redaction of inspection output.** Every inspection that may touch sensitive material passes its output through [tools/redact.py](tools/redact.py) before it is displayed or saved. The filter replaces private keys, JWTs, API keys, provider tokens, authorization header values (Bearer, Basic), secret-looking `key=value` pairs, password literals, credentials in URLs, connection strings, e-mail addresses, phone numbers and non-local IPv4 addresses with a category marker such as `[REDACTED:secret]`. It keeps hashes, paths and line numbers, so the location and category stay visible. Run `python3 tools/redact.py --self-test` to check it with fictional values. It is a safety net, not a scanner: prefer commands that print only paths and line numbers, and record sensitive configuration by location and category only. `tools/validate_workspace.py` applies the same patterns to tracked files, so a sensitive value that reaches `reviews/`, the root documents or the workbooks fails validation.

## 33. Decision Register and Open Items

Mahmoud answered the Phase 1 questions on 2026-12-23. The decisions below are recorded as given and are not reopened.

| ID | Decision | Effect in the workspace |
|---|---|---|
| D01 | All 29 reviewable flows are in Mahmoud's review scope (direct owner instruction) | [SCOPE.md](SCOPE.md): 29 confirmed rows and 29 tracker rows; tickets stay *Unassigned* |
| D02 | Framework approved; detection after the event is not automatically containment | [Section 29.2](#292-severity-priority-confidence-and-effort) refined |
| D03 | Neutral defaults approved | Template and validator unchanged |
| D04 | Mahmoud approves the engineering review; final commercial and product decisions rest with the authorized company decision-maker | [Section 30](#30-decision-management), [SCOPE.md](SCOPE.md#roles), CLAUDE.md |
| D05 | Dedicated Android emulator authorized, network-isolated | [Section 27.5](#275-android-emulator-baseline) |
| D06 | Figma unavailable: a limitation, not a blocker; no visual-equivalence claims; no automatic downgrade | Sections 25.2 and 27.1, template, CLAUDE.md |
| D07 | Build 19 is the runtime baseline; source build 16 is the implementation reference; equivalence never claimed | Sections 22 and 23 (RD-02) |
| D08 | The CMS snapshot is the CMS baseline | Sections 7, 22.4 and 23 (RD-11) |
| D09 | Hardware references approved for assessment; no fabricated hardware behaviour; no locker operations | [TRACEABILITY.md](TRACEABILITY.md) records the device boundary only |
| D10 | Vendor banking is a supplementary area; no new DF ID; the flow count stays 29 | [FLOWS.md](FLOWS.md#vendor-banking), [TRACEABILITY.md](TRACEABILITY.md#vendor-banking) |
| D11 | VS Code tasks for verification and validation authorized | `.vscode/tasks.json` ([Section 9.5](#95-change-record)) |
| D12 | Phases 3 to 6 authorized: W0 runtime walkthrough, the DF-025 pilot, drafts for all 29 flows in the PLAN.md order without approval between flows or sprints, Vendor banking, the cross-flow analysis and internal reports. Every draft awaits Mahmoud's approval; Phase 7 (explorer submission) needs separate approval | CLAUDE.md and AGENTS.md, [PLAN.md](PLAN.md#5-collaborative-review-workflow), [reviews/README.md](reviews/README.md) |

**Instructions of 2026-12-26.** Three later instructions from Mahmoud are recorded in CLAUDE.md and AGENTS.md and in [Section 9.5](#95-change-record): the screenshot publication rule, the English-only language policy and the Phase 7 authorization (revalidation, native explorer submission under the Mahmoud Hamam profile, native exports, import validation in clean browser profiles and publication of the validated exports).

**Open items.** Items 2 to 5 concern evidence; items 6 to 8 are decisions that remain open after Phase 7. None blocks the published submissions.

| # | Item | Why it matters | Needed for |
|---:|---|---|---|
| 1 | Closed under D12: DF-025 is the pilot ([reviews/DF-025/REVIEW.md](reviews/DF-025/REVIEW.md)) | — | — |
| 2 | An approved non-production backend, isolated test data and fictional accounts per role (customer, vendor, captain, admin) | Everything after sign-in is unobservable offline | Phase D for 28 of 29 flows |
| 3 | A locker simulator or authorized test hardware, with the device-gateway contract | The device boundary stops at the backend's gateway client | Phase I for locker flows |
| 4 | Build provenance for build 19 and the backend it uses (optional, accepted as a limitation under D07) | Explains any build 19 versus build 16 divergence | Confidence ratings |
| 5 | Figma access, if it becomes available (optional under D06) | Would allow visual design checks | Revisiting design verdicts only |
| 6 | Mahmoud's approval of the 233 draft findings and the assessments (section 16 of each flow review; section 14 of [reviews/VENDOR_BANKING.md](reviews/VENDOR_BANKING.md)) | Findings, assessments and recommendations stay drafts until approved; the submitted engineering decisions are not approvals | Approved findings and any revision of the submissions |
| 7 | The severity ratings in [reports/MANAGEMENT_DECISIONS.md](reports/MANAGEMENT_DECISIONS.md#12-severity-ratings-that-need-a-decision) section 1.2, including the rise of DF-020-F002 from High to Critical recommended by the Phase 7 revalidation and the alternative for DF-020-F001 | Severity is Mahmoud's decision; the Critical count stays at 16 until it is made | Final severity counts |
| 8 | Decisions on the 31 Q and 25 CF by the authorized company decision-maker ([reviews/QUESTIONS_AND_CONFLICTS.md](reviews/QUESTIONS_AND_CONFLICTS.md)) | The submitted answers are engineering recommendations; a Notes only item that depends on a product decision can move to Approve or Reject only after it | Re-review and re-export of the affected items |

## 34. Recommended Next Steps

1. **Mahmoud:** review the 233 draft findings, starting from [reports/EXECUTIVE_SUMMARY.md](reports/EXECUTIVE_SUMMARY.md) and [reviews/SHARED_FINDINGS.md](reviews/SHARED_FINDINGS.md), and approve or return items in section 16 of each flow review and section 14 of [reviews/VENDOR_BANKING.md](reviews/VENDOR_BANKING.md) (open item 6).
2. **Mahmoud:** decide the severity ratings in [reports/MANAGEMENT_DECISIONS.md](reports/MANAGEMENT_DECISIONS.md#12-severity-ratings-that-need-a-decision) section 1.2, including DF-020-F002 and DF-020-F001 (open item 7).
3. **Mahmoud:** forward the questions that need a product or commercial decision, as listed in each shared answer record, to the authorized company decision-maker (open item 8).
4. **Reviewer, with Mahmoud's authorization:** after each approval, return or product decision, revise the affected items in the explorer under the Mahmoud Hamam profile, regenerate the affected flow exports and the consolidated export, repeat the native import validation and update [submissions/](submissions/README.md) ([Section 30](#30-decision-management)).
5. **When available:** provide the non-production backend and fictional accounts (open item 2), so runtime evidence can extend past the sign-in screen.
6. **Every session:** run the VS Code task **Validate workspace (all)**, or `python3 tools/verify.py` and `python3 tools/validate_workspace.py`, before and after work, and `sha256sum -c submissions/CHECKSUMS.sha256` for the published exports; after a change to the validator, also run `python3 -I -B tools/test_validate_workspace.py`.
