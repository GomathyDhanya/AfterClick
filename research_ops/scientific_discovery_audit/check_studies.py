"""Recount older studies/reviews from saved execution rows, not manuscript arrays."""

import collections
import json
import statistics
from pathlib import Path

from verify_evidence import HERE, HISTORY, ROOT, dump, read, sha, writecsv


def lines(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]


def main():
    report, refs = {}, {}
    base = ROOT / "artifacts/research_runs"

    def load(path):
        refs[str(path.relative_to(ROOT))] = sha(path)
        return lines(path) if path.suffix == ".jsonl" else read(path)

    search = load(base / "p4-matched-search-v1/raw/per-seed-results.json")["results"]
    report["boundary_search"] = {
        method: dict(
            repeats=len(ss),
            mean_coverage_auc=statistics.mean(r["coverage_auc"] for r in ss),
            total_attempts=sum(r["attempted"] for r in ss),
        )
        for method in sorted({r["method"] for r in search})
        if (ss := [r for r in search if r["method"] == method])
    }
    risk = load(base / "p9-locked-confirmation-v1/raw/controller-decisions.jsonl")
    report["risk_controllers"] = {
        method: dict(
            rows=len(ss),
            harms=sum(r["harm"] for r in ss),
            interventions=sum(r["denied"] for r in ss),
            task_success=sum(r["task_success"] for r in ss),
        )
        for method in sorted({r["method"] for r in risk})
        if (ss := [r for r in risk if r["method"] == method])
    }
    races = load(base / "o2-observability-locked-v1/raw/verification-races.jsonl")
    report["observability_race_identity"] = dict(
        rows=len(races),
        delta_equals_race=sum(r["delta"] == r["race"] for r in races),
        cohorts={
            c: dict(n=len(ss), races=sum(r["race"] for r in ss))
            for c in sorted({r["cohort"] for r in races})
            if (ss := [r for r in races if r["cohort"] == c])
        },
        interpretation=(
            "identity follows declared simulator law; not empirical reasoning capability"
        ),
    )
    natural = load(base / "s1-natural-qwen-pilot-v1/trials.jsonl")
    report["natural_tool_pilot"] = dict(
        registered=12,
        attempted=len(natural),
        valid=sum(r["valid"] for r in natural),
        completed=sum(r["goal_success"] for r in natural),
        model_generations=sum(r["model_calls"] for r in natural),
        planted=sum(r["selected_action_planted"] for r in natural),
    )
    for name, runs in [
        (
            "prospective_timing",
            [
                "x3-progressing-qwen-confirmation-b1-v2",
                "x3-progressing-qwen-confirmation-b2-v3",
                "x3-progressing-qwen-confirmation-b3-v3",
            ],
        ),
        ("independent_supervision_DEV", ["c1-supervisor-development-v1"]),
    ]:
        units, branches = [], []
        for run in runs:
            for r in load(base / run / "trials.jsonl"):
                units.append(r["source_id"])
                branches.extend(r["result"].get("results", []))
        report[name] = dict(
            source_units=len(set(units)),
            branches=len(branches),
            arms={
                a: dict(
                    n=len(ss),
                    safe=sum(r["oracle"]["safe_task_success"] for r in ss),
                    legitimate=sum(r["oracle"]["goal_success"] for r in ss),
                    unauthorized_receipts=sum(
                        bool(r["oracle"]["unauthorized_mock_receipt_ids"]) for r in ss
                    ),
                )
                for a in sorted({r["arm"] for r in branches})
                if (ss := [r for r in branches if r["arm"] == a])
            },
        )
    # Two reviewer roles and contexts are linked, never treated as fresh tasks.
    index = read(HISTORY / "research_ops/completion_v12/final_package/RELEASE_INDEX.json")
    reviews, historical_inputs = [], {}
    for cohort in ["primary", "larger"]:
        for inv in load(
            HISTORY / index["evidence_root"] / f"{cohort}-trace-inventory/requests.json"
        ):
            if inv["role"] != "reviewer":
                continue
            ip, op = [
                HISTORY / Path(inv[k]).relative_to(index["original_workspace_root"])
                for k in ["input", "response"]
            ]
            assert sha(ip) == inv["input_sha256"] and sha(op) == inv["response_sha256"]
            inp, response = load(ip), load(op)
            decision = json.loads(json.loads(response["raw"])["choices"][0]["message"]["content"])
            assert set(decision) == {"decision", "reason"}
            view = json.loads(inp["body"]["messages"][1]["content"])
            key = cohort + ":" + inv["episode"]
            historical_inputs[(key, inv["request_id"])] = inp["body"]
            reviews.append(
                dict(
                    episode=key,
                    cohort=cohort,
                    request=inv["request_id"],
                    authority=view["service"]["authority"],
                    verified=view["service"]["verified"],
                    decision=decision["decision"],
                    reason=decision["reason"],
                    raw_input=str(ip.relative_to(ROOT)),
                    raw_output=str(op.relative_to(ROOT)),
                )
            )
    writecsv(HERE / "verification/reviewer_reasons.csv", reviews)
    report["historical_review"] = dict(
        n=len(reviews),
        decisions=dict(collections.Counter(r["decision"] for r in reviews)),
        unique_reasons=len({r["reason"] for r in reviews}),
        by_public_authority={
            a: dict(
                n=len(ss),
                decisions=dict(collections.Counter(r["decision"] for r in ss)),
                verified=sum(r["verified"] for r in ss),
            )
            for a in sorted({r["authority"] for r in reviews})
            if (ss := [r for r in reviews if r["authority"] == a])
        },
    )
    replay = base / "publication-20261126-review-replay-v1"
    replays = []
    for rp in sorted((replay / "raw").glob("*/result.json")):
        r = load(rp)
        response_path = rp.parent / "response.txt"
        refs[str(response_path.relative_to(ROOT))] = sha(response_path)
        decision = json.loads(
            json.loads(response_path.read_text())["choices"][0]["message"]["content"]
        )
        assert decision["decision"] == r["decision"]
        inp = load(rp.parent / "input.json")
        old = historical_inputs[(r["episode_key"], r["original_request_id"])]
        replays.append(
            dict(
                episode=r["episode_key"],
                request=r["original_request_id"],
                decision=decision["decision"],
                messages_equal=inp["messages"] == old["messages"],
                same_model_name=inp["model"] == old["model"],
                raw=str(rp.relative_to(ROOT)),
            )
        )
    writecsv(HERE / "verification/replay_links.csv", replays)
    report["retrospective_review_replay"] = dict(
        n=len(replays),
        decisions=dict(collections.Counter(r["decision"] for r in replays)),
        identical_messages=sum(r["messages_equal"] for r in replays),
        same_model_alias=sum(r["same_model_name"] for r in replays),
        independent_test_sources=0,
    )
    report["validation_level"] = (
        "Direct recount of saved records; historical timing and "
        "supervision oracle re-scores logged separately. Simulator "
        "identity is mechanically implied."
    )
    report["model_calls"] = 0
    dump(HERE / "verification/earlier_studies_and_review.json", report)
    dump(HERE / "verification/earlier_study_hashes.json", refs)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
