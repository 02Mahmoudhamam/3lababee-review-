"""Write reports/FINDINGS_REGISTER.csv from the finding blocks in reviews/.

Usage:
    python3 -I -B tools/findings_register.py          # write the register
    python3 -I -B tools/findings_register.py --check  # report whether it is current

One row per finding (DF-xxx-Fnnn in a flow review, SYS-Fnnn in SHARED_FINDINGS.md), with the
rating fields copied verbatim from the block. The register is derived: never edit it by hand;
change the review and run this script again. tools/validate_workspace.py checks that every row
still matches its block.
"""
import csv
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import validate_workspace as v


def review_files():
    flows = sorted(p / 'REVIEW.md' for p in v.REVIEWS.iterdir()
                   if p.is_dir() and re.fullmatch(r'DF-\d{3}', p.name) and (p / 'REVIEW.md').is_file())
    return flows + [v.REVIEWS / 'SHARED_FINDINGS.md']


def sys_affected():
    """Affected flows of each SYS finding, from the summary table of SHARED_FINDINGS.md."""
    out = {}
    for _, header, rows in v.tables(v.read(v.REVIEWS / 'SHARED_FINDINGS.md')):
        if header[:1] == ['ID'] and 'Affected flows' in header:
            col = header.index('Affected flows')
            for _, row in rows:
                m = re.search(r'SYS-F\d{3}', row[0])
                if m and col < len(row):
                    out[m.group(0)] = row[col]
    return out


def order(fid):
    return (1, fid) if fid.startswith('SYS') else (0, fid)


def build():
    blocks, shared = v.finding_blocks(review_files()), sys_affected()
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator='\n')
    out.writerow(v.REGISTER_HEADER)
    for fid in sorted(blocks, key=order):
        src, title, fields = blocks[fid]
        if fid.startswith('DF-'):
            others = re.findall(r'DF-\d{3}(?!-)', fields.get('Affected flow, steps, screens and rules', ''))
            flows = '; '.join(dict.fromkeys([fid[:6]] + others))
        else:
            flows = shared.get(fid, '') or fields.get('Affected flows', '')
        refs = sorted(set(v.FINDING_RE.findall(fields.get('Shared reference', ''))) - {fid})
        out.writerow([fid, title, src, flows] + [fields.get(c, '') for c in v.REGISTER_COPIED[:7]]
                     + ['; '.join(refs) or 'None', fields.get('Status', '')])
    return buf.getvalue(), len(blocks)


def main(argv):
    text, n = build()
    if '--check' in argv[1:]:
        current = v.REGISTER.is_file() and v.read(v.REGISTER) == text
        print('%s is %s (%d findings)' % (v.rel(v.REGISTER), 'current' if current else 'out of date', n))
        return 0 if current else 1
    v.REGISTER.parent.mkdir(exist_ok=True)
    v.REGISTER.write_text(text, encoding='utf-8')
    print('wrote %s: %d findings' % (v.rel(v.REGISTER), n))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
