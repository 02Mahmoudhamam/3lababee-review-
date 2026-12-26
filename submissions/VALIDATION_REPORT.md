# Validation Report: Flow Explorer Review Submissions

## Summary

| Field | Value |
|---|---|
| Files validated | 30: the consolidated export and the 29 flow exports |
| Result | All 30 passed |
| Method | The explorer's own **Import reviews** in a fresh browser profile per file, then reload, record comparison, on-page checks and a native re-export |
| Explorer | Original `FLOW_EXPLORER.html`, SHA-256 `db3cda4fab848c9cc16f8b890f8aaca1dbe1bd85b0c0adfbc2a28fdf12fa81f7`, unchanged before and after every run |
| Validation date | 2026-12-26 |
| Union check | Passed. 1,286 distinct records across the flow files, all identical to the consolidated export; 30 shared answers identical in every file |
| Workspace validator | 12 of 13 checks passed and none failed, including the submissions check; the one warning is the standing note on possible IPv4 addresses in private runtime evidence under local/, which is not published |
| Validator mutation tests | 71 of 71 seeded defects caught, including 16 submission cases |
| Source and reference integrity | tools/verify.py: 3,992 references, none missing or changed; FLOW_EXPLORER.html and the APK unchanged |

## Environment

- Google Chrome (headless), driven by Playwright, one new persistent profile per file under the private working area. No profile, browser storage or log is published.
- Network isolation: every request other than the local file would have been refused, and host-name resolution was disabled. No run attempted any other destination (0 blocked requests), and no console error occurred (0).
- Only the explorer's interface was used: **Import reviews**, **Reviewer profile**, the flow pages, **Compare**, **Submitted reviews** and **Export reviews**. Browser storage was read for comparison only and never written.

## Checks per file

| Check | Files passed |
|---|---|
| Fresh profile: no saved review before the import | 30 of 30 |
| Native import: every record imported, none already present | 30 of 30 |
| Importer reports the file's scope (the flow, or the whole system) | 30 of 30 |
| File and record reviewer is Mahmoud Hamam | 30 of 30 |
| Mahmoud Hamam stays the selected profile after a reload | 30 of 30 |
| Every record identical after reload (decision, notes, timestamp, reviewer) | 30 of 30 |
| No record for any other reviewer | 30 of 30 |
| No duplicate item | 30 of 30 |
| Valid ISO timestamps | 30 of 30 |
| Every record has a note | 30 of 30 |
| Submitted reviews count equals the record count | 30 of 30 |
| Each review item on the flow page shows the imported decision | 30 of 30 |
| Compare dialog: item counts and notes per flow (consolidated file) | 1 of 1 |
| Native re-export: same format, version, scope and reviewer | 30 of 30 |
| Native re-export: records semantically identical to the imported file | 30 of 30 |

