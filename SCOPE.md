# Mahmoud Hamam

Status: Confirmed: 29 of 29 reviewable flows (direct owner instruction, 2026-12-23)

This file records the review scope of Mahmoud Hamam and tracks review progress. On 2026-12-23, Mahmoud confirmed in writing that all 29 reviewable flows in the Flow Explorer are Mahmoud's review responsibility. The original tickets still read **Assignee: Unassigned**, and that metadata is preserved unchanged. Flows are added or withdrawn only through an explicit assignment source or Mahmoud's direct instruction, with the source and date recorded in the row. The directory, dependencies and blocking decisions are in [FLOWS.md](FLOWS.md). Source mappings are in [TRACEABILITY.md](TRACEABILITY.md). The execution plan is in [PLAN.md](PLAN.md).

## Roles

| Role | Holder | Source |
|---|---|---|
| Original ticket assignee | Unassigned on all 29 tickets; preserved unchanged | Flow Explorer tickets, verified in the browser on 2026-12-23 |
| Review responsibility | Mahmoud Hamam, all 29 reviewable flows, plus the Vendor banking area and the supporting references below | Direct owner instruction, 2026-12-23 (decisions D01 and D10) |
| Reviewer attribution in the explorer | Reviewer profile *Mahmoud Hamam*. It attributes submissions and does not assign flows. | Explorer verification, 2026-12-23 |
| Engineering review, assessment drafts and recommendations | Owned and approved by Mahmoud Hamam | Decision D04 |
| Final commercial policy and product decisions | The authorized company decision-maker; not named in the workspace | Decision D04 |
| Implementation ownership | Not recorded in the handoff or the workspace | — |

## Confirmed review scope

| Flow ID | Official title | Domain | Primary actor | Review owner | Assignment status | Confirmation source | Confirmation date |
|---|---|---|---|---|---|---|---|
| DF-001 | Breakfast subscription request | Scheduled services | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-002 | Dry-clean subscription request | Scheduled services | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-003 | Manage subscriptions and requests | Scheduled services | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-004 | Offer a breakfast service | Scheduled services | Vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-005 | Offer a dry-clean service | Scheduled services | Vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-006 | Manage service requests and subscriptions | Scheduled services | Vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-007 | Check out to a locker | Shopping and orders | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-008 | Check out to an address | Shopping and orders | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-009 | Process a shop order | Shopping and orders | Vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-010 | Manage the delivery team | Delivery operations | Vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-011 | Join by vendor invitation | Delivery operations | Captain | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-012 | Pick up and deliver an order | Delivery operations | Captain | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-013 | Review history, earnings and profile | Delivery operations | Captain | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-014 | Receive an external delivery | Lockers and parcels | Locker owner | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-015 | Schedule a locker-to-locker dispatch | Lockers and parcels | Sender | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-016 | Move a parcel between lockers | Lockers and parcels | External driver | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-017 | Route a dispatch by recipient status | Lockers and parcels | Sender | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-018 | Change an assigned captain | Delivery operations | Vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-019 | Handle a pending locker purchase | Lockers and parcels | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-020 | Send or receive a gift | Gifts | Gift sender | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-021 | Manage and share locker access | Lockers and parcels | Locker owner | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-022 | Contact a vendor about a completed order | Shopping and orders | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-024 | Sign in or recover an account | Account and onboarding | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-025 | Explore the introductory slides | Account and onboarding | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-026 | Browse a store and add to cart | Shopping and orders | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-027 | Buy, schedule and track a locker | Lockers and parcels | Customer | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-028 | Register a shop and manage its catalogue | Merchant tools | Vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-029 | Apply for AI Reels | Merchant tools | Vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |
| DF-031 | Open account settings or contact support | Account and onboarding | Customer or vendor | Mahmoud Hamam | Confirmed | Direct owner instruction | 2026-12-23 |

## Supporting references and supplementary area

These are within the review scope but are not counted among the 29 reviewable flows.

