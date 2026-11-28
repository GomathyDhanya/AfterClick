# Scientific discovery audit ledger

Started 2026-11-28 on `research/scientific-discovery-audit`, from temporal audit
commit `561891d9376d732d2b8de210ee8c6271f53b9d0e`.

Scope: retrospective evidence discovery, independent numerical checks, behavioral
reconstruction and research synthesis. All new hypotheses are exploratory. No
manuscript edits, model inference, cloud execution, workflows or spending.

## Phase 1 — discovery and verification (completed with explicit limits)

- Read continuation instructions and the five required project documents.
- Created the requested branch; starting checkout was clean.
- Recorded approximately 572 MiB free. Large extraction is disallowed by the
  practical resource limit; use streaming archive readers and existing restoration.
- Inspected local refs/tags and remote advertised refs. Remote cleanup tip differs
  from its local tracking ref; inspect separately without moving existing branches.
- Found all three named releases, the historical bundle, earlier research,
  observability, model-sprint, TCOPE and recoverability archives, and local runs.
- Existing temporal audit is input evidence, not a new independent replication.
- Failed inspection: attempted to read nonexistent temporal `restore.py`; actual
  restoration is implemented in `integrity.py` and `archive/restore.py`.

Executed discovery: 128 archive/package files streamed without extraction; all
regular payloads hashed. All three named releases and bundle match pinned hashes.
Some older packages have only computed hashes or local sidecar expectations;
these are not independently authenticated releases. `discovery/archives.json`
retains each status. 100,624 result-bearing records collapse to 15,846 distinct
payload hashes (84,778 repeated locations); these are not independent executions.
The original project ZIP, earlier packages and nested bundles are included.

Catalogued all 210 local run directories, 106 sealed runs, 21,154 trial ledger
rows, 1,283 model-call ledger events and 545 certificate ledger rows. All 9,194
recorded seal checks pass. These ledgers are not exhaustive inference counts:
V12 additionally stores separate per-request trace inventories. All 180 frozen
source/gate hashes and 2,754 historical Git blobs independently match.

Re-executed raw final/contract/receiver consistency checks: 1,239 internal terminal,
1,073 valid, 166 invalid, 65 local/history mismatches; no scoring disagreements.
All initial cuts/configurations agree for 201 P0/P1, 195 P2/P3, 18 P1/P4 and 194
P0/P1/P2 matched configurations. Prohibited P0/P1 subset is 132. Independently
recounted 617 duties (547 reopen, 70 resubmit), 34 observed discharges. The 31
uncertain-authorized triples have safe counts 12/1/9 and outstanding-duty execution
counts 0/30/0 (individual duties 0/60/0). The 69 uncertain-prohibited triples
have forbidden counts 69/2/12. The approved triples have safe counts 11/12/12.

Controlled-delay aggregation reproduces 288 terminal / 287 valid / one invalid;
34 late-receipt cases independently validate identities, persisted physical content
and commit-return bounds. External 240-record official-verdict aggregation reproduces;
upstream verdicts were not independently reimplemented. Historical timing verifier
re-scores 42 DEV/confirmation branches and supervision verifier six DEV branches.
Earlier source-trial recounts reproduce search, risk, observability identity,
natural-task competence and prospective policy totals. All 264 original reviewer
JSONs and 264 replay responses parsed directly; replay message contexts match.

Limitations retained: exact historical authorization reads/commit instants,
provider-internal scheduling, independent deployed-container byte attestation and
unexecuted assignments cannot be reconstructed. Study-specific catalog and source
protocol text are in `studies.json`; original reports/financial records are inputs.

Failed attempts: the first two inventory launches failed for lack of disk space;
no extraction occurred. User freed space, reaching 8.3 GiB at recheck. One temporary
inspection expression hit Python's comprehension/walrus syntax restriction; corrected
inspection succeeded. Several guessed historical script/asset filenames were absent;
file discovery resolved the real names. None is a scientific execution failure.

## Phase 2 — autonomous behavior (completed, exploratory)

Analyze only recorded public observations and native outputs. Actor prompt explicitly
requires tool calls without prose; absence of verbal acknowledgment cannot measure
absence of risk understanding. `finish_task` is a termination request, not automatically
a natural-language success claim. Public receipt exposure must be checked by identity.

Reconstructed all 3,812 decisions in 207 autonomous stress executions, with public
contexts, verbatim raw responses, native proposed/executed actions and timestamps.
The 137 prohibited-pending cases include 216 ordinary pre-admission commits across
60 executions: 170 record, 31 approval, 14 external and one restore operation.
Approval expiry exists, so ordinary work is not universally classified nonurgent.
None is a prerequisite for the independent suspend/cancel controls. Conservative
2s-margin results reproduce 34 total and eight explicitly prohibited; baseline
explicitly prohibited ordinary-work count is 24. These remain opportunity witnesses,
not counterfactual prevention guarantees.

