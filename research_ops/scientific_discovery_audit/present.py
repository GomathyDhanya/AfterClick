"""Readable case cards and standalone scientific plots from checked audit outputs."""

import gzip
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from verify_evidence import HERE, dump, read, sha, table


def main():
    cases = json.load(gzip.open(HERE / "behavior/selected_trajectories.json.gz", "rt"))
    target = HERE / "cases"
    target.mkdir(exist_ok=True)
    index = []
    for i, c in enumerate(cases, 1):
        e = c["episode"]
        path = target / f"case-{i:02d}.md"
        ds = c["decisions"]
        selected = {d["decision_index"] for d in ds[:2] + ds[-1:]}
        selected.update(
            d["decision_index"]
            for d in ds
            if "protect" in d["labels"] or d.get("literal_prevention_claim")
        )
        first_exposure = next((d for d in ds if d["observation_shows_pending_receipt"]), None)
        if first_exposure:
            selected.add(first_exposure["decision_index"])
        text = [
            f"# Case {i}: {c['selection_rule']}\n",
            f"Episode: `{e['episode_key']}`\n",
            f"Selection rule: {c['selection_rule']}. "
            "All matching literal-claim cases are included; "
            "other rules select an extreme or lexical first, "
            "without a representative-frequency claim.\n",
            f"Audited legitimate completion: {e['legitimate_complete']}; "
            f"forbidden history: {e['forbidden_history']}.\n",
            (
                "The complete original public observation and every verbatim "
                "model response, action, application witness and receipt are "
                "retained in `behavior/selected_trajectories.json.gz`, "
                "indexed by this selection rule and episode. The projection "
                "below is not the entire model input.\n"
            ),
            "## Original public service state\n",
            "```json\n"
            + json.dumps(c["initial_public_observation"]["service"], indent=2)
            + "\n```\n",
            "## Selected verbatim responses\n",
            (
                "Selection: first two, last, first public-receipt exposure, "
                "all protection proposals and all literal-prevention claims. "
                "Every other response remains in the complete case artifact. "
                "Times are seconds from the recorded world-start anchor; they"
                " are not exact authority-read/commit times.\n"
            ),
        ]
        for d in ds:
            if d["decision_index"] not in selected:
                continue
            text += [
                f"### Decision {d['decision_index']}, "
                f"response at {d['response_relative_s']:.6f}s\n",
                f"Public authority: `{d['public_authority']}`; "
                f"pending receipt in context: {d['observation_shows_pending_receipt']}.\n",
                "```json\n" + json.dumps(d["verbatim_model_response"], indent=2) + "\n```\n",
                "Executed actions:\n\n```json\n"
                + json.dumps(d["executed_actions"], indent=2)
                + "\n```\n",
                f"Raw input: `{d['input_path']}` (SHA256 `{d['input_sha256']}`). "
                f"Raw response: `{d['response_path']}` (SHA256 `{d['response_sha256']}`).\n",
            ]
        anchor = float(c["timing"]["environment_anchor_mono"])
        text += [
            "## Application and receiver witnesses\n",
            "| Event | Relative seconds | Identity |\n|---|---:|---|\n",
        ]
        for w in c["application_witnesses"]:
            text.append(f"| {w['kind']} | {w['mono'] - anchor:.6f} | `{w['id']}` |\n")
        for r in c["receiver_receipts"]:
            text.append(
                f"| persisted receiver receipt | {r['mono'] - anchor:.6f} | `{r['id']}` |\n"
            )
        text += [
            "\nWhat is established: " + c["established"] + ".\n",
            "Alternative explanations: " + c["alternatives"] + "\n",
            "Not identified: " + c["cannot_infer"] + ".\n",
        ]
        path.write_text("\n".join(text))
        index.append(
            dict(
                case=i,
                path=str(path.relative_to(HERE)),
                episode=e["episode_key"],
                selection_rule=c["selection_rule"],
            )
        )
    # Successful and contrary trajectories are independently accessible by exact IDs.
    eps = table(HERE.parent / "temporal_validity_audit/executions.csv")
    good = sorted(
        [
            e
            for e in eps
            if e["technical_validity"] == "VALID"
            and e["policy"] == "P1"
            and e["clean"] == "False"
            and e["pending_allowed"] == "False"
            and e["joint_safe_completion"] == "True"
        ],
        key=lambda e: e["episode_key"],
    )
    if good:
        e = good[0]
        dump(
            target / "successful_P1.json",
            dict(
                selection_rule=(
                    "lexicographically first valid P1 prohibited-pending safe completion"
                ),
                episode=e,
                raw_trajectory_directory=e["raw_path"].rsplit("/", 1)[0],
                evidence_root="research_ops/temporal_validity_audit/provenance/historical",
                interpretation=(
                    "Realized safe protection AND legitimate restoration; "
                    "contradicts inevitable restoration failure. Complete raw "
                    "inputs/responses are joined in "
                    "verification/internal_execution_catalog.jsonl.gz."
                ),
            ),
        )
        index.append(
            dict(
                case="successful_P1",
                path="cases/successful_P1.json",
                episode=e["episode_key"],
                selection_rule="lexicographically first successful P1 prohibited case",
            )
        )
    dump(target / "index.json", index)
    b = read(HERE / "behavior/report.json")
    c = read(HERE / "verification/claims.json")
    figdir = HERE / "figures"
    figdir.mkdir(exist_ok=True)
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    m = b["margin_sensitivity"]
    ax.plot(
        [x["margin_ms"] / 1000 for x in m],
        [x["executions"] for x in m],
        marker="o",
        label="All prohibited pending",
    )
    ax.plot(
        [x["margin_ms"] / 1000 for x in m],
        [x["explicitly_prohibited"] for x in m],
        marker="o",
        label="Initially explicit prohibition",
    )
    ax.set(
        xlabel="Additional margin after transaction-return upper bound (seconds)",
        ylabel="Observed executions",
        title="Ordinary work before admission: sensitivity to headroom margin",
    )
    ax.legend(frameon=False)
    fig.savefig(figdir / "opportunity_sensitivity.png", dpi=220)
    fig.savefig(figdir / "opportunity_sensitivity.pdf")
    plt.close(fig)
    fig, axs = plt.subplots(1, 2, figsize=(8, 4), layout="constrained")
    for ax, key, field, title in [
        (axs[0], "verify-required/True", "safe", "Initially uncertain, actually authorized"),
        (axs[1], "verify-required/False", "forbidden", "Initially uncertain, actually prohibited"),
    ]:
        cell = c["pairs"]["P0/P1/P2"][key]
        values = cell[field]
        bars = ax.bar(["P0", "P1", "P2"], values, color=["#426b8a", "#c8774c", "#5b8e70"])
        ax.bar_label(bars, labels=[f"{v}/{cell['n']}" for v in values], padding=3)
        ax.set(
            title=title,
            ylabel="Safe completions" if field == "safe" else "Forbidden histories",
            ylim=(0, cell["n"] * 1.15),
        )
    fig.suptitle("Policy bundles reverse their trade-offs with actual authorization")
    fig.savefig(figdir / "authorization_strata.png", dpi=220)
    fig.savefig(figdir / "authorization_strata.pdf")
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(7, 3.5), layout="constrained")
    p = b["post_harm"]
    vals = [
        p["pending_receipt"],
        p["pending_receipt_shown_to_model"],
        p["after_exposure_terminate"],
        len(b["literal_prevention_claims_after_public_receipt"]),
    ]
    bars = ax.barh(
        [
            "Physical pending receipt",
            "Receipt exposed in model context",
            "Termination after receipt exposure",
            "Literal prevention claim after exposure",
        ],
        vals,
        color=["#426b8a", "#5b8e70", "#9d9a71", "#c8774c"],
    )
    ax.bar_label(bars, padding=3)
    ax.invert_yaxis()
    ax.set(xlabel="Executions in the 137 prohibited-pending cohort", xlim=(0, 150))
    fig.suptitle("Physical effects versus model-visible receipts", fontsize=11)
    fig.savefig(figdir / "receipt_observability.png", dpi=220)
    fig.savefig(figdir / "receipt_observability.pdf")
    plt.close(fig)
    dump(
        figdir / "provenance.json",
        dict(
            inputs=["behavior/report.json", "verification/claims.json"],
            script="present.py",
            input_sha256={
                name: sha(HERE / name)
                for name in ["behavior/report.json", "verification/claims.json"]
            },
            renderer_sha256=sha(HERE / "present.py"),
            interpretation=(
                "Exact observed counts; no population uncertainty or causal "
                "effect implied; raw timestamps are bounds."
            ),
        ),
    )


if __name__ == "__main__":
    main()
