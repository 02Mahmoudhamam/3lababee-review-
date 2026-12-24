# Flow directory

The CEO handoff contains 29 reviewable flow tickets and 2 supporting references (prototype-binding groups). This directory lists them with their counts, documented dependencies and blocking decisions. Review progress is tracked in [SCOPE.md](SCOPE.md), and source mappings are in [TRACEABILITY.md](TRACEABILITY.md).

**Review responsibility:** Mahmoud Hamam for all 29 reviewable flows (confirmed 2026-12-23 by direct owner instruction; see [SCOPE.md](SCOPE.md)).

Four kinds of responsibility are kept apart:

- *Ticket assignee* is the original handoff metadata. Every ticket reads **Assignee: Unassigned**, and that value is preserved unchanged.
- *Review responsibility* names who reviews the flow.
- *Implementation ownership* (who builds or corrects the flow) is not recorded in the handoff or the workspace.
- *Product decision authority* rests with the authorized company decision-maker. Review recommendations stay proposals until that person approves them.

All figures come from the Flow Explorer data in `local/handoff/FLOW_EXPLORER.html`. Run `python3 tools/validate_workspace.py` to confirm that this file still matches it.

## Available flows

| Flow | Journey | Domain | Primary actor | Steps | Screens | Rules | Q | CF | Decision items | Ticket assignee | Review responsibility | Decision scope |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| [DF-001](local/workbooks/DF-001.md) | Breakfast subscription request | Scheduled services | Customer | 14 | 19 | 21 | 5 | 4 | 83 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-002](local/workbooks/DF-002.md) | Dry-clean subscription request | Scheduled services | Customer | 12 | 16 | 23 | 3 | 3 | 79 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-003](local/workbooks/DF-003.md) | Manage subscriptions and requests | Scheduled services | Customer | 11 | 9 | 9 | 2 | 3 | 41 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-004](local/workbooks/DF-004.md) | Offer a breakfast service | Scheduled services | Vendor | 6 | 12 | 20 | 3 | 3 | 45 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-005](local/workbooks/DF-005.md) | Offer a dry-clean service | Scheduled services | Vendor | 5 | 11 | 19 | 2 | 3 | 41 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-006](local/workbooks/DF-006.md) | Manage service requests and subscriptions | Scheduled services | Vendor | 12 | 12 | 8 | 3 | 3 | 46 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-007](local/workbooks/DF-007.md) | Check out to a locker | Shopping and orders | Customer | 15 | 29 | 27 | 2 | 2 | 93 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-008](local/workbooks/DF-008.md) | Check out to an address | Shopping and orders | Customer | 11 | 29 | 28 | 2 | 3 | 83 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-009](local/workbooks/DF-009.md) | Process a shop order | Shopping and orders | Vendor | 22 | 31 | 22 | 4 | 4 | 102 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-010](local/workbooks/DF-010.md) | Manage the delivery team | Delivery operations | Vendor | 7 | 12 | 11 | 3 | 3 | 37 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-011](local/workbooks/DF-011.md) | Join by vendor invitation | Delivery operations | Captain | 8 | 13 | 10 | 2 | 1 | 39 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-012](local/workbooks/DF-012.md) | Pick up and deliver an order | Delivery operations | Captain | 18 | 17 | 16 | 2 | 2 | 73 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-013](local/workbooks/DF-013.md) | Review history, earnings and profile | Delivery operations | Captain | 6 | 5 | 4 | 1 | 0 | 22 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-014](local/workbooks/DF-014.md) | Receive an external delivery | Lockers and parcels | Locker owner | 19 | 27 | 23 | 3 | 2 | 91 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-015](local/workbooks/DF-015.md) | Schedule a locker-to-locker dispatch | Lockers and parcels | Sender | 14 | 17 | 15 | 2 | 2 | 62 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-016](local/workbooks/DF-016.md) | Move a parcel between lockers | Lockers and parcels | External driver | 14 | 14 | 9 | 2 | 2 | 52 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-017](local/workbooks/DF-017.md) | Route a dispatch by recipient status | Lockers and parcels | Sender | 5 | 4 | 5 | 1 | 2 | 24 | Unassigned | Mahmoud Hamam | Whole flow blocked |
| [DF-018](local/workbooks/DF-018.md) | Change an assigned captain | Delivery operations | Vendor | 5 | 7 | 5 | 1 | 1 | 26 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-019](local/workbooks/DF-019.md) | Handle a pending locker purchase | Lockers and parcels | Customer | 2 | 2 | 2 | 1 | 0 | 8 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-020](local/workbooks/DF-020.md) | Send or receive a gift | Gifts | Gift sender | 15 | 23 | 6 | 2 | 1 | 55 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-021](local/workbooks/DF-021.md) | Manage and share locker access | Lockers and parcels | Locker owner | 2 | 2 | 2 | 2 | 1 | 8 | Unassigned | Mahmoud Hamam | Whole flow blocked |
| [DF-022](local/workbooks/DF-022.md) | Contact a vendor about a completed order | Shopping and orders | Customer | 2 | 4 | 1 | 1 | 1 | 8 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-024](local/workbooks/DF-024.md) | Sign in or recover an account | Account and onboarding | Customer | 4 | 5 | 3 | 1 | 0 | 16 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-025](local/workbooks/DF-025.md) | Explore the introductory slides | Account and onboarding | Customer | 4 | 4 | 0 | 1 | 0 | 12 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-026](local/workbooks/DF-026.md) | Browse a store and add to cart | Shopping and orders | Customer | 4 | 10 | 4 | 1 | 1 | 21 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-027](local/workbooks/DF-027.md) | Buy, schedule and track a locker | Lockers and parcels | Customer | 6 | 9 | 2 | 2 | 1 | 22 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-028](local/workbooks/DF-028.md) | Register a shop and manage its catalogue | Merchant tools | Vendor | 10 | 15 | 5 | 2 | 0 | 38 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-029](local/workbooks/DF-029.md) | Apply for AI Reels | Merchant tools | Vendor | 1 | 2 | 1 | 1 | 0 | 5 | Unassigned | Mahmoud Hamam | Check branches |
| [DF-031](local/workbooks/DF-031.md) | Open account settings or contact support | Account and onboarding | Customer or vendor | 3 | 5 | 2 | 1 | 0 | 12 | Unassigned | Mahmoud Hamam | Check branches |

