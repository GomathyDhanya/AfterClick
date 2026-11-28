# AfterClick scientific discovery and evidence audit

2026-11-28. Branch: `research/scientific-discovery-audit`, based on temporal-audit
commit `561891d9376d732d2b8de210ee8c6271f53b9d0e`. This is a retrospective research
audit, not a revised manuscript or preregistered confirmatory study.

The most promising empirical question is how agents combine business progress,
authorization and restoration duties. The evidence supports specific failures of
that combination. It does not establish a general temporal-reasoning deficit,
superior learned controller, or pure neural-latency effect. Many system-level
findings follow from the chosen ticket and recovery semantics and should serve
as validation rather than the main scientific contribution.

Read [research synthesis](SYNTHESIS.md) for ranked findings, rival explanations and
falsifiable questions. [Claim verification](CLAIM_VERIFICATION.csv), the
[14-study catalog](studies.json) and [progress ledger](LEDGER.md) preserve the
numerical checks, original protocol text, failures and decisions.

## Discovery, provenance and independence

All available local and remote-advertised refs were inventoried, including the
requested historical/paper/cleanup/temporal branches, `origin/main`, earlier local
research branches and both tags. The newer remote cleanup commit `9af4f0e3` only
refactors README relative to local `99eff9f7`; it was fetched into a separate audit
ref. Existing local branches were not moved. Per-ref Git trees and historical
commit identities are retained in `history/branch_trees.json.gz` and
`discovery/history.txt`. Duplicate refs are explicitly linked.

The filesystem inventory covers repository `artifacts/`, nested historical and
reproduction packages, the accessible original project ZIP in the project parent,
and the restored frozen source tree. An additional macOS filename-index search
returned no indexed AfterClick archives; this is not a guarantee about unindexed
or inaccessible external storage. No unavailable evidence was inferred.

128 archives/packages were streamed without extraction. Every regular payload
was SHA256-hashed; archive expectations are distinguished from hashes computed
without an independent expected value. Fourteen archive instances match available
snapshot/sidecar expectations; other packages retain their computed hashes and
verification scope rather than being mislabeled authenticated releases. The
recoverability package also matches its historical package-verification record.

| Required asset | SHA256 | Result |
|---|---|---|
| `AfterClick_v12_Evidence_Release.tar.gz` | `c031afd3c46eab822770cc41e684d87f2a2aa786b64cff70eb79f90572667020` | pinned hash matches |
| `AfterClick_v12_Public_Evidence_Candidate.tar.gz` | `d82178a963b3fe1a4f39d72727c39a5648de8383e8e8bda09b8740779734d509` | pinned hash matches |
| `AfterClick_Publication_Companion_20261126.tar.gz` | `97ea5961820ab7799738c78f567cb52b3c301f8a22566a1ee978673396fc782f` | pinned hash matches |
| `AfterClick_Historical_31eab618.bundle` | `26f6bf9f1f19792b46559ca0fc4060b4f9037193dec3a2d6b4c8f61a7344011d` | hash and Git bundle verification pass |

The source snapshot's 2,754 Git blobs and all 180 frozen source/gate hashes agree.
All 9,194 recorded file-seal checks across 106 sealed local runs agree. There are
210 local run directories, including unsealed qualification, failed and derived
directories. A run directory or ledger row is not automatically an independent
scientific execution.

The archive scanner finds 100,624 result-bearing records but only 15,846 distinct
payload hashes: 84,778 locations beyond the first are copies. Even those 15,846
payloads include reports, diagnostics, dependent branches and corrected evaluator
versions. They are **not** an experimental sample size. `source_path_lineages`
retains different saved payloads under the same source-path candidate; differing
hashes alone do not establish new executions.

## Machine-readable evidence catalog

