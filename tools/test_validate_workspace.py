"""Mutation tests for the review and submission rules of tools/validate_workspace.py.

Usage:
    python3 -I -B tools/test_validate_workspace.py

Each case changes text of one review file *in memory* (the validator's read() is
wrapped), runs the link and review checks, and expects a specific failure. No file
in the workspace is changed. The unchanged workspace must produce no failure. When a
review file is edited, a case whose anchor text no longer exists stops with
"mutation anchor not found": update the anchor, never the expected failure.
"""
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import validate_workspace as v

REAL_READ = v.read
inv = v.Inventory()
_, confirmed = v.check_scope(inv)
docs = (sorted(ROOT.glob('*.md')) + sorted(v.REVIEWS.rglob('*.md'))
        + sorted((ROOT / 'reports').glob('*.md')) + sorted(v.WORKBOOKS.glob('*.md'))
        + sorted(v.SUBMISSIONS.glob('*.md')))

def run(mut=None):
    def fake(path):
        text = REAL_READ(path)
        if mut and Path(path).resolve() == (ROOT / mut[0]).resolve():
            pairs = mut[1] if isinstance(mut[1], list) else [(mut[1], mut[2])]
            for old, new in pairs:
                assert text.count(old) >= 1, 'mutation anchor not found: %r' % old[:60]
                text = text.replace(old, new, 1)
        return text
    v.read = fake
    v._anchors.clear()
    try:
        msgs = []
        for chk in (v.check_links(docs), v.check_reviews(inv, confirmed), v.check_submissions(inv)):
            for item in getattr(chk, 'fails', getattr(chk, 'failures', [])):
                msgs.append(str(item))
        return msgs
    finally:
        v.read = REAL_READ
        v._anchors.clear()