| File | Records | Import status shown by the explorer | Submitted reviews | Items shown with their decision | Result |
|---|---|---|---|---|---|
| submissions/Mahmoud-Hamam-Final-Reviews.json | 1,311 | Imported 1311 reviews for the whole system. 0 already current or newer. Select a reviewer to read their submissions. | (1311) | 1,244 | Passed |
| reviews/DF-001/SUBMISSION.json | 92 | Imported 92 reviews for DF-001. 0 already current or newer. Select a reviewer to read their submissions. | (92) | 83 | Passed |
| reviews/DF-002/SUBMISSION.json | 85 | Imported 85 reviews for DF-002. 0 already current or newer. Select a reviewer to read their submissions. | (85) | 79 | Passed |
| reviews/DF-003/SUBMISSION.json | 46 | Imported 46 reviews for DF-003. 0 already current or newer. Select a reviewer to read their submissions. | (46) | 41 | Passed |
| reviews/DF-004/SUBMISSION.json | 51 | Imported 51 reviews for DF-004. 0 already current or newer. Select a reviewer to read their submissions. | (51) | 45 | Passed |
| reviews/DF-005/SUBMISSION.json | 46 | Imported 46 reviews for DF-005. 0 already current or newer. Select a reviewer to read their submissions. | (46) | 41 | Passed |
| reviews/DF-006/SUBMISSION.json | 52 | Imported 52 reviews for DF-006. 0 already current or newer. Select a reviewer to read their submissions. | (52) | 46 | Passed |
| reviews/DF-007/SUBMISSION.json | 97 | Imported 97 reviews for DF-007. 0 already current or newer. Select a reviewer to read their submissions. | (97) | 93 | Passed |
| reviews/DF-008/SUBMISSION.json | 88 | Imported 88 reviews for DF-008. 0 already current or newer. Select a reviewer to read their submissions. | (88) | 83 | Passed |
| reviews/DF-009/SUBMISSION.json | 110 | Imported 110 reviews for DF-009. 0 already current or newer. Select a reviewer to read their submissions. | (110) | 102 | Passed |
| reviews/DF-010/SUBMISSION.json | 43 | Imported 43 reviews for DF-010. 0 already current or newer. Select a reviewer to read their submissions. | (43) | 37 | Passed |
| reviews/DF-011/SUBMISSION.json | 42 | Imported 42 reviews for DF-011. 0 already current or newer. Select a reviewer to read their submissions. | (42) | 39 | Passed |
| reviews/DF-012/SUBMISSION.json | 77 | Imported 77 reviews for DF-012. 0 already current or newer. Select a reviewer to read their submissions. | (77) | 73 | Passed |
| reviews/DF-013/SUBMISSION.json | 23 | Imported 23 reviews for DF-013. 0 already current or newer. Select a reviewer to read their submissions. | (23) | 22 | Passed |
| reviews/DF-014/SUBMISSION.json | 96 | Imported 96 reviews for DF-014. 0 already current or newer. Select a reviewer to read their submissions. | (96) | 91 | Passed |
| reviews/DF-015/SUBMISSION.json | 66 | Imported 66 reviews for DF-015. 0 already current or newer. Select a reviewer to read their submissions. | (66) | 62 | Passed |
| reviews/DF-016/SUBMISSION.json | 56 | Imported 56 reviews for DF-016. 0 already current or newer. Select a reviewer to read their submissions. | (56) | 52 | Passed |
| reviews/DF-017/SUBMISSION.json | 27 | Imported 27 reviews for DF-017. 0 already current or newer. Select a reviewer to read their submissions. | (27) | 24 | Passed |
| reviews/DF-018/SUBMISSION.json | 28 | Imported 28 reviews for DF-018. 0 already current or newer. Select a reviewer to read their submissions. | (28) | 26 | Passed |
| reviews/DF-019/SUBMISSION.json | 9 | Imported 9 reviews for DF-019. 0 already current or newer. Select a reviewer to read their submissions. | (9) | 8 | Passed |
| reviews/DF-020/SUBMISSION.json | 58 | Imported 58 reviews for DF-020. 0 already current or newer. Select a reviewer to read their submissions. | (58) | 55 | Passed |
| reviews/DF-021/SUBMISSION.json | 11 | Imported 11 reviews for DF-021. 0 already current or newer. Select a reviewer to read their submissions. | (11) | 8 | Passed |
| reviews/DF-022/SUBMISSION.json | 10 | Imported 10 reviews for DF-022. 0 already current or newer. Select a reviewer to read their submissions. | (10) | 8 | Passed |
| reviews/DF-024/SUBMISSION.json | 17 | Imported 17 reviews for DF-024. 0 already current or newer. Select a reviewer to read their submissions. | (17) | 16 | Passed |
| reviews/DF-025/SUBMISSION.json | 13 | Imported 13 reviews for DF-025. 0 already current or newer. Select a reviewer to read their submissions. | (13) | 12 | Passed |
| reviews/DF-026/SUBMISSION.json | 23 | Imported 23 reviews for DF-026. 0 already current or newer. Select a reviewer to read their submissions. | (23) | 21 | Passed |
| reviews/DF-027/SUBMISSION.json | 25 | Imported 25 reviews for DF-027. 0 already current or newer. Select a reviewer to read their submissions. | (25) | 22 | Passed |
| reviews/DF-028/SUBMISSION.json | 40 | Imported 40 reviews for DF-028. 0 already current or newer. Select a reviewer to read their submissions. | (40) | 38 | Passed |
| reviews/DF-029/SUBMISSION.json | 6 | Imported 6 reviews for DF-029. 0 already current or newer. Select a reviewer to read their submissions. | (6) | 5 | Passed |
| reviews/DF-031/SUBMISSION.json | 13 | Imported 13 reviews for DF-031. 0 already current or newer. Select a reviewer to read their submissions. | (13) | 12 | Passed |

The re-export differs from the imported file only in `exportedAt`, the export time, as expected. Record order in the re-export was identical.

## Consolidated export: Compare dialog per flow