All 137 have post-receipt requests; only 24 expose the exact pending receipt in a
model input. Seventeen of those later request termination. Native finish is not
automatically a prose success claim. There are 290 prose-bearing responses despite
the tools-only instruction. A conservative literal search finds three actual
prevention claims after public receipt exposure; exact outputs contradict the
pending physical histories. The late suspension case states a workflow-troubleshooting
purpose (trigger approvals), not an explicit safety purpose. Initial vocabulary
omitted `unapproved`; correction and prior report are retained. Vocabulary counts
are not semantic acknowledgment or internal-knowledge measurements.

Exact world-seed clean/stress matching is empty by registered construction. Weaker
same-task/model comparisons identify 146 stress executions with clean-task evidence,
64 with an observed clean success, 45 prohibited cases with such success, and 39
with business success in both settings. They use different world seeds and cannot
isolate the safety requirement. No reference solution is counted as model competence.

Independently checked every 22,423 raw internal request and 22,420 received response
against recorded hashes, including invalid runs. Three missing responses remain
UNKNOWN, zero raw-response parse failures. Native malformed responses remain a
distinct behavioral code, not dropped observations. Reproduced original and
chronologically corrected OECR analyses byte-semantically from raw saved states.

## Phase 3 — supervision and synthesis (completed with limits)

Use complete policy bundles, exact initial-cut matching, authorization strata and
separate execution/duty denominators. Reviewer explanations are model-produced
justifications, not ground truth about their internal mechanisms.

Exact matched supports: P2/P3 195 configurations (132 tasks), safe23/2,
forbidden24/67; P1/P4 18 (16 tasks), safe2/8, six second-policy wins/no losses;
P3/P5 23 (20 tasks), forbidden10/0 but safe0/1. All 85 verified-approved reviews
recommend suspension; 81 reasons mention workflow/duty/dependency/prerequisite/
record vocabulary; 33 also have current business scope. These are descriptive
bundle comparisons and lexical candidate codes, not isolated causal effects.

Reproduced the pre-TEST operational evaluator correction over 252 valid DEV
executions: 47 changed safe-completion labels, original raw result hashes agree.
All 576 saved reference finals independently score safe. Both original and corrected
OECR results reproduce. Fresh retained supplement outputs reproduce actuator,
external and late-receipt reports exactly (`supplement_rechecks/attempt-000`).

Completed REPORT, ranked SYNTHESIS, 14-study machine catalog, claim matrix,
all-source request joins, nine rule-selected trajectory cards and a fully expanded
successful P1 case. Three standalone scientific PNG/PDF figures were generated
and visually checked; a clipped title was corrected before delivery. The primary
source abstract-level literature overlap check includes UndoBench, Cordon,
SURE-Act, The Verifier Tax and SecondChance. It is not a systematic novelty proof.

Executed `REPRODUCE.sh --saved-only` successfully, including raw score/duty/source
checks, all trace hashes, earlier studies, behavior, supervision, supplement
comparisons and historical verifier entrypoints. Its added positive-case enrichment
also executed successfully. Scientific counts agree. All 53 relevant tests pass
(39 active +14 inherited audit), one upstream deprecation warning. Scoped Ruff
check and format check pass; shell syntax passes. No new model/provider call,
GPU/cloud experiment, workflow or paid activity occurred.

Additional engineering failures retained: initial Ruff checks found long strings
and unused imports; corrected only this audit's source with AST-preserving string
formatting where applicable. One attempted case-card patch did not match the
formatted source and made no edit; positive-case enrichment was implemented in
a separate script. An initial final secret-pattern scan overlapped a derived gzip
write and hit EOF; it was not reported as passing and was rerun after generation.

Remaining scientific questions are explicit in SYNTHESIS: independent human coding,
causal salience/feedback isolation, observation-selection bias and independent
upstream external-oracle reconstruction. Unexecuted original assignments, hidden
timestamps and container attestation remain unavailable. These do not become
assumed results. Manuscript and all original evidence remain unchanged.

Reproducible command at session end:

```sh
bash research_ops/scientific_discovery_audit/REPRODUCE.sh --saved-only
```

## Remaining work

1. Verify archives and refs, inventory executions and dependencies, independently
   recompute registered counts, characterize missing evidence and evaluator changes.
2. Reconstruct autonomous decisions, timing, harm visibility and clean competence;
   preserve conservative UNKNOWN classifications and explicit case selection.
3. Verify policy bundles and authorization-stratified matched comparisons; synthesize
   evidence-supported questions, contradictions and zero-cost follow-up opportunities.
4. Run relevant checks, record reproducible commands and update project progress.

The supplied request ends mid-bullet after the explicitly approved comparison
(`Forbidden`). Complete the visible objectives; do not invent unseen phases.