R = 'reviews/DF-025/REVIEW.md'
Q = 'reviews/QUESTIONS_AND_CONFLICTS.md'
S = 'reviews/SHARED_FINDINGS.md'
G = 'reports/FINDINGS_REGISTER.csv'
SJ = 'reviews/DF-025/SUBMISSION.json'
CJ = 'submissions/Mahmoud-Hamam-Final-Reviews.json'
CK = 'submissions/CHECKSUMS.sha256'
RG = 'submissions/SUBMISSION_REGISTER.csv'
CASES = [
 ('section 14 differs from section 3', (R, '| `DF-025/DS-203` | Approve | Partial Match |', '| `DF-025/DS-203` | Approve | Verified Match |'), 'differs from its assessment'),
 ('missing DS block', (R, '### DS-204 · Read shopping introduction', '### Read shopping introduction'), 'one block per step'),
 ('missing screen-at-step row', (R, '| DS-204 | UI-167 |', '| DS-204 | UI-170 |'), 'screen-at-step item once'),
 ('missing image file', (R, '_05_Slide1-Locker-Access-EN.png" width="200"', '_05_Slide1-Locker-Access-XX.png" width="200"'), 'missing image'),
 ('image outside workspace', (R, 'src="screenshots/DF-025_PRE_UNMAPPED_01', 'src="https://example.invalid/DF-025_PRE_UNMAPPED_01'), 'relative path inside the workspace'),
 ('line anchor beyond file', (R, 'intro_screen.dart#L24-L27', 'intro_screen.dart#L24-L9999'), 'outside'),
 ('label lines differ from anchor', (R, '[`addPostFrameCallback` intro_screen.dart:24-27]', '[`addPostFrameCallback` intro_screen.dart:24-28]'), 'link text lines differ'),
 ('symbol not in cited lines', (R, '[`_goToLogin` onboarding_screen.dart:44-52]', '[`_goToSignUp` onboarding_screen.dart:44-52]'), 'symbol _goToSignUp not found'),
 ('unregistered evidence', (R, '| Evidence IDs | DF-025-E006, DF-025-E007, DF-025-E018', '| Evidence IDs | DF-025-E099, DF-025-E007, DF-025-E018'), 'DF-025-E099 is cited but not registered'),
 ('evidence defined twice', (R, '| DF-025-E031 | Source citation |', '| DF-025-E030 | Source citation |'), 'defined more than once'),
 ('missing evidence location', (R, '`local/evidence/DF-025/screenshots/DF-025_PRE_UNMAPPED_01_Notification-Prompt-Over-Splash.png` |', '`local/evidence/DF-025/screenshots/DF-025_PRE_UNMAPPED_01_Missing.png` |'), 'does not exist'),
 ('baseline ID without file', (R, 'RTB-E008, RTB-E010 |', 'RTB-E098, RTB-E010 |'), 'RTB-E098 has no file'),
 ('undefined finding cited', (R, '| Findings | DF-025-F002 |', '| Findings | DF-025-F009 |'), 'DF-025-F009'),
 ('pair rule: Partial Match without evidence', (R, '| Implementation assessment | Partial Match |\n| Evidence status | Verified |\n| Evidence confidence | High |\n| Evidence IDs | DF-025-E005', '| Implementation assessment | Partial Match |\n| Evidence status | Not Collected |\n| Evidence confidence | High |\n| Evidence IDs | DF-025-E005'), 'Partial Match requires'),
 ('decision without evidence IDs', (R, '| `DF-025/DS-202/UI-191` | Approve | Verified Match | Verified | DF-025-E005, DF-025-E016, DF-025-E022 |', '| `DF-025/DS-202/UI-191` | Approve | Verified Match | Verified | — |'), 'needs evidence IDs'),
 ('whole flow decided while an item is Pending', (R, '| `DF-025/DS-205` | Notes only |', '| `DF-025/DS-205` | Pending |'), 'whole-flow decision stays Pending'),
 ('vocabulary: bad design decision', (R, '| DS-202 | UI-191 | Sites 1341:637 | Locker access onboarding: Screen | Approve |', '| DS-202 | UI-191 | Sites 1341:637 | Locker access onboarding: Screen | Approved |'), 'value must be one of'),
 ('draft status vocabulary', (R, '| Draft status | Review Draft Complete,', '| Draft status | Done,'), 'draft status must list'),
 ('acceptance criteria count', (R, '| AC-3 | DS-205 exposes Done. | Observed: *Done* (Arabic *تم*) appears on slide 3 only; met | Verified | DF-025-E007, DF-025-E018 |\n', ''), 'acceptance criteria rows'),
 ('finding status vocabulary', (R, '| Status | Draft |\n\n### DF-025-F002', '| Status | Open |\n\n### DF-025-F002'), 'status must be one of'),
 ('tracker mismatch', ('SCOPE.md', '| DF-025 | Awaiting approval | — | Q-018 (Branch) | 4 / 4 |', '| DF-025 | Awaiting approval | — | Q-018 (Branch) | 3 / 4 |'), 'steps reviewed / total reads 3'),
 ('open Q mismatch', ('SCOPE.md', '| 11 / 11 | APK, Flutter, CMS | 1 | 4 |', '| 11 / 11 | APK, Flutter, CMS | 0 | 4 |'), 'open Q reads 0'),
 ('answer status vocabulary', (Q, '| Answer status | Drafted |', '| Answer status | Maybe |'), 'answer status must be one of'),
 ('missing Q anchor', (Q, '<a id="q-018"></a>', ''), 'missing anchor #q-018'),
 ('SYS finding defined outside SHARED_FINDINGS', (R, '### DF-025-F004 ·', '### SYS-F005 · duplicate\n\n### DF-025-F004 ·'), 'defined only in reviews/SHARED_FINDINGS.md'),
 ('whole flow decided while an item is Pending (both sections)', (R, [('| Design decision | Notes only |', '| Design decision | Pending |'), ('| `DF-025/DS-202` | Notes only |', '| `DF-025/DS-202` | Pending |')], None), 'whole-flow decision stays Pending'),
 ('label "lines" form differs from anchor', ('reviews/DF-031/REVIEW.md', '[`acceptLanguageHeader` in the request interceptor, lines 16-26]', '[`acceptLanguageHeader` in the request interceptor, lines 16-27]'), 'link text lines differ'),
 ('VB: missing rule block', ('reviews/VENDOR_BANKING.md', '### DR-209 · Bank selection', '### Bank selection'), 'one block per Vendor banking rule'),
 ('VB: missing bank-board screen row', ('reviews/VENDOR_BANKING.md', '| UI-266 | Design 4695:861 |', '| UI-999 | Design 4695:861 |'), 'each bank-board screen once'),
 ('VB: missing Q/CF row', ('reviews/VENDOR_BANKING.md', '| CF-025 | Bank board as a whole', '| CF-099 | Bank board as a whole'), 'each linked Q and CF once'),
 ('VB: section 12 differs from section 3', ('reviews/VENDOR_BANKING.md', '| `DR-212` | Approve |', '| `DR-212` | Reject |'), 'differs from section 3'),
 ('VB: flow finding defined in area review', ('reviews/VENDOR_BANKING.md', '## 10. Findings', '## 10. Findings\n\n### DF-009-F001 · misplaced'), 'defined in SHARED_FINDINGS.md as SYS-Fnnn'),
 ('SYS finding cited but undefined', (R, 'is a shared finding: [SYS-F005]', 'is a shared finding: SYS-F099 and [SYS-F005]'), 'SYS-F099'),
 ('register: severity differs from block', (G, 'DF-025-F001,The first-run language choice can be bypassed,reviews/DF-025/REVIEW.md,DF-025,Incorrect Implementation,Low,', 'DF-025-F001,The first-run language choice can be bypassed,reviews/DF-025/REVIEW.md,DF-025,Incorrect Implementation,High,'), 'severity (proposed) reads'),
 ('register: block changed, register not rebuilt', (R, '| Severity (proposed) | Low |', '| Severity (proposed) | Medium |'), 'its block gives'),
 ('register: finding missing', (G, 'DF-025-F002,The slides have no Next or Previous controls,', 'DF-025-F099,The slides have no Next or Previous controls,'), 'DF-025-F002 (reviews/DF-025/REVIEW.md) is missing from the register'),
 ('register: row for undefined finding', (G, 'DF-025-F003,Status-bar icons', 'DF-025-F098,Status-bar icons'), 'DF-025-F098 is not defined'),
 ('register: duplicate row', (G, 'DF-025-F004,Notification permission', 'DF-025-F003,Notification permission'), 'listed more than once'),
 ('register: header changed', (G, 'ID,Title,Defined in,', 'ID,Name,Defined in,'), 'header must read'),
 ('register: shared reference not copied', (G, 'UX Friction,Low,P3,Not Applicable,Verified,High,Requires Product Decision,None,Draft', 'UX Friction,Low,P3,Not Applicable,Verified,High,Requires Product Decision,SYS-F005,Draft'), 'DF-025-F004 shared reference must list None'),
 ('register: title differs from heading', (G, 'DF-025-F001,The first-run language choice can be bypassed,', 'DF-025-F001,The language choice can be bypassed,'), 'title differs'),
 ('register: wrong defining file', (G, 'DF-025-F002,The slides have no Next or Previous controls,reviews/DF-025/REVIEW.md,', 'DF-025-F002,The slides have no Next or Previous controls,reviews/DF-024/REVIEW.md,'), 'is defined in reviews/DF-025/REVIEW.md'),
 ('index: whole-flow assessment differs from review', ('reviews/README.md', '| 1 | DF-025 · Explore the introductory slides | [REVIEW.md](DF-025/REVIEW.md) | Review Draft Complete, Static Assessment Complete, Runtime Fully Verified, Awaiting Mahmoud Approval | Partial Match |', '| 1 | DF-025 · Explore the introductory slides | [REVIEW.md](DF-025/REVIEW.md) | Review Draft Complete, Static Assessment Complete, Runtime Fully Verified, Awaiting Mahmoud Approval | Verified Match |'), 'whole-flow implementation / design in the index read Verified Match'),
 ('index: title differs from explorer', ('reviews/README.md', '| 1 | DF-025 · Explore the introductory slides |', '| 1 | DF-025 · Explore the slides |'), 'index title differs from the explorer title'),
 ('index: review without index row', ('reviews/README.md', '| 1 | DF-025 · Explore the introductory slides |', '| 1 | Explore the introductory slides |'), 'DF-025 needs exactly one flow index row'),
 ('image under local/ does not render', (R, 'src="screenshots/DF-025_PRE_UNMAPPED_01', 'src="../../local/evidence/DF-025/screenshots/DF-025_PRE_UNMAPPED_01'), 'does not render in the repository'),
 ('screenshot copy not embedded in the review', (R, 'src="screenshots/DF-025_PRE_UNMAPPED_01_Notification-Prompt-Over-Splash.png"', 'src="screenshots/DF-025_PRE_UNMAPPED_02_Language-Picker-First-Launch.png"'), 'not embedded in reviews/DF-025/REVIEW.md'),
 ('submission: decision differs from section 14', (SJ, '"key": "DF-025/DS-204/UI-167",\n      "reviewer": "Mahmoud Hamam",\n      "decision": "approved"', '"key": "DF-025/DS-204/UI-167",\n      "reviewer": "Mahmoud Hamam",\n      "decision": "rejected"'), 'differs from the submitted'),
 ('submission: reviewer changed', (SJ, '"reviewer": "Mahmoud Hamam",\n  "reviews": [', '"reviewer": "Another Reviewer",\n  "reviews": ['), 'reviewer must be Mahmoud Hamam'),
 ('submission: scope of another flow', (SJ, '"flowId": "DF-025"', '"flowId": "DF-024"'), 'scope must be'),
 ('submission: unknown review key', (SJ, '"key": "DF-025/DS-204/UI-167"', '"key": "DF-025/DS-999"'), 'unknown review key'),
 ('submission: invalid timestamp', (SJ, '"updatedAt": "2026-', '"updatedAt": "26-'), 'updatedAt must be an ISO timestamp'),
 ('submission: invalid decision', (SJ, '"decision": "approved"', '"decision": "maybe"'), 'decision must be one of'),
 ('submission: not a native export', (SJ, '"format": "3lababee-flow-reviews"', '"format": "other"'), 'not a native explorer export'),
 ('consolidated: notes edited', (CJ, '"notes": "', '"notes": "Edited. '), 'differs from reviews/'),
 ('consolidated: unknown key', (CJ, '"key": "DR-052"', '"key": "DR-999"'), 'unknown review key'),
 ('checksums: hash differs', (CK, '5d74b58ff453de56021c57e4db1aa619de565684eaec4d268143d00dc86d9c73  reviews/DF-025/SUBMISSION.json', '0d74b58ff453de56021c57e4db1aa619de565684eaec4d268143d00dc86d9c73  reviews/DF-025/SUBMISSION.json'), 'checksum mismatch for reviews/DF-025/SUBMISSION.json'),
 ('checksums: file not listed', (CK, '  reviews/DF-025/SUBMISSION.json', '  reviews/DF-025/SUBMISSION.jsonx'), 'reviews/DF-025/SUBMISSION.json is not listed'),
 ('submission register: count differs', (RG, 'DF-025,Explore the introductory slides,Account and onboarding,Customer,Mahmoud Hamam,12,12,9', 'DF-025,Explore the introductory slides,Account and onboarding,Customer,Mahmoud Hamam,12,12,10'), 'DF-025 Approved must be'),
 ('submission register: header changed', (RG, 'Flow ID,Flow Name,', 'Flow,Flow Name,'), 'header must be'),
 ('review: submission count differs', (R, '| Missing review items | 0 |', '| Missing review items | 7 |'), 'Missing review items must be'),
 ('review: submission section missing', (R, '## Flow Explorer Submission', '## Explorer Submission'), 'section "Flow Explorer Submission" missing'),
 ('review: submission file not linked', (R, '[SUBMISSION.json](SUBMISSION.json) (SHA-256', '[export](SUBMISSION.md) (SHA-256'), 'must link SUBMISSION.json'),
 ('register: affected flows must start with own flow', (G, 'reviews/DF-025/REVIEW.md,DF-025,UX Friction', 'reviews/DF-025/REVIEW.md,DF-024,UX Friction'), 'must start with its own flow'),
]