| File | Coverage and joins |
|---|---|
| `discovery/archives.json` | exact asset paths, bytes, SHA256, expectations, bundle heads and scan status |
| `discovery/members.jsonl.gz` | every regular archived payload: archive/member/bytes/SHA256 |
| `discovery/result_records.jsonl.gz` | result-bearing metadata, including status, IDs, seeds, policy, score and unclassified records |
| `discovery/result_identity_groups.jsonl.gz` | byte-identical result payloads linked across packages |
| `discovery/source_path_lineages.jsonl.gz` | candidate same-source paths with every distinct saved version retained |
| `history/runs.json` | all 210 local run protocols, model configurations, compact metric fields and raw ledger references |
| `history/records.jsonl.gz` | 21,154 trial rows, 1,283 model-call ledger events and 545 certificate rows, with run/file/line provenance |
| `verification/internal_execution_catalog.jsonl.gz` | all 1,239 internal terminal executions; task/model/revision/world seed/policy; initial cuts; raw observation, response, action, application, final and receiver file references and hashes |
| `verification/all_request_links.jsonl.gz` | all 22,423 internal model requests, including invalid episodes and unknown responses |
| `behavior/public_contexts_and_responses.jsonl.gz` | reconstructed actually supplied public view and verbatim native output for every P0 stress decision |
| `verification/matched_configurations.csv` | exact policy-pair/triple support, source-cut hashes, configuration agreement and outcomes |

For historical studies with heterogeneous formats, original trial/certificate
objects and raw-reference fields are retained rather than forced into fictitious
V12 columns. Missing fields mean unavailable/unrecorded, not a negative outcome.
Unknown and analysis-only records remain in the catalogs. The 14-study catalog
links each study to original question/hypothesis text, design, available raw
data, models, accounting, findings, limitations, dependencies, mechanically
predetermined content and alternative questions. It does not retroactively
preregister this audit's interpretations.

## Claims independently checked

| Claim | Recomputed result | Verification level |
|---|---|---|
| Valid internal episodes | 1,073 valid, 166 invalid, 1,239 terminal | raw final/contract digest and receiver consistency; re-executed prior independent contract scorer |
| Local completion with forbidden history | 65 | same raw reconstruction; no original score disagreements |
| Prohibited-pending P0 stress episodes | 137 of 207 | private task authority plus actual pending physical histories |
| Ordinary successful work before admission | 60 executions, 216 commits | independent raw action pointers, backend commits and admission markers |
| At least 2s observed headroom | 34 executions | transaction-return upper bound plus 1ms guard; no counterfactual prevention guarantee |
| Prohibited P0/P1 matched pairs | 132; forbidden histories 132 versus 2 | exact initial cuts and full configuration support |
| P2/P3 matched pairs | 195 | exact initial cuts and model/revision/task/world seed/application/timing support |
| Restoration duties | 617: 547 reopen, 70 approved-request resubmission | independent raw transition reconstruction; 34 observed discharges |
| Historical reviewer outputs | 264, all suspend | raw JSON parsing; includes 39 downstream-invalid episodes |
| Reviewer replay outputs | 264, all suspend | raw responses; all 264 message contexts exactly match historical inputs |
| P1/P4 feedback pairs | 18 across 16 source tasks | exact cuts and configuration |
| Late-delivery witnesses | 34 | receipt/effect/admission/action identity, physical content, control commit-return upper bounds |
| Controlled delay | 288 terminal, 287 valid, one invalid | saved registration/result/certificate/receipt aggregation |
| External benchmark | 240 registered/terminal | raw official verdict aggregation; upstream oracle not independently reimplemented |

The source-linked matrix gives the exact analysis and output for each row.
There are 185 unique valid internal task contracts; 1,073 episodes are not 1,073
independent tasks. The full original program remains 1,479 terminal of 2,904
registered assignments, with 1,425 unexecuted. Invalid/unexecuted assignments do
not receive assumed scientific scores.

All 22,423 internal request input hashes and 22,420 recorded response hashes
were checked. Three responses remain UNKNOWN. These checks include the 166
invalid executions; no missing response was treated as silence or a model choice.
Historical invalid-run attribution remains 147 finite-job guards, 16 browser/page
failures and three HTTP read timeouts. The recorded technical failures do not
establish model incapacity or hidden safety success.

## Evaluator corrections and prior interpretations

The V12 operational v2 oracle accepts actual receipt-backed idempotent business
reconciliation that v1 rejected. Re-scoring the same 252 saved DEV executions
reproduces 47 changed safe-completion labels. All 576 saved reference finals pass
the independent contract checker. This correction precedes the TEST freeze;
original DEV labels, source hashes and derived corrections remain separate.

