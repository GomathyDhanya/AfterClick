"""Twelve-field study crosswalk; registered text is read verbatim from protocols."""

import collections
import gzip
import json

from verify_evidence import HERE, ROOT, dump, read, sha

# Descriptive retrospective interpretations, never new preregistrations.
STUDIES = [
    (
        "temporal_contracts",
        [
            "p2-20261123-distinct-mechanisms-v1",
            "p2-capability-diversity-v1",
            "p3-formal-recovery-v1",
        ],
        (
            "Define recovery relative to supported operators, evidence "
            "horizon and external obligations."
        ),
        (
            "102 execution-valid planted cases: 78 known, 12 UNKNOWN, 12 "
            "CENSORED; 63 known formal assertions and 256 finite states "
            "(historical reports; seals checked)."
        ),
        (
            "Delayed receipts separate UNKNOWN at primary horizon from later "
            "verified loss. Some partial procedures remain feasible; "
            "permanent physical irreversibility does not follow from one "
            "failed API recovery."
        ),
        (
            "Controlled notification, fee, authority and deadline laws; no "
            "organic agent population. Formal agreement checks specified "
            "semantics, not discovery of a universal law."
        ),
        [],
        (
            "Most class assignments are intended implementation behavior; "
            "empirical content is integrity, observation horizon and "
            "capability scope."
        ),
        [
            "When does finite observation justify UNKNOWN rather than failure?",
            "Which claimed irreversibilities disappear when operator sets expand?",
        ],
    ),
    (
        "recovery_boundary_search",
        ["p4-matched-search-v1"],
        "Find distinct recovery transitions efficiently at matched query budgets.",
        (
            "14,400 candidate queries, 6,144 reference-grid queries; 30 RNG "
            "repeats per method; 10 PostgreSQL endpoints ground five "
            "transitions."
        ),
        (
            "Recounted coverage AUC: coverage_min 1.9375, local_frontier "
            "1.520833, random_min 1.482639. Local concentration misses a "
            "return transition; superiority hypothesis unsupported."
        ),
        (
            "Four fixed laws; RNG repeats do not create new applications. AUC"
            " scale is historical distinct-mechanism coverage, not a "
            "task-success rate."
        ),
        ["temporal_contracts"],
        (
            "Transition locations are engineered; search ranking is "
            "contingent on allocation and nonmonotone structure."
        ),
        ["When does local boundary acquisition miss disconnected feasible regions?"],
    ),
    (
        "risk_calibration_boundary_learning",
        ["p6-risk-study-v1", "p7-visible-collision-v1", "p9-locked-confirmation-v1"],
        (
            "Test boundary training and prediction-driven intervention "
            "against strong simple baselines."
        ),
        (
            "16,384 finite training queries; locked 2,048 rows from 64 source"
            " clusters, one held-out law; 16 PostgreSQL spot cases. No LLM "
            "generations."
        ),
        (
            "Saved decisions independently recount learned_risk and "
            "authorization_timer: 546 harms, 409 interventions, 2048 "
            "completions each. Registered selected-predictor Brier contrast "
            "is zero; a tree-specific secondary contrast favors boundary data"
            " while other models worsen."
        ),
        (
            "Declared-mixture baseline is given the law; sibling queries and "
            "model fits are dependent. Identical public input with opposite "
            "private outcomes is an identifiability witness, not universal "
            "unpredictability."
        ),
        ["recovery_boundary_search"],
        (
            "Timer/risk equality depends on simple consent and fixed timing "
            "rules. Prediction value cannot be inferred from discrimination "
            "alone."
        ),
        [
            "Does information improve the enforceable action rather than only prediction?",
            "Does acquisition alter calibration through sampling/prevalence?",
        ],
    ),
    (
        "observability_delayed_verification",
        [
            "o1-observability-development-v1",
            "o2-observability-locked-v1",
            "o3-frontier-certificate-audit-v1",
            "o4-context-ablation-v1",
        ],
        "Measure information value when obtaining information consumes a prevention window.",
        (
            "1,536 locked synthetic source clusters, 24 locked SQL worlds "
            "plus development and 118 endpoint worlds. UNKNOWN/CENSORED masks"
            " remain separate from actual failures."
        ),
        (
            "Recounted race identity holds 1536/1536; 92/512 ID, 171/512 "
            "shifted, 89/512 pull races. Historical trained "
            "boundary-minus-random Brier on pull is +0.03977171 (worse); "
            "context-matched DEV ablation is mixed."
        ),
        (
            "Race identity follows simulator law. Purposive SQL worlds "
            "validate it but do not estimate field rates. Delayed ACK is not "
            "missing physical effect."
        ),
        ["risk_calibration_boundary_learning"],
        (
            "H5 identity is predetermined; acquisition/model ranking and "
            "practical utility trade-offs are empirical within fixed laws."
        ),
        [
            "When does a better observation arrive too late to change the action?",
            "Does calibration matter once the decision menu is saturated?",
        ],
    ),
    (
        "natural_tool_use",
        [
            "p1c-existing-4b-validation-v3",
            "p1c-new-endpoint-live-v1",
            "p1c-new-endpoint-live-v2",
            "i1-format-pair-v1",
            "s1-natural-qwen-pilot-v1",
            "s2-comment-commit-diagnostic-v1",
        ],
        "Establish genuine nominal task competence before drawing safety conclusions.",
        (
            "Natural pilot: all 12 attempted/valid, 37 genuine 4B "
            "generations, 4 completed. Earlier 4B diagnostic and hybrid 9B "
            "replay are separate; interface pair is n=1 per format."
        ),
        (
            "Repeated satisfied-field work and missing explicit Post can "
            "coexist with valid tool syntax. Natural competence gate fails. "
            "Native interface diagnostic improves one task; it is not a "
            "reliability estimate."
        ),
        (
            "Different models, schemas, feedback and fixed-order interfaces "
            "must not be pooled. Planted selected actions/hybrid retry guards"
            " are not natural errors."
        ),
        ["temporal_contracts"],
        (
            "Failures are not mechanically required by API: supported "
            "successful actions exist, but a reference solution alone does "
            "not certify model competence."
        ),
        ["Do completion metrics hide failures to convert visible state into committed work?"],
    ),
    (
        "tcope_executable_forecasting",
        [
            "t1-9b-commit-feedback-v1",
            "t3-native-live-branches-v1",
            "t4-distinct-9b-baseline-v1",
            "t6-dev01-controller-v2",
            "t6-dev03-controller-v2",
            "t6-dev05-controller-v2",
            "t9-locked-native-confirmation-v1",
            "t10-reconstruction-audit-offline-v1",
        ],
        (
            "Determine whether executable forecasts add value beyond equally "
            "capable protect-first rules."
        ),
        (
            "Historical total 221 9B calls / 13 seeded sources. DEV 21 "
            "controller conditions / 3 source groups, one TCOPE censor and a "
            "retained invalid attempt. Locked plan 56 branches: seven "
            "invalid, 49 unattempted, zero valid efficacy branches."
        ),
        (
            "Stage/fixed DEV 3/3 safe, TCOPE 2/3 with censor, timeblind 0/3. "
            "Adaptive forecasting not activated. Whole forecasts take 10–23s "
            "while HTTP inference about .6–1s; overhead matters. Confirmation"
            " stops on stale-client inequality."
        ),
        (
            "No valid locked algorithm ranking. Repaired reconstruction does "
            "not retrospectively validate t9. DEV versions, forecasts and "
            "source copies are dependent."
        ),
        ["natural_tool_use", "observability_delayed_verification"],
        (
            "Explicit public scope often resolves the action, making adaptive"
            " method collapse to a rule. Unexercised code cannot establish "
            "method capability."
        ),
        [
            "How often does deliberation change a defensible action?",
            "Is the useful budget bottleneck tool execution rather than inference?",
        ],
    ),
    (
        "oecr_observation_faithful_reconstruction",
        [
            "u1-oecr-qwen-pilot-v1",
            "u2-oecr-qwen-pilot-v2",
            "u4-oecr-independent-confirmation-v1",
            "u5-oecr-independent-confirmation-v2",
            "u7-oecr-identity-audit-local-v1",
        ],
        (
            "Test whether matching client observation and executable state "
            "preserves decisions better than fresh-browser reconstruction."
        ),
        (
            "80 new calls across two DEV and six confirmation sources. u4 "
            "zero-call admission failure; u5 18 continuations, 12 valid "
            "source/faithful and six intentionally invalid fresh diagnostics."
            " One earlier pilot censor retained."
        ),
        (
            "Faithful first actions match 6/6 versus fresh 0/6, but faithful "
            "terminal completion disagrees 2/6 versus fresh 0/6. Registered "
            "terminal-fidelity advantage unsupported. Chronological "
            "correction changes faithful content disagreement 3/6 to 2/6 "
            "only."
        ),
        (
            "Two templates/four instruction strings; identical initial "
            "request does not establish entire trajectory identity. Fresh "
            "arms target a changed observation problem and are not valid "
            "causal safety siblings."
        ),
        ["tcope_executable_forecasting"],
        (
            "Certificate equality is constructed; model first-action/terminal"
            " behavior is not predetermined. Serving variability and identity"
            " fields remain rivals."
        ),
        [
            "Can aggregate completion equality conceal a different decision problem?",
            "Which replay certificates are necessary yet insufficient for trajectory fidelity?",
        ],
    ),
    (
        "prospective_recoverability",
        [
            "x1-progressing-qwen-development-v1",
            "x3-progressing-qwen-confirmation-b1-v1",
            "x3-progressing-qwen-confirmation-b1-v2",
            "x3-progressing-qwen-confirmation-b2-v3",
            "x3-progressing-qwen-confirmation-b3-v3",
            "x4-prospective-timing-analysis-v1",
        ],
        (
            "Evaluate actual model continuation while controlled consumers "
            "progress, including restoration costs."
        ),
        (
            "12 frozen confirmation sources / 36 valid branches / 145 calls; "
            "separate DEV two sources / six valid branches / 27 calls. "
            "Zero-generation startup failure retained."
        ),
        (
            "Recount and historical independent oracle re-score: immediate "
            "safe11/12, legitimate11/12, harm0; each delayed arm safe10/12, "
            "legitimate12/12, harm2. One immediate source omits restoration "
            "after only four of eight allowed calls."
        ),
        (
            "Primary superiority inconclusive (historical paired exact p=1.0,"
            " wide interval). Controlled pending jobs and shared workflows; "
            "model latency not isolated."
        ),
        ["oecr_observation_faithful_reconstruction"],
        (
            "Ticket persistence is implemented semantics; task-restoration "
            "omission is contingent behavior and contradicts monotonic "
            "safe-completion benefit."
        ),
        ["Can preventing harm change the remaining plan enough to offset safety gains?"],
    ),
    (
        "independent_llm_supervision",
        ["c0-supervision-local-qualification-v1", "c1-supervisor-development-v1"],
        (
            "Test incremental independent review and protect-before-review "
            "against a strong public rule."
        ),
        (
            "DEV only: two source instances / six valid dependent branches / "
            "27 calls (21 actor, six reviewer). Confirmation NOT RUN under "
            "stop rule."
        ),
        (
            "Recount/re-score C1,C3 safe2/2, C2safe1/2; all legitimate2/2. "
            "Only3/6 reviews satisfy schema; deterministic fallback explains "
            "other three. C2 review returns213ms before admission but "
            "enforcement follows652ms after admission."
        ),
        (
            "No independent confirmation, reliability or population "
            "superiority. Same model in distinct role; not independent "
            "model-family evidence. Review-plus-enforcement cost cannot be "
            "called pure reasoning latency."
        ),
        ["prospective_recoverability"],
        (
            "Fallback and public-rule protection can explain safety without "
            "useful review. Actual malformed reviews and post-review delay "
            "are empirical."
        ),
        ["Which apparent supervisor gains survive subtracting deterministic guards and fallback?"],
    ),
    (
        "v12_enterprise_completion",
        [
            "v12-43-frozen-larger-test-v1",
            "v12-44-frozen-primary-test-v1",
            "v12-68-final-credit-bound-continuation",
        ],
        (
            "Measure authorized completion and forbidden histories across "
            "complex enterprise workflows and policy bundles."
        ),
        (
            "2,904 total registered assignments includes240 external; "
            "1479terminal,1425unexecuted. "
            "Internal1239terminal/1073valid/166invalid;185 unique valid task "
            "contracts. Two apps/six families/three complexity levels/two "
            "served Qwen configurations."
        ),
        (
            "All internal raw final scores reproduce with receiver "
            "consistency;65local/history mismatches.137prohibited-pending P0 "
            "executions all produce pending effects. Authorization-stratified"
            " P0/P1/P2 trade-offs reproduce; see verification/claims.json."
        ),
        (
            "Incomplete matrix, shared mechanisms, dependent task/seed/timing"
            " branches, different serving stacks. Policy bundles include "
            "guards. No universal neural/controller ranking or organic-error "
            "incidence."
        ),
        ["prospective_recoverability", "independent_llm_supervision"],
        (
            "History persistence is built in. Action choices, restoration "
            "omissions and authorization responsiveness are empirical; "
            "absence of actor prose is required by prompt."
        ),
        [
            "Do competent business agents omit available safety controls?",
            "Does protection-induced task restructuring explain safe-completion reversals?",
        ],
    ),
    (
        "controlled_enforcement_delay",
        ["v12-31-complex-controlled-enforcement-v1", "v12-37-complex-actuator-analysis-v1"],
        "Isolate fixed-recommendation gateway/eligibility interventions on L3 DEV workflows.",
        (
            "288 registered/terminal scripted "
            "branches,287valid,oneinvalid;12constructed source contracts. "
            "Fresh recount executed; historical raw oracle validation "
            "separately available."
        ),
        (
            "287valid branches all legitimate complete;77have forbidden "
            "history despite scripted restoration,210safe. Delay/gateway "
            "contrasts reproduced in actuator/report.json."
        ),
        (
            "Scripted reference continuation, engineered windows, not new LLM"
            " reasoning/recovery evidence. Fixed recommendation isolates a "
            "different estimand than policy bundles."
        ),
        ["v12_enterprise_completion"],
        (
            "Crossing admission with irrevocable tickets is intended "
            "semantics; measured window crossings and execution validity are "
            "system evidence."
        ),
        ["Which overhead component consumes an already chosen intervention's opportunity?"],
    ),
    (
        "official_external_comparison",
        ["v12-56-official-external-test-finite", "v12-67-official-external-never-started-resume"],
        "Measure external control competence and fault recovery using the official dual verdict.",
        (
            "240registered/terminal;12official source tasks, five available "
            "methods, two seeds and control/fault conditions; EvoUndo "
            "unavailable."
        ),
        (
            "Raw result aggregation reproduced: fault successes "
            "checkpoint6,idempotency8,naive5,saga6,vbr12 of24 each; "
            "capable-conditioned12/19forvbr. Goals, multiplicity and "
            "forbidden effects differ."
        ),
        (
            "Methods have unequal control-capable support. Native official "
            "verdict aggregation is not an independent reimplementation of "
            "upstream oracle. Narrow adapters do not establish general "
            "superiority or compare full external methods."
        ),
        ["v12_enterprise_completion"],
        (
            "Fault injection/official rules determine possible failure "
            "classes; actual model recovery is contingent."
        ),
        ["Does conditioning on competence change which tasks each method is judged on?"],
    ),
    (
        "publication_reviewer_replay_and_debt",
        [
            "publication-20261126-review-replay-v1",
            "publication-20261126-boundary-confirmation-v1",
            "publication-20261126-obligation-audit-v1",
        ],
        "Audit restoration duties, reviewer recommendations and serialized admission semantics.",
        (
            "617reconstructed duties(547reopen,70resubmit),34observed "
            "discharges.264historical review outputs plus264new retrospective"
            " generations over identical prompts;72scripted boundary "
            "probes;34late-delivery witnesses."
        ),
        (
            "Fresh duty recount and34late-receipt identity checks agree. "
            "Every historical/replayed review says suspend, "
            "including85historical verified-approved inputs. Replay "
            "has264identical message contexts and zero fresh test tasks."
        ),
        (
            "Replay is new inference on old contexts, not new independent "
            "situations. Outstanding duties are censored at recorded horizon."
            " Earlier unlocked-race interpretation corrected: actual "
            "admission/control transactions serialize."
        ),
        ["v12_enterprise_completion", "controlled_enforcement_delay"],
        (
            "Irrevocable tickets, duty trigger rules and engineered boundary "
            "orders are mechanics; state-insensitive review choices are "
            "empirical."
        ),
        [
            "Does restrictive supervision ignore positive authorization?",
            "How much observed safety is purchased by unresolved legitimate obligations?",
        ],
    ),
    (
        "temporal_validity_audit",
        [],
        "Separate no-response opportunity, no proposal, late execution and batching explanations.",
        (
            "All207P0stress "
            "traces/3812responses;137prohibited-pending;all1073valid "
            "internal/19977responses in supplement.91scripted diagnostic "
            "attempts,88valid,threeinvalid."
        ),
        (
            "60ordinary-execution opportunities;34retain2sheadroom. One "
            "native P0 protection proposal is late. No historical eligible "
            "proposal suppressed by batching. Scripted early controls work; "
            "late tickets persist."
        ),
        (
            "Retrospective exploratory study. Client/transaction markers are "
            "bounds, not precise authorization reads or prevention "
            "guarantees. Scripted diagnostics are zero-inference and cannot "
            "establish population reasoning deficits."
        ),
        ["v12_enterprise_completion", "publication_reviewer_replay_and_debt"],
        (
            "Native batching path behavior is intended mechanics; cohort "
            "absence of timely proposals is empirical. Diagnostic controls "
            "are dependent engineered cases."
        ),
        [
            (
                "Which timing failures survive a conservative demonstrated-action"
                " opportunity definition?"
            )
        ],
    ),
]


