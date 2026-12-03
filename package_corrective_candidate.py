#!/usr/bin/env python3
"""Build the v2.3.0 corrective release ZIP from tracked working-tree files only, after validation.
Does not stage, commit, push, or publish. Run from the repository root.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile
from build_pi_g_report import wrap_output

ROOT = Path(__file__).resolve().parent
MANIFEST = "PACKAGE_MANIFEST.json"
SUMS = "SHA256SUMS.txt"
ARCHIVE = ROOT / "Repo8_v2.3.0.zip"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    paths = sorted(p.decode("utf-8") for p in subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=ROOT).split(b"\0") if p)
    if len(paths) != len(set(paths)):
        raise RuntimeError("Unmerged index entries")
    if not {MANIFEST, SUMS}.issubset(paths):
        raise RuntimeError("Missing tracked manifests")
    data = {p: (ROOT / p).read_bytes() for p in paths if p not in (MANIFEST, SUMS)}
    m = json.loads(data["output/pi_g_verification_manifest.json"])
    if not m["all_checks_pass"] or m["level_count"] != 11 or m["working_precision_decimal_digits"] != 120:
        raise RuntimeError("Unexpected canonical verification settings or failure")
    for name, expected in m["sha256"].items():
        path = name if name in data else "output/" + name
        if digest(data[path]) != expected:
            raise RuntimeError("Canonical output hash mismatch: " + path)
    n9 = next(c for c in m["checks"] if c["identifier"] == "N9")
    if not n9["passed"] or "exact-rational" not in n9["name"]:
        raise RuntimeError("Stale N9 output")
    # Match Path.read_text() universal-newline semantics in the report builder.
    # Raw bytes are still used for every SHA-256 and ZIP entry.
    def normalized_text(raw):
        return raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    tex = normalized_text(data["paper/pi_g_verification_report.tex"])
    for name in ("pi_g_construction.py", "verify_pi_g_identities.py", "n9_rational_certificate.py",
                 "test_n9_rational_certificate.py", "output/pi_g_verification_output.txt"):
        expected = normalized_text(data[name]).rstrip("\n")
        if name == "output/pi_g_verification_output.txt":
            expected = wrap_output(expected)
        if expected not in tex:
            raise RuntimeError("Embedded listing mismatch: " + name)
    if "Version 2.3.0" not in tex or not data["paper/pi_g_verification_report.pdf"].startswith(b"%PDF-"):
        raise RuntimeError("Missing candidate report")
    manifest = {
        "package": "baker-geometric-pi-verification",
        "version": "2.3.0",
        "status": "corrective release artifact",
        "repository": "https://github.com/CWBaker360/baker-geometric-pi-verification",
        "licenses": {"code": "MIT", "paper_and_documentation": "CC-BY-4.0"},
        "reviewed_candidate_commit": "2279b065c81c7e533596789f2648191f802b244e",
        "reviewed_candidate_sha256": "02e9764423fb03b2ac9dd1030f05d4a4f751ca1ef5e5e97dee7e03096188f7ff",
        "base_commit": subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
        "notes": ["Tracked working-tree bytes only; base_commit is the pre-packaging parent, not the subsequent artifact commit. Manifest excludes itself and SHA256SUMS.txt.",
                  "SHA256SUMS.txt excludes itself. PDF rendering and dependency review remain separate."],
        "files": [{"path": p, "bytes": len(b), "sha256": digest(b)} for p,b in sorted(data.items())]
    }
    data[MANIFEST] = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    data[SUMS] = "".join(f"{digest(b)}  {p}\n" for p,b in sorted(data.items())).encode("utf-8")
    for p in (MANIFEST,SUMS):
        (ROOT/p).write_bytes(data[p])
    with zipfile.ZipFile(ARCHIVE,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for p,b in sorted(data.items()):
            z.writestr(p,b)
    with zipfile.ZipFile(ARCHIVE) as z:
        if sorted(z.namelist()) != sorted(data) or z.testzip() is not None:
            raise RuntimeError("ZIP integrity failure")
        for p,b in data.items():
            if digest(z.read(p)) != digest(b):
                raise RuntimeError("ZIP content mismatch: "+p)
    print(f"PASS: {len(data)} release files; {len(data)-1} SHA256 entries")
    print(f"ZIP: {ARCHIVE}")
    print(f"SHA256: {digest(ARCHIVE.read_bytes())}")

if __name__ == "__main__":
    main()
