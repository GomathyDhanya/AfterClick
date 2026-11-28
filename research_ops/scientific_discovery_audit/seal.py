"""Check generated streams/credential patterns and hash the final audit artifacts."""

import gzip
import json
import platform
import re
import subprocess
import sys

from verify_evidence import HERE, ROOT, dump, sha


def main():
    patterns = [
        re.compile(rb"\bsk-[A-Za-z0-9_-]{24,}\b"),
        re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    ]
    bad, checked, lines = [], 0, 0
    files = [p for p in HERE.rglob("*") if p.is_file() and p.suffix != ".pyc"]
    for path in files:
        if path.suffix in {".png", ".pdf"}:
            continue
        checked += 1
        stream = gzip.open(path, "rb") if path.suffix == ".gz" else path.open("rb")
        with stream:
            for line in stream:
                lines += 1
                if any(pattern.search(line) for pattern in patterns):
                    bad.append(str(path.relative_to(HERE)))
                    break
    unchanged = (
        subprocess.run(["git", "diff", "--quiet", "561891d9", "--", "paper"], cwd=ROOT).returncode
        == 0
    )
    assert not bad and unchanged
    dump(
        HERE / "final_checks.json",
        dict(
            files_checked=checked,
            lines_scanned=lines,
            secret_pattern_files=bad,
            gzip_streams_complete=True,
            manuscript_unchanged=unchanged,
            python=sys.version,
            platform=platform.platform(),
            model_calls=0,
        ),
    )
    manifest = {
        str(p.relative_to(HERE)): dict(sha256=sha(p), bytes=p.stat().st_size)
        for p in sorted(HERE.rglob("*"))
        if p.is_file() and p.suffix != ".pyc" and p.name != "ARTIFACT_MANIFEST.json"
    }
    dump(HERE / "ARTIFACT_MANIFEST.json", dict(files=manifest, self_excluded=True))
    print(json.dumps(dict(artifact_files=len(manifest), checked_text_files=checked, passed=True)))


if __name__ == "__main__":
    main()
