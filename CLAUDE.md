# 3lababee review instructions

**Review scope.**

- SCOPE.md records the confirmed review scope: Mahmoud Hamam reviews all 29 reviewable flows, the Vendor banking area, and the supporting references DF-023 and DF-030 (direct owner instruction, 2026-12-23). Follow SCOPE.md; do not ask for assignment confirmation again.
- The original tickets remain Unassigned. Never change that metadata.
- In local/handoff/FLOW_EXPLORER.html, choose Mahmoud Hamam under Team reviews, Reviewer profile. Profile selection only attributes submissions.

**Decision authority.** Mahmoud owns and approves the engineering review, assessment drafts and recommendations. Final commercial and product decisions belong to the authorized company decision-maker. Never present a recommendation as an approved requirement.

**Drafting authorization (D12, 2026-12-23).** Mahmoud authorized assessment drafts for all 29 flows, the Vendor banking area, the cross-flow analysis and internal reports (Phases 3 to 6). Draft them in the PLAN.md order without asking for approval between flows or sprints. Every decision, finding and answer stays a draft until Mahmoud approves it. Phase 7 (explorer submission) needs Mahmoud's separate approval.

**Phase 7 authorization (2026-12-26).** Mahmoud authorized the revalidation of all drafts, the local submission of evidence-based engineering decisions and answers in the original explorer under the Mahmoud Hamam profile, the native exports, their native import validation in clean browser profiles, and the publication of the validated exports. Use only the explorer's native forms, Submit buttons, Export reviews and Import reviews; never write browser storage or edit an exported file. A submitted engineering decision is not a management approval, a product decision or a release certification.

**Language policy (English only, 2026-12-26).**

- Write every deliverable and every message in professional English. This covers flow reviews, management, product and technical reports, findings and evidence registers, recommendations and roadmaps, Q and CF answers, screenshot captions, README and repository documentation, table, diagram and chart labels, commit messages, packaging manifests, progress updates and final responses.
- This policy replaces every earlier requirement for Arabic explanations, summaries or progress updates, including the conversation steps in PLAN.md.
- Keep Arabic only where accuracy requires it: application screenshots, quoted UI strings and source evidence. Give an English translation beside quoted Arabic whenever the meaning is not already stated. Place it directly after the quotation, in the form (English translation: "…"). Never alter the quotation itself.
- Translation never changes findings, evidence, severity classifications, identifiers or technical conclusions.
- Write for direct presentation to the CEO, CTO, senior management and engineering leadership. Use consistent engineering and business terminology. No emojis, decorative filler, generic AI-style phrasing or repetition.

**How to review.**

- Follow PLAN.md and reviews/README.md, which holds progress and the continuation record. Resume at the first unfinished flow; never restart a completed one.
- Write each flow review in reviews/DF-xxx/REVIEW.md from reviews/TEMPLATE.md. Shared records: Q and CF answers in reviews/QUESTIONS_AND_CONFLICTS.md, cross-flow findings in reviews/SHARED_FINDINGS.md, emulator sessions in reviews/RUNTIME.md. Management reports go in reports/.
- Follow the language policy above in every document, record, draft submission and message.
- Read the relevant local/workbooks/DF-xxx.md and the original ticket. Start from TRACEABILITY.md and review_matrix.csv.
- Trace each DS and its UI states in sequence through the handoff descriptions, APK observations, Flutter, API, Kotlin, persistence, CMS and device integration where applicable.
- Cite paths, symbols, line ranges, preconditions, actor, expected outcome, observed outcome, negative paths and handoffs.
- Mark unavailable evidence unverified. Figma is unavailable: keep node references, never claim visual equivalence, and never downgrade a flow for that reason alone.
- APK build 19 is the runtime reference. The source declares build 16. Do not assume equivalence.
- Distinguish design verdicts from implementation findings. Record DR per flow and UI per step. Answer Q and CF separately.
- Draft findings in reviews using TEMPLATE.md.

**Runtime inspection.**

- Use only the dedicated emulator 3lababee_Review_API36 (serial emulator-5584).
- Keep it network-isolated until an approved non-production backend and test accounts exist: airplane mode on, Wi-Fi and mobile data off. In every new session, confirm "Network is unreachable" before launching the app.
- Capture genuine screenshots only, named after what they show. A sign-in screenshot shows an access boundary, never an authenticated flow.
- Never do any of the following:
  - sign in with a personal Google account;
  - use real credentials or customer data;
  - request OTPs;
  - place orders or make payments;
  - operate lockers or contact live boards;
  - bypass authentication or app protections.
- Never record inaccessible functionality as missing.

**Without explicit authorization, never:**

- submit, import or export explorer decisions;
- change the source, originals, the handoff, the APK or references.json;
- contact live services;
- publish data, send reports to anyone, or commit and push.

**Evidence and secrets.**

- Keep raw evidence and working exports under local, sanitized with tools/redact.py.
- Never commit any of the following: secrets, credentials, customer data, original application binaries, archives, APK files, raw evidence, logs, private screenshots, or generated build outputs.
- One exception (approved by Mahmoud, 2026-12-26): reviewed and sanitized PNG screenshots may be tracked under reviews/DF-xxx/screenshots/. Each screenshot must:
  - be genuine runtime evidence;
  - be embedded by its flow review and registered there under an evidence ID;
  - pass a visual confidentiality inspection;
  - contain no credentials or sensitive personal data;
  - carry no unnecessary metadata (image chunks only);
  - pass the validator's screenshot checks.
- The raw capture stays under local/evidence/. No other binary file is authorized.
- A second exception (approved by Mahmoud, 2026-12-26): the validated native explorer exports may be tracked, unmodified, as reviews/DF-xxx/SUBMISSION.json (one per flow) and submissions/Mahmoud-Hamam-Final-Reviews.json, with the records in submissions/ that describe them. Each must pass native import validation and the validator's submission and confidentiality checks. Browser profiles, browser storage and every other export stay under local/.
