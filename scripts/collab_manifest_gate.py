#!/usr/bin/env python3
"""Field-level gate for collaboration-platform operation manifests.

Checks required fields, enums, evidence completeness and read-back obligation.
Does not connect to any platform. Supports --strict and --selfcheck.
"""
import argparse
import json
import sys

PLATFORMS = {"lark", "wecom", "tmeet", "cross"}
OPERATIONS = {"read", "write", "permission_change"}
TARGET_TYPES = {"base", "doc", "chat", "meeting", "record", "other"}
IDENTITIES = {"user", "bot", "app"}
LAYERS = ("l1_structure", "l2_readback", "l3_live")
STATUSES = {"done", "skip", "pending", "fail"}


def check(manifest):
    findings = []

    def need(obj, key, path):
        if not isinstance(obj, dict) or key not in obj:
            findings.append({"code": "missing_field", "field": f"{path}.{key}"})

    def enum(value, allowed, field):
        if value not in allowed:
            findings.append({"code": "invalid_enum", "field": field, "value": str(value)})

    def nonempty(value, field):
        if not isinstance(value, str) or not value.strip():
            findings.append({"code": "empty_value", "field": field})

    for key in ("platform", "operation", "target", "identity", "change_summary",
                "verifications"):
        need(manifest, key, "$")
    if not isinstance(manifest, dict):
        return findings

    enum(manifest.get("platform"), PLATFORMS, "$.platform")
    enum(manifest.get("operation"), OPERATIONS, "$.operation")
    nonempty(manifest.get("change_summary"), "$.change_summary")

    target = manifest.get("target")
    if isinstance(target, dict):
        enum(target.get("type"), TARGET_TYPES, "$.target.type")
        nonempty(target.get("id"), "$.target.id")
    elif target is not None:
        findings.append({"code": "invalid_type", "field": "$.target"})

    identity = manifest.get("identity")
    if isinstance(identity, dict):
        enum(identity.get("type"), IDENTITIES, "$.identity.type")
        nonempty(identity.get("source"), "$.identity.source")
    elif identity is not None:
        findings.append({"code": "invalid_type", "field": "$.identity"})

    op = manifest.get("operation")
    if op in ("write", "permission_change"):
        need(manifest, "rollback_plan", "$")
        nonempty(manifest.get("rollback_plan"), "$.rollback_plan")

    verifications = manifest.get("verifications")
    if isinstance(verifications, dict):
        for layer in LAYERS:
            if layer not in verifications:
                findings.append({"code": "missing_field", "field": f"$.verifications.{layer}"})
                continue
            item = verifications[layer]
            if not isinstance(item, dict):
                findings.append({"code": "invalid_type", "field": f"$.verifications.{layer}"})
                continue
            status = item.get("status")
            enum(status, STATUSES, f"$.verifications.{layer}.status")
            if status == "done":
                nonempty(item.get("evidence"), f"$.verifications.{layer}.evidence")
            elif status == "skip":
                nonempty(item.get("skip_reason"), f"$.verifications.{layer}.skip_reason")
        l2 = verifications.get("l2_readback")
        if op in ("write", "permission_change") and isinstance(l2, dict):
            if l2.get("status") != "done" or not str(l2.get("evidence") or "").strip():
                findings.append({"code": "write_without_readback", "field": "$.verifications.l2_readback"})
        for extra in set(verifications) - set(LAYERS):
            findings.append({"code": "unknown_verification_layer", "field": f"$.verifications.{extra}"})
    elif verifications is not None:
        findings.append({"code": "invalid_type", "field": "$.verifications"})

    return findings


GOOD = {
    "platform": "lark",
    "operation": "write",
    "target": {"type": "record", "id": "rec_123"},
    "identity": {"type": "user", "source": "--as user"},
    "change_summary": "update one base record",
    "rollback_plan": "restore original field value",
    "verifications": {
        "l1_structure": {"status": "done", "evidence": "schema rechecked"},
        "l2_readback": {"status": "done", "evidence": "record re-fetched"},
        "l3_live": {"status": "skip", "skip_reason": "single reversible record"},
    },
}

BAD = {
    "platform": "unknown",
    "operation": "write",
    "target": {"type": "mystery", "id": ""},
    "identity": {"type": "ghost", "source": ""},
    "change_summary": "",
    "verifications": {
        "l1_structure": {"status": "done"},
        "l2_readback": {"status": "skip", "skip_reason": ""},
        "l3_live": {"status": "done", "evidence": ""},
        "l9_bogus": {"status": "done", "evidence": "x"},
    },
}


def selfcheck():
    good = check(GOOD)
    bad = check(BAD)
    codes = {f["code"] for f in bad}
    expected = {"invalid_enum", "empty_value", "missing_field", "write_without_readback",
                "unknown_verification_layer"}
    missing = expected - codes
    ok = not good and not missing
    result = {"ok": ok, "good_findings": good, "bad_findings": bad,
              "expected_codes": sorted(expected), "missing_codes": sorted(missing)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", help="manifest JSON file")
    ap.add_argument("--strict", action="store_true", help="exit 1 when findings exist")
    ap.add_argument("--json", action="store_true", help="emit JSON result")
    ap.add_argument("--selfcheck", action="store_true", help="run built-in good/bad samples")
    args = ap.parse_args()

    if args.selfcheck:
        return selfcheck()
    if not args.input:
        ap.error("--input is required unless --selfcheck is used")
    try:
        with open(args.input, "r", encoding="utf-8") as fh:
            manifest = json.load(fh)
    except Exception as exc:
        print(json.dumps({"error": str(exc), "findings": []}, ensure_ascii=False))
        return 1

    findings = check(manifest)
    result = {"findings": findings, "count": len(findings)}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for f in findings:
            print(f"{f['code']}: {f.get('field', '')}")
        print(f"findings={len(findings)}")
    return 1 if args.strict and findings else 0


if __name__ == "__main__":
    sys.exit(main())
