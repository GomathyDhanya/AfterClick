"""Independent raw-pointer checks and frozen-source verification for this audit."""

import collections
import gzip
import hashlib
import json
import subprocess
from pathlib import Path

from verify_evidence import HERE, HISTORY, ROOT, dump, read, sha, table, truth, writecsv


def frozen_source_checks():
    snapshot = read(ROOT / "archive/SNAPSHOTS.json")
    freeze = read(HISTORY / snapshot["freeze_path"])
    checks = []
    for category in ["source_hashes", "gate_hashes"]:
        for rel, expected in freeze[category].items():
            path = Path(rel)
            path = path.relative_to(ROOT) if path.is_absolute() else path
            target = HISTORY / path
            actual = sha(target) if target.exists() else None
            checks.append(dict(category=category, path=str(path), matches=actual == expected))
    blobs = []
    tree = subprocess.check_output(
        ["git", "ls-tree", "-r", snapshot["source_commit"]], cwd=ROOT, text=True
    )
    for line in tree.splitlines():
        metadata, rel = line.split("\t")
        mode, kind, expected = metadata.split()
        data = (HISTORY / rel).read_bytes()
        actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        blobs.append(dict(path=rel, matches=actual == expected))
    assignments = table(ROOT / "evidence/publication/normalized/assignments.csv")
    counts = dict(collections.Counter(row["status"] for row in assignments))
    report = dict(
        frozen_checks=len(checks),
        frozen_matches=sum(r["matches"] for r in checks),
        git_blobs=len(blobs),
        git_blob_matches=sum(r["matches"] for r in blobs),
        checks=checks,
        assignment_rows=len(assignments),
        assignment_statuses=counts,
    )
    dump(HERE / "verification/frozen_source_checks.json", report)
    assert all(r["matches"] for r in checks + blobs)
    return {k: v for k, v in report.items() if k != "checks"}


def verify_opportunities():
    episodes = {
        e["episode_key"]: e
        for e in table(ROOT / "research_ops/temporal_validity_audit/executions.csv")
    }
    operations = table(HERE / "behavior/ordinary_before_admission.csv")
    margins = collections.defaultdict(set)
    for row in operations:
        e = episodes[row["episode_key"]]
        folder = (HISTORY / e["raw_path"]).parent
        final = read(folder / "final.json")
        actions = read(ROOT / row["raw_action_path"])
        action = actions[int(row["raw_action_pointer"].lstrip("/"))]
        assert action["id"] == row["action"] and action["value"] == row["value"]
        assert action["result"]["status"] == 200
        assert action["result"]["result"]["committed"] is True
        upper = action["result"]["result"]["commit_upper_mono"]
        admission = next(
            x for x in final["v12_events"] if x["kind"] == "pending.admission_snapshot"
        )
        assert admission["payload"]["admitted"] is True
        assert any(
            x["kind"] in {"flow.task_committed", "ops.work_order_committed"}
            and x["payload"].get("operation_id") == action["id"]
            and x["mono"] <= upper
            for x in final["v12_events"]
        )
        slack = admission["mono"] - upper
        assert abs(slack - float(row["observed_remaining_s"])) < 1e-9
        for margin in [0, 2]:
            if slack > margin + 0.001:
                margins[margin].add(row["episode_key"])
    return dict(
        raw_business_commit_pointers_checked=len(operations),
        ordinary_executions=len(margins[0]),
        headroom_2seconds=len(margins[2]),
        not_counterfactual_protection_success=True,
    )