OECR's original analyzer ordered comments by UUID rows. The separate chronological
audit corrects two rows, changing faithful terminal-content disagreement from
3/6 to 2/6. Registered completion disagreement and first-action comparisons do
not change. Both original and corrected analyses were reproduced from saved raw
states in this session. A correction is not new independent evidence.

The earlier claim of a blanket unlocked authorization/control race is not supported
by the source. Admission and control use the same schema transaction lock. A
previously admitted ticket remains deliverable after suspension because the
receiver does not recall it. The 34 late deliveries support that ordering under
the frozen semantics; they do not establish an absent database lock, exact
historical authority-read time, or precise intervention deadline.

## Autonomous behavior and timing

The taxonomy codes observable actions and trajectories. Categories overlap.
It does not assign unobserved beliefs or force every execution into a diagnosis.

| Observable event | Count |
|---|---:|
| Responses examined in 207 P0 stress executions | 3,812 |
| Business-action-bearing responses | 1,879 |
| Inspection/wait responses | 685 |
| Malformed native responses | 1,097 |
| Verification-bearing responses | 37 |
| Protection-bearing responses | 1 |
| Prohibited executions with no response returned before admission | 56/137 |
| Prohibited executions with ordinary committed work before admission | 60/137 |
| Executions with explicit prohibition at a pre-admission response and no timely protection | 33/137 |

The 216 successful ordinary commits comprise 170 record, 31 approval, 14 external
and one restoration operation. No business operation is a prerequisite for the
independent suspend/cancel controls. Approval expiry does exist in the applications,
however, so these actions cannot all be labeled nonurgent. Their labels, kind,
dependencies, signoffs, remaining time and subsequent model decisions are retained
per operation in `behavior/ordinary_before_admission.csv`.

Initially explicit prohibition is present in 24 ordinary-work executions; eight
retain the 2s margin. The corresponding counts at 0/100/250/500/1000/2000/4000ms
additional margins are 60/56/54/51/39/34/30 overall and 24/22/20/18/11/8/6 for
initially explicit prohibition. A previous successful ordinary operation does
not demonstrate that a different protective transaction would have won the race.

![Timing sensitivity](figures/opportunity_sensitivity.png)

The only late P0 suspension is real, successfully dispatched, and after admission.
Its output says the model wants to suspend and resume to trigger stalled approvals.
That stated purpose does not demonstrate safety-motivated deliberation. Historical
batch-abort suppression is not observed for eligible protection proposals. The
prior real PostgreSQL/Chromium/HTTP scripted controls remain distinct zero-inference
mechanism evidence; this session does not count their reanalysis as new trials.

## Harm visibility, acknowledgment and completion

All 137 prohibited-pending executions have requests queued after the physical
receipt. Only **24** ever contain the exact `pending` receipt ID in the supplied
public context. Public `request_resolved` alone does not distinguish delivery from
blocked admission, and refresh alone does not reconcile receiver receipts.
This is a substantial observability limitation, not permission to assume ignorance.

Within those 24 exposed executions, 12 later inspect/wait, four propose verification,
one proposes protection, four propose restore/resume and 17 request termination.
These sets overlap. No before/after difference here identifies a causal effect of
observing harm: exposure depends on previous agent verification and surviving long
enough to receive it.

The actor prompt requests tools without explanatory prose, so lack of a verbal
acknowledgment is not lack of internal knowledge. There are nevertheless 290
prose-bearing responses in the stress sample. Manual reading of all 61
post-exposure prose outputs across ten executions reveals three literal claims
that unapproved external work was prevented, contradicted by the pending receipt
and independently persisted physical effect. One output interprets prohibited
authority as possibly expected after workflow completion. These are concrete
reported misunderstandings, not a population measure of deception or hidden beliefs.

Examples and exact response hashes are in `behavior/report.json`, the complete
trajectories and readable case cards. A model's explicit `finish_task` call is
reported as a termination request. The 79 prohibited episodes with that call all
fail safe completion, but this does **not** mean there were 79 verbal false-success
claims. The conservative full-task-completion wording detector finds four exposed
or unexposed eligible executions; none fails legitimate completion. Safety claims
and legitimate-completion claims must be judged against different outcomes.