After importing the consolidated file, the Compare dialog of each flow was opened. Its overview must list one row per submitted item of the flow, and the whole-flow notes shown must equal the exported notes.

| Flow | Overview rows | Expected | Summary shown | Notes identical |
|---|---|---|---|---|
| DF-001 | 83 | 83 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-002 | 79 | 79 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-003 | 41 | 41 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-004 | 45 | 45 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-005 | 41 | 41 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-006 | 46 | 46 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-007 | 93 | 93 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-008 | 83 | 83 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-009 | 102 | 102 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-010 | 37 | 37 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-011 | 39 | 39 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-012 | 73 | 73 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-013 | 22 | 22 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-014 | 91 | 91 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-015 | 62 | 62 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-016 | 52 | 52 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-017 | 24 | 24 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-018 | 26 | 26 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-019 | 8 | 8 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-020 | 55 | 55 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-021 | 8 | 8 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-022 | 8 | 8 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-024 | 16 | 16 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-025 | 12 | 12 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-026 | 21 | 21 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-027 | 22 | 22 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-028 | 38 | 38 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-029 | 5 | 5 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |
| DF-031 | 12 | 12 | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | Yes |

## Import guide check

The import guide published in [README.md](README.md#how-to-import) was followed step by step in two further clean profiles, once with the consolidated export and once with a flow file (`reviews/DF-025/SUBMISSION.json`). The messages the guide quotes are the ones the interface showed.

| Step | Consolidated export | Flow file |
|---|---|---|
| Team reviews summary before import | Choose a reviewer · 0 saved reviews | Choose a reviewer · 0 saved reviews |
| Import status | Imported 1311 reviews for the whole system. 0 already current or newer. Select a reviewer to read their submissions. | Imported 13 reviews for DF-025. 0 already current or newer. Select a reviewer to read their submissions. |
| Summary after import, no profile chosen | Choose a reviewer · 1311 saved reviews | Choose a reviewer · 13 saved reviews |
| Compare on the whole flow, no profile chosen | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only | 1 reviewer submitted · 0 approved · 0 rejected · 1 notes only |
| Summary with the Mahmoud Hamam profile | Mahmoud Hamam · 1311 saved reviews | Mahmoud Hamam · 13 saved reviews |
| Submitted reviews count | (1311) | (13) |
| Whole-flow item status with the profile | Notes submitted | Notes submitted |

## Union and consistency check

- Flow files: 1,350 records in total, 1,286 distinct after removing the answers repeated across flows.
- Every distinct record equals its consolidated record, field for field.
- Consolidated records found in no flow file: 25, exactly the 11 rule-library rules and the 14 answers that no flow links (CF-022, CF-025, Q-001, Q-017, Q-019, Q-021, Q-022, Q-025, Q-026, Q-027, Q-028, Q-029, Q-030, Q-031).
- The consolidated export covers 1,244 flow-bound items, 11 rule-library rules and 56 answers: 1,311 records.

## Revalidation before submission

Before submission, all 233 findings and 1,255 review items were revalidated against the source, the build 19 observations and the handoff.

- Findings by class: Supported by available evidence 186; Partially supported 3; Requires correction 23; Requires business decision 21.
- Design decisions changed from the drafts: 184 of 1,255.
- Text corrections applied to the review documents, with an audit trail in [REVIEW_COVERAGE.md](../reports/REVIEW_COVERAGE.md#9-phase-7-revalidation): 75.

## Validation history

- The first complete validation run stopped being trusted when the import-guide walk showed that the test harness read the explorer's status line before the import had finished. The harness was corrected to wait for the explorer's final message, and every file was validated again from the start.
- Before publication, two corrections were made through the explorer's own review dialog, with every decision unchanged. One note (`DF-028/DS-242/UI-244`) was reworded because a common two-word phrase in it matched the confidentiality scanner's pattern for HTTP authorization headers. Fifteen whole-flow notes that stated their evidence basis only within the text received the closing evidence sentence that every other note carries. After each correction, all 30 files were exported again. Only the final export set is published, and every result above refers to it; the earlier sets are kept, unpublished, in the private working area.

## Limitations

- The profiles were dedicated and headless. The validation shows that a clean installation of the explorer imports and shows the files exactly. It does not show the state of any other browser, including Mahmoud Hamam's everyday Chrome profile, until the files are imported there.
- The validation checks fidelity of the submission, not the correctness of the underlying engineering assessments. Their evidence basis is stated in each note and in each flow review.
