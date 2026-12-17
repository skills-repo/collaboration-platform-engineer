#!/usr/bin/env python3
"""Candidate-only scanner for credentials in collaboration-platform manifests.

Finds suspicious token/secret/webhook literals. It never decides intent and never
connects to a platform. Supports --strict and --selfcheck.
"""
import argparse
import json
import re
import sys

PATTERNS = [
    ("kv_secret", re.compile(
        r"(?i)\b(api[_-]?key|secret|token|password|passwd|access[_-]?key)\b\s*[:=]\s*[\"']?"
        r"[A-Za-z0-9_\-./+=]{16,}" )),
    ("webhook_key", re.compile(
        r"https?://[^\s\"']+(?:key|token|secret)=[A-Za-z0-9_\-]{12,}")),
    ("sk_token", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("long_hex", re.compile(r"\b[0-9a-fA-F]{32,}\b")),
]


def scan(text):
    findings = []
    for line_no, line in enumerate(text.splitlines(), 1):
        for name, pattern in PATTERNS:
            for m in pattern.finditer(line):
                findings.append({
                    "code": name,
                    "line": line_no,
                    "match": m.group(0)[:80],
                })
    return findings


GOOD = "token: <from-env>\nwebhook: https://example.invalid/hook?key=<redacted>\n"
BAD = ("token: abcdef1234567890abcdef\n"
       "webhook: https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=abcdefghijklmnop\n"
       "api_key: sk-abcdefghijklmnopqrstuvwx\n")


def selfcheck():
    good = scan(GOOD)
    bad = scan(BAD)
    codes = {f["code"] for f in bad}
    expected = {"kv_secret", "webhook_key", "sk_token"}
    missing = expected - codes
    ok = not good and not missing
    result = {"ok": ok, "good_findings": good, "bad_findings": bad,
              "expected_codes": sorted(expected), "missing_codes": sorted(missing)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", help="text/JSON file to scan; reads stdin if omitted")
    ap.add_argument("--strict", action="store_true", help="exit 1 when candidates exist")
    ap.add_argument("--json", action="store_true", help="emit JSON result")
    ap.add_argument("--selfcheck", action="store_true", help="run built-in good/bad samples")
    args = ap.parse_args()

    if args.selfcheck:
        return selfcheck()
    if args.input:
        with open(args.input, "r", encoding="utf-8") as fh:
            text = fh.read()
    else:
        text = sys.stdin.read()

    findings = scan(text)
    result = {"findings": findings, "count": len(findings),
              "note": "candidate-only; confirm and rotate manually"}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for f in findings:
            print(f"{f['code']}:L{f['line']}: {f['match']}")
        print(f"candidates={len(findings)}")
    return 1 if args.strict and findings else 0


if __name__ == "__main__":
    sys.exit(main())
