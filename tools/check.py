"""Limited deterministic XML/POM preflight. Never prints matched values."""
import argparse
import json
import os
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

MAX_BYTES = 2_000_000
MAX_FILES = 5000
VERSION = "0.1.0"
SECRET = {"password", "clientsecret", "accesstoken", "apikey", "privatekey", "token"}
SKIP = {"skipmunittests", "skiptests", "maventestskip"}
INSECURE = {"insecure", "trustall", "disablehostnameverification"}
PLACEHOLDER = re.compile(r"^\$\{[^{}]+\}$")
PAYLOAD = re.compile(r"#\[\s*(?:payload|attributes)\s*\]", re.I)

def local(name):
    return name.rsplit("}", 1)[-1].lower().replace("-", "").replace("_", "").replace(".", "")

def scan_xml(raw, path, pom=False):
    findings = []
    def add(rule):
        entry = {"rule_id": rule, "path": path}
        if entry not in findings:
            findings.append(entry)
    body = raw.decode("utf-8-sig", errors="strict")
    if "\x00" in body:
        raise ValueError("non-UTF-8 or NUL")
    if re.search(r"<!\s*(?:DOCTYPE|ENTITY)\b", body, re.I):
        add("MG-XML-001")
        return findings
    root = ET.fromstring(body)
    for element in root.iter():
        name = local(element.tag)
        values = [(local(k), v.strip()) for k, v in element.attrib.items()]
        if not list(element):
            values.append((name, (element.text or "").strip()))
        for key, value in values:
            if key in SECRET and value and not PLACEHOLDER.fullmatch(value):
                add("MG-SEC-001")
            if key in INSECURE and value.lower() == "true":
                add("MG-MULE-004")
            if pom and key in SKIP and value.lower() == "true":
                add("MG-TEST-001")
            if pom and key == "version" and (value.upper() in {"LATEST", "RELEASE"} or value.upper().endswith("-SNAPSHOT") or value.startswith(("[", "("))):
                add("MG-SUP-001")
        if name == "logger" and any(k == "message" and PAYLOAD.search(v) for k, v in values):
            add("MG-MULE-003")
    return findings

def evaluate(root):
    findings, errors = [], []
    scanned = 0
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        return {"version": VERSION, "scanned": 0, "findings": [], "errors": ["root must be a non-symlink directory"]}
    def walk_error(_):
        errors.append("directory traversal error")
    for base, dirs, files in os.walk(root, followlinks=False, onerror=walk_error):
        for d in dirs[:]:
            if (Path(base) / d).is_symlink():
                errors.append("symlink directory rejected")
                dirs.remove(d)
            elif d in {".git", "__pycache__", "target"}:
                dirs.remove(d)
        dirs.sort()
        for name in sorted(files):
            if not name.lower().endswith(".xml"):
                continue
            rel = str((Path(base) / name).relative_to(root))
            f = Path(base) / name
            scanned += 1
            if scanned > MAX_FILES:
                errors.append("file count limit exceeded")
                return {"version": VERSION, "scanned": scanned-1, "findings": findings, "errors": errors}
            try:
                if f.is_symlink() or not f.is_file():
                    raise ValueError("unsafe file type")
                with f.open("rb") as handle:
                    raw = handle.read(MAX_BYTES+1)
                if len(raw) > MAX_BYTES:
                    raise ValueError("size limit")
                findings.extend(scan_xml(raw, rel, pom=name.lower()=="pom.xml"))
            except (OSError, ValueError, ET.ParseError):
                errors.append(f"{rel}: unreadable, oversized, malformed, or unsupported XML")
    if not scanned:
        errors.append("no XML inputs")
    return {"version": VERSION, "scanned": scanned, "findings": findings, "errors": errors}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = evaluate(args.directory)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Scanned {result['scanned']} XML files; {len(result['findings'])} findings; {len(result['errors'])} errors.")
        for f in result["findings"]:
            print(f"{f['rule_id']}: {f['path']}")
        for error in result["errors"]:
            print(error, file=sys.stderr)
    return 2 if result["errors"] else 1 if result["findings"] else 0

if __name__ == "__main__":
    sys.exit(main())
