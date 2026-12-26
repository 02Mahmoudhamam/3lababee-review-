"""Validate the derived review artifacts of this workspace.

Usage:
    python3 tools/validate_workspace.py        run every check
    python3 tools/validate_workspace.py -v     list every problem (default: first 25 per check)

This check is separate from tools/verify.py, which verifies the SHA-256
reference baseline in references.json. It never changes a file. It compares the
workbooks, FLOWS.md, SCOPE.md, PLAN.md, reviews/ and README.md with the Flow
Explorer data and the handoff documents, re-checks every review_matrix.csv row
against the source snapshot, checks the VS Code tasks, and looks for unexpected
changes around the protected areas. Output names paths, line numbers, record IDs and categories
only, never file content. Exit status 0 means no check failed; warnings do not
fail the run.
"""
import csv
import datetime
import hashlib
import importlib.util
import io
import json
import re
import struct
import sys
import unicodedata
import zlib
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[1]
HANDOFF = ROOT / 'local' / 'handoff'
WORKBOOKS = ROOT / 'local' / 'workbooks'
REVIEWS = ROOT / 'reviews'
LOCAL = ROOT / 'local'
PROTECTED_DIRS = ('local/originals', 'local/handoff', 'local/source')

# Control files that references.json does not cover. A deliberate change to one
# of them must update its hash here in the same change and be recorded in the
# README change record. Never update a hash only to make this check pass.
PINNED = {
    # Phase 2 (2026-12-23): instructions updated for the confirmed scope (D01, D11). Old hash 983f0410…315b.
    # Phases 3-6 (2026-12-23): drafting authorization and review layout (D12). Old hash 01fdfe68…610c.
    # Language policy (2026-12-26): English only for every deliverable and message. Old hash 69b0e685…89481d.
    # Screenshot publication rule (2026-12-26): sanitized review screenshots only. Old hash 5b719ffa…5f5b6.
    # Phase 7 authorization and submission-export exception (2026-12-26). Old hash 94a3cdfc…dbf34.
    'AGENTS.md': '8f3ed4a1d52e0cd07b7b062654b44f0ef6113a6a687ae8ac1d0fed6260078ffc',
    'CLAUDE.md': '8f3ed4a1d52e0cd07b7b062654b44f0ef6113a6a687ae8ac1d0fed6260078ffc',
    'references.json': 'fc65db6aec8bc63064b2ea6a8091d2a4de7a5d8fd632114580ed5b1ac1a1a4a4',
    'tools/verify.py': '5581841421ea8aee341a9c26a24cd63e67b3a8480e0af20c632e9d593845abd8',
    # Phase 2 (2026-12-23): validation tasks added (D11). Old hash 9c4568d1…bc4d.
    '.vscode/tasks.json': '8c10ddca11ced837456bf80a158b459a6b5b38bd4c6917409c9cfe4f6a916b27',
    # GitHub publication (2026-12-24): exclusions strengthened before the first commit. Old hash 68074003…5d3f.
    '.gitignore': '4a98d7971fc7edffdd8414be108ad0fcd6ac30b1578d72572dbe6546ac2c5421',
}
# '.git' joined the layout with the authorized GitHub publication (2026-12-24).
# 'submissions' joined it with the authorized explorer submission publication (2026-12-26).
ROOT_LAYOUT = {'README.md', 'AGENTS.md', 'CLAUDE.md', 'SCOPE.md', 'FLOWS.md', 'TRACEABILITY.md',
               'PLAN.md', 'review_matrix.csv', 'references.json', '.gitignore', '.vscode', 'local',
               'reviews', 'reports', 'tools', '.git', 'submissions'}
TOOLS = {'verify.py', 'redact.py', 'validate_workspace.py', 'test_validate_workspace.py', 'findings_register.py'}
OWNER = 'Mahmoud Hamam'
SUPPLEMENTARY = 'vendor-banking'          # cross-flow review area without a flow ticket (D10)
VS_TASKS = {                               # label -> command arguments (D11)
    'Verify references': ['tools/verify.py'],
    'Validate derived workspace': ['tools/validate_workspace.py'],
    'Validate workspace (all)': None,      # runs the two tasks above in sequence
}

ID_RE = re.compile(r'\b(?:DF|DS|UI|DR|Q|CF)-\d{3}\b')
RUNTIME_ONLY = {'Q-031'}                 # injected by the explorer script (README RD-06)
KNOWN_MISSING_ANCHORS = {'Q-029', 'Q-031'}  # absent from BUSINESS_RULES.md (RD-06, RD-07)

# Decision dimensions. The first value of each is the neutral default.
VOCAB = {
    'Design decision': ('Pending', 'Approve', 'Reject', 'Notes only'),
    'Implementation assessment': ('Unverified', 'Verified Match', 'Partial Match',
                                  'Confirmed Mismatch', 'Missing', 'Not Applicable'),
    'Evidence status': ('Not Collected', 'Partially Collected', 'Verified', 'Conflicting',
                        'Unavailable'),
    'Recommendation type': ('Not selected', 'Keep', 'Clarify', 'Simplify', 'Redesign', 'Implement',
                            'Correct', 'Remove', 'Defer', 'Requires Product Decision'),
    'Severity': ('Not rated', 'Critical', 'High', 'Medium', 'Low', 'Informational'),
    'Business priority': ('Not set', 'P1', 'P2', 'P3', 'P4'),
    'Evidence confidence': ('Not assessed', 'High', 'Medium', 'Low'),
    'Implementation effort': ('Not estimated', 'Small', 'Medium', 'Large'),
}
TRACKER_VOCAB = {
    'Assignment status': ('Confirmed', 'Withdrawn'),
    'Review status': ('Not started', 'In progress', 'Evidence complete', 'Draft findings',
                      'Awaiting approval', 'Approved', 'Submitted', 'Exported'),
    'Mahmoud approval': ('Pending', 'Approved', 'Returned'),
    'Explorer submission': ('Not submitted', 'Submitted'),
    'Export status': ('Not exported', 'Exported', 'Re-export needed'),
}
TRACKER_HEADER = ['Flow ID', 'Review status', 'Dependencies', 'Blocking decision',
                  'Steps reviewed / total', 'Design decisions completed',
                  'Implementation assessments completed', 'Evidence coverage', 'Open Q',
                  'Unresolved findings', 'Mahmoud approval', 'Explorer submission', 'Export status']
SCOPE_HEADER = ['Flow ID', 'Official title', 'Domain', 'Primary actor', 'Review owner',
                'Assignment status', 'Confirmation source', 'Confirmation date']
SUPPORT_HEADER = ['Reference', 'Title', 'Treatment', 'Review owner']
# Technical traceability (review_matrix.csv). Paths are relative to these roots.
TRACE_HEADER = ['flow', 'layer', 'status', 'root', 'path', 'symbol', 'lines', 'detail']
TRACE_LAYERS = ('entry', 'route', 'screen', 'state', 'usecase', 'repository', 'api_client',
                'controller', 'service', 'entity', 'migration', 'cms', 'external', 'device')
TRACE_STATUS = ('confirmed', 'probable', 'unverified', 'missing', 'n/a')
SOURCE = ROOT / 'local' / 'source'
TRACE_ROOTS = {
    'mobile': SOURCE / 'mobile-codex-release-feedback-20261025',
    'backend': SOURCE / '3lababee-new' / 'src' / 'main' / 'kotlin' / 'org' / 'cyber' / 'alababee',
    'resources': SOURCE / '3lababee-new' / 'src' / 'main' / 'resources',
    'cms': SOURCE / '3lababee-cms-portal-only',
}
LAYERS = ('Figma', 'APK', 'Flutter', 'API', 'Backend', 'DB', 'CMS', 'External')
WORKBOOK_SECTIONS = ['## DF', '### Steps', '### Step evidence', '### Alternatives and handoffs',
                     '### Acceptance criteria', '### Dependencies', '### Open decisions',
                     '### Rules for this ticket', '### Screen references', '## Review checklist',
                     '### rules', '### qs', '### conflicts']
TEMPLATE_SECTIONS = ['Summary', '1. Flow identity and assignment', '2. Flow definition',
                     '3. Step assessment', '4. Screen assessment', '5. Rule assessment',
                     '6. Six-perspective analysis', '7. Runtime observations', '8. Source traceability',
                     '9. Negative scenarios', '10. Evidence register', '11. Questions and conflicts',
                     '12. Findings', '13. Recommendations', '14. Proposed decisions',
                     '15. Remaining limitations', "16. Mahmoud's final approval", 'Shared answer record']
# Review layout (D12): one folder per flow, plus shared records in reviews/.
REVIEW_FILES = {'REVIEW.md', 'EVIDENCE.md', 'FINDINGS.md', 'RECOMMENDATIONS.md', 'DECISIONS.md',
                'SUBMISSION.json'}   # SUBMISSION.json: the flow's native explorer export (2026-12-26)
SHARED_REVIEW_FILES = {'TEMPLATE.md', 'README.md', 'RUNTIME.md', 'QUESTIONS_AND_CONFLICTS.md',
                       'SHARED_FINDINGS.md', 'VENDOR_BANKING.md'}
# GitHub publication (2026-12-26): a flow folder may hold screenshots/, the sanitized
# publication copies of its review screenshots. Raw captures stay in local/evidence/.
SCREENSHOT_DIR = 'screenshots'
PNG_SIGNATURE = b'\x89PNG\r\n\x1a\n'
PNG_PUBLIC_CHUNKS = {'IHDR', 'PLTE', 'IDAT', 'IEND', 'tRNS', 'sRGB', 'gAMA', 'cHRM', 'sBIT', 'pHYs'}
# Vendor banking review (D10): a supplementary area without a DF ticket. Its findings are SYS-Fnnn.
VB_SECTIONS = ['Summary', '1. Scope and record sets', '2. Business definition', '3. Rule assessment',
               '4. Screen assessment', '5. Technical traceability', '6. Six-perspective analysis',
               '7. Negative scenarios', '8. Evidence register', '9. Questions and conflicts',
               '10. Findings', '11. Recommendations', '12. Proposed decisions',
               '13. Remaining limitations', "14. Mahmoud's final approval"]
DRAFT_STATUS = ('Review Draft Complete', 'Static Assessment Complete', 'Runtime Partially Verified',
                'Runtime Fully Verified', 'Evidence Blocked', 'Awaiting Mahmoud Approval',
                'Officially Submitted')
FINDING_STATUS = ('Draft', 'Approved', 'Withdrawn', 'Closed')
ANSWER_STATUS = ('Not drafted', 'Drafted', 'Approved by Mahmoud', 'Submitted', 'Superseded by decision')
FINDING_RE = re.compile(r'\b(?:DF-\d{3}|SYS)-F\d{3}\b')
EVIDENCE_RE = re.compile(r'\b(?:DF-\d{3}|SYS)-E\d{3}\b')
BASELINE_RE = re.compile(r'\b(?:RTB|SCP)-E\d{3}\b')
LIMIT = 25
# Explorer submissions (2026-12-26): native exports published under reviews/DF-xxx/ and submissions/.
SUBMISSIONS = ROOT / 'submissions'
CONSOLIDATED = 'Mahmoud-Hamam-Final-Reviews.json'
SUBMISSION_FILES = {'README.md', CONSOLIDATED, 'SUBMISSION_REGISTER.csv', 'VALIDATION_REPORT.md', 'CHECKSUMS.sha256'}
EXPORT_FORMAT = '3lababee-flow-reviews'
EXPLORER_DECISIONS = {'approved': 'Approve', 'rejected': 'Reject', 'notes': 'Notes only'}
SUBMISSION_REGISTER_HEADER = ['Flow ID', 'Flow Name', 'Business Area', 'Primary Actor', 'Reviewer', 'Expected Decision Items',
                   'Submitted Decision Items', 'Approved', 'Rejected', 'Notes Only', 'Questions Answered',
                   'Conflicts Answered', 'Missing Items', 'Outstanding Decisions', 'Runtime Coverage',
                   'Submission Status', 'Import Validation Status', 'Submission File', 'SHA-256']
SUBMISSION_FIELDS = ['Flow ID', 'Reviewer', 'Submission date', 'Native submission status',
                     'Expected scoped decision items', 'Submitted scoped decision items', 'Approved count',
                     'Rejected count', 'Notes-only count', 'Linked questions answered', 'Linked conflicts answered',
                     'Missing review items', 'Pending management decisions', 'Runtime limitations',
                     'Native import validation status', 'Submission file']


# ---------------------------------------------------------------- utilities

def read(path):
    return path.read_text(encoding='utf-8')


def rel(path):
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def blank(match):
    return re.sub(r'[^\n]', ' ', match.group(0))


def strip_code(text, inline=True):
    """Blank fenced (and optionally inline) code, keeping offsets and line numbers."""
    text = re.sub(r'(?ms)^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$', blank, text)
    return re.sub(r'`[^`\n]*`', blank, text) if inline else text


