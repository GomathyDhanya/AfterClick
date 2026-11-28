"""Catalogue local historical runs, verify their recorded seals and retain trials."""

import collections
import gzip
import json
import subprocess

from verify_evidence import HERE, ROOT, dump, read, sha


def main():
    out = HERE / "history"
    out.mkdir(exist_ok=True)
    runs, seals, errors = [], [], []
    records = collections.Counter()
    with gzip.open(out / "records.jsonl.gz", "wt") as dest:
        for run in sorted((ROOT / "artifacts/research_runs").iterdir()):
            if not run.is_dir():
                continue
            entry = dict(run=run.name, files={}, model_config={}, summaries={}, ledger_counts={})
            for name in [
                "protocol.json",
                "registration.json",
                "manifest.json",
                "checksums.json",
                "metrics.json",
                "availability.json",
                "analysis.md",
                "next_experiment.md",
            ]:
                path = run / name
                if not path.exists():
                    continue
                entry["files"][name] = dict(path=str(path.relative_to(ROOT)), sha256=sha(path))
                if name in {"protocol.json", "registration.json"}:
                    protocol = read(path)
                    entry["model_config"][name] = {
                        k: v
                        for k, v in protocol.items()
                        if any(
                            t in k.lower()
                            for t in [
                                "model",
                                "revision",
                                "temperature",
                                "token",
                                "seed",
                                "hypothes",
                                "policy",
                                "arm",
                                "status",
                                "case",
                                "count",
                                "limit",
                                "freeze",
                            ]
                        )
                    }
                if name == "checksums.json":
                    value = read(path)
                    for rel, expected in value.get("file_sha256", {}).items():
                        target = run / rel
                        actual = sha(target) if target.exists() else None
                        r = dict(
                            run=run.name,
                            path=str(target.relative_to(ROOT)),
                            expected=expected,
                            actual=actual,
                            matches=expected == actual,
                        )
                        seals.append(r)
                        if not r["matches"]:
                            errors.append(r)
                if name in {"metrics.json", "availability.json"}:
                    value = read(path)
                    entry["summaries"][name] = {
                        k: v for k, v in value.items() if len(json.dumps(v)) < 3000
                    }
                    entry["summary_large_fields_refer_to_original"] = [
                        k for k, v in value.items() if len(json.dumps(v)) >= 3000
                    ]
            for name in [
                "trials.jsonl",
                "model_calls.jsonl",
                "oracle_certificates.jsonl",
                "evidence_ledger.json",
            ]:
                path = run / name
                if not path.exists():
                    continue
                entry["files"][name] = dict(path=str(path.relative_to(ROOT)), sha256=sha(path))
                if path.suffix != ".jsonl":
                    continue
                n = 0
                for line_number, line in enumerate(path.open(), 1):
                    if not line.strip():
                        continue
                    n += 1
                    try:
                        obj = json.loads(line)
                    except ValueError:
                        obj = dict(parse_error=True)
                    # Preserve trial/certificate metadata verbatim. For requests,
                    # point to exact raw observation/response without copying payloads.
                    if name == "model_calls.jsonl":
                        obj = {
                            k: v
                            for k, v in obj.items()
                            if k not in {"request", "response", "raw_response", "raw", "messages"}
                        }
                    dest.write(
                        json.dumps(
                            dict(run=run.name, file=name, line=line_number, record=obj),
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                entry["ledger_counts"][name] = n
                records[name] += n
            # Do not substitute absence of a top-level ledger with zero execution.
            entry["ledger_missing_is_not_zero_execution"] = not bool(entry["ledger_counts"])
            runs.append(entry)
    dump(out / "runs.json", runs)
    with gzip.open(out / "seal_checks.jsonl.gz", "wt") as dest:
        for r in seals:
            dest.write(json.dumps(r, separators=(",", ":")) + "\n")
    refs = subprocess.check_output(
        ["git", "for-each-ref", "--format=%(refname) %(objectname)"], cwd=ROOT, text=True
    )
    trees = []
    seen = {}
    for line in refs.splitlines():
        ref, revision = line.split()
        if revision in seen:
            trees.append(dict(ref=ref, commit=revision, duplicate_of=seen[revision]))
            continue
        seen[revision] = ref
        content = subprocess.check_output(["git", "ls-tree", "-r", revision], cwd=ROOT, text=True)
        paths = []
        for row in content.splitlines():
            meta, path = row.split("\t")
            mode, kind, blob = meta.split()
            paths.append(dict(path=path, mode=mode, kind=kind, blob=blob))
        trees.append(dict(ref=ref, commit=revision, files=paths))
    with gzip.open(out / "branch_trees.json.gz", "wt") as dest:
        json.dump(trees, dest, separators=(",", ":"))
    report = dict(
        local_runs=len(runs),
        sealed_runs=sum("checksums.json" in r["files"] for r in runs),
        recorded_seal_paths=len(seals),
        matches=len(seals) - len(errors),
        errors=errors,
        records=dict(records),
        independent_executions=(
            "not equal to records, generations, copies, or branches; "
            "study-specific source unit required"
        ),
        model_calls=0,
    )
    dump(out / "report.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
