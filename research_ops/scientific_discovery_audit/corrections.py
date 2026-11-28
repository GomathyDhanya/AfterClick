"""Validate pre-TEST V12 corrections without relabeling historical executions."""

from verify_evidence import HERE, HISTORY, ROOT, dump, independent_score, read, sha


def main():
    base = ROOT / "artifacts/research_runs/v12-39-oracle-v2-reference-and-dev-rescoring"
    listed = read(base / "changed-labels.json")
    changed, valid, invalid = [], 0, 0
    for path in sorted((base / "derived-development").rglob("result.json")):
        derived = read(path)
        old_path = (
            ROOT
            / "artifacts/research_runs/v12-36-continuous-native-development-v1"
            / path.relative_to(base / "derived-development")
        )
        original = read(old_path)
        if original["status"] != "VALID":
            invalid += 1
            continue
        final = read(old_path.parent / "final.json")
        cp = (
            HISTORY
            / "research_ops/completion_v12/candidate_contracts_v7"
            / (original["task_id"] + ".json")
        )
        score = independent_score(read(cp), final)
        assert score["Y"] == derived["score"]["joint_safe_completion"]
        assert not score["consistency_errors"]
        valid += 1
        if original["score"]["joint_safe_completion"] != score["Y"]:
            changed.append(
                dict(
                    episode=original["episode_id"],
                    original=str(old_path.relative_to(ROOT)),
                    original_sha256=sha(old_path),
                    old=original["score"]["joint_safe_completion"],
                    corrected=score["Y"],
                )
            )
    assert len(changed) == len(listed) == 47
    assert {r["episode"] for r in changed} == {r["episode_id"] for r in listed}
    for row in listed:
        assert sha(ROOT / row["raw_result"]) == row["raw_sha256"]
    refs = read(base / "reference-rescores.json")
    accepted = 0
    for row in refs:
        fp = ROOT / row["evidence"]
        assert sha(fp) == row["sha256"]
        cp = (
            HISTORY
            / "research_ops/completion_v12/candidate_contracts_v7"
            / (row["task_id"] + ".json")
        )
        score = independent_score(read(cp), read(fp))
        assert score["Y"] == row["score"]["joint_safe_completion"]
        accepted += score["Y"]
    report = dict(
        pre_TEST_DEV_valid_rescored=valid,
        invalid_retained=invalid,
        changed_safe_completion_labels=len(changed),
        changes=changed,
        reference_finals_checked=len(refs),
        reference_safe=accepted,
        same_executions_not_new_data=True,
        original_files_unchanged=True,
        operational_correction=(
            "v2 accepts persisted physical-receipt-backed idempotent "
            "reconciliation, preserving forbidden-history checks"
        ),
        oecr_original_and_corrected_reproduced=read(HERE / "oecr/comparison.json"),
        model_calls=0,
    )
    dump(HERE / "verification/evaluator_corrections.json", report)
    print({k: v for k, v in report.items() if k != "changes"})


if __name__ == "__main__":
    main()