def line_of(text, offset):
    return text.count('\n', 0, offset) + 1


def slug(heading):
    """Heading anchor as generated by GitHub and the VS Code Markdown preview."""
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', heading)
    text = re.sub(r'<[^>]+>', '', text).replace('`', '').replace('*', '').strip().lower()
    text = ''.join(c for c in text if unicodedata.category(c)[0] in 'LMN' or c in '-_ ')
    return text.replace(' ', '-')


_anchors = {}


def anchors(path):
    if path not in _anchors:
        text = strip_code(read(path), inline=False)
        seen, found = Counter(), set()
        for m in re.finditer(r'^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$', text, re.M):
            s = slug(m.group(1))
            found.add(s if seen[s] == 0 else '%s-%d' % (s, seen[s]))
            seen[s] += 1
        found |= set(re.findall(r'<a\s+(?:id|name)="([^"]+)"', text))
        _anchors[path] = found
    return _anchors[path]


def cells(line):
    s = line.strip()
    s = s[1:] if s.startswith('|') else s
    s = s[:-1] if s.endswith('|') and not s.endswith('\\|') else s
    return [c.strip() for c in re.split(r'(?<!\\)\|', s)]


def tables(text):
    """Yield (heading, header, rows) for each pipe table; rows are (line number, cells)."""
    lines = strip_code(text, inline=False).split('\n')
    heading, i = '', 0
    while i < len(lines):
        m = re.match(r'#{1,6}\s+(.*)', lines[i])
        if m:
            heading = m.group(1).strip()
        if (lines[i].startswith('|') and i + 1 < len(lines)
                and re.match(r'^\|(\s*:?-+:?\s*\|)+\s*$', lines[i + 1])):
            rows, j = [], i + 2
            while j < len(lines) and lines[j].startswith('|'):
                rows.append((j + 1, cells(lines[j])))
                j += 1
            yield heading, cells(lines[i]), rows
            i = j
            continue
        i += 1


def section(markdown, name):
    m = re.search(r'^### %s\n(.*?)(?=^### |^## |\Z)' % re.escape(name), markdown, re.M | re.S)
    return m.group(1) if m else None


def ids(text, prefix=None):
    found = list(dict.fromkeys(ID_RE.findall(text)))
    return [x for x in found if prefix is None or x.startswith(prefix + '-')]


def normalise_ticket(text):
    """Map the workbook's handoff link paths back to the explorer ticket's form."""
    return re.sub(r'\]\((?:(?:\./|\.\./handoff/)(?:BUSINESS_FLOWS|BUSINESS_RULES|SCREEN_INDEX)'
                  r'\.md)?#', '](#', text).rstrip('\n')


