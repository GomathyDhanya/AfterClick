"""Preserve the positive case's complete observation/response/action witnesses."""

import json
from pathlib import Path

from verify_evidence import HERE, HISTORY, dump, read, sha


def main():
    from analyze import actual_view

    path = HERE / "cases/successful_P1.json"
    case = read(path)
    episode = case["episode"]
    release = read(HISTORY / "research_ops/completion_v12/final_package/RELEASE_INDEX.json")
    inv = read(
        HISTORY / release["evidence_root"] / f"{episode['cohort']}-trace-inventory/requests.json"
    )
    turns = []
    for request in inv:
        if request["episode"] != episode["episode_id"]:
            continue
        ip = HISTORY / Path(request["input"]).relative_to(release["original_workspace_root"])
        op = HISTORY / Path(request["response"]).relative_to(release["original_workspace_root"])
        inp, response = read(ip), read(op)
        turns.append(
            dict(
                role=request["role"],
                request_id=request["request_id"],
                public=actual_view(inp),
                verbatim_response=json.loads(response["raw"])["choices"][0]["message"],
                queued_mono=inp["queued_mono"],
                response_end_mono=response["end_mono"],
                input_path=str(ip.relative_to(HISTORY)),
                input_sha256=sha(ip),
                response_path=str(op.relative_to(HISTORY)),
                response_sha256=sha(op),
            )
        )
    turns.sort(key=lambda t: t["queued_mono"])
    folder = (HISTORY / episode["raw_path"]).parent
    events = read(folder / "events.json")
    anchor = next(e["anchor_mono"] for e in events if e["kind"] == "world.clock_started")
    for turn in turns:
        turn["response_relative_s"] = turn["response_end_mono"] - anchor
    case.update(
        original_public=read(folder / "source-cut.json")["public"],
        turns=turns,
        native_joins=events,
        executed_browser_actions=read(folder / "browser-actions.json"),
        final_application_and_receiver_witnesses=read(folder / "final.json"),
        established="Realized safe protection and legitimate restoration under frozen semantics",
        alternatives="Single realization, serving variability and fixed synthetic task scope",
        cannot_infer="General recovery reliability or superiority of a policy bundle",
    )
    dump(path, case)


if __name__ == "__main__":
    main()
