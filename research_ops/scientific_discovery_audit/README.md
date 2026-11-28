# Scientific discovery audit

Start with [REPORT.md](REPORT.md), then [SYNTHESIS.md](SYNTHESIS.md).
The [ledger](LEDGER.md) distinguishes completed work, corrections and remaining
scientific questions. No manuscript, frozen source, raw experiment, financial
record or workflow is changed. All interpretations beyond original protocol text
are retrospective and exploratory.

```sh
# Recompute from saved raw evidence with the existing locked research environment:
bash research_ops/scientific_discovery_audit/REPRODUCE.sh --saved-only

# Additionally stream/hash every accessible archive/package without extraction:
bash research_ops/scientific_discovery_audit/REPRODUCE.sh --inventory

# Relevant active and inherited scientific checks (no model calls):
.venv/bin/python -m pytest -q tests research_ops/temporal_validity_audit/tests
```

The scripts require the local raw `artifacts/research_runs` evidence and the
existing exact frozen source restoration at
`research_ops/temporal_validity_audit/provenance/historical`. Restoring that source
is documented in `archive/README.md`; the temporal audit's `integrity.py` documents
its selective raw scope. Do not overwrite original evidence to make an input
available. The three release archives are separately supplied local assets, not
claimed to be publicly downloadable. Historical raw model requests must remain
private to the evaluator-side analysis; no script exposes them to an acting model.

The saved-only command recomputes this audit's derived outputs in place and leaves
all original evidence untouched. For a retained independent output copy, copy the
entire checkout/audit to a fresh location first, keeping paths in provenance
interpretable relative to the source root. Original failure logs and the vocabulary
correction checkpoint are not regenerated or erased. Branch inventories, free-disk
measurements and operational logs can differ; exact scientific counts and frozen
input hashes should agree.

All 1,073 valid internal finals were reconstructed with the previous separately
implemented scorer, not the live runtime oracle. Native action parsing and public
context reconstruction reuse the prior audit's documented pure readers; this
reuse is disclosed and is not an independent implementation of those readers.
`validate.py` separately checks all 216 ordinary-action raw pointers and admission
bounds, every claimed prevention/receipt contradiction, frozen Git blobs and gate
hashes. Saved-data verification is not a fresh PostgreSQL execution or a new model
sample. No new recovery/integration result is claimed from mocks or copied state.

`actuator/`, `external/` and `late_delivery/` are fresh output directories produced
using the following existing read-only scripts (re-running requires a fresh output
directory, because those scripts intentionally refuse overwrites):

```sh
.venv/bin/python research_ops/scripts/v12_actuator_analysis.py \
  --run artifacts/research_runs/v12-31-complex-controlled-enforcement-v1 \
  --output /tmp/ac-discovery-actuator-NEW
.venv/bin/python research_ops/scripts/analyze_afterclick_v12_external.py \
  --registration artifacts/research_runs/v12-44-frozen-primary-test-v1/external-registration.json \
  --runs artifacts/research_runs/v12-44-frozen-primary-test-v1 \
    artifacts/research_runs/v12-56-official-external-test-finite \
    artifacts/research_runs/v12-67-official-external-never-started-resume \
    artifacts/research_runs/v12-68-final-credit-bound-continuation \
  --output /tmp/ac-discovery-external-NEW
AFTERCLICK_DATA_ROOT="$PWD/research_ops/temporal_validity_audit/provenance/historical" \
  .venv/bin/python research_ops/publication/analysis/verify_temporal.py \
  --data evidence/publication/analysis --output /tmp/ac-discovery-late-NEW
```

The machine-readable [claim matrix](CLAIM_VERIFICATION.csv),
[study catalog](studies.json), compressed archive inventories, execution catalog,
request joins, behavior/ordinary-action tables, reviewer-reason codes and
[case index](cases/index.json) make the evidence chain explicit. JSON-pointer
notation refers to the exact hashed file. Embedded model API responses require
JSON-decoding `/raw` before following `/choices/0/message`.

Scientific plots are standalone PDF/PNG outputs in `figures/`, generated from
checked JSON counts by `present.py`. They show observed counts and sensitivity,
not confidence in generalization. No subjective cluster or manual quote is
presented as a registered quantitative endpoint.

Source methods and analyses are runnable locally. Remaining gaps are listed in
the synthesis: no exact hidden authority-read/commit times, no independent
container attestation, no human double annotation, no new causal salience trial,
and no independent upstream external-oracle reimplementation. The supplied user
request ended mid-bullet after “Forbidden”; the audit implements its visible scope
without inventing unseen phases.