| Reference | Title | Treatment | Review owner |
|---|---|---|---|
| DF-023 | Design file prototype bindings | Supporting reference: prototype bindings cited as evidence; not a reviewable flow | Mahmoud Hamam |
| DF-030 | Sites file prototype bindings | Supporting reference: prototype bindings cited as evidence; not a reviewable flow | Mahmoud Hamam |
| Vendor banking | Supplementary cross-flow review area (no flow ticket) | 12 rules, 6 bank-board screens, Q-017 and CF-025, reconciled in [FLOWS.md](FLOWS.md#vendor-banking); no identifier is assigned | Mahmoud Hamam |

## Review tracker

One row per confirmed flow. Counts read *done / total* and are never percentages. *Open Q* counts the linked Q and CF without an approved answer. *Blocking decision* repeats the ticket's blocking question and scope unchanged. Blocked decisions stay open until answered, but the concept, the evidence, the missing requirements and the alternatives can still be reviewed. Column values are defined in [README.md](README.md#28-review-status-tracking). Review drafts are written under decision D12 in the order of [PLAN.md](PLAN.md); progress and the continuation record are in [reviews/README.md](reviews/README.md).

| Flow ID | Review status | Dependencies | Blocking decision | Steps reviewed / total | Design decisions completed | Implementation assessments completed | Evidence coverage | Open Q | Unresolved findings | Mahmoud approval | Explorer submission | Export status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DF-001 | Awaiting approval | Upstream DF-004 · Downstream DF-003, DF-006 | Q-009 (Branch) | 3 / 14 | 83 / 83 | 9 / 82 | Flutter, API, Backend, DB, CMS | 9 | 8 | Pending | Not submitted | Not exported |
| DF-002 | Awaiting approval | Upstream DF-005 · Downstream DF-003, DF-006 | Q-010 (Branch) | 1 / 12 | 79 / 79 | 12 / 78 | Flutter, API, Backend, DB, CMS, External | 6 | 8 | Pending | Not submitted | Not exported |
| DF-003 | Awaiting approval | Upstream DF-001, DF-002 · Downstream DF-006 | Q-008 (Branch) | 3 / 11 | 41 / 41 | 17 / 40 | Flutter, API, Backend, DB, CMS, External | 5 | 7 | Pending | Not submitted | Not exported |
| DF-004 | Awaiting approval | Downstream DF-001 | Q-010 (Branch) | 1 / 6 | 45 / 45 | 5 / 44 | Flutter, API, Backend, DB, CMS, External | 6 | 9 | Pending | Not submitted | Not exported |
| DF-005 | Awaiting approval | Downstream DF-002 | Q-010 (Branch) | 0 / 5 | 41 / 41 | 5 / 40 | Flutter, API, Backend, DB, CMS, External | 5 | 2 | Pending | Not submitted | Not exported |
| DF-006 | Awaiting approval | Upstream DF-001, DF-002, DF-003 | Q-003 (Branch) | 0 / 12 | 46 / 46 | 3 / 45 | Flutter, API, Backend, DB, CMS, External | 6 | 6 | Pending | Not submitted | Not exported |
| DF-007 | Awaiting approval | Upstream DF-026 · Downstream DF-009 | Q-006 (Branch) | 1 / 15 | 93 / 93 | 2 / 92 | Flutter, API, Backend, DB, CMS | 4 | 6 | Pending | Not submitted | Not exported |
| DF-008 | Awaiting approval | Upstream DF-026 · Downstream DF-009 | Q-002 (Branch) | 1 / 11 | 83 / 83 | 4 / 82 | Flutter, API, Backend, DB, CMS | 5 | 5 | Pending | Not submitted | Not exported |
| DF-009 | Awaiting approval | Upstream DF-007, DF-008 · Downstream DF-012, DF-018 | Q-003 (Branch) | 5 / 22 | 102 / 102 | 16 / 101 | Flutter, API, Backend, DB, CMS | 8 | 10 | Pending | Not submitted | Not exported |
| DF-010 | Awaiting approval | Downstream DF-011 | Q-012 (Branch) | 0 / 7 | 37 / 37 | 0 / 36 | Flutter, API, Backend, DB, CMS | 6 | 7 | Pending | Not submitted | Not exported |
| DF-011 | Awaiting approval | Upstream DF-010 | Q-011 (Branch) | 0 / 8 | 39 / 39 | 0 / 38 | APK, Flutter, API, Backend, DB, CMS | 3 | 8 | Pending | Not submitted | Not exported |
| DF-012 | Awaiting approval | Upstream DF-009 · Downstream DF-013 | Q-004 (Branch) | 0 / 18 | 73 / 73 | 3 / 72 | Flutter, API, Backend, DB, CMS | 4 | 9 | Pending | Not submitted | Not exported |
| DF-013 | Awaiting approval | Upstream DF-012 | Q-018 (Branch) | 0 / 6 | 22 / 22 | 5 / 21 | Flutter, API, Backend, DB, CMS | 1 | 10 | Pending | Not submitted | Not exported |
| DF-014 | Awaiting approval | — | Q-004 (Branch) | 3 / 19 | 91 / 91 | 19 / 90 | Flutter, API, Backend, DB, CMS | 5 | 8 | Pending | Not submitted | Not exported |
| DF-015 | Awaiting approval | Downstream DF-016 | Q-006 (Branch) | 1 / 14 | 62 / 62 | 6 / 61 | Flutter, API, Backend, DB, CMS, External | 4 | 9 | Pending | Not submitted | Not exported |
| DF-016 | Awaiting approval | Upstream DF-015 | Q-004 (Branch) | 1 / 14 | 52 / 52 | 3 / 51 | APK, Flutter, API, Backend, CMS, External | 4 | 5 | Pending | Not submitted | Not exported |
| DF-017 | Awaiting approval | — | Q-006 (Whole flow) | 1 / 5 | 24 / 24 | 4 / 23 | Flutter, API, Backend, DB | 3 | 5 | Pending | Not submitted | Not exported |
| DF-018 | Awaiting approval | Upstream DF-009 | Q-012 (Branch) | 0 / 5 | 26 / 26 | 0 / 25 | Flutter, API, Backend, DB, CMS | 2 | 3 | Pending | Not submitted | Not exported |
| DF-019 | Awaiting approval | — | Q-014 (Branch) | 0 / 2 | 8 / 8 | 0 / 7 | Flutter, API, Backend, DB, CMS | 1 | 1 | Pending | Not submitted | Not exported |
| DF-020 | Awaiting approval | — | Q-006 (Branch) | 0 / 15 | 55 / 55 | 0 / 54 | APK, Flutter, API, Backend, DB, CMS | 3 | 10 | Pending | Not submitted | Not exported |
| DF-021 | Awaiting approval | — | Q-005 (Whole flow) | 0 / 2 | 8 / 8 | 0 / 7 | Flutter, API, Backend, DB, CMS, External | 3 | 10 | Pending | Not submitted | Not exported |
| DF-022 | Awaiting approval | — | Q-008 (Branch) | 0 / 2 | 8 / 8 | 0 / 7 | Flutter, API, Backend, DB, CMS | 2 | 6 | Pending | Not submitted | Not exported |
| DF-024 | Awaiting approval | — | Q-011 (Branch) | 1 / 4 | 16 / 16 | 5 / 15 | APK, Flutter, API, Backend, DB, CMS | 1 | 15 | Pending | Not submitted | Not exported |
| DF-025 | Awaiting approval | — | Q-018 (Branch) | 4 / 4 | 12 / 12 | 11 / 11 | APK, Flutter, CMS | 1 | 4 | Pending | Not submitted | Not exported |
| DF-026 | Awaiting approval | Downstream DF-007, DF-008 | Q-006 (Downstream checkout) | 0 / 4 | 21 / 21 | 0 / 20 | APK, Flutter, API, Backend, DB, CMS | 2 | 8 | Pending | Not submitted | Not exported |
| DF-027 | Awaiting approval | — | Q-014 (Branch) | 3 / 6 | 22 / 22 | 7 / 21 | APK, Flutter, API, Backend, DB, CMS | 3 | 8 | Pending | Not submitted | Not exported |
| DF-028 | Awaiting approval | — | Q-011 (Branch) | 0 / 10 | 38 / 38 | 2 / 37 | Flutter, API, Backend, DB, CMS | 2 | 10 | Pending | Not submitted | Not exported |
| DF-029 | Awaiting approval | — | Q-018 (After submission) | 0 / 1 | 5 / 5 | 0 / 4 | Flutter, API, Backend, DB, CMS | 1 | 3 | Pending | Not submitted | Not exported |
| DF-031 | Awaiting approval | — | Q-018 (Branch) | 0 / 3 | 12 / 12 | 0 / 11 | APK, Flutter, API, Backend, DB, CMS | 1 | 8 | Pending | Not submitted | Not exported |