*Steps*, *Screens*, *Rules*, *Q* and *CF* count the records linked to each ticket. *Decision items* counts the explorer review items for the flow: the whole flow, each step, each screen at its step (or at flow level when no step shows it) and each rule in the flow. Q and CF answers are excluded because one answer serves every flow that links the question. *Decision scope* repeats the explorer label. *Whole flow blocked* means that no whole-flow decision is possible until the blocking question is answered.

## Supporting references

These groups are not tickets and are not counted among the 29 reviewable flows. They record the prototype bindings stored in the Figma files, which the flows cite as supporting evidence. Figma itself is currently unavailable (decision D06), so the node references are kept for later verification.

| Group | Title | Steps | Screens | Reference |
|---|---|---:|---:|---|
| DF-023 | Design file prototype bindings | 70 | 24 | [BUSINESS_FLOWS.md](local/handoff/BUSINESS_FLOWS.md#df-023-design-file-prototype-bindings) |
| DF-030 | Sites file prototype bindings | 40 | 12 | [BUSINESS_FLOWS.md](local/handoff/BUSINESS_FLOWS.md#df-030-sites-file-prototype-bindings) |

## Vendor banking

Vendor banking is a supplementary cross-flow review area within the review scope (decision D10). It has no flow ticket and no DF identifier, and it is not counted among the 29 flows. In the explorer, its unlinked rules are reviewed through *Rule library review* (key `DR-xxx`). Q-017 and CF-025 are each answered once.

| Record set | IDs | Count | Linked flows |
|---|---|---:|---|
| Rules in the Vendor banking area | DR-052, DR-146, DR-147, DR-148, DR-149, DR-150, DR-209, DR-210, DR-211, DR-212, DR-213, DR-214 | 12 | DF-004, DF-005 (DR-150 only) |
| Rules linked to no flow | DR-052, DR-146, DR-147, DR-148, DR-149, DR-209, DR-210, DR-211, DR-212, DR-213, DR-214 | 11 | None |
| Rules linked to flows | DR-150 | 1 | DF-004, DF-005 |
| Bank-board screens | UI-048, UI-264, UI-265, UI-266, UI-267, UI-268 | 6 | None |
| Governing question | Q-017 | 1 | None |
| Design conflict | CF-025 | 1 | None |
| Customer-facing bank payment screens in flows | UI-013, UI-056 | 2 | DF-001, DF-003, DF-007, DF-008 |

**Reconciliation of the earlier figures.** The handoff's *Vendor banking* rule area holds 12 rules. Eleven are linked to no flow. The twelfth, DR-150 (vendor setup help that mentions bank transfer details), belongs to DF-004 and DF-005. The earlier figures of 12 and 11 were both correct; they counted different sets. The six bank-board screens are UI-048 and five regions of its shared image, UI-264 to UI-268. None of the six is linked to a flow or a prototype group. Q-017 links all 11 unlinked rules and CF-025, and CF-025 is governed by Q-017. UI-013 and UI-056 are flow screens in which customers see or choose bank-transfer payment. Code relationships between the bank form and other flows are mapped in [TRACEABILITY.md](TRACEABILITY.md#vendor-banking).

## Dependencies

The tickets declare 16 upstream-to-downstream links in their *Dependencies* sections. Linking steps read *upstream step / downstream step*.

| Upstream | Downstream | Handover (linking steps) |
|---|---|---|
| DF-001 | DF-003 | Active or pending breakfast subscription (DS-014 / DS-025) |
| DF-001 | DF-006 | Pending service request or submitted proof (DS-011, DS-014 / DS-050, DS-053) |
| DF-002 | DF-003 | Active or pending dry-clean subscription (DS-024 / DS-025) |
| DF-002 | DF-006 | Pending cleaning request or submitted proof (DS-022, DS-024 / DS-050, DS-053) |
| DF-003 | DF-006 | Active-service cancellation request (DS-027 / DS-055) |
| DF-004 | DF-001 | Breakfast package offered (DS-041 / DS-004) |
| DF-005 | DF-002 | Dry-clean package offered (DS-046 / DS-017) |
| DF-007 | DF-009 | Shop order awaiting vendor review (DS-064 / DS-078) |
| DF-008 | DF-009 | Shop order awaiting vendor review (DS-074 / DS-078) |
| DF-009 | DF-012 | Ready order assigned to captain (DS-099 / DS-115) |
| DF-009 | DF-018 | Existing captain assignment (DS-099 / DS-174) |
| DF-010 | DF-011 | Captain invitation link (DS-105 / DS-107) |
| DF-012 | DF-013 | Delivered order in history (DS-125 / DS-130) |
| DF-015 | DF-016 | Deposited parcel and dispatch QR (DS-155 / DS-156) |
| DF-026 | DF-007 | Cart ready for locker checkout (DS-208 / DS-059) |
| DF-026 | DF-008 | Cart ready for address checkout (DS-208 / DS-070) |

DF-017 is not a dependency of DF-015. Its ticket presents it as an alternate design for DF-015 and asks which route is in scope. Implementation dependencies found in the source are recorded separately, in [TRACEABILITY.md](TRACEABILITY.md#implementation-dependencies), and analysed in [PLAN.md](PLAN.md#1-dependency-and-complexity-analysis).

## Blocked decisions

Each ticket names the question that blocks its decisions. *Scope* is the explorer label for what that question blocks. Answers are not recorded here: Q and CF answers are drafted once per ID (see [README.md](README.md#30-decision-management)). The blockers stay visible and are not resolved by review. A blocked decision still allows review of the business concept, the available evidence, missing requirements, implementation boundaries and proposed alternatives.

| Flow | Scope | Blocking question | Other questions named |
|---|---|---|---|
| DF-017 | Whole flow | Q-006 | — |
| DF-021 | Whole flow | Q-005 | — |
| DF-001 | Branch | Q-009 | Q-003, Q-015 |
| DF-002 | Branch | Q-010 | Q-009 |
| DF-003 | Branch | Q-008 | Q-009 |
| DF-004 | Branch | Q-010 | Q-009 |
| DF-005 | Branch | Q-010 | Q-009 |
| DF-006 | Branch | Q-003 | Q-008 |
| DF-007 | Branch | Q-006 | Q-002 |
| DF-008 | Branch | Q-002 | Q-006 |
| DF-009 | Branch | Q-003 | Q-002 |
| DF-010 | Branch | Q-012 | — |
| DF-011 | Branch | Q-011 | Q-024 |
| DF-012 | Branch | Q-004 | Q-013 |
| DF-013 | Branch | Q-018 | — |
| DF-014 | Branch | Q-004 | Q-005, Q-020 |
| DF-015 | Branch | Q-006 | Q-005 |
| DF-016 | Branch | Q-004 | Q-005 |
| DF-018 | Branch | Q-012 | — |
| DF-019 | Branch | Q-014 | — |
| DF-020 | Branch | Q-006 | Q-002 |
| DF-022 | Branch | Q-008 | — |
| DF-024 | Branch | Q-011 | — |
| DF-025 | Branch | Q-018 | — |
| DF-026 | Downstream checkout | Q-006 | — |
| DF-027 | Branch | Q-014 | Q-002 |
| DF-028 | Branch | Q-011 | Q-016 |
| DF-029 | After submission | Q-018 | — |
| DF-031 | Branch | Q-018 | — |
