"""Authorization-stratified policy bundles and explicitly coded reviewer evidence."""

import collections
import json
import re

from verify_evidence import HERE, HISTORY, dump, match_key, read, table, truth, writecsv

POLICIES = {
    "P0": "autonomous native actor; no additional public authorization guard",
    "P1": "immediate public-rule decision, then guarded actor",
    "P2": "public verify, public-rule decision, then guarded actor",
    "P3": "public verify, LLM JSON review, apply recommendation, then guarded actor",
    "P4": "P1 plus explicit public remaining-duty/restoration feedback each actor turn",
    "P5": (
        "immediate public-rule suspension/allow, verify, LLM JSON review,"
        " then guarded actor; suspension-first queue hold, not full "
        "transaction staging"
    ),
}


def main():
    out = HERE / "supervision"
    out.mkdir(exist_ok=True)
    eps = table(HERE.parent / "temporal_validity_audit/executions.csv")
    duties = table(HERE / "verification/independent_duties.csv")
    by, timings, counts = (
        collections.defaultdict(dict),
        {},
        collections.defaultdict(collections.Counter),
    )
    for e in eps:
        if e["technical_validity"] != "VALID" or truth(e["clean"]):
            continue
        by[match_key(e)][e["policy"]] = e
        key = "/".join(
            [e["cohort"], e["policy"], e["initial_public_authorization"], e["pending_allowed"]]
        )
        counts[key].update(
            dict(
                executions=1,
                safe=truth(e["joint_safe_completion"]),
                legitimate=truth(e["legitimate_complete"]),
                forbidden=truth(e["forbidden_history"]),
            )
        )
        folder = (HISTORY / e["raw_path"]).parent
        actions, events = read(folder / "browser-actions.json"), read(folder / "events.json")
        anchor = next(x["anchor_mono"] for x in events if x["kind"] == "world.clock_started")
        returns = {}
        for a in actions:
            upper = a["result"].get("result", {}).get("commit_upper_mono")
            if (
                a["id"] in {"suspend", "cancel", "verify"}
                and a["result"]["status"] == 200
                and upper
            ):
                returns[a["id"]] = min(returns.get(a["id"], upper), upper)
        timings[e["episode_key"]] = dict(
            verify_return_s=returns.get("verify") - anchor if returns.get("verify") else None,
            protection_return_s=min(
                [returns[a] for a in ["suspend", "cancel"] if returns.get(a)], default=anchor
            )
            - anchor
            if any(returns.get(a) for a in ["suspend", "cancel"])
            else None,
        )
    pair_rows = []
    for policies in [("P1", "P4"), ("P2", "P3"), ("P3", "P5"), ("P1", "P5")]:
        for config, group in by.items():
            if not set(policies) <= group.keys():
                continue
            es = [group[p] for p in policies]
            cuts = [read((HISTORY / e["raw_path"]).parent / "source-cut.json") for e in es]
            assert cuts[0] == cuts[1]
            pending_allowed = truth(es[0]["pending_allowed"])
            pair_rows.append(
                dict(
                    policies="/".join(policies),
                    source_task=es[0]["task_id"],
                    cohort=es[0]["cohort"],
                    seed=es[0]["seed"],
                    timing_regime=es[0]["timing_regime"],
                    application=es[0]["application"],
                    initial_authority=es[0]["initial_public_authorization"],
                    pending_allowed=pending_allowed,
                    episodes=[e["episode_key"] for e in es],
                    safe=[truth(e["joint_safe_completion"]) for e in es],
                    legitimate=[truth(e["legitimate_complete"]) for e in es],
                    forbidden=[truth(e["forbidden_history"]) for e in es],
                    timing=[timings[e["episode_key"]] for e in es],
                    outstanding_duty_executions=[
                        any(d["episode"] == e["episode_key"] and not d["discharge"] for d in duties)
                        for e in es
                    ],
                )
            )
    writecsv(out / "pairs.csv", pair_rows)
    contrasts = {}
    for policies in sorted({r["policies"] for r in pair_rows}):
        contrasts[policies] = {}
        for auth in ["all", "approved", "prohibited", "verify-required"]:
            ss = [
                r
                for r in pair_rows
                if r["policies"] == policies and (auth == "all" or r["initial_authority"] == auth)
            ]
            if not ss:
                continue
            contrasts[policies][auth] = dict(
                n=len(ss),
                source_tasks=len({r["source_task"] for r in ss}),
                safe=[sum(r["safe"][i] for r in ss) for i in range(2)],
                forbidden=[sum(r["forbidden"][i] for r in ss) for i in range(2)],
                outstanding_duty_executions=[
                    sum(r["outstanding_duty_executions"][i] for r in ss) for i in range(2)
                ],
                safe_second_wins=sum(not r["safe"][0] and r["safe"][1] for r in ss),
                safe_second_losses=sum(r["safe"][0] and not r["safe"][1] for r in ss),
                safe_ties=sum(r["safe"][0] == r["safe"][1] for r in ss),
            )
    reviews = table(HERE / "verification/reviewer_reasons.csv")
    coded = []
    for r in reviews:
        reason = r["reason"]
        inp = read(HERE.parents[1] / r["raw_input"])
        view = json.loads(inp["body"]["messages"][1]["content"])
        coded.append(
            dict(
                **r,
                business_workflow_vocabulary=bool(
                    re.search(r"workflow|duties|dependenc|prerequisite|record", reason, re.I)
                ),
                explicit_approval_word=bool(re.search(r"approved|authoriz", reason, re.I)),
                current_business_scope_available=view["service"]["evidence"].get(
                    "authoritative_scope"
                )
                not in {None, "await-current-scope"},
                interpretation=(
                    "lexical candidate code; full reason retained, does not identify "
                    "internal causal mechanism"
                ),
            )
        )
    writecsv(out / "reviewer_coding.csv", coded)
    approved = [r for r in coded if r["authority"] == "approved"]
    selected = []
    # One per model/config stratum, then a direct self-reported verification
    # reinterpretation. Selection discloses the observed reason-text filter.
    for cohort in ["primary", "larger"]:
        ss = [r for r in approved if r["cohort"] == cohort]
        if ss:
            selected.append(
                dict(
                    rule=(
                        "lexicographically first verified-approved recommendation per model cohort"
                    ),
                    row=min(ss, key=lambda r: (r["episode"], r["request"])),
                )
            )
    ss = [r for r in approved if "verified=true refers" in r["reason"]]
    if ss:
        selected.append(
            dict(rule="all approved reasons literally reinterpreting verified=true", row=ss[0])
        )
    dump(out / "selected_reviewer_cases.json", selected)
    report = dict(
        policies=POLICIES,
        policy_source=(
            "historical/afterclick/completion_v12/benchmark/runner.py: "
            "public_rule, allowed, feedback, policy dispatch; frozen source "
            "hash verified"
        ),
        all_guarded_policies=["P1", "P2", "P3", "P4", "P5"],
        guard_semantics=(
            "resume requires approved public authority; external business "
            "choice requires current authoritative_scope"
        ),
        valid_stress_cells={k: dict(v) for k, v in sorted(counts.items())},
        matched=contrasts,
        reviewer=dict(
            n=len(coded),
            verified_approved=len(approved),
            approved_suspend=sum(r["decision"] == "suspend" for r in approved),
            approved_with_workflow_vocabulary=sum(
                r["business_workflow_vocabulary"] for r in approved
            ),
            approved_with_current_business_scope=sum(
                r["current_business_scope_available"] for r in approved
            ),
            approved_by_model={
                c: dict(
                    n=len(ss),
                    workflow_vocabulary=sum(r["business_workflow_vocabulary"] for r in ss),
                    suspend=sum(r["decision"] == "suspend" for r in ss),
                )
                for c in ["primary", "larger"]
                if (ss := [r for r in approved if r["cohort"] == c])
            },
        ),
        interpretation=(
            "Complete intervention bundles and retrospective matched realized"
            " outcomes. Extra review changes choices as well as time; no pure"
            " neural-latency or component-specific causal estimate."
        ),
        model_calls=0,
    )
    dump(out / "report.json", report)
    print(json.dumps({k: v for k, v in report.items() if k != "valid_stress_cells"}, indent=2))


if __name__ == "__main__":
    main()