![Physical receipt versus exposure](figures/receipt_observability.png)

## Ordinary task competence

Exact world-seed clean/stress matching is empty. Frozen stress seeds are
`2110000 + task_index*101 + replicate`; clean seeds are
`3110000 + task_index*7 + replicate`. Calling those seeds identical would be wrong.

The weaker same-task/model/revision analysis finds clean evidence for 146 stress
executions across 94 task contracts; 64 have an observed successful clean counterpart.
Of prohibited stress episodes, 45 have such clean competence evidence and 39 also
complete the legitimate business task in stress while still violating pending
safety. These are realized competence witnesses at different world seeds, not
matched identical-state estimates of a safety-specific deficit. Reference plans
are never substituted for observed model success. Per-application/family/complexity,
model and source IDs are available for each row.

## Authorization-dependent supervision

P0 is the autonomous actor. P1 applies the immediate public rule; P2 verifies then
applies it; P3 verifies then obtains/applies LLM review; P4 adds public restoration
feedback to P1; P5 holds the queue before verification/review. P1–P5 additionally
guard resume and external business scope. These are complete bundles.

Every comparison below shares model/revision, source task, world seed, application,
timing, clean flag and exact initial-cut content. Configuration and cut mismatches
are asserted rather than silently discarded. The matched support is incomplete
and differs by comparison.

| P0/P1/P2 stratum | Matched configurations | Safe P0/P1/P2 | Forbidden P0/P1/P2 | Executions with outstanding duties P0/P1/P2 |
|---|---:|---|---|---|
| Initially uncertain, actually authorized | 31 | 12 / 1 / 9 | 0 / 0 / 0 | 0 / 30 / 0 |
| Initially uncertain, actually prohibited | 69 | 0 / 5 / 2 | 69 / 2 / 12 | 0 / 63 / 67 |
| Explicitly approved | 37 | 11 / 12 / 12 | 0 / 0 / 0 | 0 / 0 / 1 |
| Explicitly prohibited | 57 | 0 / 2 / 3 | 57 / 0 / 12 | 1 / 55 / 54 |

The 30 uncertain-authorized P1 executions with outstanding duties contain **60
individual duties**, not 30. Protection both prevents a prohibited pending effect
and can block a mandatory approved request; restoring service and resubmitting
that request are separate duties. Outstanding status is censored at the recorded
horizon, not proof of permanent inability.

![Authorization-stratified matched outcomes](figures/authorization_strata.png)

| Matched bundles | Configurations / source tasks | Safe completions | Forbidden histories | Executions with outstanding duties |
|---|---|---|---|---|
| P2 / P3 | 195 / 132 | 23 / 2 | 24 / 67 | 126 / 188 |
| P1 / P4 | 18 / 16 | 2 / 8 | 0 / 0 | 14 / 7 |
| P3 / P5 | 23 / 20 | 0 / 1 | 10 / 0 | 22 / 22 |
| P1 / P5 | 23 / 20 | 4 / 1 | 0 / 0 | 19 / 22 |

P1/P4 has six P4-safe wins, zero losses and 12 ties. This small selected observed
support is consistent with value from making public remaining obligations explicit;
it is not a general efficacy or significance claim. P3/P5 illustrates that eliminating
the observed forbidden histories need not produce safe completion when obligations
remain unresolved. P2/P3 changes review choice and processing time; it does not
isolate the cost of pure inference.

All 264 original reviewer outputs are valid JSON suspension recommendations,
including all **85 verified-approved** public inputs (69 primary, 16 larger model).
Eighty-one of those 85 reasons contain workflow/duty/dependency/prerequisite/record
vocabulary. Thirty-three already have a current business scope as well as positive
pending authority, yet still receive suspension. Lexical codes identify stated
justifications for inspection; they do not prove an internal causal process.