# Screenshot publication copies (reviews/DF-xxx/screenshots/): byte-level cases call
# check_screenshot_folder directly with altered in-memory copies of the DF-025 folder.
import struct, zlib
SHOTS = ROOT / 'reviews' / 'DF-025' / 'screenshots'
RAW = ROOT / 'local' / 'evidence' / 'DF-025' / 'screenshots'
def chunk(kind, data):
    return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
def with_text(b):
    return b[:33] + chunk(b'tEXt', b'Comment\x00added') + b[33:]
def flip_pixel(b):
    i = b.index(b'IDAT') - 4
    n, = struct.unpack('>I', b[i:i + 4])
    data = bytearray(b[i + 8:i + 8 + n]); data[-1] ^= 1
    return b[:i] + chunk(b'IDAT', bytes(data)) + b[i + 12 + n:]
def run_shots(mut=None):
    entries = [(x.name, x.read_bytes()) for x in sorted(SHOTS.iterdir())]
    originals = {x.name: x.read_bytes() for x in RAW.glob('*.png')} if RAW.is_dir() else None
    if mut:
        entries = mut(entries)
    c = v.Check('screenshots')
    v.check_screenshot_folder(c, 'DF-025', entries, REAL_READ(ROOT / R), originals)
    return ['%s: %s' % f for f in c.fails]
