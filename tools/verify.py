import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
records=json.loads((root/'references.json').read_text())
bad=[]
for path,expected in records.items():
    p=root/path
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected:
        bad.append(path)
print(len(records),'references checked,',len(bad),'missing or changed')
for path in bad: print(path)
raise SystemExit(bool(bad))