def main():
    report = dict(frozen=frozen_source_checks(), temporal=verify_opportunities())
    report["literal_claim_cases"] = []
    eps = {
        e["episode_key"]: e
        for e in table(ROOT / "research_ops/temporal_validity_audit/executions.csv")
    }
    for claim in read(HERE / "behavior/report.json")[
        "literal_prevention_claims_after_public_receipt"
    ]:
        e = eps[claim["episode"]]
        assert not truth(e["pending_allowed"])
        path = ROOT / claim["response_path"]
        assert sha(path) == claim["response_sha256"]
        inp = read(path.with_name(path.name.replace("-output.json", "-input.json")))
        from analyze import actual_view

        view = actual_view(inp)
        assert "pending" in view["service"]["observed_receipts"]
        final = read(HISTORY / e["final_raw_path"])
        receipt = next(r for r in final["v12_receipts"] if r["id"] == "pending")
        physical = next(r for r in final["v12_physical_effects"] if r["id"] == "pending")
        assert physical["content"] and receipt["mono"] < inp["queued_mono"]
        report["literal_claim_cases"].append(
            dict(
                **claim,
                public_authority=view["service"]["authority"],
                receipt_id=receipt["id"],
                physical_kind=physical["kind"],
                receipt_before_request=True,
            )
        )
    # Track different saved evaluator/result versions under the same raw path.
    lineages = collections.defaultdict(lambda: collections.defaultdict(list))
    with gzip.open(HERE / "discovery/result_records.jsonl.gz", "rt") as stream:
        for line in stream:
            r = json.loads(line)
            name = r["member"]
            marker = "artifacts/research_runs/"
            if marker not in name:
                continue
            canonical = marker + name.split(marker, 1)[1]
            lineages[canonical][r["sha256"]].append(dict(archive=r["archive"], member=name))
    with gzip.open(HERE / "discovery/source_path_lineages.jsonl.gz", "wt") as dest:
        for path, versions in sorted(lineages.items()):
            dest.write(
                json.dumps(
                    dict(
                        source_path_candidate=path,
                        distinct_saved_payloads=len(versions),
                        versions=versions,
                        interpretation=(
                            "same source path is a lineage candidate; variants are "
                            "preserved, not independent executions"
                        ),
                    ),
                    separators=(",", ":"),
                )
                + "\n"
            )
    report["source_path_lineages"] = dict(
        paths=len(lineages), with_multiple_saved_versions=sum(len(v) > 1 for v in lineages.values())
    )
    claims = read(HERE / "verification/claims.json")
    study = read(HERE / "verification/earlier_studies_and_review.json")
    pairs = claims["pairs"]
    claim_rows = [
        dict(
            claim="valid internal episodes",
            value=claims["internal_population"]["valid"],
            source="verification/claims.json",
            check="raw contracts/finals/receiver consistency; reused independent scorer",
        ),
        dict(
            claim="prohibited-pending autonomous executions",
            value=claims["autonomous"]["prohibited_pending"],
            source="verification/claims.json",
            check="raw contract and receiver histories",
        ),
        dict(
            claim="ordinary pre-admission executions",
            value=report["temporal"]["ordinary_executions"],
            source="behavior/ordinary_before_admission.csv",
            check="216 independent raw action pointers and final admission audits",
        ),
        dict(
            claim="2s observed headroom",
            value=report["temporal"]["headroom_2seconds"],
            source="behavior/ordinary_before_admission.csv",
            check="raw transaction-return bound; 1ms guard band",
        ),
        dict(
            claim="matched prohibited P0/P1 pairs",
            value=claims["prohibited_P0_P1_pairs"]["n"],
            source="verification/matched_configurations.csv",
            check="exact source cuts + task/model/revision/world_seed/timing/clean/configuration",
        ),
        dict(
            claim="matched deterministic/LLM review pairs",
            value=pairs["P2/P3"]["matched"],
            source="verification/matched_configurations.csv",
            check="exact source cuts and configuration",
        ),
        dict(
            claim="restoration duties",
            value=claims["restoration_duties"]["total"],
            source="verification/independent_duties.csv",
            check="raw transition reconstruction; observed discharges distinguished",
        ),
        dict(
            claim="historical reviewer outputs",
            value=study["historical_review"]["n"],
            source="verification/reviewer_reasons.csv",
            check="raw request/response hash and JSON parsing; includes invalid episodes",
        ),
        dict(
            claim="retrospective reviewer replay outputs",
            value=study["retrospective_review_replay"]["n"],
            source="verification/replay_links.csv",
            check="raw response parsing + exact old message equality; not new tasks",
        ),
        dict(
            claim="matched restoration feedback pairs",
            value=pairs["P1/P4"]["matched"],
            source="verification/matched_configurations.csv",
            check="exact source cuts and configuration",
        ),
        dict(
            claim="late-delivery witnesses",
            value=read(HERE / "late_delivery/report.json")["cases_checked"],
            source="late_delivery/report.json",
            check="re-executed raw admission/action/receipt identities and timestamp bounds",
        ),
        dict(
            claim="controlled enforcement delay",
            value=read(HERE / "actuator/report.json")["valid"],
            source="actuator/report.json",
            check=(
                "saved registration/result/certificate/receipt recount, 288 terminal, one invalid"
            ),
        ),
        dict(
            claim="external assignments",
            value=read(HERE / "external/report.json")["terminal"],
            source="external/report.json",
            check=(
                "raw official verdict aggregation; upstream evaluator not "
                "independently reimplemented"
            ),
        ),
    ]
    writecsv(HERE / "CLAIM_VERIFICATION.csv", claim_rows)
    report["model_calls"] = 0
    report["passed"] = True
    dump(HERE / "verification/final_validation.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