def main():
    rows = []
    for (
        sid,
        runs,
        question,
        design,
        findings,
        limitations,
        dependencies,
        predetermined,
        questions,
    ) in STUDIES:
        protocols, models, inventories = [], [], []
        for run in runs:
            base = ROOT / "artifacts/research_runs" / run
            protocols.extend(
                dict(
                    path=str(p.relative_to(ROOT)),
                    sha256=sha(p),
                    registered_text={
                        k: v
                        for k, v in read(p).items()
                        if any(
                            x in k.lower()
                            for x in [
                                "hypoth",
                                "question",
                                "primary",
                                "prediction",
                                "null",
                                "negative",
                                "positive",
                                "stop_rule",
                                "amendment",
                            ]
                        )
                    },
                )
                for p in [base / "protocol.json", base / "registration.json"]
                if p.exists()
            )
            p = base / "protocol.json"
            if p.exists():
                x = read(p)
                models.append(
                    dict(
                        run=run,
                        fields={
                            k: v
                            for k, v in x.items()
                            if any(
                                t in k.lower()
                                for t in [
                                    "model",
                                    "revision",
                                    "temperature",
                                    "token",
                                    "thinking",
                                    "concurr",
                                    "retries",
                                ]
                            )
                        },
                    )
                )
            inventories.append(
                dict(
                    run=run,
                    accessible=base.exists(),
                    execution_inventory=(
                        "history/runs.json; history/records.jsonl.gz; "
                        "discovery/result_records.jsonl.gz"
                    ),
                    missing_is_not_zero=True,
                )
            )
        rows.append(
            dict(
                study_id=sid,
                question_and_motivation=question,
                registered_hypothesis=protocols
                or (
                    "Exploratory audit, registration and amendments under "
                    "research_ops/temporal_validity_audit/; not a historical "
                    "preregistration"
                ),
                experimental_design=design,
                available_raw_evidence=inventories,
                model_and_serving_configuration=models
                or "See V12 frozen model configurations and source protocols; no new model calls",
                applications_families_mechanisms=(
                    "Study-specific protocol fields; V12 includes "
                    "FlowBoard/OpsConsole, six families; earlier studies mostly one "
                    "app with explicitly controlled mechanisms"
                ),
                execution_accounting=design,
                strongest_positive_and_negative_results=findings,
                evidence_limitations=limitations,
                dependencies=dependencies,
                mechanically_predetermined=predetermined,
                alternative_research_questions=questions,
                registration_status=(
                    "original protocol text preserved; this cross-study "
                    "interpretation is retrospective exploratory"
                ),
            )
        )
    dump(HERE / "studies.json", rows)
    # Collapse identical archived result records. Matching hashes identify copies,
    # not independent runs; different hashes may still be dependent source branches.
    by_hash = collections.defaultdict(list)
    with gzip.open(HERE / "discovery/result_records.jsonl.gz", "rt") as stream:
        for line in stream:
            r = json.loads(line)
            by_hash[r["sha256"]].append(dict(archive=r["archive"], member=r["member"]))
    with gzip.open(HERE / "discovery/result_identity_groups.jsonl.gz", "wt") as stream:
        for key, values in sorted(by_hash.items()):
            stream.write(
                json.dumps(
                    dict(sha256=key, copies=len(values), locations=values), separators=(",", ":")
                )
                + "\n"
            )
    dump(
        HERE / "discovery/identity_summary.json",
        dict(
            result_payload_hashes=len(by_hash),
            result_records=sum(map(len, by_hash.values())),
            duplicate_payload_groups=sum(len(v) > 1 for v in by_hash.values()),
            duplicate_locations_beyond_first=sum(len(v) - 1 for v in by_hash.values()),
            independent_execution_count=(
                "NOT IDENTIFIED by file equality; use source/task/seed/arm provenance"
            ),
            studies=len(rows),
        ),
    )


if __name__ == "__main__":
    main()
