# DF-xxx · Flow title: flow review

> **How to use.** Copy this file to `reviews/DF-xxx/REVIEW.md` for a flow that [SCOPE.md](../SCOPE.md) confirms. Keep every section: write *None* or *Not applicable: reason* instead of deleting one. Repeat blocks and rows so that every step, screen-at-step item and rule of the flow appears once. Leave each decision at its neutral value until the evidence requirements in [README.md section 29](../README.md#29-findings-classification) are met. Record each piece of evidence once, in section 10, and cite it by ID everywhere else. Raw evidence stays under `local/evidence/DF-xxx/`; embed screenshots from there with a relative `<img>` link, never a copy. Never paste credentials, tokens, connection strings, server addresses, personal data or customer data into this file.

## Values used in this template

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

Label each statement about behaviour as *Intended*, *Designed*, *Approved*, *Implemented*, *Observed*, *Proposed* or *Unverified* (README section 24.2).

Two review-only fields complement the dimensions. **Source-derived reading** records what static reading of the source shows when no build 19 observation exists, so that a source-consistent item is not mistaken for a verified one: *Consistent*, *Partly consistent*, *Inconsistent*, *Not implemented*, *Not traced* or *Not applicable*. **Basis** classifies a negative scenario: *Observed*, *Source-derived*, *Documented only*, *Unverified* or *Not applicable*.

## Summary

| Field | Value |
|---|---|
| Business purpose | |
| Main users | |
| Current implementation | |
| Main observations | |
| Evidence limitations | |
| Overall draft assessment | |
| Draft status | Review Draft Complete, Static Assessment Complete, Runtime Partially Verified, Runtime Fully Verified, Evidence Blocked, Awaiting Mahmoud Approval or Officially Submitted (every value that applies) |
| Coverage | Steps n/N · screen-at-step items n/N · rules n/N · acceptance criteria n/N · linked Q n · linked CF n · findings n |

## 1. Flow identity and assignment

| Field | Value |
|---|---|
| Flow ID and title | DF-xxx · |
| Domain | |
| Review owner | Mahmoud Hamam |
| Assignment evidence | SCOPE.md row: assignment status · confirmation source · confirmation date |
| Original ticket assignee | As written in the ticket (preserved unchanged) |
| Implementation owner | Not recorded, or name and source |
| Product decision authority | The authorized company decision-maker; recommendations here are proposals |
| Ticket and workbook | Explorer ticket DF-xxx · `local/workbooks/DF-xxx.md` · [TRACEABILITY.md](../TRACEABILITY.md) section for DF-xxx |
| Runtime reference | APK 1.0.0 (19), SHA-256 prefix `2e09d6a8` · device (AVD name and serial, or model) · OS (version) · backend environment (name, or *isolated: no backend*) |
| Design reference | Handoff descriptions and Figma node IDs · Figma access: unavailable, or access date |
| Implementation reference | Source snapshot declaring `1.0.0+16`; equivalence with build 19 is not assumed |
| Review dates | Started YYYY-MM-DD · last updated YYYY-MM-DD |
| Review status | Not started |

## 2. Flow definition

Taken from the ticket. Do not edit the ticket; note here any statement that later evidence contradicts.

| Field | Value |
|---|---|
| Objective | |
| Business area | |
| Actors | Primary: (actor) · others: (actors) |
| Trigger | |
| Preconditions | |
| Inputs | |
| Outputs | |
| Completion condition | |
| Upstream dependencies | DF-xxx (handover, linking steps), or None |
| Downstream handoffs | DF-xxx (handover, linking steps), or None |
| Blocking decision | Scope (explorer label) · question Q-xxx |

### Acceptance criteria

| AC | Criterion (ticket wording or anchor) | How it was or will be verified | Evidence status | Evidence IDs |
|---|---|---|---|---|
| AC-1 | | | Not Collected | — |

### Current journey (As-Is)

The journey as it exists today, step by step. Mark each statement *Designed*, *Implemented* or *Observed*. Add a Mermaid diagram when it helps.

## 3. Step assessment

One block per DS, in ticket order. *Expected* is the designed behaviour. *Observed* is build 19 only. *Source-derived* is static reading of the source snapshot.

### DS-xxx · Step title

| Field | Value |
|---|---|
| Actor | |
| User action | |
| Expected system response (Designed) | |
| Observed in build 19 | |
| Source-derived behaviour (Implemented) | |
| Source-derived reading | Not traced |
| Next state | |
| Alternative branches | |
| Error scenarios | |
| Screens | UI-xxx |
| Rules | DR-xxx |
| Design decision | Pending |
| Implementation assessment | Unverified |
| Evidence status | Not Collected |
| Evidence confidence | Not assessed |
| Evidence IDs | — |
| Findings | — |
| Outstanding questions | — |

## 4. Screen assessment

One row per screen at each step, matching the explorer's screen-at-step items. A screen shown at two steps has two rows. Screens linked to the flow but not to a step take one row with DS "—". Make visual claims only from screenshots; Figma is unavailable.

| DS | UI | Figma node | State or variant | Design decision | Implementation assessment | Evidence status | Evidence IDs | Assessment notes |
|---|---|---|---|---|---|---|---|---|
| DS-xxx | UI-xxx | | | Pending | Unverified | Not Collected | — | |

### Screen observations

Information architecture, hierarchy, navigation, language and layout direction, accessibility, feedback, loading, empty, error, disabled, confirmation and cancellation states, for screens with evidence.

## 5. Rule assessment

One block per DR linked to this flow. The decision applies to the rule within this flow only; the same rule may be judged differently in another flow.

### DR-xxx · Rule title

| Field | Value |
|---|---|
| Requirement | |
| Supporting evidence | |
| Enforced at | Client, server, database, device or operations |
| Implementation behaviour | |
| User-facing behaviour | |
| Exceptions | |
| Consistency | |
| Design decision | Pending |
| Implementation assessment | Unverified |
| Evidence status | Not Collected |
| Evidence IDs | — |
| Rationale | |
| Findings | — |

## 6. Six-perspective analysis

Each perspective adds its own judgement and cites evidence IDs. It does not repeat evidence already recorded in sections 3 to 10. Write *No concern* when a perspective finds nothing, and cite what that conclusion rests on.

| Perspective | Guiding question | Assessment | Evidence IDs | Findings or recommendations |
|---|---|---|---|---|
| A. Business | Does the flow serve its commercial purpose and protect revenue, cost, trust and legal position? | | — | — |
| B. Product | Is the flow complete and coherent with other flows and with product decisions? | | — | — |
| C. UI/UX | Can each actor complete it clearly, accessibly and without avoidable effort or error? | | — | — |
| D. Technical | Is the behaviour implemented correctly, defensively and consistently across the layers? | | — | — |
| E. Operational | Can operations, support and vendors run, monitor and recover the flow? | | — | — |
| F. Improvement | Which change would most improve the outcome, beyond correcting defects? | | — | — |

## 7. Runtime observations

Build 19 only, on an authorized device and environment ([reviews/RUNTIME.md](RUNTIME.md)). State first how far the journey could be followed and where it stopped.

| Field | Value |
|---|---|
| Runtime coverage | Fully observed, partly observed or blocked, with the exact point where navigation stopped |
| Entry point | |
| Evidence still needed | |

#### OBS-1 · Caption

Embed the screenshot with `<img src="screenshots/FILE.png" width="240" alt="caption">`. `reviews/DF-xxx/screenshots/FILE.png` is the publication copy of the raw capture `local/evidence/DF-xxx/screenshots/FILE.png`: same name and image data, metadata chunks removed, published only after a check for personal data, codes and infrastructure details. Below it, state the evidence ID, step and screen, language, action, expected behaviour, observed behaviour, what the screenshot establishes and its limitations. One OBS may group the screenshots of one observation (for example the same screens in English and Arabic): give each image its own alt text and list each evidence ID with what it shows. A sign-in screenshot shows the access boundary only.

## 8. Source traceability

One row per layer used by a step. Layers: Figma, APK, Flutter, API, Backend, DB, CMS, External. Link each source file with a line anchor: the link text holds the symbol in backticks and `file:first-last`, and the target ends in `#Lfirst-Llast`. The validator checks that the lines exist and contain the symbol. Write *Unverified: reason* when a layer could not be traced. Use *Not applicable: reason* only when the step does not use the layer. For a layer without a source file (Figma, APK observations, API, Backend, DB, CMS), put that statement in the Path column. Write *All* in the DS column for a layer that no step uses and *—* for code outside the steps (start-up, theming).

| DS | Layer | Path | Symbol | Lines | What it shows | Evidence ID |
|---|---|---|---|---|---|---|
| DS-xxx | | | | | | DF-xxx-E001 |

## 9. Negative scenarios

Failure, retry, cancellation, timeout, permission, concurrency, offline and hardware cases that matter for this flow.

| Scenario | DS | Type | Basis | Expected | Observed or source-derived | Evidence status | Evidence IDs | Finding |
|---|---|---|---|---|---|---|---|---|
| NS-1 | DS-xxx | | Unverified | | | Not Collected | — | — |

## 10. Evidence register

Each piece of evidence appears once. Other flows cite it by ID instead of collecting it again. Session and scope evidence (RTB-Ennn, SCP-Ennn) is registered in [RUNTIME.md](RUNTIME.md) and cited directly, never re-registered here. For a source citation, *Location* gives the path and lines in the source snapshot.

| Evidence ID | Type | Layer | Location | Collected | Sanitized | Supports |
|---|---|---|---|---|---|---|
| DF-xxx-E001 | Screenshot, UI hierarchy, log, source citation, Figma node or API exchange | | `local/evidence/DF-xxx/…` or `path:lines` | YYYY-MM-DD | Yes / No | DS-xxx, UI-xxx, DR-xxx |

## 11. Questions and conflicts

Context only. Each Q and CF is answered once, in [reviews/QUESTIONS_AND_CONFLICTS.md](QUESTIONS_AND_CONFLICTS.md), using the shared answer record at the end of this template. This keeps flows from carrying different answers to the same question.

| Q / CF | Where it arises in this flow (DS, UI, DR) | Effect on this flow's decisions | Shared answer | Answer status |
|---|---|---|---|---|
| Q-xxx | | | QUESTIONS_AND_CONFLICTS.md, Q-xxx | Not drafted |

Answer status: *Not drafted*, *Drafted*, *Approved by Mahmoud*, *Submitted* or *Superseded by decision*.

## 12. Findings

Repeat the block below for each finding. IDs run DF-xxx-F001, DF-xxx-F002 and so on, and are never reused. One finding states one defect or gap. Evidence gaps are not defects: record them in section 15. A problem shared by several flows is defined once in [reviews/SHARED_FINDINGS.md](SHARED_FINDINGS.md) and cited here by its SYS-Fxxx ID. Severity, priority, confidence and effort are rated independently (README section 29). A finding whose assessment is *Not Applicable* (for example UX friction where nothing was designed) states why under *Root cause*.

### DF-xxx-F001 · Short title

| Field | Value |
|---|---|
| Category | One category from README section 29.1 |
| Affected flow, steps, screens and rules | DF-xxx · DS-xxx · UI-xxx · DR-xxx |
| Affected actor | |
| Preconditions | |
| Reproduction steps | Steps on build 19, or *Not reproducible at runtime: reason* |
| Expected behaviour | Label and reference: *Intended* (what the business wants), *Designed* or *Approved*. When no business or design statement exists, say so and use *Implemented (declared in the code)* or *Proposed* (an engineering, security or platform baseline). |
| Observed behaviour | Label (Observed) and reference, or *Not observed* |
| Source-derived behaviour | Label (Implemented) and reference |
| Evidence IDs | — |
| Evidence status | Not Collected |
| Implementation assessment | Unverified |
| Root cause | Unverified until traced |
| Severity (proposed) | Not rated |
| Business priority (proposed) | Not set |
| Evidence confidence | Not assessed |
| Implementation effort (estimate) | Not estimated |
| Customer impact | |
| Business impact | |
| Operational impact | |
| Recommendation type | Not selected |
| Recommended correction | |
| Alternatives | |
| Acceptance criteria | |
| Retest requirements | |
| Shared reference | SYS-Fxxx, or None |
| Status | Draft |

## 13. Recommendations

Improvements that are not defects, and design changes proposed from the six perspectives.

| Recommendation | Perspective | Recommendation type | Summary | Rationale (evidence IDs) | Needs a product decision |
|---|---|---|---|---|---|
| DF-xxx-R01 | | Not selected | | | Yes / No |

### DF-xxx-R01 · As-Is / To-Be

Complete this block only for a confirmed, meaningful problem, never for stylistic preference alone. Label proposed behaviour as *Proposed* and every expected improvement as a hypothesis with a proposed measurement; never invent metrics, feedback or financial figures. Prefer the smallest change that resolves the problem.

| Field | Value |
|---|---|
| Current behaviour (As-Is) | |
| Intended behaviour | |
| Identified problem | |
| Supporting evidence (IDs) | |
| Root cause | Unverified |
| User impact | |
| Business impact | |
| Operational impact | |
| Recommended future behaviour (To-Be, Proposed) | |
| Alternatives, with advantages and disadvantages | |
| Dependencies and implementation considerations | |
| Expected improvement (hypothesis and proposed measurement) | |
| Acceptance and retest criteria | |
| Decision needed from | Mahmoud Hamam (engineering) · authorized company decision-maker (product or commercial) |

Add an As-Is and a To-Be Mermaid diagram when the journey changes.

## 14. Proposed decisions

The items Mahmoud is asked to approve before anything is entered in the explorer: every explorer item of the flow, once. Explorer item keys: `DF-xxx`, `DF-xxx/DS-xxx`, `DF-xxx/DS-xxx/UI-xxx`, `DF-xxx/UI-xxx` and `DF-xxx/DR-xxx`. Values equal those in sections 3 to 5. The whole-flow decision stays *Pending* until every step, screen and rule item has a decision. *Draft explorer note* is the text proposed for the explorer's note field.

| Item | Proposed design decision | Proposed implementation assessment | Evidence status | Evidence IDs | Draft explorer note |
|---|---|---|---|---|---|
| DF-xxx (whole flow) | Pending | Unverified | Not Collected | — | |

## 15. Remaining limitations

What could not be verified, why, and what would verify it: runtime access, test accounts, backend environment, Figma, hardware, build provenance and any source not inspected.

## 16. Mahmoud's final approval

| Field | Value |
|---|---|
| Items approved for the explorer | None yet |
| Approved by | Mahmoud Hamam |
| Approval date | |
| Items returned, with reasons | |
| Explorer submission | Not submitted |
| Export file | `local/exports/…` |
| Export check (exported count equals approved items) | |

---

## Shared answer record

Used in [reviews/QUESTIONS_AND_CONFLICTS.md](QUESTIONS_AND_CONFLICTS.md): one block per question or conflict, headed with its ID. Flow files link to the block instead of repeating the answer.

| Field | Value |
|---|---|
| ID and title | Q-xxx · |
| Type | Question, or design conflict |
| Contexts | Every DF / DS / UI / DR where it arises in confirmed flows |
| Issue | |
| Documented behaviour | |
| Source and runtime evidence | |
| Competing interpretations | |
| Options considered | |
| Trade-offs | |
| Proposed answer | |
| Rationale | |
| Decision authority | Mahmoud Hamam (engineering) or authorized company decision-maker (product or commercial) |
| Draft explorer response | |
| Evidence IDs | — |
| Proposed by and date | |
| Answer status | Not drafted |
| Decision source | CEO or product decision, channel and date, once received |
