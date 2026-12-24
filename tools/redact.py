"""Redact sensitive values from inspection output before it is displayed.

Usage:
    <command> | python3 tools/redact.py
    python3 tools/redact.py FILE [FILE ...]
    python3 tools/redact.py --self-test

The filter replaces credentials, tokens, keys, connection strings, IPv4
addresses, e-mail addresses and phone numbers with a category marker such as
[REDACTED:secret]. It keeps the surrounding text so the location and category
of a sensitive value remain visible. It is a safety net for review work, not a
secret scanner: always prefer commands that print only paths and line numbers.
"""
import re
import sys

SECRET_KEY = (
    r'(?:pass(?:word|wd|phrase)?|pwd|secret|token|api[_-]?key|apikey|private[_-]?key|'
    r'client[_-]?secret|credentials?|encryption[_-]?key|access[_-]?key|auth[_-]?key|'
    r'signing[_-]?key|hmac[_-]?key|session[_-]?key)'
)

RULES = [
    ('private-key', re.compile(
        r'-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----', re.S)),
    ('jwt', re.compile(r'\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}')),
    ('google-api-key', re.compile(r'\bAIza[0-9A-Za-z_\-]{35}')),
    ('aws-access-key', re.compile(r'\b(?:AKIA|ASIA)[0-9A-Z]{16}\b')),
    ('provider-token', re.compile(r'\b(?:sk|pk|rk)_(?:live|test)_[0-9A-Za-z]{10,}\b')),
    ('provider-token', re.compile(r'\b(?:ghp|gho|ghs|glpat)[-_][0-9A-Za-z_-]{16,}\b')),
    ('provider-token', re.compile(r'\bxox[abprs]-[0-9A-Za-z-]{10,}\b')),
]

# Rules whose replacement keeps a prefix captured in group 1.
PREFIXED_RULES = [
    ('token', re.compile(r'(\b(?:Bearer|Basic)\s+)[A-Za-z0-9._~+/=-]{8,}', re.I)),
    # key = value, key: value, "key": "value", key="value" (properties, YAML, JSON, env, code)
    ('secret', re.compile(
        r'''((?:^|[\s,{(;"'])[\w.\-]*''' + SECRET_KEY + r'''[\w.\-]*["']?\s*(?:=|:|=>)\s*["']?)'''
        r'''(?!\$\{)(?!\[REDACTED)([^\s"',;)}]{3,})''', re.I)),
    # Literal passed to an encoder or password builder: encode("..."), password("...")
    ('secret', re.compile(r'''((?:encode|password|setPassword|withPassword)\s*\(\s*["'])[^"']+''', re.I)),
    # Credentials embedded in URLs: scheme://user:pass@host
    ('credentials', re.compile(r'''((?:[a-z][a-z0-9+.-]*)://)[^\s/:@"']+:[^\s/@"']+(?=@)''', re.I)),
]

WHOLE_RULES = [
    ('connection-string', re.compile(r'\bjdbc:[a-z0-9]+:[^\s"\'<>]+', re.I)),
    ('connection-string', re.compile(r'\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqp)://[^\s"\'<>]+', re.I)),
    ('email', re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')),
    ('phone', re.compile(r'(?<![\w+])\+\d{9,15}\b')),
    ('phone', re.compile(r'(?<!\d)07[789]\d{7}(?!\d)')),
]

IPV4 = re.compile(r'(?<![\d.])((?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3})(?![\d.])')
SAFE_IPV4 = {'127.0.0.1', '0.0.0.0', '10.0.2.2', '255.255.255.255'}


def redact(text):
    for name, rx in RULES:
        text = rx.sub('[REDACTED:%s]' % name, text)
    for name, rx in WHOLE_RULES[:2]:
        text = rx.sub('[REDACTED:%s]' % name, text)
    for name, rx in PREFIXED_RULES:
        text = rx.sub(lambda m: m.group(1) + '[REDACTED:%s]' % name, text)
    for name, rx in WHOLE_RULES[2:]:
        text = rx.sub('[REDACTED:%s]' % name, text)
    text = IPV4.sub(lambda m: m.group(1) if m.group(1) in SAFE_IPV4 else '[REDACTED:ipv4]', text)
    return text


def self_test():
    # Fictional values only.
    cases = [
        ('app.jwt.secret=Zx9fictionalSigningValue1234567890', 'Zx9fictional'),
        ('db.password = notARealPassword!', 'notARealPassword'),
        ('"apiKey": "abc123fictional"', 'abc123fictional'),
        ('.password(passwordEncoder.encode("fictional-pass"))', 'fictional-pass'),
        ('Authorization: Bearer abcdefghijklmnop.qrstuv', 'abcdefghijklmnop'),
        ('key AIza' + 'A' * 35, 'AIza' + 'A' * 35),
        ('token eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.c2lnbmF0dXJlLXZhbHVl', 'eyJhbGci'),
        ('url=jdbc:postgresql://203.0.113.7:5432/demo', 'jdbc:postgresql'),
        ('https://user:hunter2@example.org/path', 'hunter2'),
        ('host 203.0.113.7:32080', '203.0.113.7'),
        ('mail someone@example.org', 'someone@example.org'),
        ('call +962790000000', '+962790000000'),
        ('-----BEGIN PRIVATE KEY-----\nMIIfictional\n-----END PRIVATE KEY-----', 'MIIfictional'),
    ]
    keep = [
        ('spring.datasource.password=${DB_PASSWORD}', '${DB_PASSWORD}'),
        ('loopback 127.0.0.1', '127.0.0.1'),
        ('sha256 2e09d6a83dca5a6f3785f4fce8f06e09a212bcd99de16244dabf8a9554057f81',
         '2e09d6a83dca5a6f3785f4fce8f06e09a212bcd99de16244dabf8a9554057f81'),
        ('see main/config/SecurityConfig.kt:49', 'SecurityConfig.kt:49'),
    ]
    failed = 0
    for raw, secret in cases:
        if secret in redact(raw):
            failed += 1
            print('NOT REDACTED (category shown only):', redact(raw).split('[')[0][:40] + '...')
    for raw, expected in keep:
        if expected not in redact(raw):
            failed += 1
            print('OVER-REDACTED:', raw[:60])
    print('%d redaction checks, %d failed' % (len(cases) + len(keep), failed))
    return failed == 0


def main(argv):
    if argv[1:] == ['--self-test']:
        return 0 if self_test() else 1
    if len(argv) > 1:
        for path in argv[1:]:
            with open(path, encoding='utf-8', errors='replace') as handle:
                sys.stdout.write(redact(handle.read()))
    else:
        for line in sys.stdin:
            sys.stdout.write(redact(line))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
