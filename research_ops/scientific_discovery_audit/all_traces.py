"""Check every registered internal raw request/response, including invalid runs."""

import collections
import gzip
import json
from pathlib import Path

from behavior import classify
from verify_evidence import HERE, HISTORY, dump, read, sha, table


def main():
    index = read(HISTORY / "research_ops/completion_v12/final_package/RELEASE_INDEX.json")
    eps = {
        r["episode_key"]: r for r in table(HERE.parent / "temporal_validity_audit/executions.csv")
    }
    counts, unknown, errors = collections.Counter(), [], []
    groups = collections.defaultdict(collections.Counter)
    from analyze import parse_native

    with gzip.open(HERE / "verification/all_request_links.jsonl.gz", "wt") as dest:
        for cohort in ["primary", "larger"]:
            inventory = read(
                HISTORY / index["evidence_root"] / f"{cohort}-trace-inventory/requests.json"
            )
            for inv in inventory:
                e = eps[cohort + ":" + inv["episode"]]
                ip = HISTORY / Path(inv["input"]).relative_to(index["original_workspace_root"])
                op = (
                    HISTORY / Path(inv["response"]).relative_to(index["original_workspace_root"])
                    if inv.get("response")
                    else None
                )
                assert sha(ip) == inv["input_sha256"]
                inp = read(ip)
                assert inp["episode"] == inv["episode"] and inp["id"] == inv["request_id"]
                labels = []
                if op:
                    assert sha(op) == inv["response_sha256"]
                    raw = read(op)
                    try:
                        message = json.loads(raw["raw"])["choices"][0]["message"]
                        labels = (
                            classify(parse_native(message))
                            if inv["role"] == "actor"
                            else ["reviewer_json"]
                        )
                    except (KeyError, ValueError, IndexError, TypeError) as exc:
                        errors.append(
                            dict(
                                episode=e["episode_key"], request=inv["request_id"], error=str(exc)
                            )
                        )
                else:
                    unknown.append(dict(episode=e["episode_key"], request=inv["request_id"]))
                key = "/".join([cohort, e["policy"], e["technical_validity"], inv["role"]])
                counts["requests"] += 1
                counts["received"] += op is not None
                counts[inv["role"] + "_requests"] += 1
                groups[key]["requests"] += 1
                groups[key]["received"] += op is not None
                groups[key].update(labels)
                dest.write(
                    json.dumps(
                        dict(
                            episode=e["episode_key"],
                            request=inv["request_id"],
                            cohort=cohort,
                            policy=e["policy"],
                            technical_validity=e["technical_validity"],
                            role=inv["role"],
                            input_path=str(ip.relative_to(HISTORY)),
                            input_sha256=inv["input_sha256"],
                            response_path=str(op.relative_to(HISTORY)) if op else None,
                            response_sha256=inv.get("response_sha256"),
                            observable_action_labels=labels,
                        ),
                        separators=(",", ":"),
                    )
                    + "\n"
                )
    report = dict(
        counts=dict(counts),
        groups={k: dict(v) for k, v in sorted(groups.items())},
        unknown_responses=unknown,
        parse_failures=errors,
        model_calls=0,
    )
    dump(HERE / "verification/all_traces_report.json", report)
    print(json.dumps({k: v for k, v in report.items() if k != "groups"}, indent=2))


if __name__ == "__main__":
    main()