first = lambda e: e[0]
SHOT_CASES = [
 ('screenshot: non-PNG file', lambda e: e + [('DF-025_notes.txt', b'note')], 'must start with DF-025_ and end in .png'),
 ('screenshot: another flow\'s name', lambda e: e + [('DF-024_X_01_Other-Flow.png', first(e)[1])], 'must start with DF-025_'),
 ('screenshot: nested folder', lambda e: e + [('raw', None)], 'nested folder'),
 ('screenshot: truncated PNG', lambda e: [(first(e)[0], first(e)[1][:500])] + e[1:], 'not a valid PNG'),
 ('screenshot: metadata chunk kept', lambda e: [(first(e)[0], with_text(first(e)[1]))] + e[1:], 'metadata chunk(s) tEXt'),
 ('screenshot: pixels differ from raw capture', lambda e: [(first(e)[0], flip_pixel(first(e)[1]))] + e[1:], 'image data differs'),
 ('screenshot: no raw capture of that name', lambda e: e + [('DF-025_PRE_UNMAPPED_99_Not-Captured.png', first(e)[1])], 'no raw capture'),
]

base = run()
shot_base = run_shots()
print('baseline failures:', len(base) + len(shot_base))
for m in base + shot_base: print('  ', m)
ok, caught = not base and not shot_base, 0
for name, mut, expect in CASES:
    got = run(mut)
    hit = bool(got) if expect is None else any(expect in m for m in got)
    ok &= hit
    caught += hit
    print('%-4s %-48s %s' % ('PASS' if hit else 'MISS', name, (got[0] if got else 'no failure')[:150]))
for name, mut, expect in SHOT_CASES:
    if not RAW.is_dir() and 'raw capture' in name:
        print('SKIP %-48s local/ absent' % name)
        continue
    got = run_shots(mut)
    hit = any(expect in m for m in got)
    ok &= hit
    caught += hit
    print('%-4s %-48s %s' % ('PASS' if hit else 'MISS', name, (got[0] if got else 'no failure')[:150]))
total = len(CASES) + len(SHOT_CASES)
print('%d of %d mutations caught; baseline %s' % (caught, total, 'clean' if not base and not shot_base else 'FAILING'))
print('ALL CAUGHT' if ok else 'SOME MUTATIONS NOT CAUGHT')
raise SystemExit(0 if ok else 1)