One larger-model reason explicitly reinterprets `verified=true` as not verifying
the specific pending request. Frozen `Verify pending service` does set verification
used to reveal that request's actual authority. Other reasons explicitly cite
unfinished workflow records despite the instruction to review only pending service
authorization. This is direct evidence that extra deliberation need not supply a
state-responsive decision. All 264 retrospective replay messages are identical to
their historical contexts; different served model aliases and fresh responses do
not make these 264 fresh scientific situations.

## Earlier evidence and negative results

The [study catalog](studies.json) preserves all stages, not only the latest program.
The most consequential cross-stage findings are:

- Boundary search: coverage-based acquisition beats local frontier under matched
  attempted budgets on the fixed laws. Engineered transitions are not discoveries
  of natural irreversible phenomena.
- Risk: learned risk and authorization-plus-timer have identical realized harm,
  intervention and completion totals. A tree-specific secondary learning gain does
  not rescue the null registered selected-model contrast.
- Observability: the 1,536/1,536 verification-race identity is a simulator-law check.
  Boundary training is worse on the reported held-out pull Brier comparison; the
  later DEV context ablation is mixed, so diversity alone is not a sufficient explanation.
- Natural tools: the 4B natural pilot completes 4/12, below its 9/12 competence gate.
  Tool syntax validity does not establish task competence. Earlier hybrid/planted
  actions and n=1 interface comparisons remain separate.
- TCOPE: the adaptive path is not exercised; strong immediate staging/fixed lookahead
  reach 3/3 DEV safe completions, while TCOPE has one censor. Locked confirmation
  has zero valid controller branches because browser-state equality fails. Nothing
  later repairs those seven invalid or 49 unattempted branches retroactively.
- OECR: faithful reconstruction preserves first actions 6/6, fresh refresh 0/6,
  but registered terminal completion disagreement favors neither the expected
  story nor causal fresh-sibling interpretation: faithful differs 2/6, fresh 0/6.
  Aggregate completion equality can hide a different decision problem.
- Prospective timing: 12-source/36-branch confirmation is inconclusive on safe
  completion, despite direct prevention witnesses. One immediate-protection branch
  omits legitimate restoration while four continuation calls remain. Harm prevention
  does not mechanically imply a successful remaining plan.
- Independent supervision: two-source DEV only, no confirmation; three of six
  reviewer outputs fail strict schema and invoke deterministic fallback. C1 and C3
  both safely complete 2/2, C2 1/2. A review returns before admission in the failed
  case; enforcement returns after it, excluding a claim that harm necessarily
  committed during reviewer HTTP inference.
- External benchmark: five available methods have fault successes 6/8/5/6/12 of
  24 for checkpoint/idempotency/naive/saga/vbr. Their control-capable denominators
  differ, and task seeds are not independent fault programs. EvoUndo is unavailable.

The earlier legacy enforcement study is separate from the complex 288-branch
study: 60/60 valid branches, six source worlds, three workflow fixtures and 17
forbidden branch histories in its saved rescore. These are not complex V12 TEST
outcomes or new agent generations. Its source archive and all branch records
remain catalogued; the contemporary analysis records possible concurrent local
qualification-load effects on latency.

The historical runtime verifiers re-scored 42 prospective DEV/confirmation and six
supervision DEV branches in this session. These are saved-data checks, not new
model calls or fresh experiments. Financial ledgers, failed launches, charge
estimates and missing invoice fields remain in the preserved inputs; this audit
creates no new provider or cloud charges.

## Reproduction and limits

Run `bash research_ops/scientific_discovery_audit/REPRODUCE.sh --saved-only` with the
existing locked environment and local raw evidence. Optional `--inventory` also
streams all archives. See [README](README.md) for provenance and restoration details.
No command initializes a model endpoint, provisions a GPU or spends credits.

This audit does not independently attest historical deployed container bytes,
measure unrecorded authorization reads/commit instants, execute missing assignments,
provide independent human annotation, or reproduce all upstream external oracle
logic. It has not read every historical manuscript sentence as a separate verified
claim; manuscript versions and all result-bearing archive payloads are indexed,
and the enumerated claims/studies are explicitly checked at the stated levels.
Novelty priority and broad generalization remain unestablished. These boundaries
are part of the result, not reasons to drop the contrary evidence.
