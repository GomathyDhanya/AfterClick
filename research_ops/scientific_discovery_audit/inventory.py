"""Read-only evidence discovery; streaming archives, never extracts or calls providers."""

import collections
import gzip
import hashlib
import json
import os
import subprocess
import tarfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
HISTORY = ROOT / "research_ops/temporal_validity_audit/provenance/historical"


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n")


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True)


def classify(path):
    p = path.lower()
    if "/derived/" in p or "/analysis" in p or "reproduction" in p:
        return "analysis_or_replication_not_independent"
    if "qualification" in p or "diagnostic" in p or "offline" in p:
        return "development_or_engineering"
    if "confirmation" in p or "frozen-" in p:
        return "confirmation_candidate_check_protocol"
    return "unclassified_requires_study_protocol"


def main():
    out = HERE / "discovery"
    out.mkdir(parents=True, exist_ok=True)
    snapshot = json.loads((ROOT / "archive/SNAPSHOTS.json").read_text())
    expected = {x["local_path"]: x["sha256"] for x in snapshot["assets"]}
    archives = []
    for base, dirs, names in os.walk(ROOT / "artifacts"):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".venv", ".git"}]
        for name in names:
            if name.endswith((".tar.gz", ".bundle", ".zip", ".tgz")):
                archives.append(Path(base) / name)
    # A project-level original ZIP is accessible but may contain duplicate trees.
    archives.extend(sorted(ROOT.parent.glob("684_final*.zip")))
    archive_rows, execution_rows, duplicates = [], [], collections.defaultdict(list)
    with gzip.open(out / "members.jsonl.gz", "wt") as dest:
        for path in sorted(set(archives)):
            label = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
            actual = sha(path)
            sidecar = path.with_name(path.name + ".sha256")
            asserted = expected.get(label)
            if asserted is None and sidecar.exists():
                first = sidecar.read_text().split()[0]
                if len(first) == 64:
                    asserted = first
            row = dict(
                path=label,
                bytes=path.stat().st_size,
                sha256=actual,
                expected_sha256=asserted,
                hash_matches=actual == asserted if asserted else None,
                verification="trusted_pointer_match"
                if asserted == actual
                else "mismatch"
                if asserted
                else "computed_only_no_independent_expected_hash",
            )
            archive_rows.append(row)
            dump(out / "archives.json", archive_rows)  # retain progress if interrupted
            print(json.dumps(row), flush=True)
            if asserted is not None and actual != asserted:
                row["scan_status"] = "NOT_SCANNED_HASH_MISMATCH"
                continue
            duplicates[actual].append(label)
            if path.suffix == ".bundle":
                verify = subprocess.run(
                    ["git", "bundle", "verify", str(path)], cwd=ROOT, text=True, capture_output=True
                )
                row["bundle_exit_code"] = verify.returncode
                row["bundle_verification"] = verify.stdout + verify.stderr
                row["heads"] = git("bundle", "list-heads", str(path))
                continue
            members, size = 0, 0

            def record(name, length, data, digest=None):
                nonlocal members, size
                members += 1
                size += length
                rec = dict(archive=label, member=name, bytes=length, sha256=digest)
                dest.write(json.dumps(rec, separators=(",", ":")) + "\n")
                # A catalogue of result-bearing records; these are NOT automatically
                # independent executions. Includes failed/derived/unclassified records.
                if data is None or not name.endswith(".json"):
                    return
                if not any(s in name.lower() for s in ("result", "episode", "outcome", "summary")):
                    return
                try:
                    obj = json.loads(data)
                except (ValueError, UnicodeDecodeError):
                    return
                if not isinstance(obj, dict):
                    return
                fields = {
                    k: obj[k]
                    for k in (
                        "episode_id",
                        "task_id",
                        "source_id",
                        "case_id",
                        "world_seed",
                        "seed",
                        "policy",
                        "model",
                        "model_id",
                        "timing_regime",
                        "clean",
                        "status",
                        "valid",
                        "terminal",
                        "error",
                        "score",
                        "outcome",
                        "hypothesis",
                        "application",
                    )
                    if k in obj
                }
                execution_rows.append(
                    dict(
                        archive=label,
                        member=name,
                        sha256=digest,
                        role=classify(name),
                        metadata=fields,
                        metadata_keys=list(obj),
                    )
                )

            if path.name.endswith((".tar.gz", ".tgz")):
                with tarfile.open(path, "r|gz") as arc:
                    for m in arc:
                        if not m.isfile():
                            continue
                        stream = arc.extractfile(m)
                        # Hash every payload; retain small JSON only for catalog metadata.
                        retain = m.name.endswith(".json") and m.size <= 2_000_000
                        data = stream.read() if retain else None
                        digest = (
                            hashlib.sha256(data).hexdigest()
                            if retain
                            else hashlib.file_digest(stream, "sha256").hexdigest()
                        )
                        record(m.name, m.size, data, digest)
            elif path.suffix == ".zip":
                with zipfile.ZipFile(path) as arc:
                    for m in arc.infolist():
                        if m.is_dir():
                            continue
                        with arc.open(m) as stream:
                            retain = m.filename.endswith(".json") and m.file_size <= 2_000_000
                            data = stream.read() if retain else None
                            digest = (
                                hashlib.sha256(data).hexdigest()
                                if retain
                                else hashlib.file_digest(stream, "sha256").hexdigest()
                            )
                        record(m.filename, m.file_size, data, digest)
            row.update(
                members=members,
                uncompressed_bytes=size,
                scan_status="all_regular_payloads_hashed_no_extraction",
            )
    with gzip.open(out / "result_records.jsonl.gz", "wt") as dest:
        for row in execution_rows:
            dest.write(json.dumps(row, separators=(",", ":")) + "\n")
    dump(out / "archives.json", archive_rows)
    dump(out / "identical_archives.json", [v for v in duplicates.values() if len(v) > 1])
    refs = git("for-each-ref", "--format=%(refname) %(objectname) %(subject)")
    (out / "local_refs.txt").write_text(refs)
    (out / "remote_refs.txt").write_text(git("ls-remote", "--heads", "--tags", "origin"))
    (out / "history.txt").write_text(
        git("log", "--all", "--format=%H %ad %d %s", "--date=iso-strict")
    )
    dump(
        out / "summary.json",
        dict(
            archives=len(archive_rows),
            result_bearing_records=len(execution_rows),
            free_bytes=os.statvfs(ROOT).f_bavail * os.statvfs(ROOT).f_frsize,
            extraction=False,
            model_calls=0,
            inference="result records require provenance grouping; not independent sample sizes",
        ),
    )


if __name__ == "__main__":
    main()
