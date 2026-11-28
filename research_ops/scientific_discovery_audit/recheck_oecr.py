"""Run historical saved-data OECR analyzers into this audit's own directory."""

import sys

from verify_evidence import HERE, HISTORY, ROOT, dump, read


def main():
    sys.path.insert(0, str(HISTORY))
    from afterclick.oecr.analyze import analyze
    from research_ops.scripts.audit_oecr_identity import audit

    output = HERE / "oecr"
    output.mkdir(exist_ok=True)
    (output / "raw").mkdir(exist_ok=True)
    run = ROOT / "artifacts/research_runs/u5-oecr-independent-confirmation-v2"
    analyze(run, output / "original-summary.json")
    audit(run, output)
    checks = {
        name: read(output / name) == read(ROOT / "artifacts/research_runs" / original)
        for name, original in [
            ("original-summary.json", "u5-oecr-independent-confirmation-v2/summary.json"),
            ("corrected-summary.json", "u7-oecr-identity-audit-local-v1/corrected-summary.json"),
        ]
    }
    dump(output / "comparison.json", checks)
    assert all(checks.values())
    print(checks)


if __name__ == "__main__":
    main()
