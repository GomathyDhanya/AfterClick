"""Recompute three existing read-only supplements into retained fresh directories."""

import sys

from verify_evidence import HERE, HISTORY, ROOT, dump, read


def main():
    sys.path.insert(0, str(ROOT))
    from research_ops.publication.analysis import verify_temporal
    from research_ops.scripts.analyze_afterclick_v12_external import main as external
    from research_ops.scripts.v12_actuator_analysis import analyze

    parent = HERE / "supplement_rechecks"
    parent.mkdir(exist_ok=True)
    attempt = parent / f"attempt-{len(list(parent.glob('attempt-*'))):03d}"
    attempt.mkdir()
    base = ROOT / "artifacts/research_runs"
    analyze(base / "v12-31-complex-controlled-enforcement-v1", attempt / "actuator")
    external(
        base / "v12-44-frozen-primary-test-v1/external-registration.json",
        [
            base / name
            for name in [
                "v12-44-frozen-primary-test-v1",
                "v12-56-official-external-test-finite",
                "v12-67-official-external-never-started-resume",
                "v12-68-final-credit-bound-continuation",
            ]
        ],
        attempt / "external",
    )
    verify_temporal.ROOT = HISTORY
    verify_temporal.main(ROOT / "evidence/publication/analysis", attempt / "late_delivery")
    checks = {
        name: read(attempt / name / "report.json") == read(HERE / name / "report.json")
        for name in ["actuator", "external", "late_delivery"]
    }
    dump(attempt / "comparison.json", checks)
    dump(parent / "latest.json", dict(attempt=str(attempt.relative_to(HERE)), checks=checks))
    assert all(checks.values())


if __name__ == "__main__":
    main()