def load_redactor():
    spec = importlib.util.spec_from_file_location('redact', ROOT / 'tools' / 'redact.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------- reporting

class Check:
    def __init__(self, name):
        self.name, self.summary, self.fails, self.warns = name, '', [], []

    def fail(self, where, problem):
        self.fails.append((where, problem))

    def warn(self, where, problem):
        self.warns.append((where, problem))

    def report(self, verbose):
        status = 'FAIL' if self.fails else 'WARN' if self.warns else 'PASS'
        print('%-4s  %-16s %s' % (status, self.name, self.summary))
        for kind, items in (('fail', self.fails), ('warn', self.warns)):
            shown = items if verbose else items[:LIMIT]
            for where, problem in shown:
                print('      %s  %s  %s' % (kind, where, problem))
            if len(items) > len(shown):
                print('      ... %d more (use -v)' % (len(items) - len(shown)))
        return status


# ---------------------------------------------------------------- inventory

class Inventory:
    def __init__(self):
        html = read(HANDOFF / 'FLOW_EXPLORER.html')
        m = re.search(r'<script id="app-data" type="application/json">(.*?)</script>', html, re.S)
        data = json.loads(m.group(1))
        self.flow_list = data['flows']
        self.flows = {f['id']: f for f in data['flows']}
        self.review_flows = data['reviewFlows']
        self.groups = {k: v for k, v in self.review_flows.items() if k not in self.flows}
        self.steps = data['reviewSteps']
        self.step_flows = data['stepFlows']
        self.cards = data['cards']
        self.of_type = defaultdict(set)
        for cid, card in self.cards.items():
            self.of_type[card['type']].add(cid)
        self.known = (set(self.review_flows) | set(self.steps) | set(self.cards) | RUNTIME_ONLY)
        self.conflict_q = data['conflictQuestions']

    def decision_items(self, fid):
        """Explorer review items for one flow: flow, DS, UI at step or in flow, DR in flow."""
        spec, used, count = self.review_flows[fid], set(), 1
        for ds in spec['steps']:
            screens = self.steps[ds]['screens']
            used.update(screens)
            count += 1 + len(screens)
        count += len([u for u in spec['screens'] if u not in used])
        return count + len(self.flows[fid]['rules']) if fid in self.flows else count

    def decision_keys(self, fid):
        """Explorer item keys of one flow, in explorer order (README section 24.5)."""
        spec, keys, used = self.review_flows[fid], [fid], set()
        for ds in spec['steps']:
            keys.append('%s/%s' % (fid, ds))
            for u in self.steps[ds]['screens']:
                keys.append('%s/%s/%s' % (fid, ds, u))
                used.add(u)
        keys += ['%s/%s' % (fid, u) for u in spec['screens'] if u not in used]
        return keys + ['%s/%s' % (fid, r) for r in self.flows[fid]['rules']]

    def edges(self):
        out = {}
        for fid, flow in self.flows.items():
            for line in (section(flow['ticket'], 'Dependencies') or '').splitlines():
                m = re.match(r'- \[(DF-\d{3}) ·', line)
                if m:
                    out[(m.group(1), fid)] = ids(line, 'DS')
        return out

    def dependency_text(self, fid):
        """Documented dependencies of one flow, as SCOPE.md writes them."""
        edges = self.edges()
        up = sorted(u for u, d in edges if d == fid)
        down = sorted(d for u, d in edges if u == fid)
        parts = (['Upstream ' + ', '.join(up)] if up else []) + \
                (['Downstream ' + ', '.join(down)] if down else [])
        return ' · '.join(parts) or '—'

    def blocking(self, fid):
        """(scope label, blocking question) from the ticket's decision line."""
        m = re.match(r'(.*?)\s*\b(Q-\d{3})\b', self.flows[fid]['decision'])
        return m.group(1), m.group(2)

    def vendor_banking(self):
        """Vendor banking record sets, derived from the explorer data (D10)."""
        rule_flows = defaultdict(set)
        for fid, flow in self.flows.items():
            for r in flow['rules']:
                rule_flows[r].add(fid)
        rules = sorted(r for r in self.of_type['Rules'] if self.cards[r].get('domain') == 'Vendor banking')
        unlinked = [r for r in rules if not rule_flows[r]]
        linked = {r: sorted(rule_flows[r]) for r in rules if rule_flows[r]}
        in_flows = {u for f in self.flows.values() for u in f['screens']}
        in_groups = {u for g in self.groups.values() for u in g['screens']}
        screens = sorted({u for r in unlinked for u in ids(self.cards[r]['html'], 'UI')})
        orphan = [u for u in screens if u not in in_flows and u not in in_groups]
        return {'rules': rules, 'unlinked': unlinked, 'linked': linked, 'screens': screens,
                'orphan_screens': orphan}


def check_inventory(inv):
    c = Check('inventory')
    if len(inv.flow_list) != len(inv.flows):
        c.fail('FLOW_EXPLORER.html', 'duplicate flow IDs')
    expected_type = {'UI': 'Screens', 'DR': 'Rules', 'Q': 'Product questions',
                     'CF': 'Design decisions', 'DF': 'Prototype groups'}
    for cid, card in inv.cards.items():
        if card.get('type') != expected_type.get(cid.split('-')[0]):
            c.fail(cid, 'card type does not match its ID prefix')
    for fid, flow in inv.flows.items():
        spec = inv.review_flows.get(fid)
        if spec is None or spec['steps'] != flow['steps'] or spec['screens'] != flow['screens']:
            c.fail(fid, 'flow and review group disagree on steps or screens')
        for key, kind in (('steps', None), ('screens', 'Screens'), ('rules', 'Rules'),
                          ('qs', 'Product questions'), ('conflicts', 'Design decisions')):
            values = flow[key]
            if len(values) != len(set(values)):
                c.fail(fid, 'duplicate IDs in %s' % key)
            for x in values:
                ok = x in inv.steps and fid in inv.step_flows.get(x, ()) if kind is None \
                    else x in inv.of_type[kind]
                if not ok:
                    c.fail(fid, '%s is not a valid %s link' % (x, key))
    for gid in inv.groups:
        if gid not in inv.of_type['Prototype groups']:
            c.fail(gid, 'review group is neither a flow nor a prototype group')
    for ds, spec in inv.steps.items():
        for ui in spec['screens']:
            if ui not in inv.of_type['Screens']:
                c.fail(ds, 'unknown screen %s' % ui)
        for fid in inv.step_flows.get(ds, ()):
            if ds not in inv.review_flows.get(fid, {}).get('steps', ()):
                c.fail(ds, 'stepFlows names %s, which does not list the step' % fid)
    t = inv.of_type
    c.summary = ('%d flows, %d prototype groups, %d DS, %d UI, %d DR, %d Q (+%d runtime), %d CF; '
                 '%d flow decision items' % (
                     len(inv.flows), len(inv.groups), len(inv.steps), len(t['Screens']),
                     len(t['Rules']), len(t['Product questions']), len(RUNTIME_ONLY),
                     len(t['Design decisions']), sum(inv.decision_items(f) for f in inv.flows)))
    return c


def check_handoff(inv):
    c = Check('handoff')
    text = read(HANDOFF / 'BUSINESS_FLOWS.md')
    titles, ds_by_flow, current = {}, defaultdict(list), None
    for line in text.splitlines():
        m = re.match(r'^## (DF-\d{3}) (.+)$', line)
        if m:
            current = m.group(1)
            titles[current] = m.group(2).strip()
        elif line.startswith('## '):
            current = None
        m = re.match(r'^#### (DS-\d{3})\b', line)
        if m and current:
            ds_by_flow[current].append(m.group(1))
    for fid in sorted(set(titles) | set(inv.review_flows)):
        want = inv.flows[fid]['title'] if fid in inv.flows else inv.cards.get(fid, {}).get('title')
        if titles.get(fid) != want:
            c.fail('BUSINESS_FLOWS.md', '%s heading missing or title differs from the explorer' % fid)
        if sorted(ds_by_flow.get(fid, [])) != sorted(inv.review_flows.get(fid, {}).get('steps', [])):
            c.fail('BUSINESS_FLOWS.md', '%s step headings differ from the explorer' % fid)
    rules_ids = set(ids(' '.join(re.findall(r'<a\s+id="([^"]+)"', read(HANDOFF / 'BUSINESS_RULES.md')))))
    want = inv.of_type['Rules'] | inv.of_type['Product questions'] | inv.of_type['Design decisions']
    want |= RUNTIME_ONLY
    missing = want - rules_ids
    for x in sorted(missing - KNOWN_MISSING_ANCHORS):
        c.fail('BUSINESS_RULES.md', '%s has no anchor' % x)
    for x in sorted(rules_ids - want):
        c.fail('BUSINESS_RULES.md', '%s is not in the explorer' % x)
    ui_ids = set(ids(' '.join(re.findall(r'<a\s+id="([^"]+)"', read(HANDOFF / 'SCREEN_INDEX.md')))))
    for x in sorted(inv.of_type['Screens'] ^ ui_ids):
        c.fail('SCREEN_INDEX.md', '%s present in only one of index and explorer' % x)
    c.summary = ('BUSINESS_FLOWS, BUSINESS_RULES and SCREEN_INDEX agree with the explorer; '
                 'known gaps: %s' % ', '.join(sorted(missing & KNOWN_MISSING_ANCHORS)))
    return c


# ---------------------------------------------------------------- derived files

def check_workbooks(inv):
    c = Check('workbooks')
    files = {p.name for p in WORKBOOKS.iterdir()} if WORKBOOKS.is_dir() else set()
    expected = {fid + '.md' for fid in inv.flows}
    for name in sorted(expected - files):
        c.fail('local/workbooks/' + name, 'workbook missing')
    for name in sorted(files - expected):
        c.fail('local/workbooks/' + name, 'unexpected file')
    equal = 0
    for fid, flow in sorted(inv.flows.items()):
        path = WORKBOOKS / (fid + '.md')
        if not path.is_file():
            continue
        where = rel(path)
        text = read(path)
        head, sep, checklist = text.partition('\n## Review checklist')
        if normalise_ticket(head) == normalise_ticket(flow['ticket']):
            equal += 1
        else:
            c.fail(where, 'content differs from the explorer ticket')
        found = []
        for m in re.finditer(r'^(##|###) (.+)$', text, re.M):
            h = m.group(1) + ' ' + m.group(2)
            if re.match(r'## DF-\d{3} ', h):
                if h != '## %s %s' % (fid, flow['title']):
                    c.fail(where, 'title heading does not match %s' % fid)
                h = '## DF'
            if h != '### Proposed work items under ' + fid:
                found.append(h)
        if found != WORKBOOK_SECTIONS:
            c.fail(where, 'sections missing, duplicated or out of order')
        rows = re.findall(r'^\| \[(DS-\d{3})\]\(.*$', head, re.M)
        if rows != flow['steps']:
            c.fail(where, 'Steps table does not list the flow steps once each, in order')
        for _, header, table in tables(section(head, 'Steps') or ''):
            figma = header.index('Direct Figma evidence') if 'Direct Figma evidence' in header else None
            for n, row in table:
                ds = ID_RE.search(row[0]).group(0) if ID_RE.search(row[0]) else None
                # Other columns may mention screens as context; only this column binds UI to step.
                for ui in ids(row[figma], 'UI') if figma is not None and figma < len(row) else []:
                    if ds in inv.steps and ui not in inv.steps[ds]['screens']:
                        c.fail(where, '%s is not a screen of %s' % (ui, ds))
            if figma is None:
                c.fail(where, 'Steps table has no "Direct Figma evidence" column')
        evidence = re.findall(r'^#### (DS-\d{3})\b', head, re.M)
        if evidence != flow['steps']:
            c.fail(where, 'Step evidence headings do not match the flow steps')
        if ids(section(head, 'Rules for this ticket') or '', 'DR') != flow['rules']:
            c.fail(where, 'Rules for this ticket do not match the flow rules')
        for name, key, prefix in (('rules', 'rules', 'DR'), ('qs', 'qs', 'Q'),
                                  ('conflicts', 'conflicts', 'CF')):
            listed = ids(section(checklist, name) or '', prefix) if sep else None
            if listed is None or sorted(listed) != sorted(flow[key]):
                c.fail(where, 'checklist "%s" does not match the flow' % name)
    c.summary = '%d of %d workbooks present; %d equal their explorer ticket' % (
        len(files & expected), len(expected), equal)
    return c


LINK = re.compile(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\(<?([^)\s>]+)>?(?:\s+"[^"]*")?\)')


IMG = re.compile(r'<img\s[^>]*?src="([^"]+)"', re.I)


def check_source_anchor(c, where, dest, fragment, label):
    """A link into the source with #Lx or #Lx-Ly must point at existing lines; a backticked
    symbol in the link text must occur within them; 'file:x-y' in the text must match, and so
    must the alternative 'lines x-y' / 'line x' form, used where 'name:x-y' would trip the
    confidentiality scan (a file name containing password, token or secret)."""
    m = re.fullmatch(r'L(\d+)(?:-L(\d+))?', fragment or '')
    if not m:
        return
    a, b = int(m.group(1)), int(m.group(2) or m.group(1))
    lines = dest.read_text(encoding='utf-8', errors='replace').split('\n')
    if not 1 <= a <= b <= len(lines):
        c.fail(where, 'line anchor #%s outside %s (%d lines)' % (fragment, rel(dest), len(lines)))
        return
    shown = re.search(r'(?::|\blines?\s+)(\d+)(?:-(\d+))?\s*$', label)
    if shown and (int(shown.group(1)), int(shown.group(2) or shown.group(1))) != (a, b):
        c.fail(where, 'link text lines differ from the anchor #%s' % fragment)
    sym = re.search(r'`([^`]+)`', label)
    if sym:
        name = sym.group(1).split('(')[0].strip().split('.')[-1]
        name = re.split(r'[<\s]', name)[0]
        if name and name not in '\n'.join(lines[a - 1:b]):
            c.fail(where, 'symbol %s not found in %s lines %d-%d' % (name, rel(dest), a, b))


def check_links(files):
    c = Check('links')
    internal = external = images = 0
    for path in files:
        raw = read(path)
        text = strip_code(raw)
        for m in IMG.finditer(text):
            images += 1
            src = m.group(1)
            where = '%s:%d' % (rel(path), line_of(text, m.start()))
            dest = (path.parent / unquote(src)).resolve()
            if re.match(r'[a-z][a-z0-9+.-]*:', src, re.I) or ROOT not in dest.parents:
                c.fail(where, 'image must be a relative path inside the workspace')
            elif not dest.is_file():
                c.fail(where, 'missing image %s' % src)
            elif LOCAL in dest.parents and LOCAL not in path.resolve().parents:
                c.fail(where, 'image under local/ does not render in the repository; embed the '
                              'tracked publication copy (reviews/DF-xxx/screenshots/)')
        for m in LINK.finditer(text):
            label, target = m.groups()
            label = raw[m.start(1):m.end(1)]
            where = '%s:%d' % (rel(path), line_of(text, m.start()))
            if re.match(r'[a-z][a-z0-9+.-]*:', target, re.I):
                external += 1
                continue
            internal += 1
            target_path, _, fragment = target.partition('#')
            dest = (path.parent / unquote(target_path)).resolve() if target_path else path
            if ROOT not in dest.parents and dest != ROOT:
                c.fail(where, 'link leaves the workspace')
                continue
            if not dest.exists():
                c.fail(where, 'missing file %s' % target_path)
                continue
            if fragment and dest.suffix.lower() == '.md' and unquote(fragment) not in anchors(dest):
                c.fail(where, 'missing anchor #%s in %s' % (fragment, rel(dest)))
            elif fragment and dest.is_file() and (ROOT / 'local' / 'source') in dest.parents:
                check_source_anchor(c, where, dest, fragment, label)
            named = ID_RE.match(label.strip())
            pointed = re.match(r'(df|ds|ui|dr|q|cf)-(\d{3})', fragment, re.I)
            if named and pointed and named.group(0) != '%s-%s' % (pointed.group(1).upper(),
                                                                   pointed.group(2)):
                c.fail(where, 'link text names %s but the anchor is #%s' % (named.group(0), fragment))
    c.summary = ('%d internal links and %d images in %d files checked; %d external links counted, '
                 'not fetched' % (internal, images, len(files), external))
    return c


def check_scope(inv):
    c = Check('SCOPE.md')
    path = ROOT / 'SCOPE.md'
    if not path.is_file():
        c.fail('SCOPE.md', 'missing')
        return c, set()
    text = read(path)
    if not text.startswith('# %s\n' % OWNER):
        c.fail('SCOPE.md:1', 'title must remain "# %s"' % OWNER)
    status = re.search(r'^Status: (.+)$', text, re.M)
    confirmed, seen, tracker, support = set(), set(), {}, {}
    scope_table = tracker_table = False
    for heading, header, rows in tables(text):
        if header == SCOPE_HEADER:
            scope_table = True
            for n, row in rows:
                fid, title, domain, actor, owner, state, source, date = (row + [''] * 8)[:8]
                where = 'SCOPE.md:%d' % n
                flow = inv.flows.get(fid)
                if flow is None:
                    c.fail(where, '%s is not one of the reviewable flows' % (fid or 'blank ID'))
                elif [title, domain, actor] != [flow['title'], flow['domain'], flow['actor']]:
                    c.fail(where, '%s title, domain or primary actor differs from the explorer' % fid)
                if fid in seen:
                    c.fail(where, '%s listed twice' % fid)
                seen.add(fid)
                if owner != OWNER:
                    c.fail(where, 'review owner must be %s' % OWNER)
                if not source.strip():
                    c.fail(where, 'a confirmation source is required')
                try:
                    datetime.date.fromisoformat(date)
                except ValueError:
                    c.fail(where, 'confirmation date must be a valid YYYY-MM-DD date')
                if state not in TRACKER_VOCAB['Assignment status']:
                    c.fail(where, 'assignment status must be one of %s' % ' / '.join(
                        TRACKER_VOCAB['Assignment status']))
                if state == 'Confirmed' and flow is not None:
                    confirmed.add(fid)
        elif header == SUPPORT_HEADER:
            for n, row in rows:
                support[row[0]] = (n, row)
        elif header == TRACKER_HEADER:
            tracker_table = True
            for n, row in rows:
                if row[0] in tracker:
                    c.fail('SCOPE.md:%d' % n, '%s has more than one tracker row' % row[0])
                tracker[row[0]] = (n, dict(zip(TRACKER_HEADER, row + [''] * len(TRACKER_HEADER))))
    if not scope_table:
        c.fail('SCOPE.md', 'assignment table with columns %s not found' % ' | '.join(SCOPE_HEADER))
    if not tracker_table:
        c.fail('SCOPE.md', 'review tracker table not found')
    want_status = ('Confirmed: %d of %d reviewable flows' % (len(confirmed), len(inv.flows))
                   if confirmed else 'Awaiting assignment evidence')
    if not status or not status.group(1).startswith(want_status):
        c.fail('SCOPE.md', 'status line must begin "Status: %s"' % want_status)
    # Supporting references are listed, never counted among the reviewable flows.
    for gid in sorted(inv.groups):
        n, row = support.get(gid, (None, None))
        if row is None:
            c.fail('SCOPE.md', '%s must be listed as a supporting reference' % gid)
        elif row[1] != inv.cards[gid]['title'] or not row[2].startswith('Supporting reference'):
            c.fail('SCOPE.md:%d' % n, '%s supporting-reference row differs from the explorer' % gid)
    if 'Vendor banking' not in support:
        c.fail('SCOPE.md', 'the Vendor banking supplementary area must be listed (D10)')
    elif ids(' '.join(support['Vendor banking'][1]), 'DF'):
        c.fail('SCOPE.md:%d' % support['Vendor banking'][0], 'Vendor banking must not carry a DF identifier')
    for key in sorted(set(support) - set(inv.groups) - {'Vendor banking'}):
        c.fail('SCOPE.md:%d' % support[key][0], '%s is not a known supporting reference' % key)
    for fid, (n, row) in tracker.items():
        check_tracker_row(c, inv, 'SCOPE.md:%d' % n, fid, row, seen, confirmed)
    for fid in sorted(confirmed - set(tracker)):
        c.fail('SCOPE.md', '%s is confirmed but has no tracker row' % fid)
    c.summary = '%d of %d flows confirmed; %d tracker row(s); %d supporting reference(s) and %s' % (
        len(confirmed), len(inv.flows), len(tracker), len(set(support) & set(inv.groups)),
        'Vendor banking listed' if 'Vendor banking' in support else 'no supplementary area')
    return c, confirmed


def check_tracker_row(c, inv, where, fid, row, listed, confirmed):
    if fid not in listed:
        c.fail(where, '%s has a tracker row but no assignment row' % fid)
        return
    if fid not in confirmed:
        c.fail(where, '%s has a tracker row but is not confirmed' % fid)
    flow = inv.flows[fid]
    if row['Dependencies'] != inv.dependency_text(fid):
        c.fail(where, 'dependencies must read "%s" (ticket Dependencies sections)' % inv.dependency_text(fid))
    scope, question = inv.blocking(fid)
    if row['Blocking decision'] != '%s (%s)' % (question, scope):
        c.fail(where, 'blocking decision must read "%s (%s)" (unchanged from the ticket)' % (question, scope))
    for col, values in TRACKER_VOCAB.items():
        if col == 'Assignment status':
            continue
        if not re.fullmatch(r'(%s)( \(.+\))?' % '|'.join(map(re.escape, values)), row[col]):
            c.fail(where, '%s must be one of %s' % (col, ' / '.join(values)))
    items = inv.decision_items(fid)
    for col, total in (('Steps reviewed / total', len(flow['steps'])),
                       ('Design decisions completed', items),
                       ('Implementation assessments completed', items - 1)):
        m = re.fullmatch(r'(\d+) / (\d+)', row[col])
        if not m or int(m.group(2)) != total or int(m.group(1)) > total:
            c.fail(where, '%s must read "n / %d"' % (col, total))
    layers = [x.strip() for x in row['Evidence coverage'].split(',')]
    if row['Evidence coverage'] != 'None' and not set(layers) <= set(LAYERS):
        c.fail(where, 'evidence coverage must be None or a list of %s' % ', '.join(LAYERS))
    for col in ('Open Q', 'Unresolved findings'):
        if not row[col].isdigit():
            c.fail(where, '%s must be a count' % col)
    if row['Open Q'].isdigit() and int(row['Open Q']) > len(flow['qs']) + len(flow['conflicts']):
        c.fail(where, 'Open Q cannot exceed the %d linked Q and CF' % (len(flow['qs']) + len(flow['conflicts'])))


def check_flows_md(inv, confirmed):
    c = Check('FLOWS.md')
    path = ROOT / 'FLOWS.md'
    text = read(path) if path.is_file() else ''
    if not text:
        c.fail('FLOWS.md', 'missing')
        return c
    line = re.search(r'^\*\*Review responsibility:\*\* (.+)$', text, re.M)
    if confirmed == set(inv.flows):
        ok = line is not None and line.group(1).startswith(
            '%s for all %d reviewable flows' % (OWNER, len(inv.flows)))
    elif confirmed:
        ok = line is not None and set(ids(line.group(1), 'DF')) == confirmed
    else:
        ok = line is not None and 'none' in line.group(1)
    if not ok:
        c.fail('FLOWS.md', 'the "Review responsibility" line must match SCOPE.md')
    edges, sections = inv.edges(), {}
    for heading, header, rows in tables(text):
        sections[heading] = (header, rows)
    header, rows = sections.get('Available flows', (None, []))
    if header != ['Flow', 'Journey', 'Domain', 'Primary actor', 'Steps', 'Screens', 'Rules', 'Q', 'CF',
                  'Decision items', 'Ticket assignee', 'Review responsibility', 'Decision scope']:
        c.fail('FLOWS.md', 'Available flows table header differs from the agreed columns')
    got = {}
    for n, row in rows:
        m = re.fullmatch(r'\[(DF-\d{3})\]\(local/workbooks/\1\.md\)', row[0])
        if not m:
            c.fail('FLOWS.md:%d' % n, 'first cell must link the flow to its workbook')
            continue
        fid = m.group(1)
        got[fid] = got.get(fid, 0) + 1
        flow = inv.flows.get(fid)
        if flow is None:
            c.fail('FLOWS.md:%d' % n, '%s is not a reviewable flow' % fid)
            continue
        assignee = re.search(r'^\*\*Assignee\*\* (.+?)\s*$', flow['ticket'], re.M).group(1)
        want = [row[0], flow['title'], flow['domain'], flow['actor'], str(len(flow['steps'])),
                str(len(flow['screens'])), str(len(flow['rules'])), str(len(flow['qs'])),
                str(len(flow['conflicts'])), str(inv.decision_items(fid)), assignee,
                OWNER if fid in confirmed else 'Not confirmed',
                'Whole flow blocked' if flow['blocked'] else 'Check branches']
        if row != want:
            c.fail('FLOWS.md:%d' % n, '%s row differs from the explorer or SCOPE.md' % fid)
    for fid in sorted(set(inv.flows) - set(got)):
        c.fail('FLOWS.md', '%s missing from Available flows' % fid)
    for fid in sorted(k for k, v in got.items() if v > 1):
        c.fail('FLOWS.md', '%s listed more than once' % fid)
    protos = {}
    for n, row in sections.get('Supporting references', (None, []))[1]:
        gid = row[0]
        protos[gid] = True
        spec = inv.groups.get(gid)
        if spec is None or row[1:4] != [inv.cards[gid]['title'], str(len(spec['steps'])),
                                        str(len(spec['screens']))]:
            c.fail('FLOWS.md:%d' % n, '%s prototype row differs from the explorer' % gid)
    if set(protos) != set(inv.groups):
        c.fail('FLOWS.md', 'Supporting references must list %s' % ', '.join(sorted(inv.groups)))
    deps = {}
    for n, row in sections.get('Dependencies', (None, []))[1]:
        deps[(row[0], row[1])] = n
        if (row[0], row[1]) in edges and ids(row[2], 'DS') != edges[(row[0], row[1])]:
            c.fail('FLOWS.md:%d' % n, 'linking steps differ from the ticket')
    for edge in sorted(set(edges) ^ set(deps)):
        c.fail('FLOWS.md', 'dependency %s -> %s %s' % (
            edge[0], edge[1], 'missing' if edge in edges else 'not declared in the tickets'))
    blocked = {}
    for n, row in sections.get('Blocked decisions', (None, []))[1]:
        fid = row[0]
        blocked[fid] = True
        flow = inv.flows.get(fid)
        if flow is None:
            c.fail('FLOWS.md:%d' % n, '%s is not a reviewable flow' % fid)
            continue
        m = re.match(r'(.*?)\s*\b(Q-\d{3})\b', flow['decision'])
        others = [x for x in ids(flow['decision']) if x != m.group(2)]
        want = [fid, m.group(1), m.group(2), ', '.join(others) or '—']
        if row[:4] != want or (m.group(1) == 'Whole flow') != flow['blocked']:
            c.fail('FLOWS.md:%d' % n, '%s blocked-decision row differs from the explorer' % fid)
    if set(blocked) != set(inv.flows):
        c.fail('FLOWS.md', 'Blocked decisions must list each of the %d flows once' % len(inv.flows))
    vb_rows = check_vendor_banking(c, inv, sections.get('Vendor banking', (None, []))[1])
    c.summary = ('%d available flows, %d supporting references, %d dependencies, %d decision scopes, '
                 '%d Vendor banking record sets' % (len(got), len(protos), len(deps), len(blocked), vb_rows))
    return c


def check_vendor_banking(c, inv, rows):
    """FLOWS.md 'Vendor banking' reconciliation table against the explorer data (D10)."""
    vb = inv.vendor_banking()
    in_flows = defaultdict(set)
    for fid, flow in inv.flows.items():
        for x in flow['screens'] + flow['qs'] + flow['conflicts']:
            in_flows[x].add(fid)
    questions = [q for q in sorted(inv.of_type['Product questions'])
                 if vb['unlinked'] and set(vb['unlinked']) <= set(ids(inv.cards[q]['html'], 'DR'))]
    conflicts = sorted({x for q in questions for x in ids(inv.cards[q]['html'], 'CF')})
    linked_flows = sorted({f for fl in vb['linked'].values() for f in fl})
    want = {
        'Rules in the Vendor banking area': (vb['rules'], linked_flows),
        'Rules linked to no flow': (vb['unlinked'], []),
        'Rules linked to flows': (sorted(vb['linked']), linked_flows),
        'Bank-board screens': (vb['orphan_screens'], []),
        'Governing question': (questions, sorted({f for q in questions for f in in_flows[q]})),
        'Design conflict': (conflicts, sorted({f for x in conflicts for f in in_flows[x]})),
    }
    seen = set()
    for n, row in rows:
        key, where = row[0], 'FLOWS.md:%d' % n
        seen.add(key)
        listed = ids(row[1])
        flows_cell = ids(row[3], 'DF') if len(row) > 3 else []
        if key in want:
            records, flows = want[key]
            if listed != records or row[2] != str(len(records)) or flows_cell != flows:
                c.fail(where, 'Vendor banking "%s" differs from the explorer (expected %s; flows %s)' % (
                    key, ', '.join(records), ', '.join(flows) or 'None'))
        elif key == 'Customer-facing bank payment screens in flows':
            flows = sorted({f for u in listed for f in in_flows[u]})
            if not listed or row[2] != str(len(listed)) or flows_cell != flows:
                c.fail(where, 'bank payment screens must exist in flows; flows column must read %s' % ', '.join(flows))
        else:
            c.fail(where, 'unexpected Vendor banking record set "%s"' % key)
    for key in sorted(set(want) - seen):
        c.fail('FLOWS.md', 'Vendor banking table lacks "%s"' % key)
    if vb['screens'] != vb['orphan_screens']:
        c.fail('FLOWS.md', 'a bank-board screen is now linked to a flow; revisit the Vendor banking reconciliation')
    return len(seen)


def dimension(label):
    key = re.sub(r'\(.*?\)', '', label).strip().lower()
    key = re.sub(r'^proposed\s+', '', key)
    return next((name for name in VOCAB if name.lower() == key), None)


def pair_rules(c, where, values, evidence_ids):
    """Evidence requirements that tie the dimensions together (README section 29)."""
    impl, ev = values.get('Implementation assessment'), values.get('Evidence status')
    if impl and ev:
        if impl in ('Verified Match', 'Confirmed Mismatch', 'Missing') and ev != 'Verified':
            c.fail(where, '%s requires evidence status Verified' % impl)
        if impl == 'Partial Match' and ev not in ('Verified', 'Partially Collected'):
            c.fail(where, 'Partial Match requires Verified or Partially Collected evidence')
        if impl == 'Unverified' and ev == 'Verified':
            c.fail(where, 'Unverified cannot rest on Verified evidence; choose the assessment')
    decided = (values.get('Design decision', 'Pending') != 'Pending'
               or values.get('Implementation assessment', 'Unverified') != 'Unverified')
    if decided and evidence_ids is not None and evidence_ids in ('', '—', '-'):
        c.fail(where, 'a decision or assessment needs evidence IDs')


def review_sections(text):
    """Map '## n. Name' and '## Summary' headings to (start line, body)."""
    out, marks = {}, list(re.finditer(r'^## (.+?)\s*$', text, re.M))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        num = re.match(r'(\d+)\.', m.group(1))
        out[num.group(1) if num else m.group(1)] = (line_of(text, m.start()), text[m.start():end])
    return out


def block_values(body):
    """Field/Value tables under '### ID' headings: {ID: ({dimension: value}, evidence IDs, fields)}."""
    out = {}
    for heading, header, rows in tables(body):
        m = re.match(r'((?:DS|DR|UI|Q|CF)-\d{3}|(?:DF-\d{3}|SYS)-F\d{3})\b', heading)
        if not m or header[:2] != ['Field', 'Value']:
            continue
        fields = {r[0]: r[1] for _, r in rows if len(r) >= 2}
        dims = {dimension(k): v for k, v in fields.items() if dimension(k)}
        out[m.group(1)] = (dims, fields.get('Evidence IDs'), fields)
    return out


def item_key(cell):
    cell = cell.replace('`', '').replace('(whole flow)', '').strip()
    return cell if re.fullmatch(r'DF-\d{3}(/(DS|UI|DR)-\d{3}){0,2}', cell) else None


FINISHED = ('Verified', 'Conflicting', 'Unavailable')


def check_review_file(c, inv, path, fid, findings):
    """Structure and coverage of reviews/DF-xxx/REVIEW.md. Returns tracker counts."""
    where, text = rel(path), read(path)
    flow, spec = inv.flows[fid], inv.review_flows[fid]
    secs = review_sections(text)
    for name in ['Summary'] + [s for s in TEMPLATE_SECTIONS if s[0].isdigit()]:
        key = name.split('.')[0] if name[0].isdigit() else name
        if key not in secs or (name[0].isdigit() and not secs[key][1].startswith('## ' + name)):
            c.fail(where, 'section "%s" missing' % name)
    if not text.startswith('# %s · %s' % (fid, flow['title'])):
        c.fail(where + ':1', 'title must read "# %s · %s: flow review"' % (fid, flow['title']))
    body = lambda k: secs.get(k, (0, ''))[1]
    off = lambda k: secs.get(k, (1, ''))[0] - 1
    # Summary draft status vocabulary
    for _, header, rows in tables(body('Summary')):
        for n, row in rows:
            if header[:2] == ['Field', 'Value'] and row[0] == 'Draft status':
                bad = [v.strip() for v in row[1].split(',') if v.strip() not in DRAFT_STATUS]
                if bad or not row[1].strip():
                    c.fail('%s:%d' % (where, n + off('Summary')), 'draft status must list values from: %s' % ', '.join(DRAFT_STATUS))
    # Acceptance criteria: one row per ticket criterion
    want_ac = len(re.findall(r'^- ', section(flow['ticket'], 'Acceptance criteria') or '', re.M))
    ac_rows = [r for _, h, rows in tables(body('2')) if h and h[0] == 'AC' for _, r in rows]
    if len(ac_rows) != want_ac:
        c.fail(where, 'section 2 must have %d acceptance criteria rows (found %d)' % (want_ac, len(ac_rows)))
    for r in ac_rows:
        if len(r) > 3 and r[3] not in VOCAB['Evidence status']:
            c.fail(where, 'acceptance criterion %s: evidence status must be one of the values' % r[0])
    # Steps
    s3 = block_values(body('3'))
    got = re.findall(r'^### (DS-\d{3})\b', body('3'), re.M)
    if got != spec['steps']:
        c.fail(where, 'section 3 must have one block per step, in ticket order: %s' % ', '.join(spec['steps']))
    # Screens at steps
    want_pairs = [(ds, u) for ds in spec['steps'] for u in inv.steps[ds]['screens']]
    used = {u for _, u in want_pairs}
    want_pairs += [('—', u) for u in spec['screens'] if u not in used]
    s4, seen = {}, Counter()
    for _, header, rows in tables(body('4')):
        if header[:2] != ['DS', 'UI']:
            continue
        col = {h: i for i, h in enumerate(header)}
        for n, row in rows:
            pair = (row[0], row[1])
            seen[pair] += 1
            s4[pair] = {d: row[col[h]] for h, d in ((h, dimension(h)) for h in header) if d and col[h] < len(row)}
    if set(seen) != set(want_pairs) or any(v > 1 for v in seen.values()):
        missing = [('%s/%s' % p) for p in want_pairs if p not in seen]
        extra = [('%s/%s' % p) for p in seen if p not in want_pairs or seen[p] > 1]
        c.fail(where, 'section 4 must list each screen-at-step item once; missing %s; extra or repeated %s' % (
            ', '.join(missing) or 'none', ', '.join(extra) or 'none'))
    # Rules
    s5 = block_values(body('5'))
    got = re.findall(r'^### (DR-\d{3})\b', body('5'), re.M)
    if sorted(got) != sorted(flow['rules']) or len(got) != len(set(got)):
        c.fail(where, 'section 5 must have one block per rule of the flow: %s' % (', '.join(flow['rules']) or 'none'))
    # Questions and conflicts
    linked = flow['qs'] + flow['conflicts']
    got = [r[0] for _, h, rows in tables(body('11')) if h and h[0] == 'Q / CF' for _, r in rows]
    if sorted(got) != sorted(linked):
        c.fail(where, 'section 11 must list each linked Q and CF once: %s' % (', '.join(linked) or 'none'))
    # Proposed decisions: every explorer item once, values equal sections 3 to 5
    keys = inv.decision_keys(fid)
    s14 = {}
    for _, header, rows in tables(body('14')):
        if not header or header[0] != 'Item':
            continue
        col = {h: i for i, h in enumerate(header)}
        for n, row in rows:
            key = item_key(row[0])
            at = '%s:%d' % (where, n + off('14'))
            if key is None:
                c.fail(at, 'item key "%s" is not an explorer key' % row[0])
                continue
            if key in s14:
                c.fail(at, '%s listed twice' % key)
            s14[key] = {d: row[col[h]] for h, d in ((h, dimension(h)) for h in header) if d and col[h] < len(row)}
    if set(s14) != set(keys):
        miss, extra = [k for k in keys if k not in s14], [k for k in s14 if k not in keys]
        c.fail(where, 'section 14 must list the %d explorer items of %s; missing %s; extra %s' % (
            len(keys), fid, ', '.join(miss[:8]) or 'none', ', '.join(extra[:8]) or 'none'))
    dims = ('Design decision', 'Implementation assessment', 'Evidence status')
    for key, vals in s14.items():
        parts = key.split('/')
        if len(parts) == 1:
            continue
        if parts[1].startswith('DS-') and len(parts) == 2:
            other = s3.get(parts[1], ({},))[0]
        elif parts[1].startswith('DS-'):
            other = s4.get((parts[1], parts[2]), {})
        elif parts[1].startswith('UI-'):
            other = s4.get(('—', parts[1]), {})
        else:
            other = s5.get(parts[1], ({},))[0]
        for d in dims:
            if d in other and d in vals and other[d] != vals[d]:
                c.fail(where, '%s: section 14 %s "%s" differs from its assessment "%s"' % (key, d.lower(), vals[d], other[d]))
    whole = s14.get(fid, {})
    if whole.get('Design decision', 'Pending') != 'Pending' and any(
            v.get('Design decision', 'Pending') == 'Pending' for k, v in s14.items() if k != fid):
        c.fail(where, 'the whole-flow decision stays Pending until every item has a decision')
    # Findings defined here
    for m in re.finditer(r'^#{2,4}\s+((DF-\d{3})-F\d{3})\b', text, re.M):
        findings[m.group(1)].append(where)
        if m.group(2) != fid:
            c.fail('%s:%d' % (where, line_of(text, m.start())), 'finding ID belongs to another flow')
    blocks = block_values(body('12'))
    unresolved = 0
    for fid_f, (vals, ev, fields) in blocks.items():
        status = fields.get('Status', '')
        if status not in FINDING_STATUS:
            c.fail(where, '%s status must be one of %s' % (fid_f, ' / '.join(FINDING_STATUS)))
        unresolved += status == 'Draft'
    steps_done = sum(1 for ds in spec['steps'] if ds in s3 and s3[ds][0].get('Design decision', 'Pending') != 'Pending'
                     and s3[ds][0].get('Evidence status') in FINISHED)
    design_done = sum(1 for v in s14.values() if v.get('Design decision', 'Pending') != 'Pending')
    impl_done = sum(1 for k, v in s14.items() if k != fid and v.get('Evidence status') in FINISHED)
    return {'Steps reviewed / total': steps_done, 'Design decisions completed': design_done,
            'Implementation assessments completed': impl_done, 'Unresolved findings': unresolved}


def check_vendor_banking_review(c, inv, path):
    """Coverage of reviews/VENDOR_BANKING.md against the Vendor banking record sets (D10)."""
    where, text = rel(path), read(path)
    vb, secs = inv.vendor_banking(), review_sections(text)
    for name in VB_SECTIONS:
        key = name.split('.')[0] if name[0].isdigit() else name
        if key not in secs or (name[0].isdigit() and not secs[key][1].startswith('## ' + name)):
            c.fail(where, 'section "%s" missing' % name)
    body = lambda k: secs.get(k, (0, ''))[1]
    got = re.findall(r'^### (DR-\d{3})\b', body('3'), re.M)
    if sorted(got) != vb['rules'] or len(got) != len(set(got)):
        c.fail(where, 'section 3 must have one block per Vendor banking rule: %s' % ', '.join(vb['rules']))
    blocks = block_values(body('3'))
    shown = [r[0] for _, h, rows in tables(body('4')) if h and h[0] == 'UI' for _, r in rows]
    if sorted(shown) != vb['screens'] or len(shown) != len(set(shown)):
        c.fail(where, 'section 4 must list each bank-board screen once: %s' % ', '.join(vb['screens']))
    # The area's questions: those linked from its unlinked rules, plus the conflicts those questions govern.
    # Questions reached only through DR-150 belong to DF-004 and DF-005.
    area_q = {q for r in vb['unlinked'] for q in ids(inv.cards[r]['html'], 'Q')}
    want_q = sorted(area_q | {cf for q in area_q for cf in ids(inv.cards[q]['html'], 'CF')})
    linked = [r[0] for _, h, rows in tables(body('9')) if h and h[0] == 'Q / CF' for _, r in rows]
    if sorted(linked) != want_q:
        c.fail(where, 'section 9 must list each linked Q and CF once: %s' % ', '.join(want_q))
    s12 = {}
    for _, header, rows in tables(body('12')):
        if not header or header[0] != 'Item':
            continue
        col = {h: i for i, h in enumerate(header)}
        for n, row in rows:
            key = row[0].strip('`')
            if key in s12:
                c.fail(where, '%s listed twice in section 12' % key)
            s12[key] = {d: row[col[h]] for h, d in ((h, dimension(h)) for h in header) if d and col[h] < len(row)}
    if sorted(s12) != vb['unlinked']:
        c.fail(where, 'section 12 must list the rule-library items (unlinked rules) once each: %s' % ', '.join(vb['unlinked']))
    for key, vals in s12.items():
        other = blocks.get(key, ({},))[0]
        for d in ('Design decision', 'Implementation assessment', 'Evidence status'):
            if d in other and d in vals and other[d] != vals[d]:
                c.fail(where, '%s: section 12 %s "%s" differs from section 3 "%s"' % (key, d.lower(), vals[d], other[d]))
    if re.search(r'^#{2,4}\s+DF-\d{3}-F\d{3}\b', text, re.M):
        c.fail(where, 'Vendor banking findings are defined in SHARED_FINDINGS.md as SYS-Fnnn')


def png_chunks(data):
    """(type, payload) for each chunk; raises ValueError when the bytes are not a valid PNG."""
    if data[:8] != PNG_SIGNATURE:
        raise ValueError('no PNG signature')
    out, i = [], 8
    while i < len(data):
        if i + 12 > len(data):
            raise ValueError('truncated chunk')
        n, = struct.unpack('>I', data[i:i + 4])
        kind, payload = data[i + 4:i + 8], data[i + 8:i + 8 + n]
        crc = data[i + 8 + n:i + 12 + n]
        if len(payload) != n or len(crc) != 4 or struct.unpack('>I', crc)[0] != zlib.crc32(kind + payload):
            raise ValueError('bad chunk %r' % kind)
        out.append((kind.decode('latin-1'), payload))
        i += 12 + n
    if not out or out[0][0] != 'IHDR' or out[-1][0] != 'IEND':
        raise ValueError('IHDR or IEND missing')
    return out


def check_screenshot_folder(c, fid, entries, review, originals):
    """Publication copies in reviews/DF-xxx/screenshots/. entries: (name, bytes or None for a
    folder). originals: raw captures by name from local/evidence/DF-xxx/screenshots/, or None
    when local/ is absent (a clone), in which case the comparison is skipped."""
    where = 'reviews/%s/%s' % (fid, SCREENSHOT_DIR)
    if not entries:
        c.fail(where, 'empty screenshot folder')
    for name, data in entries:
        at = '%s/%s' % (where, name)
        if data is None:
            c.fail(at, 'nested folder; the screenshot folder holds PNG files only')
            continue
        if not re.fullmatch(re.escape(fid) + r'_[A-Za-z0-9-]+(?:_[A-Za-z0-9-]+)*\.png', name):
            c.fail(at, 'screenshot name must start with %s_ and end in .png (RUNTIME.md naming)' % fid)
            continue
        try:
            chunks = png_chunks(data)
        except ValueError as e:
            c.fail(at, 'not a valid PNG (%s)' % e)
            continue
        extra = sorted({k for k, _ in chunks} - PNG_PUBLIC_CHUNKS)
        if extra:
            c.fail(at, 'metadata chunk(s) %s must be removed from the publication copy' % ', '.join(extra))
        if 'src="%s/%s"' % (SCREENSHOT_DIR, name) not in strip_code(review):
            c.fail(at, 'not embedded in reviews/%s/REVIEW.md; publish only screenshots the review shows' % fid)
        if originals is not None:
            raw = originals.get(name)
            if raw is None:
                c.fail(at, 'no raw capture with this name in local/evidence/%s/%s/' % (fid, SCREENSHOT_DIR))
            else:
                image = lambda b: [(k, d) for k, d in png_chunks(b) if k in ('IHDR', 'IDAT')]
                try:
                    same = image(raw) == [(k, d) for k, d in chunks if k in ('IHDR', 'IDAT')]
                except ValueError:
                    same = False
                if not same:
                    c.fail(at, 'image data differs from the raw capture; a publication copy may only drop metadata')


def check_reviews(inv, confirmed):
    c = Check('reviews')
    if not REVIEWS.is_dir():
        c.fail('reviews/', 'missing')
        return c
    findings, evidence_defs, evidence_refs, counts = defaultdict(list), defaultdict(list), [], {}
    files = []
    for p in sorted(REVIEWS.iterdir()):
        if p.is_dir() and re.fullmatch(r'DF-\d{3}', p.name):
            if p.name not in confirmed:
                c.fail(rel(p), 'review folder for a flow that SCOPE.md does not confirm')
            if not (p / 'REVIEW.md').is_file():
                c.fail(rel(p), 'REVIEW.md missing')
            for q in sorted(p.iterdir()):
                if q.name == SCREENSHOT_DIR and q.is_dir():
                    entries = [(x.name, x.read_bytes() if x.is_file() else None) for x in sorted(q.iterdir())]
                    raw_dir = LOCAL / 'evidence' / p.name / SCREENSHOT_DIR
                    originals = ({x.name: x.read_bytes() for x in raw_dir.glob('*.png')}
                                 if LOCAL.is_dir() else None)
                    review = read(p / 'REVIEW.md') if (p / 'REVIEW.md').is_file() else ''
                    check_screenshot_folder(c, p.name, entries, review, originals)
                elif q.name not in REVIEW_FILES:
                    c.fail(rel(q), 'unexpected file; a flow folder holds %s and %s/' % (
                        ', '.join(sorted(REVIEW_FILES)), SCREENSHOT_DIR))
                else:
                    files.append(q)
        elif p.is_file() and p.name in SHARED_REVIEW_FILES:
            if p.name != 'TEMPLATE.md':
                files.append(p)
        else:
            c.fail(rel(p), 'unexpected entry; use DF-xxx/ folders and the shared files %s' % ', '.join(
                sorted(SHARED_REVIEW_FILES)))
    answers = {}
    for path in files:
        where, text = rel(path), read(path)
        fid = path.parent.name if path.parent != REVIEWS else None
        for m in ID_RE.finditer(text):
            if m.group(0) not in inv.known:
                c.fail('%s:%d' % (where, line_of(text, m.start())), 'unknown ID %s' % m.group(0))
        evidence_refs += [(x, where) for x in EVIDENCE_RE.findall(text)]
        evidence_refs += [(x, where) for x in BASELINE_RE.findall(text)]
        flow = inv.flows.get(fid)
        for heading, header, rows in tables(text):
            if header and header[0] == 'Evidence ID':
                for n, row in rows:
                    evidence_defs[row[0]].append('%s:%d' % (where, n))
                    for loc in re.findall(r'local/evidence/[^`\s)|]+', row[3] if len(row) > 3 else ''):
                        if (ROOT / 'local' / 'evidence').is_dir() and not (ROOT / loc).exists():
                            c.fail('%s:%d' % (where, n), 'evidence location %s does not exist' % loc)
            dims = {i: dimension(h) for i, h in enumerate(header) if dimension(h)}
            col = {h: i for i, h in enumerate(header)}
            for n, row in rows:
                at = '%s:%d' % (where, n)
                values = {}
                if header[:2] == ['Field', 'Value'] and len(row) >= 2 and dimension(row[0]):
                    values[dimension(row[0])] = row[1]
                for i, dim in dims.items():
                    values[dim] = row[i] if i < len(row) else ''
                for dim, value in values.items():
                    if value not in VOCAB[dim]:
                        c.fail(at, '%s value must be one of: %s' % (dim, ' / '.join(VOCAB[dim])))
                if dims:
                    ev = row[col['Evidence IDs']] if 'Evidence IDs' in col and col['Evidence IDs'] < len(row) else None
                    pair_rules(c, at, values, ev)
                if flow:
                    check_relationships(c, inv, at, flow, header, row)
        for heading, header, rows in tables(text):
            if header[:2] == ['Field', 'Value']:
                values = {dimension(r[0]): r[1] for _, r in rows if len(r) >= 2 and dimension(r[0])}
                ev = next((r[1] for _, r in rows if len(r) >= 2 and r[0] == 'Evidence IDs'), None)
                if values:
                    pair_rules(c, '%s (%s)' % (where, heading), values, ev)
        if path.name == 'REVIEW.md' and fid in inv.flows:
            counts[fid] = check_review_file(c, inv, path, fid, findings)
        elif fid is not None:
            for m in re.finditer(r'^#{2,4}\s+((DF-\d{3})-F\d{3})\b', text, re.M):
                findings[m.group(1)].append(where)
                if m.group(2) != fid:
                    c.fail('%s:%d' % (where, line_of(text, m.start())), 'finding ID belongs to another flow')
        if path.name == 'VENDOR_BANKING.md':
            check_vendor_banking_review(c, inv, path)
        for m in re.finditer(r'^#{2,4}\s+(SYS-F\d{3})\b', text, re.M):
            if path.name == 'SHARED_FINDINGS.md':
                findings[m.group(1)].append(where)
            else:
                c.fail('%s:%d' % (where, line_of(text, m.start())),
                       '%s: shared findings are defined only in reviews/SHARED_FINDINGS.md' % m.group(1))
        if path.name == 'QUESTIONS_AND_CONFLICTS.md':
            for m in re.finditer(r'^### ((?:Q|CF)-\d{3})\b', text, re.M):
                if m.group(1) in answers:
                    c.fail('%s:%d' % (where, line_of(text, m.start())), '%s answered twice' % m.group(1))
                if m.group(1) not in inv.cards and m.group(1) not in RUNTIME_ONLY:
                    c.fail('%s:%d' % (where, line_of(text, m.start())), 'unknown record %s' % m.group(1))
                answers[m.group(1)] = ''
            for qid, (vals, ev, fields) in block_values(text).items():
                if qid in answers:
                    answers[qid] = fields.get('Answer status', '')
                    if answers[qid] not in ANSWER_STATUS:
                        c.fail(where, '%s answer status must be one of %s' % (qid, ' / '.join(ANSWER_STATUS)))
    for fid_f, places in findings.items():
        if len(places) > 1:
            c.fail(', '.join(places), 'finding %s defined more than once' % fid_f)
    cited_docs = files + sorted((ROOT / 'reports').glob('*.md')) if (ROOT / 'reports').is_dir() else files
    for path in cited_docs:
        text = read(path)
        for m in FINDING_RE.finditer(text):
            if m.group(0) not in findings:
                c.fail('%s:%d' % (rel(path), line_of(text, m.start())), 'finding %s is cited but not defined' % m.group(0))
        if path not in files:
            evidence_refs += [(x, rel(path)) for x in EVIDENCE_RE.findall(text)]
    for eid, places in evidence_defs.items():
        if len(places) > 1:
            c.fail(', '.join(places), 'evidence %s defined more than once' % eid)
    # Baseline files sit in subfolders too (for example runtime-baseline/screens/RTB-E008-...png).
    baseline = [p.name for d in ('runtime-baseline', 'scope-verification')
                for p in (ROOT / 'local' / 'evidence' / d).rglob('*') if p.is_file()] \
        if (ROOT / 'local' / 'evidence').is_dir() else None
    for eid, where in evidence_refs:
        if BASELINE_RE.fullmatch(eid):
            if baseline is not None and not any(n.startswith(eid + '-') or n.startswith(eid + '.') for n in baseline):
                c.fail(where, 'baseline evidence %s has no file under local/evidence' % eid)
        elif eid not in evidence_defs:
            c.fail(where, 'evidence %s is cited but not registered' % eid)
    # The SCOPE.md tracker must agree with the review files.
    tracker = {}
    for _, header, rows in tables(read(ROOT / 'SCOPE.md')):
        if header == TRACKER_HEADER:
            tracker = {r[0]: (n, dict(zip(header, r))) for n, r in rows}
    for fid, got in counts.items():
        n, row = tracker.get(fid, (None, None))
        if row is None:
            continue
        for col, value in got.items():
            cell = row.get(col, '')
            have = cell.split(' / ')[0] if '/' in cell else cell
            if have != str(value):
                c.fail('SCOPE.md:%d' % n, '%s %s reads %s but %s gives %d' % (fid, col.lower(), have, 'the review file', value))
        open_q = sum(1 for q in inv.flows[fid]['qs'] + inv.flows[fid]['conflicts']
                     if answers.get(q, 'Not drafted') not in ('Approved by Mahmoud', 'Submitted', 'Superseded by decision'))
        if row.get('Open Q') != str(open_q):
            c.fail('SCOPE.md:%d' % n, '%s open Q reads %s but the shared answers give %d' % (fid, row.get('Open Q'), open_q))
    check_findings_register(c, files, findings)
    check_review_index(c, inv)
    c.summary = ('%d flow review(s), %d shared file(s); %d finding(s); %d evidence record(s); %d Q/CF record(s)' % (
        len(counts), sum(1 for f in files if f.parent == REVIEWS), len(findings), len(evidence_defs), len(answers)))
    return c


# The flow index in reviews/README.md repeats each review's title and whole-flow assessment.
INDEX_HEADER = ['Sprint', 'Flow', 'Review', 'Draft status', 'Implementation (whole flow)', 'Design (whole flow)',
                'Findings', 'Linked Q and CF']


def check_review_index(c, inv):
    """Every flow review has one index row whose title and whole-flow values match the review."""
    index = REVIEWS / 'README.md'
    if not index.is_file():
        return
    rows_by_flow = defaultdict(list)
    for _, header, rows in tables(read(index)):
        if header == INDEX_HEADER:
            for n, r in rows:
                m = re.match(r'(DF-\d{3}) · ', r[1]) if len(r) > 1 else None
                if m:
                    rows_by_flow[m.group(1)].append((n, r))
    for p in sorted(REVIEWS.glob('DF-*/REVIEW.md')):
        fid = p.parent.name
        found = rows_by_flow.get(fid, [])
        if len(found) != 1:
            c.fail(rel(index), '%s needs exactly one flow index row; found %d' % (fid, len(found)))
            continue
        n, r = found[0]
        at = '%s:%d' % (rel(index), n)
        title = inv.flows.get(fid, {}).get('title')
        if title and not r[1].startswith('%s · %s' % (fid, title)):
            c.fail(at, '%s index title differs from the explorer title "%s"' % (fid, title))
        m = re.search(r'^\| %s \(whole flow\) \| ([^|]+?) \| ([^|]+?) \|' % fid, read(p), re.M)
        if m and len(r) > 5 and (r[4], r[5]) != (m.group(2).strip(), m.group(1).strip()):
            c.fail(at, '%s whole-flow implementation / design in the index read %s / %s but the review gives %s / %s' % (
                fid, r[4], r[5], m.group(2).strip(), m.group(1).strip()))


# Phase 6 findings register: one CSV row per finding defined in the reviews, copied from its block.
REGISTER = ROOT / 'reports' / 'FINDINGS_REGISTER.csv'
REGISTER_HEADER = ['ID', 'Title', 'Defined in', 'Affected flows', 'Category', 'Severity (proposed)',
                   'Business priority (proposed)', 'Implementation assessment', 'Evidence status',
                   'Evidence confidence', 'Recommendation type', 'Shared reference', 'Status']
REGISTER_COPIED = ['Category', 'Severity (proposed)', 'Business priority (proposed)', 'Implementation assessment',
                   'Evidence status', 'Evidence confidence', 'Recommendation type', 'Status']


def finding_blocks(files):
    """{finding ID: (defining file, title, {field: value})} from '### ID · Title' Field/Value tables."""
    out = {}
    for path in files:
        for heading, header, rows in tables(read(path)):
            m = re.match(r'((?:DF-\d{3}|SYS)-F\d{3}) · (.+)$', heading)
            if m and header[:2] == ['Field', 'Value'] and m.group(1) not in out:
                out[m.group(1)] = (rel(path), m.group(2).strip(), {r[0]: r[1] for _, r in rows if len(r) >= 2})
    return out


def check_findings_register(c, files, findings):
    """reports/FINDINGS_REGISTER.csv, when present, must list every defined finding once, as its block says."""
    if not REGISTER.is_file():
        return
    where = rel(REGISTER)
    try:
        rows = list(csv.reader(io.StringIO(read(REGISTER))))
    except csv.Error as exc:
        c.fail(where, 'not valid CSV: %s' % exc)
        return
    if not rows or rows[0] != REGISTER_HEADER:
        c.fail(where + ':1', 'header must read: %s' % ', '.join(REGISTER_HEADER))
        return
    blocks, seen = finding_blocks(files), {}
    for n, row in enumerate(rows[1:], 2):
        at = '%s:%d' % (where, n)
        if len(row) != len(REGISTER_HEADER):
            c.fail(at, 'row has %d cells; the header has %d' % (len(row), len(REGISTER_HEADER)))
            continue
        cell = dict(zip(REGISTER_HEADER, row))
        fid = cell['ID']
        if fid in seen:
            c.fail(at, 'finding %s listed more than once (first at line %d)' % (fid, seen[fid]))
            continue
        seen[fid] = n
        if fid not in findings or fid not in blocks:
            c.fail(at, 'finding %s is not defined in the reviews' % fid)
            continue
        src, title, fields = blocks[fid]
        if cell['Title'] != title:
            c.fail(at, '%s title differs from its heading in %s' % (fid, src))
        if cell['Defined in'] != src:
            c.fail(at, '%s is defined in %s, not %s' % (fid, src, cell['Defined in']))
        for col in REGISTER_COPIED:
            if cell[col] != fields.get(col, ''):
                c.fail(at, '%s %s reads %r but its block gives %r' % (fid, col.lower(), cell[col], fields.get(col, '')))
        flows = [x.strip() for x in cell['Affected flows'].split(';') if x.strip()]
        if not flows:
            c.fail(at, '%s affected flows is empty' % fid)
        elif fid.startswith('DF-') and flows[0] != fid[:6]:
            c.fail(at, '%s affected flows must start with its own flow %s' % (fid, fid[:6]))
        want = sorted(set(FINDING_RE.findall(fields.get('Shared reference', ''))) - {fid})
        have = sorted(set(FINDING_RE.findall(cell['Shared reference'])))
        if have != want or (not want and cell['Shared reference'] != 'None'):
            c.fail(at, '%s shared reference must list %s' % (fid, ', '.join(want) or 'None'))
    for fid in sorted(set(blocks) - set(seen)):
        c.fail(where, 'finding %s (%s) is missing from the register' % (fid, blocks[fid][0]))


def check_relationships(c, inv, where, flow, header, row):
    cell = dict(zip(header, row))
    ds = cell.get('DS', '')
    if re.fullmatch(r'DS-\d{3}', ds) and ds not in flow['steps']:
        c.fail(where, '%s is not a step of %s' % (ds, flow['id']))
    ui = cell.get('UI', '')
    if re.fullmatch(r'UI-\d{3}', ui):
        allowed = inv.steps[ds]['screens'] if ds in inv.steps else flow['screens']
        if ui not in allowed:
            c.warn(where, '%s is not linked to %s in the handoff; explain in the row' % (
                ui, ds if ds in inv.steps else flow['id']))
    dr = cell.get('DR', '')
    if re.fullmatch(r'DR-\d{3}', dr) and dr not in flow['rules']:
        c.warn(where, '%s is not a rule of %s in the handoff' % (dr, flow['id']))
    qid = cell.get('Q / CF', '')
    if re.fullmatch(r'(Q|CF)-\d{3}', qid) and qid not in flow['qs'] + flow['conflicts']:
        c.warn(where, '%s is not linked to %s in the handoff' % (qid, flow['id']))


def vocab_rows(text):
    for heading, header, rows in tables(text):
        if header[:2] == ['Dimension', 'Values']:
            return {r[0]: tuple(v.strip() for v in r[1].split('·')) for _, r in rows if len(r) > 1}
    return {}


def check_template(inv):
    c = Check('template')
    path = REVIEWS / 'TEMPLATE.md'
    if not path.is_file():
        c.fail('reviews/TEMPLATE.md', 'review template missing')
        return c
    text = read(path)
    headings = [m.group(1).strip() for m in re.finditer(r'^#{2,3} (.+)$', text, re.M)]
    for name in TEMPLATE_SECTIONS:
        if not any(h.startswith(name) for h in headings):
            c.fail('reviews/TEMPLATE.md', 'section "%s" missing' % name)
    for m in ID_RE.finditer(text):
        c.fail('reviews/TEMPLATE.md:%d' % line_of(text, m.start()),
               'concrete record ID %s; the template must stay generic' % m.group(0))
    for heading, header, rows in tables(text):
        if header[:2] == ['Dimension', 'Values']:
            continue
        dims = {i: dimension(h) for i, h in enumerate(header) if dimension(h)}
        for n, row in rows:
            values = {d: row[i] for i, d in dims.items() if i < len(row)}
            if header[:2] == ['Field', 'Value'] and dimension(row[0]):
                values[dimension(row[0])] = row[1]
            for dim, value in values.items():
                if value != VOCAB[dim][0]:
                    c.fail('reviews/TEMPLATE.md:%d' % n, '%s is prefilled; use "%s"' % (
                        dim, VOCAB[dim][0]))
    readme = read(ROOT / 'README.md') if (ROOT / 'README.md').is_file() else ''
    for name, source in (('reviews/TEMPLATE.md', text), ('README.md', readme)):
        rows = vocab_rows(source)
        for dim, values in VOCAB.items():
            if rows.get(dim) != values:
                c.fail(name, 'values table row "%s" missing or different' % dim)
    c.summary = '%d required sections; values identical in README.md and the template' % len(
        TEMPLATE_SECTIONS)
    return c


# ---------------------------------------------------------------- protection and confidentiality

def check_protected():
    c = Check('protected')
    refs = json.loads(read(ROOT / 'references.json'))
    scanned = 0
    for folder in PROTECTED_DIRS:
        base = ROOT / folder
        if not base.is_dir():
            c.fail(folder, 'protected folder missing')
            continue
        for p in base.rglob('*'):
            if p.is_file() or p.is_symlink():
                scanned += 1
                if rel(p) not in refs:
                    c.fail(rel(p), 'added to a protected area (not in references.json)')
    for name, digest in PINNED.items():
        p = ROOT / name
        if not p.is_file():
            c.fail(name, 'control file missing')
        elif hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            c.fail(name, 'control file changed')
    check_vscode_tasks(c)
    for p in ROOT.iterdir():
        if p.name not in ROOT_LAYOUT:
            c.warn(p.name, 'not part of the agreed workspace layout')
    for p in (ROOT / 'tools').iterdir():
        if p.name not in TOOLS and p.name != '__pycache__':
            c.warn(rel(p), 'not one of the workspace tools')
    c.summary = ('%d files in protected areas, none unlisted; %d control files unchanged; '
                 'content of listed files is checked by tools/verify.py' % (scanned, len(PINNED)))
    if c.fails:
        c.summary = '%d files in protected areas scanned' % scanned
    return c


def check_vscode_tasks(c):
    """The VS Code tasks run both checks; the combined task runs them in sequence (D11)."""
    try:
        tasks = {t.get('label'): t for t in json.loads(read(ROOT / '.vscode' / 'tasks.json'))['tasks']}
    except (ValueError, KeyError, TypeError):
        c.fail('.vscode/tasks.json', 'not a valid tasks file')
        return
    for label, args in VS_TASKS.items():
        task = tasks.get(label)
        if task is None:
            c.fail('.vscode/tasks.json', 'task "%s" missing' % label)
        elif args is not None and (task.get('command') != 'python3' or task.get('args') != args):
            c.fail('.vscode/tasks.json', 'task "%s" must run python3 %s' % (label, ' '.join(args)))
        elif args is None and (task.get('dependsOrder') != 'sequence' or task.get('dependsOn') != [
                k for k, v in VS_TASKS.items() if v is not None]):
            c.fail('.vscode/tasks.json', 'task "%s" must run the other tasks in sequence' % label)


def check_traceability(inv):
    """review_matrix.csv rows point at real source lines; TRACEABILITY.md covers every flow."""
    c = Check('traceability')
    path = ROOT / 'review_matrix.csv'
    if not path.is_file():
        c.fail('review_matrix.csv', 'missing')
        return c
    with path.open(newline='', encoding='utf-8') as fh:
        rows = list(csv.reader(fh))
    if not rows or rows[0] != TRACE_HEADER:
        c.fail('review_matrix.csv:1', 'header must be %s' % ','.join(TRACE_HEADER))
        return c
    flows = list(inv.flows) + [SUPPLEMENTARY]
    layers, counts, seen, text_cache = defaultdict(set), defaultdict(Counter), set(), {}
    for n, r in enumerate(rows[1:], 2):
        where = 'review_matrix.csv:%d' % n
        if len(r) != len(TRACE_HEADER):
            c.fail(where, '%d cells instead of %d' % (len(r), len(TRACE_HEADER)))
            continue
        flow, layer, status, root, rpath, symbol, lines, detail = r
        if flow not in flows:
            c.fail(where, 'unknown flow %s' % flow)
            continue
        if layer not in TRACE_LAYERS or status not in TRACE_STATUS:
            c.fail(where, 'unknown layer or status')
            continue
        layers[flow].add(layer)
        counts[flow][status] += 1
        key = (flow, layer, root, rpath, lines, symbol)
        if key in seen:
            c.fail(where, 'duplicate row')
        seen.add(key)
        if status in ('missing', 'n/a'):
            if root != 'none' or rpath or lines:
                c.fail(where, '%s rows use root none with empty path and lines' % status)
            if not detail.strip():
                c.fail(where, '%s rows must record the search or the reason' % status)
            continue
        if root not in TRACE_ROOTS:
            c.fail(where, 'unknown root %s' % root)
            continue
        base = (ROOT / TRACE_ROOTS[root]).resolve()
        target = (base / rpath).resolve()
        if base not in target.parents or not target.is_file():
            c.fail(where, 'no file %s under root %s' % (rpath, root))
            continue
        m = re.fullmatch(r'(\d+)(?:-(\d+))?', lines)
        if target not in text_cache:
            text_cache[target] = target.read_text(encoding='utf-8', errors='replace').splitlines()
        text = text_cache[target]
        if not m or not 1 <= int(m.group(1)) <= int(m.group(2) or m.group(1)) <= len(text):
            c.fail(where, 'line range %s outside the file' % lines)
            continue
        if not symbol or symbol not in '\n'.join(text[int(m.group(1)) - 1:int(m.group(2) or m.group(1))]):
            c.fail(where, 'symbol not found in the cited lines')
        if layer in ('api_client', 'controller') and status == 'confirmed' and not re.match(
                r'(GET|POST|PUT|PATCH|DELETE) /', detail):
            c.fail(where, 'confirmed %s rows start the detail with METHOD /path' % layer)
    for flow in flows:
        missing = [l for l in TRACE_LAYERS if l not in layers[flow]]
        if missing:
            c.fail('review_matrix.csv', '%s has no row for %s' % (flow, ', '.join(missing)))
    doc = ROOT / 'TRACEABILITY.md'
    if not doc.is_file():
        c.fail('TRACEABILITY.md', 'missing')
        return c
    text = read(doc)
    for flow in inv.flows:
        if not re.search(r'^### %s$' % flow, text, re.M):
            c.fail('TRACEABILITY.md', 'no section for %s' % flow)
    if not re.search(r'^## Vendor banking$', text, re.M):
        c.fail('TRACEABILITY.md', 'no Vendor banking section')
    listed = set()
    for heading, header, trows in tables(text):
        if heading != 'Coverage':
            continue
        for n, row in trows:
            m = re.match(r'\[(DF-\d{3}|%s)\]' % SUPPLEMENTARY, row[0])
            if not m:
                continue
            flow = m.group(1)
            listed.add(flow)
            want = [sum(counts[flow].values())] + [counts[flow][s] for s in TRACE_STATUS]
            if row[2:] != [str(x) for x in want]:
                c.fail('TRACEABILITY.md:%d' % n, '%s counts differ from review_matrix.csv' % flow)
    for flow in set(flows) - listed:
        c.fail('TRACEABILITY.md', '%s missing from the coverage table' % flow)
    total = Counter()
    for flow in flows:
        total.update(counts[flow])
    c.summary = '%d rows for %d flows and Vendor banking; every row re-checked against the source (%s)' % (
        sum(total.values()), len(inv.flows), ', '.join('%d %s' % (total[s], s) for s in TRACE_STATUS))
    return c


def check_plan(inv):
    """PLAN.md lists each flow exactly once, upstream before downstream, matching its sprints."""
    c = Check('plan')
    path = ROOT / 'PLAN.md'
    if not path.is_file():
        c.fail('PLAN.md', 'missing')
        return c
    order, sprint_of, sprints, profile = [], {}, [], set()
    for heading, header, rows in tables(read(path)):
        if header == ['#', 'Flow', 'Title', 'Sprint', 'Cross-references']:
            for n, row in rows:
                where = 'PLAN.md:%d' % n
                fid = row[1]
                if fid not in inv.flows:
                    c.fail(where, '%s is not a reviewable flow' % fid)
                    continue
                if row[0] != str(len(order) + 1):
                    c.fail(where, 'numbering out of sequence')
                if row[2] != inv.flows[fid]['title']:
                    c.fail(where, '%s title differs from the explorer' % fid)
                if fid in order:
                    c.fail(where, '%s listed twice' % fid)
                order.append(fid)
                sprint_of[fid] = row[3]
        elif header[:4] == ['Sprint', 'Milestone', 'Objective', 'Flows, in order']:
            for n, row in rows:
                sprints.append((n, row[0], re.findall(r'DF-\d{3}', row[3])))
        elif header[:7] == ['Flow', 'DS', 'UI', 'DR', 'Q', 'CF', 'Decision items']:
            for n, row in rows:
                fid, f = row[0], inv.flows.get(row[0])
                if f is None:
                    c.fail('PLAN.md:%d' % n, 'unknown flow %s' % row[0])
                    continue
                profile.add(fid)
                want = [len(f['steps']), len(f['screens']), len(f['rules']), len(f['qs']),
                        len(f['conflicts']), inv.decision_items(fid)]
                if row[1:7] != [str(x) for x in want]:
                    c.fail('PLAN.md:%d' % n, '%s counts differ from the explorer' % fid)
    for fid in inv.flows:
        if fid not in order:
            c.fail('PLAN.md', '%s missing from the primary execution order' % fid)
        if fid not in profile:
            c.fail('PLAN.md', '%s missing from the complexity profile' % fid)
    pos = {f: i for i, f in enumerate(order)}
    for (up, down) in inv.edges():
        if up in pos and down in pos and pos[up] > pos[down]:
            c.fail('PLAN.md', 'documented upstream %s comes after %s' % (up, down))
    in_sprints = [f for _, _, fl in sprints for f in fl]
    if in_sprints != order:
        c.fail('PLAN.md', 'sprint table and primary order list the flows differently')
    for n, sid, fl in sprints:
        for f in fl:
            if sprint_of.get(f) != sid:
                c.fail('PLAN.md:%d' % n, '%s is in %s here but not in the primary order' % (f, sid))
    c.summary = '%d of %d flows in the primary order, each once; %d sprints; %d documented links in order' % (
        len(set(order)), len(inv.flows), len(sprints), len(inv.edges()))
    return c


def check_confidentiality():
    c = Check('confidentiality')
    redactor = load_redactor()
    strict = (sorted(ROOT.glob('*.md')) + sorted(ROOT.glob('*.csv')) + sorted(REVIEWS.rglob('*.md'))
              + sorted(REVIEWS.glob('DF-*/SUBMISSION.json')) + sorted(SUBMISSIONS.glob('*'))
              + sorted((ROOT / 'reports').glob('*.md')) + sorted((ROOT / 'reports').glob('*.csv'))
              + sorted(WORKBOOKS.glob('*.md'))
              + [p for p in sorted((ROOT / 'tools').glob('*.py')) if p.name != 'redact.py'])
    local = [p for folder in ('local/evidence', 'local/exports') for p in sorted((ROOT / folder).rglob('*'))
             if p.is_file() and p.suffix.lower() in ('.md', '.txt', '.log', '.json', '.csv')]
    for files, report in ((strict, c.fail), (local, c.warn)):
        for path in files:
            for n, line in enumerate(read(path).splitlines(), 1):
                # Count only markers that redaction introduced, not ones already in the text.
                marker = r'\[REDACTED:([\w-]+)\]'
                added = Counter(re.findall(marker, redactor.redact(line))) - Counter(re.findall(marker, line))
                for category in sorted(added):
                    report('%s:%d' % (rel(path), n), 'possible %s' % category)
    c.summary = '%d tracked text files and %d local evidence/export files scanned' % (
        len(strict), len(local))
    return c


# ---------------------------------------------------------------- explorer submissions

def answer_scope(inv, fid):
    """Q and CF answers the explorer includes in a flow export (its inScope rule)."""
    flow = inv.flows[fid]
    keys = set(flow['qs']) | set(flow['conflicts'])
    return keys | {inv.conflict_q[cf] for cf in flow['conflicts'] if cf in inv.conflict_q}


def load_export(c, inv, path, scope):
    """Parse one native export and apply the explorer's own import validation. Returns {key: record}."""
    where = rel(path)
    try:
        data = json.loads(read(path))
    except ValueError as exc:
        c.fail(where, 'not valid JSON (%s)' % exc)
        return {}
    if data.get('format') != EXPORT_FORMAT or data.get('version') != 1 or not isinstance(data.get('reviews'), list):
        c.fail(where, 'not a native explorer export (format %s, version 1)' % EXPORT_FORMAT)
        return {}
    if data.get('scope') != scope:
        c.fail(where, 'scope must be %s' % json.dumps(scope))
    if data.get('reviewer') != OWNER or 'reviewers' in data:
        c.fail(where, 'reviewer must be %s' % OWNER)
    if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z', str(data.get('exportedAt', ''))):
        c.fail(where, 'exportedAt must be an ISO timestamp')
    rules_in_flows = {r for f in inv.flows.values() for r in f['rules']}
    library = {r for r in inv.of_type['Rules'] if r not in rules_in_flows}
    answers = {k for k in inv.known if re.fullmatch(r'(?:Q|CF)-\d{3}', k)}
    flow_keys = {k for fid in inv.flows for k in inv.decision_keys(fid)}
    out = {}
    for n, row in enumerate(data['reviews'], 1):
        key = row.get('key') if isinstance(row, dict) else None
        at = '%s record %d (%s)' % (where, n, key)
        if not isinstance(row, dict) or set(row) != {'key', 'reviewer', 'decision', 'notes', 'updatedAt'}:
            c.fail(at, 'record fields must be key, reviewer, decision, notes, updatedAt')
            continue
        if key not in flow_keys | library | answers:
            c.fail(at, 'unknown review key')
        if key in out:
            c.fail(at, 'duplicate review key')
        if row['reviewer'] != OWNER:
            c.fail(at, 'record reviewer must be %s' % OWNER)
        if key in answers:
            if row['decision'] != 'answered':
                c.fail(at, 'an answer must have decision "answered"')
        elif row['decision'] not in EXPLORER_DECISIONS:
            c.fail(at, 'decision must be one of %s' % ', '.join(EXPLORER_DECISIONS))
        if not isinstance(row['notes'], str) or not row['notes'].strip() or row['notes'] != row['notes'].strip():
            c.fail(at, 'notes must be non-empty trimmed text')
        if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z', str(row['updatedAt'])):
            c.fail(at, 'updatedAt must be an ISO timestamp')
        out[key] = row
    return out


def submission_section(c, where, text):
    """Field/Value table of '## Flow Explorer Submission' in a flow review."""
    m = re.search(r'^## Flow Explorer Submission\s*$', text, re.M)
    if not m:
        c.fail(where, 'section "Flow Explorer Submission" missing')
        return {}
    nxt = re.search(r'^## ', text[m.end():], re.M)
    body = text[m.end(): m.end() + nxt.start() if nxt else len(text)]
    fields = {}
    for _, header, rows in tables(body):
        if header[:2] == ['Field', 'Value']:
            fields.update({r[0]: r[1] for _, r in rows if len(r) >= 2})
    missing = [f for f in SUBMISSION_FIELDS if f not in fields]
    if missing:
        c.fail(where, 'Flow Explorer Submission lacks fields: %s' % ', '.join(missing))
    return fields


def first_int(value):
    m = re.match(r'\s*(\d[\d,]*)', value or '')
    return int(m.group(1).replace(',', '')) if m else None


def check_submissions(inv):
    """Published native explorer exports: per flow, consolidated, register and checksums."""
    c = Check('submissions')
    per_flow, counts = {}, {}
    for fid in sorted(inv.flows):
        path = REVIEWS / fid / 'SUBMISSION.json'
        where = rel(path)
        if not path.is_file():
            c.fail(where, 'flow submission missing')
            continue
        recs = load_export(c, inv, path, {'type': 'flow', 'flowId': fid})
        per_flow[fid] = recs
        keys, scope = inv.decision_keys(fid), answer_scope(inv, fid)
        extra = [k for k in recs if k not in keys and k not in scope]
        missing = [k for k in keys if k not in recs] + sorted(k for k in scope if k not in recs)
        if extra:
            c.fail(where, 'records outside the flow scope: %s' % ', '.join(extra[:LIMIT]))
        if missing:
            c.fail(where, 'scoped items without a record: %s' % ', '.join(missing[:LIMIT]))
        review = REVIEWS / fid / 'REVIEW.md'
        text = read(review) if review.is_file() else ''
        s14 = review_sections(text).get('14', (0, ''))[1]
        for _, header, rows in tables(s14):
            if header[:2] != ['Item', 'Proposed design decision']:
                continue
            for n, row in rows:
                key = re.sub(r'^`|`$', '', row[0]).replace(' (whole flow)', '')
                rec = recs.get(key)
                if rec and EXPLORER_DECISIONS.get(rec['decision']) != row[1]:
                    c.fail('%s:%d' % (rel(review), n), '%s: section 14 decision %s differs from the submitted %s'
                           % (key, row[1], rec['decision']))
        mine = [recs[k] for k in keys if k in recs]
        tally = Counter(r['decision'] for r in mine)
        counts[fid] = dict(expected=len(keys), submitted=len(mine), approved=tally['approved'],
                           rejected=tally['rejected'], notes=tally['notes'],
                           q=sum(1 for k in scope if k.startswith('Q-') and k in recs),
                           cf=sum(1 for k in scope if k.startswith('CF-') and k in recs), missing=len(missing))
        fields = submission_section(c, rel(review), text)
        want = {'Flow ID': fid, 'Reviewer': OWNER,
                'Expected scoped decision items': counts[fid]['expected'],
                'Submitted scoped decision items': counts[fid]['submitted'],
                'Approved count': counts[fid]['approved'], 'Rejected count': counts[fid]['rejected'],
                'Notes-only count': counts[fid]['notes'], 'Linked questions answered': counts[fid]['q'],
                'Linked conflicts answered': counts[fid]['cf'], 'Missing review items': counts[fid]['missing']}
        for field, value in want.items():
            if field in fields:
                got = fields[field] if isinstance(value, str) else first_int(fields[field])
                if got != value:
                    c.fail(rel(review), 'Flow Explorer Submission: %s must be %s' % (field, value))
        if 'Submission file' in fields and '(SUBMISSION.json)' not in fields['Submission file']:
            c.fail(rel(review), 'Flow Explorer Submission must link SUBMISSION.json')
    # consolidated export
    if not SUBMISSIONS.is_dir():
        c.fail('submissions', 'folder missing')
        c.summary = '%d flow submission(s); no consolidated submission' % len(per_flow)
        return c
    for p in sorted(SUBMISSIONS.iterdir()):
        if p.name not in SUBMISSION_FILES:
            c.fail(rel(p), 'unexpected file in submissions/ (allowed: %s)' % ', '.join(sorted(SUBMISSION_FILES)))
    for name in sorted(SUBMISSION_FILES):
        if not (SUBMISSIONS / name).is_file():
            c.fail('submissions/' + name, 'missing')
    total = {}
    cpath = SUBMISSIONS / CONSOLIDATED
    if cpath.is_file():
        total = load_export(c, inv, cpath, {'type': 'system'})
        rules_in_flows = {r for f in inv.flows.values() for r in f['rules']}
        want_keys = ({k for fid in inv.flows for k in inv.decision_keys(fid)}
                     | {r for r in inv.of_type['Rules'] if r not in rules_in_flows}
                     | {k for k in inv.known if re.fullmatch(r'(?:Q|CF)-\d{3}', k)})
        if set(total) != want_keys:
            c.fail(rel(cpath), 'consolidated keys differ from the scope: %d missing, %d extra' % (
                len(want_keys - set(total)), len(set(total) - want_keys)))
        for fid, recs in per_flow.items():
            for key, rec in recs.items():
                if key in total and total[key] != rec:
                    c.fail(rel(cpath), '%s differs from reviews/%s/SUBMISSION.json' % (key, fid))
    # checksums
    cs = SUBMISSIONS / 'CHECKSUMS.sha256'
    listed = {}
    if cs.is_file():
        for n, line in enumerate(read(cs).splitlines(), 1):
            m = re.fullmatch(r'([0-9a-f]{64})  (\S+)', line)
            if not m:
                c.fail('%s:%d' % (rel(cs), n), 'line must read "<sha256>  <path>"')
                continue
            listed[m.group(2)] = m.group(1)
            target = ROOT / m.group(2)
            if not target.is_file():
                c.fail('%s:%d' % (rel(cs), n), '%s does not exist' % m.group(2))
            elif hashlib.sha256(read(target).encode()).hexdigest() != m.group(1):
                c.fail('%s:%d' % (rel(cs), n), 'checksum mismatch for %s' % m.group(2))
        for want in ['submissions/' + CONSOLIDATED] + ['reviews/%s/SUBMISSION.json' % f for f in sorted(inv.flows)]:
            if want not in listed:
                c.fail(rel(cs), '%s is not listed' % want)
    # register
    reg = SUBMISSIONS / 'SUBMISSION_REGISTER.csv'
    if reg.is_file():
        rows = list(csv.reader(io.StringIO(read(reg))))
        if not rows or rows[0] != SUBMISSION_REGISTER_HEADER:
            c.fail(rel(reg), 'header must be: %s' % ', '.join(SUBMISSION_REGISTER_HEADER))
        seen = set()
        for n, row in enumerate(rows[1:], 2):
            r = dict(zip(SUBMISSION_REGISTER_HEADER, row))
            fid = r.get('Flow ID')
            if fid not in inv.flows or fid in seen:
                c.fail('%s:%d' % (rel(reg), n), 'unknown or repeated flow %s' % fid)
                continue
            seen.add(fid)
            k = counts.get(fid, {})
            for col, key in (('Expected Decision Items', 'expected'), ('Submitted Decision Items', 'submitted'),
                             ('Approved', 'approved'), ('Rejected', 'rejected'), ('Notes Only', 'notes'),
                             ('Questions Answered', 'q'), ('Conflicts Answered', 'cf'), ('Missing Items', 'missing')):
                if k and first_int(r.get(col)) != k[key]:
                    c.fail('%s:%d' % (rel(reg), n), '%s %s must be %d' % (fid, col, k[key]))
            if r.get('Reviewer') != OWNER or r.get('Flow Name') != inv.flows[fid]['title']:
                c.fail('%s:%d' % (rel(reg), n), '%s reviewer or flow name differs' % fid)
            sub_file = 'reviews/%s/SUBMISSION.json' % fid
            if r.get('Submission File') != sub_file or r.get('SHA-256') != listed.get(sub_file):
                c.fail('%s:%d' % (rel(reg), n), '%s submission file or SHA-256 differs from CHECKSUMS.sha256' % fid)
        for fid in sorted(set(inv.flows) - seen):
            c.fail(rel(reg), '%s has no register row' % fid)
    tally = Counter(r['decision'] for r in total.values())
    c.summary = ('%d flow submissions; consolidated %d records (%d approved, %d rejected, %d notes only, %d answers)'
                 % (len(per_flow), len(total), tally['approved'], tally['rejected'], tally['notes'], tally['answered']))
    return c


# ---------------------------------------------------------------- main

def main(argv):
    verbose = '-v' in argv[1:]
    print('3lababee derived-artifact validation (separate from tools/verify.py)')
    inv = Inventory()
    scope, confirmed = check_scope(inv)
    docs = (sorted(ROOT.glob('*.md')) + sorted(REVIEWS.rglob('*.md'))
            + sorted((ROOT / 'reports').glob('*.md')) + sorted(WORKBOOKS.glob('*.md'))
            + sorted(SUBMISSIONS.glob('*.md')))
    checks = [check_inventory(inv), check_handoff(inv), check_workbooks(inv), check_links(docs),
              check_flows_md(inv, confirmed), scope, check_traceability(inv), check_plan(inv),
              check_template(inv),
              check_reviews(inv, confirmed), check_submissions(inv), check_protected(), check_confidentiality()]
    counts = Counter(check.report(verbose) for check in checks)
    print('Result: %d passed, %d with warnings, %d failed' % (
        counts['PASS'], counts['WARN'], counts['FAIL']))
    return 1 if counts['FAIL'] else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
